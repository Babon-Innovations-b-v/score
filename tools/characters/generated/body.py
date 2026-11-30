"""A generated person's naked body as one skin (#223, the clean foundation's layer 1): SOMA's body fitted inside the
full-person TRELLIS.2 model, soft tissue added from it, and SOMA's own head and neck refined and pulled onto the
route's head model, one mesh, one set of texture places and one paint. Nothing of the person's shell is drawn: it is
the reference the body is fitted into.

    python -m tools.characters.generated.body <name> <person.glb> <labels.npz> <head out> <close-up> <marks.json> <out>

<person.glb> is the A-pose full-person TRELLIS.2 model and <labels.npz> its faces' labels (the clean-scan gate 2's
SAM 3 + GeoSAM2 labeller: `face_label` per face, `label_names`); <head out> is head.py's folder (head.glb, eyes,
lids, skin), made from the bare-neck close-up, and <close-up> and <marks.json> that close-up and its MediaPipe
marks (marks.py). The person's dressed skeleton is person.PEOPLE's.

The steps (plain numpy, scipy and trimesh on the processor; a few minutes, under 8 GB):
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
5. The head model (head.glb's mended head, its eyeballs and corneas) is laid on the model's head by head_swap's
   scale-scanned two-way trimmed ICP (`head_laid`). SOMA's head and neck are refined (`soma_head`: HEAD_ROUNDS
   rounds of red-green splitting, 4.7 mm edges to some 1.2 mm on the face), each new point carrying the mean of its
   edge's ends' weights and texture places.
6. The pull (`head_pulled`): the rims of SOMA's eye bags (its lid margins) are matched to the head model's lid
   openings' rims (`lid_openings`: where rays from the front meet the eye before the head), point by point at their
   turn round the opening; a similarity on those and the nose's tip brings the head over, eased out over TURN_BAND
   under the chin; then rounds of a smooth move (`pulled`: the graph Laplacian's, each round firmer, never exact)
   draw every skin point to its closest place on the head model (`on_head`), eased in by the pull's share, whole from
   PULL_FULL_UNDER_CHIN under the chin up and none PULL_BAND under that, so the neck passes from the head's to SOMA's
   with no edge. Each bag is carried whole by its rim's move (`rims_carried`), the faces the pull turned over are
   relaxed (`untangled`), the head's hair and beard rims eased into slopes (`ledges_eased`), the eye bags laid on the
   balls (`bags_in_balls`) and the mouth bag drawn in (`mouth_drawn_in`). SOMA's weights stay its own: the jaw, eyes
   and neck move as SOMA's do. (Four rounds stitched the head model's own head onto SOMA at a cut, 2026-11-30: two
   meshes with two paints met at a toothed line, flaps and colour steps however the edge was laid.)
7. The paint (`painted_body`): one picture on SOMA's own texture places (its first tile, the head and neck; every
   other face on a clear texel, EMPTY_PLACE): each texel the head model's colour at its closest place, as its render
   drew it (`HeadPaint`: the photo's face texture over its paint), its alpha none on the head's plain neck paint and
   eased in from there over KEPT_FADE (`head_kept`), and eased out by height over PHOTO_BAND under the chin. The body's
   skin tone (sRGB) is the close-up's own neck (`photo_neck`): the library skin under the paint is toned to it.

Writes <out>/body.glb (the dressed skeleton and clips, the body as still_rig's OUTFIT node, its one part `suit`; every
weight in its four strongest), <out>/paint.png (the paint, RGBA), <out>/body.npz (the head model's placement, the
skin tone, the stride's times) and <out>/body.json (the fit's and the pull's measures).
"""
import argparse
import json
import pathlib
import sys

import numpy as np
import trimesh
from PIL import Image
from scipy import ndimage, sparse
from scipy.sparse import csgraph
from scipy.sparse import linalg as splinalg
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
SKIN_MATCH = 1e-5  # a painted skin triangle's middle (skin.npz's) on a head model face's within this (its units)
HEAD_ROUNDS = 2  # rounds of refinement: SOMA's 4.7 mm face to some 1.2 mm
FINE_UNDER_CHIN = 0.04  # the second round refines from this under the chin up
PULL_FULL_UNDER_CHIN = 0.0  # SOMA is pulled whole onto the head model from this under the chin up,
TURN_BAND = 0.15  # the similarity bringing SOMA's head onto the model's is eased out over this under the chin (to the
# shoulders): eased out over the pull's own band, its 4.6 cm move sheared the nape into a 4 cm notch (2026-11-30)
PULL_BAND = 0.05  # and not at all this far under that (smoothstep): several cm of neck, never an edge
PHOTO_FULL_UNDER_CHIN = 0.0  # the head model's paint is whole from this under the chin up,
PHOTO_BAND = 0.04  # and eased into the body's skin over this down the neck
MATCH_MOST = 0.045  # a skin point is pulled to its closest place on the head within this,
MATCH_AGREE = 0.3  # where its normal and the head's face agree this much (either way round)
PULL_WEIGHTS = (0.02, 0.2, 2.0)  # each round's pull against the move's smoothness (the Laplacian's)
PIN_WEIGHT = 1e5  # the points the pull never reaches stay where they are
OPENING_HALF = 0.022  # m either side of an eyeball's middle the lid opening is looked for
OPENING_CELLS = 160
NOSE_ACROSS = 0.012
NOSE_UNDER_EYES = (0.015, 0.06)
NOSE_HOLD = 20  # the nose's tip counts as this many margin points in the similarity
EYE_INSIDE = 0.97
MOUTH_SHRINK = 0.3
MOUTH_BACK = 0.008
UNTANGLE_ROUNDS = 60
LEDGE_ROUNDS = 30
LEDGE_OVER_CHIN = 0.02  # the ledges are eased from the chin (whole under it, none this over it)
LEDGE_UNDER_CHIN = 0.07  # down to this under it
LEDGE_NAPE_RISE = 0.05  # and up to this higher at the back (the hair shell's rim over the nape: a ledge, 2026-11-30)
LEDGE_BAND = 0.02
EMPTY_PLACE = (1e-4, 1e-4)  # the texel every face off the paint's tile reads: clear (alpha 0), the tone alone
TEXEL_CANDIDATES = 10
PAINT_SIZE = 4096
PAINT_BLEED = 4
GAIN_MOST = 1.4  # the paint's lift (skin.npz's paint_gain, up to 2.3 in a socket's baked shade) at most: the body's
# shallower inner eye corners and lip read the socket's lift and glowed near white (2026-11-30)
KEPT_FADE = 0.03  # m inside the edge of what the head's paint keeps it is whole
KEPT_UNDER_HAIRLINE = 0.05  # m over the chin: the head's plain neck paint is looked for under this
PHOTO_MOST = 97  # percentile of the face texture's colour it is pressed to
NECK_UNDER_EYES = (2.4, 2.9)  # the photo's neck, in pupils' distances under the eyes
NECK_ACROSS = 0.3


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


def head_laid(head_points, reference, height):
    """The head model placed on the full model's head (`head_placed`, module step 5) and its chin's level there:
    (placement (scale, rotation, translation, rms), the chin's level)."""
    target = reference.points[np.isin(reference.kind, ("skin", "none"))
                              & (reference.points[:, 1] > height * (1 - 2 * head_swap.HEAD_SPAN))]
    placement = head_placed(head_points, target, height)
    placed = head_swap.moved(head_points, *placement[:3])
    crown = float(placed[:, 1].max())
    axis = np.median(target[target[:, 1] > crown - head_swap.HEAD_SPAN * height][:, [0, 2]], axis=0)
    depth, _ = head_swap.chin_under_crown((crown - placed[:, 1]) / height, (placed[:, 2] - axis[1]) / height,
                                          (placed[:, 0] - axis[0]) / height)
    return placement, crown - depth * height


def corner_places(model):
    """SOMA's texture places (its `st` map, u over its tiles) per triangle corner: each triangle is half of its quad,
    its corners found among the quad's (the quad's face-varying places)."""
    quads = model["face_vert_indices"].reshape(-1, 4)
    places = model["uv_coord_st"][model["uv_indices_st"].reshape(-1, 4)].astype(float)
    triangles = model["triangles"]
    quad = np.arange(len(triangles)) // 2
    corner = np.argmax(quads[quad][:, None, :] == triangles[:, :, None], axis=2)
    return places[quad[:, None], corner]


def smoothstep(share):
    share = np.clip(share, 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


def share_down(heights, top, band):
    """1 from `top` up, easing (smoothstep) to 0 `band` under it."""
    return smoothstep((np.asarray(heights, float) - (top - band)) / band)


def refined(points, faces, places, marked):
    """One round of red-green refinement: the `marked` faces split in four at their edges' middles (and every face
    two of whose edges are split, closed over until none is left), a face with one split edge halved; its corners'
    texture places split alike. (points, faces, places, parents: a sparse (new points, old points) matrix each new
    point's row averaging its edge's two ends, each old point its own)."""
    marked = marked.copy()
    keys = np.sort(np.stack([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]], 1), 2).reshape(-1, 2)
    edges, edge_of = np.unique(keys, axis=0, return_inverse=True)
    edge_of = edge_of.reshape(-1, 3)
    while True:
        split = np.zeros(len(edges), bool)
        split[edge_of[marked].ravel()] = True
        count = split[edge_of].sum(1)
        grow = ~marked & (count >= 2)
        if not grow.any():
            break
        marked |= grow
    chosen = np.flatnonzero(split)
    number = np.full(len(edges), -1)
    number[chosen] = len(points) + np.arange(len(chosen))
    rows = np.r_[np.arange(len(points)), np.repeat(number[chosen], 2)]
    columns = np.r_[np.arange(len(points)), edges[chosen].ravel()]
    shares = np.r_[np.ones(len(points)), np.full(2 * len(chosen), 0.5)]
    parents = sparse.csr_matrix((shares, (rows, columns)), shape=(len(points) + len(chosen), len(points)))
    middles = number[edge_of]  # (faces, 3): the middle of the edge from corner k to k + 1
    middle_places = (places + places[:, [1, 2, 0]]) / 2.0
    out_faces, out_places = [faces[count == 0]], [places[count == 0]]
    red = np.flatnonzero(marked)
    a, b, c = faces[red, 0], faces[red, 1], faces[red, 2]
    ab, bc, ca = middles[red, 0], middles[red, 1], middles[red, 2]
    pa, pb, pc = places[red, 0], places[red, 1], places[red, 2]
    qab, qbc, qca = middle_places[red, 0], middle_places[red, 1], middle_places[red, 2]
    out_faces += [np.c_[a, ab, ca], np.c_[ab, b, bc], np.c_[ca, bc, c], np.c_[ab, bc, ca]]
    out_places += [np.stack(corners, 1) for corners in ((pa, qab, qca), (qab, pb, qbc), (qca, qbc, pc),
                                                        (qab, qbc, qca))]
    green = np.flatnonzero(~marked & (count == 1))
    side = np.argmax(split[edge_of[green]], axis=1)
    turn = (side[:, None] + np.arange(3)) % 3
    corners = faces[green[:, None], turn]
    corner_places_ = places[green[:, None], turn]
    middle = middles[green, side]
    middle_place = middle_places[green, side]
    out_faces += [np.c_[corners[:, 0], middle, corners[:, 2]], np.c_[middle, corners[:, 1], corners[:, 2]]]
    out_places += [np.stack([corner_places_[:, 0], middle_place, corner_places_[:, 2]], 1),
                   np.stack([middle_place, corner_places_[:, 1], corner_places_[:, 2]], 1)]
    return parents @ points, np.concatenate(out_faces), np.concatenate(out_places), parents


def closest_on_triangles(points, first, second, third):
    """The closest point on each triangle (`first`, `second`, `third` its corners, row by row) to each point and its
    barycentric shares (Ericson's regions)."""
    def dot(left, right):
        return np.einsum("ij,ij->i", left, right)
    ab, ac = second - first, third - first
    ap, bp, cp = points - first, points - second, points - third
    d1, d2, d3, d4, d5, d6 = dot(ab, ap), dot(ac, ap), dot(ab, bp), dot(ac, bp), dot(ab, cp), dot(ac, cp)
    va, vb, vc = d3 * d6 - d5 * d4, d5 * d2 - d1 * d6, d1 * d4 - d3 * d2
    with np.errstate(divide="ignore", invalid="ignore"):
        total = va + vb + vc
        v, w = vb / np.where(total == 0, 1.0, total), vc / np.where(total == 0, 1.0, total)
        shares = np.c_[1.0 - v - w, v, w]
        cases = [(va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0),
                 (vb <= 0) & (d2 >= 0) & (d6 <= 0),
                 d6 >= 0,
                 (vc <= 0) & (d1 >= 0) & (d3 <= 0),
                 (d3 >= 0) & (d4 <= d3),
                 (d1 <= 0) & (d2 <= 0)]
        along_bc = (d4 - d3) / np.where((d4 - d3) + (d5 - d6) == 0, 1.0, (d4 - d3) + (d5 - d6))
        along_ac = d2 / np.where(d2 - d6 == 0, 1.0, d2 - d6)
        along_ab = d1 / np.where(d1 - d3 == 0, 1.0, d1 - d3)
        zero = np.zeros(len(points))
        values = [np.c_[zero, 1.0 - along_bc, along_bc], np.c_[1.0 - along_ac, zero, along_ac],
                  np.c_[zero, zero, zero + 1.0], np.c_[1.0 - along_ab, along_ab, zero],
                  np.c_[zero, zero + 1.0, zero], np.c_[zero + 1.0, zero, zero]]
    for case, value in zip(cases[:2], values[:2]):
        shares = np.where(case[:, None], value, shares)
    shares = np.where((cases[2] & (d5 <= d6))[:, None], values[2], shares)
    for case, value in zip(cases[3:], values[3:]):
        shares = np.where(case[:, None], value, shares)
    return shares[:, :1] * first + shares[:, 1:2] * second + shares[:, 2:] * third, shares


class Surface:
    """A triangle mesh's closest points, its triangles found among the CANDIDATES nearest middles."""
    CANDIDATES = 8

    def __init__(self, points, faces):
        self.points, self.faces = points, faces
        self.tree = cKDTree(points[faces].mean(1))
        normals = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
        self.normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-20)

    def closest(self, queries, normals=None, chunk=100000):
        """(places, triangles, barycentric shares, distances) of `queries` on the surface; with `normals` (one per
        query) only on triangles that agree with them by MATCH_AGREE either way round (a texel by the inner corner of
        the eye read the socket's inner wall behind it, lit up by its paint's gain: a glowing spot on the nose's
        bridge, 2026-11-30)."""
        found = [[], [], [], []]
        for start in range(0, len(queries), chunk):
            part = queries[start:start + chunk]
            _, candidates = self.tree.query(part, self.CANDIDATES)
            best = np.full(len(part), np.inf)
            places, triangles, shares = np.zeros_like(part), np.zeros(len(part), int), np.zeros((len(part), 3))
            for column in range(self.CANDIDATES):
                corners = self.points[self.faces[candidates[:, column]]]
                place, share = closest_on_triangles(part, corners[:, 0], corners[:, 1], corners[:, 2])
                distance = np.linalg.norm(part - place, axis=1)
                if normals is not None:
                    agree = np.abs(np.einsum("ij,ij->i", normals[start:start + chunk],
                                             self.normals[candidates[:, column]])) > MATCH_AGREE
                    distance = np.where(agree, distance, np.inf)
                nearer = distance < best
                best[nearer], places[nearer] = distance[nearer], place[nearer]
                triangles[nearer], shares[nearer] = candidates[nearer, column], share[nearer]
            for into, value in zip(found, (places, triangles, shares, best)):
                into.append(value)
        return tuple(np.concatenate(value) for value in found)


def face_frame(rotation):
    """The head model's across, up and front (its glTF x, y, z) as laid (`rotation`): rows of a 3x3."""
    return rotation.T.copy()


def lid_openings(head_mesh, eye_mesh, centres, frame, half=OPENING_HALF, cells=OPENING_CELLS):
    """Each eye's lid opening as the head model shows it from the front: rays along the face's back from a grid
    `half` either side of each eyeball's middle (`centres`) whose first hit is the eye (ball or cornea) and not the
    head; the opening's largest piece, and the ring of cells round it that meet the head (the lid's margin). Per eye
    (the margin's points on the head, their places in the face's plane)."""
    across, up, front = frame
    steps = np.linspace(-half, half, cells)
    grid_across, grid_up = np.meshgrid(steps, steps, indexing="ij")
    openings = []
    for centre in centres:
        origins = (centre + front * 0.1 + grid_across.ravel()[:, None] * across + grid_up.ravel()[:, None] * up)
        directions = np.tile(-front, (len(origins), 1))
        head_reach, head_hit = np.full(len(origins), np.inf), np.zeros((len(origins), 3))
        locations, rays, _ = head_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        head_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        head_hit[rays] = locations
        eye_reach = np.full(len(origins), np.inf)
        locations, rays, _ = eye_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        eye_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        opening = (eye_reach < head_reach).reshape(cells, cells)
        pieces, count = ndimage.label(opening)
        if not count:
            raise SystemExit(f"no lid opening shows the eye at {np.round(centre, 3)}")
        largest = 1 + int(np.argmax(ndimage.sum(opening, pieces, range(1, count + 1))))
        opening = pieces == largest
        ring = (ndimage.binary_dilation(opening) & ~opening).ravel() & np.isfinite(head_reach)
        openings.append((head_hit[ring], np.c_[grid_across.ravel()[ring], grid_up.ravel()[ring]]))
    return openings


def turns_round(flat):
    """Each point's turn round its loop's middle in the face's plane, the loop scaled to a unit circle (its spread
    across and up)."""
    scaled = (flat - flat.mean(0)) / np.maximum(flat.std(0), 1e-9)
    return np.arctan2(scaled[:, 1], scaled[:, 0])


def margin_targets(margin_flat, ring_points, ring_flat):
    """Each SOMA lid-margin point's place on the head's lid margin: the ring point at its turn round the opening
    (`turns_round`, both in the face's plane)."""
    gap = turns_round(margin_flat)[:, None] - turns_round(ring_flat)[None]
    return ring_points[np.argmin(np.abs((gap + np.pi) % (2 * np.pi) - np.pi), axis=1)]


def nose_tip(points, eyes_middle, frame):
    """The most forward point within NOSE_ACROSS of the middle between the eyes and NOSE_UNDER_EYES under them."""
    across, up, front = frame
    relative = points - eyes_middle
    rise = relative @ up
    near = (np.abs(relative @ across) < NOSE_ACROSS) & (rise < -NOSE_UNDER_EYES[0]) & (rise > -NOSE_UNDER_EYES[1])
    if not near.any():
        raise SystemExit("no nose under the eyes")
    return points[near][np.argmax(relative[near] @ front)]


def graph_laplacian(faces, count):
    """The mesh's graph Laplacian (each point's degree less its neighbours), sparse."""
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), 1), axis=0)
    adjacency = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    adjacency = adjacency + adjacency.T
    return sparse.diags(np.asarray(adjacency.sum(1)).ravel()) - adjacency


def pulled(points, faces, fixed, matched_of, weights=PULL_WEIGHTS):
    """The points moved toward their targets by rounds of a smooth move: each round the move that is smooth over the
    mesh (its graph Laplacian) and reaches each matched point's target (`matched_of(points)`: targets and which are
    matched) by the round's weight, the `fixed` points held where they are. Never pulled harder than the last weight:
    laid exactly on the head model, the lids' corners, the nostrils and the lips' corners folded (2026-11-30)."""
    laplacian = graph_laplacian(faces, len(points))
    current = points.copy()
    for weight in weights:
        targets, matched = matched_of(current)
        strength = np.where(matched, weight, 0.0)
        goal = np.where(matched[:, None], targets - current, 0.0)
        strength[fixed], goal[fixed] = PIN_WEIGHT, 0.0
        solve = splinalg.factorized((laplacian + sparse.diags(strength)).tocsc())
        current = current + np.column_stack([solve(strength * goal[:, axis]) for axis in range(3)])
    return current


def on_head(surface, matchable, faces, reach=None, agree=MATCH_AGREE):
    """`pulled`'s matcher: each `matchable` point's closest place on the head's `surface`, matched within `reach`
    where the point's normal and the head's face there agree (either way round: the head's faces are wound either
    way)."""
    def matched_of(current):
        places, triangles, _, distance = surface.closest(current)
        agreeing = np.abs(np.einsum("ij,ij->i", vertex_normals(current, faces), surface.normals[triangles])) > agree
        return places, matchable & (distance < (MATCH_MOST if reach is None else reach)) & agreeing
    return matched_of


def rims_carried(before, after, faces, bags):
    """Each bag (the two eye bags apart, the mouth bag) carried whole by the similarity its rim took in the pull: a
    bag left to the smooth move alone was dragged out through the nose's bridge (2026-11-30)."""
    moved = after.copy()
    for column in range(bags.shape[1]):
        own = faces[bags[:, column][faces].all(1)]
        graph = sparse.csr_matrix((np.ones(own.size), (own.ravel(), own[:, [1, 2, 0]].ravel())),
                                  shape=(len(before), len(before)))
        pieces = csgraph.connected_components(graph, directed=False)[1]
        for loop in [found for found in boundary_loops(own) if len(found) > 8]:
            mine = bags[:, column] & (pieces == pieces[loop[0]])
            mine[loop] = False
            moved[mine] = head_swap.moved(before[mine], *head_swap.similarity(before[loop], after[loop]))
    return moved


def turned_over(before, after, faces, kept):
    """How many of the `kept` faces the pull turned over (their normal now against their own before it)."""
    def normals(points):
        return np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    return int((np.einsum("ij,ij->i", normals(before), normals(after)) < 0)[kept].sum())


def untangled(before, after, faces, movable, rounds=UNTANGLE_ROUNDS):
    """The pulled surface with its turned faces relaxed: each round the `movable` corners of every face turned over
    (against its own normal before the pull) and their neighbours moved halfway to their neighbours' middle, until
    none is turned or the rounds run out. Laid on the head, the hollows' rims (the nostrils', the lids' corners, the
    lips' corners) crossed the skin round them and their insides showed, 2026-11-30."""
    average = neighbours(faces, len(after))
    adjacency = (average > 0).astype(float)
    current = after.copy()

    def turned(points):
        def normals(of):
            return np.cross(of[faces[:, 1]] - of[faces[:, 0]], of[faces[:, 2]] - of[faces[:, 0]])
        return np.einsum("ij,ij->i", normals(before), normals(points)) < 0
    for _ in range(rounds):
        over = turned(current)
        if not over.any():
            break
        corners = np.zeros(len(current))
        corners[faces[over].ravel()] = 1.0
        moving = ((adjacency @ corners + corners) > 0) & movable
        current[moving] += 0.5 * (average @ current - current)[moving]
    return current


def ledges_eased(start, laid, faces, band, rounds=LEDGE_ROUNDS):
    """The pull's move smoothed over the mesh `rounds` times within `band` (eased in by it): the head model's hair and
    beard are shells standing off its skin, and laid on them the nape and the throat took their lower rims as a
    ledge, a line all round (2026-11-30)."""
    move = laid - start
    average = neighbours(faces, len(start))
    for _ in range(rounds):
        move = move + band[:, None] * (average @ move - move)
    return start + move


def bags_in_balls(points, interior, balls):
    """The eye bags' `interior` points (all but their rims, the lid margins) laid on the nearest eyeball, EYE_INSIDE
    of its radius: the socket hugs the ball behind the opening. Left where the pull put them, a bag lay a few mm under
    the nose's bridge and the light under the skin came through it from the eye's opening as a green glow
    (2026-11-30). `balls`: (middle, radius, front) per eye."""
    moved = points.copy()
    middles = np.array([ball[0] for ball in balls])
    nearest = np.argmin(np.linalg.norm(points[:, None] - middles[None], axis=2), axis=1)
    for number, (middle, radius, _) in enumerate(balls):
        mine = interior & (nearest == number)
        offset = moved[mine] - middle
        moved[mine] = middle + offset / np.maximum(np.linalg.norm(offset, axis=1, keepdims=True), 1e-9) * radius \
            * EYE_INSIDE
    return moved


def mouth_drawn_in(points, interior, rim, front):
    """The mouth bag's `interior` points drawn MOUTH_SHRINK toward its `rim`'s middle and MOUTH_BACK behind it: a bag
    as deep as SOMA's lay under the lower lip and chin, its light under the skin a green glow (2026-11-30)."""
    moved = points.copy()
    middle = points[rim].mean(0)
    moved[interior] = middle + (points[interior] - middle) * MOUTH_SHRINK - front * MOUTH_BACK
    return moved


def eyeballs(eye_points, placement):
    """Each eyeball's (middle, radius, front) as laid: eyes.npz's ball points split at their middle across."""
    scale, rotation, translation = placement
    across, _, front = face_frame(rotation)
    laid = head_swap.moved(eye_points, scale, rotation, translation)
    side = (laid - laid.mean(0)) @ across > 0
    balls = []
    for half in (side, ~side):
        middle = laid[half].mean(0)
        balls.append((middle, float(np.median(np.linalg.norm(laid[half] - middle, axis=1))), front))
    return balls


def soma_head(points, faces, places, weights, bags, chin):
    """SOMA's head and neck refined (module step 5): HEAD_ROUNDS rounds of `refined`, the first over every face the
    pull reaches, the next from FINE_UNDER_CHIN under the `chin` up. (points, faces, places, weights, bags: each
    point's (eye bag, mouth bag) as SOMA's, a new point in a bag when both its ends are)."""
    reach = share_down(points[:, 1], chin - PULL_FULL_UNDER_CHIN, PULL_BAND) > 0
    for round_ in range(HEAD_ROUNDS):
        heights = points[faces][:, :, 1]
        marked = reach[faces].any(1) if round_ == 0 else (heights > chin - FINE_UNDER_CHIN).all(1)
        points, faces, places, parents = refined(points, faces, places, marked)
        weights = parents @ weights
        bags = (parents @ bags.astype(float)) > 0.99
        reach = (parents @ reach.astype(float)) > 0.99
    return points, faces, places, weights / weights.sum(1, keepdims=True), bags


def bag_margins(faces, bag):
    """The rims of the faces wholly in `bag` (their open loops: the lid margins of SOMA's eye bags)."""
    return boundary_loops(faces[bag[faces].all(1)])


def head_pulled(points, faces, bags, head_mesh, eye_balls, eye_mesh, placement, chin):
    """SOMA's refined head pulled onto the head model's (module step 6): its lid margins onto the head's lid openings'
    rims, a similarity on those and the nose's tip, then `pulled` onto the head's surface, all eased in by the pull's
    share (`share_down`) down the neck. (points, the pull's record)."""
    frame = face_frame(placement[1])
    across, up, _ = frame
    share = share_down(points[:, 1], chin - PULL_FULL_UNDER_CHIN, PULL_BAND)
    openings = lid_openings(head_mesh, eye_mesh, [ball[0] for ball in eye_balls], frame)
    loops = [loop for loop in bag_margins(faces, bags[:, 0]) if len(loop) > 8]
    if len(loops) != 2:
        raise SystemExit(f"SOMA's eye bags have {len(loops)} rims, not two")
    margin, pins = [], []
    for ball, (ring_points, ring_flat) in zip(eye_balls, openings):
        loop = min(loops, key=lambda found: np.linalg.norm(points[found].mean(0) - ball[0]))
        flat = np.c_[(points[loop] - ball[0]) @ across, (points[loop] - ball[0]) @ up]
        margin.append(loop)
        pins.append(margin_targets(flat, ring_points, ring_flat))
    margin, pins = np.concatenate(margin), np.concatenate(pins)
    skin = ~bags.any(1)
    eyes_middle = (eye_balls[0][0] + eye_balls[1][0]) / 2.0
    soma_nose = nose_tip(points[skin & (share > 0.99)], points[margin].mean(0), frame)
    head_nose = nose_tip(head_mesh.vertices, eyes_middle, frame)
    source = np.r_[points[margin], np.repeat(soma_nose[None], NOSE_HOLD, 0)]
    target = np.r_[pins, np.repeat(head_nose[None], NOSE_HOLD, 0)]
    turned = head_swap.moved(points, *head_swap.similarity(source, target))
    carried = share_down(points[:, 1], chin, TURN_BAND)
    start = points + carried[:, None] * (turned - points)
    surface = Surface(np.asarray(head_mesh.vertices), np.asarray(head_mesh.faces))
    whole = pulled(start, faces, share <= 0, on_head(surface, skin & (share > 0), faces))
    laid = rims_carried(points, start + share[:, None] * (whole - start), faces, bags)
    laid = untangled(points, laid, faces, share > 0)
    backward = np.clip(-(vertex_normals(points, faces) @ frame[2]), 0.0, 1.0)
    top = chin + LEDGE_OVER_CHIN + LEDGE_NAPE_RISE * backward
    laid = ledges_eased(points, laid, faces, (1.0 - share_down(points[:, 1], top, LEDGE_BAND))
                        * share_down(points[:, 1], chin - LEDGE_UNDER_CHIN, LEDGE_BAND))
    laid = untangled(points, laid, faces, share > 0)
    eye_rims = np.zeros(len(points), bool)
    eye_rims[np.concatenate(bag_margins(faces, bags[:, 0]))] = True
    laid = bags_in_balls(laid, bags[:, 0] & ~eye_rims, eye_balls)
    mouth_rim = np.concatenate([loop for loop in bag_margins(faces, bags[:, 1]) if len(loop) > 8])
    mouth_interior = bags[:, 1].copy()
    mouth_interior[mouth_rim] = False
    laid = mouth_drawn_in(laid, mouth_interior, mouth_rim, frame[2])
    _, _, _, distance = surface.closest(laid[skin & (share > 0.99)])
    record = {"margin_points": int(len(margin)),
              "turned_over_faces": turned_over(points, laid, faces, (share[faces] > 0).all(1)),
              "nose_moved_m": round(float(np.linalg.norm(soma_nose - head_nose)), 4),
              "off_head_median_m": round(float(np.median(distance)), 5),
              "off_head_95_m": round(float(np.percentile(distance, 95)), 5)}
    return laid, record


def split_by_places(faces, places):
    """The points split where their corners' texture places differ (glTF's): (each split point's own point, split
    faces, each split point's place)."""
    corner_points = faces.ravel()
    corner_places = places.reshape(-1, 2)
    keys = np.c_[corner_points, np.round(corner_places * 1e6)].astype(np.int64)
    _, first, number = np.unique(keys, axis=0, return_index=True, return_inverse=True)
    return corner_points[first], number.ravel().reshape(-1, 3), corner_places[first]


def placed_on_tile(places):
    """The texture places on the paint's tile (SOMA's first: the head and neck) kept, every other corner's set on
    EMPTY_PLACE, a texel the paint leaves clear."""
    off = (places[..., 0] >= 1.0).any(-1)
    return np.where(off[:, None, None], EMPTY_PLACE, places)


def texels_on(places, size):
    """Each texel of a `size` picture inside a face of `places` (per face corner, the tile's u and v): (its row and
    column, its face, its barycentric shares)."""
    middles = places.mean(1)
    reach = np.linalg.norm(places - middles[:, None], axis=2).max()
    tree = cKDTree(middles)
    columns, rows = np.meshgrid(np.arange(size), np.arange(size))
    centres = np.c_[(columns.ravel() + 0.5) / size, 1.0 - (rows.ravel() + 0.5) / size]
    near, _ = tree.query(centres, distance_upper_bound=reach)
    candidates = np.flatnonzero(np.isfinite(near))
    count = min(TEXEL_CANDIDATES, len(places))
    _, nearest = tree.query(centres[candidates], count)
    nearest = nearest.reshape(len(candidates), count)
    best = np.full(len(candidates), -np.inf)
    face_of, shares_of = np.zeros(len(candidates), int), np.zeros((len(candidates), 3))
    for column in range(count):
        shares = barycentric_2d(centres[candidates], places[nearest[:, column]])
        least = shares.min(1)
        better = least > best
        best[better], face_of[better], shares_of[better] = least[better], nearest[better, column], shares[better]
    inside = best >= -1e-6
    texels = candidates[inside]
    return np.c_[texels // size, texels % size], face_of[inside], np.clip(shares_of[inside], 0.0, 1.0)


def barycentric_2d(points, corners):
    """Barycentric shares of 2D `points` in the triangles `corners` (rows of three 2D corners)."""
    first, second, third = corners[:, 0], corners[:, 1], corners[:, 2]
    v0, v1, v2 = second - first, third - first, points - first
    denominator = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    denominator = np.where(np.abs(denominator) < 1e-20, 1e-20, denominator)
    v = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / denominator
    w = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / denominator
    return np.c_[1.0 - v - w, v, w]


def linear_of(srgb):
    return np.where(srgb > 0.04045, ((srgb + 0.055) / 1.055) ** 2.4, srgb / 12.92)


def srgb_of_linear(linear):
    linear = np.clip(linear, 0.0, 1.0)
    return np.where(linear > 0.0031308, 1.055 * linear ** (1 / 2.4) - 0.055, linear * 12.92)


class HeadPaint:
    """The head model's colour as its render drew it (blender_skin.skin_material): on its painted skin faces the
    photo's face texture (skin.npz's planar `box`) over its own paint lifted by `paint_gain`, by the photo's share
    there (the texture's alpha times `front`); its other faces (hair, beard edges) its own paint."""

    def __init__(self, head, head_out):
        skin = np.load(head_out / "skin/skin.npz")
        self.points, self.faces = np.asarray(head.vertices, float), np.asarray(head.faces)
        self.atlas = np.asarray(head.visual.uv, float)
        welded_at = cKDTree(skin["points"]).query(self.points)[1]
        self.gain = np.minimum(np.asarray(skin["paint_gain"], float)[welded_at], GAIN_MOST)
        self.front = np.asarray(skin["front"], float)[welded_at]
        self.box = np.asarray(skin["box"], float)
        self.painted = painted_faces(self.points[self.faces].mean(1), skin["skin_centres"])
        self.paint = linear_of(np.asarray(Image.open(head_out / "skin/paint.png").convert("RGB"), float) / 255.0)
        face = np.asarray(Image.open(head_out / "skin/face.png").convert("RGBA"), float) / 255.0
        self.face, self.face_share = linear_of(face[..., :3]), face[..., 3:]
        # the photo's own highlights left in the face texture (white on the nose's bridge and under the lip) drew
        # near white under the skin's light and glowed green from the park (2026-11-30): pressed to its PHOTO_MOST
        self.face = np.minimum(self.face, np.percentile(self.face[self.face_share[..., 0] > 0.9], PHOTO_MOST, axis=0))
        self.surface = Surface(self.points, self.faces)

    def kept_at(self, queries, normals):
        """How much of the head model's paint each query keeps: the photo's share on painted skin (the face, the
        beard), all of it on the rest (the hair), none where the head is plain paint (its neck, its cropped
        shoulders: TRELLIS.2's own neck paint, mottled and stepped, 2026-11-30)."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        corners = self.faces[triangles]
        x0, x1, y0, y1 = self.box
        planar = np.c_[(queries[:, 0] - x0) / (x1 - x0), (queries[:, 1] - y0) / (y1 - y0)]
        inside = (planar >= 0).all(1) & (planar <= 1).all(1)
        photo = still_rig.bilinear(self.face_share, np.clip(planar, 0.0, 1.0))[:, 0] * inside \
            * np.einsum("pc,pc->p", shares, self.front[corners])
        return np.where(self.painted[triangles], photo, 1.0)

    def colour_at(self, queries, normals):
        """The linear colour at the head model's closest place to each of `queries` (its own frame) whose face agrees
        with its `normals`."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        corners = self.faces[triangles]

        def spread(values):
            return np.einsum("pc,pc...->p...", shares, values[corners])
        own = still_rig.bilinear(self.paint, spread(self.atlas))
        x0, x1, y0, y1 = self.box
        planar = np.c_[(queries[:, 0] - x0) / (x1 - x0), (queries[:, 1] - y0) / (y1 - y0)]
        inside = (planar >= 0).all(1) & (planar <= 1).all(1)
        photo = still_rig.bilinear(self.face, np.clip(planar, 0.0, 1.0))
        share = still_rig.bilinear(self.face_share, np.clip(planar, 0.0, 1.0))[:, 0] * spread(self.front) * inside
        skin = self.painted[triangles]
        lifted = own * np.where(skin[:, None], spread(self.gain), 1.0)
        share = np.where(skin, share, 0.0)[:, None]
        return lifted * (1.0 - share) + photo * share


def head_kept(points, faces, reach, paint, placement, low, fade=KEPT_FADE):
    """Each point's share of the head model's paint: none on the head's plain neck paint (where `HeadPaint.kept_at`
    keeps under a half, in one piece with the body, the `low` points only: under the nape's hairline), all of it
    elsewhere, eased in from that edge to whole `fade` inside along the surface. Faded both ways round its edge, the
    head paint's own edge (the beard's rim, the nape's painted hair against its neck paint) showed at half its step;
    taken off the forehead and temples too, the hairline blurred into skin (2026-11-30)."""
    scale, rotation, translation = placement
    kept = np.zeros(len(points))
    chosen = np.flatnonzero(reach)
    normals = vertex_normals(points, faces)
    kept[chosen] = paint.kept_at((points[chosen] - translation) @ rotation / scale, normals[chosen] @ rotation)
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    plain = (kept <= 0.5) & low
    apart = pairs[plain[pairs[:, 0]] & plain[pairs[:, 1]]]
    pieces = csgraph.connected_components(sparse.csr_matrix(
        (np.ones(len(apart)), (apart[:, 0], apart[:, 1])), shape=(len(points), len(points))), directed=False)[1]
    blocked = plain & np.isin(pieces, np.unique(pieces[plain & ~reach]))
    edge = np.unique(pairs[~blocked[pairs[:, 0]] & blocked[pairs[:, 1]], 0])
    within = pairs[~blocked[pairs[:, 0]] & ~blocked[pairs[:, 1]]]
    lengths = np.linalg.norm(points[within[:, 0]] - points[within[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (within[:, 0], within[:, 1])), shape=(len(points), len(points)))
    distance = csgraph.dijkstra(graph, directed=False, indices=edge, limit=fade, min_only=True) if len(edge) \
        else np.full(len(points), np.inf)
    return np.where(blocked, 0.0, smoothstep(np.nan_to_num(distance, posinf=fade) / fade))


def painted_body(points, faces, places, alpha, paint, placement, size=PAINT_SIZE):
    """The body's paint on its texture places (module step 7), as an RGBA picture (sRGB): each texel on the head
    and neck's tile the head model's colour at its closest place (`HeadPaint`), its alpha the points' `alpha` there,
    the islands' edges bled out PAINT_BLEED texels."""
    on_tile = (places[..., 0] < 1.0).all(1)
    tile_faces = np.flatnonzero(on_tile)
    texels, face_of, shares = texels_on(places[tile_faces], size)
    corners = faces[tile_faces[face_of]]
    where = np.einsum("pc,pck->pk", shares, points[corners])
    share = np.einsum("pc,pc->p", shares, alpha[corners])
    scale, rotation, translation = placement
    face_normals = np.cross(points[corners[:, 1]] - points[corners[:, 0]],
                            points[corners[:, 2]] - points[corners[:, 0]])
    face_normals /= np.maximum(np.linalg.norm(face_normals, axis=1, keepdims=True), 1e-20)
    colour = paint.colour_at((where - translation) @ rotation / scale, face_normals @ rotation)
    picture = np.zeros((size, size, 4))
    filled = np.zeros((size, size), bool)
    picture[texels[:, 0], texels[:, 1], :3] = srgb_of_linear(colour)
    picture[texels[:, 0], texels[:, 1], 3] = share
    filled[texels[:, 0], texels[:, 1]] = True
    distance, (rows, columns) = ndimage.distance_transform_edt(~filled, return_indices=True)
    bled = (distance <= PAINT_BLEED) & ~filled
    picture[bled] = picture[rows[bled], columns[bled]]
    return (np.clip(picture, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)


def photo_neck(photo_path, marks_path):
    """The photo's neck skin (sRGB): the close-up's median in CIELAB over NECK_UNDER_EYES (in the pupils' distance
    under their middle, MediaPipe's lid marks) and NECK_ACROSS either side. The body's library skin is toned to it;
    the head paint's own neck (TRELLIS.2's, mottled yellow-green) made a pink mannequin of the body (2026-11-30)."""
    marks = json.loads(pathlib.Path(marks_path).read_text())
    eyes = [np.array(eye["upper"] + eye["lower"], float).mean(0) for eye in marks["eyes"]]
    middle, apart = (eyes[0] + eyes[1]) / 2.0, float(np.linalg.norm(eyes[0] - eyes[1]))
    photo = np.asarray(Image.open(photo_path).convert("RGB"), float) / 255.0
    rows = slice(int(middle[1] + NECK_UNDER_EYES[0] * apart), int(middle[1] + NECK_UNDER_EYES[1] * apart))
    columns = slice(int(middle[0] - NECK_ACROSS * apart), int(middle[0] + NECK_ACROSS * apart))
    patch = photo[rows, columns].reshape(-1, 3)
    if not len(patch):
        raise SystemExit("the close-up shows no neck under the eyes")
    return np.clip(head_swap.srgb_of(np.median(head_swap.lab_of(patch), axis=0)), 0.0, 1.0)


def painted_faces(head_middles, centres, reach=SKIN_MATCH):
    """Which of the head model's faces (their `head_middles`) are painted skin (`centres`, skin.npz's middles). Refused
    when a centre lies on no face of the model (skin.npz made from another head)."""
    distance, nearest = cKDTree(head_middles).query(centres)
    if distance.max() > reach:
        raise SystemExit(f"a painted skin triangle lies {distance.max():.2g} off the head model: skin.npz is another "
                         "head's")
    painted = np.zeros(len(head_middles), bool)
    painted[nearest] = True
    return painted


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




def head_parts(head, head_out, placement):
    """The head model (`head`, head.glb's) and its eyes laid on the body (`placement`): (the head's mesh as laid,
    each eyeball's (middle, radius, front), the balls and corneas as one mesh)."""
    scale, rotation, translation = placement
    laid = trimesh.Trimesh(head_swap.moved(np.asarray(head.vertices, float), scale, rotation, translation), head.faces,
                           process=False)
    eyes = np.load(head_out / "eyes/eyes.npz")
    balls = eyeballs(eyes["eyes.points"], placement)
    eye_mesh = trimesh.Trimesh(head_swap.moved(np.r_[eyes["eyes.points"], eyes["cornea.points"]], *placement),
                               np.r_[eyes["eyes.triangles"], eyes["cornea.triangles"] + len(eyes["eyes.points"])],
                               process=False)
    return laid, balls, eye_mesh


def made(name, model_path, labels_path, head_out, photo, marks, out):
    """The body as one skin into `out` (module docstring); the record."""
    out.mkdir(parents=True, exist_ok=True)
    document, blob, names, bind, parents, body_low, low_weights, stood, height, arm_turns, dressed = \
        skeleton_and_model(name, model_path)
    labels = np.load(labels_path)
    reference = Reference(stood, labels["face_label"].astype(int), labels["label_names"])
    tissue, mid_faces, weights, fit_record = soma_fitted(names, bind, parents, body_low, low_weights, reference)

    head = trimesh.load(head_out / "head.glb", process=False).geometry["head"]
    (scale, rotation, translation, rms), chin = head_laid(np.asarray(head.vertices, float), reference, height)
    placement = (scale, rotation, translation)
    laid_head, balls, eye_mesh = head_parts(head, head_out, placement)
    model = np.load(SOMA)
    bags = np.zeros((len(tissue), 2), bool)
    bags[model["segment_eye_bags"], 0] = True
    bags[model["segment_mouth_bag"], 1] = True
    points, faces, places, point_weights, bags = soma_head(tissue, mid_faces, corner_places(model), weights, bags,
                                                           chin)
    points, pull_record = head_pulled(points, faces, bags, laid_head, balls, eye_mesh, placement, chin)
    height_share = share_down(points[:, 1], chin - PHOTO_FULL_UNDER_CHIN, PHOTO_BAND)
    paint = HeadPaint(head, head_out)
    alpha = head_kept(points, faces, height_share > 0, paint, placement,
                      points[:, 1] < chin + KEPT_UNDER_HAIRLINE) * height_share
    picture = painted_body(points, faces, places, alpha, paint, placement)
    tone = photo_neck(photo, marks)
    places = placed_on_tile(places)
    Image.fromarray(picture, "RGBA").save(out / "paint.png")

    own, split_faces, split_places = split_by_places(faces, places)
    laid = {"points": points, "faces": faces, "weights": point_weights, "normals": vertex_normals(points, faces),
            "mapping": own, "places": split_places, "split_faces": split_faces,
            "part_of": np.full(len(faces), still_rig.PARTS.index("suit"))}
    sizes = still_rig.written(out / "body.glb", document, blob, bind, laid,
                              {"base_color": np.full((4, 4, 3), 178, np.uint8)})
    to_rig = np.eye(4)
    to_rig[:3, :3], to_rig[:3, 3] = scale * rotation, translation
    times = stride_times(document, blob, names, parents)
    np.savez_compressed(out / "body.npz", head_to_rig=to_rig, chin_level=chin, height=height, skin_srgb=tone,
                        **{f"walking/{point}": seconds for point, seconds in times.items()})
    lengths = np.linalg.norm(points[faces] - points[np.roll(faces, 1, axis=1)], axis=2)
    record = {"person": name, "model": str(model_path), "dressed": str(dressed), "height_m": height,
              "arm_turns_degrees": arm_turns, **fit_record,
              "head": {"scale": round(float(scale), 4), "rms_m": round(float(rms), 4), "chin_m": round(chin, 4),
                       **pull_record},
              "skin": {"points": int(len(points)), "faces": int(len(faces)),
                       "longest_edge_m": round(float(lengths.max()), 4),
                       "open_edges": still_rig.open_edges(trimesh.Trimesh(points, faces, process=False)),
                       "tone_srgb": np.round(tone, 3).tolist()},
              "stride": times, **sizes}
    (out / "body.json").write_text(json.dumps(record, indent=1))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("name")
    parser.add_argument("model", type=pathlib.Path)
    parser.add_argument("labels", type=pathlib.Path)
    parser.add_argument("head", type=pathlib.Path)
    parser.add_argument("photo", type=pathlib.Path)
    parser.add_argument("marks", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    options = parser.parse_args()
    record = made(options.name, options.model, options.labels, options.head, options.photo, options.marks,
                  options.out)
    print(f"body: shape {record['shape_numbers'][:4]}..., tissue most {record['tissue_most_m']} m, head rms "
          f"{record['head']['rms_m']} m, pull {record['head']}, skin {record['skin']}; {options.out / 'body.json'}",
          flush=True)


if __name__ == "__main__":
    main()
