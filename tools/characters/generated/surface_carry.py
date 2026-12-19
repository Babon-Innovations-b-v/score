"""A garment model carried from the body it was placed on onto another body by the two bodies' surfaces (#223 garm69).

a28's garments (TRELLIS.2 models) were placed and fitted on a borrowed 1.78 m library body; the person's own body
stands 1.68 m in her own shape. Carried by the joints (dress65's `sheet_bound carry`: each point moved by its nearest
skin's bone weights between two skeletons), the cloth folded wherever two bones' moves met, drawn as dark scratches on
the tee's chest and torn bits at the hems. Here each garment point keeps its place on the skin instead:

1. The correspondence (`registered`): both bodies are body.py's SOMA skins, but each was refined on its own (their
   head bands split differently) and written in its own point order, so no point is shared by number. The second
   body's skin is laid onto the first's surface: first by its joints (each joint's pictured pose on the second body to
   the first's), then by REGISTER_STEPS rounds of closest places on the first surface (only where the faces agree,
   AGREE, within the step's reach) under a move kept smooth over the second skin's own mesh (its graph Laplacian
   squared, the step's stiffness), from stiff to loose. The result is the second body's SOMA skin, point for point,
   lying on the first body: a SOMA fit to the library body.
2. Each skin point's turn from that laid skin to the second body's own (`surface_turns`: the best rotation of its ring
   of neighbours, Kabsch).
3. The model is mended (`mended`): a slit between two walls that lets the eye through to the skin is closed and a
   face pushed out through the wall under it laid back (#223 hems: a's jeans' inner hems, unseen from the front on the
   library body, turned 13 degrees toward the eye by her own shins and showed her through), and a stub standing out
   of the cloth through a narrow neck cut off, its place closed flat (`stubs`; c's coat's top button).
4. Each garment point (`carried`) is placed again by the skin points round it: each skin point j near it puts it at
   its own place on the second body plus its offset from j's laid place, turned by j's turn; the places are blended
   by each skin point's area and a smooth fall off over SPREAD_M past the nearest (zero at three spreads), so a point
   keeps its height off the skin and its place along it, and nothing folds where two limbs' moves meet (the blend is
   smooth across them). The head's skin carries nothing (the tee's throat took the neck's refined points' turn), and
   the neck carries at its joints' height (`joint_laid`). A top's yoke standing further off one shoulder's ridge
   than the other's, as it stood over the library body's lopsided shoulders, is laid down on it by as much as that
   shoulder lay lower there (`yoke_levelled`).
5. The carried model is fitted to the photo (`fitted`, #223 fit, 2026-12-13): the garment models were made on the
   library body and placed by one uniform matrix, and measured at rest they stood 4 to 16 cm off the photo's girths,
   sleeve ends and hems (b's jacket 10 cm short at the hem, c's coat 16 cm narrow at the chest), whatever the carry.
   The photo's own measures (`garment_targets`) are read off the person's whole TRELLIS.2 model by its labels (the
   record's garment `photo_fit`) against her own body's joints, as the carried garment's are against her skin's
   (`measure.fit_levels`, `covered_spans`, `hem_height`, `sleeve_past`), only what a front picture shows: a trunk's
   widths under the arms (SHOWN_LEVELS), never its depths or girths (UNSHOWN, recorded only), a sleeve's forearm
   width across the arm (`sleeve_widths`, SHOWN_SLEEVE). Each sleeve is stretched or shrunk along its arm from the
   elbow and the trunk down from the waist (eased in at each), so the sleeve's end and the hem land
   where the photo's do; then each point's way off the skin is scaled by its level's scale (chest, waist, hip and the
   neck band of a collar, hood or scarf, interpolated over each point's height; a level's width and depth each their
   own, blended by the way's side, and its girth on the corners between, `trunk_scales`; a sleeve's by its widths
   along the arm, out from its bones, `sleeves_moved`), along the points' ways out and with their arms' share
   smoothed over the garment (`ways_smoothed`) and held as carried, all met together in FIT_ROUNDS (`scales_met`); a
   point inside the skin keeps its place (a model's inner wall lies inside it: lifted out, the walls were squashed
   through each other and some 2,500 to 5,300 faces turned over), so the walls keep their order. A garment the photo
   hides under another (b's hoodie, c's roll-neck) is kept a layer's room inside that one as carried and fitted
   (`--over`, measured in every kind, `hidden_kinds`), never blown out to it, marked unseen (`hidden_targets`); its
   seen neck band takes its own, and so does its hem where the photo shows it past that one (`photo_targets`). Then
   it is laid a layer inside that one point by point wherever the two cover the same skin, its hood (worn.hooded)
   lying out over it laid a layer over it (`layered_in`; #223 layer, 12-16: the levels left b's hoodie past his
   jacket's inner wall over most of his shoulders, trunk and sleeves).

    python -m tools.characters.generated.surface_carry <glb> <matrix npz> <from body npz> <to body npz> <out glb>
        [--sleeves-laid] [--fit <person model glb> <labels npz> <own body npz> <cutout png> <SOMA npz> <person> <garment>]
        [--over <the carried glb of the garment over it>]

<glb> placed on the <from body> by <matrix npz> (`-`: placed already); both body npz are shod.npz-like (bind, faces,
weights, names, joints), read in the pictured pose (layered.pictured_pose) the garment models were made on. Writes
<out glb> in the second body's frame (its paint and UV kept; identity places it) and <out>.json: the registration's
closeness (mm p50, p95), the moves' median and 95th centile, the folded triangles (`folded`), the points inside
the skin (`inside_skin`), on the first body as placed and on the second as carried, each shoulder ridge's air before
and after the yoke is levelled and its drop (`yoke_levelled`, mm), and the mend's (`mended`: lips,
faces crossed, the stubs cut, the most a point moved, the faces it turned over). A model fitted with its sleeves
hanging otherwise than the pictured pose's arms (c's roll-neck: the worn fit carried only its sim's sleeves onto the
arms, `worn.unposed`, never the model) has them laid onto those arms on the first body before it is carried
(`--sleeves-laid`, the record's garment `sleeves_laid`; `sleeves_laid`, the pose read and the faces it turned over
in the record's `sleeves_laid`): carried hanging, her coat's sheet wrapped the empty sleeves 4 to 6 cm past its sides
and crossed itself behind the left one (#223). With `--fit` the model is fitted after the carry and <out>.json's `fit`
holds its targets, the unseen ones, its measures before and after, the levels' scales and the faces the fit turned over
(`folded`; the carry's own beside it, `carry_folded`).
"""
import functools
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.sparse.linalg import splu
from PIL import Image
from scipy.spatial import ConvexHull, cKDTree

from tools.characters.generated import body as generated_body
from tools.characters.garments import measure
from tools.characters.generated import layered, mannequin, sheet_bound, worn
from tools.characters.maker import prop_rig
from tools.characters.person import record as records

# (smoothing length m, reach m) a step, long to short, REGISTER_ROUNDS rounds each: the move is held smooth over the
# step's length (the cotangent bi-Laplacian over the lumped mass, weighed by the length to the fourth against the
# closest places' pull by area, so the refined neck's small faces weigh as their area does).
REGISTER_STEPS = ((0.16, 0.10), (0.12, 0.08), (0.08, 0.06), (0.06, 0.04), (0.04, 0.03), (0.03, 0.02), (0.02, 0.015))
REGISTER_ROUNDS = 5
AGREE = 0.5  # a laid skin point takes a closest place only where its normal and the face's agree this much
SPREAD_M = 0.01  # a garment point's carrying skin points fall off over this past its nearest (zero at three spreads),
FAR_SHARES = (0.5, 0.25)  # ... or over this share of its way to the nearest when more, outside the skin and inside it:
# a point far off the skin is carried by a wide patch of it, smoothly (measured on a's three garments, 2026-12-06: at
# one centimetre throughout her tee's points drawn 4 cm inside her shoulder turned 115 faces over and her puffer's
# collar 216; at these 65 and 3, her jeans 5; wider outside, her jeans' wide legs took the shins' and feet's turns
# together and stretched 1.4 times at the hems)
NEAR = 400  # ... read among this many nearest skin points (the share cut short by it is reported, `cut_short`)
CHUNK = 5000  # garment points carried at a time (memory: NEAR x 12 numbers each)
SLEEVE_BONES = 2  # a sleeve's pose is read by the arm's first this many bones (upper arm, forearm), never its hand
SLEEVE_SMOOTH_M = 0.08  # a laid model's weights are smoothed over about this far of its surface (`sleeves_laid`; on c's
# roll-neck at 4 cm the inside of her left cuff, touching her hip, kept the hip's weights and stood out of her coat's
# sheet as a tab; at 12 cm the trunk's weights reached the sleeves, which fell short of her wrists and the sheet opened
# along one; at 8 cm no tab, 705 of 476,116 faces stretched past twice, and the four sheets clean)
SLIT_M = 0.004  # two walls facing each other across air this near are a slit's lips (`mended`; #223 hems: a's jeans'
# inner hems, TRELLIS.2's fold left 2 to 4 mm open by worn.legs_rounded, turned 13 degrees by the carry, showed her
# through; at 6 mm c's scarf's gaps between its wraps were laid over each other and its bound rest showed 21 more
# see-through pixels and 608 more faces turned from the eye from 24 turns)
SLIT_NEAREST = 48  # ... looked for among each point's this many nearest
SLIT_RAY_M = (0.01, 0.015)  # ... when a ray started this far out along the skin's outward way through their middle
# passes this far under it without meeting the cloth, or meets the skin first (a crease's floor stops it)
SLIT_TILTS_DEG = (-35.0, -20.0, 0.0, 20.0, 35.0)  # ... tilted this much across the gap and along it
SLIT_OVERLAP_M = 0.004  # ... and laid this far past each other: the bind's smoothing (`sheet_bound.model_rest`) opens
# lips that only meet, and MEND_SMOOTH_M blunts the move (a's jeans' bound rest from the front, 0.5 mm pixels: 297
# see-through unmended, 28 laid 3 mm past, 8 laid 4 mm past, one of them at her right slit)
CROSSED_M = 0.004  # a face turned toward the body lying out through the wall under it by up to this is laid back
# (worn.legs_rounded pushed a's inner hems' fold layers onto one depth: 3,010 crossed points against the raw
# model's 173, drawn as a dark pit 4 cm over her left hem)
CROSSED_GAP_M = 0.0005  # ... under it, this far
CROSSED_SEEN_M = 0.01  # ... when it is seen from this far out along the skin's outward way
MEND_SLOPE = 0.5  # a mend's move falls off by this a metre over the surface from the point that needs it
MEND_SMOOTH_M = 0.003  # ... and the moves are smoothed over this, so two points moved different ways by their nearest
#   needing points turn no face over between them (a's puffer: 648 faces turned over unsmoothed, 75 at 3 mm, and
#   34 pixels of its carried model showed a face turned from the eye from 24 turns, 0 at 3 mm)
# A stub (`stubs`, #223 coat tab: TRELLIS.2 made c's coat's top button, a flat 2 cm disc in its picture, as a strip
# 1.5 to 2 cm wide standing 4.3 cm straight out of the coat's front and curled up; spike.py's height against its
# surroundings alone fired all over her coat, trousers and roll-neck): a point's height off the skin is read against
STUB_AROUND_M = 0.04  # the median outermost cloth over this of the skin round its nearest skin point (the cloth's
# surface round it), and a stub is a piece of the cloth
STUB_FOOT_M = 0.01  # standing over this past that surface that
STUB_NECK_M = 0.025  # ... meets the rest through a neck narrower than this across the skin's outward way (a hood, a
# collar, a scarf's end or a puffer's collar meets it all along its edge; the coat's tab 0.9 to 1.3 cm)
STUB_PAST_M = 0.02  # ... stands this far past the cloth's surface round it (the tab 2.9 cm on the library body)
STUB_CLEAR_M = 0.01  # ... and stands this far off any other cloth (a hoodie's drawstrings, 1 to 1.5 cm across where
# they leave the hood and 6 cm out, hang 5 mm off its front; on the library body the tab 1.5 cm, the next 0.7 cm)
STUB_RING_M = 0.015  # ... and the cloth's surface round it, read over this round its neck (and within this of its
# height there, `surface_round`),
STUB_SECTORS = 12  # ... lies in at least STUB_ROUND of this many sectors round the neck: a stub stands out of the
STUB_ROUND = 10  # cloth's face (the tab 12 of 12), never off its edge (c's roll-neck's rim, drawn up 3 cm by the fit
# round her neck: 3 and 4 of 12). Its disc is laid on that surface (`stub_cut`)
STUB_FOOT_LEFT_M = 0.003  # ... with its foot, the cloth joined to its neck standing over this past that surface (the
# tab leaves the coat aslant: cut at its neck alone, its foot stood 15.7 mm out under the disc)


def skin_of(body):
    """A body npz's skin in the pictured pose: (points, faces, posed joints, bone names, weights)."""
    points, posed = layered.pictured_pose(body)
    return (points, np.asarray(body["faces"]), posed, [str(bone) for bone in body["names"]],
            np.asarray(body["weights"], float))


HEAD = ("Head", "HeadEnd")  # the head's skin is never registered (the library's head is another, larger head)
NECK = ("Neck1",)  # the neck's skin is laid back at its joints' height (`joint_laid`) ...
NECK_UPPER = ("Neck2",) + HEAD  # ... and over Neck2 at its joints' place
FEET = ("LeftFoot", "RightFoot", "LeftToeBase", "RightToeBase", "LeftToeEnd", "RightToeEnd")
ENDS = HEAD + FEET  # ... and with
# the feet carries no garment: a hem over the shoe rides the shin, never the foot's own turn (a's jeans' hems turned 44
# faces over with the feet in, 4 without). The hands carry: without them her puffer's cuffs, past her wrists, turned
# 27 faces over against 3.


def skin_on(weights, names, bones):
    """The skin points weighted at least mannequin.HEAD_SHARE to the `bones` together."""
    return weights[:, [names.index(bone) for bone in bones if bone in names]].sum(axis=1) >= mannequin.HEAD_SHARE


# The skin's parts by each point's strongest bone; a garment point is carried only by its nearest skin point's part
# and the trunk (`apart`): never by the other leg, which lies near in space but far over the skin (both blended, a's
# jeans' inner legs took the other leg's move, her stance 5 cm wider, and stretched five times at the shins). The arms
# stay with the trunk: kept apart there, a sleeve's points switched whole between the two at the armpit and tore (a's
# tee 875 faces turned over against 65).
LEGS = (("LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "LeftToeEnd"),
        ("RightLeg", "RightShin", "RightFoot", "RightToeBase", "RightToeEnd"))


def parts_of(weights, names):
    """Each skin point's part by its strongest bone: 0 the trunk, arms and head, 1 the left leg, 2 the right."""
    part_of_bone = {bone: number + 1 for number, bones in enumerate(LEGS) for bone in bones}
    return np.array([part_of_bone.get(names[bone], 0) for bone in weights.argmax(axis=1)])


def apart(nearest, other):
    """Whether a skin point of part `other` may not carry a garment point whose nearest skin point is of `nearest`."""
    return (nearest > 0) & (other > 0) & (nearest != other)


def point_normals(points, faces):
    """Each point's normal (the faces' round it, by area)."""
    return np.asarray(trimesh.Trimesh(points, faces, process=False).vertex_normals)


def registered(start, faces, target, target_faces, free, steps=REGISTER_STEPS, rounds=REGISTER_ROUNDS, agree=AGREE):
    """The skin (`start`, `faces`) laid onto the `target` surface: each round every point but the `free` ones is drawn
    to its closest place there (only on a face its normal agrees with by `agree`, within the step's reach), by its
    area, under a move kept smooth over the step's length (the cotangent bi-Laplacian on `start` over its lumped mass,
    times the length to the fourth). The laid points."""
    surface = generated_body.Surface(target, target_faces)
    laplacian, mass = prop_rig.cotangent_laplacian(np.asarray(start, float), faces)
    smooth = (laplacian @ sparse.diags(1.0 / mass) @ laplacian).tocsc()
    laid = np.asarray(start, float).copy()
    for length, reach in steps:
        for _ in range(rounds):
            places, triangles, _, distance = surface.closest(laid)
            facing = np.einsum("ij,ij->i", point_normals(laid, faces), surface.normals[triangles])
            weight = mass * ((distance < reach) & (facing > agree) & ~free)
            solve = splu((sparse.diags(weight) + length ** 4 * smooth).tocsc())
            pull = weight[:, None] * (places - laid)
            laid = laid + np.column_stack([solve.solve(np.ascontiguousarray(pull[:, axis])) for axis in range(3)])
    return laid


def ring_pairs(faces):
    """Each mesh edge both ways round: (from, to) point ids."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    return np.concatenate([edges, edges[:, ::-1]])


def surface_turns(laid, placed, faces):
    """Each point's turn (3 x 3) taking its ring of neighbours' offsets on the `laid` skin onto the same ring's on
    the `placed` skin (Kabsch: the rotation of their cross-covariance, never a mirror)."""
    first, second = ring_pairs(faces).T
    before, after = laid[second] - laid[first], placed[second] - placed[first]
    covariance = np.zeros((len(laid), 3, 3))
    np.add.at(covariance, first, np.einsum("pa,pb->pab", after, before))
    left, _, right = np.linalg.svd(covariance)
    sign = np.sign(np.linalg.det(left @ right))
    left[:, :, 2] *= sign[:, None]
    return left @ right


def point_areas(points, faces):
    """Each point's share of the area round it (a third of each face it is on)."""
    area = np.linalg.norm(np.cross(points[faces[:, 1]] - points[faces[:, 0]],
                                   points[faces[:, 2]] - points[faces[:, 0]]), axis=1) / 6.0
    shares = np.zeros(len(points))
    np.add.at(shares, faces.ravel(), np.repeat(area, 3))
    return shares


def carried(points, laid, normals, placed, turns, areas, parts, spread=SPREAD_M, near=NEAR, chunk=CHUNK,
            shares=FAR_SHARES):
    """`points` lying over the `laid` skin placed over the `placed` skin (one point order): each by the skin points
    round it, blended by `areas` and a smooth fall off (1 - (past / 3 reach)^2)^3 over how much further each is than the
    nearest, the reach `spread` or the point's way to the nearest times its share in `shares` (outside the laid skin,
    by its nearest's `normals`, or inside), the other leg's `parts` left out (`apart`): the point is laid at the blend
    of their placed places plus its offset from the blend of their laid places, turned by the blend of their turns.
    (The placed points, the share whose `near` nearest ran out before the fall off did.)"""
    tree = cKDTree(laid)
    out, short = np.zeros_like(points), 0
    for begin in range(0, len(points), chunk):
        part = points[begin:begin + chunk]
        distance, index = tree.query(part, k=min(near, len(laid)), workers=-1)
        outside = np.einsum("pa,pa->p", part - laid[index[:, 0]], normals[index[:, 0]]) > 0
        reach = np.maximum(spread, np.where(outside, shares[0], shares[1]) * distance[:, 0])[:, None]
        past = (distance - distance[:, :1]) / (3.0 * reach)
        fall = np.clip(1.0 - past ** 2, 0.0, None) ** 3 * areas[index] * ~apart(parts[index[:, :1]], parts[index])
        short += int((past[:, -1] < 1.0).sum())
        share = fall / fall.sum(axis=1, keepdims=True)
        foot = np.einsum("pk,pka->pa", share, laid[index])
        turn = np.linalg.svd(np.einsum("pk,pkab->pab", share, turns[index]))
        turn = turn[0] @ turn[2]
        out[begin:begin + chunk] = (np.einsum("pk,pka->pa", share, placed[index])
                                    + np.einsum("pab,pb->pa", turn, part - foot))
    return out, short / max(len(points), 1)


FOLD_LEAST_M = 0.00025  # a face under this high (its area over its longest edge) is a needle: it turns at any uneven
# move and shows nothing (a's puffer: 7 of the fit's 10 turned faces 0.004 to 0.22 mm high, the median face 1.84 mm,
# #223 12-14), so `folded` never counts it


def folded(before, after, faces, least=FOLD_LEAST_M):
    """The faces turned over from `before` to `after` (their normals more than square apart), of those at least
    `least` high before."""
    def normals(points):
        return np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    first, second = normals(before), normals(after)
    longest = np.max([np.linalg.norm(before[faces[:, side]] - before[faces[:, (side + 1) % 3]], axis=1)
                      for side in range(3)], axis=0)
    real = np.linalg.norm(first, axis=1) > np.maximum(least * longest, 1e-12)
    return int((real & (np.einsum("ij,ij->i", first, second) < 0)).sum())


UNTURN_ROUNDS = 12  # the rounds `unturned` gives a fitted model's turned faces (a's puffer's 3 were none in 7) ...
UNTURN_MOST_M = 0.005  # ... and the farthest it moves a point off its fit (there 3.0 mm): a real fold needs more


def unturned(before, after, faces, rounds=UNTURN_ROUNDS, most=UNTURN_MOST_M):
    """`after` with each face turned over from `before` moved as one, its corners sharing their mean move, until
    none is turned or `rounds` run out, never a point moved over `most` off `after`: (the points, the faces so
    moved). The fit's scales move a face's corners apart by under a millimetre where a crease pinches its model,
    and turned 3 of a's puffer's faces 0.6 to 1.3 mm high under her right arm, the carry's 1 (#223 fit, 12-14);
    smoothed over 3 to 20 mm the fit's moves turned 3 to 17. A real fold moves its faces' corners centimetres apart
    and is left for `folded` to count."""
    def normals(points):
        return np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    first, fit_moves, mended = normals(before), after - before, 0
    moves = fit_moves.copy()
    for _ in range(rounds):
        turned = np.flatnonzero(np.einsum("ij,ij->i", first, normals(before + moves)) < 0)
        moved = 0
        for face in faces[turned]:
            shared = moves[face].mean(axis=0)
            if np.linalg.norm(fit_moves[face] - shared, axis=1).max() <= most:
                moves[face], moved = shared, moved + 1
        if not moved:
            break
        mended += moved
    return before + moves, mended


def inside_skin(points, skin, faces):
    """How many `points` lie inside the skin (`skin`, `faces`: closed; ray parity, as `drawn_inside.inside_body`)."""
    return int(trimesh.Trimesh(skin, faces, process=False).contains(points).sum())


def sleeves_held(points, body):
    """The arm pose a model's sleeves hold on `body` (its bind): each arm turned (`worn.arm_pose_of`) to lie nearest
    the model by its upper arm and forearm alone (SLEEVE_BONES: a hand stands out of its cuff, and scored with it c's
    roll-neck turned her arms down into her trunk to the search's end): (posed joints, {side: [out, forward, mean
    miss m]})."""
    names, joints = [str(bone) for bone in body["names"]], body["joints"]
    held, read = joints.copy(), {}
    for side, bones in worn.ARM_BONES.items():
        miss, out, forward = worn.arm_pose_of(points, np.asarray(body["bind"], float), np.asarray(body["weights"], float),
                                              joints, names, side, bones=bones[:SLEEVE_BONES])
        read[side] = [float(out), float(forward), round(miss, 4)]
        held = worn.arm_posed(held, names, side, out, forward)
    return held, read


def sleeves_laid(points, faces, body):
    """A model whose sleeves hang otherwise than the pictured pose's arms (c's roll-neck, fitted with its sleeves down
    her sides) with them laid onto those arms: moved from the pose they hold (`sleeves_held`) to the pictured one by
    the posed skin's weights (`worn.pose_carried`), smoothed over its surface welded at its seams for some
    SLEEVE_SMOOTH_M (a smoothing round reaches about an edge, so the rounds are its square over the median edge's):
    (points, {side: [out, forward, mean miss m]})."""
    weights, joints = np.asarray(body["weights"], float), body["joints"]
    held, read = sleeves_held(points, body)
    _, first, index = np.unique(np.round(points, 6), axis=0, return_index=True, return_inverse=True)
    welded = index.ravel()[faces]
    edges = np.linalg.norm(points[first][welded] - points[first][np.roll(welded, 1, axis=1)], axis=2)
    rounds = int(np.ceil((SLEEVE_SMOOTH_M / max(float(np.median(edges)), 1e-6)) ** 2))
    moved = worn.pose_carried(points[first], welded, worn.skinned(body["bind"], weights, joints, held), weights, held,
                              layered.pictured_pose(body)[1], rounds)
    return moved[index.ravel()], read


def ray_hits(mesh, origins, ways):
    """Each ray's first hit on `mesh` along its `way` (m, inf for none) and how many times it crosses the mesh."""
    first = np.full(len(origins), np.inf)
    if not len(origins):
        return first, np.zeros(0, int)
    places, rays, _ = mesh.ray.intersects_location(origins, ways, multiple_hits=True)
    np.minimum.at(first, rays, np.einsum("pd,pd->p", places - origins[rays], ways[rays]))
    return first, np.bincount(rays, minlength=len(origins))


def turned_about(ways, axes, degrees):
    """`ways` turned by `degrees` about their `axes` (unit, one each; Rodrigues)."""
    angle = np.radians(degrees)
    return (ways * np.cos(angle) + np.cross(axes, ways) * np.sin(angle)
            + axes * np.einsum("pd,pd->p", axes, ways)[:, None] * (1.0 - np.cos(angle)))


def crossed_faces(mesh, skin_tree, skin_normals):
    """The faces turned toward the body seen from outside through a wall they crossed: met first by a ray from
    CROSSED_SEEN_M out along the skin's outward way over each face's middle, turned against that way, and the way out
    along their own normal crosses the model an odd number of times (they lie outside the wall under them), the first
    within CROSSED_M: (face ids, that first way m). Read point by point and unseen ones laid back too, a's tee's 779
    crossed points turned 3,357 faces over and its faces seen turned from the eye rose from 223 to 2,394 pixels; a's
    jeans' pit is a few 5 mm faces, its corners mostly not crossed."""
    middles = np.asarray(mesh.triangles_center)
    outward = skin_normals[skin_tree.query(middles)[1]]
    seen = mesh.ray.intersects_first(middles + outward * CROSSED_SEEN_M, -outward)
    seen = np.unique(seen[seen >= 0])
    seen = seen[np.einsum("pd,pd->p", mesh.face_normals[seen], outward[seen]) < 0.0]
    first, crossings = ray_hits(mesh, middles[seen] + mesh.face_normals[seen] * 2e-5, mesh.face_normals[seen])
    crossed = (crossings % 2 == 1) & (first < CROSSED_M) & ~inside_out(mesh)[seen]
    return seen[crossed], first[crossed]


def inside_out(mesh):
    """Each face: whether the piece of the model it is on is wound inside out (its signed volume below zero), so its
    faces turned toward the body are its outside, not a wall pushed through another."""
    corners = np.asarray(mesh.triangles)
    pieces = trimesh.graph.connected_component_labels(mesh.face_adjacency, node_count=len(corners))
    volume = np.bincount(pieces, np.einsum("pd,pd->p", corners[:, 0], np.cross(corners[:, 1], corners[:, 2])))
    return volume[pieces] < 0.0


def facing_lips(points, normals):
    """Each point's nearest point within SLIT_M ahead of it across air and facing it back (two walls of air between
    them, never the cloth's own other wall, which lies behind it): (its index, the way between them m, inf for none)."""
    distance, index = cKDTree(points).query(points, k=min(SLIT_NEAREST, len(points)), distance_upper_bound=SLIT_M,
                                            workers=-1)
    found = np.isfinite(distance)
    index = np.where(found, index, 0)
    ahead = np.einsum("pkd,pd->pk", points[index] - points[:, None], normals) > 0.3 * np.where(found, distance, 0.0)
    facing = found & ahead & (np.einsum("pkd,pd->pk", normals[index], normals) < -0.5)
    pick = np.where(facing, distance, np.inf).argmin(axis=1)
    rows = np.arange(len(points))
    return index[rows, pick], np.where(facing[rows, pick], distance[rows, pick], np.inf)


def open_through(mesh, middles, outward, across):
    """Which gaps let the eye through: a ray from SLIT_RAY_M[0] out along the skin's `outward` way through the gap's
    middle, tilted by SLIT_TILTS_DEG `across` the gap or along it, passes SLIT_RAY_M[1] under the middle without
    meeting the cloth. Meeting the skin first is not enough: a's tee lies inside her skin, and a crease on its chest
    whose walls the skin hid was taken for a slit and its walls laid over each other."""
    start, deep = SLIT_RAY_M
    along = np.cross(outward, across)
    along /= np.maximum(np.linalg.norm(along, axis=1, keepdims=True), 1e-12)
    through = np.zeros(len(middles), bool)
    for axis in (across, along):
        for degrees in SLIT_TILTS_DEG:
            down = -turned_about(outward, axis, degrees)
            origins = middles - down * start
            cloth, _ = ray_hits(mesh, origins, down)
            through |= cloth > start + deep
    return through


def spread_over(points, faces, need, ways, slope=MEND_SLOPE):
    """Each point's move: along the `ways` of the needing point nearest it over the surface (`need` > 0), by that
    one's need less `slope` times the way over the mesh's edges between them (none past it), so a lip's or a crossed
    wall's other wall and neighbours move with it and a wall across air never does."""
    count, needing = len(points), np.flatnonzero(need > 0.0)
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    length = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1) + 1e-9
    most = need.max()
    graph = sparse.coo_matrix((np.r_[length, length, (most - need[needing]) / slope + 1e-9],
                               (np.r_[edges[:, 0], edges[:, 1], np.full(len(needing), count)],
                                np.r_[edges[:, 1], edges[:, 0], needing])), shape=(count + 1, count + 1)).tocsr()
    way, before = dijkstra(graph, indices=count, return_predecessors=True, limit=most / slope + 1e-6)
    reached = np.flatnonzero(np.isfinite(way[:count]))
    owner = np.full(count + 1, -1)
    for point in reached[np.argsort(way[reached])]:  # nearer first: a point's predecessor is owned before it
        owner[point] = point if before[point] == count else owner[before[point]]
    moves = np.zeros_like(points)
    moves[reached] = ways[owner[reached]] * np.maximum(most - slope * way[reached], 0.0)[:, None]
    return moves


def standing_pieces(points, faces, skin):
    """A welded model's cloth standing over STUB_FOOT_M past the cloth's surface round it (the median outermost cloth
    over STUB_AROUND_M of the skin round each point's nearest skin point), in its pieces joined by the mesh's edges:
    (each point's way past that surface m, its piece: -1 for none, each piece's neck points: those with an edge to the
    cloth under STUB_FOOT_M)."""
    height, nearest = cKDTree(skin).query(points, workers=-1)
    outermost = np.full(len(skin), np.nan)
    np.fmax.at(outermost, nearest, height)
    worn_on = np.flatnonzero(np.isfinite(outermost))
    round_it = cKDTree(skin[worn_on]).query_ball_point(skin[worn_on], STUB_AROUND_M, workers=-1)
    surface = np.full(len(skin), np.nan)
    surface[worn_on] = [np.median(outermost[worn_on][near]) for near in round_it]
    past = height - surface[nearest]
    standing = past > STUB_FOOT_M
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    inside = edges[standing[edges[:, 0]] & standing[edges[:, 1]]]
    _, piece = connected_components(sparse.coo_matrix((np.ones(len(inside)), (inside[:, 0], inside[:, 1])),
                                                      shape=(len(points),) * 2), directed=False)
    piece = np.where(standing, piece, -1)
    leaving = edges[standing[edges[:, 0]] != standing[edges[:, 1]]]
    necks = np.unique(np.where(standing[leaving[:, 0]], leaving[:, 0], leaving[:, 1]))
    return past, piece, {label: necks[piece[necks] == label] for label in np.unique(piece[necks])}


def stubs(points, faces, skin, skin_normals):
    """The stubs on a welded model (STUB_AROUND_M to STUB_ROUND; `standing_pieces`): (its points, its neck's points,
    the skin's outward way at the neck) for each, with the loose pieces standing within STUB_CLEAR_M of it (the
    tab's curled tip holds some). A loose piece is never a stub by itself. Neither opening (it wipes out every thin
    wall) nor height against the surface round alone (c's coat, trousers and roll-neck stand that far out in many
    places: their folds, hems and collars) tells it; the narrow neck, the clearance and the cloth all round the neck
    do."""
    past, piece, necks = standing_pieces(points, faces, skin)
    loose = np.flatnonzero((piece >= 0) & ~np.isin(piece, list(necks)))
    found = []
    for label, neck in necks.items():
        part = np.flatnonzero(piece == label)
        if past[part].max() < STUB_PAST_M:
            continue
        outward = skin_normals[cKDTree(skin).query(points[neck].mean(axis=0))[1]]
        offsets = points[neck] - points[neck].mean(axis=0)
        if 2.0 * np.linalg.norm(offsets - np.outer(offsets @ outward, outward), axis=1).max() >= STUB_NECK_M:
            continue
        rest = np.ones(len(points), bool)
        rest[part] = False
        if cKDTree(points[rest]).query(points[part], workers=-1)[0].max() < STUB_CLEAR_M:
            continue
        if surface_round(points, part, neck, outward)[1] < STUB_ROUND:
            continue
        near = np.isfinite(cKDTree(points[part]).query(points[loose], distance_upper_bound=STUB_CLEAR_M)[0])
        found.append((np.r_[part, np.flatnonzero(np.isin(piece, piece[loose[near]]))], neck, outward))
    return found


def surface_round(points, part, neck, outward):
    """The cloth's surface round a stub's neck: its height along the skin's `outward` way over the neck's middle (the
    median of the upper half of the cloth within STUB_RING_M round the neck) and in how many of STUB_SECTORS sectors
    round the neck that surface lies (within STUB_RING_M of that height)."""
    middle = points[neck].mean(axis=0)
    along = (points - middle) @ outward
    across = points - middle - along[:, None] * outward
    wide = np.linalg.norm(across, axis=1)
    reach = wide[neck].max()
    ring = (wide > reach) & (wide < reach + STUB_RING_M) & (np.abs(along) < STUB_AROUND_M)
    ring[part] = False
    level = np.median(along[ring][along[ring] >= np.median(along[ring])])
    first = np.cross(outward, np.eye(3)[np.argmin(np.abs(outward))])
    first /= np.linalg.norm(first)
    second = np.cross(outward, first)
    on = ring & (np.abs(along - level) < STUB_RING_M)
    turn = np.arctan2(across[on] @ second, across[on] @ first)
    return level, len(np.unique(np.floor((turn + np.pi) / (2.0 * np.pi) * STUB_SECTORS).astype(int) % STUB_SECTORS))


def stub_cut(points, faces, part, neck, outward):
    """`points` with a stub (`stubs`: its `part`, its `neck` and the skin's `outward` way there) cut off and its place
    closed flat: the stub and its foot (the cloth joined to the neck through points standing over STUB_FOOT_LEFT_M past
    the cloth's surface round the neck, `surface_round`, within STUB_RING_M past the neck's reach of its middle) laid
    on that surface, the stub's own points drawn in to the neck's reach: a disc where the neck was."""
    level, _ = surface_round(points, part, neck, outward)
    middle = points[neck].mean(axis=0)
    along = (points - middle) @ outward
    across = points - middle - along[:, None] * outward
    wide = np.linalg.norm(across, axis=1)
    reach = wide[neck].max()
    stub = np.zeros(len(points), bool)
    stub[part] = True
    joined = stub | ((along > level + STUB_FOOT_LEFT_M) & (wide <= reach + STUB_RING_M))
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    edges = edges[joined[edges[:, 0]] & joined[edges[:, 1]]]
    _, piece = connected_components(sparse.coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])),
                                                      shape=(len(points),) * 2), directed=False)
    laid_flat = (joined & (piece == piece[neck[0]])) | stub
    held = np.where(stub, np.minimum(1.0, reach / np.maximum(wide, 1e-9)), 1.0)
    laid = points.copy()
    laid[laid_flat] = middle + across[laid_flat] * held[laid_flat, None] + level * outward
    return laid


def mended(points, faces, skin, skin_faces):
    """The model with its slits closed and its crossed walls undone before it is carried (#223 hems): two walls
    facing each other across a gap under SLIT_M that lets the eye through to the skin (`facing_lips`, `open_through`)
    laid SLIT_OVERLAP_M past each other, and a face turned toward the body seen through the wall it crossed
    (`crossed_faces`) laid CROSSED_GAP_M back under it, each move spread over the surface (`spread_over`) and the
    moves smoothed over MEND_SMOOTH_M, the model welded where its points coincide (glTF splits them at UV seams).
    Only what lies outside the skin is read: a's tee, drawn 5 cm inside her bust, met the skin first everywhere and
    8,625 of its points were taken for lips. Last, each stub (`stubs`) is cut off and its place closed flat
    (`stub_cut`).
    `skin` is the body it is placed on: (points, {how many points were lips, how many faces crossed, each stub's
    points, the most a point moved mm})."""
    _, first_of, index = np.unique(np.round(points, 6), axis=0, return_index=True, return_inverse=True)
    index = index.ravel()
    welded, welded_faces = points[first_of], index[faces]
    mesh = trimesh.Trimesh(welded, welded_faces, process=False)
    normals = np.asarray(mesh.vertex_normals)
    _, crossings = ray_hits(mesh, welded + normals * 2e-5, normals)
    skin_mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    skin_normals = np.asarray(skin_mesh.vertex_normals)
    skin_tree = cKDTree(skin)
    outside = ~skin_mesh.contains(welded)
    crossed, under = crossed_faces(mesh, skin_tree, skin_normals)
    keep = outside[welded_faces[crossed]].all(axis=1)
    crossed, under = crossed[keep], under[keep]
    partner, gap = facing_lips(welded, normals)
    lips = np.flatnonzero(np.isfinite(gap) & (crossings % 2 == 0) & outside & outside[partner])
    middles = 0.5 * (welded[lips] + welded[partner[lips]])
    across = (welded[partner[lips]] - welded[lips]) / gap[lips, None]
    lips = lips[open_through(mesh, middles, skin_normals[skin_tree.query(middles)[1]], across)]
    need, ways = np.zeros(len(welded)), normals.copy()
    need[lips] = gap[lips] / 2.0 + SLIT_OVERLAP_M / 2.0
    ways[lips] = (welded[partner[lips]] - welded[lips]) / gap[lips, None]
    corners = welded_faces[crossed].ravel()
    np.maximum.at(need, corners, np.repeat(under + CROSSED_GAP_M, 3))
    ways[corners] = np.repeat(mesh.face_normals[crossed], 3, axis=0)
    moves = np.zeros_like(welded)
    if need.any():
        moves = sheet_bound.smoothed(spread_over(welded, welded_faces, need, ways),
                                     sheet_bound.surface_laplacian(welded, welded_faces), MEND_SMOOTH_M)
    laid = welded + moves
    cut = stubs(welded, welded_faces, skin, skin_normals)
    for part, neck, outward in cut:
        laid = stub_cut(laid, welded_faces, part, neck, outward)
    moves = laid - welded
    return laid[index], {"lips": len(lips), "crossed": len(crossed), "stubs": [len(part) for part, _, _ in cut],
                         "moved_mm_most": round(float(np.linalg.norm(moves, axis=1).max()) * 1000, 2)}


SIDES = ("Left", "Right")
LAYER_ROOM_M = 0.005  # a garment the photo hides is fitted this far inside the one over it, a layer's room (the
# bind's 4 to 6 mm)
LAYER_REACH_M = 0.015  # the outer model's walls over a point are read off its points over the skin within this of the
# point's own skin point (the skin's points lie some 5 mm apart; `outer_walls`)
LAYER_ROUNDS = 8  # the layer's needs read again and met this many times at most (`layered_in`: each round's field
# meets its needs only nearly, and a moved point's skin point changes; at 4 rounds 36.5% of b's sleeves and 33.6% of
# c's stood past their outer's inner wall less 2 mm, at 8 28.5% and 30.6%)
LAYER_MET_M = 0.0005  # ... until no point needs more than this
LAYER_SMOOTH_M = 0.03  # the layer's needs are read on the garment's height off the skin smoothed over this
# (`relief_smoothed`: a fold of c's roll-neck, 1 to 3 cm across, moves whole with its neighbours; read point by point
# its folds were crushed into the layer, 49 faces turned over, the carry's 2)
LAYER_SPREAD_M = 0.04  # ... and its move is one field over the garment smooth over this (`layer_field`; at 0.03 c's
# roll-neck turned 8 faces over, the carry's 2; at 0.04 none)
LAYER_FREE = 0.01  # ... a point needing nothing held toward no move this much against a needing one toward its need
WAY_SMOOTH_M = 0.06  # a point's way out of the skin and its arms' share smoothed over this of the garment before
# its way is scaled
ARM_SMOOTH_M = 0.04  # a skin point's share of each arm, smoothed over this of the skin (the armpit's blend)
STRETCH_EASE_M = 0.03  # a sleeve's stretch starts at the elbow, a hem's at the waist, eased in over this either side
FIT_ROUNDS = 6  # the scales are met together this many rounds a pass (each scale moves the others' measures)
SCALE_RANGE = (0.2, 4.0)  # a level's scale is kept within this
FIT_STEP = 0.05  # each scale's pull on every measure is read by moving it this much (its log) alone
SCALE_COST = 0.02  # a scale moved e times from where its round started costs as much as this much of a measure
# missed (met one by one, a's puffer's chest width, set by her armpits where the way points forward and the arm takes
# half, was pushed to 2.94 for 1.2 cm, its shoulders and collar with it: 843 faces turned over, #223 fit, 12-14)
FIT_DAMPING = 1e-3  # a round's step starts damped by this share of each scale's own pull (Levenberg-Marquardt) ...
FIT_TRIES = 6  # ... raised fourfold up to this many times while the step misses more than it met
NECK_FADE_M = 0.06  # a neck band's scale fades out over this under it when no chest scale is under it
FIT_PASSES = 2  # the lengths and the scales met this many times in turn (scaled out, c's coat's hem fell 1.6 cm)
ARM_PARTS = (("upper", "Arm", "ForeArm"), ("fore", "ForeArm", "Hand"))  # a sleeve's widths: across each bone's middle
SLEEVE_SPAN = (0.2, 0.8)  # ... cut through the sleeve's faces whose middles lie over this share of that bone (never
# the same sleeve's other part, bent toward it), when its cut reaches COVER_M past the middle either way
ARM_CHAIN = ("Arm", "ForeArm", "Hand")  # an arm's bones, shoulder to wrist joint
LEG_PARTS = (("thigh", "Leg", "Shin"), ("shin", "Shin", "Foot"))  # a lower garment's leg widths, as a sleeve's: across
# each leg bone's middle. Unfitted, the trouser legs kept their own model's widths, wider than the photo's (#223 cbulk,
# 12-18: c's 0.13 to 0.14 m a leg drawn 0.15 against her photo's 0.11 to 0.12; b's 0.14 to 0.16 against 0.12 to 0.13;
# a's 0.18 to 0.21 against 0.15 to 0.16)
LEG_CHAIN = ("Leg", "Shin", "Foot")  # a leg's bones, hip to ankle joint
LEG_SHOWN_M = 0.01  # a leg's cut on the whole model is shown in a front picture when the model's whole cut there
# reaches no more than this past it on either side (c's thighs lie under her coat: unseen, never a target)
MODEL_GAP_M = 0.01  # the whole model's cut and the photo's silhouette part into runs (a leg, the trunk, an arm) at a
# gap this wide


def joint_places(posed, names):
    """Each posed joint's place: {name: (x, y, z)}."""
    return {name: np.asarray(posed[index])[:3, 3] for index, name in enumerate(names)}


def arm_shares(skin, faces, weights, names, sigma=ARM_SMOOTH_M):
    """Each skin point's share of the left and the right arm (points x 2): 1 where its strongest bone is that arm's
    (`measure.arm_side`), smoothed over `sigma` of the skin."""
    side = np.array([measure.arm_side(name) or "" for name in names])[np.asarray(weights).argmax(axis=1)]
    hard = np.stack([side == each for each in SIDES], axis=1).astype(float)
    return np.clip(sheet_bound.smoothed(hard, sheet_bound.surface_laplacian(skin, faces), sigma), 0.0, 1.0)


def on_skin(field, skin_faces, triangles, shares):
    """A skin points' field (points x n) read at closest places (their `triangles` and barycentric `shares`)."""
    return np.einsum("pk,pkc->pc", shares, field[skin_faces[triangles]])


def skin_offsets(points, surface, skin_mesh):
    """Each point's closest place on the skin (`surface`), its way out from there (a unit way, the face's normal on
    it) and its signed way off the skin (m, under 0 inside it by ray parity): (places, triangles, shares, outward,
    signed)."""
    places, triangles, shares, distance = surface.closest(points)
    inside = skin_mesh.contains(points)
    way = (points - places) / np.maximum(distance, 1e-12)[:, None] * np.where(inside, -1.0, 1.0)[:, None]
    outward = np.where((distance > 1e-7)[:, None], way, surface.normals[triangles])
    return places, triangles, shares, outward, np.where(inside, -distance, distance)


def offsets_scaled(points, ways, signed, scale):
    """`points` moved along their `ways` out from their `signed` way off the skin to that way as `scaled_off`
    gives it: one inside the skin stays where it is."""
    return points + ways * (scaled_off(signed, scale) - signed)[:, None]


def ways_smoothed(points, faces, outward, on_arm, sigma=WAY_SMOOTH_M):
    """The points' `outward` ways off the skin and their arms' share (`on_arm`) smoothed over `sigma` of the
    garment's surface (`sheet_bound.smoothed`), the ways left shorter where they disagree (between two limbs a point
    moves less, never across): both are read at a point's closest skin place, which jumps between neighbours (a
    collar over the shoulder's ridge, 5 mm apart for faces of 1.8; a coat's side under the arm, 37 mm from the arm to
    the trunk), and scaled by its own b's jacket turned 4,929 faces over at 1.7 times its chest's way, c's coat 348
    (#223 fit, 2026-12-13); by these, 17 and 8: (ways, share)."""
    smooth = sheet_bound.smoothed(np.column_stack([outward, on_arm]), sheet_bound.surface_laplacian(points, faces),
                                  sigma)
    return smooth[:, :3], np.clip(smooth[:, 3:], 0.0, 1.0).reshape(np.shape(on_arm))


def scaled_off(signed, scale):
    """A `signed` way off the skin (m) times its `scale` (over 0) where it is outside the skin, kept where it is
    inside: a TRELLIS.2 garment's inner wall lies inside the skin (the sheets are made from its outer wall and the
    `inside` step gates the drawn garment), and lifted out it was squashed through the outer wall (#223 fit: b's
    hoodie 2994 faces turned over, its sheet then in 2 pieces). The walls' order along each way is kept."""
    return np.where(signed > 0.0, signed * scale, signed)


def ramp(along, ease=STRETCH_EASE_M):
    """0 under -`ease`, `along` itself over `ease`, a parabola between that meets both smoothly."""
    along = np.asarray(along, float)
    return np.where(along <= -ease, 0.0, np.where(along >= ease, along, (along + ease) ** 2 / (4.0 * ease)))


def sleeve_stretched(points, share, shoulder, elbow, wrist, past, goal):
    """`points` with the sleeve of the arm (`share`: each point's) stretched or shrunk along the arm's axis (shoulder
    to wrist joint) from its `elbow` on, so its end `past` the wrist (m) comes `goal` past it."""
    length = float(np.linalg.norm(wrist - shoulder))
    axis = (wrist - shoulder) / length
    from_elbow = float((elbow - shoulder) @ axis)
    stretch = (length + goal - from_elbow) / (length + past - from_elbow) - 1.0
    along = (points - shoulder) @ axis
    return points + axis * (stretch * ramp(along - from_elbow) * share)[:, None]


def hem_stretched(points, share, waist, hem, goal):
    """`points` with the trunk (`share`: each point's) stretched or shrunk down from the `waist` height, so its hem
    at the height `hem` comes to `goal` (m, one frame)."""
    stretch = (waist - goal) / (waist - hem) - 1.0
    moved = points.copy()
    moved[:, 1] -= stretch * ramp(waist - points[:, 1]) * share
    return moved


def sleeve_widths(points, faces, joint, side, parts=ARM_PARTS):
    """The widths (m) of one sleeve (`faces`: the `side` arm's sleeve only) at ARM_PARTS as a front picture shows
    them: its cut across the middle of each of the arm's bones (`joint`), on the faces over SLEEVE_SPAN of it, where
    its cut reaches COVER_M past the middle either way, spanned across the arm in the picture's plane (square to the
    arm and to the front's z): {"<side>.<part>": width}. A front picture shows a sleeve's width, never its depth: its
    girth read off the whole model put the model's guessed depth in its target, and c's coat's upper sleeves, carried
    0.47 round, were fitted to 0.35 at SCALE_RANGE's floor (0.20 and 0.47, #223 fit, 12-15)."""
    found = {}
    for part, start, end in parts:
        head, tail = np.asarray(joint[side + start], float), np.asarray(joint[side + end], float)
        length = float(np.linalg.norm(tail - head))
        axis = (tail - head) / length
        along = (points[faces].mean(axis=1) - head) @ axis / length
        near = faces[(along >= SLEEVE_SPAN[0]) & (along <= SLEEVE_SPAN[1])]
        reach = (points[np.unique(near)] - head) @ axis / length if len(near) else np.zeros(0)
        cover = measure.COVER_M / length
        if len(reach) and reach.min() <= 0.5 - cover and reach.max() >= 0.5 + cover:
            cut = measure.section(points, near, (head + tail) / 2.0, axis)
            across = np.cross(axis, [0.0, 0.0, 1.0])
            if len(cut) >= 3 and np.linalg.norm(across) > 1e-9:
                found[f"{side}.{part}"] = float(np.ptp(cut @ (across / np.linalg.norm(across))))
    return found


SPANS = ("width", "depth")  # a trunk level's spans: across (x) and front to back (z)
UNSHOWN = ("girth_m", "depth_m")  # a trunk's measures no front picture shows, never a photo's target: the whole
# model's depth is the generator's guess, boxy and deep (c's coat's waist 37.7 cm deep for 38.6 wide, 1.265 round
# against her carried 1.090; its width 38.6 against 38.1), and met it laid her coat out into a tent (chest round scale
# 1.83, width 1.53, depth 0.82, waist width 0.81; #223 fit, 12-15); they are recorded, never a photo's target, and a
# depth is only bounded by the body's own (`body_bounds`)
TRUNK_LEVELS = ("skirt", *measure.GIRTH_LEVELS)  # a trunk's span levels, low to high: a long garment's skirt (over
# the thighs' middle, `trunk_levels`) under measure's girth levels
SHOWN_LEVELS = ("skirt", "hip", "waist")  # the trunk's levels a photo's width is taken at (the skirt's under the
# hands: unread, c's coat's flare stood 3.4 to 5.0 cm wider than her photo at 0.55 to 0.65 m, #223 12-19): the chest's
# lies under the arm,
# the trunk's side there hidden by the upper sleeve and parted from it by the labels (fitted to c's coat's 39.6 cm
# from her carried 36.5, its chest width's scale ran to SCALE_RANGE's top, 4.0, the coat's chest 1.096 to 1.218 round)
SHOWN_SLEEVE = "fore"  # the one part of a sleeve a photo's width is taken off: the upper sleeve hangs against the
# trunk, its inner edge unseen, and the labels part it from the trunk short of its armhole (c's coat's upper sleeve read
# 9.4 cm across, its forearm 10.7, the cut through both labels 12.1: fitted to it, her upper sleeves went to 0.20 and
# 0.47 of their way off the arm); her photo's forearm reads 9.4 to 10.2 cm across


TRUNK = ("Hips", "Spine1", "Spine2", "Chest", "Neck1")  # the joints the trunk's middle runs through, low to high


def trunk_levels(joint):
    """The heights (m) a trunk is measured at off the joints: measure.fit_levels' and the `skirt`'s, the middle of the
    thighs (the hip joints' and knees' heights' mean, where the joints hold legs), where a long garment hangs under
    the hands."""
    thighs = [(joint[side + "Leg"][1] + joint[side + "Shin"][1]) / 2.0 for side in SIDES
              if side + "Leg" in joint and side + "Shin" in joint]
    return {**measure.fit_levels(joint), **({"skirt": float(np.mean(thighs))} if thighs else {})}


def trunk_middle(joint, height):
    """The trunk's middle (x, z) at `height`: its TRUNK joints' places in `joint` interpolated by height (the nearest
    one's past them)."""
    chain = sorted((joint[name] for name in TRUNK if name in joint), key=lambda place: place[1])
    heights = [place[1] for place in chain]
    return np.array([np.interp(height, heights, [place[axis] for place in chain]) for axis in (0, 2)])


def round_levels(points, faces, joint, levels, asked):
    """Of the `asked` levels, those at which the cloth's cut goes round the trunk: the cut's hull in the level's plane
    holds the trunk's middle there (`trunk_middle`). A tape's girth means nothing on a strip lying over the trunk: c's
    scarf's ends, hanging inside her open coat's front, read 0.36 m round at the chest as their hull and failed the fit
    gate's layers as 0.025 over the coat's 1.096 (#223, 12-16); her open coat's cut, its front parted, still goes round
    her."""
    found = []
    for level in asked:
        cut = measure.section(points, faces, np.array([0.0, levels[level], 0.0]), np.array([0.0, 1.0, 0.0]))[:, [0, 2]]
        if len(cut) < 3 or np.linalg.matrix_rank(cut - cut.mean(axis=0)) < 2:
            continue
        hull = ConvexHull(cut).equations
        if (hull[:, :2] @ trunk_middle(joint, levels[level]) + hull[:, 2] <= 0.0).all():
            found.append(level)
    return found


def covered_spans(points, faces, levels):
    """The width (x) and depth (z) (m) of the cloth's cut at each level it covers (as `measure.covered_girths`):
    {"<level>.width": m, "<level>.depth": m} (c's coat met her photo's girths but stood 5 cm too wide at the waist and
    6.6 at the shoulders, its photo's girth in its depth, #223 12-14)."""
    found = {}
    for level in measure.covered_girths(points, faces, levels, [level for level in TRUNK_LEVELS if level in levels]):
        cut = measure.section(points, faces, np.array([0.0, levels[level], 0.0]), np.array([0.0, 1.0, 0.0]))
        if len(cut) >= 3:
            found.update({f"{level}.width": float(np.ptp(cut[:, 0])), f"{level}.depth": float(np.ptp(cut[:, 2]))})
    return found


def trunk_scales(heights, ways, levels, scales):
    """Each point's trunk scale: its levels' (`level_scales`), each level's width scale ("<level>.width") on the share
    of its way that points across (x) and its depth scale on the share that points front or back (z), a level without
    them its one scale; a level's round scale ("<level>.round") on the corners between, by 4 a (1 - a) of the across
    share a (none on the x and z axes, all of it at 45 degrees), so the girth moves while the width and depth stay
    (b's jacket met both spans and missed its photo's girths, 5.2 cm over at the hip and 3.3 under at the waist: its
    cut's shape is not the photo's, #223 12-14)."""
    trunk = {level: scale for level, scale in scales.items() if "." not in level}
    spans = [{**trunk, **{key.split(".")[0]: scale for key, scale in scales.items() if key.endswith("." + span)}}
             for span in SPANS]
    rounds = {level: scales.get(f"{level}.round", 1.0) for level in spans[0]}
    if spans[0] == spans[1] and all(scale == 1.0 for scale in rounds.values()):
        return level_scales(heights, levels, spans[0])
    whole = np.einsum("ij,ij->i", ways, ways)
    across = np.where(whole > 1e-12, (ways[:, 0] ** 2 + 0.5 * ways[:, 1] ** 2) / np.maximum(whole, 1e-12), 0.5)
    blend = across * level_scales(heights, levels, spans[0]) + (1.0 - across) * level_scales(heights, levels, spans[1])
    return blend * (1.0 + 4.0 * across * (1.0 - across) * (level_scales(heights, levels, rounds) - 1.0))


def sleeve_scales(points, shares, joint, scales):
    """Each point's scale off the skin from its sleeves': each arm's `shares` times its `scales`
    ("<side>.<part>", 1 where not fitted) blended along the arm (shoulder to wrist joint) between its bones' middles,
    the nearer one's past them."""
    total = np.zeros(len(points))
    for number, side in enumerate(SIDES):
        total += shares[:, number] * arm_scales(points, joint, side, scales)
    return total


def arm_scales(points, joint, side, scales, parts=ARM_PARTS, chain=ARM_CHAIN):
    """Each point's scale off the skin by the `side` arm's sleeve `scales` ("<side>.<part>", 1 where not fitted)
    blended along the arm (shoulder to wrist joint) between its bones' middles, the nearer one's past them (a leg's
    by its `parts` along its `chain`, hip to ankle)."""
    own = [scales.get(f"{side}.{part}", 1.0) for part, _, _ in parts]
    if own == [1.0, 1.0]:
        return np.ones(len(points))
    shoulder, elbow, wrist = (np.asarray(joint[side + name], float) for name in chain)
    axis = (wrist - shoulder) / np.linalg.norm(wrist - shoulder)
    middles = [((shoulder + elbow) / 2.0 - shoulder) @ axis, ((elbow + wrist) / 2.0 - shoulder) @ axis]
    return np.interp((points - shoulder) @ axis, middles, own)


def off_bones(points, joint, side, chain=ARM_CHAIN):
    """Each point's way (unit) out from the nearest place on the `side` arm's bones (shoulder to elbow to wrist
    joint; a leg's by its `chain`)."""
    best, nearest = np.full(len(points), np.inf), np.zeros_like(points)
    for start, end in zip(chain, chain[1:]):
        head, tail = np.asarray(joint[side + start], float), np.asarray(joint[side + end], float)
        reach = np.clip((points - head) @ (tail - head) / float((tail - head) @ (tail - head)), 0.0, 1.0)
        place = head + reach[:, None] * (tail - head)
        distance = np.linalg.norm(points - place, axis=1)
        closer = distance < best
        best[closer], nearest[closer] = distance[closer], place[closer]
    return (points - nearest) / np.maximum(best, 1e-9)[:, None]


def sleeves_moved(points, shares, joint, signed, scales):
    """Each point's move by its sleeves' scales: its `signed` way off the skin scaled by each arm's (`arm_scales`),
    times that arm's `shares`, out from the arm's bones (`off_bones`), never along its smoothed way off the skin: a
    sleeve's inner side lies between the arm and the trunk, where the smoothed way is short and turned along the
    trunk, so scaled along it a's puffer's upper sleeves stayed 0.457 and 0.451 round at SCALE_RANGE's floor against
    her photo's 0.40 (#223 fit, 12-14); out from the bones, 0.412 and 0.388, 4 faces turned over."""
    moved = np.zeros_like(points)
    for number, side in enumerate(SIDES):
        way = scaled_off(signed, arm_scales(points, joint, side, scales)) - signed
        if np.any(way):
            moved += off_bones(points, joint, side) * (shares[:, number] * way)[:, None]
    return moved


def legs_moved(points, shares, joint, signed, scales):
    """Each point's move by its legs' scales ("<side>.thigh", "<side>.shin"), as `sleeves_moved`'s by a sleeve's: its
    `signed` way off the skin scaled along the leg, times that leg's `shares`, out from the leg's bones."""
    moved = np.zeros_like(points)
    for number, side in enumerate(SIDES):
        way = scaled_off(signed, arm_scales(points, joint, side, scales, LEG_PARTS, LEG_CHAIN)) - signed
        if np.any(way):
            moved += off_bones(points, joint, side, LEG_CHAIN) * (shares[:, number] * way)[:, None]
    return moved


def leg_side(name):
    """The side ("Left" or "Right") whose leg the joint `name` is (its thigh, shin or foot), else None."""
    for side, bones in zip(SIDES, LEGS):
        if name in bones:
            return side
    return None


def leg_shares(skin, faces, weights, names, sigma=ARM_SMOOTH_M):
    """Each skin point's share of the left and the right leg (points x 2): 1 where its strongest bone is that leg's
    (`leg_side`), smoothed over `sigma` of the skin, as `arm_shares`."""
    side = np.array([leg_side(name) or "" for name in names])[np.asarray(weights).argmax(axis=1)]
    hard = np.stack([side == each for each in SIDES], axis=1).astype(float)
    return np.clip(sheet_bound.smoothed(hard, sheet_bound.surface_laplacian(skin, faces), sigma), 0.0, 1.0)


def level_scales(heights, levels, scales, fade=NECK_FADE_M):
    """Each height's scale between the `scales` of its levels (their heights in `levels`), the nearest one's past
    the lowest and the highest; 1 with no scales. A neck band's scale with no chest's under it fades to 1 over `fade`
    under the band (c's roll-neck, its neck the only measure the photo shows, was laid out whole by its collar's
    scale: 6 cm off her sides)."""
    anchors = {levels[level]: scale for level, scale in scales.items()}
    if "neck" in scales and "chest" not in scales:
        anchors[levels["neck"] - fade] = 1.0
    if not anchors:
        return np.ones(len(heights))
    order = sorted(anchors)
    return np.interp(heights, order, [anchors[height] for height in order])


def worn_measures(points, faces, arm, joint, floor, levels, gaps, kinds, ridges=None, leg=None):
    """A worn garment's measures of the `kinds` asked (the targets' keys), flat: each `girth_m.<level>`, `width_m.<level>`
    and `depth_m.<level>` (`covered_spans`) of its trunk
    (the points under half an arm's share, `arm`) it covers, its trunk's `hem_m` over the `floor`, each
    `sleeve_past_m.<side>` (its points over half that arm's share) past the wrist, each `sleeve_width_m.<side>.<part>`
    of that sleeve's faces (`sleeve_widths`), each `shoulder_m.<side>`, its top over that shoulder's ridge (`ridges`,
    `ridges_of`'s; `ridge_air`'s highest) and its neck band's median way off
    the skin (`gap_m`: the points' `gaps` over the band's floor, of the points outside the skin: the photo's way is its
    outer surface's, and a point inside the skin the fit keeps where it is, `scaled_off`; counted, the welded roll-neck's
    inner wall drew c's collar's median to -3 mm and the fit could not scale it toward the photo's 20.5, #223 fit), and
    each `leg_width_m.<side>.<part>` of the faces over half that leg's share (`leg`, `sleeve_widths` at LEG_PARTS)."""
    trunk, found = arm.sum(axis=1) < 0.5, {}
    if any(kind.startswith("girth_m.") for kind in kinds):
        trunk_faces = faces[trunk[faces].all(axis=1)]
        girths = measure.covered_girths(points, trunk_faces, levels)
        found.update({f"girth_m.{level}": girths[level] for level in round_levels(points, trunk_faces, joint, levels, [
            level for level in girths if f"girth_m.{level}" in kinds])})
    if any(kind.split("_m.")[0] in SPANS for kind in kinds):
        spans = covered_spans(points, faces[trunk[faces].all(axis=1)], levels)
        found.update({f"{key.split('.')[1]}_m.{key.split('.')[0]}": value for key, value in spans.items()
                      if f"{key.split('.')[1]}_m.{key.split('.')[0]}" in kinds})
    if "hem_m" in kinds and trunk.any():
        found["hem_m"] = measure.hem_height(points[trunk, 1], floor)
    for number, side in enumerate(SIDES):
        sleeve = arm[:, number] >= 0.5
        if f"sleeve_past_m.{side}" in kinds and sleeve.any():
            found[f"sleeve_past_m.{side}"] = measure.sleeve_past(points[sleeve], joint[side + "Arm"],
                                                                 joint[side + "Hand"])
        if any(kind.startswith(f"sleeve_width_m.{side}.") for kind in kinds):
            widths = sleeve_widths(points, faces[sleeve[faces].all(axis=1)], joint, side)
            found.update({f"sleeve_width_m.{key}": value for key, value in widths.items()
                          if f"sleeve_width_m.{key}" in kinds})
        if f"shoulder_m.{side}" in kinds and ridges is not None and len(ridges[side.lower()]):
            top = ridge_air(points, ridges[side.lower()], highest=True)
            if np.isfinite(top):
                found[f"shoulder_m.{side}"] = top
    for number, side in enumerate(SIDES):
        if leg is not None and any(kind.startswith(f"leg_width_m.{side}.") for kind in kinds):
            own = leg[:, number] >= 0.5
            widths = sleeve_widths(points, faces[own[faces].all(axis=1)], joint, side, LEG_PARTS)
            found.update({f"leg_width_m.{key}": value for key, value in widths.items()
                          if f"leg_width_m.{key}" in kinds})
    band = (points[:, 1] >= levels["neck"]) & (gaps > 0.0)
    if "gap_m" in kinds and band.any():
        found["gap_m"] = float(np.median(gaps[band]))
    return found


def labelled_faces(faces, face_label, label_names, wanted):
    """The faces labelled one of `wanted` (a labels npz's 1-based `face_label` over its `label_names`)."""
    numbers = [list(label_names).index(name) + 1 for name in wanted]
    return faces[np.isin(face_label, numbers)]


def photo_measures(points, faces, face_label, label_names, fit, body, body_faces, joint):
    """The photo's own measures of a garment (its record's `photo_fit`: the labels of its `trunk`, `sleeves` and
    `neck`) off the person's labelled whole model (`points`, `faces`, placed on her own body) against her own body
    (`body`, `body_faces`) and joints, flat as `worn_measures`: only what a front picture shows (UNSHOWN never), a
    trunk's SHOWN_LEVELS widths and hem, each sleeve's end and its SHOWN_SLEEVE width (a sleeve point, or face by
    its middle, on the left arm's side of the shoulders' middle is the left's), each leg's LEG_PARTS widths of its
    `legs` labels where the picture shows them (`leg_shown`; a face by its middle on the left leg's side of the hips is
    the left's) and the neck band's median way off her body."""
    floor, levels, found = body[:, 1].min(), trunk_levels(joint), {}
    if fit.get("trunk"):
        trunk = labelled_faces(faces, face_label, label_names, fit["trunk"])
        spans = covered_spans(points, trunk, levels)
        found.update({f"width_m.{key.split('.')[0]}": value for key, value in spans.items()
                      if key.split(".")[0] in SHOWN_LEVELS and key.endswith(".width")})
        found["hem_m"] = measure.hem_height(points[np.unique(trunk), 1], floor)
    if fit.get("sleeves"):
        sleeve_faces = labelled_faces(faces, face_label, label_names, fit["sleeves"])
        sleeve = points[np.unique(sleeve_faces)]
        middle = (joint["LeftArm"][0] + joint["RightArm"][0]) / 2.0
        left = np.sign(sleeve[:, 0] - middle) == np.sign(joint["LeftArm"][0] - middle)
        left_faces = np.sign(points[sleeve_faces].mean(axis=1)[:, 0] - middle) == np.sign(joint["LeftArm"][0] - middle)
        for side, mine, own in zip(SIDES, (left, ~left), (left_faces, ~left_faces)):
            if mine.any():
                found[f"sleeve_past_m.{side}"] = measure.sleeve_past(sleeve[mine], joint[side + "Arm"],
                                                                     joint[side + "Hand"])
            found.update({f"sleeve_width_m.{key}": value
                          for key, value in sleeve_widths(points, sleeve_faces[own], joint, side).items()
                          if key.endswith("." + SHOWN_SLEEVE)})
    if fit.get("legs"):
        leg_faces = labelled_faces(faces, face_label, label_names, fit["legs"])
        middle = joint["Hips"][0]
        left = np.sign(points[leg_faces].mean(axis=1)[:, 0] - middle) == np.sign(joint["LeftLeg"][0] - middle)
        for side, own in zip(SIDES, (left, ~left)):
            widths = sleeve_widths(points, leg_faces[own], joint, side, LEG_PARTS)
            found.update({f"leg_width_m.{key}": value for key, value in widths.items()
                          if leg_shown(points, faces, leg_faces[own], part_middle(joint, key))})
    if fit.get("neck"):
        middles = points[labelled_faces(faces, face_label, label_names, fit["neck"])].mean(axis=1)
        middles = middles[middles[:, 1] >= levels["neck"]]
        if len(middles):
            found["gap_m"] = float(np.median(generated_body.Surface(body, body_faces).closest(middles)[3]))
    return found


def part_middle(joint, key):
    """The middle (x, y, z) of the limb part a "<side>.<part>" width is read at: its LEG_PARTS or ARM_PARTS bones'."""
    side, part = key.split(".")
    start, end = next((start, end) for name, start, end in LEG_PARTS + ARM_PARTS if name == part)
    return (np.asarray(joint[side + start], float) + np.asarray(joint[side + end], float)) / 2.0


def runs_of(values, gap):
    """The sorted `values` parted at gaps over `gap`: [(start, end)]."""
    values = np.sort(np.asarray(values, float))
    if not len(values):
        return []
    cut = np.flatnonzero(np.diff(values) > gap)
    return list(zip(np.r_[values[0], values[cut + 1]], np.r_[values[cut], values[-1]]))


def run_at(runs, value, reach=0.0):
    """The run of `runs` holding `value` (within `reach`), else None."""
    return next(((start, end) for start, end in runs if start - reach <= value <= end + reach), None)


def cut_runs(points, faces, height, gap=MODEL_GAP_M):
    """The across (x) runs of the faces' cut by the level plane at `height`, as a front picture's row shows them."""
    cut = measure.section(points, faces, np.array([0.0, height, 0.0]), np.array([0.0, 1.0, 0.0]))
    return runs_of(cut[:, 0], gap) if len(cut) else []


def leg_shown(points, faces, own, middle, reach=LEG_SHOWN_M):
    """Whether a front picture shows the leg's cloth (`own`, its faces) at its part's `middle`: the whole model's
    cut (`faces`) there reaches no more than `reach` past the leg's own on either side (c's thighs lie under her
    coat, whose cut there is the model's)."""
    mine = run_at(cut_runs(points, own, middle[1]), middle[0], reach)
    whole = run_at(cut_runs(points, faces, middle[1]), middle[0], reach)
    return mine is not None and whole is not None and whole[0] >= mine[0] - reach and whole[1] <= mine[1] + reach


def photo_ratios(points, faces, mask, places, centre):
    """The photo's silhouette width over the whole model's at each of `places` ({key: (x, y, z)}), each read across
    the run holding the place (a leg, the trunk), the model's in its cut at the place's height (`cut_runs`), the
    photo's in its `mask`'s row there (the person's cutout, scaled sole to top onto the model's floor to top, its
    column off the model's `centre` (x, y, z) laid on the median column of the mask's row at that height), only where
    the row parts into as many runs as the cut (an arm against the trunk in the photo but apart on the model joins
    the trunk's run: c's waist read 1.48 times the model's, b's jacket's 1.35), or into more, none of them over the
    model's run holding the place and that one's over none of the cut's others (`run_alone`: a hand apart in the
    photo beside a trunk the model draws without it; unread, her coat's skirt under her hands kept the model's own
    width as its target, 46.9 cm against her photo's 44.0, #223 12-19): {key: ratio}, a place either misses left
    out. TRELLIS.2 draws the person wider than her photo: the fit's targets read off the model alone stood
    2 to 3 cm over the photo's at c's coat and 1.5 to 2.5 cm a leg (her head, 0.24 m across, within 1%; #223 cbulk,
    12-18)."""
    rows = np.flatnonzero(mask.any(axis=1))
    top, sole = rows[0], rows[-1]
    floor = points[:, 1].min()
    per_m = (sole - top) / (points[:, 1].max() - floor)

    def row_of(height):
        return int(np.clip(round(sole - (height - floor) * per_m), 0, len(mask) - 1))

    centre_col = float(np.median(np.flatnonzero(mask[row_of(centre[1])])))
    found = {}
    for key, place in places.items():
        cut = cut_runs(points, faces, place[1])
        row = [((start - centre_col) / per_m + centre[0], (end - centre_col) / per_m + centre[0])
               for start, end in runs_of(np.flatnonzero(mask[row_of(place[1])]), MODEL_GAP_M * per_m)]
        model, photo = run_at(cut, place[0]), run_at(row, place[0], MODEL_GAP_M)
        if model is not None and photo is not None and model[1] > model[0] and (len(row) == len(cut) or (
                len(row) > len(cut) and run_alone(model, photo, row) and run_alone(photo, model, cut))):
            found[key] = float((photo[1] - photo[0]) / (model[1] - model[0]))
    return found


def run_alone(run, other, runs):
    """Whether `run` overlaps none of `runs` but `other` (the run matched to it there)."""
    return not any(start <= run[1] and end >= run[0] for start, end in runs if (start, end) != other)


def photo_narrowed(targets, ratios):
    """The `targets` with each width the photo's `ratios` read a ratio for times it (`width_m.<level>` and
    `leg_width_m.<side>.<part>`, by their keys' places)."""
    return {key: value * ratios.get(key, 1.0) for key, value in targets.items()}


def ratio_places(targets, joint, levels):
    """The places the widths among `targets` are read at: a trunk level's middle (`trunk_middle`) at its height, a
    leg part's middle (`part_middle`)."""
    places = {}
    for key in targets:
        kind, _, rest = key.partition(".")
        if kind == "width_m" and rest in levels:
            x, z = trunk_middle(joint, levels[rest])
            places[key] = np.array([x, levels[rest], z])
        elif kind == "leg_width_m":
            places[key] = part_middle(joint, rest)
    return places


def hidden_kinds(sides=SIDES):
    """Every measure a hidden garment is held inside the one over it by: each level's girth and spans, the hem, each
    sleeve's end and widths, each shoulder's top and the neck band's way off the skin. Read on the photo's seen
    measures alone (#223 fit, 12-15: girths no longer among them), b's hoodie kept its own girths and stood 5.6 cm
    round outside his jacket at the chest; never read over the shoulders and the neck, its tops stood 27 mm (median)
    over his jacket's inner wall there and its hood 50 mm (#223 layer, 12-16)."""
    return ({f"{kind}.{level}" for kind in ("girth_m", *(f"{span}_m" for span in SPANS))
             for level in measure.GIRTH_LEVELS} | {"hem_m", "gap_m"} | {f"sleeve_past_m.{side}" for side in sides}
            | {f"sleeve_width_m.{side}.{part}" for side in sides for part, _, _ in ARM_PARTS}
            | {f"shoulder_m.{side}" for side in sides})


def hidden_targets(over, own, room=LAYER_ROOM_M):
    """A garment the photo hides under another: of its `own` measures (as carried), those past a layer's `room`
    inside the measures of the one `over` it (as carried and fitted), brought back to there, never blown out to them (c's knit roll-neck under
    her coat would have been laid out to the coat's girths and hem): a girth over the over's less 2 pi room, a sleeve
    ending less than room short of the over's, a span or a sleeve's width less than twice room, a shoulder's top or
    the neck band's way off the skin less than room under the over's, a hem less than room over the over's; a level's other span kept as carried when only one is brought back (so both are
    fitted: b's hoodie, its depth alone brought in, kept its girth by its sides and stood 7.7 cm deeper than his
    jacket's photo, #223 12-14); all unseen: (targets, unseen)."""
    bounds = {"girth_m": lambda value, limit: min(value, limit - 2.0 * np.pi * room),
              "sleeve_width_m": lambda value, limit: min(value, limit - 2.0 * room),
              "width_m": lambda value, limit: min(value, limit - 2.0 * room),
              "depth_m": lambda value, limit: min(value, limit - 2.0 * room),
              "sleeve_past_m": lambda value, limit: min(value, limit - room),
              "shoulder_m": lambda value, limit: min(value, limit - room),
              "gap_m": lambda value, limit: min(value, limit - room),
              "hem_m": lambda value, limit: max(value, limit + room)}
    targets = {}
    for key, value in own.items():
        kind = key.split(".")[0]
        if key in over and kind in bounds and bounds[kind](value, over[key]) != value:
            targets[key] = bounds[kind](value, over[key])
    for key in [key for key in targets if key.split("_m.")[0] in SPANS]:
        level = key.split(".", 1)[1]
        targets.update({f"{span}_m.{level}": own[f"{span}_m.{level}"] for span in SPANS
                        if f"{span}_m.{level}" not in targets and f"{span}_m.{level}" in own})
    return targets, sorted(targets)


def body_bounds(targets, measured, skin, skin_faces, skin_arm, skin_leg, joint, levels, layers=None):
    """The depths and widths no picture shows, bounded by the body's own plus the room the photo gives the garment
    beside them: at each SHOWN_LEVELS level with a width target, a depth over the depth cloth has hanging from the
    body above it (`hung_depth`) plus a layer's room front and back (LAYER_ROOM_M) for each of the `layers`
    ({level: count}, `layers_under`) worn under it there; each upper sleeve whose forearm has a width target, a width
    over the arm's own there plus the room the photo gives the forearm over its arm (`sleeve_bounds`); and on each leg
    with one LEG_PARTS width a target (its other unseen: a thigh under a coat), the other's width over the body's there
    plus twice that room (the depth a bound carries to another trunk level held over the body's own there by
    `depths_held`, off the fit's first pass). Only a `measured` span past its bound is brought to it, never one under
    it blown out:
    {key: bound}. The model's depth and upper sleeves are TRELLIS.2's guess: c's coat stood 0.33 to 0.36 m deep on
    0.21 to 0.26 m of her, its trousers' thighs under the coat 1.5 to 2.5 cm a leg wide of her photo's shins' room, and
    the fit left both as carried (#223 cbulk, 12-18); bounded by the body's depth plus the photo's side room (an open
    coat's side room comes from hanging off the shoulders, never from standing off the front and back), her coat stood
    31.3 cm deep at the waist on 21.6 of her, and her coat's upper sleeves, never bounded, 4.0 cm off her arm all
    round where her photo's forearm gives 2.3 (#223 12-19)."""
    bounds, layers = sleeve_bounds(targets, measured, skin, skin_faces, skin_arm, joint), layers or {}
    trunk = skin[skin_arm.sum(axis=1) < 0.5]
    top = np.mean([joint[side + "Arm"][1] for side in SIDES if side + "Arm" in joint] or [trunk[:, 1].max()])
    for level in SHOWN_LEVELS:
        width, depth = f"width_m.{level}", f"depth_m.{level}"
        if width in targets and depth in measured and level in levels:
            bound = hung_depth(trunk, joint, levels[level], top) + 2.0 * LAYER_ROOM_M * layers.get(level, 0)
            if measured[depth] > bound:
                bounds[depth] = bound
    for number, side in enumerate(SIDES):
        keys = [f"leg_width_m.{side}.{part}" for part, _, _ in LEG_PARTS]
        if sum(key in targets for key in keys) != 1:
            continue
        own = skin_faces[(skin_leg[:, number] >= 0.5)[skin_faces].all(axis=1)]
        legs = sleeve_widths(skin, own, joint, side, LEG_PARTS)
        seen = [key for key in keys if key in targets and key.split("_m.")[1] in legs]
        for key in keys:
            if key in targets or len(seen) != 1 or key not in measured or key.split("_m.")[1] not in legs:
                continue
            room = max(targets[seen[0]] - legs[seen[0].split("_m.")[1]], 0.0) / 2.0
            if measured[key] > legs[key.split("_m.")[1]] + 2.0 * room:
                bounds[key] = legs[key.split("_m.")[1]] + 2.0 * room
    return bounds


def depths_held(bounds, carried, measured, skin, skin_faces, skin_arm, joint, levels, layers):
    """The trunk depths the `bounds`' depths carried under their floor, held there (`fitted`, off its first pass): a
    level's fit scale is carried to the levels with none (`level_scales`, the nearest one's past the highest), so at
    each TRUNK_LEVELS level with no bound of its own whose `carried` depth (as fitted) falls under its floor, the
    body's own depth there (the deeper of `hung_depth` and its trunk skin's cut, `covered_spans`) plus a layer's room
    front and back for itself and each of the `layers` worn under it (so the innermost one, fitted a layer inside the
    next, keeps its own room off the body), its depth is held at that floor, never past its `measured`
    depth (as carried: never blown out): {key: depth}. Carried up from b's jacket's waist bound (0.2746 on its
    measured 0.3237), its chest came from 0.2814 to 0.2532 on 0.2496 of him with his hoodie under it; the hoodie's
    hidden chest target, 0.2481, fell under his chest, its chest depth's scale ran to 0.23 and it turned 456 faces over
    (the carry's 105; the jacket unbounded, 51, #223 12-19)."""
    if not any(key.startswith("depth_m.") for key in bounds):
        return {}
    trunk_faces = skin_faces[(skin_arm.sum(axis=1) < 0.5)[skin_faces].all(axis=1)]
    trunk, cut = skin[skin_arm.sum(axis=1) < 0.5], covered_spans(skin, trunk_faces, levels)
    top = np.mean([joint[side + "Arm"][1] for side in SIDES if side + "Arm" in joint] or [trunk[:, 1].max()])
    held = {}
    for level in [level for level in TRUNK_LEVELS if level in levels]:
        depth = f"depth_m.{level}"
        if depth in bounds or depth not in carried or depth not in measured:
            continue
        floor = (max(hung_depth(trunk, joint, levels[level], top), cut.get(f"{level}.depth", 0.0))
                 + 2.0 * LAYER_ROOM_M * (layers.get(level, 0) + 1))
        if carried[depth] < floor:
            held[depth] = min(measured[depth], floor)
    return held


def hung_depth(trunk, joint, height, top):
    """The depth (m) cloth has hanging from the body above `height`: the `trunk` skin's (its points) deepest front and
    back off the trunk's middle (`trunk_middle`, the `joint`s') from `height` up to `top` (the shoulders), as a
    garment hangs down from the bust and the shoulder blades along the body. Read straight down, c's pictured pose,
    her chest 6 cm behind her waist, gave 28.5 cm at her waist on 21.8 of her; along her trunk, 23.9 (#223 12-19)."""
    above = trunk[(trunk[:, 1] >= height) & (trunk[:, 1] <= top)]
    if not len(above):
        return 0.0
    return float(np.ptp(above[:, 2] - trunk_middle(joint, above[:, 1])[1]))


def sleeve_bounds(targets, measured, skin, skin_faces, skin_arm, joint):
    """Each upper sleeve's width bound (`body_bounds`): where its forearm's width is a target and its upper width is
    `measured` and none, the arm's own upper width (its skin's, `sleeve_widths`) plus the room the target gives the
    forearm over the arm's forearm (never under none), only where the measured width is past it: {key: bound}."""
    bounds = {}
    for number, side in enumerate(SIDES):
        fore, upper = f"sleeve_width_m.{side}.fore", f"sleeve_width_m.{side}.upper"
        if fore not in targets or upper in targets or upper not in measured:
            continue
        own = skin_faces[(skin_arm[:, number] >= 0.5)[skin_faces].all(axis=1)]
        arm = sleeve_widths(skin, own, joint, side)
        if f"{side}.fore" in arm and f"{side}.upper" in arm:
            bound = arm[f"{side}.upper"] + max(targets[fore] - arm[f"{side}.fore"], 0.0)
            if measured[upper] > bound:
                bounds[upper] = bound
    return bounds


def layers_under(person, name):
    """How many garments of the `person` record are worn under her garment `name` at each TRUNK_LEVELS level: the
    ones the photo hides under it (their `photo_fit`'s `under`) at every level, and her lower garments (a `legs`
    photo fit) at the hip and the skirt: {level: count}."""
    garments = [garment for garment in person.get("garments", ()) if garment["name"] != name]
    hidden = sum(garment.get("photo_fit", {}).get("under") == name for garment in garments)
    lower = sum(bool(garment.get("photo_fit", {}).get("legs")) for garment in garments)
    return {level: hidden + (lower if level in ("hip", "skirt") else 0) for level in TRUNK_LEVELS}


def lengths_met(points, arm, joint, floor, levels, measured, targets):
    """`points` with each sleeve and the hem the `targets` ask stretched there (`sleeve_stretched`, `hem_stretched`)
    from their `measured` ends."""
    for number, side in enumerate(SIDES):
        key = f"sleeve_past_m.{side}"
        if key in targets and key in measured:
            points = sleeve_stretched(points, arm[:, number], joint[side + "Arm"], joint[side + "ForeArm"],
                                      joint[side + "Hand"], measured[key], targets[key])
    if "hem_m" in targets and "hem_m" in measured:
        points = hem_stretched(points, 1.0 - arm.sum(axis=1), levels["waist"], floor + measured["hem_m"],
                               floor + targets["hem_m"])
    return points


def scale_target(name):
    """The target a scale is met against: a level's girth (its "<level>.round" too), its span ("<level>.width"), a
    sleeve's girth ("<side>.<part>") or the neck band's way off the skin."""
    level, _, part = name.partition(".")
    return ("gap_m" if name == "neck" else f"{part}_m.{level}" if part in SPANS
            else f"girth_m.{level}" if part in ("", "round")
            else f"leg_width_m.{name}" if part in [leg for leg, _, _ in LEG_PARTS] else f"sleeve_width_m.{name}")


def scales_met(scales, measures_of, targets, rounds=FIT_ROUNDS):
    """The `scales` moved together so their measures (`measures_of(scales)`) meet their targets (`scale_target`):
    each round every scale's pull on every measure read by moving it FIT_STEP alone, then one damped least-squares step
    on them all (Levenberg-Marquardt, in the scales' logs, kept within SCALE_RANGE), every scale's move from where it
    started costing SCALE_COST_M. Met one by one, each by its own measure's ratio, the scales sharing the armpit
    fought: a's puffer's chest width ran to 2.94 and her upper sleeves to the range's floor (#223 fit, 12-14). A
    measure not read keeps its target."""
    names = list(scales)
    keys, logs = [scale_target(name) for name in names], np.log([scales[name] for name in names])

    def missed(logs):
        measured = measures_of(dict(zip(names, np.exp(logs).tolist())))
        return np.r_[[measured.get(key, targets[key]) / targets[key] - 1.0 for key in keys], SCALE_COST * logs]

    rows, damping = missed(logs), FIT_DAMPING
    for _ in range(rounds if names else 0):
        pull = np.column_stack([(missed(logs + FIT_STEP * unit) - rows) / FIT_STEP for unit in np.eye(len(names))])
        normal, down = pull.T @ pull, -pull.T @ rows
        for _ in range(FIT_TRIES):
            trial = np.clip(logs + np.linalg.solve(normal + damping * np.diag(np.diag(normal)), down),
                            *np.log(SCALE_RANGE))
            trial_rows = missed(trial)
            if trial_rows @ trial_rows < rows @ rows:
                logs, rows, damping = trial, trial_rows, damping / 4.0
                break
            damping *= 4.0
    return dict(zip(names, np.exp(logs).tolist()))


def scales_fitted(points, read, faces, joint, floor, levels, targets, rounds=FIT_ROUNDS):
    """Each fitted level's scale of the `points`' way off the skin (`read`: closest places, ways out, signed ways and
    arm shares of the points; a level's scale read at a point's own height, its width and depth each their own only
    when both are targets (else its girth's: b's hoodie under his jacket, only its depth past the jacket's, lost its
    girth's scale and came 13 cm in at the chest, #223 12-14; with its girth too, its corners' round scale; with its
    width alone, a width scale and its depth as carried; with its depth alone, a body bound's hold (`depths_held`), a
    depth scale and its width as carried), an arm's
    points' by their sleeve's widths along the arm out from its bones (`sleeves_moved`), the trunk's along their ways,
    with their arm shares smoothed (`ways_smoothed`), a leg's points' by its widths along the leg out from its bones
    (`legs_moved`, by their leg shares as carried), all met together in `rounds` (`scales_met`): (the points laid by
    them, the scales)."""
    _, outward, signed, arm, *leg = read
    leg = leg[0] if leg else np.zeros_like(arm)  # a read without its leg shares (a top): no leg moves
    ways, shares = ways_smoothed(points, faces, outward, arm)
    on_arm = np.clip(shares.sum(axis=1), 0.0, 1.0)
    spanned = [level for level in TRUNK_LEVELS if all(f"{span}_m.{level}" in targets for span in SPANS)]
    scales = {level: 1.0 for level in measure.GIRTH_LEVELS if f"girth_m.{level}" in targets and level not in spanned}
    scales.update({f"{level}.{span}": 1.0 for level in TRUNK_LEVELS for span in SPANS if f"{span}_m.{level}" in targets
                   and level not in spanned and level not in scales})
    scales.update({f"{level}.{span}": 1.0 for level in spanned for span in SPANS})
    scales.update({f"{level}.round": 1.0 for level in spanned if f"girth_m.{level}" in targets})
    scales.update({"neck": 1.0} if "gap_m" in targets else {})
    scales.update({f"{side}.{part}": 1.0 for side in SIDES for part, _, _ in ARM_PARTS
                   if f"sleeve_width_m.{side}.{part}" in targets})
    scales.update({f"{side}.{part}": 1.0 for side in SIDES for part, _, _ in LEG_PARTS
                   if f"leg_width_m.{side}.{part}" in targets})

    def laid(scales):
        trunk = trunk_scales(points[:, 1], ways, levels, scales)
        scale = trunk * (1.0 - on_arm) + sleeve_scales(points, shares, joint, scales)
        moved = offsets_scaled(points, ways * (1.0 - on_arm)[:, None], signed, trunk) + sleeves_moved(
            points, shares, joint, signed, scales) + legs_moved(points, leg, joint, signed, scales)
        return moved, scaled_off(signed, scale)

    def measures_of(scales):
        moved, gaps = laid(scales)
        return worn_measures(moved, faces, arm, joint, floor, levels, gaps, targets, leg=leg)

    scales = scales_met(scales, measures_of, targets, rounds)
    return laid(scales)[0], scales


def outer_walls(over, skin, skin_faces, reach=LAYER_REACH_M):
    """The outer model's (`over`, its points) inner and outer wall over each skin point: the least and the most height
    off the skin (`worn.signed_off`) of its points outside the skin whose skin point lies within `reach` of it (inf and
    -inf where none): (inner, outer)."""
    tree, _ = worn.skin_lookup(skin, skin_faces)
    heights = worn.signed_off(over, skin, skin_faces)[0]
    feet = tree.query(over, workers=-1)[1]
    outside = heights > 0.0
    low, high = np.full(len(skin), np.inf), np.full(len(skin), -np.inf)
    np.minimum.at(low, feet[outside], heights[outside])
    np.maximum.at(high, feet[outside], heights[outside])
    spots = np.flatnonzero(np.isfinite(low))  # read from the outer model's skin points out (the head's skin is dense)
    near = tree.query_ball_point(skin[spots], reach, workers=-1)
    owners, reached = np.repeat(spots, [len(found) for found in near]), np.concatenate(near).astype(int)
    inner, outer = np.full(len(skin), np.inf), np.full(len(skin), -np.inf)
    np.minimum.at(inner, reached, low[owners])
    np.maximum.at(outer, reached, high[owners])
    return inner, outer


def layer_needs(points, skin, skin_faces, walls, lying, room=LAYER_ROOM_M, floor=None):
    """Each point's need (m) to lie a layer's `room` inside the outer model's inner wall over its skin point (`walls`,
    `outer_walls`; never nearer the skin than `floor`, garments.THICKNESS_M by default) and each `lying` one's to lie
    `room` over its outer wall: (in, out), none where no outer model lies over the skin."""
    if floor is None:
        from tools.characters import garments
        floor = garments.THICKNESS_M
    tree, _ = worn.skin_lookup(skin, skin_faces)
    heights, feet = worn.signed_off(points, skin, skin_faces)[0], tree.query(points, workers=-1)[1]
    inner, outer = walls[0][feet], walls[1][feet]
    inward = np.where(~lying & np.isfinite(inner), np.maximum(heights - np.maximum(inner - room, floor), 0.0), 0.0)
    outward = np.where(lying & np.isfinite(outer), np.maximum(outer + room - heights, 0.0), 0.0)
    return inward, outward


def skin_ways(points, faces, skin, skin_faces):
    """Each point's way out of the skin (its skin point's normal) smoothed over the garment (`ways_smoothed`: shorter
    where they disagree, between two limbs)."""
    tree, normals = worn.skin_lookup(skin, skin_faces)
    return ways_smoothed(points, faces, normals[tree.query(points, workers=-1)[1]], np.zeros(len(points)))[0]


NEEDLE_COT = 1e3  # a face with a corner's cotangent this large is a needle (prop_rig.cotangent_laplacian clips there)


def needle_faces(points, faces, most=NEEDLE_COT):
    """The faces with a corner whose cotangent reaches `most` (an angle within 0.06 degrees of none or of a half
    turn): `prop_rig.cotangent_laplacian` clips their cotangents there, and so clipped they no longer agree, so each
    makes the Laplacian indefinite and `layer_field`'s system with it (a's tee: its least eigenvalue -0.27, the next
    3.6e-7, four needle faces of 489,125). Solved on the cloud's pod, whose carry laid her tee a few microns otherwise
    than this PC's, the field moved one point 13 mm from such a face 23.7 mm in alone, and the fit turned 26 faces
    over, the carry's 7 (#223, 12-17). Its negative weights alone kept, every one set to none, b's hoodie's hood and
    body moved apart along its line and turned 116 faces over, the carry's 104."""
    corners = points[faces]
    found = np.zeros(len(faces), bool)
    for corner in range(3):
        first = corners[:, (corner + 1) % 3] - corners[:, corner]
        second = corners[:, (corner + 2) % 3] - corners[:, corner]
        cross = np.linalg.norm(np.cross(first, second), axis=1)
        found |= np.abs(np.einsum("ij,ij->i", first, second)) >= most * cross
    return found


def layer_field(points, faces, needs, kept, spread=LAYER_SPREAD_M, free=LAYER_FREE):
    """The smooth move (points x 3) meeting the `needs` (each point's signed way, points x 3) as soft targets: the
    field least in its points' misses (a needing or `kept` point's in full, any other `free` toward no move) plus
    its change over the garment's surface over `spread` (the cotangent Laplacian over the lumped mass,
    prop_rig.cotangent_laplacian; one sparse solve), so neighbours move together across every line between needs.
    Weighed by its edges' lengths alone (sheet_bound.surface_laplacian) a TRELLIS.2 model's long thin faces barely
    held their far corners: c's roll-neck's move changed by up to 1.8 times an edge's length along it. Its needle faces
    (`needle_faces`) are left out of the Laplacian, so its system stays positive definite."""
    held = np.where(kept | (np.linalg.norm(needs, axis=1) > 0.0), 1.0, free)
    mass = prop_rig.cotangent_laplacian(points, faces)[1]
    laplacian = prop_rig.cotangent_laplacian(points, faces[~needle_faces(points, faces)])[0]
    system = (sparse.diags(mass * held) - 0.5 * spread * spread * laplacian).tocsc()
    return splu(system).solve((mass * held)[:, None] * needs)


def relief_smoothed(points, faces, skin, skin_faces, smooth=LAYER_SMOOTH_M):
    """The garment with its height off the skin (worn.signed_off) smoothed over `smooth` of its surface
    (sheet_bound.smoothed), each point moved along its skin point's normal: its folds' relief taken off, its shape
    kept (its points smoothed, a tube 10 cm round shrank some 5 mm at 3 cm)."""
    heights, _, normals = worn.signed_off(points, skin, skin_faces)
    flat = sheet_bound.smoothed(heights, sheet_bound.surface_laplacian(points, faces), smooth)
    return points + (flat - heights)[:, None] * normals


def layered_in(points, faces, over, skin, skin_faces, hood, seen, neck, room=LAYER_ROOM_M, rounds=LAYER_ROUNDS,
               smooth=LAYER_SMOOTH_M):
    """A garment the photo hides under another (`over`: that one's points and faces, as carried and fitted) laid a
    layer's `room` inside it everywhere the outer model lies over the same skin (`outer_walls`, `layer_needs`), its
    hood lying out over it as worn (worn.lying_over: its band's points over it and the wall under them, of those over
    its own body alone, worn.over_own, and over the hood's own fold round the `neck` joint alone,
    worn.over_collar) laid
    `room` over its outer wall instead, and the part the photo sees (`seen`) never moved in: the needs read on the
    garment's height off the skin smoothed over `smooth` (`relief_smoothed`), so a fold moves with its neighbours,
    and met by one smooth field over the whole garment (`layer_field`) along the skin's way smoothed over the cloth
    (`skin_ways`), read again `rounds` times. Each model was made alone on the bare mannequin, so the two take the
    same room: b's hoodie stood past his jacket's inner wall over 92% of his shoulders' tops (27 mm, median), 63% of
    his trunk and 73% of his sleeves, its hood draped over his shoulders 50 to 112 mm past it, and the jacket's sheet,
    made over the two, stood 7 to 11 cm off his shoulders where its model stands 2.4 to 3.3 cm (#223 layer, 12-16).
    Met by two fields, one in and one out, each point by its own need, the move turned 1771 of b's faces over at his
    neck and hood (the carry's 104) and crushed c's roll-neck's folds (49, the carry's 2); pushed in, c's roll-neck's
    collar, which her photo shows standing 20.5 mm off her neck over her coat's, stood 9.6 mm off it inside the coat
    model's collar hugging her neck: (points, {lying, moved_in, moved_out, short: the points still needing over
    LAYER_MET_M, most_mm})."""
    hood = worn.over_own(points, faces, skin, skin_faces, hood) if hood.any() else hood  # its hood, never its body
    lying = (worn.lying_over(points, faces, *over, skin, skin_faces, hood, neck) if hood.any()
             else np.zeros(len(points), bool))
    walls, ways = outer_walls(over[0], skin, skin_faces), skin_ways(points, faces, skin, skin_faces)
    smoothed = relief_smoothed(points, faces, skin, skin_faces, smooth)
    move = np.zeros_like(points)
    for _ in range(rounds):
        inward, outward = layer_needs(smoothed + move, skin, skin_faces, walls, lying, room)
        inward[seen] = 0.0
        if max(inward.max(initial=0.0), outward.max(initial=0.0)) <= LAYER_MET_M:
            break
        move += layer_field(points, faces, (outward - inward)[:, None] * ways, seen)
    moved = points + move
    left = layer_needs(smoothed + move, skin, skin_faces, walls, lying, room)
    left[0][seen] = 0.0
    way = np.linalg.norm(move, axis=1)
    return moved, {"lying": int(lying.sum()), "moved_in": int((way[~lying] > LAYER_MET_M).sum()),
                   "moved_out": int((way[lying] > LAYER_MET_M).sum()),
                   "short": int(((left[0] > LAYER_MET_M) | (left[1] > LAYER_MET_M)).sum()),
                   "most_mm": round(float(way.max(initial=0.0)) * 1000, 1)}


NECK_SKIN = ("Neck1", "Neck2", "Head")  # the skin a garment's neck band lies over: its points these bones carry most


def neck_band(points, skin, weights, names, height, bones=NECK_SKIN, hooded=False):
    """A garment's neck band, the part its photo's neck measure (`gap_m`) sees: its points over `height` (the neck
    band's floor) whose nearest skin point the neck's `bones` carry most, never the shoulders' tops beside it. Taken as
    every point over that height, half of c's roll-neck's (5,111 of 10,127) lay over her shoulders, which rise past
    it, were never laid inside her coat, and stood 22 mm over her left shoulder's ridge (median) against her coat's
    14, its hidden target 9.5; her coat's sheet, made over it, rose 4.4 cm there (#223 12-19). A hooded garment's band
    stays every point over that height: its photo reads the neck measure off the hood's foot, and held to the neck's
    skin alone b's hood was pressed into his jacket and its top turned 246 faces over, the carry's 105; no rule tried
    tells a hood's inner wall from the body's there (#223 12-19, four rounds)."""
    if hooded:
        return points[:, 1] >= height
    carried = np.isin(np.asarray(names)[np.argmax(weights, axis=1)], bones)
    return (points[:, 1] >= height) & carried[cKDTree(skin).query(points, workers=-1)[1]]


def fitted(points, faces, skin, skin_faces, weights, names, posed, targets, over=None, passes=FIT_PASSES,
           hooded=False, layers=None):
    """A carried garment fitted to its photo's `targets` on the skin it is carried onto (its `posed` joints), `passes`
    times: each sleeve and its hem stretched to their ends (`lengths_met`), then each point's way off the skin scaled
    by its level (`scales_fitted`: the widths and the neck band's way, blended over height, the arms' points kept; a
    point inside the skin kept where it is, `scaled_off`), what no picture shows bounded by the body (`body_bounds`)
    and a depth those bounds carry under the body's own and its layers' room held there after the first pass
    (`depths_held`). With no targets the points as carried. A garment the photo
    hides under another takes its targets from that one as carried and fitted (`over`: its points and faces, measured
    in `hidden_kinds`; `hidden_targets`) and its own as carried, and is then laid a layer inside it everywhere but its
    neck band when its photo gives that band's way (`gap_m`: seen), its hood out over it when it is `hooded`
    (`layered_in`). Each point's share of the arms is read once, as carried: read
    again after each pass, a's puffer's side pushed out under her arm was taken for her sleeve, which the fit had met,
    and measured 0.52 round against 0.40 (#223 fit, 12-14). (The points, {targets, unseen, before, after, scales,
    and under another its `layer`})."""
    joint, floor = joint_places(posed, names), skin[:, 1].min()
    levels, surface = trunk_levels(joint), generated_body.Surface(skin, skin_faces)
    skin_mesh, skin_arm = trimesh.Trimesh(skin, skin_faces, process=False), arm_shares(skin, skin_faces, weights, names)
    skin_leg = leg_shares(skin, skin_faces, weights, names)

    def read(points, limbs=None):
        places, triangles, shares, outward, signed = skin_offsets(points, surface, skin_mesh)
        if limbs is None:
            limbs = [on_skin(field, skin_faces, triangles, shares) for field in (skin_arm, skin_leg)]
        return places, outward, signed, *limbs

    ridges = ridges_of(skin, skin_faces, weights, names)[0]

    def measured(points, state, kinds):
        return worn_measures(points, faces, state[3], joint, floor, levels, state[2], kinds, ridges, state[4])

    recorded = {f"{kind}.{level}" for kind in UNSHOWN for level in TRUNK_LEVELS} | {
        f"sleeve_width_m.{side}.{part}" for side in SIDES for part, _, _ in ARM_PARTS} | {
        f"leg_width_m.{side}.{part}" for side in SIDES for part, _, _ in LEG_PARTS}
    state, unseen, kinds, layer, shown = read(points), [], {*targets, *recorded}, {}, set(targets)
    if over is not None:
        over_state, kinds = read(over[0]), kinds | hidden_kinds()
        held = worn_measures(*over, over_state[3], joint, floor, levels, over_state[2], hidden_kinds(), ridges)
        hidden, unseen = hidden_targets(held, measured(points, state, held))
        unseen = [key for key in unseen if key not in targets]  # the photo's own seen target stands
        targets = {**hidden, **targets}
    before, scales = measured(points, state, kinds), {}
    bounded = (body_bounds(targets, before, skin, skin_faces, skin_arm, skin_leg, joint, levels, layers)
               if over is None else {})
    targets = {**targets, **bounded}
    for number in range(passes if targets else 0):
        points = lengths_met(points, state[3], joint, floor, levels, measured(points, state, targets), targets)
        points, scales = scales_fitted(points, read(points, state[3:]), faces, joint, floor, levels, targets)
        state = read(points, state[3:])
        if number == 0 and bounded:
            bounded.update(depths_held(bounded, measured(points, state, kinds), before, skin, skin_faces, skin_arm,
                                       joint, levels, layers or {}))
            targets = {**targets, **bounded}
    if over is not None:
        hood = worn.hood_band(points, posed, names) if hooded else np.zeros(len(points), bool)
        seen = (neck_band(points, skin, weights, names, levels["neck"], hooded=hooded) if "gap_m" in shown
                else np.zeros(len(points), bool))
        points, layer = layered_in(points, faces, over, skin, skin_faces, hood, seen,
                                   posed[names.index("Neck1")][:3, 3])
        state = read(points, state[3:])
    rounded = lambda measures: {key: round(float(value), 4) for key, value in measures.items()}  # noqa: E731
    return points, {"targets": rounded(targets), "unseen": unseen, "bounded": sorted(bounded),
                    "before": rounded(before),
                    "after": rounded(measured(points, state, kinds)), "scales": rounded(scales),
                    **({"layer": layer} if over is not None else {})}


def garment_targets(person_model, labels, own_path, cutout, soma_path, person, name):
    """The garment `name`'s photo targets from the `person` record's `photo_fit` (none without one), read off her
    labelled whole model placed on her own body (own_body.py's npz: points, joints, model_matrix; SOMA's triangles from
    `soma_path`): its own seen targets (`photo_targets`), each width brought to her photo's silhouette (`cutout`, its
    alpha) by the photo's width over the model's there (`photo_ratios`): (targets, the ratios)."""
    fit = records.garment(person, name).get("photo_fit")
    if not fit:
        return {}, {}
    own = np.load(own_path)
    mesh = trimesh.load(person_model, force="mesh", process=False)
    mesh.apply_transform(own["model_matrix"])
    label = np.load(labels)
    joint = joint_places(own["world"], [str(bone) for bone in own["names"]])
    points, faces = np.asarray(mesh.vertices, float), np.asarray(mesh.faces)
    read = functools.partial(photo_measures, points, faces, label["face_label"],
                             [str(each) for each in label["label_names"]], body=np.asarray(own["points"], float),
                             body_faces=np.load(soma_path)["triangles"], joint=joint)
    targets, levels = photo_targets(read, fit), trunk_levels(joint)
    hip = trunk_middle(joint, levels["hip"])
    ratios = photo_ratios(points, faces, np.asarray(Image.open(cutout))[:, :, 3] > 127,
                          ratio_places(targets, joint, levels), np.array([hip[0], levels["hip"], hip[1]]))
    return photo_narrowed(targets, ratios), ratios


def photo_targets(read, fit):
    """A garment's photo targets as `read` (`photo_measures` on her labelled model) off its `photo_fit`: all its
    seen measures, or, when the photo hides it `under` another (`fitted`'s `over`), only its neck band's way off the
    skin and its trunk's hem where the photo shows that hem past the one over it (its `trunk` labels), or, where her
    labelled model draws that hem otherwise than her photo, its `hem_m` as read off the photo itself. The hidden
    trunk's widths read wrong (c's roll-neck's waist 0.03 m) and stay unread; read without its hem, c's roll-neck kept
    its picture's hem at 0.90 m against the photo's 0.83, and her skin showed between it and her trousers at the front
    (#223, 12-17). b's labelled model draws his hoodie's hem at 0.9425 m, 9.6 cm over his jacket's (0.8466), with
    trousers in the open front from there down, where his photo shows the hoodie's band down to 0.886 m, 4.0 cm over
    the jacket's 0.846 (#223 12-18)."""
    if not fit.get("under"):
        return read(fit)
    found = read({"neck": fit["neck"]}) if fit.get("neck") else {}
    if fit.get("trunk"):
        found["hem_m"] = read({"trunk": fit["trunk"]})["hem_m"]
    elif fit.get("hem_m") is not None:
        found["hem_m"] = float(fit["hem_m"])
    return found


def fit_unturned(points, faces, fit):
    """A `fitted` model's (`fit`: its points and record) faces turned over from `points` moved as one (`unturned`),
    the faces so moved in its record."""
    moved, record = fit
    moved, record["unturned"] = unturned(points, moved, faces)
    return moved, record


def seam_welded(points, faces, made):
    """`made(points, faces)` run on the model welded where its points coincide (glTF splits them at UV seams), its
    moved points given back to every copy: (points, made's record). Run on the split model, the fit smoothed each
    copy over its own side's neighbours and opened the seams: of the hoodie man's hoodie's 347,965 points with a twin
    48,854 kept it, the rest up to 6.1 mm apart, and his hoodie's bind read 824 open edges and finished each with a
    turned edge and zip tape (271,142 points; past its pods' 60 minutes), c's coat's likewise (#223 fit)."""
    _, first_of, index = np.unique(np.round(points, 6), axis=0, return_index=True, return_inverse=True)
    index = index.ravel()
    moved, record = made(points[first_of], index[faces])
    return moved[index], record


def bone_share(weights, names, bones):
    """Each point's weight on the `bones` together, at most 1."""
    return np.clip(weights[:, [names.index(bone) for bone in bones if bone in names]].sum(axis=1), 0.0, 1.0)


def joint_laid(laid, start, weights, names, axis, neck=NECK, upper=NECK_UPPER):
    """The `laid` skin moved back toward its joints' place (`start`): wholly by each point's share of the `upper`
    neck's and head's bones, and along the neck's `axis` only by its share of the `neck`'s, its place across the neck
    the registration's. The library body's neck is shorter in front (its chin 5.5 cm over its Neck1, a's 9.1) and
    stands 4 to 5 cm further forward of its Neck1, so registered a's neck slid 4.1 cm down the library's (her head,
    left free, 6.6 cm), the skin her puffer's collar lies on barely moved while her neck stands 6 cm lower, and the
    collar stood 16.9 cm over her Neck1 against 10.8 on the library body and folded down her back in the walk (#223
    walk gate, 12-14). Holding the head at its place in the registration jammed her neck against the library's jaw
    (closeness p95 3.6 to 10.7 mm, collar 14.9 cm, 7 faces turned); laid back wholly on the whole neck the collar
    stood 13.1 cm but 29 faces of its front turned and c's scarf stood 5.3 cm off her nape for the library's 3.3 (her
    neck lies otherwise across its joints); by height alone the collar stood 13.6 cm and 5.2 cm off her nape over 6
    cm, the upper neck's points registered onto the library's jaw and occiput."""
    whole = bone_share(weights, names, upper)
    along = np.clip(bone_share(weights, names, neck + upper) - whole, 0.0, 1.0)
    way = axis / np.linalg.norm(axis)
    back = start - laid
    return laid + whole[:, None] * back + along[:, None] * np.outer(back @ way, way)


RIDGE_UP = 0.8  # a shoulder's ridge is its skin (sheet_bound's shoulder region, past sheet_bound.SEAT_PAST_M across
# from the body's middle line) facing up this much (`ridges_of`) ...
RIDGE_REACH_M = 0.008  # ... and the cloth over a ridge point is read within this across it, from this under it (an
# inner wall lies a few millimetres inside the skin) up (`ridge_air`), and its mirror image within this (`ridges_lower`)
RIDGE_FADE_M = 0.04  # a yoke's drop (`yoke_levelled`) eased out over this across off its ridge, and over this past
# this far under it


def ridges_of(skin, skin_faces, weights, names, up=RIDGE_UP):
    """The skin's shoulder ridges (its shoulder regions' points past the neck facing `up` or more): ({side: points},
    the body's middle line x)."""
    regions = sheet_bound.labelled(skin, skin, weights, names)
    middle = sheet_bound.body_middle_x(skin, regions)
    top = (point_normals(skin, skin_faces)[:, 1] >= up) & (np.abs(skin[:, 0] - middle) > sheet_bound.SEAT_PAST_M)
    sides = ("left", "right")
    return {side: skin[top & (regions == sheet_bound.REGIONS.index(f"{side}_shoulder"))] for side in sides}, middle


def ridges_lower(ridges, middle, reach=RIDGE_REACH_M):
    """How much lower each shoulder's ridge lies than the other's mirrored across the `middle` line (m, the median over
    its points with a mirrored point within `reach` across; negative when higher, 0 where none is): {side: m}."""
    lower = {}
    for side, other in (("left", "right"), ("right", "left")):
        mirrored = ridges[other] * [-1.0, 1.0, 1.0] + [2.0 * middle, 0.0, 0.0]
        if not len(ridges[side]) or not len(mirrored):
            lower[side] = 0.0
            continue
        across, nearest = cKDTree(mirrored[:, [0, 2]]).query(ridges[side][:, [0, 2]])
        paired = across < reach
        lower[side] = float(np.median(mirrored[nearest[paired], 1] - ridges[side][paired, 1])) if paired.any() else 0.0
    return lower


def ridge_air(points, ridge, reach=RIDGE_REACH_M, highest=False):
    """How far the garment's `points` stand over a shoulder `ridge` (m, the median over its points of the lowest
    garment point, or with `highest` the highest, within `reach` across from `reach` under it up; nan where none lies
    over it)."""
    tree, airs = cKDTree(points[:, [0, 2]]), []
    for place, near in zip(ridge, tree.query_ball_point(ridge[:, [0, 2]], reach)):
        heights = points[near, 1] - place[1]
        heights = heights[heights > -reach]
        if len(heights):
            airs.append(heights.max() if highest else heights.min())
    return float(np.median(airs)) if airs else float("nan")


def yoke_levelled(points, skin, skin_faces, weights, names, lower, fade=RIDGE_FADE_M):
    """A carried top's yoke laid down on the shoulder it stands further off than the other (`ridge_air` over each of
    `ridges_of`) by the difference, never by more than that shoulder lay `lower` than the other on the body the model
    was placed on (`ridges_lower`: the air that body's lopsided shoulders gave it; a scarf wrapped thicker on one side
    keeps it), eased out over `fade` across off that ridge and past `fade` under it, and never a point taken deeper
    into the skin than the deepest of the shoulders' points `sheet_bound.seat_lift` reads already lies (so the seat
    lifts it no more): (points, {side: [air before, after, drop] mm}). A model placed on the library body by one
    matrix keeps the air its yoke had over that body's shoulders, and the carry keeps it as height off the skin: the
    library body's right ridge lies 8.9 mm under its left (its arm joints level), so a's puffer, level, stood 20.8 mm
    over that ridge (median) and 9.3 over the left; carried onto her own body, whose right ridge stands 13 mm over her
    left, it stood 15.7 and 9.3, seated 25.7 and 19.3, and in the walk its right yoke dropped onto her shoulder and
    the puffer slid off it (#223 walk gate, 12-14). The man's library body's right ridge lies 7.7 mm low too, c's
    2.3 mm high."""
    ridges, middle = ridges_of(skin, skin_faces, weights, names)
    airs = {side: ridge_air(points, ridge) for side, ridge in ridges.items()}
    if any(np.isnan(air) for air in airs.values()):
        return points, {side: [None if np.isnan(air) else round(air * 1000, 1)] for side, air in airs.items()}
    low, moved, found = min(airs.values()), points.copy(), {}
    labels = sheet_bound.labelled(points, skin, weights, names)
    seated = np.flatnonzero(np.isin(labels, [sheet_bound.REGIONS.index(f"{side}_shoulder") for side in ridges])
                            & (np.abs(points[:, 0] - middle) > sheet_bound.SEAT_PAST_M))
    signed, _, normals = worn.signed_off(points[seated], skin, skin_faces)
    floor = signed[normals[:, 1] >= sheet_bound.SEAT_UP].min(initial=np.inf)
    for side, ridge in ridges.items():
        excess = min(airs[side] - low, lower[side])
        if excess > 0.0:
            across, nearest = cKDTree(ridge[:, [0, 2]]).query(points[:, [0, 2]], workers=-1)
            under = np.clip((ridge[nearest, 1] - points[:, 1] - fade) / fade, 0.0, 1.0)
            share = np.clip(1.0 - across / fade, 0.0, 1.0) * (1.0 - under)
            share = share * share * (3.0 - 2.0 * share)
            near = np.flatnonzero(share > 0.0)
            off = worn.signed_off(points[near], skin, skin_faces)[0]
            least = floor if np.isfinite(floor) else off.min()
            moved[near, 1] -= np.minimum(excess * share[near], np.maximum(off - least, 0.0))
        found[side] = [round(airs[side] * 1000, 1), round(ridge_air(moved, ridge) * 1000, 1),
                       round(max(excess, 0.0) * 1000, 1)]
    return moved, found


def body_carried(glb, matrix, from_path, to_path, out, sleeves=False, fit=None, over=None):
    """`surface_carry` (module docstring): the model placed on the `from_path` body carried onto the `to_path` body
    (with `sleeves`, its sleeves first laid onto the pictured pose's arms, `sleeves_laid`), written in that body's frame
    as a glb (its paint and UV kept) beside its record; with `fit` (`garment_targets`' arguments) fitted to its
    photo's measures after (`fitted`), inside the carried glb `over` it when the photo hides it."""
    from_skin, from_faces, from_posed, names, from_weights = skin_of(np.load(from_path))
    to_body = np.load(to_path)
    to_skin, to_faces, to_posed, to_names, to_weights = skin_of(to_body)
    order = [to_names.index(bone) for bone in names]
    start = worn.skinned(to_skin, to_weights[:, order], to_posed[order], from_posed)
    laid = registered(start, to_faces, from_skin, from_faces, skin_on(to_weights, to_names, HEAD))
    carrying = ~skin_on(to_weights, to_names, ENDS)
    closeness = generated_body.Surface(from_skin, from_faces).closest(laid[carrying])[3]
    joints = joint_places(from_posed, names)
    laid = joint_laid(laid, start, to_weights, to_names, joints["Head"] - joints["Neck1"])
    kept = np.flatnonzero(carrying)
    turns = surface_turns(laid, to_skin, to_faces)[kept]
    mesh = trimesh.load(glb, force="mesh", process=False)
    if matrix != "-":
        mesh.apply_transform(np.load(matrix)["matrix"])
    points, held = np.asarray(mesh.vertices, float), None
    if sleeves:
        hung = points
        points, held = sleeves_laid(points, np.asarray(mesh.faces), np.load(from_path))
        held["folded"] = folded(hung, points, np.asarray(mesh.faces))
    unmended = points
    points, mend = mended(points, np.asarray(mesh.faces), from_skin, from_faces)
    moved, short = carried(points, laid[kept], point_normals(laid, to_faces)[kept], to_skin[kept], turns,
                           point_areas(to_skin, to_faces)[kept], parts_of(to_weights, to_names)[kept])
    lower = ridges_lower(*ridges_of(from_skin, from_faces, from_weights, names))
    moved, levelled = yoke_levelled(moved, to_skin, to_faces, to_weights, to_names, lower)
    faces = np.asarray(mesh.faces)
    way = np.linalg.norm(moved - points, axis=1)
    found = {"registered_mm_p50_p95": [round(float(np.percentile(closeness, q)) * 1000, 2) for q in (50, 95)],
             "moved_mm_p50_p95": [round(float(np.percentile(way, q)) * 1000, 1) for q in (50, 95)],
             "cut_short": round(short, 4), "points": len(points), "faces": len(faces), "yoke_levelled": levelled,
             "folded": folded(points, moved, faces), "mended": {**mend, "folded": folded(unmended, points, faces)},
             "inside_skin": {"placed": inside_skin(points, from_skin, from_faces),
                             "carried": inside_skin(moved, to_skin, to_faces)},
             **({"sleeves_laid": held} if sleeves else {})}
    if fit:
        targets, ratios = garment_targets(*fit)
        if over is not None:
            over_mesh = trimesh.load(over, force="mesh", process=False)
            over = (np.asarray(over_mesh.vertices, float), np.asarray(over_mesh.faces))
        carried_points = moved
        hooded = worn.hooded(fit[6])  # a hood lies out over the garment worn over it (`layered_in`)
        moved, found["fit"] = seam_welded(moved, faces, lambda points, welded: fit_unturned(
            points, welded, fitted(points, welded, to_skin, to_faces, to_weights, to_names, to_posed, targets, over,
                                   hooded=hooded, layers=layers_under(fit[5], fit[6]))))
        found["fit"].update(folded=folded(carried_points, moved, faces), carry_folded=found["folded"],
                            photo_ratios={key: round(value, 4) for key, value in ratios.items()})
    mesh.vertices = moved
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def main():
    given = sys.argv[1:]
    sleeves = "--sleeves-laid" in given
    given = [item for item in given if item != "--sleeves-laid"]
    fit, over = None, None
    if "--over" in given:
        at = given.index("--over")
        over, given = given[at + 1], given[:at] + given[at + 2:]
    if "--fit" in given:
        at = given.index("--fit")
        fit, given = given[at + 1:at + 8], given[:at] + given[at + 8:]
        fit[5] = records.read(fit[5])
    if len(given) != 5 or (fit is not None and len(fit) != 7):
        raise SystemExit(__doc__)
    body_carried(*given, sleeves=sleeves, fit=fit, over=over)


if __name__ == "__main__":
    main()
