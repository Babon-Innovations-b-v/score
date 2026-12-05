"""SOMA's head registered onto the head model's skin (#223 head foundation; replaces body.py's closest-place pull).

The head model (head.glb, laid on the body) is a TRELLIS.2 marching-cubes sheet, its triangles wound either way, its
hair, beard and cloth on the same surface as its skin. SOMA's head region (over its jaw ring, `soma_marks`) is moved
onto it by one landmark-guided non-rigid ICP (Amberg, Romdhani and Vetter 2007: a smooth field of per-point affine
moves, stiff to loose, trimesh's `nricp_amberg`), never by closest-place projection:
- the target is the head model's skin faces only (never its hair, beard, cloth or the hair step's scalp patch: under
  them SOMA's own skull and jaw are carried by the stiffness and the skull's landmarks), welded across the glTF's UV
  seams, wound outward and Taubin-smoothed (`skin_target`), so its ~4 mm facets are no target;
- the landmarks are SOMA's lid rims on the head's lid openings, its mouth rim on the head's lip seam, the nose's tip and
  the menton (`head_marks`, from body.py's readers), the jaw ring held where the similarity start put it
  (`similarity_start`);
- the band between SOMA's jaw ring and neck ring is then filled by one bi-harmonic solve of the move (`band_blended`):
  the head region's move above, none under the neck ring, smooth across both, no height bands.
Its measures (`turned_faces`, `area_ratios`, `normal_degrees`, `mark_misses`) are the design's M1 to M4.
"""
import itertools

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import linalg as splinalg

from tools.characters.generated import body, head_swap

TAUBIN_ROUNDS = 10  # rounds of Taubin's smoothing on the head model's skin (its 4 mm facets: one to two facets wide)
TAUBIN_SHRINK = 0.5  # Taubin's lambda
TAUBIN_GROW = 0.53  # Taubin's nu (over lambda: the pass band stays under the facets' frequency)
WALL_NEAR = 0.01  # m: a skin face with the model's skin again this near outward from the head's middle is its inner wall
# The stiff-to-loose schedule (Amberg's: stiffness, landmark weight, normal weight, rounds; and the reach, m), tuned
# on a (#223 head33).
STEPS = ((1.0, 10.0, 1.0, 10, 0.04), (0.3, 5.0, 1.0, 10, 0.03), (0.1, 2.0, 1.0, 10, 0.015), (0.03, 1.0, 1.0, 10, 0.015))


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


def head_marks(points, faces, eye_rims, mouth_rim, nose_tip, menton, head_mesh, eye_mesh, balls, frame):
    """Each SOMA landmark's place on the head model, SOMA's `points` already laid near it (the similarity start): each
    lid rim point on its lid opening's rim at its turn round it (`body.lid_openings`, `body.margin_targets`), each
    mouth rim point on the head's lip seam at its own place across (`body.lip_seam`, `body.seam_pins`), the nose's
    tip on the head's (`body.nose_tip`) and the menton on the head's (`body.menton_point`). (ids, places)."""
    across, up, _ = frame
    openings = body.lid_openings(head_mesh, eye_mesh, [ball[0] for ball in balls], frame)
    ids, places = [], []
    for ball, (ring_points, ring_flat) in zip(balls, openings):
        loop = min(eye_rims, key=lambda found: np.linalg.norm(points[found].mean(0) - ball[0]))
        flat = np.c_[(points[loop] - ball[0]) @ across, (points[loop] - ball[0]) @ up]
        ids.append(loop)
        places.append(body.margin_targets(flat, ring_points, ring_flat))
    eyes_middle = (balls[0][0] + balls[1][0]) / 2.0
    head_nose = body.nose_tip(np.asarray(head_mesh.vertices), eyes_middle, frame)
    half_width = float(np.abs((points[mouth_rim] - head_nose) @ across).max()) + body.SEAM_PAST_M
    columns, seams = body.lip_seam(head_mesh, head_nose, body.mouth_middle(points[mouth_rim], frame), half_width,
                                   frame)
    ids += [mouth_rim, [nose_tip], [menton]]
    places += [body.seam_pins(points[mouth_rim], head_nose, columns, seams, frame), head_nose[None],
               body.menton_point(np.asarray(head_mesh.vertices), eyes_middle, frame)[None]]
    return np.concatenate([np.asarray(found, np.int64) for found in ids]), np.concatenate(places)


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
    unmoved neck under, with no height band. The points."""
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
