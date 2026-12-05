"""SOMA's head registered onto the head model's skin (#223 head foundation; replaces body.py's closest-place pull).

The head model (head.glb, laid on the body) is a TRELLIS.2 marching-cubes sheet, its triangles wound either way, its
hair, beard and cloth on the same surface as its skin. SOMA's head region (over its jaw ring, `soma_marks`) is moved
onto it by one landmark-guided non-rigid ICP (Amberg, Romdhani and Vetter 2007: a smooth field of per-point affine
moves, stiff to loose, trimesh's `nricp_amberg`), never by closest-place projection:
- the target is the head model's skin faces only (never its hair, beard, cloth or the hair step's scalp patch: under
  them SOMA's own skull and jaw are carried by the stiffness and the skull's landmarks), welded across the glTF's UV
  seams, wound outward and Taubin-smoothed (`skin_target`), so its ~4 mm facets are no target; over the face the
  sheet's skin is swapped for the face fitted to the photo (face_fit.py's ICT-FaceKit face laid on the head model,
  `face_target`: the sheet's faces under its footprint, within FACE_REACH_M in depth, off, its narrow face in);
- the landmarks are that fitted face's own (`face_marks`): SOMA's lid rims on its lid margins, its mouth rim on its
  lips' seam, the nose's tip and the menton on its, the jaw ring held where the similarity start put it
  (`similarity_start`) (#223 face45: the lid openings and lip seam re-read on the sheet missed the photo's by 4 to
  12 px, the fitted face's by under 1.3 px);
- SOMA's posed head is first laid again from its mean (`unsheared`: the posing crushed and folded the skin under the
  chin), and the band between its jaw ring and neck ring is filled by one bi-harmonic solve of its move off SOMA's
  mean laid on the neck (`band_blended`): the head region above, SOMA's posed neck under the neck ring, smooth across
  both, no height bands.
Its measures (`turned_faces`, `area_ratios`, `normal_degrees`, `mark_misses`) are the design's M1 to M4.
"""
import itertools
import json
import pathlib

import numpy as np
import trimesh
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse import linalg as splinalg
from scipy.spatial import cKDTree

from tools.characters.generated import body, head_swap

MARKS = pathlib.Path(__file__).resolve().parents[3] / "data/people/head/soma.json"  # `soma_marks`' record

TAUBIN_ROUNDS = 10  # rounds of Taubin's smoothing on the head model's skin (its 4 mm facets: one to two facets wide)
TAUBIN_SHRINK = 0.5  # Taubin's lambda
TAUBIN_GROW = 0.53  # Taubin's nu (over lambda: the pass band stays under the facets' frequency)
WALL_NEAR = 0.01  # m: a skin face with the model's skin again this near outward from the head's middle is its inner wall
# The stiff-to-loose schedule (Amberg's: stiffness, landmark weight, normal weight, rounds; and the reach, m), tuned
# on a (#223 head33).
STEPS = ((1.0, 10.0, 1.0, 10, 0.04), (0.3, 5.0, 1.0, 10, 0.03), (0.1, 2.0, 1.0, 10, 0.015), (0.03, 1.0, 1.0, 10, 0.015))
# The refined head laid once more, near (its new points lie on its mid detail's chords: up to half a mm off a lip's or
# a nostril's curve); held as stiff as the third step (at 0.03 over 5 rounds, 111 s on a, the rims missed 4.0 mm and
# 717 faces fell under half their area; at 0.1 over 3, 58 s, 3.75 mm and 657, #223 head33).
FINE_STEPS = ((0.1, 2.0, 1.0, 3, 0.004),)
RIM_WEIGHT = 50  # each lid rim and mouth rim point counts this many times in the landmark term
POINT_WEIGHT = 10  # the nose's tip and the menton
JAW_WEIGHT = 1  # the jaw ring at its start (at 10 it pulled the skin under the chin over onto the chin's front)
HEAD_MIDDLE_BEHIND = 0.08  # m behind the eyes' middle: the head's middle, the outer wall's rays start there
HEAD_CORE_UNDER_EYES = 0.02  # m: the head moved whole by SOMA's Head joint alone lies over this under the eyes
FACE_REACH_M = 0.03  # m: a head-model skin face this near the fitted face in depth, over or under it, is the face's
FOOTPRINT_M = 0.001  # m: the grid the fitted face's footprint along its front is drawn on
NECK_REFERENCE_UNDER = 0.03  # m: the band's reference is SOMA's mean laid on the posed neck this far under its ring


def skin_piece(points, faces, skin):
    """The head model's `skin` faces as one mesh, its points welded across the glTF's UV seams (`body.welded`)."""
    joined = body.welded(points, faces)
    kept = joined[skin]
    used, inverse = np.unique(kept, return_inverse=True)
    first = np.zeros(joined.max() + 1, np.int64)
    first[joined.ravel()] = faces.ravel()
    return trimesh.Trimesh(points[first[used]], inverse.reshape(-1, 3), process=False)


def outer_wall(mesh, middle, near=WALL_NEAR):
    """The head model's outer wall: its faces whose ray out from the head's `middle` through their own middle meets
    the mesh again within `near` are its inner wall (the model is a thin two-walled sheet, 2 to 5 mm apart) and go;
    of the rest, the largest piece."""
    centres = mesh.triangles_center
    ways = centres - middle
    ways /= np.maximum(np.linalg.norm(ways, axis=1, keepdims=True), 1e-12)
    origins = centres + ways * 1e-4
    locations, rays, _ = mesh.ray.intersects_location(origins, ways, multiple_hits=False)
    inner = np.zeros(len(centres), bool)
    inner[rays[np.linalg.norm(locations - origins[rays], axis=1) < near]] = True
    kept = body.largest_piece(np.asarray(mesh.faces), ~inner)
    return region_mesh(np.asarray(mesh.vertices), np.asarray(mesh.faces)[kept], np.ones(len(mesh.vertices), bool))[0]


def outward(mesh, middle):
    """`mesh` wound one way over each of its pieces (trimesh's `fix_winding`), each piece turned so most of its area
    faces away from `middle` (the head's inside)."""
    mesh = mesh.copy()
    trimesh.repair.fix_winding(mesh)
    pieces = trimesh.graph.connected_components(mesh.face_adjacency, nodes=np.arange(len(mesh.faces)))
    away = np.einsum("ij,ij->i", mesh.face_normals, mesh.triangles_center - middle) * mesh.area_faces
    faces = mesh.faces.copy()
    for piece in pieces:
        if away[piece].sum() < 0:
            faces[piece] = faces[piece][:, ::-1]
    return trimesh.Trimesh(mesh.vertices, faces, process=False)


def smoothed(mesh, rounds=TAUBIN_ROUNDS):
    """`mesh` Taubin-smoothed `rounds` times (trimesh's `filter_taubin`): its facets go, its shape stays."""
    mesh = mesh.copy()
    trimesh.smoothing.filter_taubin(mesh, lamb=TAUBIN_SHRINK, nu=TAUBIN_GROW, iterations=rounds)
    return mesh


def skin_target(points, faces, skin, middle, rounds=TAUBIN_ROUNDS):
    """The registration's target: the head model's `skin` faces, welded, its outer wall alone, wound away from
    `middle` (the head's inside), smoothed."""
    return smoothed(outward(outer_wall(skin_piece(points, faces, skin), middle), middle), rounds)


def similarity_start(source, target):
    """The similarity (scale, rotation, translation) taking SOMA's landmark points `source` onto the head's `target`
    (head_swap's least squares; one scale, never an anisotropic affine)."""
    return head_swap.similarity(np.asarray(source, float), np.asarray(target, float))


def face_marks(points, eye_rims, mouth_rim, nose_tip, menton, face, balls, frame):
    """Each SOMA landmark's place on the face fitted to the photo (`face`: `body.face_laid`'s, laid on the body),
    SOMA's `points` already laid near it (the similarity start): each lid rim point on its eye's fitted lid margin at
    its turn round it (`body.margin_targets`), each mouth rim point on the fitted lips' seam at its own place across
    (`body.seam_pins`), the nose's tip and the menton on the fitted face's. (ids, places)."""
    across, up, _ = frame
    ids, places = [], []
    for ball in balls:
        loop = min(eye_rims, key=lambda found: np.linalg.norm(points[found].mean(0) - ball[0]))
        margin = min(face["margins"], key=lambda found: np.linalg.norm(found.mean(0) - ball[0]))
        flat = np.c_[(points[loop] - ball[0]) @ across, (points[loop] - ball[0]) @ up]
        margin_flat = np.c_[(margin - ball[0]) @ across, (margin - ball[0]) @ up]
        ids.append(loop)
        places.append(body.margin_targets(flat, margin, margin_flat))
    seam = face["seam"][np.argsort((face["seam"] - face["nose"]) @ across)]
    ids += [mouth_rim, [nose_tip], [menton]]
    places += [body.seam_pins(points[mouth_rim], face["nose"], (seam - face["nose"]) @ across, seam, frame),
               face["nose"][None], face["menton"][None]]
    return np.concatenate([np.asarray(found, np.int64) for found in ids]), np.concatenate(places)


def started(rest, head, marks, face, balls, frame):
    """SOMA's `head` region laid on the fitted face by similarities alone (`similarity_start`): first its eye rims'
    middles, nose tip and menton onto the fitted margins' middles, nose tip and menton, then every landmark
    (`face_marks`) onto its place from there. (points, landmark ids, their places)."""
    landmarks = marks["landmarks"]
    eye_rims = [np.asarray(loop) for loop in marks["eye_rims"]]
    mouth_rim = np.asarray(marks["mouth_rim"])
    soma_rims = [min(eye_rims, key=lambda loop: np.linalg.norm(rest[loop].mean(0) - ball[0])) for ball in balls]
    face_rims = [min(face["margins"], key=lambda loop: np.linalg.norm(loop.mean(0) - ball[0])) for ball in balls]
    source = np.r_[[rest[loop].mean(0) for loop in soma_rims], rest[[landmarks["nose_tip"], landmarks["menton"]]]]
    goal = np.r_[[loop.mean(0) for loop in face_rims], [face["nose"], face["menton"]]]
    moved = rest.copy()
    moved[head] = head_swap.moved(rest[head], *similarity_start(source, goal))
    for _ in range(2):
        ids, places = face_marks(moved, eye_rims, mouth_rim, landmarks["nose_tip"], landmarks["menton"], face, balls,
                                 frame)
        moved[head] = head_swap.moved(rest[head], *similarity_start(rest[ids], places))
    ids, places = face_marks(moved, eye_rims, mouth_rim, landmarks["nose_tip"], landmarks["menton"], face, balls,
                             frame)
    return moved, ids, places


def landmark_weights(ids, rims):
    """Each landmark's weight: RIM_WEIGHT on the lid and mouth rims (the first `rims` of `ids`), POINT_WEIGHT on the
    rest (the nose's tip, the menton)."""
    return np.r_[np.full(rims, RIM_WEIGHT), np.full(len(ids) - rims, POINT_WEIGHT)]


def region_laid(points, faces, region, target, ids, places, weights, steps=STEPS):
    """`points` with their `region` (its faces wholly in it) registered onto `target` (`registered`), each landmark
    `ids` (in the region) pulled to its `places` by its integer `weights`."""
    mesh, used = region_mesh(points, faces, region)
    local = np.full(len(points), -1)
    local[used] = np.arange(len(used))
    if (local[ids] < 0).any():
        raise SystemExit(f"{int((local[ids] < 0).sum())} landmarks lie outside the head region")
    laid = points.copy()
    laid[used] = registered(np.asarray(mesh.vertices), np.asarray(mesh.faces), target,
                            *repeated(local[ids], places, weights), steps=steps)
    return laid


def rim_points(faces, bag):
    """The `bag` points on a face not wholly in it: the bag's rims (a lid margin, the lips' seam)."""
    rim = np.zeros(len(bag), bool)
    edge = faces[bag[faces].any(1) & ~bag[faces].all(1)]
    rim[edge[bag[edge]]] = True
    return rim


def band_share(faces, head, band):
    """Each point's share of the head: 1 on the `head` region, 0 under the `band`, between them across the band the
    harmonic (graph Laplacian) fill of the two, so its fade follows SOMA's rings, never a height."""
    share = head.astype(float)
    free = np.flatnonzero(band)
    if not len(free):
        return share
    laplacian = body.graph_laplacian(faces, len(head)).tocsr()
    held = np.flatnonzero(~band)
    share[free] = splinalg.spsolve(laplacian[free][:, free].tocsc(), -(laplacian[free][:, held] @ share[held]))
    return np.clip(share, 0.0, 1.0)


def region_mesh(points, faces, kept):
    """The faces wholly on the `kept` points as their own mesh: (mesh, each of its points' id in `points`)."""
    chosen = faces[kept[faces].all(1)]
    used, inverse = np.unique(chosen, return_inverse=True)
    return trimesh.Trimesh(points[used], inverse.reshape(-1, 3), process=False), used


def repeated(ids, places, weights):
    """Landmark ids and places each repeated its integer weight times (Amberg's landmark term has one weight a
    step: a landmark counted k times pulls k times as hard)."""
    counts = np.asarray(weights, np.int64)
    return np.repeat(ids, counts), np.repeat(places, counts, axis=0)


def registered(points, faces, target, ids, places, steps=STEPS, method="amberg"):
    """SOMA's region (`points`, `faces`) moved onto `target` by non-rigid ICP, landmarks `ids` onto `places`:
    trimesh's `nricp_amberg` (each step's stiffness, landmark weight, normal weight, rounds) or, with `method`
    "sumner", `nricp_sumner` (each step's correspondence, identity, smoothness, landmark and normal weight), each
    step's last number its reach (m: a point further than that from the target is matched to nothing that round).
    Steps in a row with one reach are one call, each call from the last one's result (Sumner's first step of a call
    lays the landmarks alone). The registered points."""
    solve = trimesh.registration.nricp_amberg if method == "amberg" else trimesh.registration.nricp_sumner
    current = np.asarray(points, float).copy()
    for reach, group in itertools.groupby(steps, key=lambda step: step[-1]):
        source = trimesh.Trimesh(current, faces, process=False)
        current = np.asarray(solve(source, target.copy(), source_landmarks=np.asarray(ids, np.int64),
                                   target_positions=np.asarray(places, float),
                                   steps=[list(step[:-1]) for step in group],
                                   distance_threshold=reach / source.scale))  # trimesh scales into a unit box
    return current


def band_blended(rest, laid, faces, band):
    """The `band` points' move (laid less rest) filled bi-harmonically (the graph Laplacian squared, its move zero
    over the band) from every other point's move held as laid: smooth into the head region's move above and SOMA's
    unmoved neck under, with no height band. `rest` is `unsheared`'s reference: read off the posed rest, the fill kept
    its folded chin and laid it on as a line across the throat (#223 head34); filled by places instead, a neck's
    middle drew in by a fifth. The points."""
    laplacian = body.graph_laplacian(faces, len(rest)).tocsr()
    squared = (laplacian @ laplacian).tocsr()
    free = np.flatnonzero(band)
    held = np.flatnonzero(~band)
    move = np.asarray(laid, float) - rest
    solve = splinalg.factorized(squared[free][:, free].tocsc())
    right = -(squared[free][:, held] @ move[held])
    filled = move.copy()
    filled[free] = np.column_stack([solve(np.ascontiguousarray(right[:, axis])) for axis in range(3)])
    return rest + filled


def unsheared(rest, mean, faces, masks, record, under=HEAD_CORE_UNDER_EYES, neck=NECK_REFERENCE_UNDER):
    """SOMA's posed mid points (`rest`) laid again where the posing folded them: (the points, the band's reference).
    The reference is SOMA's `mean` carried by one similarity onto the posed neck within `neck` under its neck ring;
    the head region is the mean carried by one similarity onto the posed head (its points over `under` under the
    eyes, the bags left out), and the band between is filled from that reference (`band_blended`); the neck under the
    band stays as posed. The dressed skeleton's Head joint stands the head 4.6 cm further back over the neck than
    SOMA's mean (a's posed low body: the head's middle 19 mm in front of the neck's, the mean's 64.6), so blending the
    two joints' moves crushed the skin under the chin from 34 mm to 13 mm and turned 39 of its faces over: the
    registration kept the fold and the band carried it to the throat as a line and a double chin (#223 head34)."""
    eyes = mean[np.concatenate([np.asarray(loop) for loop in record["eye_rims"]])].mean(0)
    core = masks["head"] & ~masks["eye"] & ~masks["mouth"] & (mean[:, 1] > eyes[1] - under)
    ring = np.asarray(record["neck_ring"])
    below = masks["held"] & (mean[:, 1] > mean[ring, 1].min() - neck)
    laid = np.asarray(rest, float).copy()
    reference = head_swap.moved(mean, *head_swap.similarity(mean[below], laid[below]))
    laid[masks["head"]] = head_swap.moved(mean[masks["head"]], *head_swap.similarity(mean[core], laid[core]))
    return band_blended(reference, laid, faces, ~masks["head"] & ~masks["held"]), reference


def soma_record(path=MARKS):
    """`soma_marks`' record (data/people/head/soma.json)."""
    return json.loads(pathlib.Path(path).read_text())


def masks_of(record, bags):
    """SOMA's marks as masks on its mid points: {held (under the neck ring: never moved), head, band, beard, eye, mouth
    (the bags)}."""
    count = len(bags)
    masks = {}
    for name in ("head", "band", "beard"):
        masks[name] = np.zeros(count, bool)
        masks[name][record["masks"][name]] = True
    masks["held"] = ~masks.pop("band") & ~masks["head"]
    masks["eye"], masks["mouth"] = bags[:, 0].copy(), bags[:, 1].copy()
    return masks


def head_target(points, faces, skin, balls, frame):
    """`skin_target` of the laid head model's `skin` faces, its inside the head's middle HEAD_MIDDLE_BEHIND behind
    the eyes (`balls`)."""
    middle = (balls[0][0] + balls[1][0]) / 2.0 - frame[2] * HEAD_MIDDLE_BEHIND
    return skin_target(points, faces, skin, middle)


def footprint(flat, triangles, cell):
    """The fitted face seen along its front as a filled mask (its eye and mouth openings filled): (mask, the grid's
    corner, `cell`)."""
    corner = flat.min(0) - 2 * cell
    size = np.ceil((flat.max(0) + 2 * cell - corner) / cell).astype(int)
    picture = Image.new("L", tuple(size), 0)
    draw = ImageDraw.Draw(picture)
    for triangle in (flat[triangles] - corner) / cell:
        draw.polygon([tuple(point) for point in triangle], fill=1)
    return ndimage.binary_fill_holes(np.asarray(picture, bool)), corner


def face_target(target, face_points, face_triangles, frame, reach=FACE_REACH_M, cell=FOOTPRINT_M):
    """The registration's target with the face the photo's: the head model's skin `target` (`head_target`'s) less
    its faces lying over or under the fitted face (seen along the face's front inside its narrow face, its openings
    filled, on a grid of `cell`, and within `reach` of its points in depth), with the fitted narrow face
    (`face_points`, `face_triangles`, laid) in their place, wound out as the target is."""
    across, up, front = frame
    mask, corner = footprint(np.c_[face_points @ across, face_points @ up], face_triangles, cell)
    middles = np.asarray(target.triangles_center)
    columns, rows = np.floor((np.c_[middles @ across, middles @ up] - corner) / cell).astype(int).T
    inside = (columns >= 0) & (rows >= 0) & (columns < mask.shape[1]) & (rows < mask.shape[0])
    over = np.zeros(len(middles), bool)
    over[inside] = mask[rows[inside], columns[inside]]
    near = cKDTree(face_points).query(middles)[0] < reach
    kept = ~(over & near)
    fitted = trimesh.Trimesh(face_points, face_triangles, process=False)
    triangles = np.asarray(fitted.faces)
    if (fitted.face_normals @ front).sum() < 0:
        triangles = triangles[:, ::-1]
    count = len(target.vertices)
    return trimesh.Trimesh(np.r_[target.vertices, face_points], np.r_[np.asarray(target.faces)[kept], triangles + count],
                           process=False)


def region_of(faces, masks):
    """The points registered: the head region but the bags' insides (their rims, the lid margins and the lips' seam,
    are its landmarks)."""
    rims = rim_points(faces, masks["eye"]) | rim_points(faces, masks["mouth"])
    return masks["head"] & (~(masks["eye"] | masks["mouth"]) | rims)


def mid_laid(rest, faces, masks, record, target, face, balls, frame, reference):
    """SOMA's mid detail laid on the head: its head region `started` by similarities on the fitted `face`'s marks,
    registered onto the `target` (`face_target`'s: `region_laid`, the lid and mouth rims, nose tip and menton on their
    places, the jaw ring held at its start by JAW_WEIGHT) and its band filled (`band_blended` off the band's
    `reference`); `rest` and `reference` are `unsheared`'s. (points, landmark ids, places, weights)."""
    moved, ids, places = started(rest, masks["head"], record, face, balls, frame)
    jaw = np.asarray(record["jaw_ring"], np.int64)
    rims = sum(len(loop) for loop in record["eye_rims"]) + len(record["mouth_rim"])
    ids, places = np.r_[ids, jaw], np.r_[places, moved[jaw]]
    weights = np.r_[landmark_weights(ids[:-len(jaw)], rims), np.full(len(jaw), JAW_WEIGHT)]
    laid = region_laid(moved, faces, region_of(faces, masks), target, ids, places, weights)
    return band_blended(reference, laid, faces, ~masks["head"] & ~masks["held"]), ids, places, weights


def fine_laid(rest, points, faces, masks, target, ids, places, weights, balls, front, reference):
    """The refined head (`body.soma_head` of `mid_laid`'s) laid once more (FINE_STEPS), its band filled again, each bag
    carried by its rim (`body.rims_carried`), the eye bags laid on the balls (`body.bags_in_balls`) and the mouth bag
    drawn in (`body.mouth_drawn_in`)."""
    laid = region_laid(points, faces, region_of(faces, masks), target, ids, places, weights, FINE_STEPS)
    laid = band_blended(reference, laid, faces, ~masks["head"] & ~masks["held"])
    laid = body.rims_carried(rest, laid, faces, np.c_[masks["eye"], masks["mouth"]])
    laid = body.bags_in_balls(laid, masks["eye"] & ~rim_points(faces, masks["eye"]), balls)
    mouth_rim = rim_points(faces, masks["mouth"])
    return body.mouth_drawn_in(laid, masks["mouth"] & ~mouth_rim, np.flatnonzero(mouth_rim), front)


def neck_ratio(points, record, eyes_middle):
    """The neck's length (the menton over the jugular notch) over the face's (the eyes' middle over the menton): the
    photo's chin to its neckline over its eyes to chin (the stairwell woman's 0.63)."""
    landmarks = record["landmarks"]
    menton, notch = points[landmarks["menton"], 1], points[landmarks["jugular_notch"], 1]
    return float((menton - notch) / (eyes_middle[1] - menton))


def measures(rest, laid, faces, masks, target, ids, places, rims, unposed):
    """The head's checks (#223 head33's M1 to M6) on the refined mesh: turned faces against SOMA's `unposed` mean (the
    posed rest is folded under the chin, so against it a fold kept read as none and one undone as turned; #223
    head34) and each face's area over its own at `rest` (head and band skin), the lower face's normals off the target (the beard zone), the landmarks' misses (the first
    `rims` of `ids` the lid and mouth rims), the skin's distance off the target where it reaches it (within the last
    step's reach: the skull under the hair has no target) and the most any held point moved."""
    skin = ~(masks["eye"] | masks["mouth"])
    moved = (~masks["held"] & skin)[faces].all(1)
    ratios = area_ratios(rest, laid, faces)[moved]
    lower = faces[(masks["beard"] & skin)[faces].all(1)]
    degrees = normal_degrees(laid, lower, target)
    misses = mark_misses(laid, ids, places) * 1000.0
    _, off, _ = trimesh.proximity.closest_point(target, laid[(masks["head"] & skin)])
    reached = off < STEPS[-1][-1]
    return {"turned_faces": body.turned_over(unposed, laid, faces, moved),
            "area_p1_median_max": np.round(np.percentile(ratios, [1, 50, 100]), 3).tolist(),
            "faces_under_half": int((ratios < 0.5).sum()),
            "lower_face_normals_deg_p50_p90": np.round(np.percentile(degrees, [50, 90]), 1).tolist(),
            "rims_mm_p50_max": np.round(np.percentile(misses[:rims], [50, 100]), 2).tolist(),
            "nose_menton_mm": np.round(misses[rims:rims + 2], 2).tolist(),
            "off_target_mm_p50_p95": np.round(np.percentile(off[reached], [50, 95]) * 1000.0, 2).tolist(),
            "on_target_share": round(float(reached.mean()), 3),
            "held_moved_mm": round(float(np.linalg.norm(laid[masks["held"]] - rest[masks["held"]], axis=1).max())
                                   * 1000.0, 3)}


def turned_faces(rest, laid, faces):
    """How many faces the move turned over (`body.turned_over` over every face)."""
    return body.turned_over(rest, laid, faces, np.ones(len(faces), bool))


def area_ratios(rest, laid, faces):
    """Each face's area laid over its area at rest."""
    def areas(points):
        corners = points[faces]
        return np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
    return areas(laid) / np.maximum(areas(rest), 1e-20)


def normal_degrees(laid, faces, target):
    """Each laid face's normal against the target's at its middle's closest place, in degrees (either way round)."""
    middles = laid[faces].mean(1)
    _, _, triangles = trimesh.proximity.closest_point(target, middles)
    own = np.cross(laid[faces[:, 1]] - laid[faces[:, 0]], laid[faces[:, 2]] - laid[faces[:, 0]])
    own /= np.maximum(np.linalg.norm(own, axis=1, keepdims=True), 1e-20)
    return np.degrees(np.arccos(np.clip(np.einsum("ij,ij->i", own, target.face_normals[triangles]), -1.0, 1.0)))


def mark_misses(laid, ids, places):
    """Each landmark's distance from its place (m)."""
    return np.linalg.norm(laid[ids] - places, axis=1)
