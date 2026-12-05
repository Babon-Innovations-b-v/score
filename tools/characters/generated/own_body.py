"""A generated person's own body and skeleton, read off the picture their TRELLIS.2 model was made from (#223, core
change 1): SAM 3D Body's read (`maker/body_picture.py`: MHR's shape, its 68 part scales and bone lengths, its posed
mesh in the picture's camera) laid on SOMA-X as an MHR identity (`identity_model_type="mhr"`, as
`maker/route_base.under_identity` does), so every bone is the person's own; the picture's posture inverted onto SOMA's
78 joints (SOMA-X's `PoseInversion` on the read's posed mesh); the whole scaled to the person's height (`person.PEOPLE`'s `height_m`, given: person.py's imports are not
SOMA-X's environment's).
body.py's first pass reads it in place of a borrowed library body: the bind is this posture, the rest points this
body, and the TRELLIS.2 model is stood at `model_height_m` (the person's height in the picture with their shoes and
hair, by the read's projected body against the picture's person).

    <torch + SOMA-X python> -m tools.characters.generated.own_body <height m> <read.npz> <own.npz>

(On this PC SOMA-X is in ~/kimodo-env; plain CPU, about half a minute.) <read.npz> is body_picture.py's read of the
picture. Writes <own.npz>: `names` and `parents` (SOMA's 78 public joints, -1 for the root), `rest_world` (78, 4,
4: the T-pose bind, unturned) and `rest_points` (SOMA's mid detail, 18056 points, at it), `world` and `points` (the same in the
picture's posture: stood on the floor, the hips over the origin, the widest spread across x, the toes towards +z,
the head over the feet), `height_m` (the rest's height), `model_height_m`, `scale` (height_m over the read's own height)
and the inversion's mean and worst point error (m).

Licences: SAM 3D Body's weights stay under the SAM License and are never shipped (only the measured body); SOMA-X and
MHR are Apache-2.0.
"""
import argparse
import pathlib

import numpy as np

from tools.characters.maker import prop_rig

CAMERA_TO_UP = np.array([1.0, -1.0, -1.0])  # SAM 3D Body's camera (y down, z away) to the body's frame (y up, z front)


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


def on_floor(world, points, names):
    """`world` and `points` moved, unturned, onto the floor with the hips over the origin."""
    hips = world[names.index("Hips"), :3, 3]
    shift = np.array([-hips[0], -points[:, 1].min(), -hips[2]])
    world = world.copy()
    world[:, :3, 3] += shift
    return world, points + shift


def stood(world, points, names):
    """`world` and `points` stood as prop_rig stands a person (`prop_rig.stood`'s turn: the widest spread across x,
    the toes forward, the head over the feet across) and front to back (`pitch_levelled`),
    on the floor."""
    turn = prop_rig.stood(points, 1.0)[0]
    turn = pitch_levelled(points @ turn.T) @ turn
    move = np.eye(4)
    move[:3, :3] = turn
    return on_floor(move @ world, points @ turn.T, names)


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


def own_body(height, read_path):
    """The person's own body (module docstring) as the arrays own.npz holds."""
    read = dict(np.load(read_path))
    layer = identity_layer(read, "mid")
    names = [str(joint) for joint in layer.public_joint_names]
    parents = layer.output_joint_parent_ids.detach().numpy().astype(int)
    parents = np.where(parents == np.arange(len(parents)), -1, parents)
    rest_world, rest_points = rest_of(layer)
    rotations, translation, error = photo_posture(read)
    world, points = stood(*posed(layer, rotations, translation), names)
    rest_world, rest_points = on_floor(rest_world, rest_points, names)
    read_height = float(np.ptp(rest_points[:, 1]))
    scale = height / read_height
    world, points = scaled(world, points, scale)
    rest_world, rest_points = scaled(rest_world, rest_points, scale)
    return {"names": np.array(names), "parents": parents, "rest_world": rest_world, "rest_points": rest_points,
            "world": world, "points": points, "height_m": read_height * scale,
            "model_height_m": model_height(read, float(np.ptp(points[:, 1]))), "scale": scale,
            "inversion_mean_m": float(error.mean()), "inversion_most_m": float(error.max())}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("height", type=float)
    parser.add_argument("read", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    options = parser.parse_args()
    made = own_body(options.height, options.read)
    options.out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(options.out, **made)
    print(f"own body of {options.read.name}: {made['height_m']:.3f} m (scale {made['scale']:.3f}), model "
          f"{made['model_height_m']:.3f} m, inversion {made['inversion_mean_m'] * 1000:.1f} mm mean, "
          f"{made['inversion_most_m'] * 1000:.1f} most; {options.out}", flush=True)


if __name__ == "__main__":
    main()
