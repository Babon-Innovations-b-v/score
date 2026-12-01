"""The fit's surface queries on Warp: a point's closest place on a mesh with that offset's Jacobian, its nearest face
of a cloth sheet, and an edge passing through a face.

`_away`, `closest_on_triangle`, `rings` and the ring search in `_ringed` are copied from MOTOR
(github.com/Babon-Innovations-b-v/motor at e297b04, motor/fit/_skin.py: `_away`, `closest_on_triangle`, `apart_of`,
`rings`; MIT License, Copyright (c) 2026 Babon Innovations B.V.). Changed here: a mesh's faces carry their own base
into one shared face array (the walls and the body have their own topologies, MOTOR's skins share one), the query has
a reach, and the found face's normal comes back with the offset."""
import numpy as np
import warp

EDGE_EPSILON = 1e-6  # m: a ray's hit nearer an edge's end than this is the end's own face (worn_checks' rule)
RAY_STEPS = 32  # hits a crossing ray steps past before it gives up


@warp.func
def _away(direction: warp.vec3d):
    """The projector off a feature along `direction` (an edge's): I - e e^T. (MOTOR fit/_skin.py, MIT.)"""
    unit = warp.normalize(direction)
    return warp.identity(n=3, dtype=warp.float64) - warp.outer(unit, unit)


@warp.func
def closest_on_triangle(point: warp.vec3d, first: warp.vec3d, second: warp.vec3d, third: warp.vec3d):
    """The triangle's closest point to `point` in float64 (Ericson, Real-Time Collision Detection, 5.1.5) and the
    Hessian of half the squared distance to it there: the projector off the closest feature's span (n n^T on the face,
    I - e e^T on an edge, I at a corner). (MOTOR fit/_skin.py, MIT.)"""
    along = second - first
    across = third - first
    off = point - first
    d1 = warp.dot(along, off)
    d2 = warp.dot(across, off)
    found = first
    bend = warp.identity(n=3, dtype=warp.float64)
    if d1 > warp.float64(0.0) or d2 > warp.float64(0.0):
        off_second = point - second
        d3 = warp.dot(along, off_second)
        d4 = warp.dot(across, off_second)
        off_third = point - third
        d5 = warp.dot(along, off_third)
        d6 = warp.dot(across, off_third)
        vc = d1 * d4 - d3 * d2
        vb = d5 * d2 - d1 * d6
        va = d3 * d6 - d5 * d4
        if d3 >= warp.float64(0.0) and d4 <= d3:
            found = second
        elif vc <= warp.float64(0.0) and d1 >= warp.float64(0.0) and d3 <= warp.float64(0.0):
            found = first + along * (d1 / (d1 - d3))
            bend = _away(along)
        elif d6 >= warp.float64(0.0) and d5 <= d6:
            found = third
        elif vb <= warp.float64(0.0) and d2 >= warp.float64(0.0) and d6 <= warp.float64(0.0):
            found = first + across * (d2 / (d2 - d6))
            bend = _away(across)
        elif va <= warp.float64(0.0) and d4 - d3 >= warp.float64(0.0) and d5 - d6 >= warp.float64(0.0):
            found = second + (third - second) * ((d4 - d3) / ((d4 - d3) + (d5 - d6)))
            bend = _away(third - second)
        else:
            scale = warp.float64(1.0) / (va + vb + vc)
            found = first + along * (vb * scale) + across * (vc * scale)
            normal = warp.normalize(warp.cross(along, across))
            bend = warp.outer(normal, normal)
    return found, bend


@warp.func
def _shares(point: warp.vec3d, first: warp.vec3d, second: warp.vec3d, third: warp.vec3d):
    """`point`'s barycentric shares of the triangle (a point on it: `closest_on_triangle`'s)."""
    along = second - first
    across = third - first
    off = point - first
    d00 = warp.dot(along, along)
    d01 = warp.dot(along, across)
    d11 = warp.dot(across, across)
    d20 = warp.dot(off, along)
    d21 = warp.dot(off, across)
    under = d00 * d11 - d01 * d01
    if under <= warp.float64(1e-30):
        return warp.vec3d(warp.float64(1.0), warp.float64(0.0), warp.float64(0.0))
    second_share = (d11 * d20 - d01 * d21) / under
    third_share = (d00 * d21 - d01 * d20) / under
    return warp.vec3d(warp.float64(1.0) - second_share - third_share, second_share, third_share)


@warp.func
def _ringed(verts: warp.array(dtype=warp.vec3d), faces: warp.array(dtype=warp.int32),
            ring_starts: warp.array(dtype=warp.int32), ring_faces: warp.array(dtype=warp.int32), face: int,
            point: warp.vec3d):
    """The nearest place to `point` on the found `face` and every face touching its corners (MOTOR's `apart_of` ring
    search: the float32 BVH's face flips between near neighbours, so its face alone made the offset jump): (offset
    point minus place, projector, that face's normal by its winding)."""
    best = warp.float64(1.0e30)
    offset = warp.vec3d()
    bend = warp.mat33d()
    normal = warp.vec3d()
    for corner in range(3):
        vert = faces[3 * face + corner]
        for slot in range(ring_starts[vert], ring_starts[vert + 1]):
            near = ring_faces[slot]
            first = verts[faces[3 * near]]
            second = verts[faces[3 * near + 1]]
            third = verts[faces[3 * near + 2]]
            closest, projector = closest_on_triangle(point, first, second, third)
            apart = point - closest
            length = warp.dot(apart, apart)
            if length < best:
                best = length
                offset = apart
                bend = projector
                normal = warp.normalize(warp.cross(second - first, third - first))
    return offset, bend, normal


@warp.kernel
def unsigned_kernel(meshes: warp.array(dtype=warp.uint64), face_bases: warp.array(dtype=warp.int32),
                    mesh_of: warp.array(dtype=warp.int32), verts: warp.array(dtype=warp.vec3d),
                    faces: warp.array(dtype=warp.int32), ring_starts: warp.array(dtype=warp.int32),
                    ring_faces: warp.array(dtype=warp.int32), points: warp.array(dtype=warp.vec3d),
                    reach: float, found: warp.array(dtype=warp.int32), offsets: warp.array(dtype=warp.vec3d),
                    projectors: warp.array(dtype=warp.mat33d), normals: warp.array(dtype=warp.vec3d)):
    """Per point: its offset off its own mesh (`mesh_of`) within `reach`, the offset's projector and the face's
    normal; `found` 0 where nothing is that near."""
    point = warp.tid()
    mesh = mesh_of[point]
    place = points[point]
    near = warp.vec3(warp.float32(place[0]), warp.float32(place[1]), warp.float32(place[2]))
    query = warp.mesh_query_point_no_sign(meshes[mesh], near, reach)
    if query.result:
        offset, bend, normal = _ringed(verts, faces, ring_starts, ring_faces, face_bases[mesh] + query.face, place)
        found[point] = 1
        offsets[point] = offset
        projectors[point] = bend
        normals[point] = normal
    else:
        found[point] = 0


@warp.kernel
def signed_kernel(mesh: warp.uint64, verts: warp.array(dtype=warp.vec3d), faces: warp.array(dtype=warp.int32),
                  ring_starts: warp.array(dtype=warp.int32), ring_faces: warp.array(dtype=warp.int32),
                  points: warp.array(dtype=warp.vec3d), reach: float, found: warp.array(dtype=warp.int32),
                  offsets: warp.array(dtype=warp.vec3d), projectors: warp.array(dtype=warp.mat33d),
                  inside: warp.array(dtype=warp.int32)):
    """Per point: its offset off a closed mesh within `reach` (the body), the offset's projector, and whether the
    winding number puts it inside (MOTOR's `apart_of` query)."""
    point = warp.tid()
    place = points[point]
    near = warp.vec3(warp.float32(place[0]), warp.float32(place[1]), warp.float32(place[2]))
    query = warp.mesh_query_point_sign_winding_number(mesh, near, reach, 2.0, 0.5)
    if query.result:
        offset, bend, normal = _ringed(verts, faces, ring_starts, ring_faces, query.face, place)
        found[point] = 1
        offsets[point] = offset
        projectors[point] = bend
        inside[point] = warp.where(query.sign < 0.0, 1, 0)
    else:
        found[point] = 0


@warp.func
def _neighbour(near_starts: warp.array(dtype=warp.int32), near_verts: warp.array(dtype=warp.int32), point: int,
               vert: int):
    """Whether `vert` is within `point`'s two rings over the cloth."""
    for slot in range(near_starts[point], near_starts[point + 1]):
        if near_verts[slot] == vert:
            return 1
    return 0


@warp.kernel
def near_face_kernel(mesh: warp.uint64, points: warp.array(dtype=warp.vec3d), faces: warp.array(dtype=warp.int32),
                     face_sheet: warp.array(dtype=warp.int32), point_sheet: warp.array(dtype=warp.int32),
                     near_starts: warp.array(dtype=warp.int32), near_verts: warp.array(dtype=warp.int32),
                     target: int, reach: float, found: warp.array(dtype=warp.int32),
                     closest: warp.array(dtype=warp.vec3d), shares: warp.array(dtype=warp.vec3d)):
    """Per cloth point: its nearest face of sheet `target` within `reach` (on its own sheet, none within its two
    rings), the closest place on it and that place's barycentric shares; `found` the face, -1 where none."""
    point = warp.tid()
    place = points[point]
    spread = warp.vec3(reach, reach, reach)
    near = warp.vec3(warp.float32(place[0]), warp.float32(place[1]), warp.float32(place[2]))
    query = warp.mesh_query_aabb(mesh, near - spread, near + spread)
    face = int(0)
    best = warp.float64(reach) * warp.float64(reach)
    best_face = int(-1)
    best_place = warp.vec3d()
    best_shares = warp.vec3d()
    own = point_sheet[point] == target
    while warp.mesh_query_aabb_next(query, face):
        if face_sheet[face] == target:
            first_vert = faces[3 * face]
            second_vert = faces[3 * face + 1]
            third_vert = faces[3 * face + 2]
            skip = 0
            if own:
                skip = (_neighbour(near_starts, near_verts, point, first_vert)
                        + _neighbour(near_starts, near_verts, point, second_vert)
                        + _neighbour(near_starts, near_verts, point, third_vert))
            if skip == 0:
                first = points[first_vert]
                second = points[second_vert]
                third = points[third_vert]
                spot, bend = closest_on_triangle(place, first, second, third)
                apart = place - spot
                length = warp.dot(apart, apart)
                if length < best:
                    best = length
                    best_face = face
                    best_place = spot
                    best_shares = _shares(spot, first, second, third)
    found[point] = best_face
    closest[point] = best_place
    shares[point] = best_shares


@warp.kernel
def crossing_kernel(mesh: warp.uint64, points: warp.array(dtype=warp.vec3), faces: warp.array(dtype=warp.int32),
                    edges: warp.array(dtype=warp.int32), hits: warp.array(dtype=warp.int32)):
    """Per edge: 1 where it passes through a face of the mesh that holds neither of its ends, away from its ends
    (worn_checks.crossing_edges' count, on Warp)."""
    edge = warp.tid()
    first = edges[2 * edge]
    second = edges[2 * edge + 1]
    start = points[first]
    end = points[second]
    length = warp.length(end - start)
    hits[edge] = 0
    if length > 1.0e-9:
        direction = (end - start) / length
        travelled = float(0.0)
        for step in range(RAY_STEPS):
            query = warp.mesh_query_ray(mesh, start + direction * travelled, direction, length - travelled)
            if not query.result:
                break
            met = travelled + query.t
            own = 0
            for corner in range(3):
                vert = faces[3 * query.face + corner]
                if vert == first or vert == second:
                    own = 1
            if own == 0 and met > EDGE_EPSILON and met < length - EDGE_EPSILON:
                hits[edge] = 1
                break
            travelled = warp.max(met, travelled) + EDGE_EPSILON


@warp.kernel
def outer_kernel(mesh: warp.uint64, starts: warp.array(dtype=warp.vec3), directions: warp.array(dtype=warp.vec3),
                 reach: float, covered: warp.array(dtype=warp.int32)):
    """Per face: 1 where a ray out from its middle along its outward normal meets the mesh within `reach`."""
    face = warp.tid()
    query = warp.mesh_query_ray(mesh, starts[face], directions[face], reach)
    covered[face] = warp.where(query.result, 1, 0)


def rings(faces, count):
    """Each of `count` vertices' faces (`faces` faces x 3) as (starts count + 1, faces), int32: `_ringed`'s rings.
    (MOTOR fit/_skin.py, MIT.)"""
    faces = np.asarray(faces, dtype=np.int64).reshape(-1, 3)
    order = np.argsort(faces.ravel(), kind="stable")
    starts = np.searchsorted(faces.ravel()[order], np.arange(count + 1))
    return starts.astype(np.int32), (order // 3).astype(np.int32)
