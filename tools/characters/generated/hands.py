"""A generated person's hands (#223): SOMA's fingers laid in a relaxed walking hand, and the fields the skin's hand
detail is drawn by (`blender_body.hand_detail`).

The clips rig holds no finger joints (its Hand carries the whole hand), so a hand stood as SOMA's T-pose laid it:
straight fingers in one rigid slab, a mannequin's (the hoodie man, 2026-12-01). SOMA's own template rig
(SOMA_template_rig.usda: its 78 joints' bind places and its skin weights on the mid points, the same points as
SOMA_neutral.npz's) gives each finger's joints and which points each holds. Each joint is carried onto the fitted body
by the similarity of the points round it (`joints_on`), and each finger is bent at its knuckles to its RELAXED degrees
about the axis square to it and to the back of the hand, the thumb turned at its base to rest beside the index (`bends`,
`curled`, linear blend skinning by SOMA's own weights). The bend is
baked into the body's bind, so the fingers ride the Hand joint through every clip.

The detail fields (`fields`), per hand point, linear over a face so the shader's thresholds draw crisp edges at the
pixel: (how far along the end bone from the last knuckle, in that bone's lengths: the nail; how much the point faces
the back of the hand, -1 the palm; its signed distance along the finger to the nearest knuckle, m: the creases) and
(the knuckles' and fingertips' redness, how much is finger, how much is hand).
"""
import numpy as np

from tools.characters.generated import head_swap

FINGERS = ("Thumb", "Index", "Middle", "Ring", "Pinky")
# Degrees each finger stands bent at its knuckles (the hand's, the middle's, the end's; the thumb's two), measured
# between its joints' lines about the finger's own axis: a relaxed walking hand, every finger gently curled, the index
# least but clearly bent, a little more toward the little finger (#223, 2026-12-01: added on SOMA's own rest bend, the
# index's knuckle in the palm stood 1 degree to the middle's 11, the ring's and little finger's middle knuckles 61 and
# 55, and the index read as pointing). Each knuckle is turned by what it lacks of this. One hand stands SIDE_SHARE as
# bent as the other, so the two never mirror.
RELAXED = {"Thumb": (22.0, 26.0), "Index": (26.0, 32.0, 24.0), "Middle": (29.0, 36.0, 25.0),
           "Ring": (32.0, 40.0, 27.0), "Pinky": (35.0, 44.0, 29.0)}
SIDE_SHARE = {"Left": 1.0, "Right": 0.9}
# The thumb rests beside the index: turned at its base so its tip lies by the index's middle bone, this share of the
# index's length out to the thumb's side (the two fingers' half widths and a little air) and PALM_SHARE of it toward
# the palm (SOMA's thumb stood 4.6 cm off the index, in front of the hand, and read as a pointing finger).
THUMB_GAP = 0.2
PALM_SHARE = 1.2
JOINT_REACH = 0.02  # m: the points round a joint (held by it or its parent) its place is carried by
HAND_HELD = 0.5  # a point is the hand's where the hand and its fingers hold this much of it
KNUCKLE_SPREAD = 0.006  # m: the redness round a knuckle's back
JOINT_FAR = 0.02  # m: a point's distance to its nearest knuckle, clipped
OFF_HAND = (-9.0, 0.0, JOINT_FAR)  # the first field off the hands: no nail, no side, no crease


def chain(side, finger):
    """The finger's joint names from the hand out (the thumb's base, its two knuckles and its end; a finger's base in
    the palm, its three knuckles and its end)."""
    parts = ("1", "2", "3", "End") if finger == "Thumb" else ("1", "2", "3", "4", "End")
    return [f"{side}Hand{finger}{part}" for part in parts]


def template(path):
    """SOMA's template rig: (its mid points in m, each joint's bind place in m by name, the mid points' weights as
    {joint name: weight per point})."""
    from pxr import Usd, UsdSkel
    stage = Usd.Stage.Open(str(path))
    mesh = next(prim for prim in stage.Traverse() if prim.GetName() == "c_skin_mid")
    points = np.asarray(mesh.GetAttribute("points").Get(), float) / 100.0
    indices = np.asarray(mesh.GetAttribute("primvars:skel:jointIndices").Get()).reshape(len(points), -1)
    shares = np.asarray(mesh.GetAttribute("primvars:skel:jointWeights").Get(), float).reshape(len(points), -1)
    held_by = [name.split("/")[-1] for name in mesh.GetAttribute("skel:joints").Get()]
    skeleton = UsdSkel.Skeleton(next(prim for prim in stage.Traverse() if prim.IsA(UsdSkel.Skeleton)))
    names = [name.split("/")[-1] for name in skeleton.GetJointsAttr().Get()]
    places = {name: np.asarray(matrix, float)[3, :3] / 100.0
              for name, matrix in zip(names, skeleton.GetBindTransformsAttr().Get())}
    weights = {}
    for column in range(indices.shape[1]):
        for number in np.unique(indices[:, column]):
            rows = indices[:, column] == number
            weights.setdefault(held_by[number], np.zeros(len(points)))[rows] += shares[rows, column]
    return points, places, weights


def parent_of(name):
    """A hand joint's parent: the one before it in its finger's chain, the hand for a chain's first."""
    for side in ("Left", "Right"):
        for finger in FINGERS:
            names = chain(side, finger)
            if name in names:
                return names[names.index(name) - 1] if names.index(name) else f"{side}Hand"
    return None


def joints_on(template_points, body_points, places, weights, names, reach=JOINT_REACH):
    """Each joint in `names` carried from the template onto the body: the similarity of the points within `reach` of
    it that it or its parent holds, applied to its place."""
    carried = {}
    for name in names:
        parent = parent_of(name)
        held = weights.get(name, 0.0) + (weights.get(parent, 0.0) if parent else 0.0)
        near = np.linalg.norm(template_points - places[name], axis=1) < reach
        chosen = np.flatnonzero(near & (np.asarray(held) > 0.2))
        if len(chosen) < 6:
            chosen = np.argsort(np.linalg.norm(template_points - places[name], axis=1))[:24]
        scale, rotation, translation = head_swap.similarity(template_points[chosen], body_points[chosen])
        carried[name] = head_swap.moved(places[name][None], scale, rotation, translation)[0]
    return carried


def turn_about(axis, degrees, centre):
    """The 4x4 turning `degrees` about `axis` (a unit vector) through `centre`."""
    angle = np.radians(degrees)
    cross = np.array([[0.0, -axis[2], axis[1]], [axis[2], 0.0, -axis[0]], [-axis[1], axis[0], 0.0]])
    rotation = np.eye(3) + np.sin(angle) * cross + (1.0 - np.cos(angle)) * cross @ cross
    move = np.eye(4)
    move[:3, :3] = rotation
    move[:3, 3] = centre - rotation @ centre
    return move


def back_of(joints, side):
    """The unit vector out of the back of the hand: square to the knuckles' line and the hand's length, on the side
    away from the thumb's tip (the thumb rests in front of the palm)."""
    across = joints[f"{side}HandIndex2"] - joints[f"{side}HandPinky2"]
    along = joints[f"{side}HandMiddle2"] - joints[f"{side}HandMiddle1"]
    normal = np.cross(along, across)
    normal /= np.linalg.norm(normal)
    thumb = joints[f"{side}HandThumbEnd"] - joints[f"{side}HandMiddle1"]
    return -normal if normal @ thumb > 0 else normal


def flexion(before, after, axis):
    """Degrees `after` (a bone's direction) stands bent from `before` (a unit vector square to `axis`) toward the palm,
    about `axis` (the turn's own: the back of the hand crossed with the finger)."""
    return float(np.degrees(np.arctan2(after @ np.cross(axis, before), after @ before)))


def bends(joints, side, relaxed=RELAXED, side_share=SIDE_SHARE):
    """Each finger's moves of the hand: {joint name: the 4x4 its points take}, each knuckle turned by what it lacks of
    its relaxed bend, compounded from the hand out about the finger's own axis (the back of the hand crossed with the
    finger), the thumb then rested beside the index (`thumb_rested`)."""
    back = back_of(joints, side)
    moves = {}
    for finger in FINGERS:
        names = chain(side, finger)
        knuckles = names[1:-1]
        along = joints[names[-1]] - joints[names[1]]
        axis = np.cross(back, along)
        axis /= np.linalg.norm(axis)
        moves[names[0]] = np.eye(4)
        total = np.eye(4)
        for number, (name, degrees) in enumerate(zip(knuckles, relaxed[finger])):
            before = joints[name] - joints[names[number]]
            after = joints[names[number + 2]] - joints[name]
            before_flat = before - (before @ axis) * axis
            rest = flexion(before_flat / np.linalg.norm(before_flat), after, axis)
            total = total @ turn_about(axis, degrees * side_share[side] - rest, joints[name])
            moves[name] = total
        moves[names[-1]] = total
    rested = thumb_rested(joints, moves, side)
    for name in chain(side, "Thumb"):
        moves[name] = rested @ moves[name]
    return moves


def thumb_rested(joints, moves, side, gap=THUMB_GAP, palm=PALM_SHARE):
    """The 4x4 turning the whole thumb about its base so its bent tip points at its rest beside the bent index's middle
    bone: THUMB_GAP of the index's length out to the thumb's side, PALM_SHARE of that toward the palm."""
    def bent(name):
        return (moves[name] @ np.r_[joints[name], 1.0])[:3]
    index = chain(side, "Index")
    length = sum(np.linalg.norm(joints[index[number + 1]] - joints[index[number]]) for number in range(1, 4))
    middle_bone = (bent(index[2]) + bent(index[3])) / 2
    finger = bent(index[3]) - bent(index[2])
    finger /= np.linalg.norm(finger)
    out = joints[index[1]] - joints[f"{side}HandMiddle2"]
    out -= (out @ finger) * finger
    out /= np.linalg.norm(out)
    back = back_of(joints, side)
    target = middle_bone + gap * length * (out - palm * back)
    base = joints[f"{side}HandThumb1"]
    tip = bent(f"{side}HandThumbEnd") - base
    wanted = target - base
    tip, wanted = tip / np.linalg.norm(tip), wanted / np.linalg.norm(wanted)
    axis = np.cross(tip, wanted)
    if np.linalg.norm(axis) < 1e-9:
        return np.eye(4)
    degrees = np.degrees(np.arctan2(np.linalg.norm(axis), tip @ wanted))
    return turn_about(axis / np.linalg.norm(axis), degrees, base)


def curled(points, weights, moves):
    """`points` with each joint's share of them moved by its move (linear blend skinning; the rest stays)."""
    homogeneous = np.c_[points, np.ones(len(points))]
    out = points.copy()
    for name, move in moves.items():
        share = weights.get(name)
        if share is None:
            continue
        out += share[:, None] * ((homogeneous @ move.T)[:, :3] - points)
    return out


def relaxed(body_points, template_points, places, weights):
    """The body's hands laid relaxed (module docstring): (the points, the carried joints after the bend, each finger
    joint's move)."""
    points = body_points.copy()
    joints, moves = {}, {}
    for side in ("Left", "Right"):
        names = [f"{side}Hand"] + [name for finger in FINGERS for name in chain(side, finger)]
        side_joints = joints_on(template_points, body_points, places, weights, names)
        side_moves = bends(side_joints, side)
        points = curled(points, weights, side_moves)
        for name, move in side_moves.items():
            side_joints[name] = (move @ np.r_[side_joints[name], 1.0])[:3]
        joints.update(side_joints)
        moves.update(side_moves)
    return points, joints, moves


def owner_of(weights, side, finger, count):
    """Each point's bone of the finger (0 none, 1 the first knuckle's, 2 the middle's, 3 the end's) by the joint
    holding most of it, and how much of it the finger's bones hold."""
    names = chain(side, finger)
    knuckles = names[1:-1]
    stack = np.stack([weights.get(name, np.zeros(count)) for name in knuckles]
                     + [weights.get(names[-1], np.zeros(count))])
    stack[-2] += stack[-1]
    stack = stack[:-1]
    held = stack.sum(0)
    return np.where(held > 0.0, stack.argmax(0) + 1, 0), held


def fields(points, weights, joints, moves, sides=("Left", "Right")):
    """The hand detail's fields on the hands' points (module docstring): (the points' numbers, the first field (k, 3),
    the second (k, 3))."""
    count = len(points)
    first = np.tile(np.asarray(OFF_HAND, float), (count, 1))
    second = np.zeros((count, 3))
    chosen = np.zeros(count, bool)
    for side in sides:
        hand_names = [f"{side}Hand"] + [name for finger in FINGERS for name in chain(side, finger)]
        hand = sum(weights.get(name, np.zeros(count)) for name in hand_names)
        mine = hand > HAND_HELD
        chosen |= mine
        second[mine, 2] = np.clip(hand[mine], 0.0, 1.0)
        back_rest = back_of(joints, side)
        knuckle_points = np.array([joints[name] for finger in FINGERS for name in chain(side, finger)[1:-1]])
        near = np.linalg.norm(points[mine][:, None] - knuckle_points[None], axis=2).min(1)
        redness = np.exp(-(near / KNUCKLE_SPREAD) ** 2)
        best = np.full(count, -1.0)
        for finger in FINGERS:
            names = chain(side, finger)
            owner, held = owner_of(weights, side, finger, count)
            on = mine & (owner > 0)
            if not on.any():
                continue
            ends = [joints[name] for name in names[1:]]
            lengths = np.array([np.linalg.norm(ends[number + 1] - ends[number]) for number in range(len(ends) - 1)])
            starts = np.r_[0.0, np.cumsum(lengths)]
            for bone in range(1, len(ends)):
                rows = on & (owner == bone)
                if not rows.any():
                    continue
                start, end = ends[bone - 1], ends[bone]
                axis = (end - start) / lengths[bone - 1]
                offset = points[rows] - start
                along = offset @ axis
                radial = offset - along[:, None] * axis
                back = moves[names[bone]][:3, :3] @ back_rest
                facing = (radial @ back) / np.maximum(np.linalg.norm(radial, axis=1), 1e-9)
                arc = starts[bone - 1] + along
                knuckle_arcs = starts[:-1]
                to_knuckle = arc[:, None] - knuckle_arcs[None]
                nearest = to_knuckle[np.arange(len(arc)), np.abs(to_knuckle).argmin(1)]
                nail = (arc - starts[-2]) / lengths[-1]
                share = held[rows]
                keep = share > best[rows]
                index = np.flatnonzero(rows)[keep]
                best[index] = share[keep]
                first[index] = np.c_[nail, facing, np.clip(nearest, -JOINT_FAR, JOINT_FAR)][keep]
                second[index, 1] = np.clip(share[keep], 0.0, 1.0)
        tip = np.clip((first[mine, 0] - 0.55) / 0.4, 0.0, 1.0)
        second[mine, 0] = np.maximum(redness * np.clip(first[mine, 1] + 0.2, 0.0, 1.0), tip)
    numbers = np.flatnonzero(chosen)
    return numbers, first[numbers], second[numbers]
