"""The garment fit at rest (#223 step 8, the design at foundation/gf/motor_fit_design.txt): every sheet a person wears
fitted in one Levenberg-Marquardt solve onto its own model's outer wall, off the body and in its layer order, never
adding a crossing. Pieces of MOTOR's solver (github.com/Babon-Innovations-b-v/motor at e297b04, MIT License,
Copyright (c) 2026 Babon Innovations B.V.): its point-to-surface offset with the projector off the closest feature
as its Jacobian (`_surface`), and its accept-or-refuse loop with Marquardt's damping (`solved`: trial/__init__.py's
`solve`, trial/_spline.py's `Banded.step` damping rule). The linear solve is Warp's own on a card (warp.sparse's
3 x 3 blocks, warp.optim.linear.cg with a block-Jacobi preconditioner) and scipy's sparse factorization on the
processor (each Warp launch there runs alone), never MOTOR's small dense Cholesky.

The unknowns are the sheets' points x, one joint solve; the rest X is the sheets as given (the run's rest), and the
solve starts at X, or at a sheet's optional `start` (its sheet born apart from the others, generated/worn.py
`born_apart`: a start that crosses stays crossed, so a crossed sheet is fitted from one that does not). Residuals, each a sum of squares with its weight set once in physical units (never tuned to a
gate):
- data: each point's offset off its own model's outer wall times that offset's projector (it slides along the
  surface), Cauchy-weighted at DATA_SCALE_M so a wrong model (fused underarm webbing) lets go, and only where the
  wall's normal agrees with the sheet's (`outer_wall` keeps the outer wall and winds it outward) and the caller
  trusts the wall (a sheet's optional `data`: an inner garment's hidden wall lying through the garment over it is
  none of its shape, generated/worn.py `wall_trusted`);
- shape: as rigid as possible against X over each point's neighbours, cotangent weights, each point's turn fitted
  every round (the local step) and held through the step;
- body: max(0, CLEAR_M + thickness / 2 - signed distance off the skin), the sign from the winding number, BARRIER
  times the data's weight;
- layers: for each pair (inner, outer), an outer point near the inner sheet stays RUN_GAP_M plus both half
  thicknesses out along the inner face's outward normal (a point the inner sheet marks `over`, a hood lying over the
  jacket, the other side), both sheets moving (the inner face's corners carry the row by their shares), never against
  a face touching a rim;
- self: a point of a sheet stays its thickness plus SELF_EXTRA_M off any face of its own sheet outside its two rings.
A step is kept only when it lowers the whole cost and adds no crossing (edges through faces of any sheet, counted on
Warp every CHECK_MOVE_M along the step), so a sheet that starts with none ends with none. A sheet born crossed is fitted all the same; the record says
how many crossings it starts and ends with, and `refused` when any remain: such a fault is the sheet's build's.

    fitted(sheets, body, pairs, device) -> (points per sheet, record)
    outer_wall(points, faces, skin, skin_faces, device) -> the outer wall's faces, wound outward
    python -m tools.characters.garments.inside.fitting <inputs.npz> <out.npz> <name> ... [--device cpu]
        (Newton's Python: warp 1.18; the inputs as `__main__` reads them, innermost first)
"""
import time

import numpy as np
import warp
import warp.optim.linear
import warp.sparse
from scipy.sparse import bsr_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree

from tools.characters.garments.inside.fitting import _surface

CLEAR_M = 0.004  # the cloth's least room off the skin (generated/worn.py CLEAR_M)
RUN_GAP_M = 0.004  # a garment's least room off the one under it (generated/worn.py RUN_GAP_M)
SELF_EXTRA_M = 0.001  # a sheet's own faces kept its thickness plus this apart (the design's r)
DATA_SCALE_M = 0.005  # the data term's Cauchy scale: a point this far off the wall weighs half
BARRIER = 100.0  # the barriers' first weight over the data's (the design's near-hard barrier)
BARRIER_RAISE, BARRIER_RAISES = 10.0, 3  # raised this many times over while a barrier still falls short
SHORT_KEPT_M = 0.0002  # ... by more than this
SHAPE = 1.0  # the shape term's weight over the data's
COTAN_LEAST = 0.01  # a cotangent weight at least this (an obtuse angle's negative one would make the shape indefinite)
WALL_REACH_M = 0.05  # a point's wall is looked for this far
BODY_REACH_M = 0.10  # and the skin
CONTACT_REACH_M = 0.03  # and the sheets' faces (a layer crossed deeper than this is not pushed back)
OUTER_REACH_M = 0.015  # a model face with its own model this near out along its normal is no outer wall
# (generated/worn.py DEPTH_MOST_M: the lining lies 7 to 10 mm under the outer wall)
MOST_ROUNDS = 60  # MOTOR trial/__init__.py
RELATIVE_DONE = 1e-7
DAMPING_FIRST, DAMPING_RAISE, DAMPING_MOST = 1e-4, 10.0, 1e6
CHECK_MOVE_M = 0.001  # a step's crossings are counted every this much of its largest move (under the 2 mm a sheet
# keeps off itself, so no sheet passes another between two counts)
CHECKS_MOST = 200
CG_TOLERANCE = 1e-6  # the step's relative residual (an inexact step is still a step: the loop judges it)
CG_MOST = 1000


def _vertex_normals(points, faces):
    """Each point's area-weighted normal by the faces' winding (unit; zero where no face meets it)."""
    face = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    summed = np.zeros_like(points)
    for corner in range(3):
        np.add.at(summed, faces[:, corner], face)
    return summed / np.maximum(np.linalg.norm(summed, axis=1, keepdims=True), 1e-20)


def _face_normals(points, faces):
    """Each face's unit normal by its winding."""
    face = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    return face / np.maximum(np.linalg.norm(face, axis=1, keepdims=True), 1e-20)


def _mesh(points, faces, device):
    """A Warp mesh of float32 points (its BVH) over `faces`."""
    return warp.Mesh(points=warp.array(np.asarray(points, np.float32), dtype=warp.vec3, device=device),
                     indices=warp.array(np.asarray(faces, np.int32).ravel(), dtype=warp.int32, device=device))


def outer_wall(points, faces, skin, skin_faces, device="cpu"):
    """The model's outer wall (faces x 3): each face wound to look the way the skin's normal at its nearest skin
    point does, and kept only where a ray out along that normal meets none of the model within OUTER_REACH_M (the
    inner wall and a lining lie under it)."""
    points, faces = np.asarray(points, float), np.asarray(faces, np.int64)
    normals = _face_normals(points, faces)
    middles = points[faces].mean(axis=1)
    skin_normals = _vertex_normals(np.asarray(skin, float), np.asarray(skin_faces, np.int64))
    facing = np.einsum("ij,ij->i", normals, skin_normals[cKDTree(skin).query(middles, workers=-1)[1]])
    turned = facing < 0.0
    faces = np.where(turned[:, None], faces[:, ::-1], faces)
    normals = np.where(turned[:, None], -normals, normals)
    mesh = _mesh(points, faces, device)
    covered = warp.zeros(len(faces), dtype=warp.int32, device=device)
    warp.launch(_surface.outer_kernel, dim=len(faces), device=device, inputs=[
        mesh.id, warp.array((middles + 1e-5 * normals).astype(np.float32), dtype=warp.vec3, device=device),
        warp.array(normals.astype(np.float32), dtype=warp.vec3, device=device), OUTER_REACH_M, covered])
    return faces[covered.numpy() == 0]


def _cotan_edges(rest, faces):
    """Each edge once (edges x 2) and its cotangent weight at the rest, at least COTAN_LEAST."""
    found, weights = [], []
    for corner in range(3):
        apex, first, second = faces[:, corner], faces[:, (corner + 1) % 3], faces[:, (corner + 2) % 3]
        along, across = rest[first] - rest[apex], rest[second] - rest[apex]
        sine = np.linalg.norm(np.cross(along, across), axis=1)
        found.append(np.sort(np.stack([first, second], 1), axis=1))
        weights.append(0.5 * np.einsum("ij,ij->i", along, across) / np.maximum(sine, 1e-20))
    found, weights = np.concatenate(found), np.concatenate(weights)
    edges, into = np.unique(found, axis=0, return_inverse=True)
    summed = np.zeros(len(edges))
    np.add.at(summed, into.ravel(), weights)
    return edges, np.maximum(summed, COTAN_LEAST)


def _two_rings(faces, count):
    """Each point's points within two steps over the faces, as (starts count + 1, points), int32."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = np.unique(np.concatenate([edges, edges[:, ::-1], np.stack([np.arange(count)] * 2, 1)]), axis=0)
    joined = csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    reached = (joined @ joined).tocsr()
    reached.sort_indices()
    return reached.indptr.astype(np.int32), reached.indices.astype(np.int32)


def _rim_faces(faces, count):
    """Whether each face touches a rim point (a point on an edge only one face uses)."""
    edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    unique, uses = np.unique(edges, axis=0, return_counts=True)
    rim = np.zeros(count, bool)
    rim[unique[uses == 1].ravel()] = True
    return rim[faces].any(axis=1)


class _Problem:
    """Everything the solve holds still: the sheets joined into one cloth (its rest, faces, sheets, thicknesses, the
    pairs), the shape term's edges and weights, and the Warp meshes of the walls, the body and the cloth."""

    def __init__(self, sheets, body, pairs, device):
        self.device = device
        sizes = [len(sheet["points"]) for sheet in sheets]
        bases = np.concatenate([[0], np.cumsum(sizes)])
        self.rest = np.concatenate([np.asarray(sheet["points"], float) for sheet in sheets])
        self.count = len(self.rest)
        self.start = np.concatenate([np.asarray(sheet.get("start", sheet["points"]), float) for sheet in sheets])
        self.faces = np.concatenate([np.asarray(sheet["faces"], np.int64) + base for sheet, base in zip(sheets, bases)])
        self.sheet_of = np.repeat(np.arange(len(sheets)), sizes)
        self.face_sheet = self.sheet_of[self.faces[:, 0]]
        self.thickness = np.repeat([float(sheet["thickness_m"]) for sheet in sheets], sizes)
        self.over = np.concatenate([np.asarray(sheet.get("over", np.zeros(size, bool)), bool)
                                    for sheet, size in zip(sheets, sizes)])
        self.over_face = self.over[self.faces].any(axis=1)
        self.trusted = np.concatenate([np.asarray(sheet.get("data", np.ones(size, bool)), bool)
                                       for sheet, size in zip(sheets, sizes)])
        self.rim_face = _rim_faces(self.faces, self.count)
        self.sheets = len(sheets)
        self.barrier = BARRIER
        self.pairs = {(int(inner), int(outer)) for inner, outer in pairs}
        self.edges, self.cotan = _cotan_edges(self.rest, self.faces)
        self.near_starts, self.near_verts = (warp.array(part, dtype=warp.int32, device=device)
                                             for part in _two_rings(self.faces, self.count))
        self.cloth = _mesh(self.rest, self.faces, device)
        self.cloth_faces = warp.array(self.faces.astype(np.int32).ravel(), dtype=warp.int32, device=device)
        self.face_sheet_card = warp.array(self.face_sheet.astype(np.int32), dtype=warp.int32, device=device)
        self.sheet_card = warp.array(self.sheet_of.astype(np.int32), dtype=warp.int32, device=device)
        self.crossing_edges = warp.array(self.edges.astype(np.int32).ravel(), dtype=warp.int32, device=device)
        self.walls = self._walls(sheets)
        self.body = self._body(body)

    def _walls(self, sheets):
        """The walls as one float64 point array and one face array (with rings), a Warp mesh each."""
        point_bases = np.concatenate([[0], np.cumsum([len(sheet["wall_points"]) for sheet in sheets])])
        face_bases = np.concatenate([[0], np.cumsum([len(sheet["wall_faces"]) for sheet in sheets])])
        verts = np.concatenate([np.asarray(sheet["wall_points"], float) for sheet in sheets])
        faces = np.concatenate([np.asarray(sheet["wall_faces"], np.int64) + base
                                for sheet, base in zip(sheets, point_bases)])
        meshes = [_mesh(sheet["wall_points"], sheet["wall_faces"], self.device) for sheet in sheets]
        starts, ring_faces = _surface.rings(faces, len(verts))
        return {"meshes": meshes, "ids": warp.array([mesh.id for mesh in meshes], dtype=warp.uint64,
                                                    device=self.device),
                "face_bases": warp.array(face_bases[:-1].astype(np.int32), dtype=warp.int32, device=self.device),
                "verts": warp.array(verts, dtype=warp.vec3d, device=self.device),
                "faces": warp.array(faces.astype(np.int32).ravel(), dtype=warp.int32, device=self.device),
                "starts": warp.array(starts, dtype=warp.int32, device=self.device),
                "rings": warp.array(ring_faces, dtype=warp.int32, device=self.device)}

    def _body(self, body):
        """The skin's float64 points, faces and rings, and its Warp mesh."""
        points, faces = np.asarray(body["points"], float), np.asarray(body["faces"], np.int64)
        starts, ring_faces = _surface.rings(faces, len(points))
        return {"mesh": _mesh(points, faces, self.device),
                "verts": warp.array(points, dtype=warp.vec3d, device=self.device),
                "faces": warp.array(faces.astype(np.int32).ravel(), dtype=warp.int32, device=self.device),
                "starts": warp.array(starts, dtype=warp.int32, device=self.device),
                "rings": warp.array(ring_faces, dtype=warp.int32, device=self.device)}

    def placed(self, points):
        """The cloth's Warp mesh moved to `points` (its BVH refitted) and `points` as float64 on the device."""
        self.cloth.points.assign(points.astype(np.float32))
        self.cloth.refit()
        return warp.array(points, dtype=warp.vec3d, device=self.device)


def _diagonal(values):
    """Triplets (rows, columns, 3 x 3 blocks) of per-point blocks on the diagonal."""
    rows = np.arange(len(values))
    return rows, rows, values


def _data_term(problem, points, card):
    """The data term at `points`: (cost, gradient, triplets)."""
    walls, count, device = problem.walls, problem.count, problem.device
    found = warp.zeros(count, dtype=warp.int32, device=device)
    offsets = warp.zeros(count, dtype=warp.vec3d, device=device)
    projectors = warp.zeros(count, dtype=warp.mat33d, device=device)
    normals = warp.zeros(count, dtype=warp.vec3d, device=device)
    warp.launch(_surface.unsigned_kernel, dim=count, device=device, inputs=[
        walls["ids"], walls["face_bases"], warp.array(problem.sheet_of.astype(np.int32), dtype=warp.int32,
                                                      device=device),
        walls["verts"], walls["faces"], walls["starts"], walls["rings"], card, WALL_REACH_M, found, offsets,
        projectors, normals])
    agree = (found.numpy() == 1) & problem.trusted & (np.einsum("ij,ij->i", normals.numpy(),
                                                                _vertex_normals(points, problem.faces)) > 0.0)
    projector = projectors.numpy() * agree[:, None, None]
    residual = np.einsum("pij,pj->pi", projector, offsets.numpy())
    squared = np.einsum("pi,pi->p", residual, residual)
    give = 1.0 / (1.0 + squared / DATA_SCALE_M ** 2)  # Cauchy's weight
    cost = 0.5 * DATA_SCALE_M ** 2 * float(np.sum(np.log1p(squared / DATA_SCALE_M ** 2)))
    return cost, give[:, None] * residual, _diagonal(give[:, None, None] * projector), 0.0


def _body_term(problem, points, card):
    """The body's standoff at `points`: (cost, gradient, triplets)."""
    body, count, device = problem.body, problem.count, problem.device
    found = warp.zeros(count, dtype=warp.int32, device=device)
    offsets = warp.zeros(count, dtype=warp.vec3d, device=device)
    projectors = warp.zeros(count, dtype=warp.mat33d, device=device)
    inside = warp.zeros(count, dtype=warp.int32, device=device)
    warp.launch(_surface.signed_kernel, dim=count, device=device, inputs=[
        body["mesh"].id, body["verts"], body["faces"], body["starts"], body["rings"], card, BODY_REACH_M, found,
        offsets, projectors, inside])
    offset = offsets.numpy()
    length = np.linalg.norm(offset, axis=1)
    side = np.where(inside.numpy() == 1, -1.0, 1.0)
    distance = side * length
    out = side[:, None] * offset / np.maximum(length, 1e-20)[:, None]
    short = np.where(found.numpy() == 1, np.maximum(CLEAR_M + 0.5 * problem.thickness - distance, 0.0), 0.0)
    active = short > 0.0
    barrier = problem.barrier
    cost = 0.5 * barrier * float(np.sum(short ** 2))
    gradient = -barrier * short[:, None] * out
    return cost, gradient, _diagonal(barrier * projectors.numpy() * active[:, None, None]), float(short.max(initial=0.0))


def _contact_rows(problem, points, card, target):
    """The layer and self rows of every point against sheet `target`'s faces: (point and face corners k x 4, their
    shares of the row k x 4, the row's direction k x 3, its shortfall k), a row's residual the shortfall along the
    direction, the point's share -1 and each corner's its barycentric share."""
    count, device = problem.count, problem.device
    found = warp.zeros(count, dtype=warp.int32, device=device)
    closest = warp.zeros(count, dtype=warp.vec3d, device=device)
    shares = warp.zeros(count, dtype=warp.vec3d, device=device)
    warp.launch(_surface.near_face_kernel, dim=count, device=device, inputs=[
        problem.cloth.id, card, problem.cloth_faces, problem.face_sheet_card, problem.sheet_card, problem.near_starts,
        problem.near_verts, int(target), CONTACT_REACH_M, found, closest, shares])
    face, closest, shares = found.numpy(), closest.numpy(), shares.numpy()
    point = np.flatnonzero(face >= 0)
    face, closest, shares = face[point], closest[point], shares[point]
    own = problem.sheet_of[point] == target
    layered = np.array([(target, int(sheet)) in problem.pairs for sheet in problem.sheet_of[point]], bool) \
        if len(point) else np.zeros(0, bool)
    layered &= ~problem.rim_face[face]
    apart = points[point] - closest
    length = np.linalg.norm(apart, axis=1)
    normal = _face_normals(points, problem.faces[face])
    own_direction = np.where((length > 1e-12)[:, None], apart / np.maximum(length, 1e-20)[:, None], normal)
    own_short = problem.thickness[point] + SELF_EXTRA_M - length
    side = np.where(problem.over_face[face], -1.0, 1.0)
    layer_direction = side[:, None] * normal
    layer_short = RUN_GAP_M + 0.5 * (problem.thickness[point] + problem.thickness[problem.faces[face, 0]]) \
        - np.einsum("ij,ij->i", layer_direction, apart)
    direction = np.where(own[:, None], own_direction, layer_direction)
    short = np.where(own, own_short, np.where(layered, layer_short, 0.0))
    keep = (own | layered) & (short > 0.0)
    corners = np.concatenate([point[:, None], problem.faces[face]], axis=1)
    weights = np.concatenate([-np.ones((len(point), 1)), shares], axis=1)
    return corners[keep], weights[keep], direction[keep], short[keep]


def _contact_term(problem, points, card):
    """The layer and self barriers at `points`: (cost, gradient, triplets)."""
    rows = [_contact_rows(problem, points, card, target) for target in range(problem.sheets)]
    corners, weights, direction, short = (np.concatenate(part) for part in zip(*rows))
    barrier = problem.barrier
    gradient = np.zeros((problem.count, 3))
    for slot in range(4):
        np.add.at(gradient, corners[:, slot], (barrier * short * weights[:, slot])[:, None] * direction)
    outer = np.einsum("ki,kj->kij", direction, direction)
    pairs = [(first, second) for first in range(4) for second in range(4)]
    triplets = (np.concatenate([corners[:, first] for first, _ in pairs]),
                np.concatenate([corners[:, second] for _, second in pairs]),
                np.concatenate([(barrier * weights[:, first] * weights[:, second])[:, None, None] * outer
                                for first, second in pairs]))
    return 0.5 * barrier * float(np.sum(short ** 2)), gradient, triplets, float(short.max(initial=0.0))


def _rotations(problem, points):
    """Each point's turn from the rest to `points` over its neighbours (as rigid as possible's local step, cotangent
    weighted): points x 3 x 3."""
    edges, weights = problem.edges, problem.cotan
    rest = problem.rest[edges[:, 0]] - problem.rest[edges[:, 1]]
    now = points[edges[:, 0]] - points[edges[:, 1]]
    spread = weights[:, None, None] * np.einsum("ki,kj->kij", rest, now)
    covariance = np.zeros((problem.count, 3, 3))
    np.add.at(covariance, edges[:, 0], spread)
    np.add.at(covariance, edges[:, 1], spread)
    left, _, right = np.linalg.svd(covariance)
    turn = np.einsum("pji,pkj->pik", right, left)
    flipped = np.linalg.det(turn) < 0.0
    right[flipped, 2] *= -1.0
    return np.einsum("pji,pkj->pik", right, left)


def _shape_term(problem, points):
    """As rigid as possible at `points`, each point's turn fitted: (cost, gradient, triplets)."""
    edges, weights = problem.edges, problem.cotan
    turns = _rotations(problem, points)
    rest = problem.rest[edges[:, 0]] - problem.rest[edges[:, 1]]
    now = points[edges[:, 0]] - points[edges[:, 1]]
    gradient = np.zeros((problem.count, 3))
    cost = 0.0
    for owner in (0, 1):  # each edge seen from either end, with that end's turn
        miss = now - np.einsum("kij,kj->ki", turns[edges[:, owner]], rest)
        cost += 0.5 * SHAPE * float(np.sum(weights * np.einsum("ki,ki->k", miss, miss)))
        np.add.at(gradient, edges[:, 0], SHAPE * weights[:, None] * miss)
        np.add.at(gradient, edges[:, 1], -SHAPE * weights[:, None] * miss)
    blocks = 2.0 * SHAPE * weights[:, None, None] * np.eye(3)
    first, second = edges[:, 0], edges[:, 1]
    triplets = (np.concatenate([first, second, first, second]), np.concatenate([first, second, second, first]),
                np.concatenate([blocks, blocks, -blocks, -blocks]))
    return cost, gradient, triplets, 0.0


def _measured(problem, points):
    """The whole cost at `points`, its gradient and its Gauss-Newton matrix's triplets, with each term's cost."""
    card = problem.placed(points)
    terms = {"data": _data_term(problem, points, card), "body": _body_term(problem, points, card),
             "layers and self": _contact_term(problem, points, card), "shape": _shape_term(problem, points)}
    gradient = sum(term[1] for term in terms.values())
    triplets = tuple(np.concatenate([term[2][part] for term in terms.values()]) for part in range(3))
    return {"cost": sum(term[0] for term in terms.values()), "gradient": gradient, "triplets": triplets,
            "costs": {name: term[0] for name, term in terms.items()}, "short": max(term[3] for term in terms.values())}


def _crossings(problem, points):
    """How many cloth edges pass through a face of any sheet at `points`."""
    problem.placed(points)
    hits = warp.zeros(len(problem.edges), dtype=warp.int32, device=problem.device)
    warp.launch(_surface.crossing_kernel, dim=len(problem.edges), device=problem.device,
                inputs=[problem.cloth.id, problem.cloth.points, problem.cloth_faces, problem.crossing_edges, hits])
    return int(hits.numpy().sum())


def _crossings_along(problem, points, step, current):
    """The most crossings met on the way from `points` along `step`, looked at every CHECK_MOVE_M of the largest
    point's move (a step counted only at its end jumped a sheet whole through another, 2026-12-01), stopping once over
    `current`."""
    checks = int(min(max(np.ceil(np.abs(step).max() / CHECK_MOVE_M), 1), CHECKS_MOST))
    most = 0
    for check in range(1, checks + 1):
        most = max(most, _crossings(problem, points + step * (check / checks)))
        if most > current:
            break
    return most


def _summed(triplets, count):
    """The triplets with each (row, column) block summed once: (rows, columns, blocks)."""
    rows, columns, blocks = triplets
    keys = rows.astype(np.int64) * count + columns
    order = np.argsort(keys, kind="stable")
    keys, blocks = keys[order], blocks[order]
    starts = np.flatnonzero(np.concatenate([[True], keys[1:] != keys[:-1]]))
    return keys[starts] // count, keys[starts] % count, np.add.reduceat(blocks, starts, axis=0)


def _damped(problem, measured, damping):
    """The Gauss-Newton matrix's summed blocks (rows, columns, blocks; rows in order) with each diagonal entry plus
    `damping` times itself plus one (MOTOR trial/_spline.py Banded.step's rule)."""
    rows, columns, blocks = _summed(measured["triplets"], problem.count)
    diagonal = np.flatnonzero(rows == columns)
    for entry in range(3):
        blocks[diagonal, entry, entry] += damping * (blocks[diagonal, entry, entry] + 1.0)
    return rows, columns, blocks


def _card_step(problem, damped, gradient):
    """The step solved by Warp's conjugate gradients on 3 x 3 blocks with a block-Jacobi preconditioner."""
    rows, columns, blocks = damped
    device = problem.device
    matrix = warp.sparse.bsr_zeros(problem.count, problem.count, warp.mat33d, device=device)
    warp.sparse.bsr_set_from_triplets(matrix, warp.array(rows.astype(np.int32), dtype=warp.int32, device=device),
                                      warp.array(columns.astype(np.int32), dtype=warp.int32, device=device),
                                      warp.array(blocks, dtype=warp.mat33d, device=device),
                                      prune_numerical_zeros=False)
    right = warp.array(-gradient, dtype=warp.vec3d, device=device)
    step = warp.zeros(problem.count, dtype=warp.vec3d, device=device)
    warp.optim.linear.cg(matrix, right, step, tol=CG_TOLERANCE, maxiter=CG_MOST,
                         M=warp.optim.linear.preconditioner(matrix, "diag"), use_cuda_graph=False)
    return step.numpy()


def _factored_step(problem, damped, gradient):
    """The step solved by a sparse factorization (scipy's SuperLU): on the processor, where each of Warp's launches
    runs alone and conjugate gradients spent a second a step on a 266-point sphere."""
    rows, columns, blocks = damped
    starts = np.searchsorted(rows, np.arange(problem.count + 1))
    matrix = bsr_matrix((blocks, columns, starts), shape=(3 * problem.count, 3 * problem.count))
    return spsolve(matrix.tocsc(), -gradient.ravel()).reshape(-1, 3)


def _step(problem, measured, damping, card=None):
    """The damped Gauss-Newton step (points x 3): on a card (or `card` True) by Warp's conjugate gradients, on the
    processor by a factorization."""
    damped = _damped(problem, measured, damping)
    on_card = problem.device != "cpu" if card is None else card
    return (_card_step if on_card else _factored_step)(problem, damped, measured["gradient"])


def solved(problem, points):
    """Levenberg-Marquardt from `points` (MOTOR trial/__init__.py `solve`), a step kept only when it lowers the whole
    cost and adds no crossing: (points, record)."""
    measured, crossings = _measured(problem, points), _crossings(problem, points)
    first = {"cost": measured["cost"], "costs": measured["costs"], "crossings": crossings,
             "short m": measured["short"]}
    damping, kept, tried, refused_crossing = DAMPING_FIRST, 0, 0, 0
    while tried < MOST_ROUNDS and damping <= DAMPING_MOST:
        step = _step(problem, measured, damping)
        trial = points + step
        tried += 1
        trial_measured, trial_crossings = _measured(problem, trial), _crossings_along(problem, points, step, crossings)
        print(f"fitting round {tried}: damping {damping:.0e}, cost {measured['cost']:.6g} -> "
              f"{trial_measured['cost']:.6g}, crossings {crossings} -> {trial_crossings}", flush=True)
        if trial_measured["cost"] < measured["cost"] and trial_crossings <= crossings:
            lowered = measured["cost"] - trial_measured["cost"]
            points, measured, crossings = trial, trial_measured, trial_crossings
            kept, damping = kept + 1, max(damping / DAMPING_RAISE, 1e-12)
            if lowered < RELATIVE_DONE * measured["cost"]:
                break
        else:
            refused_crossing += int(trial_measured["cost"] < measured["cost"])
            damping *= DAMPING_RAISE
    return points, {"rounds kept": kept, "rounds tried": tried, "refused for a crossing": refused_crossing,
                    "barrier": problem.barrier, "start": first,
                    "end": {"cost": measured["cost"], "costs": measured["costs"], "crossings": crossings,
                            "short m": measured["short"]}}


def fitted(sheets, body, pairs, device="cpu"):
    """The sheets fitted at rest in one solve (module docstring): `sheets` innermost first, each {"points", "faces"
    (wound outward), "thickness_m" (its fabric's, data/physics/cloth.json), "wall_points", "wall_faces"
    (`outer_wall`'s), "over" and "data" (optional, per point: lying over the garment worn over it; its wall trusted)
    and "start" (optional: where its solve starts, the rest staying "points")};
    `body` {"points", "faces"} at the sheets' pose; `pairs` (inner,
    outer) sheet numbers kept in order. (points per sheet, record)."""
    began = time.perf_counter()
    warp.init()
    problem = _Problem(sheets, body, pairs, device)
    points, stages = problem.start.copy(), []
    for _ in range(BARRIER_RAISES + 1):
        points, stage = solved(problem, points)
        stages.append(stage)
        if stage["end"]["short m"] <= SHORT_KEPT_M:
            break
        problem.barrier *= BARRIER_RAISE
    record = {"stages": stages, "start": stages[0]["start"], "end": stages[-1]["end"]}
    bases = np.concatenate([[0], np.cumsum([len(sheet["points"]) for sheet in sheets])])
    record.update({"refused": record["end"]["crossings"] > 0, "seconds": round(time.perf_counter() - began, 1),
                   "device": str(device), "weights": {"data scale m": DATA_SCALE_M, "barrier": BARRIER,
                                                      "shape": SHAPE}})
    return [points[start:end] for start, end in zip(bases[:-1], bases[1:])], record
