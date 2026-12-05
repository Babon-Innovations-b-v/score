"""A generated person's own body and skeleton, read off the picture their TRELLIS.2 model was made from (#223, core
change 1): SAM 3D Body's read (`maker/body_picture.py`: MHR's shape, its 68 part scales and bone lengths, its posed
mesh in the picture's camera) laid on SOMA-X as an MHR identity (`identity_model_type="mhr"`, as
`maker/route_base.under_identity` does), so every bone is the person's own; the picture's posture inverted onto SOMA's
78 joints (SOMA-X's `PoseInversion` on the read's posed mesh); the whole scaled to the person's height (`person.PEOPLE`'s `height_m`, given: person.py's imports are not
SOMA-X's environment's).
It is then refined against the full-person TRELLIS.2 model made from the same picture (own_refine.py, #223 body43:
the picture looks down on the person, so the read leant the neck 26 to 31 degrees and the head 8 to 9 cm in front of
the chest; the model stands upright and shows it from the side): the MHR shape, the trunk's, neck's, head's and arms'
turns and the model's size and place, by gradient through SOMA-X. body.py's first pass reads the result in place of
a borrowed library body: the bind is this posture, the rest points this body, and the TRELLIS.2 model stands where
the refine placed it (`model_matrix`).

    <torch + SOMA-X python> -m tools.characters.generated.own_body <height m> <read.npz> <model.glb> <labels.npz>
        <own.npz>

(On this PC SOMA-X is in ~/kimodo-env; plain CPU, about two minutes.) <read.npz> is body_picture.py's read of the
picture, <model.glb> the A-pose full-person model and <labels.npz> its faces' labels (body.py's). Writes <own.npz>:
`names` and `parents` (SOMA's 78 public joints, -1 for the root), `rest_world` (78, 4, 4: the T-pose bind, unturned)
and `rest_points` (SOMA's mid detail, 18056 points, at it), `world` and `points` (the same in the refined posture: on
the floor, the hips over the origin, in the model's frame), `height_m` (the rest's height), `model_height_m` (the
model's first height, from the picture's box), `model_matrix` (the raw model's points to the body's frame), `scale`
(height_m over the read's own height), the inversion's mean and worst point error (m) and `refine` (JSON: each round's
terms, in 1e-4 m2, and the numbers fitted).

Licences: SAM 3D Body's weights stay under the SAM License and are never shipped (only the measured body); SOMA-X and
MHR are Apache-2.0.
"""
import argparse
import json
import pathlib
import sys

import numpy as np

from tools.characters.generated import own_refine
from tools.characters.maker import prop_rig

CAMERA_TO_UP = own_refine.CAMERA_TO_UP


def identity_layer(read, lod):
    """A SOMA-X layer (CPU, `lod` detail) holding the read's MHR identity, as `route_base.under_identity` lays it."""
    import soma.assets
    import torch
    from soma.body import SOMALayer
    numbers = torch.from_numpy(read["mhr_model_params"]).float()[None]
    layer = SOMALayer(data_root=soma.assets.get_assets_dir(), device="cpu", identity_model_type="mhr", lod=lod,
                      mode="dense")
    layer.prepare_identity(torch.from_numpy(read["shape_params"]).float()[None], scale_params=numbers[:, -68:],
                           kwargs={"bone_length_flexibles": numbers[:, 130:136]})
    return layer


def rest_of(layer):
    """The layer's T-pose bind (78, 4, 4) and rest points, in metres."""
    world = layer.public_bind_transforms_world()[0].detach().numpy().astype(float).copy()
    points = layer._cached_rest_shape[0].detach().numpy().astype(float).copy()
    return world, points


def photo_posture(read):
    """The picture's posture on SOMA's joints: SOMA-X's PoseInversion (on its low detail) of the read's posed mesh
    (`pred_vertices`, turned out of the camera's frame): (each joint's local rotation (78, 3, 3), the root's
    translation, the inversion's per-point error in m)."""
    import torch
    from soma.fitting.pose_inversion import PoseInversion
    inversion = PoseInversion(identity_layer(read, "low"), low_lod=True)
    numbers = torch.from_numpy(read["mhr_model_params"]).float()[None]
    inversion.prepare_identity(torch.from_numpy(read["shape_params"]).float()[None], numbers[:, -68:],
                               kwargs={"bone_length_flexibles": numbers[:, 130:136]})
    vertices = torch.from_numpy(np.asarray(read["pred_vertices"], np.float32) * CAMERA_TO_UP.astype(np.float32))
    found = inversion.fit(vertices[None])
    return found["rotations"], found["root_translation"], found["per_vertex_error"][0].numpy().astype(float)


def posed(layer, rotations, translation):
    """The layer posed by absolute local rotations (SOMA-X's 78, the first its root's, which `pose` takes as given):
    (world transforms (78, 4, 4), points), in metres."""
    out = layer.pose(rotations[:, 1:], transl=translation, pose2rot=False, absolute_pose=True)
    return (out["transforms"][0].detach().numpy().astype(float).copy(),
            out["vertices"][0].detach().numpy().astype(float).copy())


def pitch_levelled(points):
    """The turn about x (across) that stands the top of the head over the middle of the feet, as prop_rig levels a
    person across (`prop_rig.levelled`'s shares: the lowest FEET_SHARE, the highest HEAD_TOP_SHARE), so the body
    and the TRELLIS.2 model stood beside it share one rule. SAM 3D Body reads the body in its picture's camera, and
    the made pictures look down on the person: the read pitched 7 to 13.5 degrees toward the camera."""
    low, high = points[:, 1].min(), points[:, 1].max()
    feet = points[points[:, 1] < low + prop_rig.FEET_SHARE * (high - low)].mean(0)
    head = points[points[:, 1] > high - prop_rig.HEAD_TOP_SHARE * (high - low)].mean(0)
    angle = np.arctan2(head[2] - feet[2], head[1] - feet[1])
    cosine, sine = np.cos(angle), np.sin(angle)
    return np.array([[1.0, 0.0, 0.0], [0.0, cosine, sine], [0.0, -sine, cosine]])


def on_floor(points, names, world):
    """The shift (3) that moves the body, unturned, onto the floor with the hips over the origin."""
    hips = world[names.index("Hips"), :3, 3]
    return np.array([-hips[0], -points[:, 1].min(), -hips[2]])


def stand_of(world, points, names):
    """The move (4x4) that stands the body as prop_rig stands a person (`prop_rig.stood`'s turn: the widest spread
    across x, the toes forward, the head over the feet across) and front to back (`pitch_levelled`), on the floor."""
    turn = prop_rig.stood(points, 1.0)[0]
    turn = pitch_levelled(points @ turn.T) @ turn
    move = np.eye(4)
    move[:3, :3] = turn
    move[:3, 3] = on_floor(points @ turn.T, names, move @ world)
    return move


def stood(world, points, names):
    """`world` and `points` stood (`stand_of`)."""
    move = stand_of(world, points, names)
    return move @ world, points @ move[:3, :3].T + move[:3, 3]


def scaled(world, points, scale):
    """Transforms and points scaled about the origin (the rotations kept)."""
    world = world.copy()
    world[:, :3, 3] *= scale
    return world, points * scale


def body_rows(read):
    """The rows the read's posed body spans in its picture (its mesh projected by its own camera)."""
    camera = np.asarray(read["pred_vertices"], float) + np.asarray(read["pred_cam_t"], float)
    return float(read["focal_length"]) * camera[:, 1] / camera[:, 2]


def model_height(read, posed_height):
    """The TRELLIS.2 model's height when it stands at the person's (`posed_height`, their body in the picture's
    posture): the person's box in the picture (shoes and hair; the box the read was asked in) over their read body
    there. (A backdrop's colour gave the whole picture: the made pictures' backdrops are vignetted and shaded.)"""
    box = np.asarray(read["bbox"], float)
    return posed_height * (box[3] - box[1]) / float(np.ptp(body_rows(read)))


def moved(move, world, points):
    """`world` and `points` moved by `move` (4x4)."""
    return move @ world, points @ move[:3, :3].T + move[:3, 3]


def strongest_joints(layer):
    """Each body point's strongest joint's name."""
    weights = layer.public_skinning_weights().detach().numpy()
    return np.array([str(joint) for joint in layer.public_joint_names])[weights.argmax(1)]


def keypoints_of(read, world, names):
    """The picture's keypoints (own_refine.KEYPOINTS of the read's, in the body's frame) carried by the body's joints
    as posed (`world`), and where the read's camera sees them: (joints, places in them, pixels), torch."""
    import torch
    keypoints = np.asarray(read["pred_keypoints_3d"], float)[list(own_refine.KEYPOINTS)] * CAMERA_TO_UP
    joints, local = own_refine.keypoint_attached(keypoints, world, [names.index(name)
                                                                    for name in own_refine.BONE_JOINTS])
    pixels = own_refine.projected(keypoints, np.asarray(read["pred_cam_t"], float), float(read["focal_length"]))
    return (torch.from_numpy(joints), torch.from_numpy(local.astype(np.float32)),
            torch.from_numpy(pixels.astype(np.float32)))


def model_placed(read, model_path, height, world, points, names):
    """The TRELLIS.2 model stood beside the body as read (stood, `world` and `points` at the person's height): stood
    at the person's height in the picture (`model_height`) over the body's legs (`still_rig.stood_at`); (its raw
    points' placement 4x4, the mesh as placed, its height)."""
    import trimesh
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "still_rig"))
    import still_rig
    raw = trimesh.load(model_path, force="mesh", process=False)
    tall = model_height(read, float(np.ptp(points[:, 1])))
    placed = still_rig.stood_at(trimesh.Trimesh(raw.vertices, raw.faces, process=False), tall,
                                trimesh.Trimesh(points, process=False), names, world)
    return own_refine.affine_of(np.asarray(raw.vertices, float), np.asarray(placed.vertices, float)), placed, tall


def own_body(height, read_path, model_path, labels_path):
    """The person's own body (module docstring) as the arrays own.npz holds, and the refine's record."""
    import torch
    read = dict(np.load(read_path))
    layer = identity_layer(read, "mid")
    names = [str(joint) for joint in layer.public_joint_names]
    parents = layer.output_joint_parent_ids.detach().numpy().astype(int)
    parents = np.where(parents == np.arange(len(parents)), -1, parents)
    rotations, translation, error = photo_posture(read)
    world, points = posed(layer, rotations, translation)
    stand = stand_of(world, points, names)
    first = height / float(np.ptp(rest_of(layer)[1][:, 1]))
    read_world, read_points = scaled(*moved(stand, world, points), first)
    placement, placed, tall = model_placed(read, model_path, height, read_world, read_points, names)
    labels = np.load(labels_path)
    model = own_refine.Model(np.asarray(placed.vertices, float), np.asarray(placed.faces), labels["face_label"].astype(
        int), labels["label_names"], *own_refine.bones(read_world, names, parents))
    fit = own_refine.Fit(layer, read, rotations, translation, stand, height, names)
    faces = np.asarray(layer.faces, np.int64)
    rounds = own_refine.refined(fit, model, faces, strongest_joints(layer), keypoints_of(read, world, names))
    with torch.no_grad():
        points, world, rest_height = (value.numpy().astype(float) for value in fit.body())
        size, turn, shift = (value.numpy().astype(float) for value in fit.model_move())
    scale = height / float(rest_height)
    world = scaled(stand @ world, points, scale)[0]
    floor = on_floor(points, names, world)
    world[:, :3, 3] += floor
    points = points + floor
    model_move = np.eye(4)
    model_move[:3, :3], model_move[:3, 3] = size * turn, shift + floor
    rest_world, rest_points = rest_of(layer)
    rest_floor = on_floor(rest_points, names, rest_world)
    rest_world[:, :3, 3] += rest_floor
    rest_world, rest_points = scaled(rest_world, rest_points + rest_floor, scale)
    numbers = {name: value.detach().numpy().astype(float) for name, value in fit.numbers.items()}
    return {"names": np.array(names), "parents": parents, "rest_world": rest_world, "rest_points": rest_points,
            "world": world, "points": points, "height_m": float(np.ptp(rest_points[:, 1])),
            "model_height_m": tall, "model_matrix": model_move @ placement, "scale": scale,
            "inversion_mean_m": float(error.mean()), "inversion_most_m": float(error.max()),
            "refine": json.dumps({"rounds": rounds, "numbers": {name: np.round(value, 4).ravel().tolist()
                                                                for name, value in numbers.items()}})}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("height", type=float)
    parser.add_argument("read", type=pathlib.Path)
    parser.add_argument("model", type=pathlib.Path)
    parser.add_argument("labels", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    options = parser.parse_args()
    made = own_body(options.height, options.read, options.model, options.labels)
    options.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(options.out, **made)
    last = json.loads(made["refine"])["rounds"][-1]
    print(f"own body of {options.read.name}: {made['height_m']:.3f} m (scale {made['scale']:.3f}), model "
          f"{made['model_height_m']:.3f} m, inversion {made['inversion_mean_m'] * 1000:.1f} mm mean, "
          f"{made['inversion_most_m'] * 1000:.1f} most; refine's last round {last}; {options.out}", flush=True)


if __name__ == "__main__":
    main()
