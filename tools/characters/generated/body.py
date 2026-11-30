"""A generated person's naked body with the route's own head (#223, the clean foundation's layer 1): SOMA's body fitted
inside the full-person TRELLIS.2 model, soft tissue added from it, SOMA's own hands and feet, and the head step's
mended head welded to SOMA's neck with shared weights. Nothing of the person's shell is drawn: it is the reference the
body is fitted into.

    python -m tools.characters.generated.body <name> <person.glb> <labels.npz> <head out> <out> [--cut-depth <bh>]

<person.glb> is the A-pose full-person TRELLIS.2 model and <labels.npz> its faces' labels (the clean-scan gate 2's
SAM 3 + GeoSAM2 labeller: `face_label` per face, `label_names`); <head out> is head.py's folder (head.glb, eyes,
lids, skin). The person's dressed skeleton is person.PEOPLE's.

The steps (plain numpy and trimesh on the processor; a minute or two, under 3 GB):
1. The skeleton is the dressed body's (`still_rig.skeleton_of`), each arm turned into the model's sleeve
   (`still_rig.arms_turned`); the model is stood at the body's height over its hips (`still_rig.stood_at`).
2. SOMA's mid detail (SOMA_neutral.npz: 18056 points, its 128 shape directions) is laid on that bind: each clips-rig
   joint's rigid move from SOMA's T-pose mean (its low detail points are the clips rig's) found by Procrustes on the
   points it holds most (`joint_moves`), blended by SOMA's own weights carried onto the mid points (`mid_weights`).
3. Its shape (`shape_fitted`): the first SHAPES shape numbers (in standard deviations) by ICP and linear least
   squares. Skin pulls the body onto it, a garment pulls it to its fabric's EASE under it with a weight by how tight
   it is (KINDS), and every garment bounds it from outside (a body point past a garment less LEAST_CLEAR is pushed
   in); the hands, feet and head pull nothing. The joints' rings keep their middles (`joint_rings`: a shape number
   that would lengthen a bone off the skeleton is held), and a prior holds each number near SOMA's mean.
4. Soft tissue (`soft_tissue`): what the shape numbers cannot reach, along SOMA's normals, from skin and tight
   garments only (less their EASE), smoothed over TISSUE_SMOOTH rounds, clamped to TISSUE_MOST and never past any
   garment less LEAST_CLEAR; none at the hands, feet and head or under loose cloth.
5. The head (`head_placed`): head.glb's mended head (made from the bare-neck close-up: its neck and shoulders bare
   skin, no hood or collar) scaled, turned and moved onto the model's head by head_swap's scale-scanned two-way
   trimmed ICP. Its piece (`head_piece`): its faces over the cut, CUT_UNDER_COLLAR under the full model's collar line
   in front (`collar_line`; or --cut-depth under the crown, in heights) rising CUT_RISE to the nape (`cut_height`),
   within NECK_REACH of the neck under the chin (the close-up's cropped shoulders go), the largest piece. SOMA's faces
   the head covers go (`covered`: a ray out along the face's normal meets the head within COVER_REACH), all but those
   within UNDER_EDGE of the head's edge, so SOMA's neck runs on under it; the head's edge is laid on SOMA's surface
   (`eased_onto`), the head round it eased after it over EASE_BAND. (A strip zipped between the two edges by their
   turn round the neck tore into fans and slivers across the face.)
6. The weights (`head_weights`): SOMA's own on its body; on the head, SOMA's at the head's edge (read at the edge
   point's place on SOMA's surface, so the head's edge and the body under it carry one weight), eased to the Head joint alone up to the
   chin (`head_swap.chin_over_cut`).
7. The neck's paint (`neck_tile`): the head's faces under the chin take ONE UV tile (unrolled round the neck, its
   rows the height over the edge), baked from the head's own paint at each texel's surface point (the many-island
   atlas wrapped the neck onto face pixels and mottled it). The body's skin is the neck's own at its foot
   (`edge_skin`), and the tile eases to it over the last TONE_BAND only (`toned_down`).

Writes <out>/body.glb (the dressed skeleton and clips, the body as still_rig's OUTFIT node: parts `suit` the body,
`head` the head, `helmet` the neck's tile; every weight in its four strongest), <out>/body.npz (the head's
placement, its points in the head model's frame, the neck tile, the stride's times), <out>/neck.png and
<out>/body.json (the fit's measures).
"""
import argparse
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import csgraph
from scipy.spatial import cKDTree

from tools.characters.generated import head_swap, person

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "still_rig"))
import still_rig  # noqa: E402  (its own folder's imports: people/glb, maker/prop_rig)

SOMA = pathlib.Path.home() / ".cache/gemx-check/soma/SOMA_neutral.npz"
SHAPES = 24  # shape numbers fitted (standard deviations), the first by their eigenvalues
PRIOR = 0.004  # each shape number's pull to the mean (m of residual per standard deviation)
SHAPE_MOST = 3.0  # standard deviations
FIT_ROUNDS = 8
# Each label's fit: (its kind, the fabric's ease under its surface in m, its pull's weight). Skin pulls fully;
# a garment pulls to its ease with a weight by how close it lies (a loose overshirt little, a fleece more); hands,
# feet's shoes, hair and the beard pull nothing. Every garment bounds the body.
KINDS = {"head and neck": ("skin", 0.002, 1.0), "hands": ("none", 0.0, 0.0), "hair": ("none", 0.0, 0.0),
         "beard": ("none", 0.0, 0.0), "hoodie": ("tight", 0.012, 0.5), "hood": ("loose", 0.03, 0.0),
         "jacket body": ("loose", 0.03, 0.15), "left sleeve": ("loose", 0.025, 0.15),
         "right sleeve": ("loose", 0.025, 0.15), "trousers": ("loose", 0.015, 0.3), "shoes": ("shoe", 0.006, 0.0)}
LEAST_CLEAR = 0.004  # a body point at least this far inside any garment
# The bound is a weighted term, not a wall: made harder each round (to 9000), it drove every shape number to its limit
# to pull the shins and shoulders in, which stand out of the trousers and the overshirt by where the skeleton puts
# them (the legs 2 cm off the trousers' middles, the arms turned into the sleeves), not by the body's shape.
BOUND_WEIGHT = 4.0
RING_REACH = 0.07  # a joint's ring: SOMA points this near the joint, held by both bones' weights
RING_WEIGHT = 3.0
FREE_JOINTS = ("Hand", "Foot", "ToeBase", "ToeEnd", "Head", "HeadEnd", "Root")  # their points pull nothing
ARM_JOINTS = ("Arm", "ForeArm")  # nor do the arms': a loose sleeve says nothing of the arm in it (round 1: pulled and
# bounded by the overshirt's sleeves, the fit grew a lump over each elbow)
UNRINGED = ("Head", "HeadEnd", "Root", "ToeBase", "ToeEnd")  # joints whose ring holds nothing (the head is the head
# model's; held, a toe's small ring outweighed the body and held every shape number near the mean)
NORMAL_AGREE = 0.3  # a match counts only where the body's and the model's normals agree this much
MATCH_REACH = 0.08
TISSUE_MOST = 0.02
TISSUE_SMOOTH = 25
CUT_UNDER_CHIN = 0.003  # m under the head's chin (its beard's underside where it has one): the least cut
# The head brings its own bare neck (the bare-neck close-up, 2026-11-30): its cut lies CUT_UNDER_COLLAR under the full
# model's collar line in front (the lowest skin of the head and neck there, `collar_line`), rising CUT_RISE by the turn
# round the neck to its sides and back (the neck's base rises from the throat to the nape), and only within NECK_REACH
# of the neck's axis (the close-up's shoulders, cropped at its picture's sides, never come).
CUT_UNDER_COLLAR = 0.01
COLLAR_FRONT_M = 0.04  # the collar line is read this near the neck's front middle
NECK_REACH = 0.09
SHOULDER_UNDER_CHIN = 0.04  # over this under the chin the head is whole (the beard's underside reaches 10 cm out)
COVER_REACH = 0.06
UNDER_EDGE = 0.015  # the body runs on this far under the head's edge
EASE_MOST = 0.02  # an edge point is laid on the body only within this
LIE_OUT = 0.0005
FADE_BAND = 0.015
CUT_RISE = 0.05
CUT_FRONT_DEGREES = 45.0
EDGE_ROUNDS = 10
EASE_BAND = 0.035
NECK_TILE = (1024, 512)
TONE_BAND = 0.015  # the neck's tile eased to the body's skin over this much of its foot (m)
EDGE_SKIN_BAND = 0.03  # the body's skin is the tile's median over this much of its foot (m)


def soma_model(path=SOMA):
    """SOMA's neutral model in metres: (mean mid points at its T-pose, shape directions per standard deviation
    (shapes, points, 3), mid triangles, the low detail's mid point numbers, low triangles)."""
    model = np.load(path)
    mean = model["mean"].astype(float) / 100.0
    deviations = np.sqrt(model["eigenvalues"].astype(float))
    directions = model["shapedirs"].astype(float).reshape(len(deviations), -1, 3) * deviations[:, None, None] / 100.0
    return mean, directions, model["triangles"].astype(np.int64), model["lod_mid_to_low"].astype(np.int64), \
        model["triangles_low"].astype(np.int64)


def mid_weights(mean, low, low_faces, low_weights):
    """SOMA's weights on its mid points: each mid point's nearest place on the low surface (both at the mean's
    T-pose), the low triangle's corners' weights by its barycentric place."""
    surface = trimesh.Trimesh(mean[low], low_faces, process=False)
    places, _, triangles = trimesh.proximity.closest_point(surface, mean)
    shares = trimesh.triangles.points_to_barycentric(surface.triangles[triangles], places)
    shares = np.clip(shares, 0.0, None)
    shares /= shares.sum(1, keepdims=True)
    return np.einsum("pc,pcj->pj", shares, low_weights[low_faces[triangles]])


def rigid_fit(source, target):
    """The rotation and shift taking `source` onto `target` (least squares, no scale): a 4x4."""
    rotation = np.eye(3)
    if len(source) >= 3:
        _, rotation, _ = head_swap.similarity(source, target, scale=1.0)
    move = np.eye(4)
    move[:3, :3] = rotation
    move[:3, 3] = target.mean(0) - rotation @ source.mean(0)
    return move


def joint_moves(mean_low, posed_low, weights, parents, held=0.5):
    """Each joint's rigid move from SOMA's T-pose mean onto the posed low points: Procrustes on the points it holds
    over `held` (a joint holding too few takes its parent's), the mean first scaled to the posed body's height."""
    scale = np.ptp(posed_low[:, 1]) / np.ptp(mean_low[:, 1])
    moves = np.zeros((weights.shape[1], 4, 4))
    for joint in range(weights.shape[1]):
        mine = weights[:, joint] > held
        if mine.sum() >= 12:
            moves[joint] = rigid_fit(mean_low[mine] * scale, posed_low[mine])
        else:
            moves[joint] = np.nan
    for joint in range(weights.shape[1]):
        walk = joint
        while np.isnan(moves[joint]).any():
            walk = parents[walk]
            moves[joint] = moves[walk] if walk >= 0 else np.eye(4)
    scaled = np.diag([scale, scale, scale, 1.0])
    return moves @ scaled


def blended(points, weights, moves):
    """Linear blend skinning of `points` by `moves`."""
    homogeneous = np.c_[points, np.ones(len(points))]
    return np.einsum("pj,jab,pb->pa", weights, moves, homogeneous)[:, :3]


def turned(directions, weights, moves):
    """Shape directions (shapes, points, 3) turned as the skinning turns each point (its moves' blended 3x3)."""
    linear = np.einsum("pj,jab->pab", weights, moves[:, :3, :3])
    return np.einsum("pab,spb->spa", linear, directions)


def joint_rings(points, weights, bind, names, reach=RING_REACH):
    """Each kept joint's ring: the points within `reach` of it that it or its child holds (a list of index arrays,
    one per joint in `names`; empty for the free ones)."""
    rings = []
    for number, name in enumerate(names):
        near = np.linalg.norm(points - bind[number, :3, 3], axis=1) < reach
        held = weights[:, number] > 0.2
        free = any(name.endswith(part) for part in UNRINGED)
        rings.append(np.flatnonzero(near & held) if not free else np.zeros(0, int))
    return rings


def vertex_normals(points, faces):
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    found = np.zeros_like(points)
    for corner in range(3):
        np.add.at(found, faces[:, corner], face_normals)
    return found / np.maximum(np.linalg.norm(found, axis=1, keepdims=True), 1e-12)


class Reference:
    """The full-person model's surface where it pulls or bounds: points spread on its faces, each with its face's
    normal (turned outward from the body's middle: the shell is wound either way), its kind, ease and weight."""

    def __init__(self, mesh, labels, names, count=400000, seed=0):
        points, faces = trimesh.sample.sample_surface_even(mesh, count, seed=seed)
        label = labels[faces]
        normals = mesh.face_normals[faces]
        middle = points.mean(0)
        outward = (points - middle) * np.array([1.0, 0.0, 1.0])
        normals = np.where((np.einsum("ij,ij->i", normals, outward) < 0)[:, None], -normals, normals)
        kinds = np.array([KINDS.get(str(names[value - 1]), ("none", 0.0, 0.0)) if value > 0 else ("none", 0.0, 0.0)
                          for value in range(int(label.max()) + 1)], dtype=object)
        self.points, self.normals = points, normals
        self.kind = np.array([kinds[value][0] for value in label])
        self.ease = np.array([float(kinds[value][1]) for value in label])
        self.weight = np.array([float(kinds[value][2]) for value in label])
        self.cloth = np.isin(self.kind, ("tight", "loose", "shoe"))
        self.tree = cKDTree(points)


def matches(reference, points, normals, pulling):
    """Each pulling body point's target on the reference (its nearest point there, moved its ease in along that
    point's normal), its normal and weight; only where the normals agree and within MATCH_REACH."""
    distance, nearest = reference.tree.query(points)
    agree = np.einsum("ij,ij->i", normals, reference.normals[nearest]) > NORMAL_AGREE
    weight = reference.weight[nearest] * (pulling & agree & (distance < MATCH_REACH))
    target = reference.points[nearest] - reference.normals[nearest] * reference.ease[nearest, None]
    return target, reference.normals[nearest], weight


def outside(reference, points):
    """How far each body point stands outside the garment over it less LEAST_CLEAR (positive: too far out; a point
    whose nearest place on the model is not a garment's, a hand or a face, is never outside), and that garment
    point's normal."""
    _, nearest = reference.tree.query(points)
    depth = np.einsum("ij,ij->i", points - reference.points[nearest], reference.normals[nearest]) + LEAST_CLEAR
    return np.where(reference.cloth[nearest], depth, -np.inf), reference.normals[nearest]


def shape_fitted(base, directions, faces, weights, names, bind, reference, rounds=FIT_ROUNDS):
    """The shape numbers (standard deviations) whose body (base + directions . numbers) lies in the reference as the
    module's step 3 says, by rounds of matching and linear least squares; (numbers, points, record)."""
    free = np.isin(np.array(names)[weights.argmax(1)], [side + joint for side in ("", "Left", "Right")
                                                         for joint in FREE_JOINTS + ARM_JOINTS])
    rings = [ring for ring in joint_rings(base, weights, bind, names) if len(ring)]
    numbers = np.zeros(len(directions))
    points = base.copy()
    record = []
    for _ in range(rounds):
        normals = vertex_normals(points, faces)
        target, target_normals, weight = matches(reference, points, normals, ~free)
        depth, cloth_normals = outside(reference, points)
        depth[free] = -np.inf
        rows, values = [], []
        pulled = np.flatnonzero(weight > 0)
        # point to plane: n . (base + D c - target) = 0
        rows.append(np.sqrt(weight[pulled])[:, None] * np.einsum("pk,spk->ps", target_normals[pulled],
                                                                  directions[:, pulled]))
        values.append(-np.sqrt(weight[pulled]) * np.einsum("pk,pk->p", target_normals[pulled],
                                                            base[pulled] - target[pulled]))
        past = np.flatnonzero(depth > 0)
        bound = np.sqrt(BOUND_WEIGHT)
        rows.append(bound * np.einsum("pk,spk->ps", cloth_normals[past], directions[:, past]))
        values.append(-bound * (np.einsum("pk,pk->p", cloth_normals[past], base[past] - points[past]) + depth[past]))
        for ring in rings:
            rows.append(np.sqrt(RING_WEIGHT * len(ring)) * directions[:, ring].mean(1).T)
            values.append(np.zeros(3))
        rows.append(PRIOR * np.eye(len(numbers)) * np.sqrt(len(pulled)))
        values.append(np.zeros(len(numbers)))
        numbers = np.clip(np.linalg.lstsq(np.vstack(rows), np.concatenate(values), rcond=None)[0],
                          -SHAPE_MOST, SHAPE_MOST)
        points = base + np.einsum("s,spk->pk", numbers, directions)
        record.append({"pulled": int(len(pulled)), "past": int(len(past)),
                       "past_most_m": round(float(depth.max()), 4)})
    return numbers, points, record


def neighbours(faces, count):
    """The points' adjacency as a row-normalised sparse matrix (each row the mean of its neighbours)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    graph = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    graph = ((graph + graph.T) > 0).astype(float)
    return sparse.diags(1.0 / np.maximum(np.asarray(graph.sum(1)).ravel(), 1.0)) @ graph


def soft_tissue(points, faces, weights, names, reference, rounds=TISSUE_SMOOTH):
    """SOMA's points moved along their normals by what the shape numbers left (module step 4); (points, offsets)."""
    normals = vertex_normals(points, faces)
    free = np.isin(np.array(names)[weights.argmax(1)], [side + joint for side in ("", "Left", "Right")
                                                         for joint in FREE_JOINTS])
    target, target_normals, weight = matches(reference, points, normals, ~free)
    distance, nearest = reference.tree.query(points)
    tissue = np.isin(reference.kind[nearest], ("skin", "tight")) & (weight > 0)
    offsets = np.where(tissue, np.einsum("ij,ij->i", target - points, normals), 0.0)
    offsets = np.clip(offsets, 0.0, TISSUE_MOST)
    average = neighbours(faces, len(points))
    for _ in range(rounds):
        offsets = np.where(free, 0.0, average @ offsets)
    depth, _ = outside(reference, points + normals * offsets[:, None])
    offsets = offsets - np.clip(depth, 0.0, offsets)  # never past a garment: the tissue taken back, never more
    return points + normals * offsets[:, None], offsets


def nearest_function(points):
    tree = cKDTree(points)
    return lambda queries: tree.query(queries)[1]


def head_placed(head_points, target, height, scales=np.arange(0.40, 0.58, 0.01), seed=0):
    """head_swap's placement (`fitted`) on numpy: at each scale the head model stood crown on crown and centred, then a
    rigid two-way trimmed ICP of its part over the chin onto `target` (the model's head, hair and all); the least
    miss's scale fitted once more. (scale, rotation, translation, rms)."""
    rng = np.random.default_rng(seed)
    crown = float(target[:, 1].max())
    chin = crown - head_swap.HEAD_SPAN * height
    target = target[target[:, 1] > chin]
    target = target[rng.choice(len(target), min(head_swap.FIT_POINTS, len(target)), replace=False)]
    source = head_points[rng.choice(len(head_points), min(5 * head_swap.FIT_POINTS, len(head_points)), replace=False)]
    head_crown = float(head_points[:, 1].max())
    middle = np.median(target, axis=0)

    def held_of(placed):
        held = np.zeros(len(placed), bool)
        held[rng.permutation(np.flatnonzero(placed[:, 1] > chin))[:head_swap.FIT_POINTS]] = True
        return held

    def fit_at(scale, rounds):
        upper = source[source[:, 1] > head_crown - head_swap.HEAD_SPAN * height / scale]
        shift = np.array([middle[0] - scale * np.median(upper[:, 0]), crown - scale * head_crown,
                          middle[2] - scale * np.median(upper[:, 2])])
        return head_swap.trimmed_icp(source, target, (scale, np.eye(3), shift), nearest_function, held_of, rounds,
                                     free_scale=False)

    misses = np.array([fit_at(scale, head_swap.SCAN_ROUNDS)[3] for scale in scales])
    return fit_at(head_swap.lowest(scales, misses), head_swap.ICP_ROUNDS)


def largest_piece(faces, kept):
    """`kept` (faces) reduced to its largest edge-connected piece."""
    chosen = np.flatnonzero(kept)
    mesh = trimesh.Trimesh(vertices=np.zeros((faces.max() + 1, 3)), faces=faces[chosen], process=False)
    pieces = trimesh.graph.connected_components(mesh.face_adjacency, nodes=np.arange(len(chosen)))
    biggest = max(pieces, key=len)
    found = np.zeros(len(faces), bool)
    found[chosen[biggest]] = True
    return found


def cut_height(points, level, axis, rise=CUT_RISE, front=CUT_FRONT_DEGREES):
    """The cut's height under each point: `level` (under the collar line) within `front` degrees of the face's way
    round the head's `axis` (x, z), rising `rise` (smoothstep) by another `front` degrees to the sides and back, as
    the neck's base rises from the throat to the nape."""
    turn = np.degrees(np.abs(np.arctan2(points[:, 0] - axis[0], points[:, 2] - axis[1])))
    share = np.clip((turn - front) / front, 0.0, 1.0)
    return level + rise * share * share * (3.0 - 2.0 * share)


def head_piece(points, faces, level, axis, chin):
    """The head's faces kept: over the cut (`cut_height`) and, from SHOULDER_UNDER_CHIN under the `chin`'s level
    down, within NECK_REACH of the neck's `axis` (x, z) (the close-up's shoulders go), their largest piece (joined across the glTF's UV seams), its edge worn
    smooth (`edge_smoothed`). The bare-neck close-up has no cloth to drop."""
    middles = points[faces].mean(1)
    over = middles[:, 1] > cut_height(middles, level, axis)
    near = np.hypot(middles[:, 0] - axis[0], middles[:, 2] - axis[1]) < NECK_REACH
    held = over & (near | (middles[:, 1] > chin - SHOULDER_UNDER_CHIN))
    joined = welded(points, faces)[1]
    return largest_piece(joined, edge_smoothed(joined, largest_piece(joined, held)))


def collar_line(reference, axis, chin):
    """The full model's collar line in front: the lowest of its skin points (the head and neck's) under the chin
    within COLLAR_FRONT_M of the neck's front middle and in front of its `axis` (x, z)."""
    skin = reference.kind == "skin"
    middle = np.abs(reference.points[:, 0] - axis[0]) < COLLAR_FRONT_M
    front = reference.points[:, 2] > axis[1]
    found = reference.points[skin & middle & front & (reference.points[:, 1] < chin), 1]
    if not len(found):
        raise SystemExit("no skin under the chin in front: the collar line is not found")
    return float(found.min())


def welded(points, faces, reach=1e-7):
    """Points this close made one: (welded points, faces on them, each old point's welded number)."""
    keys = np.round(points / max(reach, 1e-12)).astype(np.int64)
    _, first, number = np.unique(keys, axis=0, return_index=True, return_inverse=True)
    return points[first], number.ravel()[faces], number.ravel()


def boundary_loops(faces):
    """Each open loop of `faces` as an ordered point list (edges used by one face, head to tail)."""
    directed = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    undirected = np.sort(directed, 1)
    _, inverse, counts = np.unique(undirected, axis=0, return_inverse=True, return_counts=True)
    following = {}
    for tail, head in directed[counts[inverse.ravel()] == 1]:
        following.setdefault(int(tail), []).append(int(head))
    loops, used = [], set()
    for start in list(following):
        for first in following[start]:
            if (start, first) in used:
                continue
            loop, tail, head = [start], start, first
            while (tail, head) not in used:
                used.add((tail, head))
                if head == start:
                    break
                loop.append(head)
                choices = [step for step in following.get(head, []) if (head, step) not in used]
                if not choices:
                    break
                tail, head = head, choices[0]
            loops.append(np.array(loop))
    return loops


def neck_loop(points, loops, axis):
    """The head's edge round the neck: of the loops that go round `axis` (x, z), the outermost (the shell's outer
    wall: TRELLIS.2's is two-walled)."""
    round_ = [loop for loop in loops if len(loop) > 8 and abs(full_turns(points, loop, axis)) > 0.5]
    if not round_:
        raise SystemExit("no open loop goes round the neck")
    return max(round_, key=lambda loop: np.hypot(points[loop, 0] - axis[0], points[loop, 2] - axis[1]).mean())


def full_turns(points, loop, axis):
    """How many times `loop` (closed) goes round `axis` (x, z)."""
    angles = np.arctan2(points[loop, 0] - axis[0], points[loop, 2] - axis[1])
    steps = np.diff(np.r_[angles, angles[0]])
    steps = (steps + np.pi) % (2 * np.pi) - np.pi
    return float(steps.sum() / (2 * np.pi))


def covered(points, faces, head_mesh, level, edge_points, reach=COVER_REACH):
    """Which body faces the head covers: over `level` less EASE_BAND, a ray out along the face's normal from its
    middle meets the head within `reach` (or the face lies a hand over the cut: the skull), and the face lies more
    than UNDER_EDGE from the head's edge (`edge_points`), so the body runs on under the head's edge."""
    middles = points[faces].mean(1)
    normals = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    over = np.flatnonzero(middles[:, 1] > level - EASE_BAND)
    hit = np.zeros(len(faces), bool)
    if len(over):
        locations, rays, _ = head_mesh.ray.intersects_location(middles[over] - normals[over] * 0.002, normals[over],
                                                               multiple_hits=False)
        near = np.linalg.norm(locations - middles[over][rays], axis=1) < reach
        hit[over[rays[near]]] = True
    hit |= middles[:, 1] > level + 0.12  # the skull, wholly inside the head
    clear, _ = cKDTree(edge_points).query(middles)
    return hit & (clear > UNDER_EDGE)


def along_surface(points, faces, edge, reach):
    """Each point's distance from the nearest of the `edge` points along the mesh's edges (inf past `reach`) and
    that edge point's number."""
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    lengths = np.linalg.norm(points[pairs[:, 0]] - points[pairs[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (pairs[:, 0], pairs[:, 1])), shape=(len(points), len(points)))
    distance, _, source = csgraph.dijkstra(graph, directed=False, indices=edge, limit=reach, min_only=True,
                                           return_predecessors=True)
    return distance, source


def edge_fade(points, faces, edge, band=FADE_BAND):
    """Each head point's share of the body's skin colour: whole at the edge, none `band` from it along the head
    (smoothstep): the head's own nape paint, lumpier and darker than the body's skin, drew its edge as a torn line."""
    distance, _ = along_surface(points, faces, edge, band)
    return np.where(np.isfinite(distance), head_swap.eased(np.nan_to_num(distance, posinf=band), band), 0.0)


def edge_smoothed(faces, kept, rounds=EDGE_ROUNDS):
    """`kept` (faces) with its ragged edge worn down: `rounds` times, every kept face with two or more open edges
    (a tooth, a one-face strip: the cloth labels' cut left flaps at the nape and behind the ears) let go."""
    for _ in range(rounds):
        chosen = np.flatnonzero(kept)
        sides = np.sort(np.concatenate([faces[chosen][:, [0, 1]], faces[chosen][:, [1, 2]],
                                        faces[chosen][:, [2, 0]]]), 1)
        _, inverse, counts = np.unique(sides, axis=0, return_inverse=True, return_counts=True)
        open_sides = (counts[inverse.ravel()] == 1).reshape(3, -1).sum(0)
        if not (open_sides >= 2).any():
            break
        kept[chosen[open_sides >= 2]] = False
    return kept


def eased_onto(points, faces, edge, surface, band=EASE_BAND, most=EASE_MOST):
    """The head's edge (`edge`, its points) laid on the body's `surface` LIE_OUT outside it, where it lies within
    `most` of it (an edge point farther, a lock of hair hanging off the neck, stays); the head's points within `band`
    of a laid edge point along the head's own surface follow its move eased (smoothstep) to none at `band` (along the
    surface: the shell's inner wall, a centimetre behind the outer, is far round it and stays). (points, which edge
    points were laid)."""
    places, gaps, triangles = trimesh.proximity.closest_point(surface, points[edge])
    laid_on = gaps < most
    targets = places + surface.face_normals[triangles] * LIE_OUT
    moves = np.where(laid_on[:, None], targets - points[edge], 0.0)
    distance, source = along_surface(points, faces, edge, band)
    reached = np.flatnonzero(np.isfinite(distance))
    nearest = np.searchsorted(np.sort(edge), source[reached])
    order = np.argsort(edge)
    out = points.copy()
    out[reached] += moves[order[nearest]] * head_swap.eased(distance[reached], band)[:, None]
    out[edge] = points[edge] + moves
    return out, laid_on


def barycentric_weights(surface, weights, places, triangles):
    """SOMA's weights at `places` on `surface`'s `triangles` (their corners' weights by barycentric share)."""
    shares = np.clip(trimesh.triangles.points_to_barycentric(surface.triangles[triangles], places), 0.0, None)
    shares /= shares.sum(1, keepdims=True)
    return np.einsum("pc,pcj->pj", shares, weights[surface.faces[triangles]])


def head_weights(edge_weights, heights, chin, head_joint):
    """The head's weights: at its edge (height 0) SOMA's (`edge_weights`, each point's nearest edge point's), eased
    (smoothstep) to the Head joint alone at the chin's height `chin` over the edge and above."""
    share = np.clip(heights / max(chin, 1e-6), 0.0, 1.0)
    share = (share * share * (3.0 - 2.0 * share))[:, None]
    alone = np.zeros_like(edge_weights)
    alone[:, head_joint] = 1.0
    return edge_weights * (1.0 - share) + alone * share


def neck_tile(points, faces, axis, heights, span, size=NECK_TILE):
    """The neck faces' one UV tile, unrolled round `axis` (x, z) from its back (u: the turn, v: each point's height
    over its nearest edge point, `heights`, over `span`: the edge on the tile's foot all round, though the cut rises
    to the nape): per corner (faces, 3, 2), the wrap's faces given u past 1."""
    angles = (np.arctan2(points[faces, 0] - axis[0], points[faces, 2] - axis[1]) + np.pi) / (2 * np.pi)
    wrap = np.ptp(angles, axis=1) > 0.5
    angles[wrap] = np.where(angles[wrap] < 0.5, angles[wrap] + 1.0, angles[wrap])
    return np.stack([angles * 0.98 + 0.01, 0.02 + 0.96 * np.clip(heights[faces] / max(span, 1e-6), 0, 1)], -1)


def tile_baked(corner_uv, source_uv, picture, size=NECK_TILE):
    """The tile's picture: each texel inside a face's tile triangle takes the head's own paint at the same
    barycentric place of that face's own atlas triangle (`source_uv`, per corner); (rows, columns, 4) with alpha the
    texels written, the rest bled from the written."""
    width, rows = size
    out = np.zeros((rows, width, 3))
    written = np.zeros((rows, width), bool)
    for face in range(len(corner_uv)):
        corners = np.c_[corner_uv[face, :, 0] * width, (1.0 - corner_uv[face, :, 1]) * rows]
        low = np.floor(corners.min(0)).astype(int)
        high = np.ceil(corners.max(0)).astype(int)
        across, down = np.meshgrid(np.arange(low[0], high[0] + 1), np.arange(low[1], high[1] + 1))
        centres = np.c_[across.ravel() + 0.5, down.ravel() + 0.5]
        matrix = np.c_[corners[1] - corners[0], corners[2] - corners[0]]
        if abs(np.linalg.det(matrix)) < 1e-12:
            continue
        local = np.linalg.solve(matrix, (centres - corners[0]).T).T
        shares = np.c_[1 - local.sum(1), local]
        inside = (shares > -0.02).all(1)
        if not inside.any():
            continue
        places = shares[inside] @ source_uv[face]
        colour = still_rig.bilinear(picture, places)
        columns = across.ravel()[inside] % width
        lines = np.clip(down.ravel()[inside], 0, rows - 1)
        out[lines, columns] = colour
        written[lines, columns] = True
    return still_rig.bled(out, written), written


def tile_heights(rows, span):
    """Each tile row's height over the tile's foot (m): its rows run from the foot (v 0.02, the tile's last rows) to
    the chin (v 0.98), `span` apart."""
    v = 1.0 - (np.arange(rows) + 0.5) / rows
    return np.clip((v - 0.02) / 0.96, 0.0, 1.0) * span


def edge_skin(tile, written, span, band=EDGE_SKIN_BAND):
    """The neck's own skin at its foot (sRGB): the median in CIELAB of the tile's written texels within `band` of
    its foot. The body wears it, so the join and the body read as one skin (the face photo's skin made the body a
    pinker mannequin than the neck, 2026-11-30)."""
    low = (tile_heights(tile.shape[0], span) < band)[:, None] & written
    return np.clip(head_swap.srgb_of(np.median(head_swap.lab_of(tile[low]), axis=0)), 0.0, 1.0)


def toned_down(tile, skin, span, band=TONE_BAND):
    """The tile eased to the body's `skin` (sRGB) over `band` of its foot (the edge laid on the body): wholly the
    skin at the edge, wholly the neck's own paint `band` up (smoothstep). The bare neck's paint is skin, so only its
    edge eases (the hood's paint was eased over the whole neck)."""
    share = np.clip(tile_heights(tile.shape[0], span) / band, 0.0, 1.0)
    share = (share * share * (3.0 - 2.0 * share))[:, None, None]
    return tile * share + np.asarray(skin, float)[None, None] * (1.0 - share)


def stride_times(document, blob, names, parents):
    """The walking clip's seconds at the stride's three points: left foot ahead, passing, right foot ahead (the feet's
    forward gap largest, smallest, least), read off its Foot joints."""
    animation = next(found for found in document["animations"] if found["name"].startswith("walking"))
    worlds = still_rig.clip_worlds(document, blob, animation, names, parents)
    gap = worlds[:, names.index("LeftFoot"), 2, 3] - worlds[:, names.index("RightFoot"), 2, 3]
    sampler = animation["samplers"][animation["channels"][0]["sampler"]]
    seconds = still_rig.skel_usd.accessor(document, blob, sampler["input"]).ravel()
    seconds = np.linspace(seconds.min(), seconds.max(), len(gap))
    return {"left_ahead": float(seconds[np.argmax(gap)]), "passing": float(seconds[np.argmin(np.abs(gap))]),
            "right_ahead": float(seconds[np.argmin(gap)])}


def skeleton_and_model(name, model_path):
    """The dressed skeleton with its arms turned into the model's sleeves and the model stood on it: (document, blob,
    names, bind, parents, the clips rig's low SOMA points on the bind and their weights, the stood model and its
    height, the arm turns, the dressed body's path)."""
    measures = person.PEOPLE[name]
    library = person.LIBRARY if measures.get("dressed_in") == "props" else person.DRESSED_LIBRARY
    dressed = library / measures["dressed"]
    document, blob, names, dressed_bind, parents = still_rig.skeleton_of(dressed)
    rig = np.load(person.CLIPS)
    body_low, _ = still_rig.soma_on(rig, names, dressed_bind)
    height = round(float(np.ptp(body_low.vertices[:, 1])), 2)
    raw = trimesh.load(model_path, force="mesh", process=False)
    stood = still_rig.stood_at(trimesh.Trimesh(raw.vertices, raw.faces, process=False), height, body_low, names,
                               dressed_bind)
    bind, arm_turns = still_rig.arms_turned(dressed_bind, names, parents, body_low, still_rig.sampled_as(stood, stood))
    body_low, low_weights = still_rig.soma_on(rig, names, bind)
    return document, blob, names, bind, parents, body_low, low_weights, stood, height, arm_turns, dressed


def soma_fitted(names, bind, parents, body_low, low_weights, reference):
    """SOMA's mid body laid on the bind, shaped and given soft tissue (module steps 2 to 4): (points, faces, weights,
    record)."""
    mean, directions, mid_faces, low, low_faces = soma_model()
    weights = mid_weights(mean, low, low_faces, low_weights)
    moves = joint_moves(mean[low], body_low.vertices, low_weights, parents)
    base = blended(mean, weights, moves)
    posed_directions = turned(directions[:SHAPES], weights, moves)
    laying_rms = float(np.sqrt(((base[low] - body_low.vertices) ** 2).sum(1).mean()))
    numbers, shaped, rounds = shape_fitted(base, posed_directions, mid_faces, weights, names, bind, reference)
    tissue, offsets = soft_tissue(shaped, mid_faces, weights, names, reference)
    record = {"soma_laying_rms_m": round(laying_rms, 4), "shape_numbers": np.round(numbers, 3).tolist(),
              "fit_rounds": rounds, "tissue_most_m": round(float(offsets.max()), 4),
              "tissue_mean_m": round(float(offsets[offsets > 0].mean()), 4) if (offsets > 0).any() else 0.0,
              "outside_after_m": round(float(outside(reference, tissue)[0].max()), 4)}
    return tissue, mid_faces, weights, record


def head_cut(head, reference, height, cut_depth):
    """The head placed on the model and cut (module step 5's first half): (its placement (scale, rotation,
    translation, rms), the cut's level, the chin's level, the kept faces)."""
    target = reference.points[np.isin(reference.kind, ("skin", "none"))
                              & (reference.points[:, 1] > height * (1 - 2 * head_swap.HEAD_SPAN))]
    placement = head_placed(head.vertices, target, height)
    head_points = head_swap.moved(head.vertices, *placement[:3])
    crown = float(head_points[:, 1].max())
    axis = np.median(target[target[:, 1] > crown - head_swap.HEAD_SPAN * height][:, [0, 2]], axis=0)
    chin_depth, _ = head_swap.chin_under_crown((crown - head_points[:, 1]) / height,
                                               (head_points[:, 2] - axis[1]) / height,
                                               (head_points[:, 0] - axis[0]) / height)
    chin = crown - chin_depth * height
    under_collar = collar_line(reference, axis, chin) - CUT_UNDER_COLLAR
    level = min(chin - CUT_UNDER_CHIN, under_collar if cut_depth is None else crown - cut_depth * height)
    kept = head_piece(head_points, head.faces, level, axis, chin)
    return placement, level, chin, kept


def body_under(points, faces, weights, piece, edge_points, level):
    """SOMA's body less the faces the head covers: (points, faces, weights)."""
    gone = covered(points, faces, piece, level, edge_points)
    kept_faces = faces[~gone]
    used = np.unique(kept_faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return points[used], number[kept_faces], weights[used]


def laid_parts(body_points, body_faces, piece_points, piece_faces, split_faces, split_to_piece, split_uv, neck,
               tile_uv):
    """still_rig.written's `laid` split points and parts: the body's own points (no places, part `suit`), the head's
    split as head.glb splits it (its atlas places, part `head`), the neck's faces each their own three corners (the
    tile's places, part `helmet`)."""
    count = len(body_points)
    head_used, head_renumbered = np.unique(split_faces[~neck], return_inverse=True)
    neck_count = int(neck.sum())
    return {"mapping": np.r_[np.arange(count), count + split_to_piece[head_used],
                             count + split_to_piece[split_faces[neck]].ravel()],
            "places": np.r_[np.zeros((count, 2)), split_uv[head_used], tile_uv.reshape(-1, 2)],
            "split_faces": np.r_[body_faces, count + head_renumbered.reshape(-1, 3),
                                 count + len(head_used) + np.arange(3 * neck_count).reshape(-1, 3)],
            "faces": np.r_[body_faces, piece_faces[~neck] + count, piece_faces[neck] + count],
            "part_of": np.r_[np.zeros(len(body_faces), int),
                             np.full(int((~neck).sum()), still_rig.PARTS.index("head")),
                             np.full(neck_count, still_rig.PARTS.index("helmet"))]}


def made(name, model_path, labels_path, head_out, out, cut_depth=None):
    """The body with its head into `out` (module docstring); the record."""
    out.mkdir(parents=True, exist_ok=True)
    document, blob, names, bind, parents, body_low, low_weights, stood, height, arm_turns, dressed = \
        skeleton_and_model(name, model_path)
    labels = np.load(labels_path)
    reference = Reference(stood, labels["face_label"].astype(int), labels["label_names"])
    tissue, mid_faces, weights, fit_record = soma_fitted(names, bind, parents, body_low, low_weights, reference)

    head = trimesh.load(head_out / "head.glb", process=False).geometry["head"]
    (scale, rotation, translation, rms), level, chin_level, kept = head_cut(head, reference, height, cut_depth)
    used, renumbered = np.unique(head.faces[kept], return_inverse=True)
    split_faces, split_uv = renumbered.reshape(-1, 3), head.visual.uv[used]
    piece_points, piece_faces, split_to_piece = welded(head_swap.moved(head.vertices[used], scale, rotation,
                                                                       translation), split_faces)
    neck_axis = np.median(tissue[(np.abs(tissue[:, 1] - (level + chin_level) / 2) < 0.01)][:, [0, 2]], axis=0)
    edge = neck_loop(piece_points, boundary_loops(piece_faces), neck_axis)
    body_points, body_faces, body_weights = body_under(tissue, mid_faces, weights,
                                                       trimesh.Trimesh(piece_points, piece_faces, process=False),
                                                       piece_points[edge], level)
    body_surface = trimesh.Trimesh(body_points, body_faces, process=False)

    piece_points, laid_on = eased_onto(piece_points, piece_faces, edge, body_surface)
    places, _, triangles = trimesh.proximity.closest_point(body_surface, piece_points[edge])
    edge_weights = barycentric_weights(body_surface, body_weights, places, triangles)
    _, nearest_edge = cKDTree(piece_points[edge]).query(piece_points)
    heights = piece_points[:, 1] - piece_points[edge][nearest_edge, 1]
    piece_weights = head_weights(edge_weights[nearest_edge], heights, chin_level - level, names.index("Head"))
    points = np.r_[body_points, piece_points]
    faces = np.r_[body_faces, piece_faces + len(body_points)]
    piece_model = np.zeros_like(piece_points)  # each head point in the head model's own frame (the drawing's)
    piece_model[split_to_piece] = head.vertices[used]

    neck = piece_points[piece_faces].mean(1)[:, 1] < chin_level  # under the chin: the neck's one tile
    picture = np.asarray(head.visual.material.baseColorTexture.convert("RGB"), float) / 255.0
    span = chin_level - level
    tile_uv = neck_tile(piece_points, piece_faces[neck], neck_axis, np.maximum(heights, 0.0), span)
    tile, tile_written = tile_baked(tile_uv, split_uv[split_faces[neck]], picture)
    skin = edge_skin(tile, tile_written, span)
    from PIL import Image
    Image.fromarray((np.clip(toned_down(tile, skin, span), 0, 1) * 255).astype(np.uint8)).save(out / "neck.png")

    laid = {"points": points, "weights": np.r_[body_weights, piece_weights], "normals": vertex_normals(points, faces),
            **laid_parts(body_points, body_faces, piece_points, piece_faces, split_faces, split_to_piece, split_uv,
                         neck, tile_uv)}
    sizes = still_rig.written(out / "body.glb", document, blob, bind, laid,
                              {"base_color": np.full((4, 4, 3), 178, np.uint8)})
    to_rig = np.eye(4)
    to_rig[:3, :3], to_rig[:3, 3] = scale * rotation, translation
    times = stride_times(document, blob, names, parents)
    np.savez_compressed(out / "body.npz", head_to_rig=to_rig, level=level, chin_level=chin_level, axis=neck_axis,
                        height=height, skin_srgb=skin, head_points=piece_model,
                        head_fade=edge_fade(piece_points, piece_faces, edge), **{f"walking/{point}": seconds for point, seconds in times.items()})
    record = {"person": name, "model": str(model_path), "dressed": str(dressed), "height_m": height,
              "arm_turns_degrees": arm_turns, **fit_record,
              "head": {"scale": round(float(scale), 4), "rms_m": round(float(rms), 4), "level_m": round(level, 4),
                       "chin_m": round(chin_level, 4), "faces": int(len(piece_faces)), "edge_points": int(len(edge)),
                       "covered_body_faces": int(len(mid_faces) - len(body_faces)),
                       "neck_faces": int(neck.sum()), "tile_written": round(float(tile_written.mean()), 3)},
              "join": join_measures(points, faces, piece_points[edge], body_surface, laid_on), "stride": times, **sizes}
    (out / "body.json").write_text(json.dumps(record, indent=1))
    return record


def join_measures(points, faces, edge_points, surface, laid_on):
    """The join's alarms: the head's edge points laid on the body and the farthest of them off its surface (m), the
    longest edge in the whole (m: a sliver or a torn fan) and the open edges left."""
    _, gaps, _ = trimesh.proximity.closest_point(surface, edge_points[laid_on])
    lengths = np.linalg.norm(points[faces] - points[np.roll(faces, 1, axis=1)], axis=2)
    return {"edge_laid": f"{int(laid_on.sum())} of {len(laid_on)}", "edge_gap_most_m": round(float(gaps.max()), 4),
            "longest_edge_m": round(float(lengths.max()), 4),
            "open_edges": still_rig.open_edges(trimesh.Trimesh(points, faces, process=False))}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("name")
    parser.add_argument("model", type=pathlib.Path)
    parser.add_argument("labels", type=pathlib.Path)
    parser.add_argument("head", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--cut-depth", type=float)
    options = parser.parse_args()
    record = made(options.name, options.model, options.labels, options.head, options.out, options.cut_depth)
    print(f"body: shape {record['shape_numbers'][:4]}..., tissue most {record['tissue_most_m']} m, head rms "
          f"{record['head']['rms_m']} m, join {record['join']}; {options.out / 'body.json'}", flush=True)


if __name__ == "__main__":
    main()
