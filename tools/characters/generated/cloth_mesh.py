"""A garment's sim mesh (#223, round 2 of the cloth; cloth.py's step 3b): the shell's own triangles are no cloth.
TRELLIS.2's garment surface is a thin two-sided sheet cut by paint (its walls 3 to 4 mm apart on the median, a third to
two fifths of a garment's faces an inner wall), with slivers (round 1's jacket held a 2.7e-11 m^2 triangle of aspect
27,000 whose point went non-finite in the hang before the first frame), duplicate faces, edges shared by three or more
faces and hundreds of loose specks. VBD on it blew up; taking its outer wall alone left a surface of 28 pieces with
rims metres long. So the cloth is laid over the body instead, and the shell's surface rides it.

1. `laid_over`: the collision body (a clean closed SOMA surface) split to under EDGE_M, each point sent out along its
   normal to the garment's first face within REACH_M whose joint is on the point's own limb or next to its joint
   (`near_joints`: an armpit's ray never lands on the sleeve beside it, a hip's never on the hand hanging by it, a
   thigh's never on the other leg; a trunk point looking up, UP_LEAST, lands on the shoulder's sleeve, and an arm's
   point on trunk-weighted cloth within ARM_CLOSE_M, a sleeve's inner wall fused to the side). How far each
   point goes out is smoothed over its landed neighbours (SMOOTH_ROUNDS: the sim mesh is the garment's broad shape,
   its walls and folds ride on it as the render surface), and a body face whose three points all land is the
   garment's. The head, hands and feet lay nothing (UNLAID): a hem
   ends at the ankle, a cuff at the wrist, the collar at the neck.
2. `cleaned`: the laid faces with every face past two on an edge dropped, pieces under PIECE_LEAST_M2 dropped, holes
   with a rim under HOLE_M closed (a fan round the rim's middle), the faces wound one way: a manifold mesh whose rims
   are the garment's openings (the waist, the hems, the collar, the cuffs, the open front).
3. `remeshed`: the rims resampled to EDGE_M along themselves (`rims_split`, `rims_merged`: Botsch and Kobbelt's
   remesher keeps every rim point where it stands), then `cloth_remesh.py` in its own Python (gpytoolbox's
   remesh_botsch, MIT; kept out of the repo's environment as MediaPipe is) makes an even mesh of EDGE_M edges over the
   surface, reprojected onto it; a triangle left with a corner under ANGLE_LEAST or an edge under SHORT_LEAST of
   EDGE_M has its shortest edge collapsed (`slivers_collapsed`: the remesher left a 1e-19 m^2 needle, 2026-11-26, and
   a 1 mm edge by the jeans' rim, 2026-11-27); an inner edge with a corner nearer it than CAP_M is flipped to the
   other diagonal (`caps_flipped`), and a corner that near a rim edge (no face beyond it to flip with) is lifted off
   it, laid onto it, its face dropped or merged into the rim edge's end, whichever first leaves the faces round it
   clean (`rim_caps_cleared`).
4. `bound` and `displaced`: each point of the detailed render surface (the garment as the shell has it, both walls and
   its specks) bound to its sim mesh's nearest triangle at its barycentric place, and moved off its own skinned place
   by as much as the cloth there stands off its target, so its folds and paint ride along, the rest shape comes back
   exactly and a cloth on its targets is drawn as the skinned person is (round 4, 2026-11-27: carried in a frame of
   the triangle's normal, a puffer standing up to 10 cm off its sim mesh was drawn 17 mm rough at its 95th
   percentile against the skinned shell, lumpy and dark beside it); `blended` carries any per-point value (skin
   weights, riding) from the shell's garment onto the sim mesh.
"""
import json
import pathlib
import subprocess
import tempfile

import numpy as np
import trimesh
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

HERE = pathlib.Path(__file__).resolve().parent
EDGE_M = 0.012  # the sim mesh's edge (the brief's 1 to 1.5 cm)
REACH_M = 0.25  # a body point reaches its garment this far out at most (the puffer stands 10 cm off at its 90th)
UP_LEAST = 0.5  # a trunk point's normal this far up (cosine) looks over the shoulder
SMOOTH_ROUNDS = 4  # rounds the reach is averaged over landed neighbours (more pulls the sim mesh inside a
# flare: 10 rounds left 18% of the jeans' drawn points over 3 cm off it, 4 rounds 12%)
UNLAID = ("Head", "HeadEnd", "LeftHand", "RightHand", "LeftFoot", "LeftToeBase", "LeftToeEnd", "RightFoot",
          "RightToeBase", "RightToeEnd")  # body points that never lay a garment (a hem ends at the ankle)
ARM_CLOSE_M = 0.04  # an arm's point lands on cloth weighted to the trunk this near (a fused sleeve's inner wall)
ANGLE_LEAST = 5.0  # degrees: a remeshed triangle with a corner under this has its shortest edge collapsed
SHORT_LEAST = 0.3  # and one with an edge under this share of EDGE_M (round 5, 2026-11-27: the hoodie man's jeans
# kept a 1.0 mm edge among 12 mm ones, and the cloth's 0.7 mm move along it read as a stretch of 0.68)
AREA_LEAST = 1e-9  # m^2: a sliver
PIECE_LEAST_M2 = 0.002  # a piece under 20 cm^2 is a speck, not cloth
HOLE_M = 0.12  # a rim shorter than this is a hole a missed ray left, never an opening (a cuff's is about 25 cm)
REMESH = ["uv", "run", "--no-project", "-p", "3.12", "--with", "gpytoolbox==0.3.8", "python"]
REMESH_ROUNDS = 10  # remesh_botsch's rounds of split, collapse, flip and smooth
TURNED_DEG = 150.0  # a remeshed face bent this far or more from a neighbour across their edge is turned over onto it
# (`turned_over`): remesh_botsch turned faces over on c's smooth scarf (its input's sharpest bend 21 degrees, its
# output's 179.9), 2 crossings; a real crease at EDGE_M bends far less
UNFOLD_ROUNDS = 20  # at most this many rounds of `unfolded` (c's scarf: one)
CAP_M = 0.003  # a corner nearer its face's edge across than this (garments.THICKNESS_M, the worn run's self contact
# margin) puts it within that margin of the face beyond the edge at rest, a sliver pair the run's self contact pushes
# apart at its first substep (#223: c's trouser hem's corner 1.7 mm over an 11 mm edge, when such pairs were left out
# of self contact, folded through the face beyond it in two walk frames)
CAP_ROUNDS = 10  # at most this many rounds of `caps_flipped`
LIFT_SHARE = 1.25  # a rim cap's corner is lifted off its rim edge to this share of CAP_M (`rim_caps_cleared`)
FOOT_SHARE = 0.1  # a rim cap's corner is laid onto its rim edge no nearer either end than this share of it
ANGLE_MOST = 170.0  # degrees: a face `rim_caps_cleared` changes is refused with a corner over this (or over what it
# had; #223 12-18: c's coat's start, its corner laid where it stood clear, took faces over 170 degrees)
REMESH_SECONDS = 300  # a garment remeshes in seconds; past this it has gone wrong
REMESH_BYTES = 4 << 30  # and never takes more memory than this (a bad mesh grew it until the kernel killed it)
REMESH_THREADS = 4  # and its maths library this many threads (`memory_capped`)


def limbs_of(names):
    """Each joint's limb: "trunk" (no side in its name: hips, spine, chest, neck, head), else its side and "arm" (a
    shoulder, arm or hand) or "leg"."""
    found = []
    for name in names:
        side = next((side for side in ("Left", "Right") if name.startswith(side)), None)
        limb = "arm" if any(part in name for part in ("Shoulder", "Arm", "Hand")) else "leg"
        found.append("trunk" if side is None else f"{side}{limb}")
    return np.array(found)


def near_joints(names, parents):
    """(joints x joints) bool: which garment joint a body point's ray may land on, by their joints: the same limb, a
    joint's parent or child (the shoulder over the chest, the hips over a thigh)."""
    limbs = limbs_of(names)
    found = limbs[:, None] == limbs[None, :]
    for child, parent in enumerate(parents):
        if 0 <= parent < len(parents):
            found[child, parent] = found[parent, child] = True
    return found


def arm_over_trunk(names):
    """(joints x joints) bool: a trunk joint and an arm's (allowed on a ray looking up, over the shoulder, UP_LEAST)."""
    limbs = limbs_of(names)
    arm, trunk = np.char.endswith(limbs.astype(str), "arm"), limbs == "trunk"
    return (trunk[:, None] & arm[None, :]) | (arm[:, None] & trunk[None, :])


def laid_over(body, body_joint, shell, garment, garment_joint, skeleton, edge=EDGE_M):
    """The body (points, faces) split to under `edge` and laid out onto the garment (module docstring step 1):
    (points, faces) of the laid faces. `body_joint` is each body point's strongest joint, `garment` the shell's
    (points, faces) face numbers of the garment, `garment_joint` each of their strongest joint, `skeleton` (joint
    names, parents)."""
    points, faces, origin = trimesh.remesh.subdivide_to_size(body[0], body[1], max_edge=edge, return_index=True)
    # each split point's joint: its first original face's corner nearest it
    corner_points = body[0][body[1][origin]]
    nearest = np.linalg.norm(corner_points[:, None] - points[faces][:, :, None], axis=3).argmin(2)
    joint = np.zeros(len(points), int)
    joint[faces.ravel()] = body_joint[body[1][origin[:, None], nearest]].ravel()
    mesh = trimesh.Trimesh(points, faces, process=False)
    normals = mesh.vertex_normals
    target = trimesh.Trimesh(shell[0], shell[1][garment], process=False)
    hit_at, ray, hit = target.ray.intersects_location(points, normals, multiple_hits=True)
    distance = np.einsum("pd,pd->p", hit_at - points[ray], normals[ray])
    pair = joint[ray], garment_joint[hit]
    across = arm_over_trunk(skeleton[0])[pair]
    allowed = (near_joints(*skeleton)[pair] | (across & (normals[ray, 1] > UP_LEAST))
               | (across & np.char.endswith(limbs_of(skeleton[0])[joint[ray]].astype(str), "arm")
                  & (distance < ARM_CLOSE_M)))
    unlaid = np.isin(np.asarray(skeleton[0])[joint[ray]], UNLAID)
    good = (distance > 0) & (distance < REACH_M) & allowed & ~unlaid
    reach, landed = np.zeros(len(points)), np.zeros(len(points), bool)
    order = np.lexsort((distance[good], ray[good]))
    first = np.unique(ray[good][order], return_index=True)[1]
    rows = ray[good][order][first]
    reach[rows], landed[rows] = distance[good][order][first], True
    laid = points + smoothed(reach, landed, faces)[:, None] * normals
    return laid, faces[landed[faces].all(1)]


def smoothed(values, landed, faces, rounds=SMOOTH_ROUNDS):
    """Per-point values averaged with their landed edge neighbours (`landed` ones only), `rounds` times."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = edges[landed[edges].all(1)]
    graph = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(len(values),) * 2).tocsr()
    graph = ((graph + graph.T) > 0).astype(float)
    degree = np.asarray(graph.sum(1)).ravel()
    for _ in range(rounds):
        values = np.where(landed, (values + graph @ values) / (1.0 + degree), values)
    return values


def areas(points, faces):
    return 0.5 * np.linalg.norm(np.cross(points[faces[:, 1]] - points[faces[:, 0]],
                                         points[faces[:, 2]] - points[faces[:, 0]]), axis=1)


def manifold_edges(points, faces):
    """`faces` with duplicates dropped and, on an edge three or more faces share, the smallest past two dropped."""
    _, first = np.unique(np.sort(faces, axis=1), axis=0, return_index=True)
    faces = faces[np.sort(first)]
    order = np.argsort(-areas(points, faces))
    faces = faces[order]
    edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    _, edge = np.unique(edges, axis=0, return_inverse=True)
    edge = edge.ravel()
    keep = np.ones(len(faces), bool)
    seen = np.zeros(edge.max() + 1, int)
    for face in range(len(faces)):  # largest first: a face is kept while each of its edges has fewer than two kept
        mine = edge[[face, face + len(faces), face + 2 * len(faces)]]
        if (seen[mine] >= 2).any():
            keep[face] = False
            continue
        seen[mine] += 1
    return faces[keep]


def pieces_of(faces, count):
    """Each face's piece (faces joined through an edge)."""
    mesh = trimesh.Trimesh(np.zeros((count, 3)), faces, process=False)
    pairs = mesh.face_adjacency
    graph = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(faces), len(faces)))
    return connected_components(graph, directed=False)[1]


def rims(faces):
    """The mesh's rims: each a list of point numbers in order round it (edges used by one face, walked)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    keys = np.sort(edges, axis=1)
    _, inverse, counts = np.unique(keys, axis=0, return_inverse=True, return_counts=True)
    single = edges[counts[inverse.ravel()] == 1]
    following = {}
    for start, end in single:
        following.setdefault(int(start), []).append(int(end))
    found, used = [], set()
    for start, end in single:
        if (int(start), int(end)) in used:
            continue
        loop, here = [int(start)], int(end)
        used.add((int(start), int(end)))
        while here != loop[0] and len(loop) <= len(single):
            loop.append(here)
            step = next((after for after in following.get(here, []) if (here, after) not in used), None)
            if step is None:
                break
            used.add((here, step))
            here = step
        found.append(loop)
    return found


def holes_closed(points, faces):
    """Each rim shorter than HOLE_M closed by a fan round its middle: (points, faces)."""
    points, added = list(points), []
    for loop in rims(faces):
        ring = np.asarray(points)[loop]
        length = np.linalg.norm(ring - np.roll(ring, -1, axis=0), axis=1).sum()
        if len(loop) < 3 or length >= HOLE_M:
            continue
        middle = len(points)
        points.append(ring.mean(0))
        # a rim walked along its faces' own edges: the fan runs the other way round, so it winds as they do
        added.extend([[loop[(index + 1) % len(loop)], loop[index], middle] for index in range(len(loop))])
    if not added:
        return np.asarray(points), faces
    return np.asarray(points), np.concatenate([faces, np.asarray(added)])


def cleaned(points, faces):
    """A garment's laid faces made a manifold mesh (module docstring step 2): (points, faces), unused points
    dropped."""
    faces = faces[areas(points, faces) > AREA_LEAST]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    faces = manifold_edges(points, faces)
    piece = pieces_of(faces, len(points))
    piece_area = np.bincount(piece, weights=areas(points, faces))
    faces = faces[piece_area[piece] >= PIECE_LEAST_M2]
    points, faces = holes_closed(points, faces)
    faces = manifold_edges(points, faces)
    return tidy(points, faces)


def fans_split(points, faces):
    """A point two fans of faces share only by that point (a bow tie) made one point a fan: (points, faces)."""
    corners = np.column_stack([faces.ravel(), np.repeat(np.arange(len(faces)), 3)])  # (point, face) per corner
    node = {(int(point), int(face)): index for index, (point, face) in enumerate(corners)}
    links = []
    mesh = trimesh.Trimesh(np.zeros((len(points), 3)), faces, process=False)
    for (one, other), edge in zip(mesh.face_adjacency, mesh.face_adjacency_edges):
        for point in edge:
            links.append((node[(int(point), int(one))], node[(int(point), int(other))]))
    links = np.asarray(links, int).reshape(-1, 2)
    graph = coo_matrix((np.ones(len(links)), (links[:, 0], links[:, 1])), shape=(len(corners),) * 2)
    fan = connected_components(graph, directed=False)[1]
    pairs = np.unique(np.column_stack([corners[:, 0], fan]), axis=0)
    first = np.unique(pairs[:, 0], return_index=True)[1]
    extra = np.setdiff1d(np.arange(len(pairs)), first)
    number = {(int(point), int(piece)): int(point) for point, piece in pairs[first]}
    points = list(points)
    for point, piece in pairs[extra]:
        number[(int(point), int(piece))] = len(points)
        points.append(points[point])
    faces = np.array([number[(int(point), int(piece))] for point, piece in zip(corners[:, 0], fan)]).reshape(-1, 3)
    return np.asarray(points), faces


def tidy(points, faces):
    """Bow ties split, unused points dropped and every piece's faces wound one way (the shell's are wound either
    way)."""
    points, faces = fans_split(points, faces)
    mesh = trimesh.Trimesh(points, faces, process=False)
    mesh.remove_unreferenced_vertices()
    trimesh.repair.fix_winding(mesh)
    return np.asarray(mesh.vertices, float), np.asarray(mesh.faces, int)


def rims_split(points, faces, edge):
    """Each rim edge longer than `edge` split evenly along itself (its face fanned from its far corner): (points,
    faces)."""
    points, kept, added = list(points), [], []
    single = {}
    for loop in rims(faces):
        for index, start in enumerate(loop):
            single[(start, loop[(index + 1) % len(loop)])] = True
    for face in faces:
        pieces = None
        for corner in range(3):
            start, end, far = face[corner], face[(corner + 1) % 3], face[(corner + 2) % 3]
            if (start, end) not in single and (end, start) not in single:
                continue
            count = int(np.ceil(np.linalg.norm(points[end] - points[start]) / edge))
            if count > 1 and pieces is None:
                made = [start]
                for step in range(1, count):
                    made.append(len(points))
                    points.append(points[start] + (points[end] - points[start]) * step / count)
                made.append(end)
                pieces = [[made[index], made[index + 1], far] for index in range(count)]
        if pieces is None:
            kept.append(face)
        else:
            added.extend(pieces)
    return np.asarray(points), np.asarray(kept + added, int).reshape(-1, 3)


def rims_merged(points, faces, edge):
    """Each rim's points thinned to about `edge` apart along it (a point nearer than that to the last one kept is
    merged into it), the faces that closed up dropped: (points, faces)."""
    into = np.arange(len(points))
    for loop in rims(faces):
        last = loop[0]
        for point in loop[1:]:
            if np.linalg.norm(points[point] - points[last]) < 0.75 * edge:
                into[point] = last
            else:
                last = point
        # the loop's end against its start
        if into[loop[-1]] == loop[-1] and np.linalg.norm(points[loop[-1]] - points[loop[0]]) < 0.5 * edge:
            into[loop[-1]] = loop[0]
    while not np.array_equal(into, into[into]):
        into = into[into]
    faces = into[faces]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    faces = manifold_edges(points, faces[areas(points, faces) > AREA_LEAST])
    return tidy(points, faces)


def remeshed(points, faces, edge=EDGE_M):
    """An even mesh of `edge` edges over (points, faces), its rims resampled along themselves (module docstring step
    3): (points, faces)."""
    points, faces = rims_merged(*rims_split(points, faces, edge), edge)
    with tempfile.TemporaryDirectory() as folder:
        given, made = pathlib.Path(folder) / "in.npz", pathlib.Path(folder) / "out.npz"
        np.savez(given, points=points, faces=faces)
        subprocess.run([*REMESH, str(HERE / "cloth_remesh.py"), str(given), str(made),
                        json.dumps({"edge": edge, "rounds": REMESH_ROUNDS})], check=True, capture_output=True,
                       timeout=REMESH_SECONDS, preexec_fn=memory_capped)
        found = np.load(made)
        return slivers_collapsed(found["points"].astype(float), found["faces"].astype(int))


def turned_over(points, faces, bent=TURNED_DEG):
    """Which faces are turned over onto a neighbour: bent `bent` degrees or more from it across their shared edge."""
    normals = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    normals /= np.maximum(np.linalg.norm(normals, axis=1), 1e-15)[:, None]
    edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    owners = np.repeat(np.arange(len(faces)), 3)
    order = np.lexsort(edges.T[::-1])
    edges, owners = edges[order], owners[order]
    shared = (edges[1:] == edges[:-1]).all(axis=1)
    first, second = owners[:-1][shared], owners[1:][shared]
    turned = np.einsum("ij,ij->i", normals[first], normals[second]) <= np.cos(np.radians(bent))
    found = np.zeros(len(faces), bool)
    found[first[turned]] = True
    found[second[turned]] = True
    return found


def unfolded(points, faces, rounds=UNFOLD_ROUNDS):
    """The cloth with its turned-over faces (`turned_over`) laid back: each round the corners of every such face moved
    to their neighbours' mean, every other point kept, until none is turned over or `rounds` have passed."""
    points = np.array(points, float)
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    neighbours = coo_matrix((np.ones(2 * len(edges)), (np.r_[edges[:, 0], edges[:, 1]], np.r_[edges[:, 1], edges[:, 0]])),
                            shape=(len(points),) * 2).tocsr()
    counts = np.maximum(np.asarray(neighbours.sum(axis=1)).ravel(), 1.0)
    for _ in range(rounds):
        turned = turned_over(points, faces)
        if not turned.any():
            break
        moved = np.unique(faces[turned])
        points[moved] = (neighbours @ points)[moved] / counts[moved, None]
    return points


def corner_angles(points, faces):
    """Each face's three corner angles (faces x 3, degrees)."""
    found = []
    for corner in range(3):
        one = points[faces[:, (corner + 1) % 3]] - points[faces[:, corner]]
        other = points[faces[:, (corner + 2) % 3]] - points[faces[:, corner]]
        cosine = np.einsum("ij,ij->i", one, other) / np.maximum(
            np.linalg.norm(one, axis=1) * np.linalg.norm(other, axis=1), 1e-30)
        found.append(np.degrees(np.arccos(np.clip(cosine, -1.0, 1.0))))
    return np.column_stack(found)


def edge_lengths(points, faces):
    """Each face's three edge lengths (faces x 3)."""
    return np.linalg.norm(points[np.roll(faces, -1, axis=1)] - points[faces], axis=2)


def slivers_collapsed(points, faces, least=ANGLE_LEAST, shortest=SHORT_LEAST * EDGE_M, rounds=5):
    """Each face with a corner under `least` degrees or an edge under `shortest` metres has its shortest edge
    collapsed to its middle (the faces that closed up dropped, made manifold again), up to `rounds` times: (points,
    faces). A point takes one collapse a round, as either end: a point that had taken one as the kept end was free to
    take another, moved again or merged away into a third, and the faces of the points merged into it were left on a
    point that had gone (the man's hoodie's thinned back, #223: one point kept three collapses in a round, its faces
    crossed themselves twice round a 5 cm hole). An edge whose collapse would fold the surface (`link_holds`) is left:
    collapsed, two faces came down on each other and were dropped as a pair (c's coat's thinned collar, #223: a 6.6
    cm hole, 4.3 cm after the remesh). An edge whose collapse to its middle would turn a face round it over is left
    (`stays_upright`), and a collapse marks every point of the faces round its ends used, so no face takes two
    collapses in a round and that check holds: c's mended rollneck's thinned wall, clean, came out of one round with 70
    faces folded onto their neighbours, 9 crossings and a 2.5 cm hole at the right shoulder (#223)."""
    points = points.copy()
    for _ in range(rounds):
        thin = np.flatnonzero((corner_angles(points, faces).min(1) < least)
                              | (edge_lengths(points, faces).min(1) < shortest))
        if not len(thin):
            break
        into = np.arange(len(points))
        used = np.zeros(len(points), bool)
        shortest_edges = []
        for face in faces[thin]:
            lengths = [np.linalg.norm(points[face[(corner + 1) % 3]] - points[face[corner]]) for corner in range(3)]
            shortest_edges.append((face[int(np.argmin(lengths))], face[(int(np.argmin(lengths)) + 1) % 3]))
        shortest_edges = np.asarray(shortest_edges, int).reshape(-1, 2)
        holds = link_holds(faces, len(points), shortest_edges)
        around = coo_matrix((np.ones(faces.size), (faces.reshape(-1), np.repeat(np.arange(len(faces)), 3))),
                            shape=(len(points), len(faces))).tocsr()
        for (start, end), hold in zip(shortest_edges, holds):
            if not hold or used[start] or used[end]:
                continue
            ring = faces[np.union1d(around[start].indices, around[end].indices)]
            middle = (points[start] + points[end]) / 2.0
            if not stays_upright(points, ring, start, end, middle):
                continue
            used[ring.reshape(-1)] = True
            points[start] = middle
            into[end] = start
        faces = into[faces]
        faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
        points, faces = tidy(points, manifold_edges(points, faces))
    return points, faces


def heights(points, faces):
    """Each face's least height: twice its area over its longest edge (faces)."""
    return 2.0 * areas(points, faces) / np.maximum(edge_lengths(points, faces).max(axis=1), 1e-30)


def caps_flipped(points, faces, near=CAP_M, rounds=CAP_ROUNDS):
    """Each inner edge with a corner of its two faces nearer it than `near` flipped to the other diagonal, where the
    two new faces keep the old ones' side (`stays_upright`'s test), their edge is not one already and their least
    height is greater, worst first, a face one flip a round, up to `rounds` rounds: (points, faces). A corner that near
    its edge lies within the worn run's self contact margin of the face beyond it at rest, a sliver the run's self
    contact pushes apart at its first substep."""
    faces = np.asarray(faces).copy()
    for _ in range(rounds):
        directed = faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2)
        across = faces[:, [2, 0, 1]].reshape(-1)
        keys = np.unique(np.sort(directed, axis=1), axis=0)
        existing = set(map(tuple, keys.tolist()))
        found = {}
        for half, key in enumerate(map(tuple, np.sort(directed, axis=1).tolist())):
            found.setdefault(key, []).append(half)
        start, end = points[directed[:, 0]], points[directed[:, 1]]
        height = np.linalg.norm(np.cross(end - start, points[across] - start), axis=1) / np.maximum(
            np.linalg.norm(end - start, axis=1), 1e-30)
        inner = [halves for halves in found.values() if len(halves) == 2 and min(height[halves]) < near]
        inner.sort(key=lambda halves: min(height[halves]))
        used = np.zeros(len(faces), bool)
        flipped = 0
        for one, other in inner:
            face_one, face_other = one // 3, other // 3
            if used[face_one] or used[face_other]:
                continue
            first_point, second_point = directed[one]
            corner_one, corner_other = across[one], across[other]
            if tuple(sorted((corner_one, corner_other))) in existing:
                continue
            made = np.array([[first_point, corner_other, corner_one], [corner_other, second_point, corner_one]])
            before = np.cross(points[faces[[face_one, face_other], 1]] - points[faces[[face_one, face_other], 0]],
                              points[faces[[face_one, face_other], 2]] - points[faces[[face_one, face_other], 0]]).sum(0)
            after = np.cross(points[made[:, 1]] - points[made[:, 0]], points[made[:, 2]] - points[made[:, 0]])
            if (after @ before <= 0.0).any() or heights(points, made).min() <= heights(
                    points, faces[[face_one, face_other]]).min():
                continue
            faces[[face_one, face_other]] = made
            existing.add(tuple(sorted((corner_one, corner_other))))
            used[[face_one, face_other]] = True
            flipped += 1
        if not flipped:
            break
    return points, faces


def rim_caps_cleared(points, faces, near=CAP_M, rounds=CAP_ROUNDS, along=(), shortest=SHORT_LEAST * EDGE_M):
    """Each rim edge with its face's far corner (an inner point) nearer it than `near`, its foot on it (a rim cap:
    `caps_flipped` cannot flip it, no face lies beyond a rim edge), cleared by the first of four changes that leaves
    the faces round it clean (`change_holds`): the corner lifted off the rim edge to LIFT_SHARE of CAP_M
    (`cap_lifted`), else laid onto it with the cap's face dropped (`cap_laid`), else its face dropped with nothing
    moved (`cap_opened`), else merged into the rim edge's nearer end (`cap_merged`), nearest first, the faces round
    a change taking no other that round, up to `rounds` rounds; `along` holds the same sheet's other shapes (a sheet's
    start beside its rest), the corner moving only in those where it is a cap, a face dropped or a point merged in all,
    every shape renumbered alike: (points, faces, *along). A cap on the rim holds its corner within the worn run's self
    contact margin of its own rim edge, a pair self contact keeps pushing apart while the rest pulls it back: c's
    rollneck's left cuff (a corner 2.25 mm over an 18.9 mm rim edge, 152 degrees) blew up there in three of four turn
    runs; with it laid, two of two ran whole (#223 12-17). Every cap laid whatever it left, c's coat's start took a
    least angle of 0.0 degrees and her scarf a worst stretch of 3.4; laid only where that left no edge under 2.4 mm,
    sliver or new cap, the cuff's was refused and every sheet kept caps (#223 12-18)."""
    shapes = [np.asarray(points, float).copy(), *(np.asarray(shape, float).copy() for shape in along)]
    faces = np.asarray(faces).copy()
    for _ in range(rounds):
        sides, rim, on_rim = rim_sides(faces, len(shapes[0]))
        feet = [rim_feet(shape, sides) for shape in shapes]
        shares, tall = np.array([share for share, _ in feet]), np.array([height for _, height in feet])
        caps = (tall < near) & (shares > 0.0) & (shares < 1.0)
        capped = np.flatnonzero(rim & ~on_rim[sides[:, 2]] & caps.any(axis=0))
        if not len(capped):
            break
        capped = capped[np.argsort(tall[:, capped].min(axis=0))]
        around = coo_matrix((np.ones(faces.size), (faces.reshape(-1), np.repeat(np.arange(len(faces)), 3))),
                            shape=(len(shapes[0]), len(faces))).tocsr()
        used = np.zeros(len(shapes[0]), bool)
        dropped = np.zeros(len(faces), bool)
        into = np.arange(len(shapes[0]))
        for side in capped:
            face, point, ends = side // 3, int(sides[side, 2]), sides[side, :2]
            touched = np.unique(np.concatenate([around[corner].indices for corner in (point, *ends)]))
            local = np.unique(np.concatenate([around[corner].indices for corner in np.unique(faces[touched])]))
            if used[faces[local]].any():
                continue
            for way in (cap_lifted, cap_laid, cap_opened, cap_merged):
                change = way(shapes, faces, face, point, ends, caps[:, side], shares[:, side])
                if change is None or not change_holds(shapes, faces, local, touched, face, *change, near=near,
                                                      shortest=shortest):
                    continue
                shapes, gone, merge = change
                dropped[gone] = True
                if merge is not None:
                    into[merge[0]] = merge[1]
                used[faces[local]] = True
                break
        if not used.any():
            break
        shapes, faces = merges_applied(shapes, into[faces[~dropped]], into)
    return (shapes[0], faces, *shapes[1:])


def rim_sides(faces, count):
    """Each face's three sides (start, end, far corner: point numbers, faces x 3 rows in face order), whether each
    side's edge is a rim edge (no other face has it) and whether each of `count` points is on a rim edge."""
    sides = faces[:, [[0, 1, 2], [1, 2, 0], [2, 0, 1]]].reshape(-1, 3)
    _, inverse, counts = np.unique(np.sort(sides[:, :2], axis=1), axis=0, return_inverse=True, return_counts=True)
    rim = counts[inverse.ravel()] == 1
    on_rim = np.zeros(count, bool)
    on_rim[sides[rim, :2].ravel()] = True
    return sides, rim, on_rim


def cap_lifted(shapes, faces, face, point, ends, caps, shares):
    """The rim cap's corner `point` moved straight off its rim edge `ends` (from its foot, through itself) to
    LIFT_SHARE of CAP_M over it, in each shape where it is a cap (`caps`, its foot at `shares` along the edge): (the
    shapes, no face dropped, no merge), or None where it lies on the rim edge's line (no side to lift it to)."""
    moved = [shape.copy() for shape in shapes]
    for shape, cap, share in zip(moved, caps, shares):
        if cap:
            foot = shape[ends[0]] + share * (shape[ends[1]] - shape[ends[0]])
            up = shape[point] - foot
            if np.linalg.norm(up) < 1e-9:
                return None
            shape[point] = foot + up / np.linalg.norm(up) * CAP_M * LIFT_SHARE
    return moved, [], None


def cap_laid(shapes, faces, face, point, ends, caps, shares):
    """The rim cap's face dropped, so the rim runs through its corner `point`, and the corner moved onto its foot on
    the rim edge `ends` (kept FOOT_SHARE in from either end) in each shape where it is a cap: (the shapes, [face], no
    merge)."""
    moved = [shape.copy() for shape in shapes]
    for shape, cap, share in zip(moved, caps, np.clip(shares, FOOT_SHARE, 1.0 - FOOT_SHARE)):
        if cap:
            shape[point] = shape[ends[0]] + share * (shape[ends[1]] - shape[ends[0]])
    return moved, [face], None


def cap_opened(shapes, faces, face, point, ends, caps, shares):
    """The rim cap's face dropped and nothing moved, so the rim runs through its corner `point` where it stands: (the
    shapes, [face], no merge). Where lifting or laying the corner crowds the faces round it (a's jeans' and c's
    scarf's caps, #223 12-18), this changes no face but takes the one."""
    return shapes, [face], None


def cap_merged(shapes, faces, face, point, ends, caps, shares):
    """The rim cap's corner `point` merged into its rim edge's nearer end (by its foot's share along it where it is a
    cap), the faces holding both dropped: (the shapes unmoved, those faces, (point, the end)), or None where the merge
    would fold the surface (`link_holds`)."""
    end = int(ends[0] if shares[caps].mean() < 0.5 else ends[1])
    if not link_holds(faces, len(shapes[0]), np.array([[point, end]]))[0]:
        return None
    return shapes, np.flatnonzero((faces == point).any(axis=1) & (faces == end).any(axis=1)), (point, end)


def change_holds(shapes, faces, local, touched, target, moved, gone, merge, near=CAP_M,
                 shortest=SHORT_LEAST * EDGE_M):
    """Whether a change to a rim cap (`target`, a face number; `moved` the shapes after it, `gone` the faces it drops,
    `merge` a (point, into) or None) leaves every face of `touched` (those round its corner and its rim edge's ends;
    `local` every face round their corners) clean in every shape: kept facing as it did (`upright`), no corner under
    ANGLE_LEAST or over ANGLE_MOST degrees, no edge it changed under `shortest`, no corner nearer its edge across
    than `near` with its foot on it, none of these worse than the face had before where it had it already, and no
    rim cap but one the face was before, never `target`'s."""
    into = np.arange(len(shapes[0]))
    if merge is not None:
        into[merge[0]] = merge[1]
    kept = touched[~np.isin(touched, gone)]
    before, after = faces[kept], into[faces[kept]]
    local_after = into[faces[local[~np.isin(local, gone)]]]
    capped_before = rim_capped(shapes, faces[local], before, near)
    capped_after = rim_capped(moved, local_after, after, near)
    if (capped_after & ~capped_before).any() or (capped_after & (kept == target)[None]).any():
        return False
    for shape, made in zip(shapes, moved):
        if not upright_faces(shape, made, before, after):
            return False
        angles, angles_after = corner_angles(shape, before), corner_angles(made, after)
        edges, edges_after = edge_lengths(shape, before), edge_lengths(made, after)
        heights_before, heights_after = cap_heights(shape, before), cap_heights(made, after)
        changed = np.abs(edges_after - edges) > 1e-9
        if ((angles_after.min(1) < np.minimum(ANGLE_LEAST, angles.min(1)) - 1e-9).any()
                or (angles_after.max(1) > np.maximum(ANGLE_MOST, angles.max(1)) + 1e-9).any()
                or (changed & (edges_after < np.minimum(shortest, edges) - 1e-12)).any()
                or (heights_after < np.minimum(near, heights_before) - 1e-12).any()):
            return False
    return True


def rim_capped(shapes, local, among, near=CAP_M):
    """Whether each face of `among` (rows of `local`, the faces round all their corners, so each of their edges'
    faces are counted) is a rim cap in any of `shapes`: a side's edge on the rim, its far corner off it, nearer it
    than `near` with its foot on it (shapes x faces)."""
    count = len(shapes[0])
    _, rim, on_rim = rim_sides(local, count)
    keys = np.sort(local[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    rim_keys = {tuple(key) for key in keys[rim].tolist()}
    sides = among[:, [[0, 1, 2], [1, 2, 0], [2, 0, 1]]].reshape(-1, 3)
    on_edge = np.array([tuple(sorted(side)) in rim_keys for side in sides[:, :2].tolist()], bool)
    found = []
    for shape in shapes:
        share, height = rim_feet(shape, sides)
        found.append((on_edge & ~on_rim[sides[:, 2]] & (height < near) & (share > 0.0) & (share < 1.0))
                     .reshape(-1, 3).any(axis=1))
    return np.array(found).reshape(len(shapes), len(among))


def cap_heights(points, faces):
    """Each face's least height of a corner over its edge across where the corner's foot lies on that edge (inf where
    none does) (faces)."""
    sides = faces[:, [[0, 1, 2], [1, 2, 0], [2, 0, 1]]].reshape(-1, 3)
    share, height = rim_feet(points, sides)
    return np.where((share > 0.0) & (share < 1.0), height, np.inf).reshape(-1, 3).min(axis=1)


def upright_faces(points, moved, before, after):
    """Whether each face, `before` on `points` and `after` (the same faces, renumbered) on `moved`, faces the same way
    (none turned over or flat)."""
    normal = np.cross(points[before[:, 1]] - points[before[:, 0]], points[before[:, 2]] - points[before[:, 0]])
    normal_after = np.cross(moved[after[:, 1]] - moved[after[:, 0]], moved[after[:, 2]] - moved[after[:, 0]])
    return bool((np.einsum("ij,ij->i", normal, normal_after) > 0.0).all())


def merges_applied(shapes, faces, into):
    """`faces` (already renumbered by `into`) and every shape with the points merged away (`into` sends them
    elsewhere) taken out and the rest numbered in order: (shapes, faces)."""
    kept = into == np.arange(len(into))
    number = np.cumsum(kept) - 1
    return [shape[kept] for shape in shapes], number[faces]


def rim_feet(points, sides):
    """Each side's (start, end, far corner: point numbers) corner's foot on its start to end line: the share along it
    and the corner's height over it (m)."""
    start, end, corner = (points[sides[:, column]] for column in range(3))
    towards = end - start
    share = np.einsum("ij,ij->i", corner - start, towards) / np.maximum(np.einsum("ij,ij->i", towards, towards), 1e-30)
    return share, np.linalg.norm(corner - start - share[:, None] * towards, axis=1)

def stays_upright(points, ring, start, end, middle):
    """Whether moving `start` and `end` to `middle` keeps every face of `ring` (the faces round them) facing as it
    did: the faces holding both close up and go, every other one's normal kept on its side (a face turned over lies
    folded onto its neighbours)."""
    left = ring[~(np.isin(ring, start).any(axis=1) & np.isin(ring, end).any(axis=1))]
    moved = points[left].copy()
    moved[(left == start) | (left == end)] = middle
    before = np.cross(points[left[:, 1]] - points[left[:, 0]], points[left[:, 2]] - points[left[:, 0]])
    after = np.cross(moved[:, 1] - moved[:, 0], moved[:, 2] - moved[:, 0])
    return bool((np.einsum("ij,ij->i", before, after) > 0.0).all())

def link_holds(faces, count, edges):
    """Whether collapsing each inner edge (`edges`, pairs of point numbers) keeps the mesh a surface (the link
    condition): its two ends share no neighbour but the far corners of its two faces, and it joins no two rim points.
    A third shared neighbour folds two faces onto each other; an inner edge between two rim points pinches the sheet.
    A rim edge always may: its ends' other shared neighbour is a hole's third point, and the collapse closes it (the
    thinned wall's 0.1 mm holes)."""
    pairs = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    on_edge = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(count, count)).tocsr()
    on_edge = on_edge + on_edge.T
    near = (on_edge > 0).astype(np.int64).tocsr()
    shared = np.asarray(near[edges[:, 0]].multiply(near[edges[:, 1]]).sum(axis=1)).ravel()
    faces_on = np.asarray(on_edge[edges[:, 0], edges[:, 1]]).ravel()
    on_rim = np.zeros(count, bool)
    single = (on_edge == 1).tocoo()
    on_rim[single.row] = True
    return (faces_on != 2) | ((shared == 2) & ~(on_rim[edges[:, 0]] & on_rim[edges[:, 1]]))


def memory_capped():
    """The remesh's process held to REMESH_BYTES (it fails with MemoryError instead of the PC running out), its maths
    library to REMESH_THREADS threads: OpenBLAS reserves a buffer per core, so on a 48-core node the address-space cap
    alone failed every remesh with MemoryError (#223 clean step, 2026-12-02)."""
    import os
    import resource
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[name] = str(REMESH_THREADS)
    resource.setrlimit(resource.RLIMIT_AS, (REMESH_BYTES, REMESH_BYTES))


def barycentric(points, triangles):
    """Each point's barycentric place on its triangle (points x 3)."""
    return trimesh.triangles.points_to_barycentric(triangles, points)


def blended(values, points, faces, at):
    """Per-point `values` of (points, faces) read at the places `at` (their nearest triangle's barycentric blend)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    nearest, _, triangle = trimesh.proximity.closest_point(mesh, at)
    weights = barycentric(nearest, mesh.triangles[triangle])
    return np.einsum("pk,pk...->p...", weights, values[faces[triangle]])


def bound(render, points, faces):
    """The render points bound to the sim mesh (points, faces) at rest: {triangle, weights} (each point's nearest
    triangle and its barycentric place there)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    nearest, _, triangle = trimesh.proximity.closest_point(mesh, render)
    return {"triangle": triangle, "weights": barycentric(nearest, mesh.triangles[triangle])}


def displaced(binding, positions, targets, faces):
    """How far the sim mesh at `positions` stands off its `targets` (both frames x points x 3) at each bound render
    point (frames x render x 3): the moves of its triangle's corners blended by its barycentric place."""
    moves = (positions - targets)[:, faces[binding["triangle"]]]
    return np.einsum("pk,fpkd->fpd", binding["weights"], moves)
