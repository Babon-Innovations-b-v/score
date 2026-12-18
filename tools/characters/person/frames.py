"""The walk's frame timeline every simulation and the render read (#223; a28's body_frames.py brought into the repo):
body.py's body.glb (its one skin, part `suit`, and a head part, `head`, cut down to HEAD_FACES for the cloth to meet
when the body has one), its skin at every frame of the run, and its measurements (garments.measured_body).

The run's frames (30 a second, the clips' rate): the bind (where the garments are placed), TURN frames turning to the
standing clip's first frame (local rotations slerped, translations eased), REST frames standing (the rest the stills
are drawn at), BRIDGE frames turning on to the walking clip's first frame, then the walking clip: WALKS times when it
closes, once when it does not (it walks in place; a clip that does not close would jump at every seam). Each clip's
arms are turned out at the shoulders the least that leaves them `arms_clear_m` off the trunk and legs (`cleared`; the
render turns them as much), after its legs, given `legs_clear_m`, are turned out at the hips at each frame the least
that leaves the thighs and shins that far apart there, eased over the frames round it (`legs_cleared`; the render
turns them as much at each frame it draws). clip_start is the
rest's first frame: the garment and hair runs record from there.

    python -m tools.characters.person.frames <body.glb> <out folder> --arms-clear <m> [--legs-clear <m>]

Writes <out>/body.npz (bind, faces, weights, names, joints, frames, clip_start, worlds, parents, clip, seconds,
cycle: each recorded frame's clip, its seconds in it and its walk cycle, shift, arms_out_deg, legs_out_deg: the
legs' turn at every frame of `worlds`, or one 0 when the legs are not turned) and
<out>/measured.json. Last line BODY DONE.
"""
import argparse
import json
import pathlib
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation, Slerp

from tools.characters import garments, skel_usd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "still_rig"))
import still_rig  # noqa: E402

TURN, REST, BRIDGE, WALKS = 60, 30, 30, 3
ARMS_OUT_MOST = 15
ARMPIT_M = 0.15  # arm skin this near its shoulder joint is the armpit's fold
LEGS_OUT_MOST = 6
LEGS_EASE_FRAMES = 4  # a frame's turn out at the hips is held this many frames either side and eased over as many
LEG_PARTS = ("Leg", "Shin")  # a leg's skin read for its gap to the other: its thigh's and shin's
INSIDE_REACH_M = 0.05  # a leg's point this near the other leg's skin and behind it (the way from that skin's nearest
INSIDE_SHARE = 0.5  # point to it at least this share of its length against that point's normal) lies inside it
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


def eased_shares(count):
    """`count` shares of the way from a start to an end, eased (smoothstep), the last 1."""
    shares = np.arange(1, count + 1) / count
    return shares * shares * (3.0 - 2.0 * shares)


def turned(start, end, parents, count):
    """`count` worlds turning from `start` to `end` (worlds), eased (`eased_shares`), the last at `end`."""
    one, two = locals_of(start, parents), locals_of(end, parents)
    shares = eased_shares(count)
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
    """The clip's worlds with each arm (its Arm joint and all under it) turned `degrees` out about the body's forward
    axis (glTF z) round its shoulder (the Arm joint), the hand moving away from the body's middle."""
    turned_worlds = worlds.copy()
    for side, outward in (("Left", 1.0), ("Right", -1.0)):
        arm = names.index(f"{side}Arm")
        hand = names.index(f"{side}Hand")
        for sign in (1.0, -1.0):
            angle = np.radians(degrees) * sign
            turn = np.eye(4)
            turn[:2, :2] = [[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]]
            pivot = worlds[..., arm, :3, 3]
            moved = worlds[..., below(arm, parents), :, :].copy()
            moved[..., :3, 3] -= pivot[..., None, :]
            moved = turn[None, None] @ moved if moved.ndim == 4 else turn[None] @ moved
            moved[..., :3, 3] += pivot[..., None, :]
            if outward * (moved[..., below(arm, parents).index(hand), 0, 3] - worlds[..., hand, 0, 3]).mean() > 0:
                turned_worlds[..., below(arm, parents), :, :] = moved
                break
    return turned_worlds


def arm_gap(points, weights, names, worlds, bind):
    """The least gap (m) over `worlds` between the arms' and hands' skin past ARMPIT_M off the shoulder joints and the
    trunk's and legs' (each point by its strongest joint)."""
    strongest = weights.argmax(1)
    arm = np.isin(strongest, [names.index(f"{side}{part}") for side in ("Left", "Right")
                              for part in ("Arm", "ForeArm", "Hand")])
    shoulders = bind[[names.index("LeftArm"), names.index("RightArm")], :3, 3]
    arm &= cKDTree(shoulders).query(points)[0] > ARMPIT_M  # the armpit's fold is skin joining skin, never a gap
    trunk = np.isin(strongest, [names.index(name) for name in ("Spine1", "Spine2", "Chest", "Hips", "LeftLeg",
                                                               "RightLeg")])
    least = np.inf
    for frame in skinned(points, weights, worlds, bind):
        least = min(least, float(cKDTree(frame[trunk]).query(frame[arm])[0].min()))
    return least


def legs_turned_out(worlds, names, parents, degrees):
    """The clip's worlds with each thigh (its Leg joint and all under it) turned `degrees` (one for every frame, or one
    a frame) out about the body's forward axis (glTF z) round its hip joint, the knee moving away from the body's
    middle, and its shin (its Shin joint and all under it) turned back as much round the knee: the shin and foot keep
    the clip's turn, moved out with the knee (the foot some 0.8 cm a degree out, where the whole leg turned moved it
    1.6)."""
    if not np.any(degrees):
        return worlds
    turned_worlds = worlds.copy()
    middle = (worlds[..., names.index("LeftLeg"), 0, 3] + worlds[..., names.index("RightLeg"), 0, 3]) / 2.0
    for side in ("Left", "Right"):
        hip, knee = names.index(f"{side}Leg"), names.index(f"{side}Shin")
        leg, shin = below(hip, parents), below(knee, parents)
        outward = np.sign((worlds[..., hip, 0, 3] - middle).mean())
        moved = about_z(worlds[..., leg, :, :], worlds[..., hip, :3, 3], outward * degrees)
        at = [leg.index(joint) for joint in shin]
        moved[..., at, :, :] = about_z(moved[..., at, :, :], moved[..., leg.index(knee), :3, 3], -outward * degrees)
        turned_worlds[..., leg, :, :] = moved
    return turned_worlds


def about_z(worlds, pivot, degrees):
    """Joint worlds (..., joints, 4, 4) turned `degrees` (one, or one a frame) about glTF z round `pivot` (..., 3), one
    pivot a frame."""
    angle = np.radians(degrees)
    turn = np.eye(4)
    if np.ndim(angle):  # one a frame: (frames, 1, 4, 4) over the frames' joints
        turn = np.tile(turn, (len(angle), 1, 1))
        turn[:, 0, 0], turn[:, 0, 1], turn[:, 1, 0], turn[:, 1, 1] = (np.cos(angle), -np.sin(angle), np.sin(angle),
                                                                    np.cos(angle))
        turn = turn[:, None]
    else:
        turn[:2, :2] = [[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]]
    moved = worlds.copy()
    moved[..., :3, 3] -= pivot[..., None, :]
    moved = turn @ moved
    moved[..., :3, 3] += pivot[..., None, :]
    return moved


def leg_gap(points, faces, weights, names, worlds, bind):
    """The least gap (m) over `worlds` between the left leg's skin and the right's (`leg_gaps`)."""
    return float(leg_gaps(points, faces, weights, names, worlds, bind).min())


def leg_gaps(points, faces, weights, names, worlds, bind):
    """The least gap (m) at each frame of `worlds` between the left leg's skin and the right's (each point by its
    strongest joint, its thigh or shin), less than nothing where one leg's skin passes into the other's: a point
    lying behind its nearest point of the other leg (against that point's normal, read off the whole skin round it)
    within INSIDE_REACH_M of it, as deep as it lies."""
    strongest = weights.argmax(1)
    sides = [np.isin(strongest, [names.index(f"{side}{part}") for part in LEG_PARTS]) for side in ("Left", "Right")]
    touching = faces[(sides[0] | sides[1])[faces].any(axis=1)]  # the legs' faces and the ring round them
    kept = np.zeros(len(points), bool)
    kept[touching.ravel()] = True
    number = np.full(len(points), -1)
    number[kept] = np.arange(kept.sum())
    left, right = sides[0][kept], sides[1][kept]
    gaps = []
    for frame in skinned(points[kept], weights[kept], worlds, bind):
        normals = vertex_normals(frame, number[touching])
        least = np.inf
        for mine, other in ((left, right), (right, left)):
            distance, nearest = cKDTree(frame[other]).query(frame[mine])
            behind = np.einsum("ij,ij->i", frame[mine] - frame[other][nearest], normals[other][nearest])
            inside = (behind < -INSIDE_SHARE * distance) & (distance < INSIDE_REACH_M)
            least = min(least, float(np.where(inside, -distance, distance).min()))
        gaps.append(least)
    return np.array(gaps)


def vertex_normals(points, faces):
    """Each point's normal: the sum of its faces' (area-weighted) normals, unit length."""
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    found = np.zeros_like(points)
    for corner in range(3):
        np.add.at(found, faces[:, corner], face_normals)
    return found / np.maximum(np.linalg.norm(found, axis=1, keepdims=True), 1e-12)


def legs_cleared(clip_worlds, points, faces, weights, skeleton, legs_clear_m, closes=False, ease=LEGS_EASE_FRAMES):
    """The turn out at the hips at each clip frame that leaves its thighs and shins `legs_clear_m` apart (`skeleton`:
    names, parents, bind; `legs_turned_out`): each frame's least whole degrees (up to LEGS_OUT_MOST) held `ease`
    frames either side and eased over as many (`legs_eased`; round the clip's seam when it `closes`), a frame left
    short given a degree more until none is: (degrees at each frame, the least gap they leave). The walk's legs close
    to under 8 degrees off straight down as each foot lands; on b's build (his thighs some 10.5 cm across their inner
    side off the bone, 13 to 15 cm under hip joints 22.6 cm apart) his thighs passed up to 1.46 cm into each other
    (`leg_gap`), and his trousers, pinched between them, blew at frame 262 (#223 12-18). Turned the most any frame
    needs at every frame (6 degrees), his feet stood 23 cm apart at the median against 14.1 as the clip has them; a
    frame needs 0 to 5 (2.3 at the mean)."""
    names, parents, bind = skeleton
    gaps = np.array([leg_gaps(points, faces, weights, names, legs_turned_out(clip_worlds, names, parents, degrees),
                              bind) for degrees in range(0, LEGS_OUT_MOST + 1)])
    met = gaps >= legs_clear_m
    if not met.any(axis=0).all():
        raise SystemExit(f"the legs need more than {LEGS_OUT_MOST} degrees out to clear {legs_clear_m} m")
    need = met.argmax(axis=0).astype(float)
    while True:
        degrees = legs_eased(need, ease, closes)
        gap = leg_gaps(points, faces, weights, names, legs_turned_out(clip_worlds, names, parents, degrees), bind)
        short = gap < legs_clear_m
        if not short.any():
            return degrees, float(gap.min())
        if (need[short] >= LEGS_OUT_MOST).any():
            raise SystemExit(f"the legs need more than {LEGS_OUT_MOST} degrees out to clear {legs_clear_m} m")
        need[short] += 1.0


def legs_eased(need, ease, closes):
    """Each frame's turn (degrees): the most `need`ed within `ease` frames of it, averaged over the `ease` frames either
    side, so no frame is turned less than it needs (every frame averaged holds its need) and the turn comes and goes
    over as many frames; read round the clip's seam when it `closes` (played again and again), else held at its ends."""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    mode = "wrap" if closes else "nearest"
    held = maximum_filter1d(need, size=2 * ease + 1, mode=mode)
    return uniform_filter1d(held, size=2 * ease + 1, mode=mode)


def cleared(clip_worlds, points, weights, skeleton, arms_clear_m):
    """The least turn out at the shoulders (whole degrees, up to ARMS_OUT_MOST) that leaves every clip frame's arms
    `arms_clear_m` off the trunk and legs (`skeleton`: names, parents, bind): (degrees, the gap it leaves). Hanging
    2 mm off his thighs, his hands crushed the jacket between them as the arms came down from the A-pose; it tore at
    the armhole and slid off his shoulder (2026-11-30, c1)."""
    names, parents, bind = skeleton
    for degrees in range(0, ARMS_OUT_MOST + 1):
        gap = arm_gap(points, weights, names, arms_turned_out(clip_worlds, names, parents, degrees), bind)
        if gap >= arms_clear_m:
            return degrees, gap
    raise SystemExit(f"the arms need more than {ARMS_OUT_MOST} degrees out to clear {arms_clear_m} m")


def legs_timed(still, walk, walks):
    """The legs' turn (degrees) at every frame of the timeline's worlds: none at the bind, eased to the standing
    frame's `still` as the body turns to it (`turned`), held at rest, eased to the walk's first frame's on the bridge,
    then the walk's `walk` (one a cycle frame) `walks` times."""
    return np.concatenate([[0.0], still * eased_shares(TURN), np.full(REST, still),
                           still + (walk[0] - still) * eased_shares(BRIDGE)[:-1], np.tile(walk, walks)])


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


def timeline(glb, out, arms_clear_m, legs_clear_m=None):
    """<out>/body.npz and <out>/measured.json for the body at `glb` (module docstring); the measurements."""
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
    standing = clips["standing"]
    legs = None
    if legs_clear_m is not None:  # every walking frame: the thighs meet for a few frames as each foot lands
        skeleton = (names, parents, bind)
        still, still_apart = legs_cleared(standing[:1], points, faces, weights, skeleton, legs_clear_m)
        walk, apart = legs_cleared(cycle, points, faces, weights, skeleton, legs_clear_m, closes=closes)
        standing, cycle = (legs_turned_out(standing, names, parents, float(still[0])),
                           legs_turned_out(cycle, names, parents, walk))
        legs = legs_timed(float(still[0]), walk, walks)
        print(f"legs turned out {still[0]:.2f} degrees at the hips standing ({1000 * still_apart:.1f} mm apart), "
              f"{walk.min():.2f} to {walk.max():.2f} walking ({walk.mean():.2f} at the mean, {1000 * apart:.1f} mm "
              f"apart)")
    sampled = np.concatenate([standing[:1], cycle[::3]])
    degrees, gap = cleared(sampled, points, weights, (names, parents, bind), arms_clear_m)
    standing = arms_turned_out(standing, names, parents, degrees)[0]
    cycle = arms_turned_out(cycle, names, parents, degrees)
    print(f"arms turned out {degrees} degrees at the shoulders: {1000 * gap:.1f} mm off the trunk and legs")
    worlds = np.concatenate([bind[None], turned(bind, standing, parents, TURN), np.repeat(standing[None], REST, 0),
                             turned(standing, cycle[0], parents, BRIDGE)[:-1], np.tile(cycle, (walks, 1, 1, 1))])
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
                        cycle=np.asarray(cycles), shift=garments.centre(body), arms_out_deg=np.array(float(degrees)),
                        legs_out_deg=np.array(0.0) if legs is None else legs)
    found = measured(document, blob, names, bind)
    (out / "measured.json").write_text(json.dumps(found, indent=1))
    print("points", len(points), "faces", len(faces), "frames", len(frames), "cycle", len(cycle), "closes", closes,
          "height", round(float(np.ptp(points[:, 1])), 3), "floor", round(float(points[:, 1].min()), 4))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("glb", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--arms-clear", type=float, required=True, help="the arms' least gap to the trunk (m)")
    parser.add_argument("--legs-clear", type=float, help="the legs' least gap to each other (m)")
    given = parser.parse_args()
    found = timeline(given.glb, given.out, given.arms_clear, given.legs_clear)
    print({key: round(value, 1) for key, value in found.items() if key in ("height", "bust", "waist", "hips",
                                                                             "arm_length", "shoulder_w")})
    print("BODY DONE")


if __name__ == "__main__":
    main()
