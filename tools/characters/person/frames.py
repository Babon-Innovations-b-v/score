"""The walk's frame timeline every simulation and the render read (#223; a28's body_frames.py brought into the repo):
body.py's body.glb (its one skin, part `suit`, and a head part, `head`, cut down to HEAD_FACES for the cloth to meet
when the body has one), its skin at every frame of the run, and its measurements (garments.measured_body).

The run's frames (30 a second, the clips' rate): the bind (where the garments are placed), TURN frames turning to the
standing clip's first frame (local rotations slerped, translations eased), REST frames standing (the rest the stills
are drawn at), BRIDGE frames turning on to the walking clip's first frame, then the walking clip: WALKS times when it
closes, once when it does not (it walks in place; a clip that does not close would jump at every seam). Each clip
is turned on its own: each frame's arms are turned out at the shoulders the least that leaves them `arms_clear` off
the trunk and legs (the summed drawn builds of the layers on the sleeve and the side), that turn smoothed over the
clip's frames (`cleared`). The cloth is run and drawn in this pose: nothing turns the arms back in. clip_start is the
rest's first frame: the garment and hair runs record from there.

    python -m tools.characters.person.frames <body.glb> <out folder> --arms-layers <drawn cloth> ...

Writes <out>/body.npz (bind, faces, weights, names, joints, frames, clip_start, worlds, parents, clip, seconds,
cycle: each recorded frame's clip, its seconds in it and its walk cycle, shift, arms_out_deg: each world's turn) and
<out>/measured.json. Last line BODY DONE.
"""
import argparse
import json
import pathlib
import sys

import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation, Slerp

from tools.characters import garments, skel_usd
from tools.characters.generated import sheet_bound

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "still_rig"))
import still_rig  # noqa: E402

TURN, REST, BRIDGE, WALKS = 60, 30, 30, 3
ARMS_OUT_MOST = 15
# a frame's turn eased over half a second of its neighbours: a turn read frame by frame twitches the arms with the
# swing, and the widest need in the window is kept (the window's most, then its mean, never under a frame's own need)
SMOOTH_FRAMES = 15
ARMPIT_M = 0.15  # arm skin this near its shoulder joint is the armpit's fold
KEPT = ("own_suit", "own_helmet")
HEAD_FACES = 8000


def body_mesh(document, blob, joint_count, kept=KEPT):
    """The `kept` primitives of the `work` mesh welded by position: (points, faces, dense weights); empty when the
    body has none of them (the one-skin body holds its head in its one skin, no head part)."""
    mesh = next(found for found in document["meshes"] if found["name"] == "work")
    materials = [found.get("name") for found in document["materials"]]
    points, faces, weights = [], [], []
    count = 0
    for primitive in mesh["primitives"]:
        if materials[primitive["material"]] not in kept:
            continue
        own = skel_usd.accessor(document, blob, primitive["attributes"]["POSITION"]).astype(float)
        index = skel_usd.accessor(document, blob, primitive["indices"]).reshape(-1, 3).astype(np.int64)
        joints = skel_usd.accessor(document, blob, primitive["attributes"]["JOINTS_0"]).astype(np.int64)
        shares = skel_usd.accessor(document, blob, primitive["attributes"]["WEIGHTS_0"]).astype(float)
        dense = np.zeros((len(own), joint_count))
        np.add.at(dense, (np.repeat(np.arange(len(own)), joints.shape[1]), joints.ravel()), shares.ravel())
        points.append(own)
        faces.append(index + count)
        weights.append(dense)
        count += len(own)
    if not points:
        return np.zeros((0, 3)), np.zeros((0, 3), np.int64), np.zeros((0, joint_count))
    points, faces, weights = np.concatenate(points), np.concatenate(faces), np.concatenate(weights)
    keys = np.round(points / 1e-6).astype(np.int64)
    _, first, inverse = np.unique(keys, axis=0, return_index=True, return_inverse=True)
    faces = inverse.ravel()[faces]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    weights = weights[first]
    weights /= weights.sum(1, keepdims=True)
    return points[first], faces, weights


def head_collider(document, blob, joint_count, faces_kept=HEAD_FACES):
    """The head part (`own_head`) cut down to `faces_kept` faces for the cloth to meet (a collar's fall rose into a
    beard with no head in the body), each kept point given its nearest original point's weights."""
    import trimesh
    points, faces, weights = body_mesh(document, blob, joint_count, ("own_head",))
    if not len(points):
        return points, faces, weights
    small = trimesh.Trimesh(points, faces, process=False).simplify_quadric_decimation(face_count=faces_kept)
    _, nearest = cKDTree(points).query(small.vertices)
    return np.asarray(small.vertices), np.asarray(small.faces, np.int64), weights[nearest]


def locals_of(worlds, parents):
    """Each joint's local 4x4 from worlds (..., joints, 4, 4)."""
    local = worlds.copy()
    for joint, parent in enumerate(parents):
        if parent >= 0:
            local[..., joint, :, :] = np.linalg.inv(worlds[..., parent, :, :]) @ worlds[..., joint, :, :]
    return local


def chained(local, parents):
    """Worlds from each joint's local 4x4."""
    worlds = local.copy()
    for joint, parent in enumerate(parents):
        if parent >= 0:
            worlds[..., joint, :, :] = worlds[..., parent, :, :] @ local[..., joint, :, :]
    return worlds


def turned(start, end, parents, count):
    """`count` worlds turning from `start` to `end` (worlds), eased (smoothstep), the last at `end`."""
    one, two = locals_of(start, parents), locals_of(end, parents)
    shares = np.arange(1, count + 1) / count
    shares = shares * shares * (3.0 - 2.0 * shares)
    out = np.repeat(one[None], count, axis=0)
    for joint in range(len(parents)):
        rotations = Rotation.from_matrix(np.stack([one[joint, :3, :3], two[joint, :3, :3]]))
        out[:, joint, :3, :3] = Slerp([0.0, 1.0], rotations)(shares).as_matrix()
        out[:, joint, :3, 3] = one[joint, :3, 3] * (1 - shares[:, None]) + two[joint, :3, 3] * shares[:, None]
    return chained(out, parents)


def skinned(points, weights, worlds, bind):
    """Linear blend skinning of `points` for every frame of `worlds`."""
    moves = worlds @ np.linalg.inv(bind)[None]
    homogeneous = np.c_[points, np.ones(len(points))]
    return np.einsum("pj,fjab,pb->fpa", weights, moves, homogeneous)[..., :3]


def below(joint, parents):
    """`joint` and every joint under it."""
    found = [joint]
    for child, parent in enumerate(parents):
        if parent in found and child not in found:
            found.append(child)
    return found


def arms_turned_out(worlds, names, parents, degrees):
    """The clip's worlds with each arm (its Arm joint and all under it) turned `degrees` (one for the clip, or one a
    frame) out about the body's forward axis (glTF z) round its shoulder (the Arm joint), the hand moving away from
    the body's middle."""
    angles = np.radians(np.broadcast_to(np.asarray(degrees, float), worlds.shape[:-3]))
    turned_worlds = worlds.copy()
    for side, outward in (("Left", 1.0), ("Right", -1.0)):
        arm = names.index(f"{side}Arm")
        hand = names.index(f"{side}Hand")
        for sign in (1.0, -1.0):
            turn = np.broadcast_to(np.eye(4), angles.shape + (4, 4)).copy()
            cos, sin = np.cos(angles * sign), np.sin(angles * sign)
            turn[..., 0, 0], turn[..., 0, 1], turn[..., 1, 0], turn[..., 1, 1] = cos, -sin, sin, cos
            pivot = worlds[..., arm, :3, 3]
            moved = worlds[..., below(arm, parents), :, :].copy()
            moved[..., :3, 3] -= pivot[..., None, :]
            moved = turn[..., None, :, :] @ moved
            moved[..., :3, 3] += pivot[..., None, :]
            if outward * (moved[..., below(arm, parents).index(hand), 0, 3] - worlds[..., hand, 0, 3]).mean() > 0:
                turned_worlds[..., below(arm, parents), :, :] = moved
                break
    return turned_worlds


def arm_gaps(points, weights, names, worlds, bind):
    """Each frame's least gap (m) of `worlds` between the arms' and hands' skin past ARMPIT_M off the shoulder joints
    and the trunk's and legs' (each point by its strongest joint)."""
    strongest = weights.argmax(1)
    arm = np.isin(strongest, [names.index(f"{side}{part}") for side in ("Left", "Right")
                              for part in ("Arm", "ForeArm", "Hand")])
    shoulders = bind[[names.index("LeftArm"), names.index("RightArm")], :3, 3]
    arm &= cKDTree(shoulders).query(points)[0] > ARMPIT_M  # the armpit's fold is skin joining skin, never a gap
    trunk = np.isin(strongest, [names.index(name) for name in ("Spine1", "Spine2", "Chest", "Hips", "LeftLeg",
                                                               "RightLeg")])
    kept = arm | trunk
    frames = skinned(points[kept], weights[kept], worlds, bind)
    return np.array([cKDTree(frame[trunk[kept]]).query(frame[arm[kept]])[0].min() for frame in frames])


def cleared(clip_worlds, points, weights, skeleton, arms_clear_m, closes=False):
    """Each frame's turn out at the shoulders (degrees, up to ARMS_OUT_MOST): the least whole degrees that leave its
    arms `arms_clear_m` off the trunk and legs (`skeleton`: names, parents, bind), the most of it within SMOOTH_FRAMES
    then its mean there (round the seam when the clip `closes`): (the turns, each frame's gap they leave). Hanging
    2 mm off his thighs, his hands crushed the jacket between them as the arms came down from the A-pose; it tore at
    the armhole and slid off his shoulder (2026-11-30, c1). One turn for every clip, the walk's worst, held b's arms
    15 degrees out standing, 62.6 mm off his sides where 40 was asked (#223)."""
    names, parents, bind = skeleton
    need = np.full(len(clip_worlds), -1)
    for degrees in range(0, ARMS_OUT_MOST + 1):
        open_frames = np.flatnonzero(need < 0)
        if not len(open_frames):
            break
        gaps = arm_gaps(points, weights, names, arms_turned_out(clip_worlds[open_frames], names, parents, degrees),
                        bind)
        need[open_frames[gaps >= arms_clear_m]] = degrees
    if (need < 0).any():
        raise SystemExit(f"the arms need more than {ARMS_OUT_MOST} degrees out to clear {arms_clear_m} m")
    mode = "wrap" if closes else "nearest"
    turns = uniform_filter1d(maximum_filter1d(need.astype(float), SMOOTH_FRAMES, mode=mode), SMOOTH_FRAMES,
                             mode=mode)
    return turns, arm_gaps(points, weights, names, arms_turned_out(clip_worlds, names, parents, turns), bind)


def arms_clear(cloths):
    """The gap (m) the layers between an arm and its side need: on the sleeve and on the side, the drawn cloths
    (`sheet_bound.FABRIC`, under to over) each its drawn build (`sheet_bound.drawn_build`), each under another its
    stack besides (as `sheet_bound` lays a garment over one worn under it)."""
    one_side = sum(sheet_bound.drawn_build(cloth) + sheet_bound.FABRIC[cloth]["stack"] for cloth in cloths[:-1])
    return 2 * (one_side + sheet_bound.drawn_build(cloths[-1]))


def measured(document, blob, names, bind):
    """The body's measurements (garments.measured_body) off SOMA's own skin (part `suit`), its height off the whole
    with the head (SOMA is cut under the head at the chin)."""
    whole_points, whole_faces, whole_weights = body_mesh(document, blob, len(names), KEPT + ("own_head",))
    whole = garments.measured_body({"bind": whole_points, "faces": whole_faces, "weights": whole_weights,
                                    "names": np.asarray(names), "joints": bind})
    suit_points, suit_faces, suit_weights = body_mesh(document, blob, len(names), ("own_suit",))
    found = garments.measured_body({"bind": suit_points, "faces": suit_faces, "weights": suit_weights,
                                    "names": np.asarray(names), "joints": bind})
    found["head_l"] = whole["height"] - (found["height"] - found["head_l"])
    found["height"] = whole["height"]
    return found


def timeline(glb, out, cloths):
    """<out>/body.npz and <out>/measured.json for the body at `glb` (module docstring); the measurements."""
    arms_clear_m = arms_clear(cloths)
    document, blob, names, bind, parents = still_rig.skeleton_of(glb)
    points, faces, weights = body_mesh(document, blob, len(names))
    head_points, head_faces, head_weights = head_collider(document, blob, len(names))
    points, faces, weights = (np.r_[points, head_points], np.r_[faces, head_faces + len(points)],
                              np.r_[weights, head_weights])
    clips = {name: still_rig.clip_worlds(document, blob, next(found for found in document["animations"]
                                                                 if found["name"] == name), names, parents)
             for name in ("standing", "walking")}
    walking = clips["walking"]
    closes = np.abs(walking[-1] - walking[0]).max() < 1e-3
    cycle = walking[:-1] if closes else walking
    walks = WALKS if closes else 1  # a clip that does not close jumps at every seam: played once (garm80's jerks)
    standing_turn, standing_gap = cleared(clips["standing"][:1], points, weights, (names, parents, bind), arms_clear_m)
    walking_turn, walking_gap = cleared(cycle, points, weights, (names, parents, bind), arms_clear_m, closes)
    standing = arms_turned_out(clips["standing"][:1], names, parents, standing_turn)[0]
    cycle = arms_turned_out(cycle, names, parents, walking_turn)
    print(f"arms turned out {standing_turn[0]:.1f} degrees standing, {1000 * standing_gap.min():.1f} mm off the trunk "
          f"and legs; walking {walking_turn.min():.1f} to {walking_turn.max():.1f} degrees, "
          f"{1000 * walking_gap.min():.1f} mm")
    worlds = np.concatenate([bind[None], turned(bind, standing, parents, TURN), np.repeat(standing[None], REST, 0),
                             turned(standing, cycle[0], parents, BRIDGE)[:-1], np.tile(cycle, (walks, 1, 1, 1))])
    ease = np.arange(1, TURN + 1) / TURN
    ease = ease * ease * (3.0 - 2.0 * ease)
    bridge = np.arange(1, BRIDGE) / BRIDGE
    bridge = bridge * bridge * (3.0 - 2.0 * bridge)
    arms_out = np.concatenate([[0.0], standing_turn[0] * ease, np.repeat(standing_turn[0], REST),
                               standing_turn[0] + (walking_turn[0] - standing_turn[0]) * bridge,
                               np.tile(walking_turn, walks)])
    clip_start = 1 + TURN
    times = ["standing"] * REST + ["bridge"] * (BRIDGE - 1) + ["walking"] * (len(cycle) * walks)
    seconds = [0.0] * REST + [0.0] * (BRIDGE - 1) + list(np.tile(np.arange(len(cycle)) / 30.0, walks))
    cycles = [-1] * (REST + BRIDGE - 1) + list(np.repeat(np.arange(walks), len(cycle)))
    assert len(times) == len(worlds) - clip_start
    frames = skinned(points, weights, worlds, bind).astype(np.float32)
    body = {"bind": frames[0].astype(np.float64), "faces": faces, "weights": weights, "names": np.asarray(names),
            "joints": bind}
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "body.npz", **body, frames=frames, clip_start=np.array(clip_start),
                        worlds=worlds, parents=parents, clip=np.asarray(times), seconds=np.asarray(seconds),
                        cycle=np.asarray(cycles), shift=garments.centre(body), arms_out_deg=arms_out)
    found = measured(document, blob, names, bind)
    (out / "measured.json").write_text(json.dumps(found, indent=1))
    print("points", len(points), "faces", len(faces), "frames", len(frames), "cycle", len(cycle), "closes", closes,
          "height", round(float(np.ptp(points[:, 1])), 3), "floor", round(float(points[:, 1].min()), 4))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("glb", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--arms-layers", nargs="+", required=True,
                        help="the drawn cloths between an arm and its side, under to over (sheet_bound.FABRIC)")
    given = parser.parse_args()
    found = timeline(given.glb, given.out, given.arms_layers)
    print({key: round(value, 1) for key, value in found.items() if key in ("height", "bust", "waist", "hips",
                                                                             "arm_length", "shoulder_w")})
    print("BODY DONE")


if __name__ == "__main__":
    main()
