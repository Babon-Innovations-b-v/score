"""The walk's frame timeline every simulation and the render read (#223; a28's body_frames.py brought into the repo):
body.py's body.glb (its one skin, part `suit`, and a head part, `head`, cut down to HEAD_FACES for the cloth to meet
when the body has one), its skin at every frame of the run, and its measurements (garments.measured_body).

The run's frames (30 a second, the clips' rate): the bind (where the garments are placed), TURN frames turning to the
standing clip's first frame (local rotations slerped, translations eased), REST frames standing (the rest the stills
are drawn at), BRIDGE frames turning on to the walk's first frame, then the walk, looped as many times as the run's
frames need. The film starts at the walk's first frame (FILM_START, `film_start`): the cloth settles through the rest
and the bridge before it. The walk (`walk_loop`) is the walking clip's steady whole strides (`walk_cut`), from a frame
with both feet down, walked on the spot as on a belt (`on_the_belt`: the stance foot held, a steady pace taken off),
closed round (`closed`), its slow wander off a straight line taken off (`centred`), its pelvis's obliquity and tilt
brought to a plain walk's (`pelvis_calmed`, the legs turned to keep the ankles where they were), and its hips over the
standing frame's, so the bridge turns the body with no glide. Each clip frame's arms are turned at the shoulders the
least that leaves them `arms_clear_m` off the trunk and legs, in towards a relaxed hang where they have room, eased
over the frames round it (`arms_cleared`; the render draws the worlds as turned), after its legs, given
`legs_clear_m`, are turned out at the hips at each frame the least that leaves the thighs and shins that far apart
there, eased alike (`legs_cleared`; the render turns them as much at each frame it draws). clip_start is the rest's
first frame: the garment and hair runs record from there.

    python -m tools.characters.person.frames <body.glb> <out folder> --arms-clear <m> --run-frames <n> [--legs-clear <m>]

Writes <out>/body.npz (bind, faces, weights, names, joints, frames, clip_start, film_start, worlds, parents, clip,
seconds, cycle: each recorded frame's clip, its seconds in it and its walk cycle, shift, arms_out_deg: the arms' turn
at every frame of `worlds`, legs_out_deg: the legs', or one 0 when the legs are not turned) and
<out>/measured.json. Last line BODY DONE.
"""
import argparse
import json
import pathlib
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation, Slerp

from tools.characters import garments, posture, skel_usd
from tools.characters.person import peel

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "still_rig"))
import still_rig  # noqa: E402

TURN, REST, BRIDGE = 60, 30, 30
FILM_START = REST + BRIDGE - 1  # the film's first run frame (from clip_start on): the walk's first; the cloth settles
# through the rest and the bridge before it (c's film opened on a second standing still and a second turning to walk)
ARMS_OUT_MOST = 15
ARMS_EASE_FRAMES = 8  # a frame's turn out at the shoulders is held this many frames either side and eased over as many
GROUND_M = 0.015  # a foot whose Foot or ToeBase joint is this near that joint's lowest over the clip is on the floor
STEADY_SHARE = 0.06  # the walk's strides kept are each this near their median speed
OBLIQUITY_DEG = 4.5  # a plain walk's pelvic obliquity, half its range a stride (the sources below)
TILT_DEG = 2.0  # a plain walk's pelvic tilt, half its range a stride (the sources below)
# Whole ranges a stride in plain walking at the preferred speed, obliquity 8.4 and tilt 2.8 degrees
# (Kadaba, Ramakrishnan & Wootten 1990, J Orthop Res 8:383, 40 adults), 7.4 and 4.3 (Lewis et al. 2017, Anat Rec
# 300:633, doi:10.1002/ar.23552); the half ranges kept lie between them.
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
    """The clip's worlds with each arm (its Arm joint and all under it) turned `degrees` (one for every frame, or one a
    frame) out about the body's forward axis (glTF z) round its shoulder (the Arm joint), the hand moving away from
    the body's middle."""
    if not np.any(degrees):
        return worlds
    turned_worlds = worlds.copy()
    middle = (worlds[..., names.index("LeftArm"), 0, 3] + worlds[..., names.index("RightArm"), 0, 3]) / 2.0
    for side in ("Left", "Right"):
        arm = names.index(f"{side}Arm")
        outward = np.sign((worlds[..., arm, 0, 3] - middle).mean())
        turned_worlds[..., below(arm, parents), :, :] = about_z(worlds[..., below(arm, parents), :, :],
                                                                worlds[..., arm, :3, 3], outward * degrees)
    return turned_worlds


def arm_gaps(points, weights, names, worlds, bind):
    """The least gap (m) at each frame of `worlds` between the arms' and hands' skin past ARMPIT_M off the shoulder
    joints and the trunk's and legs' (each point by its strongest joint)."""
    strongest = weights.argmax(1)
    arm = np.isin(strongest, [names.index(f"{side}{part}") for side in ("Left", "Right")
                              for part in ("Arm", "ForeArm", "Hand")])
    shoulders = bind[[names.index("LeftArm"), names.index("RightArm")], :3, 3]
    arm &= cKDTree(shoulders).query(points)[0] > ARMPIT_M  # the armpit's fold is skin joining skin, never a gap
    trunk = np.isin(strongest, [names.index(name) for name in ("Spine1", "Spine2", "Chest", "Hips", "LeftLeg",
                                                               "RightLeg")])
    kept = arm | trunk
    arm, trunk = arm[kept], trunk[kept]
    return np.array([float(cKDTree(frame[trunk]).query(frame[arm])[0].min())
                     for frame in skinned(points[kept], weights[kept], worlds, bind)])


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
    names, parents, bind; `legs_turned_out`), as `cleared_turns` finds it (up to LEGS_OUT_MOST): (degrees at each
    frame, the least gap they leave). The walk's legs close to under 8 degrees off straight down as each foot lands;
    on b's build (his thighs some 10.5 cm across their inner side off the bone, 13 to 15 cm under hip joints 22.6 cm
    apart) his thighs passed up to 1.46 cm into each other (`leg_gap`), and his trousers, pinched between them, blew
    at frame 262 (#223 12-18). Turned the most any frame needs at every frame (6 degrees), his feet stood 23 cm apart
    at the median against 14.1 as the clip has them; a frame needs 0 to 5 (2.3 at the mean)."""
    names, parents, bind = skeleton
    return cleared_turns(lambda degrees: leg_gaps(points, faces, weights, names,
                                                  legs_turned_out(clip_worlds, names, parents, degrees), bind),
                         LEGS_OUT_MOST, legs_clear_m, closes, ease, "the legs")


def cleared_turns(gaps_of, most, clear_m, closes, ease, what, least=None):
    """Each frame's least whole degrees (from its `least`, one a frame, none given 0, up to `most`) whose least gap
    (`gaps_of(degrees)`: one gap a frame) is `clear_m`, held `ease` frames either side and eased over as many
    (`eased_turns`; round the clip's seam when it `closes`), a frame left short given a degree more until none is:
    (degrees at each frame, the least gap they leave). Refused when a frame needs more than `most`."""
    tried = np.arange(0 if least is None else int(np.min(least)), most + 1)
    gaps = np.array([gaps_of(float(degrees)) for degrees in tried])
    met = gaps >= clear_m
    if least is not None:
        met &= tried[:, None] >= np.asarray(least)[None]
    if not met.any(axis=0).all():
        raise SystemExit(f"{what} need more than {most} degrees out to clear {clear_m} m")
    need = tried[met.argmax(axis=0)].astype(float)
    while True:
        degrees = eased_turns(need, ease, closes)
        gap = gaps_of(degrees)
        short = gap < clear_m
        if not short.any():
            return degrees, float(gap.min())
        if (need[short] >= most).any():
            raise SystemExit(f"{what} need more than {most} degrees out to clear {clear_m} m")
        need[short] += 1.0


def eased_turns(need, ease, closes):
    """Each frame's turn (degrees): the most `need`ed within `ease` frames of it, averaged over the `ease` frames either
    side, so no frame is turned less than it needs (every frame averaged holds its need) and the turn comes and goes
    over as many frames; read round the clip's seam when it `closes` (played again and again), else held at its ends."""
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    mode = "wrap" if closes else "nearest"
    held = maximum_filter1d(need, size=2 * ease + 1, mode=mode)
    return uniform_filter1d(held, size=2 * ease + 1, mode=mode)


def over_trunk(outfit):
    """The names of a record's garments (`outfit`, under to over) worn over the trunk and arms: each whose `photo_fit`
    names its `trunk` or `sleeves`, or that the photo hides `under` one of those (a tee under a puffer, a hoodie under
    a jacket); a scarf (its `neck` alone) and trousers (their `legs`) are not."""
    found = []
    for garment in reversed(outfit):
        fit = garment.get("photo_fit", {})
        if fit.get("trunk") or fit.get("sleeves") or fit.get("under") in found:
            found.append(garment["name"])
    return found[::-1]


def arms_clearance(outfit):
    """The room (m) the arms keep off the trunk and legs (`arms_cleared`): what lies between arm skin and trunk skin
    where they meet, so the cloth passes there without being crushed. Each garment worn over the trunk (`over_trunk`)
    lies there twice, as sleeve and as body, each its drawn build (`sheet_bound.drawn_build` of its `drawn` cloth:
    how far its sheet's rest is laid under its drawn model), and each touching pair keeps the cloth run's contact
    thickness: an innermost sheet its particle radius (people_cloth.material_of's, half garments.THICKNESS_M) and the
    contact margin (garments.DRAPE's) off its skin, a sheet the run's self contact distance
    (`layered.contact_distance`) off the sheet beside it (2n - 1 such pairs for n garments a side). The 4 cm held
    before was no fabric's (2026-11-30, c1, set after a jacket tore where the hands crushed it): with it c's arms
    were turned out 7.4 to 10 degrees at every frame, her upper arms 26 and 31 degrees out as her film began and her
    hands 0.59 to 0.71 m apart, an A where a plain walk's hang some 0.52 apart (#223 12-19). `outfit`: a record's
    garments; (metres, the names worn over the trunk)."""
    from tools.characters.generated import layered, sheet_bound
    worn = over_trunk(outfit)
    if not worn:
        return 0.0, []
    skin = garments.THICKNESS_M / 2.0 + garments.DRAPE["contact"]["margin"]
    builds = sum(sheet_bound.drawn_build(garment["drawn"]) for garment in outfit if garment["name"] in worn)
    return 2.0 * skin + (2 * len(worn) - 1) * layered.contact_distance() + 2.0 * builds, worn


def arms_cleared(clip_worlds, points, weights, skeleton, arms_clear_m, closes=False, ease=ARMS_EASE_FRAMES):
    """The turn out at the shoulders at each clip frame that leaves its arms `arms_clear_m` off the trunk and legs
    (`skeleton`: names, parents, bind; `arms_turned_out`), as `cleared_turns` finds it (up to ARMS_OUT_MOST), turned
    in where the arms clear, never past the narrower arm hanging posture.ARM_HANG_DEGREES out (`posture.arms_out`):
    (degrees at each frame, the least gap they leave). Hanging 2 mm off his thighs, his hands crushed the jacket
    between them as the arms came down from the A-pose; it tore at the armhole and slid off his shoulder (2026-11-30,
    c1). One turn for the whole walk, the most its widest frame needed (11 degrees on c, on a clip already holding her
    upper arms 17 to 22 degrees out), held her arms out in an A at every frame: 33 degrees out from her side as the
    film began and her hands 0.64 to 0.75 m apart, against some 0.52 in a plain walk (#223 12-19)."""
    names, parents, bind = skeleton
    out = posture.arms_out(clip_worlds, names)
    least = np.minimum(0.0, np.ceil(posture.ARM_HANG_DEGREES - np.minimum(out["Left"], out["Right"])))
    return cleared_turns(lambda degrees: arm_gaps(points, weights, names,
                                                  arms_turned_out(clip_worlds, names, parents, degrees), bind),
                         ARMS_OUT_MOST, arms_clear_m, closes, ease, "the arms", least)


def timed(still, walk, walks):
    """A turn (degrees) at every frame of the timeline's worlds: none at the bind, eased to the standing frame's
    `still` as the body turns to it (`turned`), held at rest, eased to the walk's first frame's on the bridge, then the
    walk's `walk` (one a cycle frame) `walks` times."""
    return np.concatenate([[0.0], still * eased_shares(TURN), np.full(REST, still),
                           still + (walk[0] - still) * eased_shares(BRIDGE)[:-1], np.tile(walk, walks)])


def grounded(worlds, names):
    """Each foot on the floor at each frame (frames x 2, left then right): its Foot or ToeBase joint within GROUND_M
    of that joint's lowest over the clip."""
    found = []
    for foot in peel.FEET:
        heights = worlds[:, [names.index(joint) for joint in foot], 1, 3]
        found.append((heights - heights.min(axis=0) < GROUND_M).any(axis=1))
    return np.stack(found, axis=1)


def stride_marks(worlds, names, ahead):
    """The frames the left foot is furthest ahead of the hips along `ahead` (a floor direction): each the most within
    two frames either side and in the clip's top 30%, one a stride."""
    lead = (worlds[:, names.index("LeftFoot"), :3, 3] - worlds[:, names.index("Hips"), :3, 3]) @ ahead
    return [frame for frame in range(2, len(lead) - 2)
            if lead[frame] == lead[frame - 2:frame + 3].max() and lead[frame] > np.percentile(lead, 70)]


def steady_strides(marks, hips):
    """The longest run of whole strides (between `marks`) whose speeds (the carried `hips`' way along the floor over
    each stride) all lie within STEADY_SHARE of their median: (its first mark, its last). Kimodo's walk starts slow
    and slows again at its end (1.14 m/s, then 1.23 to 1.28, then 1.15 on c, #223 12-19); played whole and taken off
    as one straight line, her hips drifted 75 cm on the spot."""
    floor = hips[:, [0, 2]]
    speeds = np.array([np.linalg.norm(floor[end] - floor[start]) / (end - start)
                       for start, end in zip(marks[:-1], marks[1:])])
    best = None
    for first in range(len(speeds)):
        for last in range(first, len(speeds)):
            run = speeds[first:last + 1]
            if (np.abs(run - np.median(run)) <= STEADY_SHARE * np.median(run)).all() and (
                    best is None or marks[last + 1] - marks[first] > best[1] - best[0]):
                best = (marks[first], marks[last + 1])
    if best is None:
        raise SystemExit("the walking clip holds no whole stride")
    return best


def fitting_mark(marks, first_mark, last_mark, shift, length):
    """The last stride mark from `last_mark` back whose cut's end (`shift` frames past it, the cut starting that far
    past `first_mark`) lies within the clip's `length` frames with the two frames past it the closest pose is chosen from: strides
    are dropped off the end until one does. A clip that ends soon after its last steady stride (people-clips-made's
    5 s walk: its first both-feet-down frame 21 past the mark, its end 14 past the last) otherwise had no frame left
    to close on; a cut left with no whole stride raises."""
    kept = marks[marks.index(first_mark) + 1:marks.index(last_mark) + 1]
    while kept and kept[-1] + shift + 2 >= length:
        kept.pop()
    if not kept:
        raise SystemExit("the walking clip holds no whole stride")
    return kept[-1]


def walk_cut(worlds, names):
    """The walking clip's stretch of steady whole strides (`steady_strides`, its feet holding the floor, `peel.
    travel`), from its first frame with both feet down (so the bridge from standing turns feet on the floor into
    feet on the floor) to the frame that stands as it does a whole number of strides on (the closest pose, its joints
    off its hips, within two frames of as many frames past its last stride mark): (first, last, its strides)."""
    hips = names.index("Hips")
    carried = peel.carried(worlds, peel.travel(worlds, names))
    ahead = carried[-1, hips, :3, 3] - carried[0, hips, :3, 3]
    ahead[1] = 0.0
    marks = stride_marks(worlds, names, ahead / np.linalg.norm(ahead))
    first_mark, last_mark = steady_strides(marks, carried[:, hips, :3, 3])
    down = grounded(worlds, names).all(axis=1)
    first = first_mark + int(np.argmax(down[first_mark:]))
    last_mark = fitting_mark(marks, first_mark, last_mark, first - first_mark, len(worlds))
    off_hips = worlds[:, :, :3, 3] - worlds[:, hips:hips + 1, :3, 3]
    near = [frame for frame in range(last_mark + first - first_mark - 2, last_mark + first - first_mark + 3)
            if frame < len(worlds)]
    last = min(near, key=lambda frame: np.linalg.norm(off_hips[frame] - off_hips[first]))
    return first, last, marks.index(last_mark) - marks.index(first_mark)


def on_the_belt(worlds, names):
    """`worlds` walking on the spot as on a belt: carried forward so the stance foot holds the floor (`peel.travel`),
    then the steady way the hips went from the first frame to the last taken back off, frame by frame. The stance foot
    then moves back at one speed, the belt's; the hips keep each stride's own sway."""
    carried = peel.carried(worlds, peel.travel(worlds, names))
    hips = carried[:, names.index("Hips"), :3, 3]
    belt = (hips[-1] - hips[0]) / (len(worlds) - 1)
    belt[1] = 0.0
    return peel.carried(carried, -belt[None] * np.arange(len(worlds))[:, None])


def closed(worlds, parents):
    """The cut (its last frame standing as its first) as a loop: each joint's turn and place against its parent at
    the last frame brought onto the first's, an even share more each frame, the last frame dropped."""
    local = locals_of(worlds, parents)
    shares = np.linspace(0.0, 1.0, len(local))
    for joint in range(len(parents)):
        turns = Rotation.from_matrix(local[:, joint, :3, :3])
        miss = (turns[0] * turns[-1].inv()).as_rotvec()
        local[:, joint, :3, :3] = (Rotation.from_rotvec(shares[:, None] * miss) * turns).as_matrix()
        local[:, joint, :3, 3] += shares[:, None] * (local[0, joint, :3, 3] - local[-1, joint, :3, 3])
    return chained(local, parents)[:-1]


def pelvis_angles(worlds, names):
    """The pelvis's obliquity and tilt at each frame (degrees): the hip joints' line's rise off the floor (left up +),
    and the Hips-to-Spine1 line's lean ahead of upright (ahead the floor direction square to the hips' line); and the
    two axes they turn about (frames x 3 each: ahead, and the hips' line on the floor)."""
    across = worlds[:, names.index("LeftLeg"), :3, 3] - worlds[:, names.index("RightLeg"), :3, 3]
    level = across * [1.0, 0.0, 1.0]
    level /= np.linalg.norm(level, axis=1, keepdims=True)
    ahead = np.cross(level, [0.0, 1.0, 0.0])
    trunk = worlds[:, names.index("Spine1"), :3, 3] - worlds[:, names.index("Hips"), :3, 3]
    obliquity = np.degrees(np.arctan2(across[:, 1], np.einsum("fi,fi->f", across, level)))
    tilt = np.degrees(np.arctan2(np.einsum("fi,fi->f", trunk, ahead), trunk[:, 1]))
    return obliquity, tilt, ahead, level


def aligning(start, end):
    """The least turns (frames x 3 x 3) taking each frame's direction `start` onto `end`."""
    start = start / np.linalg.norm(start, axis=1, keepdims=True)
    end = end / np.linalg.norm(end, axis=1, keepdims=True)
    axis = np.cross(start, end)
    size = np.linalg.norm(axis, axis=1, keepdims=True)
    angle = np.arctan2(size[:, 0], np.einsum("fi,fi->f", start, end))
    return Rotation.from_rotvec(axis / np.maximum(size, 1e-12) * angle[:, None]).as_matrix()


def leg_reached(worlds, names, parents, side, hip):
    """`worlds` with the `side` leg's hip joint moved to `hip` (frames x 3) and its thigh and shin turned (two bones,
    the knee bent to the side the clip bends it) so its ankle stays where the clip has it, the foot's joints as the
    clip has them: (the worlds, how far each frame's ankle falls short, m: the foot then follows the leg)."""
    leg, knee, ankle = (names.index(f"{side}{part}") for part in ("Leg", "Shin", "Foot"))
    old_hip, old_knee, target = worlds[:, leg, :3, 3], worlds[:, knee, :3, 3], worlds[:, ankle, :3, 3]
    upper = np.linalg.norm(old_knee - old_hip, axis=1)
    lower = np.linalg.norm(target - old_knee, axis=1)
    reach = target - hip
    distance = np.linalg.norm(reach, axis=1)
    way = reach / distance[:, None]
    held = np.clip(distance, np.abs(upper - lower) + 1e-6, upper + lower - 1e-6)
    along = (upper ** 2 - lower ** 2 + held ** 2) / (2.0 * held)
    out = np.sqrt(np.maximum(upper ** 2 - along ** 2, 0.0))
    bend = old_knee - old_hip
    bend -= way * np.einsum("fi,fi->f", bend, way)[:, None]
    bend /= np.linalg.norm(bend, axis=1, keepdims=True)
    new_knee = hip + way * along[:, None] + bend * out[:, None]
    new_ankle = hip + way * held[:, None]
    moved = worlds.copy()
    moved[:, leg, :3, :3] = aligning(old_knee - old_hip, new_knee - hip) @ worlds[:, leg, :3, :3]
    moved[:, leg, :3, 3] = hip
    moved[:, knee, :3, :3] = aligning(target - old_knee, new_ankle - new_knee) @ worlds[:, knee, :3, :3]
    moved[:, knee, :3, 3] = new_knee
    for joint in below(ankle, parents):
        moved[:, joint, :3, 3] += new_ankle - target
    return moved, distance - held


def pelvis_calmed(worlds, names, parents):
    """The loop's pelvis brought to a plain walk's swing: its obliquity and its tilt each scaled about their means
    over the loop so their half range is OBLIQUITY_DEG and TILT_DEG (left as they are when less), turned round the
    Hips joint; the trunk keeps its turn in the world (carried only by the Hips' move) and each leg is turned to keep
    its ankle where the clip has it (`leg_reached`), so the feet hold the floor as they did: (the worlds, the
    furthest a grounded ankle falls short, m). Kimodo's walk drops each hip +-10 to 11 degrees a stride (+-4 to 5 in
    plain walking) and tilts +-2.6 to 3.4 (+-2), the same on a, b and c (#223 12-19): the owner saw too much swing of
    the hips."""
    hips, spine = names.index("Hips"), names.index("Spine1")
    if parents[spine] != hips or any(parents[names.index(f"{side}Leg")] != hips for side in ("Left", "Right")):
        raise SystemExit("the pelvis is calmed only on a skeleton whose trunk and legs hang off the Hips")
    obliquity, tilt, ahead, level = pelvis_angles(worlds, names)
    shares = [min(1.0, most / max(np.ptp(angles) / 2.0, 1e-9)) for angles, most in ((obliquity, OBLIQUITY_DEG),
                                                                                     (tilt, TILT_DEG))]
    turns = (Rotation.from_rotvec(level * np.radians((shares[1] - 1.0) * (tilt - tilt.mean()))[:, None])
             * Rotation.from_rotvec(ahead * np.radians((shares[0] - 1.0) * (obliquity - obliquity.mean()))[:, None]))
    turn = turns.as_matrix()
    pivot = worlds[:, hips, :3, 3]
    moved = worlds.copy()
    moved[:, hips, :3, :3] = turn @ worlds[:, hips, :3, :3]
    trunk = worlds[:, spine, :3, 3] - pivot
    for joint in below(spine, parents):
        moved[:, joint, :3, 3] += np.einsum("fij,fj->fi", turn, trunk) - trunk
    down = grounded(worlds, names)
    short = 0.0
    for number, side in enumerate(("Left", "Right")):
        leg = names.index(f"{side}Leg")
        hip = pivot + np.einsum("fij,fj->fi", turn, worlds[:, leg, :3, 3] - pivot)
        moved, missed = leg_reached(moved, names, parents, side, hip)
        short = max(short, float(np.max(missed[down[:, number]], initial=0.0)))
    return moved, short


def centred(loop, names, strides):
    """The loop's every joint moved along the floor by its hips' way off their mean averaged over a stride round each
    frame (read round the seam): each stride's own sway kept, the walk's slow wander off a straight line taken off (c's
    clip drifted 5.9 cm to the side and back over its four steady strides)."""
    from scipy.ndimage import uniform_filter1d
    hips = loop[:, names.index("Hips"), :3, 3]
    wander = uniform_filter1d(hips, size=int(round(len(loop) / strides)), axis=0, mode="wrap") - hips.mean(axis=0)
    wander[:, 1] = 0.0
    moved = loop.copy()
    moved[:, :, :3, 3] -= wander[:, None]
    return moved


def walk_loop(walking, standing_first, names, parents):
    """The walking clip as one steady loop on the spot (`walk_cut`, `on_the_belt`, `closed`, `centred`), its pelvis
    calmed (`pelvis_calmed`), its hips over the standing frame's on the floor at its first frame, so the bridge turns
    the body with no glide (35 cm on c, #223 12-19): the loop's worlds."""
    first, last, strides = walk_cut(walking, names)
    loop = centred(closed(on_the_belt(walking[first:last + 1], names), parents), names, strides)
    loop, short = pelvis_calmed(loop, names, parents)
    hips = names.index("Hips")
    over = standing_first[hips, :3, 3] - loop[0, hips, :3, 3]
    over[1] = 0.0
    loop[:, :, :3, 3] += over
    obliquity, tilt, _, _ = pelvis_angles(loop, names)
    print(f"walk cut to clip frames {first} to {last} ({strides} strides, {len(loop)} frames a loop), pelvis "
          f"+-{np.ptp(obliquity) / 2:.1f} degrees oblique, +-{np.ptp(tilt) / 2:.1f} tilted, grounded ankles "
          f"{1000 * short:.1f} mm short")
    return loop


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


def timeline(glb, out, arms_clear_m, run_frames, legs_clear_m=None):
    """<out>/body.npz and <out>/measured.json for the body at `glb` (module docstring); the measurements."""
    document, blob, names, bind, parents = still_rig.skeleton_of(glb)
    points, faces, weights = body_mesh(document, blob, len(names))
    head_points, head_faces, head_weights = head_collider(document, blob, len(names))
    points, faces, weights = (np.r_[points, head_points], np.r_[faces, head_faces + len(points)],
                              np.r_[weights, head_weights])
    clips = {name: still_rig.clip_worlds(document, blob, next(found for found in document["animations"]
                                                                 if found["name"] == name), names, parents)
             for name in ("standing", "walking")}
    standing = clips["standing"]
    cycle = walk_loop(clips["walking"], standing[0], names, parents)
    walks = max(1, int(np.ceil((run_frames - FILM_START) / len(cycle))))  # as many loops as the run needs
    skeleton = (names, parents, bind)
    legs = None
    if legs_clear_m is not None:  # every walking frame: the thighs meet for a few frames as each foot lands
        still, still_apart = legs_cleared(standing[:1], points, faces, weights, skeleton, legs_clear_m)
        walk, apart = legs_cleared(cycle, points, faces, weights, skeleton, legs_clear_m, closes=True)
        standing, cycle = (legs_turned_out(standing, names, parents, float(still[0])),
                           legs_turned_out(cycle, names, parents, walk))
        legs = timed(float(still[0]), walk, walks)
        print(f"legs turned out {still[0]:.2f} degrees at the hips standing ({1000 * still_apart:.1f} mm apart), "
              f"{walk.min():.2f} to {walk.max():.2f} walking ({walk.mean():.2f} at the mean, {1000 * apart:.1f} mm "
              f"apart)")
    still, still_gap = arms_cleared(standing[:1], points, weights, skeleton, arms_clear_m)
    walk, gap = arms_cleared(cycle, points, weights, skeleton, arms_clear_m, closes=True)
    standing = arms_turned_out(standing, names, parents, float(still[0]))[0]
    cycle = arms_turned_out(cycle, names, parents, walk)
    print(f"arms turned out {still[0]:.2f} degrees at the shoulders standing ({1000 * still_gap:.1f} mm off the trunk "
          f"and legs), {walk.min():.2f} to {walk.max():.2f} walking ({walk.mean():.2f} at the mean, {1000 * gap:.1f} mm)")
    worlds = np.concatenate([bind[None], turned(bind, standing, parents, TURN), np.repeat(standing[None], REST, 0),
                             turned(standing, cycle[0], parents, BRIDGE)[:-1], np.tile(cycle, (walks, 1, 1, 1))])
    clip_start = 1 + TURN
    times = ["standing"] * REST + ["bridge"] * (BRIDGE - 1) + ["walking"] * (len(cycle) * walks)
    seconds = [0.0] * REST + [0.0] * (BRIDGE - 1) + list(np.tile(np.arange(len(cycle)) / 30.0, walks))
    cycles = [-1] * (REST + BRIDGE - 1) + list(np.repeat(np.arange(walks), len(cycle)))
    assert len(times) == len(worlds) - clip_start and times[FILM_START] == "walking" != times[FILM_START - 1]
    frames = skinned(points, weights, worlds, bind).astype(np.float32)
    body = {"bind": frames[0].astype(np.float64), "faces": faces, "weights": weights, "names": np.asarray(names),
            "joints": bind}
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "body.npz", **body, frames=frames, clip_start=np.array(clip_start),
                        film_start=np.array(FILM_START), worlds=worlds, parents=parents, clip=np.asarray(times),
                        seconds=np.asarray(seconds), cycle=np.asarray(cycles), shift=garments.centre(body),
                        arms_out_deg=timed(float(still[0]), walk, walks),
                        legs_out_deg=np.array(0.0) if legs is None else legs)
    found = measured(document, blob, names, bind)
    (out / "measured.json").write_text(json.dumps(found, indent=1))
    print("points", len(points), "faces", len(faces), "frames", len(frames), "cycle", len(cycle), "walks", walks,
          "height", round(float(np.ptp(points[:, 1])), 3), "floor", round(float(points[:, 1].min()), 4))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("glb", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--arms-clear", type=float, required=True, help="the arms' least gap to the trunk (m)")
    parser.add_argument("--legs-clear", type=float, help="the legs' least gap to each other (m)")
    parser.add_argument("--run-frames", type=int, required=True, help="the run's frames from clip_start (the record's "
                        "Newton frames): the walk loops as many times as they need")
    given = parser.parse_args()
    found = timeline(given.glb, given.out, given.arms_clear, given.run_frames, given.legs_clear)
    print({key: round(value, 1) for key, value in found.items() if key in ("height", "bust", "waist", "hips",
                                                                             "arm_length", "shoulder_w")})
    print("BODY DONE")


if __name__ == "__main__":
    main()
