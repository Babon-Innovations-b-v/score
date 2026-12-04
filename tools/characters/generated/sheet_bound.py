"""A garment's detailed TRELLIS.2 model carried on its clean sheet through a run (#223 garment foundation, 2026-12-03):
the clean single-layer sheet (`layered.py`) moves cleanly and keeps no detail; the model keeps the look and tears when
moved by itself. Every earlier tie of the model to a moving mesh (nearest-triangle barycentric, Blender's surface
deform, skinning plus a smoothed offset) bound a point to whatever lay nearest: across the two legs, onto the inner
wall. So, as cloth proxies are carried in practice (Houdini's Point Deform, Chaos Cloth's ProxyDeformer with its
selection sets):

1. `labelled`: both meshes split by body region (each leg, pelvis, the torso's front and back, each shoulder, each
   sleeve) by the dominant bone of their nearest skin point at the bind (`REGIONS`; the torso's bones' points by
   which side of their bone's skin's middle they lie).
2. `bound`: each model point bound to its K nearest sheet triangles of its own region or one beside it (`BESIDE`: the
   two legs are never beside each other, nor the two sleeves, and a sleeve is beside only its shoulder, so a sleeve
   hanging by her side is never carried by the torso's side), its nearest one's facing (`FACING_MOST`), within SPAN_M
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
6. Denim, not clay (round 5, owner on round 4: "closer, and cleaner, but still feels more like clay then denim"): the
   model's own soft bumps a few cm across are taken off the outer wall's offset from its sheet (`band_cut` between
   RELIEF_BAND_M's scales) and off the sheet itself at every frame (`sheet_banded`: laid on the model, the sheet
   carries most of them), and the model's own points are smoothed over MODEL_SMOOTH_M before they are bound (its
   surface folded over itself under a few mm drew dark specks); the run's folds and the stacks' relief stay, the
   denim's normal carries the fine scale;
   the drawn surface's mean curvature reported before and after (`curvature_measure`), and each point carries where a
   worn pair fades (`worn_of`: a fold's top lighter, a crease darker, cloth rubbing the skin lighter), read off the
   drawn rest, for the render to tone in place of TRELLIS.2's paint shade.
7. Tops (#223 bind tops, a's puffer and tee): each cloth draws its own build (`FABRIC`: its thickness, its stacked
   edges, how its relief is kept): a top's stacked edges are its hems, the body's lowest edge and each sleeve's cuff
   read along its arm (`top_places`, `sleeve_up`), and its neckline (`edges_of`; a pair of trousers is told by most
   of its points lying on the legs, `trousers`); jersey is built as denim is, at its own thickness; a thin top's two
   walls are told apart by the way they face (`facing_out`), not by height; a puffer's quilting is its own relief, so
   its channels are never band-stopped (only its lumps under QUILT_SMOOTH_M) and its lift is read over a channel's
   width.
   Sheet faces joining regions not beside each other are reported (`regions_bridged`).
8. An open front (#223 bind puffer, a's puffer: TRELLIS.2 made it zipped, her photo's hangs open, the tee showing
   neck to waist): the model is cut down its centre front (the body's middle line, on the body's front), from its
   collar's top to its hem there, as wide at each height as the photo's gap between the two fronts (`photo_gap`, read
   row by row down the garment's mask round its pixels' middle; `opened_front`), and its sheet made by `layered` on the
   cut model, which ends at its front opening; the two fronts are free edges, nothing ties them.
9. A glossy garment's colour (`tone`, GLOSSY): read on the photo's diffuse pixels alone (`diffuse`: its highlights are
   the light's colour), and given the render that drew the last tone, carried through what that render did to it
   (`through_render`: a's puffer, toned to its photo at chroma 8.2, drew 5.2 at L 59 under the park sky, its gloss
   laying the sky's grey over the whole shell).

Both walls of the model are carried (each lies a few mm off the single sheet, on its own side), so nothing is cut.

    python -m tools.characters.generated.sheet_bound draw <run.npz> <name> <glb> <body npz> <out> [<cloth> [<matrix
        npz>]]: the model (carried into the body's frame by the matrix npz's `matrix` when given) built as <cloth>
        (`FABRIC`, denim when none); the body's
        skin read in the pose the sheets were made on (`layered.pictured_pose`); writes <out>/<name>_bound.npz
        (frames: the drawn model's welded points at every run frame, rest (laid out on the sheet at rest), faces,
        corner_uv, hem: each point's way round its leg and height over its hem, m; worn: raised and rubbed, `worn_of`),
        <out>/<name>_paint.png
        (the model's own paint), <out>/<name>_shade.png (its broad light and dark, half the factor) and
        <out>/<name>_bound.json (points per region, points bound across regions, the drawn mesh's stretch over the walk
        against its rest and the sheet's beside it, the drawn thickness, the sheet faces joining the two legs).
    python -m tools.characters.generated.sheet_bound denim <photo> <jeans mask> <out>: fabrics.py's denim tile and
        jeans hem mark under <out>, and <out>/denim_toned (the tile's colour toned onto the photo's jeans in CIELAB).
    python -m tools.characters.generated.sheet_bound tone <photo> <garment mask> <out> <library fabric> <name>
        [<render> <render's garment mask> <the tone folder it drew>]: the fabric's tile (`TONED`) under <out>/<library
        fabric> and <out>/<name>, its colour toned onto the photo's garment in CIELAB (module docstring 9).
    python -m tools.characters.generated.sheet_bound open <glb> <matrix npz> <body npz> <photo's garment mask> <photo
        px per m> <out glb>: the model cut open down its front as the photo's garment hangs (module docstring 8), its
        own frame, paint and UV kept, and <out>.json (the gap read, the faces cut).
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

REGIONS = ("left_leg", "right_leg", "pelvis", "torso_front", "torso_back", "left_shoulder", "right_shoulder",
           "left_sleeve", "right_sleeve")
BONE_REGION = {"Root": "pelvis", "Hips": "pelvis", "Spine1": "pelvis", "Spine2": "torso", "Chest": "torso",
               "Neck1": "torso", "Neck2": "torso", "Head": "torso", "HeadEnd": "torso", "LeftShoulder": "left_shoulder",
               "RightShoulder": "right_shoulder", "LeftArm": "left_sleeve", "LeftForeArm": "left_sleeve",
               "LeftHand": "left_sleeve", "RightArm": "right_sleeve", "RightForeArm": "right_sleeve",
               "RightHand": "right_sleeve"}  # a leg's bones (Left*/Right* below the hips) are its leg's; "torso" is
# parted into its front and back (`labelled`)
FORWARD = np.array([0.0, 0.0, 1.0])  # the body's front in the bind (her toes and nose lie at +z)
BESIDE = {"left_leg": {"pelvis"}, "right_leg": {"pelvis"},
          "pelvis": {"left_leg", "right_leg", "torso_front", "torso_back"},
          "torso_front": {"pelvis", "torso_back", "left_shoulder", "right_shoulder"},
          "torso_back": {"pelvis", "torso_front", "left_shoulder", "right_shoulder"},
          "left_shoulder": {"torso_front", "torso_back", "left_sleeve"},
          "right_shoulder": {"torso_front", "torso_back", "right_sleeve"},
          "left_sleeve": {"left_shoulder"}, "right_sleeve": {"right_shoulder"}}  # a sleeve meets the body only at its
# shoulder: a sleeve hanging by the torso's side is never carried by the side's sheet, nor the two sleeves by each other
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
RELIEF_BAND_M = (0.0, 0.05)  # the model's own relief between these scales is taken off the outer wall's offset from
# its sheet (`band_cut`): TRELLIS.2's soft bumps a few cm across read as kneaded clay (#223 bind round 4, owner: "more
# like clay then denim"); finer is the denim's normal's, coarser the run's folds
SHEET_BAND_M = 0.02  # the sheet's own bumps finer than this are taken off along its normal at every frame
# (`sheet_banded`): the sheet is laid on the model at rest and carries its bumps (a's jeans' drawn rest |H| p50 at 1
# cm 5.77 /m, the sheet's own 5.74; cut off the offset alone, 5.65), and the run adds more (frame 0's sheet 7.41);
# over 2 cm the sheet's frame 0 went to 5.35 at 1 cm and kept its folds (4 cm 3.60 to 3.79), moving p99 3 mm
MODEL_SMOOTH_M = 0.003  # the model's own points smoothed over this before they are bound: TRELLIS.2 folds its surface
# over itself under a few mm (a's jeans: 3759 face pairs past 90 degrees at the knees, drawn as dark specks and lines)
EDGE_LEAST_M = 0.0005  # an edge counts at least this long in the surface Laplacian (the welded model's slivers)
WORN_SCALE_M = (0.03, 0.12)  # a fold's top or crease read as the curvature smoothed over the first less the second
# (a wear pattern a hand wide: at 1.2 and 5 cm it followed the few-cm bumps left and drew blotches, round 5 preview)
RUB_M = (0.004, 0.025)  # cloth this near the skin is rubbed fully, this far not at all (a thigh's front, a knee)
CURVE_SCALE_M = (0.01, 0.04)  # the drawn surface's mean curvature reported smoothed over each of these
SHADE_SIGMA_PX = 4.0  # the paint's light and dark kept blurred over this many texels (of its 2048)
SHADE_RANGE = (0.4, 1.8)  # ... and at most this far from its median
QUILT_SMOOTH_M = 0.015  # a puffer's outer wall's offset smoothed over this (its lumps; its 8 to 12 cm channels kept)
QUILT_SHEET_M = 0.01  # ... and its sheet's own bumps finer than this taken off at every frame
TONED = ("jersey_heather_grey", "nylon_taffeta_grey", "denim_indigo_twill")  # library fabrics `tone` lays on a photo
GAP_JUMP = 1.5  # a photo row whose gap between the fronts is past this times the median so far is under the hem
FRONT_REACH_M = 0.05  # the body's middle front to back read off the skin within this of its middle line; the model's
# centre front's top and hem read within it too
GLOSSY = ("nylon_taffeta_grey",)  # fabrics `tone` reads on the photo's diffuse pixels alone (`diffuse`)
DIFFUSE_TOP = 85  # a glossy garment's pixels over this lightness centile are its highlights
HIGHLIGHT_GREY = 0.5  # ... and its bright ones (over the median lightness) greyer than this share of its median chroma
FRONT_PAST = 0.05  # the open front's cut reaches this share of the front's height past its top and hem (the collar's
# and the hem's turned edges)
FABRIC = {  # each cloth's drawn build (module docstring 7)
    "denim": {"cloth": CLOTH_M, "stack": STACK_M, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "height",
              "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": HEM_TURN_M, "neck_band": None},
    # a 160 g/m2 single jersey 0.5 to 0.7 mm; its hems turned once and coverstitched (two layers and the stitch) some
    # 2 cm, its crew neck a 1.3 to 1.5 cm rib folded double; TRELLIS.2's few-cm bumps read as clay as the jeans' did.
    # Its walls are told apart by which way they face (`facing_out`): a's tee's walls lie 1.2 mm apart (median, to
    # the nearest point facing the other way) and 1 to 6 mm under the top within WALL_REACH_M (p10, p90), so by
    # height half its walls read as the other's and the cloth drew 0.21 mm thick (median, of 0.6)
    "jersey": {"cloth": 0.0006, "stack": 0.002, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "facing",
               "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.02, "neck_band": 0.015},
    # a puffer: its shell and lining pressed together at a sewn edge some 3 mm (a's model's walls 2.95 mm apart, median,
    # to the nearest point facing the other way), its bound hem, cuffs and collar edge 7 mm over 1.5 and 1 cm; its
    # quilting is its own relief, channels 5 to 12 mm deep every 8 to 15 cm (its relief off itself smoothed over 2 and
    # 4 cm, p5 to p95, -5.2 to 5.3 and -11.7 to 12.0 mm; its sheet's -1.9 to 4.2 and -2.2 to 12.0), so its channels are
    # never band-stopped, its lift reads its top over a channel's width and eases what lies under it over a channel's depth
    # (`outer_lift` over 4 cm, `kept_out` over 6 mm: over 1.5 cm and 1 mm the channels were laid flat on the sheet), and
    # its walls are told apart by the way they face (by height within 2.5 mm of the top over 4 cm, a channel's floor
    # read as the lining and the walls drew 1.8 mm apart of 4; its points lie 0.7 to 9 mm under that top, p10 to p90)
    # Its own small lumps are taken off though (#223 bind puffer, round 9 judged at full size: the gloss drew TRELLIS.2's
    # lumps a cm or two across as wobbly broken highlights where the photo's run in long streaks down each channel):
    # the outer wall's offset smoothed over QUILT_SMOOTH_M and the sheet over QUILT_SHEET_M (a's puffer's drawn rest
    # |H| p50 at 1 cm 7.83 to 5.54 /m, at 4 cm 2.83 to 2.99: the channels kept; over 2 and 2.5 cm 4.86 and 4.44, the
    # channels' own depth halved on a 10 cm quilt)
    "nylon": {"cloth": 0.003, "stack": 0.007, "relief": 0.006, "wall_reach": 0.04, "walls": "facing",
              "band": (0.0, QUILT_SMOOTH_M), "sheet_band": QUILT_SHEET_M, "hem_turn": 0.015, "neck_band": 0.01},
}


def region_of_bone(name):
    """The body region a bone's skin belongs to (REGIONS)."""
    if name in BONE_REGION:
        return BONE_REGION[name]
    for side in ("Left", "Right"):
        if name.startswith(side):
            return f"{side.lower()}_leg"
    raise ValueError(f"no region for bone {name}")


def labelled(points, skin, weights, names):
    """Each point's region (index into REGIONS): its nearest skin point's dominant bone's; a torso bone's points parted
    into its front and back by which side of that bone's skin's middle they lie along FORWARD."""
    bones = [region_of_bone(str(name)) for name in names]
    nearest = cKDTree(skin).query(points)[1]
    dominant = np.argmax(weights, axis=1)
    bone = dominant[nearest]
    regions = np.array([REGIONS.index(bones[index]) if bones[index] != "torso" else -1 for index in bone])
    for index in np.unique(bone[regions < 0]):
        mine = (regions < 0) & (bone == index)
        middle = skin[dominant == index].mean(axis=0)
        regions[mine] = np.where((points[mine] - middle) @ FORWARD >= 0.0, REGIONS.index("torso_front"),
                                 REGIONS.index("torso_back"))
    return regions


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


def wall_ball(points, near, reach=WALL_REACH_M):
    """Each point's `near` points within `reach` (at most WALL_NEIGHBOURS; past WALL_REACH_M every n-th, n the reach
    over WALL_REACH_M squared, so they still span it):
    (the near points' indices, each point's members as indices into them, len(near points) where none, and which
    members are real)."""
    held = np.flatnonzero(near)[::max(int(np.ceil((reach / WALL_REACH_M) ** 2)), 1)]
    count = min(WALL_NEIGHBOURS, len(held))
    distance, index = cKDTree(points[held]).query(points, k=count, distance_upper_bound=reach)
    inside = np.isfinite(distance).reshape(len(points), count)
    return held, np.where(inside, index.reshape(len(points), count), len(held)), inside


def wall_top(heights, ball):
    """Each point's highest near height in its ball (-inf where it holds none)."""
    held, index, _ = ball
    return np.r_[heights[held], -np.inf][index].max(axis=1)


def outer_lift(heights, ball, floor=CLEAR_M, relief=RELIEF_M):
    """The lift each point takes along the sheet's normal so its outer wall's top lies `relief` + `floor` off the
    sheet: the highest near point's height in its `ball` (`wall_ball`), averaged over the same ball (none where it
    lies higher already)."""
    held, index, inside = ball
    top = wall_top(heights, ball)
    tops = np.r_[top[held], 0.0][index]
    smooth = np.where(inside, tops, 0.0).sum(axis=1) / np.maximum(inside.sum(axis=1), 1)
    return np.where(inside.any(axis=1), np.maximum(relief + floor - smooth, 0.0), 0.0)


def facing_out(normals, outward, heights):
    """Which points are the outer wall's by the way they face: their model normal along their sheet's `outward`, or
    against it when the model is wound inside out (the points facing out lie lower on the whole)."""
    out = np.sum(normals * outward, axis=1) > 0.0
    if out.all() or not out.any():
        return out
    return out if heights[out].mean() >= heights[~out].mean() else ~out


def outer_wall(heights, ball, gap=WALL_GAP_M):
    """Which points are the outer wall's: within `gap` under the highest near point round them (a point with no near
    point round it counts as outer: it is laid as the outer wall is)."""
    return heights >= wall_top(heights, ball) - gap


def kept_out(heights, floor=CLEAR_M, relief=RELIEF_M):
    """Heights eased onto `floor`: unchanged from `relief` + `floor` up, under it `floor` plus `relief` times the
    exponential of how far under it they lie (smooth, in order, never under `floor`)."""
    under = heights - (relief + floor)
    return np.where(under >= 0.0, heights, floor + relief * np.exp(np.minimum(under, 0.0) / relief))


def walls_apart(points, laid, outer, inner, cloth=CLOTH_M):
    """The `inner` points' heights: `cloth` under the lowest laid height of the WALL_UNDER nearest `outer` points, never
    under CLEAR_M (the walls a cloth's thickness apart; under the outer wall's relief its tops stand further out)."""
    held = np.flatnonzero(outer)
    count = min(WALL_UNDER, len(held))
    index = cKDTree(points[held]).query(points[inner], k=count)[1].reshape(-1, count)
    return np.maximum(laid[held][index].min(axis=1) - cloth, CLEAR_M)


def surface_laplacian(points, faces, kept=None):
    """The surface's Laplacian on its points (sparse, 1/m2): each point's differences to its neighbours over their
    edges' lengths squared (at least EDGE_LEAST_M), times 4 over its neighbour count (a flat ring's Laplace-Beltrami);
    with `kept`, only edges between kept points."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    if kept is not None:
        edges = edges[kept[edges].all(axis=1)]
    weight = 1.0 / np.maximum(np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1), EDGE_LEAST_M) ** 2
    count = len(points)
    rows, columns = np.r_[edges[:, 0], edges[:, 1]], np.r_[edges[:, 1], edges[:, 0]]
    joined = sparse.coo_matrix((np.r_[weight, weight], (rows, columns)), shape=(count, count)).tocsr()
    neighbours = np.bincount(edges.reshape(-1), minlength=count)
    degree = sparse.diags(np.asarray(joined.sum(axis=1)).ravel())
    return sparse.diags(4.0 / np.maximum(neighbours, 1)) @ (joined - degree)


def smoothed(values, laplacian, sigma):
    """`values` (points or points x n) smoothed over about `sigma` (m): one implicit step of the heat flow to time
    sigma^2 / 2."""
    return splu((sparse.identity(laplacian.shape[0]) - 0.5 * sigma * sigma * laplacian).tocsc()).solve(values)


def band_cut(heights, laplacian, band=RELIEF_BAND_M):
    """`heights` with what lies between the `band`'s two scales taken off (smoothed over the first less smoothed
    over the second): what is finer and what is coarser stay."""
    return heights - (smoothed(heights, laplacian, band[0]) - smoothed(heights, laplacian, band[1]))


def sheet_banded(frames, rest, faces, sigma=SHEET_BAND_M):
    """Each of the sheet's `frames` with its relief finer than `sigma` taken off along its normal: the frame less
    itself smoothed over `sigma` (`smoothed` on the rest's Laplacian), less what that smoothing shrinks a curved
    surface by (read as a second smoothing's move, so a leg's round stays), taken along the smoothed frame's normals
    (a hem's edge is not drawn in along the cloth)."""
    solve = splu((sparse.identity(len(rest)) - 0.5 * sigma * sigma * surface_laplacian(rest, faces)).tocsc()).solve
    banded = []
    for frame in frames:
        frame = np.asarray(frame, float)
        smooth = solve(frame)
        fine = frame - 2.0 * smooth + solve(smooth)
        normals = cloth_tether.vertex_normals(smooth, faces)
        banded.append(frame - np.sum(fine * normals, axis=1, keepdims=True) * normals)
    return banded


def mean_curvature(points, laplacian, normals, sigma):
    """Each point's mean curvature (1/m, positive where the surface bulges along `normals`) on the surface smoothed
    over `sigma`."""
    return -0.5 * np.sum((laplacian @ smoothed(points, laplacian, sigma)) * normals, axis=1)


def curvature_measure(points, faces, kept):
    """The drawn surface's mean curvature over the `kept` points smoothed over each CURVE_SCALE_M: {"<cm>": its |H|
    p50 and p90, 1/m}."""
    laplacian = surface_laplacian(points, faces, kept)
    normals = cloth_tether.vertex_normals(points, faces)
    return {f"{sigma * 100:g}cm": [round(float(value), 2) for value in np.quantile(
        np.abs(mean_curvature(points, laplacian, normals, sigma)[kept]), [0.5, 0.9])] for sigma in CURVE_SCALE_M}


def worn_of(points, laplacian, outward, skin_height, scale=WORN_SCALE_M, rub=RUB_M):
    """Where a worn pair fades: (raised, rubbed) per point. Raised, -1 to 1: a fold's top over a crease, the mean
    curvature along `outward` smoothed over the first `scale` less over the second (the leg's own round taken off),
    over its 80th centile's size, through tanh. Rubbed, 0 to 1: the cloth's `skin_height` from `rub`'s far end (none)
    down to its near end (all), smoothstep."""
    fold = (mean_curvature(points, laplacian, outward, scale[0]) - mean_curvature(points, laplacian, outward, scale[1]))
    raised = np.tanh(fold / max(float(np.quantile(np.abs(fold), 0.8)), 1e-9))
    share = np.clip((rub[1] - skin_height) / (rub[1] - rub[0]), 0.0, 1.0)
    return raised, share * share * (3.0 - 2.0 * share)


def outward_of(binding, sheet, faces):
    """Each bound point's outward way: its triangles' interpolated sheet normals, weighted."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])[3]
    way = np.einsum("pk,pkd->pd", binding["weights"], normal)
    return way / np.maximum(np.linalg.norm(way, axis=1, keepdims=True), 1e-12)


def laid_out(binding, points, far, cloth=CLOTH_M, faces=None, band=RELIEF_BAND_M, relief=RELIEF_M,
             wall_reach=WALL_REACH_M, facing=None):
    """The binding with every point's offset along each triangle's normal set so no point is carried under the sheet
    and the two walls lie a `cloth` apart (module docstring 4): the outer wall (`facing` when given, `facing_out`; else
    `outer_wall`, within WALL_GAP_M under the top within `wall_reach`) lifted by `outer_lift` (its top read within
    `wall_reach`) and eased by `kept_out` over `relief` onto CLEAR_M + `cloth`, with the model's `faces` its relief
    between the `band`'s scales taken off (`band_cut`, never under that floor; none when `band` is None), the inner
    wall laid `cloth` under it (`walls_apart`), both read off the points not `far`: (binding, which points are the
    outer wall's)."""
    heights = heights_of(binding)
    floor = CLEAR_M + cloth
    ball = wall_ball(points, ~far, wall_reach)
    outer = (outer_wall(heights, ball) if facing is None else facing) | far
    offsets = binding["offsets"].copy()
    offsets[..., 2] = kept_out(offsets[..., 2] + outer_lift(heights, ball, floor, relief)[:, None], floor, relief)
    laid = np.einsum("pk,pk->p", binding["weights"], offsets[..., 2])
    if faces is not None and band is not None:
        wall = outer & ~far
        cut = np.where(wall, band_cut(laid, surface_laplacian(points, faces, wall), band) - laid, 0.0)
        offsets[..., 2] = np.maximum(offsets[..., 2] + cut[:, None], floor)
        laid = np.einsum("pk,pk->p", binding["weights"], offsets[..., 2])
    inner = ~outer
    if inner.any() and (outer & ~far).any():
        offsets[inner, :, 2] = walls_apart(points, laid, outer & ~far, inner, cloth)[:, None]
    return {**binding, "offsets": offsets}, outer


def edge_over(place, top=False, up=None):
    """Each point's height along `up` (+y when None) over the lowest edge of `place` (under the highest with `top`) at
    its turn round its axis (read in HEM_BINS turns, each the median of it and its neighbours, interpolated between
    their middles; the axis the middle of the points within HEM_AXIS_M of that edge): (heights, turns, offsets from the
    axis across)."""
    if up is None:
        level, across = place[:, 1], place[:, [0, 2]]
    else:
        up = np.asarray(up, float) / np.linalg.norm(up)
        first = np.cross(up, [0.0, 0.0, 1.0] if abs(up[2]) < 0.9 else [1.0, 0.0, 0.0])
        first /= np.linalg.norm(first)
        level, across = place @ up, np.stack([place @ first, place @ np.cross(up, first)], axis=1)
    level = -level if top else level
    axis = across[level < level.min() + HEM_AXIS_M].mean(axis=0)
    off = across - axis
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


def sleeve_up(skin, skin_regions, region):
    """A sleeve's way up its arm, cuff to shoulder: its arm's skin's longest axis (shoulder to hand), turned toward the
    body's middle."""
    arm = skin[skin_regions == region]
    middle = arm.mean(axis=0)
    axis = np.linalg.svd(arm - middle, full_matrices=False)[2][0]
    return axis if np.dot(axis, skin.mean(axis=0) - middle) > 0.0 else -axis


def top_places(points, regions, skin, skin_regions):
    """A top's (anything but a pair of trousers) edges: each point's height over its nearest hem, the body's lowest
    edge for the body's points and its sleeve's cuff along its arm (`sleeve_up`) for a sleeve's, and each body point's
    depth under the neckline (the body's top edge): (heights, depths), inf where a point has none."""
    over, under = np.full(len(points), np.inf), np.full(len(points), np.inf)
    body = np.flatnonzero(np.isin(regions, [REGIONS.index(name) for name in ("pelvis", "torso_front", "torso_back",
                                                                             "left_shoulder", "right_shoulder")]))
    if len(body):
        over[body] = edge_over(points[body])[0]
        under[body] = edge_over(points[body], top=True)[0]
    for name in ("left_sleeve", "right_sleeve"):
        mine = np.flatnonzero(regions == REGIONS.index(name))
        if len(mine) and (skin_regions == REGIONS.index(name)).any():
            over[mine] = edge_over(points[mine], up=sleeve_up(skin, skin_regions, REGIONS.index(name)))[0]
    return over, under


def trousers(regions):
    """Whether a garment is a pair of trousers: most of its points its legs'."""
    return bool(np.isin(regions, [REGIONS.index("left_leg"), REGIONS.index("right_leg")]).mean() > 0.5)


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


def stack_lift(over, under, across, lift=STACK_M - CLOTH_M, turn=HEM_TURN_M, band=WAIST_BAND_M):
    """Each point's lift out of the cloth by the stacked layers under it: the turned-up hem (`over` its lowest edge,
    `lift` over `turn`), the waistband or neckband (`under` the top edge, `lift` over `band`) and the seams (`across`
    from a seam line), the most of the three."""
    def safe(values):
        return np.where(np.isfinite(values), values, 1.0)
    return np.max([np.where(np.isfinite(over), hem_turn(safe(over), lift=lift, turn=turn), 0.0),
                   np.where(np.isfinite(under), hem_turn(safe(under), lift=lift, turn=band), 0.0),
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


def beside_matrix():
    """Which regions a region's points may be bound to (itself and those BESIDE it), REGIONS x REGIONS."""
    allowed = np.eye(len(REGIONS), dtype=bool)
    for region, beside in BESIDE.items():
        for name in beside:
            allowed[REGIONS.index(region), REGIONS.index(name)] = True
    return allowed


def regions_bridged(sheet_faces, sheet_regions):
    """How many sheet faces join two regions not BESIDE each other (a sleeve and the torso's side under the arm, the
    two legs), by the pair: {"<region> + <region>": faces}."""
    corners = sheet_regions[sheet_faces]
    pairs = np.sort(corners[:, [[0, 1], [1, 2], [2, 0]]], axis=2)
    apart = ~beside_matrix()[pairs[..., 0], pairs[..., 1]]
    bridged = np.flatnonzero(apart.any(axis=1))
    first = pairs[bridged, np.argmax(apart[bridged], axis=1)]
    keys, counts = np.unique(first, axis=0, return_counts=True)
    return {f"{REGIONS[low]} + {REGIONS[high]}": int(count) for (low, high), count in zip(keys, counts)}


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
    allowed = beside_matrix()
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
    """The edges' lengths over their rest lengths, edges at least `shortest` long at rest: 99th and 99.9th centiles
    and most."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    rest_length = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    edges, rest_length = edges[rest_length >= shortest], rest_length[rest_length >= shortest]
    ratio = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1) / rest_length
    return float(np.quantile(ratio, 0.99)), float(np.quantile(ratio, 0.999)), float(ratio.max())


def model_of(glb, matrix=None):
    """The placed model's one mesh, carried by the 4 x 4 in the `matrix` npz when given: (points, faces, uv per point,
    paint image)."""
    mesh = trimesh.load(glb, force="mesh", process=False)
    if matrix is not None:
        mesh.apply_transform(np.load(matrix)["matrix"])
    return (np.asarray(mesh.vertices, float), np.asarray(mesh.faces), np.asarray(mesh.visual.uv, float),
            mesh.visual.material.baseColorTexture)


def edges_of(rest, regions, skin, skin_regions, fabric):
    """A garment's stacked edges (`stack_lift`'s three readings): a pair of trousers' leg hems, waistband and seams
    (`hem_places`, `waist_places`, `seam_places`), a top's hems and neckline (`top_places`, no seams): (over, under,
    across, arcs round a trouser leg's hem, 0 elsewhere)."""
    if trousers(regions):
        over, arc = hem_places(rest, regions)
        return over, waist_places(rest, regions), seam_places(rest, regions), arc
    over, under = top_places(rest, regions, skin, skin_regions)
    if fabric["neck_band"] is None:
        under = np.full(len(rest), np.inf)
    return over, under, np.full(len(rest), np.inf), np.zeros(len(rest))


def draw(run_path, name, glb, body_path, out, cloth="denim", matrix=None):
    """`draw` (module docstring)."""
    out.mkdir(parents=True, exist_ok=True)
    fabric = FABRIC[cloth]
    run, body = np.load(run_path), np.load(body_path)
    points, model_faces, uv, paint = model_of(glb, matrix)
    rest, faces, _ = welded(points, model_faces)
    rest = smoothed(rest, surface_laplacian(rest, faces), MODEL_SMOOTH_M)
    sheet, sheet_faces = np.asarray(run[f"{name}/rest"], float), run[f"{name}/faces"].astype(np.int64)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    skin_regions = labelled(skin, skin, body["weights"], names)
    rest_regions = labelled(rest, skin, body["weights"], names)
    sheet_regions = labelled(sheet, skin, body["weights"], names)
    binding = bound(rest, rest_regions, sheet, sheet_faces, sheet_regions)
    far = far_of(binding, rest, skin, body["faces"])
    under = heights_of(binding)[~far] < 0.0
    over, waist, seams, arc = edges_of(rest, rest_regions, skin, skin_regions, fabric)
    lift = stack_lift(over, waist, seams, lift=fabric["stack"] - fabric["cloth"], turn=fabric["hem_turn"],
                      band=fabric["neck_band"] or WAIST_BAND_M)
    fill = fill_of(faces, len(rest), far)
    build = {key: fabric[key] for key in ("cloth", "relief", "wall_reach")}
    if fabric["walls"] == "facing":
        build["facing"] = facing_out(cloth_tether.vertex_normals(rest, faces), outward_of(binding, sheet, sheet_faces),
                                     heights_of(binding))
    unbanded, outer = laid_out(binding, rest, far, **build)
    unbanded = stacked(unbanded, lift, outer)
    plain = {"rest": filled(drawn(unbanded, sheet, sheet_faces), rest, fill),
             "frame0": filled(drawn(unbanded, np.asarray(run[name][0], float), sheet_faces), rest, fill)}
    binding, outer = laid_out(binding, rest, far, faces=faces, band=fabric["band"], **build)
    binding = stacked(binding, lift, outer)
    sheets = [sheet, *(np.asarray(frame, float) for frame in run[name])]
    if fabric["sheet_band"]:
        sheets = sheet_banded(sheets, sheet, sheet_faces, fabric["sheet_band"])
    sheet_rest, *sheet_frames = sheets
    laid = filled(drawn(binding, sheet_rest, sheet_faces), rest, fill)
    raised, rubbed = worn_of(laid, surface_laplacian(laid, faces), outward_of(binding, sheet_rest, sheet_faces),
                             worn.signed_off(laid, skin, body["faces"])[0])
    frames = np.stack([filled(drawn(binding, frame, sheet_faces), rest, fill) for frame in sheet_frames]).astype(
        np.float32)
    wall = outer & ~far
    curvature = {"before": {key: curvature_measure(points, faces, wall) for key, points in plain.items()},
                 "after": {"rest": curvature_measure(laid, faces, wall),
                           "frame0": curvature_measure(frames[0].astype(float), faces, wall)}}
    across, other = across_regions(binding, rest_regions, sheet_faces, sheet_regions)
    stretches = [edge_stretch(frame, laid, faces) for frame in frames]
    sheet_stretches = [layered.stretch(np.asarray(frame, float), sheet, sheet_faces) for frame in run[name]]
    np.savez(out / f"{name}_bound.npz", frames=frames, rest=laid.astype(np.float32), faces=faces.astype(np.int32),
             corner_uv=uv[model_faces].astype(np.float32),
             hem=np.stack([arc, np.where(np.isfinite(over), np.maximum(over, 0.0), 1.0)], axis=1).astype(np.float32),
             worn=np.stack([raised, rubbed], axis=1).astype(np.float32))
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
                        for zone, zone_of in (("hem", over < fabric["hem_turn"] - HEM_ROUND_M),
                                              ("waistband", (waist > HEM_ROUND_M)
                                               & (waist < (fabric["neck_band"] or WAIST_BAND_M))),
                                              ("seams", seams < SEAM_HALF_M))},
             "fabric": cloth, "trousers": trousers(rest_regions),
             "sheet_faces_joining_legs": legs_joined(sheet_faces, sheet_regions),
             "sheet_faces_bridging_regions": regions_bridged(sheet_faces, sheet_regions),
             "mean_curvature_p50_p90": curvature,
             "worn": {"raised_p10_p50_p90": [round(float(value), 3) for value in np.quantile(raised, [0.1, 0.5, 0.9])],
                      "rubbed_share": round(float((rubbed > 0.5).mean()), 3)},
             "drawn_stretch_p99": max(stretch[0] for stretch in stretches),
             "drawn_stretch_p999_most": max(stretch[1] for stretch in stretches),
             "drawn_stretch_most": max(stretch[2] for stretch in stretches),
             "drawn_stretch_most_frame": int(np.argmax([stretch[2] for stretch in stretches])),
             "sheet_stretch_p99_most": max(stretch[0] for stretch in sheet_stretches),
             "sheet_stretch_most": max(stretch[1] for stretch in sheet_stretches)}
    (out / f"{name}_bound.json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)


def photo_gap(mask):
    """The photo's open front (module docstring 8): from the garment `mask`'s top row down, the gap (px) round its
    middle column (its pixels' mean: the gap's own columns hold none, so their columns' median is off it) between its
    two fronts, to the last row both fronts hold (a gap past GAP_JUMP times the median so
    far is the hem passed, the sleeves alone either side; a row the garment closes across reads 0): (each row's share
    of that height from the top, its gap)."""
    rows = np.flatnonzero(mask.any(axis=1))
    middle = int(round(float(np.nonzero(mask)[1].mean())))
    gaps = []
    for row in range(rows[0], rows[-1] + 1):
        line = mask[row]
        left, right = np.flatnonzero(line[:middle]), np.flatnonzero(line[middle:])
        if not len(left) or not len(right):
            break
        gap = 0 if line[middle] else middle + right[0] - left[-1]
        if gaps and gap > GAP_JUMP * max(float(np.median(gaps)), 1.0):
            break
        gaps.append(gap)
    return np.linspace(0.0, 1.0, len(gaps)), np.array(gaps, float)


def body_middle(skin, low, high, middle_x, reach=FRONT_REACH_M, step=SEAM_BIN_M):
    """The body's middle front to back (z) at each height from `low` to `high` (m), read in slices `step` tall off the
    skin within `reach` of its middle line `middle_x`: (heights, middles)."""
    near = np.abs(skin[:, 0] - middle_x) < reach
    levels, middles = [], []
    for level in np.arange(low, high + step, step):
        mine = near & (np.abs(skin[:, 1] - level) < step)
        if mine.any():
            levels.append(level)
            middles.append(0.5 * (skin[mine, 2].min() + skin[mine, 2].max()))
    return np.array(levels), np.array(middles)


def opened_front(points, faces, skin, middle_x, shares, gaps_m, reach=FRONT_REACH_M):
    """Which of the placed model's `faces` the open front keeps: cut down its centre front (the body's middle line
    `middle_x`, on the body's front) from its collar's top to its hem there, as wide at each height as the photo's
    gap (`gaps_m` at `shares` of the front's height from its top), so the two fronts end in free edges with the
    sheets under them between."""
    low_skin, high_skin = skin[:, 1].min(), skin[:, 1].max()
    levels, middles = body_middle(skin, low_skin, high_skin, middle_x)
    front = points[:, 2] > np.interp(points[:, 1], levels, middles)
    line = front & (np.abs(points[:, 0] - middle_x) < reach)
    top, hem = points[line, 1].max(), points[line, 1].min()
    centres = points[faces].mean(axis=1)
    share = (top - centres[:, 1]) / (top - hem)
    half = 0.5 * np.interp(share, shares, gaps_m)
    cut = ((centres[:, 2] > np.interp(centres[:, 1], levels, middles)) & (np.abs(centres[:, 0] - middle_x) < half)
           & (share > -FRONT_PAST) & (share < 1.0 + FRONT_PAST))
    return ~cut


def opened(glb, matrix, body_path, mask_path, px_per_m, out):
    """`open` (module docstring): the model cut open down its front as the photo's garment hangs open, written as a
    glb (its own frame, paint and UV kept) beside a record of the gap and the faces cut."""
    from PIL import Image
    body = np.load(body_path)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    skin_regions = labelled(skin, skin, body["weights"], names)
    middle_x = float(np.median(skin[np.isin(skin_regions, [REGIONS.index("torso_front"),
                                                            REGIONS.index("torso_back")]), 0]))
    shares, gaps = photo_gap(np.asarray(Image.open(mask_path).convert("L")) > 127)
    points = model_of(glb, matrix)[0]
    mesh = trimesh.load(glb, force="mesh", process=False)
    keep = opened_front(points, np.asarray(mesh.faces), skin, middle_x, shares, gaps / float(px_per_m))
    mesh.update_faces(keep)
    mesh.remove_unreferenced_vertices()
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    found = {"middle_x_m": round(middle_x, 4), "faces_cut": int((~keep).sum()), "faces_kept": int(keep.sum()),
             "gap_cm_at_share": {f"{share:.1f}": round(float(np.interp(share, shares, gaps)) / float(px_per_m) * 100,
                                                       1) for share in np.linspace(0.0, 1.0, 11)},
             "photo_rows": int(len(gaps))}
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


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


def masked_pixels(picture, mask):
    """A picture's pixels (sRGB 0..1) under its `mask` (a grey or alpha picture, over half)."""
    from PIL import Image
    shade = Image.open(mask)
    shade = shade.getchannel("A") if shade.mode == "RGBA" else shade.convert("L")
    return np.asarray(Image.open(picture).convert("RGB"), float)[np.asarray(shade) > 127] / 255.0


def diffuse(pixels, top=DIFFUSE_TOP, grey=HIGHLIGHT_GREY):
    """A glossy garment's diffuse pixels (sRGB 0..1): its specular highlights left out, every pixel over its `top`
    lightness centile and every bright greyed one (over the median lightness, its chroma under `grey` of the median's):
    a highlight is the light's colour, not the cloth's."""
    from skimage.color import rgb2lab
    lab = rgb2lab(pixels[None])[0]
    lightness, chroma = lab[:, 0], np.hypot(lab[:, 1], lab[:, 2])
    highlight = (lightness > np.percentile(lightness, top)) | (
        (lightness > np.median(lightness)) & (chroma < grey * np.median(chroma)))
    return pixels[~highlight]


def lab_medians(pixels):
    """Pixels' (sRGB 0..1) CIELAB medians: lightness, chroma, hue (radians, off the medians of a and b)."""
    from skimage.color import rgb2lab
    lab = rgb2lab(pixels[None])[0]
    return np.array([np.median(lab[:, 0]), np.median(np.hypot(lab[:, 1], lab[:, 2])),
                     np.arctan2(np.median(lab[:, 2]), np.median(lab[:, 1]))])


def through_render(pixels, drawn, seen):
    """The photo's `pixels` (sRGB 0..1) moved by what the render did to the colour it was given: `drawn` the medians
    (`lab_medians`) of the tile it drew, `seen` those of its diffuse pixels. Lightness shifted by what the render added,
    chroma scaled by what it kept, hue turned back by its turn, so the tile toned to them draws as the photo's colour
    (its gloss adds the sky's grey over the whole shell; a puffer toned to its photo at chroma 8.2 drew 5.2)."""
    from skimage.color import lab2rgb, rgb2lab
    lab = rgb2lab(pixels[None])[0]
    chroma = np.hypot(lab[:, 1], lab[:, 2]) * drawn[1] / max(seen[1], 1e-6)
    hue = np.arctan2(lab[:, 2], lab[:, 1]) + np.angle(np.exp(1j * (drawn[2] - seen[2])))
    moved = np.stack([lab[:, 0] + drawn[0] - seen[0], chroma * np.cos(hue), chroma * np.sin(hue)], axis=1)
    return np.clip(lab2rgb(moved[None])[0], 0.0, 1.0)


def fabric_toned(photo, mask, out, surface, toned_name, render=None):
    """The library fabric `surface`'s tile drawn by fabrics.py under <out>/<surface> and its colour toned onto the
    photo's garment (its `mask`'s pixels; a GLOSSY fabric's diffuse ones alone) in CIELAB under <out>/<toned_name>
    (worn.toned_paint, the tile's own spread kept); given `render` (<picture> <its mask> <the tone folder it drew>), the
    photo's colour carried through what that render did to the tone it drew (`through_render`): the toning's
    record."""
    from PIL import Image
    from tools.characters.garments import fabrics
    (out / surface).mkdir(parents=True, exist_ok=True)
    fabrics.fabric_written(out / surface, surface, fabrics.FABRICS[surface])
    tile = np.asarray(Image.open(out / surface / "colour.png").convert("RGB"), float) / 255.0
    pixels = masked_pixels(photo, mask)
    glossy = surface in GLOSSY
    if glossy:
        pixels = diffuse(pixels)
    record = {"photo_read": [round(float(value), 1) for value in lab_medians(pixels) * [1, 1, 180 / np.pi]]}
    if render is not None:
        picture, picture_mask, drawn_tone = render
        seen = masked_pixels(picture, picture_mask)
        seen = lab_medians(diffuse(seen) if glossy else seen)
        drawn = lab_medians(np.asarray(Image.open(pathlib.Path(drawn_tone) / "colour.png").convert("RGB"),
                                       float).reshape(-1, 3) / 255.0)
        pixels = through_render(pixels, drawn, seen)
        record["render_drawn"] = [round(float(value), 1) for value in drawn * [1, 1, 180 / np.pi]]
        record["render_seen"] = [round(float(value), 1) for value in seen * [1, 1, 180 / np.pi]]
    toned, stats = worn.toned_paint(tile.reshape(-1, 3), np.ones(tile.shape[0] * tile.shape[1], bool), pixels,
                                    most=1.0)
    stats = {**record, **stats}
    own = out / toned_name
    own.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.round(np.clip(toned.reshape(tile.shape), 0.0, 1.0) * 255).astype(np.uint8), "RGB").save(
        own / "colour.png")
    for kept in ("normal.png", "orm.png", "surface.json", "material.usda"):
        (own / kept).write_bytes((out / surface / kept).read_bytes())
    (own / "toned.json").write_text(json.dumps(stats, indent=1, default=float))
    print(json.dumps(stats, default=float), flush=True)
    return stats


def denim(photo, mask, out):
    """`denim` (module docstring): the library denim toned onto the photo's jeans (`fabric_toned`, <out>/denim_toned)
    and its hem mark drawn by fabrics.py."""
    from tools.characters.garments import fabrics
    fabric_toned(photo, mask, out, "denim_indigo_twill", "denim_toned")
    (out / "hem_jeans_gold").mkdir(parents=True, exist_ok=True)
    fabrics.mark_written(out / "hem_jeans_gold", "hem_jeans_gold", fabrics.MARKS["hem_jeans_gold"])


def main():
    given = sys.argv[1:]
    if 6 <= len(given) <= 8 and given[0] == "draw":
        return draw(given[1], given[2], given[3], given[4], pathlib.Path(given[5]), *given[6:])
    if len(given) == 4 and given[0] == "denim":
        return denim(given[1], given[2], pathlib.Path(given[3]))
    if len(given) in (6, 9) and given[0] == "tone" and given[4] in TONED:
        return fabric_toned(given[1], given[2], pathlib.Path(given[3]), given[4], given[5], given[6:] or None)
    if len(given) == 7 and given[0] == "open":
        return opened(*given[1:])
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
