"""SOMA's head registered onto the head model's skin (#223 head foundation; replaces body.py's closest-place pull).

The head model (head.glb, laid on the body) is a TRELLIS.2 marching-cubes sheet, its triangles wound either way, its
hair, beard and cloth on the same surface as its skin. SOMA's head region (over its jaw ring, `soma_marks`) is moved
onto it by one landmark-guided non-rigid ICP (Amberg, Romdhani and Vetter 2007: a smooth field of per-point affine
moves, stiff to loose, trimesh's `nricp_amberg`), never by closest-place projection:
- the target is the head model's skin faces only (never its hair, beard, cloth or the hair step's scalp patch: under
  them SOMA's own skull and jaw are carried by the stiffness and the skull's landmarks), welded across the glTF's UV
  seams, wound outward and Taubin-smoothed (`skin_target`), so its ~4 mm facets are no target; the face too is the
  head model's own (#223 face68, 2026-12-06: the ICT-FaceKit face fitted to the photo that stood in for it from face45
  read as a younger, doll-like person, its chin a V, the owner's "old face was better");
- the landmarks are the head model's own (`face_marks` on `body.head_marks`): SOMA's lid rims on its lid openings'
  margins, its mouth rim on its lips' seam, the nose's tip and the menton on its, the jaw ring held on the skin under
  the chin (`neck.jaw_places`); in the fine registration SOMA's two nostrils moved whole onto its nostrils
  (`nostril_marks`) and the skin round the nose's tip moved whole with it onto its mark (`tip_marks`);
- SOMA's posed head is first laid again from its mean (`unsheared`: the posing crushed and folded the skin under the
  chin), and the join between the head region and SOMA's posed neck under the neck ring is laid by `neck.joined`
  (the band and the head's skin just over the jaw ring, one smooth move off SOMA's mean laid on the neck);
- the registration is run to its end (FINE_STEPS' loose last step), then, as a28 did last, the face's skin is pulled
  onto the head model's own skin, unsmoothed (`pulled_on`: each point's closest place by a smooth move, the rims on
  their places exactly, the pull's share falling off across the band to none under the neck ring, the faces it turned
  relaxed with the lips held, `untangled`), but the jaw's underside (`jaw_underside`), which the close-up never saw
  and where TRELLIS.2's skin is its guess pressed by its collar: it is pulled onto the smoothed target. #223 face68,
  2026-12-06, the coordinator's bisect on a: stopped at the stiff step, the face stood 1.5 mm off the head model at the
  median and her ArcFace likeness to her photo was 0.26 against a28's 0.46; one loose step more, 0.7 mm and 0.42.
Its measures (`turned_faces`, `area_ratios`, `normal_degrees`, `mark_misses`) are the design's M1 to M4.
"""
import itertools
import json
import pathlib

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import linalg as splinalg

from tools.characters.generated import body, head_swap, neck as neck_join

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
# The loose last step (stiffness 0.01 over 5 rounds) lays the face on the head model as a28's pull did: without it a's
# face stood 1.48 mm off at the median, with it 0.70, and her ArcFace likeness rose from 0.26 to 0.42 (#223 face68).
FINE_STEPS = ((0.1, 2.0, 1.0, 3, 0.004), (0.01, 2.0, 1.0, 5, 0.004))
# The pull onto the head model's own skin (`pulled_on`, a28's last step): each round a smooth move (the mesh's graph
# Laplacian) reaching each matched point's closest place by the round's weight, never harder than the last (laid
# exactly, the lids' corners, the nostrils and the lips' corners folded, 2026-11-30)
PULL_WEIGHTS = (0.02, 0.2, 2.0)
PULL_REACH = 0.01  # m: a face skin point is pulled to its closest place on the head model's skin within this (the
# registration's last reach is 4 mm; under the hair there is no skin to pull to, and the point is carried)
PULL_AGREE = 0.3  # where its normal and the head's face there agree this much (either way round)
PIN_PULL = 10.0  # the rims', nose tip's and menton's pull to their places, over the skin's to the head (at the skin's
# own a's openings came out 15 mm tall against the head's 12, 2026-12-01; the nose tip left to the skin's pull slid onto
# the nose's sides, c's tip a flat stretched cap 12.5 mm off, #223)
PIN_WEIGHT = 1e5  # the points the pull never reaches (under the neck ring) stay where they are
UNTANGLE_ROUNDS = 60  # rounds the pull's turned faces are relaxed over (the hollows' rims crossed the skin round them)
RIM_WEIGHT = 50  # each lid rim and mouth rim point counts this many times in the landmark term
POINT_WEIGHT = 10  # the nose's tip and the menton
TIP_REACH = 0.006  # m: SOMA's points this near its nose's tip at rest are moved whole with it onto its mark in the fine
# registration (#223 cnose: the tip alone on its mark, held 10 times harder, stood as a needle 10 mm out of c's nose,
# none of its points within 5 mm, and the nose's front read her model's unseen paint beside it, copper; at 4 mm the tip
# stood 0.6 mm over the ring round it, at 6 mm 0.7, and every front point read a place her photo saw)
NOSTRIL_REACH = 0.04  # m: SOMA's nostrils are looked for this near its nose's tip, the head model's this near its mark
NOSTRIL_DEPTH = 0.012  # m: a SOMA point whose ray out along its normal meets SOMA again this near is in a nostril
MODEL_NOSTRIL_DEPTH = 0.015  # m: a head model skin face whose ray out meets its skin again this near is a nostril's
NOSTRIL_WEIGHT = 10  # each nostril point's landmark weight in the fine registration (3 laid c's nose as well)
NOSE_MENTON_MISS_MM = 3.0  # mm: the refined head's nose tip or menton further off its place fails the body step (a's
# 1.9 and 1.4, b's 0.7 and 3.31 before the pull held them; c's 12.5 and 11.83 was the nose's tip a flat cap, #223)
JAW_WEIGHT = 1  # the jaw ring at its place (`neck.jaw_places`) (at 10 it pulled the skin under the chin over onto the chin's front)
HEAD_MIDDLE_BEHIND = 0.08  # m behind the eyes' middle: the head's middle, the outer wall's rays start there
HEAD_CORE_UNDER_EYES = 0.02  # m: the head moved whole by SOMA's Head joint alone lies over this under the eyes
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
    """Each SOMA landmark's place on the head model's face (`face`: `body.head_marks`', laid on the body), SOMA's
    `points` already laid near it (the similarity start): each lid rim point on its eye's lid margin at its turn round
    it (`body.margin_targets`), each mouth rim point on the lips' seam at its share across the rim's span
    (`body.seam_pins`), the nose's tip and the menton on the face's. (ids, places)."""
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
    """SOMA's `head` region laid on the head model's face by similarities alone (`similarity_start`): first its eye
    rims' middles, nose tip and menton onto the margins' middles, nose tip and menton, then every landmark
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


def unsheared(rest, mean, faces, masks, record, under=HEAD_CORE_UNDER_EYES, neck=NECK_REFERENCE_UNDER):
    """SOMA's posed mid points (`rest`) laid again where the posing folded them: (the points, the band's reference).
    The reference is SOMA's `mean` carried by one similarity onto the posed neck within `neck` under its neck ring;
    the head region is the mean carried by one similarity onto the posed head (its points over `under` under the
    eyes, the bags left out), and the band between is laid from that reference (`neck.joined` over the band alone: the
    head's and the neck's moves are each one similarity, there is no registration's turn to ease); the neck under the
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
    return neck_join.joined(reference, laid, faces, masks, reach=0.0), reference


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


def head_target(points, faces, skin, balls, frame, rounds=TAUBIN_ROUNDS):
    """`skin_target` of the laid head model's `skin` faces, its inside the head's middle HEAD_MIDDLE_BEHIND behind
    the eyes (`balls`), smoothed `rounds` times (none: the head model's own skin, `pulled_on`'s)."""
    middle = (balls[0][0] + balls[1][0]) / 2.0 - frame[2] * HEAD_MIDDLE_BEHIND
    return skin_target(points, faces, skin, middle, rounds)


def region_of(faces, masks):
    """The points registered: the head region but the bags' insides (their rims, the lid margins and the lips' seam,
    are its landmarks)."""
    rims = rim_points(faces, masks["eye"]) | rim_points(faces, masks["mouth"])
    return masks["head"] & (~(masks["eye"] | masks["mouth"]) | rims)


def mid_laid(rest, faces, masks, record, target, face, balls, frame, reference):
    """SOMA's mid detail laid on the head: its head region `started` by similarities on the `face`'s marks
    (`body.head_marks`), registered onto the `target` (`head_target`'s: `region_laid`, the lid and mouth rims, nose tip and menton on their
    places, the jaw ring held by JAW_WEIGHT at its start or on the skin under the chin: `neck.jaw_places`) and its join laid (`neck.joined` off the band's
    `reference`); `rest` and `reference` are `unsheared`'s. (points, landmark ids, places, weights)."""
    moved, ids, places = started(rest, masks["head"], record, face, balls, frame)
    jaw = np.asarray(record["jaw_ring"], np.int64)
    rims = sum(len(loop) for loop in record["eye_rims"]) + len(record["mouth_rim"])
    ids, places = np.r_[ids, jaw], np.r_[places, neck_join.jaw_places(moved[jaw], target, frame[1])]
    weights = np.r_[landmark_weights(ids[:-len(jaw)], rims), np.full(len(jaw), JAW_WEIGHT)]
    laid = region_laid(moved, faces, region_of(faces, masks), target, ids, places, weights)
    return neck_join.joined(reference, laid, faces, masks), ids, places, weights


def fine_laid(rest, points, faces, masks, target, skin, ids, places, weights, balls, frame, reference):
    """The refined head (`body.soma_head` of `mid_laid`'s) laid once more (FINE_STEPS, to the loose end), its join
    laid again (`neck.joined`), its face pulled onto the head model's own `skin` (`pulled_on`: the lid and mouth rims,
    the nose's tip and the menton, `pull_pins`, exactly on their `places`), each bag carried by its rim
    (`body.rims_carried`), the eye bags laid on the balls (`body.bags_in_balls`) and the mouth bag drawn in
    (`body.mouth_drawn_in`)."""
    nostril_ids, nostril_places = nostril_marks(rest, points, faces, skin, ids, places, weights, frame[0])
    tip_ids, tip_places = tip_marks(rest, points, ids, places, weights)
    laid = region_laid(points, faces, region_of(faces, masks), target, np.r_[ids, nostril_ids, tip_ids],
                       np.r_[places, nostril_places, tip_places],
                       np.r_[weights, np.full(len(nostril_ids) + len(tip_ids), NOSTRIL_WEIGHT)], FINE_STEPS)
    laid = neck_join.joined(reference, laid, faces, masks)
    pinned, pins = pull_pins(ids, places, weights)
    laid = pulled_on(laid, faces, masks, skin, pinned, pins, rim_points(faces, masks["mouth"]),
                     jaw_underside(laid, faces, (balls[0][0], balls[1][0]), frame[1]), target)
    laid = body.rims_carried(rest, laid, faces, np.c_[masks["eye"], masks["mouth"]])
    laid = body.bags_in_balls(laid, masks["eye"] & ~rim_points(faces, masks["eye"]), balls)
    mouth_rim = rim_points(faces, masks["mouth"])
    return body.mouth_drawn_in(laid, masks["mouth"] & ~mouth_rim, np.flatnonzero(mouth_rim), frame[2])


def tip_marks(rest, points, ids, places, weights, reach=TIP_REACH):
    """The skin round the nose's tip (the first POINT_WEIGHT landmark, `face_marks`' order: the nose's tip, then the
    menton) as landmarks: SOMA's points within `reach` of it on its `rest`, the tip left out, moved whole in `points` by
    the tip's way onto its place, so the tip is laid on its mark with its neighbourhood round it. (ids, places)."""
    first = np.flatnonzero(np.asarray(weights) == POINT_WEIGHT)[0]
    tip, mark = int(np.asarray(ids)[first]), np.asarray(places)[first]
    near = np.flatnonzero(np.linalg.norm(rest - rest[tip], axis=1) < reach)
    near = near[near != tip]
    return near, points[near] + (mark - points[tip])


def nostril_marks(rest, points, faces, skin, ids, places, weights, across):
    """SOMA's nostrils as landmarks on the head model's own (#223 cnose, c's nose a dark heart: her model's nostrils
    lie 12 to 14 mm under SOMA's laid ones, so the registration left SOMA's nose small inside hers and the pull,
    pinning the tip on her mark, stretched SOMA's nose's underside from its nostrils down to the tip across her
    nose's front): each of SOMA's two nostrils (`soma_nostrils` on its `rest`) moved whole by its side's head model
    nostril's middle (`model_nostrils` on the own `skin`) less its own middle in `points`. A side either lacks has no
    marks. (ids, places)."""
    tip = np.asarray(ids)[np.flatnonzero(np.asarray(weights) == POINT_WEIGHT)[0]]
    mark = np.asarray(places)[np.flatnonzero(np.asarray(weights) == POINT_WEIGHT)[0]]
    middles = model_nostrils(skin, mark, across)
    found_ids, found_places = [np.zeros(0, np.int64)], [np.zeros((0, 3))]
    for tube in soma_nostrils(rest, faces, tip):
        side = np.sign((points[tube].mean(0) - mark) @ across)
        if side in middles:
            found_ids.append(tube)
            found_places.append(points[tube] + (middles[side] - points[tube].mean(0)))
    return np.concatenate(found_ids), np.concatenate(found_places)


def soma_nostrils(points, faces, tip, reach=NOSTRIL_REACH, depth=NOSTRIL_DEPTH):
    """SOMA's two nostrils: the points within `reach` of its nose's `tip` whose ray out along their normal meets its
    own surface again within `depth` (inside a nostril), the two largest pieces of the faces wholly on them. [ids]."""
    normals = body.vertex_normals(points, faces)
    near = np.flatnonzero(np.linalg.norm(points - points[tip], axis=1) < reach)
    origins = points[near] + normals[near] * 2e-4
    hits, rays, _ = trimesh.Trimesh(points, faces, process=False).ray.intersects_location(
        origins, normals[near], multiple_hits=False)
    inside = np.zeros(len(points), bool)
    inside[near[rays[np.linalg.norm(hits - origins[rays], axis=1) < depth]]] = True
    tubes = np.flatnonzero(inside[faces].all(1))
    pieces = trimesh.graph.connected_components(trimesh.graph.face_adjacency(faces[tubes]),
                                                nodes=np.arange(len(tubes)))
    return [np.unique(faces[tubes[piece]]) for piece in sorted(pieces, key=len)[-2:]]


def model_nostrils(skin, mark, across, reach=NOSTRIL_REACH, depth=MODEL_NOSTRIL_DEPTH):
    """The head model's nostrils on its own `skin` (wound outward): its faces within `reach` of the nose's `mark`
    whose ray out along their normal meets the skin again within `depth`, each side of the mark (along `across`) by
    its area-weighted middle. {side (-1.0 or 1.0): middle}."""
    centres = skin.triangles_center
    origins = centres + skin.face_normals * 1e-4
    hits, rays, _ = skin.ray.intersects_location(origins, skin.face_normals, multiple_hits=False)
    inside = np.zeros(len(centres), bool)
    inside[rays[np.linalg.norm(hits - origins[rays], axis=1) < depth]] = True
    inside &= np.linalg.norm(centres - mark, axis=1) < reach
    sides = np.sign((centres - mark) @ across)
    middles = {}
    for side in (-1.0, 1.0):
        chosen = inside & (sides == side)
        if chosen.any():
            middles[side] = (centres[chosen] * skin.area_faces[chosen, None]).sum(0) / skin.area_faces[chosen].sum()
    return middles


def pull_pins(ids, places, weights):
    """The landmarks the last pull holds on their places: the lid and mouth rims (RIM_WEIGHT) and the nose's tip and
    the menton (POINT_WEIGHT), never the jaw ring. (ids, places)."""
    held = np.isin(np.asarray(weights), (RIM_WEIGHT, POINT_WEIGHT))
    return np.asarray(ids)[held], np.asarray(places)[held]


def nose_menton_checked(record):
    """The body step's check of the head's `measures`: SystemExit when the nose's tip or the menton lies over
    NOSE_MENTON_MISS_MM off its place."""
    nose, menton = record["nose_menton_mm"]
    if max(nose, menton) > NOSE_MENTON_MISS_MM:
        raise SystemExit(f"the head's nose tip lies {nose} mm and its menton {menton} mm off their places, over "
                         f"{NOSE_MENTON_MISS_MM} mm")


def menton_smoothed(target, menton):
    """The `menton`'s place on the smoothed skin (`target`, `head_target`'s): its closest place there. The jaw's
    underside is pulled onto that skin (`jaw_underside`), and the menton, the one point pinned on it, found in the
    crease where c's chin meets her model's collar, stood 7.8 mm off the skin round it (a pit in her chin) and, the
    skin round it on the smoothed target, hung 6.9 mm under it (#223, 2026-12-16)."""
    surface = body.Surface(np.asarray(target.vertices, float), np.asarray(target.faces))
    return surface.closest(np.asarray(menton, float)[None])[0][0]


def jaw_underside(points, faces, eyes, up):
    """How much each point is the jaw's underside: under the mouth (`body.under_mouth` of the `eyes`) and facing down
    (its normal on -`up`), eased in from level to neck.JAW_UNDER down. The close-up never saw it, and the head
    model's skin there is TRELLIS.2's guess pressed by its collar: pulled onto it, c's chin's underside took its folds
    (#223, 2026-12-16); left where the registration laid it, it stood 3 to 8 mm off the head model (p50, p90) and
    the menton, pinned on its place, hung under it."""
    facing = body.vertex_normals(points, faces) @ np.asarray(up, float)
    return body.under_mouth(points, eyes) * body.smoothstep(-facing / neck_join.JAW_UNDER)


def pulled_on(points, faces, masks, skin, rims, pins, lips, jaw=None, smooth=None):
    """The face's skin pulled onto the head model's own `skin` (a28's last step): `pulled` toward each head-region
    skin point's closest place there (`on_surface`), the `rims` (point ids) toward their `pins` PIN_PULL as hard, the
    move eased by the head's share (`neck.share`: whole over the jaw ring, falling off across the band, none under
    the neck ring, held there); the rims then laid exactly on their pins and the faces the pull turned relaxed
    (`untangled`), the `lips` (the mouth rim) held. By each point's `jaw` share (`jaw_underside`) the place it is
    pulled to is on the `smooth` skin (the registration's target, `head_target`) instead (`either_surface`)."""
    share = neck_join.share(points, faces, masks)
    matchable = masks["head"] & ~(masks["eye"] | masks["mouth"])
    matched_of = on_surface(skin, matchable, faces)
    if jaw is not None:
        matched_of = either_surface(matched_of, on_surface(smooth, matchable, faces), jaw)
    whole = pulled(points, faces, share <= 0.0, pinned_to(matched_of, rims, pins))
    laid = points + share[:, None] * (whole - points)
    laid[rims] = pins
    movable = (share > 0.0) & ~lips
    movable[rims] = False
    return untangled(points, laid, faces, movable)


def either_surface(first, second, share):
    """`pulled`'s matcher of two (`on_surface`'s): each point's place the `share`-weighted mean of the places each
    matches it to (the `first` by 1 - `share`, the `second` by `share`), matched as hard as both together."""
    share = np.asarray(share, float)

    def matched_of(current):
        first_places, first_matched = first(current)
        second_places, second_matched = second(current)
        first_weight = np.asarray(first_matched, float) * (1.0 - share)
        second_weight = np.asarray(second_matched, float) * share
        total = first_weight + second_weight
        places = (first_places * first_weight[:, None] + second_places * second_weight[:, None]) \
            / np.maximum(total, 1e-12)[:, None]
        return places, total
    return matched_of


def pulled(points, faces, fixed, matched_of, weights=PULL_WEIGHTS):
    """The points moved toward their targets by rounds of a smooth move: each round the move that is smooth over the
    mesh (its graph Laplacian) and reaches each matched point's target (`matched_of(points)`: targets and how hard
    each is matched) by the round's weight, the `fixed` points held where they are."""
    laplacian = body.graph_laplacian(faces, len(points))
    current = np.asarray(points, float).copy()
    for weight in weights:
        targets, matched = matched_of(current)
        strength = weight * np.asarray(matched, float)
        goal = np.where(strength[:, None] > 0, targets - current, 0.0)
        strength[fixed], goal[fixed] = PIN_WEIGHT, 0.0
        solve = splinalg.factorized((laplacian + sparse.diags(strength)).tocsc())
        current = current + np.column_stack([solve(strength * goal[:, axis]) for axis in range(3)])
    return current


def on_surface(mesh, matchable, faces, reach=PULL_REACH, agree=PULL_AGREE):
    """`pulled`'s matcher: each `matchable` point's closest place on `mesh`, matched within `reach` where the point's
    normal and the mesh's face there agree (either way round: the head's faces are wound either way)."""
    surface = body.Surface(np.asarray(mesh.vertices, float), np.asarray(mesh.faces))

    def matched_of(current):
        places, triangles, _, distance = surface.closest(current)
        normals = body.vertex_normals(current, faces)
        agreeing = np.abs(np.einsum("ij,ij->i", normals, surface.normals[triangles])) > agree
        return places, matchable & (distance < reach) & agreeing
    return matched_of


def pinned_to(matched_of, kept, pins, pull=PIN_PULL):
    """`pulled`'s matcher with the `kept` points matched to their `pins` `pull` times as hard, every other point as
    `matched_of` says (the rims are bag points, never skin: the pull matched none of them and they rode the lids'
    skin, a's openings 20 mm tall against the head's 12, 2026-12-01)."""
    def matched(current):
        targets, matching = matched_of(current)
        targets, matching = targets.copy(), np.asarray(matching, float).copy()
        targets[kept], matching[kept] = pins, pull
        return targets, matching
    return matched


def untangled(before, after, faces, movable, rounds=UNTANGLE_ROUNDS):
    """The pulled surface with its turned faces relaxed: each round the `movable` corners of every face turned over
    (against its own normal before the pull) and their neighbours moved halfway to their neighbours' middle, until
    none is turned or the rounds run out (laid on the head, the hollows' rims crossed the skin round them,
    2026-11-30)."""
    average = body.neighbours(faces, len(after))
    adjacency = (average > 0).astype(float)
    current = np.asarray(after, float).copy()

    def normals(of):
        return np.cross(of[faces[:, 1]] - of[faces[:, 0]], of[faces[:, 2]] - of[faces[:, 0]])
    start = normals(before)
    for _ in range(rounds):
        over = np.einsum("ij,ij->i", start, normals(current)) < 0
        if not over.any():
            break
        corners = np.zeros(len(current))
        corners[faces[over].ravel()] = 1.0
        moving = ((adjacency @ corners + corners) > 0) & movable
        current[moving] += 0.5 * (average @ current - current)[moving]
    return current


def neck_ratio(points, record, eyes_middle):
    """The neck's length (the menton over the jugular notch) over the face's (the eyes' middle over the menton): the
    photo's chin to its neckline over its eyes to chin (the stairwell woman's 0.63)."""
    landmarks = record["landmarks"]
    menton, notch = points[landmarks["menton"], 1], points[landmarks["jugular_notch"], 1]
    return float((menton - notch) / (eyes_middle[1] - menton))


def measures(rest, laid, faces, masks, target, skin, ids, places, rims, unposed):
    """The head's checks (#223 head33's M1 to M6) on the refined mesh: turned faces against SOMA's `unposed` mean (the
    posed rest is folded under the chin, so against it a fold kept read as none and one undone as turned; #223
    head34) and each face's area over its own at `rest` (head and band skin), the lower face's normals off the target (the beard zone), the landmarks' misses (the first
    `rims` of `ids` the lid and mouth rims), the skin's distance off the target where it reaches it (within the last
    step's reach: the skull under the hair has no target) and off the head model's own `skin` where it reaches it
    (within PULL_REACH), and the most any held point moved."""
    skin_points = ~(masks["eye"] | masks["mouth"])
    moved = (~masks["held"] & skin_points)[faces].all(1)
    ratios = area_ratios(rest, laid, faces)[moved]
    lower = faces[(masks["beard"] & skin_points)[faces].all(1)]
    degrees = normal_degrees(laid, lower, target)
    misses = mark_misses(laid, ids, places) * 1000.0
    _, off, _ = trimesh.proximity.closest_point(target, laid[(masks["head"] & skin_points)])
    reached = off < STEPS[-1][-1]
    _, own, _ = trimesh.proximity.closest_point(skin, laid[(masks["head"] & skin_points)])
    near = own < PULL_REACH
    return {"turned_faces": body.turned_over(unposed, laid, faces, moved),
            "area_p1_median_max": np.round(np.percentile(ratios, [1, 50, 100]), 3).tolist(),
            "faces_under_half": int((ratios < 0.5).sum()),
            "lower_face_normals_deg_p50_p90": np.round(np.percentile(degrees, [50, 90]), 1).tolist(),
            "rims_mm_p50_max": np.round(np.percentile(misses[:rims], [50, 100]), 2).tolist(),
            "nose_menton_mm": np.round(misses[rims:rims + 2], 2).tolist(),
            "off_target_mm_p50_p95": np.round(np.percentile(off[reached], [50, 95]) * 1000.0, 2).tolist(),
            "on_target_share": round(float(reached.mean()), 3),
            "off_head_mm_p50_p95": np.round(np.percentile(own[near], [50, 95]) * 1000.0, 2).tolist(),
            "on_head_share": round(float(near.mean()), 3),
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
