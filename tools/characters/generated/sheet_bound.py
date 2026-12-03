"""A garment's detailed TRELLIS.2 model carried on its clean sheet through a run (#223 garment foundation, 2026-12-03):
the clean single-layer sheet (`layered.py`) moves cleanly and keeps no detail; the model keeps the look and tears when
moved by itself. Every earlier tie of the model to a moving mesh (nearest-triangle barycentric, Blender's surface
deform, skinning plus a smoothed offset) bound a point to whatever lay nearest: across the two legs, onto the inner
wall. So, as cloth proxies are carried in practice (Houdini's Point Deform, Chaos Cloth's ProxyDeformer with its
selection sets):

1. `labelled`: both meshes split by body region (each leg, pelvis, torso, each sleeve) by the dominant bone of their
   nearest skin point at the bind (`REGIONS`).
2. `bound`: each model point bound to its K nearest sheet triangles of its own region or one beside it (`BESIDE`: the
   two legs are never beside each other, nor the two sleeves), its nearest one's facing (`FACING_MOST`), within SPAN_M
   past its nearest: the closest point's barycentric place on each and the offset in that triangle's own frame (its
   interpolated normal, its first edge across it), weighted by a smooth fall off over SPAN_M.
3. `drawn`: each frame, the model's points rebuilt from the run's sheet; a point farther than FAR_M off the sheet
   (the model's inside at the waist, which no sheet covers; the way counted only outside the body, `far_of`: a point
   drawn inside the skin is the garment's outside pressed into the flesh) takes the smoothest move of its own mesh
   between the bound points round it (`fill_of`, `filled`), never a far triangle's turn.
4. `laid_out`: no point is carried under the sheet. The sheet is the cloth's outside and the run keeps it off the
   body, never the model under it: a's jeans lay wholly under their sheet (225303 bound points, 99.96% under it,
   median 6.2 mm, the inner wall to 13 mm), and as the sheet came within a few mm of the legs in the walk 15% of the
   drawn points went inside the skin (the sheet's own 0.2%) and the skin showed through in pale patches. Each point is
   lifted by the smooth field that brings its outer wall's top to RELIEF_M + CLEAR_M off the sheet (`outer_lift`: the
   highest bound point within WALL_REACH_M, averaged over the same ball, so both walls take one lift and keep their
   order), and what still lies under that is eased onto CLEAR_M (`kept_out`: identity over it, an exponential under
   it), so the outer wall's relief stays and nothing is under the sheet.
5. The cloth has its thickness (#223 bind, owner on a's jeans: "way to thin", "not jean material"): laid onto one
   floor, the two walls lay 0.35 mm apart (median) and drew as one sheet cut at the hem. The outer wall (`outer_wall`:
   within WALL_GAP_M under the highest point round it) is laid onto CLEAR_M + CLOTH_M and the inner wall CLOTH_M under
   the lowest of its nearest outer points (`walls_apart`), so the model's own rims close the cloth's edges. Where the
   cloth is folded and sewn it stands its layers thick (owner on round 3: "still way to thin"; drawn one more cloth
   out, the hem read as a single sheet's cut edge): the outer wall within HEM_TURN_M of a trouser leg's lowest edge
   and WAIST_BAND_M under the garment's top edge lies STACK_M off the inner wall, its fold a quarter round
   (`hem_places`, `waist_places`, `hem_turn`), and within SEAM_HALF_M of a seam line SEAM_STACK_M (`seam_places`:
   each leg's inseam and side seam, the pelvis's side seams and rise; `seam_rise`, `stack_lift`, `stacked`). The
   paint keeps only its broad light and dark (`broad_shade`); the cloth is the library denim toned to the photo's
   jeans (`denim`), laid in metres on the bind.

Both walls of the model are carried (each lies a few mm off the single sheet, on its own side), so nothing is cut.

    python -m tools.characters.generated.sheet_bound draw <run.npz> <name> <placed glb> <body npz> <out>: the body's
        skin read in the pose the sheets were made on (`layered.pictured_pose`); writes <out>/<name>_bound.npz
        (frames: the drawn model's welded points at every run frame, rest (laid out on the sheet at rest), faces,
        corner_uv, hem: each point's way round its leg and height over its hem, m), <out>/<name>_paint.png
        (the model's own paint), <out>/<name>_shade.png (its broad light and dark, half the factor) and
        <out>/<name>_bound.json (points per region, points bound across regions, the drawn mesh's stretch over the walk
        against its rest and the sheet's beside it, the drawn thickness, the sheet faces joining the two legs).
    python -m tools.characters.generated.sheet_bound denim <photo> <jeans mask> <out>: fabrics.py's denim tile and
        jeans hem mark under <out>, and <out>/denim_toned (the tile's colour toned onto the photo's jeans in CIELAB).
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import csgraph
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

from tools.characters.generated import cloth_tether, layered, worn

REGIONS = ("left_leg", "right_leg", "pelvis", "torso", "left_sleeve", "right_sleeve")
BONE_REGION = {"Root": "pelvis", "Hips": "pelvis", "Spine1": "pelvis", "Spine2": "torso", "Chest": "torso",
               "Neck1": "torso", "Neck2": "torso", "Head": "torso", "HeadEnd": "torso", "LeftShoulder": "torso",
               "RightShoulder": "torso", "LeftArm": "left_sleeve", "LeftForeArm": "left_sleeve",
               "LeftHand": "left_sleeve", "RightArm": "right_sleeve", "RightForeArm": "right_sleeve",
               "RightHand": "right_sleeve"}  # a leg's bones (Left*/Right* below the hips) are its leg's
BESIDE = {"left_leg": {"pelvis"}, "right_leg": {"pelvis"}, "pelvis": {"left_leg", "right_leg", "torso"},
          "torso": {"pelvis", "left_sleeve", "right_sleeve"}, "left_sleeve": {"torso"}, "right_sleeve": {"torso"}}
K = 12  # sheet triangles per model point (a's jeans' knee over the walk, edge stretch p99.9 / most: one 3.9 / 15.4,
# six 3.7 / 9.6, twelve 3.1 / 7.6)
CANDIDATES = 36  # nearest triangle centres read per point before the exact closest points
SPAN_M = 0.02  # a triangle this much farther than the point's nearest one weighs nothing (smooth fall off)
FACING_MOST = 0.5  # a triangle whose normal turns past this cosine from the nearest one's is the far wall of a tube
CHUNK = 20000  # points bound at once
FAR_M = 0.015  # a model point farther than this off its sheet follows its own mesh's neighbours (`fill_of`): a's
# jeans hold 10303 points 3 to 12 cm off the sheet inside the waist and crotch, and bound there their edges stretched
# up to 341 times; filled from 1.5 cm 25, from 2 cm 35, from 3 cm 53
CLEAR_M = 0.0005  # the least a drawn point lies outward of its sheet
RELIEF_M = 0.001  # the outer wall's top lies this much over its floor; under it the relief eases onto the floor
WALL_REACH_M = 0.015  # the outer wall is read within this of a point (a's jeans: both walls 3 to 13 mm under the sheet)
WALL_NEIGHBOURS = 128  # points read within WALL_REACH_M
CLOTH_M = 0.001  # the cloth's thickness the two walls are drawn apart by (a 12 oz denim's some 0.8 to 1 mm): laid out
# onto one floor a's jeans' walls lay 0.35 mm apart at their median (0.16 to 0.57 mm, its middle half) and drew as one
# sheet with a cut edge at the hem (#223 bind, owner: "way to thin")
WALL_GAP_M = 0.0025  # a point this far or less under the highest bound point round it is the outer wall's (the
# walls lie 3 to 13 mm apart under the sheet)
WALL_UNDER = 8  # an inner wall point lies CLOTH_M under the lowest of this many nearest outer wall points
HEM_TURN_M = 0.02  # a trouser leg's hem is turned up this far over its lowest edge
STACK_M = 0.0035  # a double-folded edge's drawn thickness, its hem and waistband (owner on a's jeans, round 3: "way to
# thin"; a jeans hem turned twice is three layers of 0.7 to 1 mm denim and its fold, 3 to 4 mm; drawn one more cloth
# out, 2 mm, it read as a single sheet's cut edge)
SEAM_STACK_M = 0.003  # a seam's drawn thickness (the inseam's flat-felled seam is four layers, the side seam's pressed
# allowance three)
SEAM_HALF_M = 0.004  # a seam's raised band this far either side of its line (a flat-felled seam some 8 mm wide)
SEAM_BIN_M = 0.02  # a region's middle read in slices this tall, up its height
WAIST_BAND_M = 0.038  # a waistband this tall under the garment's top edge (1.5 inches)
HEM_ROUND_M = 0.0015  # the turn's fold rounded over this much from the edge (a quarter round)
HEM_EDGE_M = 0.002  # the turned layer's top edge eased out over this
HEM_BINS = 36  # each leg's lowest edge read in this many turns round its axis
HEM_AXIS_M = 0.1  # a leg's axis is the middle of its points this far over its lowest
SHADE_SIGMA_PX = 4.0  # the paint's light and dark kept blurred over this many texels (of its 2048)
SHADE_RANGE = (0.4, 1.8)  # ... and at most this far from its median


def region_of_bone(name):
    """The body region a bone's skin belongs to (REGIONS)."""
    if name in BONE_REGION:
        return BONE_REGION[name]
    for side in ("Left", "Right"):
        if name.startswith(side):
            return f"{side.lower()}_leg"
    raise ValueError(f"no region for bone {name}")


def labelled(points, skin, weights, names):
    """Each point's region (index into REGIONS): its nearest skin point's dominant bone's."""
    bone_regions = np.array([REGIONS.index(region_of_bone(str(name))) for name in names])
    nearest = cKDTree(skin).query(points)[1]
    return bone_regions[np.argmax(weights[nearest], axis=1)]


def triangle_regions(faces, point_regions):
    """Each triangle's region: the one most of its corners have (its first corner's when all differ)."""
    corners = point_regions[faces]
    agree = (corners[:, 1] == corners[:, 2]) & (corners[:, 0] != corners[:, 1])
    return np.where(agree, corners[:, 1], corners[:, 0])


def frames_at(points, faces, normals, triangles, bary):
    """The place and frame on each given triangle at its barycentric `bary`: (origin, across, along, normal), each
    (..., 3): the normal the corners' normals interpolated, the first axis the triangle's first edge across it."""
    corners = points[faces[triangles]]
    origin = np.einsum("...k,...kd->...d", bary, corners)
    normal = np.einsum("...k,...kd->...d", bary, normals[faces[triangles]])
    normal /= np.maximum(np.linalg.norm(normal, axis=-1, keepdims=True), 1e-12)
    edge = corners[..., 1, :] - corners[..., 0, :]
    across = edge - np.sum(edge * normal, axis=-1, keepdims=True) * normal
    across /= np.maximum(np.linalg.norm(across, axis=-1, keepdims=True), 1e-12)
    along = np.cross(normal, across)
    return origin, across, along, normal


def closest_on(points, corners):
    """The closest point on each triangle (corners ... x 3 x 3) to each point (... x 3) as barycentric weights."""
    flat_corners = corners.reshape(-1, 3, 3)
    flat_points = np.broadcast_to(points, corners.shape[:-1][:-1] + (3,)).reshape(-1, 3)
    closest = trimesh.triangles.closest_point(flat_corners, flat_points)
    bary = trimesh.triangles.points_to_barycentric(flat_corners, closest)
    bary = np.clip(bary, 0.0, 1.0)
    bary /= np.maximum(bary.sum(axis=1, keepdims=True), 1e-12)
    return bary.reshape(corners.shape[:-1])


def falloff(distance, nearest, span=SPAN_M):
    """A smooth weight from 1 at the nearest distance to 0 at `span` past it."""
    share = np.clip((distance - nearest[..., None]) / span, 0.0, 1.0)
    return (1.0 - share ** 2) ** 2


def bound_group(points, sheet, faces, normals, allowed, k, span):
    """`bound` for points that may take only the `allowed` triangles: (triangles, bary, offsets, weights)."""
    centres = sheet[faces[allowed]].mean(axis=1)
    count = min(CANDIDATES, len(allowed))
    near = cKDTree(centres).query(points, k=count)[1].reshape(len(points), count)
    candidates = allowed[near]
    bary = closest_on(points[:, None, :], sheet[faces[candidates]])
    origin, across, along, normal = frames_at(sheet, faces, normals, candidates, bary)
    offset = points[:, None, :] - origin
    distance = np.linalg.norm(offset, axis=-1)
    nearest = np.argmin(distance, axis=1)
    rows = np.arange(len(points))
    facing = np.sum(normal * normal[rows, nearest][:, None, :], axis=-1) >= FACING_MOST
    weight = np.where(facing, falloff(distance, distance[rows, nearest], span), 0.0)
    weight[rows, nearest] = 1.0
    order = np.argsort(-weight, axis=1, kind="stable")
    best = order[:, :k]
    past = np.take_along_axis(weight, order[:, k:k + 1], axis=1) if weight.shape[1] > k else 0.0
    weight = np.maximum(np.take_along_axis(weight, best, axis=1) - past, 0.0)
    weight[:, 0] = np.maximum(weight[:, 0], 1e-6)
    pick = (rows[:, None], best)
    local = np.stack([np.sum(offset * axis, axis=-1) for axis in (across, along, normal)], axis=-1)
    return candidates[pick], bary[pick], local[pick], weight / weight.sum(axis=1, keepdims=True)


def bound(points, point_regions, sheet, faces, sheet_regions, k=K, span=SPAN_M):
    """Each point bound to its `k` nearest sheet triangles of its own region or one BESIDE it (module docstring 2):
    {"triangles", "bary", "offsets", "weights"} (points x k ...), the sheet at its rest."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    face_regions = triangle_regions(faces, sheet_regions)
    found = {"triangles": np.zeros((len(points), k), np.int64), "bary": np.zeros((len(points), k, 3)),
             "offsets": np.zeros((len(points), k, 3)), "weights": np.zeros((len(points), k))}
    for region in np.unique(point_regions):
        names = {REGIONS[region]} | BESIDE[REGIONS[region]]
        allowed = np.flatnonzero(np.isin(face_regions, [REGIONS.index(name) for name in names]))
        if not len(allowed):
            raise ValueError(f"the sheet has no triangle for the model's {REGIONS[region]} points")
        mine = np.flatnonzero(point_regions == region)
        for start in range(0, len(mine), CHUNK):
            chunk = mine[start:start + CHUNK]
            for key, value in zip(("triangles", "bary", "offsets", "weights"),
                                  bound_group(points[chunk], sheet, faces, normals, allowed, k, span)):
                found[key][chunk] = value
    return found


def drawn(binding, sheet, faces):
    """The bound points rebuilt on the sheet as it now lies."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    origin, across, along, normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])
    offsets = binding["offsets"]
    placed = origin + offsets[..., :1] * across + offsets[..., 1:2] * along + offsets[..., 2:] * normal
    return np.einsum("pk,pkd->pd", binding["weights"], placed)


def heights_of(binding):
    """Each point's bound offset along its sheet's normal (outward positive), weighted over its triangles."""
    return np.einsum("pk,pk->p", binding["weights"], binding["offsets"][..., 2])


def wall_ball(points, near):
    """Each point's `near` points within WALL_REACH_M (at most WALL_NEIGHBOURS): (the near points' indices, each
    point's members as indices into them, len(near points) where none, and which members are real)."""
    held = np.flatnonzero(near)
    count = min(WALL_NEIGHBOURS, len(held))
    distance, index = cKDTree(points[held]).query(points, k=count, distance_upper_bound=WALL_REACH_M)
    inside = np.isfinite(distance).reshape(len(points), count)
    return held, np.where(inside, index.reshape(len(points), count), len(held)), inside


def wall_top(heights, ball):
    """Each point's highest near height in its ball (-inf where it holds none)."""
    held, index, _ = ball
    return np.r_[heights[held], -np.inf][index].max(axis=1)


def outer_lift(heights, ball, floor=CLEAR_M):
    """The lift each point takes along the sheet's normal so its outer wall's top lies RELIEF_M + `floor` off the
    sheet: the highest near point's height in its `ball` (`wall_ball`), averaged over the same ball (none where it
    lies higher already)."""
    held, index, inside = ball
    top = wall_top(heights, ball)
    tops = np.r_[top[held], 0.0][index]
    smooth = np.where(inside, tops, 0.0).sum(axis=1) / np.maximum(inside.sum(axis=1), 1)
    return np.where(inside.any(axis=1), np.maximum(RELIEF_M + floor - smooth, 0.0), 0.0)


def outer_wall(heights, ball, gap=WALL_GAP_M):
    """Which points are the outer wall's: within `gap` under the highest near point round them (a point with no near
    point round it counts as outer: it is laid as the outer wall is)."""
    return heights >= wall_top(heights, ball) - gap


def kept_out(heights, floor=CLEAR_M):
    """Heights eased onto `floor`: unchanged from RELIEF_M + `floor` up, under it `floor` plus RELIEF_M times the
    exponential of how far under it they lie (smooth, in order, never under `floor`)."""
    under = heights - (RELIEF_M + floor)
    return np.where(under >= 0.0, heights, floor + RELIEF_M * np.exp(np.minimum(under, 0.0) / RELIEF_M))


def walls_apart(points, laid, outer, inner, cloth=CLOTH_M):
    """The `inner` points' heights: `cloth` under the lowest laid height of the WALL_UNDER nearest `outer` points, never
    under CLEAR_M (the walls a cloth's thickness apart; under the outer wall's relief its tops stand further out)."""
    held = np.flatnonzero(outer)
    count = min(WALL_UNDER, len(held))
    index = cKDTree(points[held]).query(points[inner], k=count)[1].reshape(-1, count)
    return np.maximum(laid[held][index].min(axis=1) - cloth, CLEAR_M)


def laid_out(binding, points, far, cloth=CLOTH_M):
    """The binding with every point's offset along each triangle's normal set so no point is carried under the sheet
    and the two walls lie a `cloth` apart (module docstring 4): the outer wall (`outer_wall`) lifted by `outer_lift`
    and eased by `kept_out` onto CLEAR_M + `cloth`, the inner wall laid `cloth` under it (`walls_apart`), both read off
    the points not `far`: (binding, which points are the outer wall's)."""
    heights = heights_of(binding)
    floor = CLEAR_M + cloth
    ball = wall_ball(points, ~far)
    outer = outer_wall(heights, ball) | far
    offsets = binding["offsets"].copy()
    offsets[..., 2] = kept_out(offsets[..., 2] + outer_lift(heights, ball, floor)[:, None], floor)
    laid = np.einsum("pk,pk->p", binding["weights"], offsets[..., 2])
    inner = ~outer
    if inner.any() and (outer & ~far).any():
        offsets[inner, :, 2] = walls_apart(points, laid, outer & ~far, inner, cloth)[:, None]
    return {**binding, "offsets": offsets}, outer


def edge_over(place, top=False):
    """Each point's height over the lowest edge of `place` (under the highest with `top`) at its turn round its axis
    (read in HEM_BINS turns, each the median of it and its neighbours, interpolated between their middles; the axis
    the middle of the points within HEM_AXIS_M of that edge): (heights, turns, offsets from the axis across)."""
    level = -place[:, 1] if top else place[:, 1]
    axis = place[level < level.min() + HEM_AXIS_M][:, [0, 2]].mean(axis=0)
    off = place[:, [0, 2]] - axis
    turn = np.arctan2(off[:, 1], off[:, 0])
    bins = np.minimum(((turn + np.pi) / (2 * np.pi) * HEM_BINS).astype(int), HEM_BINS - 1)
    lowest = np.full(HEM_BINS, np.inf)
    np.minimum.at(lowest, bins, level)
    lowest = np.where(np.isfinite(lowest), lowest, level.min())
    lowest = np.median(np.stack([np.roll(lowest, step) for step in (-1, 0, 1)]), axis=0)  # one bin's outlier
    middles = (np.arange(HEM_BINS) + 0.5) / HEM_BINS * 2 * np.pi - np.pi
    return level - np.interp(turn, middles, lowest, period=2 * np.pi), turn, off  # no step between turns


def hem_places(points, regions):
    """Each point's height over its trouser leg's lowest edge (`edge_over`) and its way round the leg (m of arc at the
    hem's mean radius): (heights, arcs), inf and 0 off the legs."""
    over, arc = np.full(len(points), np.inf), np.zeros(len(points))
    for leg in ("left_leg", "right_leg"):
        mine = np.flatnonzero(regions == REGIONS.index(leg))
        if not len(mine):
            continue
        over[mine], turn, off = edge_over(points[mine])
        radius = np.median(np.linalg.norm(off[over[mine] < HEM_TURN_M], axis=1)) if (over[mine] < HEM_TURN_M).any() \
            else np.median(np.linalg.norm(off, axis=1))
        arc[mine] = (turn + np.pi) * radius
    return over, arc


def waist_places(points, regions):
    """Each pelvis point's depth under the garment's top edge (`edge_over` from the top), inf elsewhere."""
    under = np.full(len(points), np.inf)
    mine = np.flatnonzero(regions == REGIONS.index("pelvis"))
    if len(mine):
        under[mine] = edge_over(points[mine], top=True)[0]
    return under


def seam_places(points, regions):
    """Each point's way across to its nearest seam line (m of arc round its region's middle, read slice by slice up
    its height, SEAM_BIN_M): a trouser leg's inseam facing the middle between the two legs and its side seam facing
    away, the pelvis's side seams (+x, -x) and its rise down its front and back (+z, -z); inf off the legs and
    pelvis."""
    across = np.full(len(points), np.inf)
    legs = [np.flatnonzero(regions == REGIONS.index(leg)) for leg in ("left_leg", "right_leg")]
    middle = np.mean([np.median(points[leg, 0]) for leg in legs if len(leg)]) if any(len(leg) for leg in legs) else 0.0
    for name in ("left_leg", "right_leg", "pelvis"):
        mine = np.flatnonzero(regions == REGIONS.index(name))
        if not len(mine):
            continue
        place = points[mine]
        slices = np.floor((place[:, 1] - place[:, 1].min()) / SEAM_BIN_M).astype(int)
        held = np.unique(slices)
        centres = np.array([np.median(place[slices == level][:, [0, 2]], axis=0) for level in held])
        heights = np.array([np.median(place[slices == level, 1]) for level in held])
        centre = np.stack([np.interp(place[:, 1], heights, centres[:, axis]) for axis in (0, 1)], axis=1)
        off = place[:, [0, 2]] - centre
        turn, radius = np.arctan2(off[:, 1], off[:, 0]), np.linalg.norm(off, axis=1)
        if name == "pelvis":
            lines = np.radians([0.0, 90.0, 180.0, -90.0])
        else:
            inward = np.where(centre[:, 0] < middle, 0.0, np.pi)
            lines = np.stack([inward, inward + np.pi], axis=1)
        apart = np.abs(np.angle(np.exp(1j * (turn[:, None] - (lines if lines.ndim == 2 else lines[None, :])))))
        across[mine] = apart.min(axis=1) * radius
    return across


def hem_turn(over, lift=STACK_M - CLOTH_M, turn=HEM_TURN_M, rounded=HEM_ROUND_M, edge=HEM_EDGE_M):
    """How far out a point `over` an edge (a leg's lowest, a waistband's top) is lifted by the folded layers over it:
    `lift` over the turn, rounded as a quarter round within `rounded` of the edge, eased out (smoothstep) over `edge`
    past the turn's top."""
    share = np.clip(over / rounded, 0.0, 1.0)
    round_share = np.sqrt(np.clip(1.0 - (1.0 - share) ** 2, 0.0, 1.0))
    fade = np.clip((over - turn) / edge, 0.0, 1.0)
    return lift * round_share * (1.0 - fade * fade * (3.0 - 2.0 * fade))


def seam_rise(across, lift=SEAM_STACK_M - CLOTH_M, half=SEAM_HALF_M, edge=HEM_EDGE_M):
    """How far out a point `across` from a seam line is lifted by the seam's allowances under it: `lift` within
    `half` of the line, eased out (smoothstep) over `edge` past it."""
    fade = np.clip((across - half) / edge, 0.0, 1.0)
    return lift * (1.0 - fade * fade * (3.0 - 2.0 * fade))


def stack_lift(over, under, across):
    """Each point's lift out of the cloth by the stacked layers under it: the turned-up hem (`over` its leg's lowest
    edge), the waistband (`under` the top edge) and the seams (`across` from a seam line), the most of the three."""
    def safe(values):
        return np.where(np.isfinite(values), values, 1.0)
    return np.max([np.where(np.isfinite(over), hem_turn(safe(over)), 0.0),
                   np.where(np.isfinite(under), hem_turn(safe(under), turn=WAIST_BAND_M), 0.0),
                   np.where(np.isfinite(across), seam_rise(safe(across)), 0.0)], axis=0)


def stacked(binding, lift, outer):
    """The binding with the outer wall's points lifted out by `lift` (`stack_lift`: the inner wall stays, so a hem,
    waistband or seam stands its layers thick, rounded at the edge)."""
    offsets = binding["offsets"].copy()
    offsets[..., 2] += np.where(outer, lift, 0.0)[:, None]
    return {**binding, "offsets": offsets}


def drawn_thickness(points, faces, outer, count=5000, seed=0):
    """The drawn cloth's thickness: from `count` outer wall faces (every corner outer) a ray inward along the face's
    normal (wound either way: the shorter of the two ways' first hits within 2 cm) to the next face, quantiles 10,
    50, 90 (mm) and the share of rays that met one."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    mine = np.flatnonzero(outer[faces].all(axis=1))
    mine = np.random.default_rng(seed).choice(mine, min(count, len(mine)), replace=False)
    centres, normals = mesh.triangles_center[mine], mesh.face_normals[mine]
    found = np.full((2, len(mine)), np.inf)
    for side, sign in enumerate((1.0, -1.0)):
        origins = centres + sign * normals * 1e-6
        places, rays, _ = mesh.ray.intersects_location(origins, sign * normals, multiple_hits=False)
        found[side, rays] = np.linalg.norm(places - origins[rays], axis=1)
    near = found.min(axis=0)
    near = near[near < 0.02]
    return {"mm": [round(float(value) * 1000, 3) for value in np.quantile(near, [0.1, 0.5, 0.9])] if len(near) else [],
            "share_met": round(len(near) / max(len(mine), 1), 3)}


def far_of(binding, points, skin, skin_faces, far=FAR_M):
    """Which points lie farther than `far` off their sheet, counting only what of that way lies outside the body: a
    point drawn inside the skin is the garment's outside pressed into the flesh (TRELLIS.2 drew a's jeans' crotch 5 to
    24 mm inside her), never its inside, and once her sheet covered the crotch 7510 of its points still lay 15 to 41 mm
    under it, filled from the bound points round them and left in the body (the skin showed through from below and
    behind, 705 and 924 pixels of the crotch's 25,000; #223 bind round 4)."""
    height = worn.signed_off(points, skin, skin_faces)[0]
    return np.linalg.norm(binding["offsets"][:, 0], axis=1) - np.maximum(-height, 0.0) > far


def legs_joined(sheet_faces, sheet_regions):
    """How many sheet faces join the two legs (corners on both)."""
    corners = sheet_regions[sheet_faces]
    left, right = REGIONS.index("left_leg"), REGIONS.index("right_leg")
    return int(((corners == left).any(axis=1) & (corners == right).any(axis=1)).sum())


def fill_of(faces, count, far):
    """The fill for the `far` points (bool, count): the far points of every piece of the mesh holding a near one,
    the near points, the far block of the mesh's graph Laplacian factored and its coupling to the near points."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    joined = sparse.coo_matrix((np.ones(2 * len(edges)), (np.r_[edges[:, 0], edges[:, 1]],
                                                          np.r_[edges[:, 1], edges[:, 0]])), shape=(count, count)).tocsr()
    pieces = csgraph.connected_components(joined, directed=False)[1]
    held = np.zeros(pieces.max() + 1, bool)
    held[pieces[~far]] = True
    far = far & held[pieces]
    laplacian = (sparse.diags(np.asarray(joined.sum(axis=1)).ravel()) - joined).tocsr()
    outer, inner = np.flatnonzero(far), np.flatnonzero(~far)
    return {"far": outer, "near": inner, "solve": splu(laplacian[outer][:, outer].tocsc()),
            "coupling": laplacian[outer][:, inner]}


def filled(points, rest, fill):
    """The far points given the smoothest move between the near points' moves (the points rebuilt, every point)."""
    moves = points - rest
    moves[fill["far"]] = fill["solve"].solve(-(fill["coupling"] @ moves[fill["near"]]))
    return rest + moves


def across_regions(binding, point_regions, sheet_faces, sheet_regions):
    """How many points are bound to a triangle neither of their region nor one BESIDE it, and how many to the other
    leg's or the other sleeve's: (across, other side)."""
    face_regions = triangle_regions(sheet_faces, sheet_regions)[binding["triangles"]]
    allowed = np.zeros((len(REGIONS), len(REGIONS)), bool)
    for region, beside in BESIDE.items():
        for name in {region} | beside:
            allowed[REGIONS.index(region), REGIONS.index(name)] = True
    opposite = {"left_leg": "right_leg", "right_leg": "left_leg", "left_sleeve": "right_sleeve",
                "right_sleeve": "left_sleeve"}
    other = np.full(len(REGIONS), -1)
    for region, mirror in opposite.items():
        other[REGIONS.index(region)] = REGIONS.index(mirror)
    used = binding["weights"] > 0
    wrong = ~allowed[point_regions[:, None], face_regions] & used
    mirrored = (face_regions == other[point_regions][:, None]) & used
    return int(wrong.any(axis=1).sum()), int(mirrored.any(axis=1).sum())


def welded(points, faces):
    """The model's points welded where they coincide: (welded points, faces on them, index of each given point)."""
    unique, index = np.unique(np.round(points, 7), axis=0, return_inverse=True)
    return unique, index.reshape(-1)[faces], index.reshape(-1)


def edge_stretch(points, rest, faces, shortest=0.0005):
    """The edges' lengths over their rest lengths, edges at least `shortest` long at rest: 99.9th centile and most."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    rest_length = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    edges, rest_length = edges[rest_length >= shortest], rest_length[rest_length >= shortest]
    ratio = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1) / rest_length
    return float(np.quantile(ratio, 0.999)), float(ratio.max())


def model_of(glb):
    """The placed model's one mesh: (points, faces, uv per point, paint image)."""
    mesh = trimesh.load(glb, force="mesh", process=False)
    return (np.asarray(mesh.vertices, float), np.asarray(mesh.faces), np.asarray(mesh.visual.uv, float),
            mesh.visual.material.baseColorTexture)


def draw(run_path, name, glb, body_path, out):
    """`draw` (module docstring)."""
    out.mkdir(parents=True, exist_ok=True)
    run, body = np.load(run_path), np.load(body_path)
    points, model_faces, uv, paint = model_of(glb)
    rest, faces, _ = welded(points, model_faces)
    sheet, sheet_faces = np.asarray(run[f"{name}/rest"], float), run[f"{name}/faces"].astype(np.int64)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    rest_regions = labelled(rest, skin, body["weights"], names)
    sheet_regions = labelled(sheet, skin, body["weights"], names)
    binding = bound(rest, rest_regions, sheet, sheet_faces, sheet_regions)
    far = far_of(binding, rest, skin, body["faces"])
    under = heights_of(binding)[~far] < 0.0
    binding, outer = laid_out(binding, rest, far)
    over, arc = hem_places(rest, rest_regions)
    waist, seams = waist_places(rest, rest_regions), seam_places(rest, rest_regions)
    lift = stack_lift(over, waist, seams)
    binding = stacked(binding, lift, outer)
    fill = fill_of(faces, len(rest), far)
    laid = filled(drawn(binding, sheet, sheet_faces), rest, fill)
    frames = np.stack([filled(drawn(binding, np.asarray(frame, float), sheet_faces), rest, fill)
                       for frame in run[name]]).astype(np.float32)
    across, other = across_regions(binding, rest_regions, sheet_faces, sheet_regions)
    stretches = [edge_stretch(frame, laid, faces) for frame in frames]
    sheet_stretches = [layered.stretch(np.asarray(frame, float), sheet, sheet_faces) for frame in run[name]]
    np.savez(out / f"{name}_bound.npz", frames=frames, rest=laid.astype(np.float32), faces=faces.astype(np.int32),
             corner_uv=uv[model_faces].astype(np.float32),
             hem=np.stack([arc, np.where(np.isfinite(over), np.maximum(over, 0.0), 1.0)], axis=1).astype(np.float32))
    paint.save(out / f"{name}_paint.png")
    saved_shade(broad_shade(np.asarray(paint.convert("RGB"), float) / 255.0), out / f"{name}_shade.png")
    found = {"points": int(len(rest)), "faces": int(len(faces)),
             "points_per_region": {REGIONS[region]: int((rest_regions == region).sum())
                                   for region in np.unique(rest_regions)},
             "sheet_points_per_region": {REGIONS[region]: int((sheet_regions == region).sum())
                                         for region in np.unique(sheet_regions)},
             "filled_far": int(len(fill["far"])), "bound_across_regions": across, "bound_to_other_side": other,
             "bound_under_sheet_share": float(under.mean()),
             "laid_out_most_m": float(np.linalg.norm(laid - rest, axis=1).max()),
             "outer_wall_share": round(float(outer[~far].mean()), 3),
             "drawn_thickness": drawn_thickness(laid, faces, outer & ~far),
             "stacks": {zone: {"points": int((outer & zone_of).sum()),
                               "drawn_mm": drawn_thickness(laid, faces, outer & ~far & zone_of)["mm"]}
                        for zone, zone_of in (("hem", over < HEM_TURN_M - HEM_ROUND_M),
                                              ("waistband", (waist > HEM_ROUND_M) & (waist < WAIST_BAND_M)),
                                              ("seams", seams < SEAM_HALF_M))},
             "sheet_faces_joining_legs": legs_joined(sheet_faces, sheet_regions),
             "drawn_stretch_p999_most": max(stretch[0] for stretch in stretches),
             "drawn_stretch_most": max(stretch[1] for stretch in stretches),
             "drawn_stretch_most_frame": int(np.argmax([stretch[1] for stretch in stretches])),
             "sheet_stretch_p99_most": max(stretch[0] for stretch in sheet_stretches),
             "sheet_stretch_most": max(stretch[1] for stretch in sheet_stretches)}
    (out / f"{name}_bound.json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)


def broad_shade(paint, sigma=SHADE_SIGMA_PX):
    """The paint's broad light and dark (its fading and creases, never its colour): its linear luminance blurred over
    `sigma` texels over its median, clipped to SHADE_RANGE (TRELLIS.2's paint is a blurred print with no weave, #223
    bind, owner: "not jean material"; the cloth's colour and weave are the library denim's)."""
    from scipy.ndimage import gaussian_filter
    linear = np.where(paint <= 0.04045, paint / 12.92, ((paint + 0.055) / 1.055) ** 2.4)
    luminance = gaussian_filter(linear @ np.array([0.2126, 0.7152, 0.0722]), sigma)
    return np.clip(luminance / max(float(np.median(luminance)), 1e-6), *SHADE_RANGE)


def saved_shade(shade, path):
    """The shade (a factor, at most 2) as a grey PNG of half its value."""
    from PIL import Image
    Image.fromarray(np.round(np.clip(shade / 2.0, 0.0, 1.0) * 255).astype(np.uint8), "L").save(path)


def denim(photo, mask, out):
    """`denim` (module docstring): the library denim's tile and its hem mark drawn by fabrics.py, the tile's colour
    toned onto the photo's jeans in CIELAB (worn.toned_paint, its own spread kept)."""
    from PIL import Image
    from tools.characters.garments import fabrics
    from tools.characters.generated import worn
    for surface in ("denim_indigo_twill",):
        (out / surface).mkdir(parents=True, exist_ok=True)
        fabrics.fabric_written(out / surface, surface, fabrics.FABRICS[surface])
    (out / "hem_jeans_gold").mkdir(parents=True, exist_ok=True)
    fabrics.mark_written(out / "hem_jeans_gold", "hem_jeans_gold", fabrics.MARKS["hem_jeans_gold"])
    tile = np.asarray(Image.open(out / "denim_indigo_twill" / "colour.png").convert("RGB"), float) / 255.0
    pixels = np.asarray(Image.open(photo).convert("RGB"), float)[np.asarray(Image.open(mask).convert("L")) > 127]
    toned, stats = worn.toned_paint(tile.reshape(-1, 3), np.ones(tile.shape[0] * tile.shape[1], bool), pixels / 255.0,
                                    most=1.0)
    own = out / "denim_toned"
    own.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.round(np.clip(toned.reshape(tile.shape), 0.0, 1.0) * 255).astype(np.uint8), "RGB").save(
        own / "colour.png")
    for kept in ("normal.png", "orm.png", "surface.json", "material.usda"):
        (own / kept).write_bytes((out / "denim_indigo_twill" / kept).read_bytes())
    (own / "toned.json").write_text(json.dumps(stats, indent=1, default=float))
    print(json.dumps(stats, default=float), flush=True)


def main():
    given = sys.argv[1:]
    if len(given) == 6 and given[0] == "draw":
        return draw(given[1], given[2], given[3], given[4], pathlib.Path(given[5]))
    if len(given) == 4 and given[0] == "denim":
        return denim(given[1], given[2], pathlib.Path(given[3]))
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
