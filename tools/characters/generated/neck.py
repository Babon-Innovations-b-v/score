"""The neck: where SOMA's head, registered onto the head model, meets SOMA's own neck, and the skin's colour across
that join (#223 neck66, 2026-12-06; owner: "neck still a lil fucked up, like cant u just wipe the neck code and start
fresh there").

The body is one mesh, so the head and the neck share every point along the join: the join cannot open. What could
break there, and did on a, is its form and its colour:
- the form: the registration lays the head region on the head model's skin up to SOMA's jaw ring, and the band under
  it was filled by a uniform-weight bi-harmonic solve held at the ring, so the ring kept the registration's own turn
  (a's jaw ring turned 32 degrees across at the throat at the median, SOMA's own 20) and drew a shading line under the
  chin. `joined` lays the band and the head's skin within JOIN_M over the ring again as one smooth move: the move off
  the band's reference (laid less reference) solved bi-harmonically with the cotangent Laplacian over that zone (its
  own geometry, never the mesh's connectivity: uniform weights drew the refined mesh's fans as streaks), held as laid
  round it, so its points, normals and SOMA's own skin weights run on across the ring.
- the colour: the paint is the photo where it saw the skin and, where it did not, the person's own skin continued
  from it (`SkinField`): one smooth field over the painted points, its data the photo's colour where it was seen, the
  body's skin tone wherever the paint is not drawn (its alpha 0: under the neck ring, the hair over a bare jaw), so the
  paint meets the tone under it with no step and the photo's edge with no band. (SkinFill, the seen skin's broad colour
  spread by distance toward its median, laid a's pale chin V and a pale ring round her lids where the photo is left
  out: 25 sRGB levels off the photo at the chin's edge.) The paint's alpha is the head's share (`share`): whole over
  the jaw ring, none under the neck ring, the cotangent harmonic fill between, and the photo is worn only where that
  share is near whole (`photo_kept`: the camera sees the throat just under the chin's outline, and the photo's
  under-chin shade lay across a's throat as a thin line).
- the chin: the head model's skin under the chin lies lower than SOMA's jaw ring at the throat (a's 30 mm), and the
  ring held where the similarities started it kept the skin under the chin from reaching it, so the menton's pull drew
  the chin down to a point over a shelf (its outline from the front a V 14 mm shallower than the model's U, a hard
  edge with a spike under it). `jaw_places` lays each jaw ring point the head model's skin lies under on that skin.
`join_turns` measures the join: how sharply the surface turns across the jaw ring.
"""
import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import csgraph
from scipy.sparse import linalg as splinalg
from scipy.spatial import cKDTree

from tools.characters.maker.prop_rig import cotangent_laplacian

JOIN_M = 0.015  # m of the head's skin over its jaw ring laid again with the band (a's crease: within a facet or two)
FIELD_M = 0.004  # m: the skin field follows the photo's colour smoothed over this (its pores and lashes stay out)
FIELD_SEEN_LEAST = 96  # points the photo must see well (share over FIELD_SEEN) before a field is made from them
FIELD_SEEN = 0.9
FIELD_HOLD = 1e-4  # the seen colours' median's weight against the data's (each up to 1): an island the photo never saw
FIELD_NEAREST = 4  # points a query reads the field off, by inverse distance
JAW_DROP_M = 0.05  # m: the most a jaw ring point is laid down onto the head model's skin under the chin
JAW_UNDER = 0.5  # the least a face of the head model's skin must face down (its normal on -up) to be under the chin
PHOTO_KEPT = (0.8, 1.0)  # the head's share over which the photo may be worn, eased in up to whole (`photo_kept`)


def zone_of(points, faces, masks, reach=JOIN_M):
    """The points laid again at the join: the band (neither `masks["head"]` nor `masks["held"]`) and the head's points
    within `reach` of it along the surface, never a bag's (`masks["eye"]`, `masks["mouth"]`)."""
    band = ~masks["head"] & ~masks["held"]
    if reach <= 0:
        return band
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    lengths = np.linalg.norm(points[pairs[:, 0]] - points[pairs[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (pairs[:, 0], pairs[:, 1])), shape=(len(points), len(points)))
    start = np.flatnonzero(band)
    distance = csgraph.dijkstra(graph, directed=False, indices=start, limit=reach, min_only=True)
    bags = masks["eye"] | masks["mouth"]
    return band | (masks["head"] & (distance <= reach) & ~bags)


def jaw_places(points, target, up, reach=JAW_DROP_M):
    """Where the jaw ring's `points` are held in the registration: each laid down along -`up` onto the head model's
    skin (`target`) where the first face that way within `reach` faces down (the skin under the chin, over its
    throat), every other one where it is."""
    points, up = np.asarray(points, float), np.asarray(up, float) / np.linalg.norm(up)
    places = points.copy()
    hits, rays, triangles = target.ray.intersects_location(points, np.tile(-up, (len(points), 1)))
    if not len(hits):
        return places
    depth = (points[rays] - hits) @ up
    order = np.lexsort((depth, rays))
    first = order[np.r_[True, np.diff(rays[order]) > 0]]
    under = (depth[first] <= reach) & (target.face_normals[triangles[first]] @ -up > JAW_UNDER)
    places[rays[first][under]] = hits[first][under]
    return places


def joined(reference, laid, faces, masks, reach=JOIN_M):
    """`laid` with its join (`zone_of` over `reach`) laid again: the move off `reference` (laid less reference: SOMA's
    mean laid on the neck under the band, `head_fit.unsheared`'s) over the zone solved bi-harmonically, the cotangent
    Laplacian over the lumped mass squared (L M^-1 L on the reference), every other point's move held as laid: the
    head region's registered move over it, none on SOMA's neck under the neck ring. The points."""
    reference = np.asarray(reference, float)
    free = np.flatnonzero(zone_of(reference, faces, masks, reach))
    if not len(free):
        return np.asarray(laid, float).copy()
    laplacian, mass = cotangent_laplacian(reference, faces)
    squared = (laplacian @ sparse.diags(1.0 / mass) @ laplacian).tocsr()
    held = np.setdiff1d(np.arange(len(reference)), free)
    move = np.asarray(laid, float) - reference
    solve = splinalg.factorized(squared[free][:, free].tocsc())
    right = -(squared[free][:, held] @ move[held])
    move[free] = np.column_stack([solve(np.ascontiguousarray(right[:, axis])) for axis in range(3)])
    return reference + move


def share(points, faces, masks):
    """Each point's share of the head's paint: 1 on `masks["head"]`, 0 on `masks["held"]` (under the neck ring),
    between them across the band the cotangent harmonic fill of the two."""
    band = ~masks["head"] & ~masks["held"]
    value = masks["head"].astype(float)
    free = np.flatnonzero(band)
    if not len(free):
        return value
    laplacian, _ = cotangent_laplacian(np.asarray(points, float), faces)
    held = np.flatnonzero(~band)
    value[free] = splinalg.spsolve(laplacian[free][:, free].tocsc(), -(laplacian[free][:, held] @ value[held]))
    return np.clip(value, 0.0, 1.0)


def photo_kept(head_share, kept=PHOTO_KEPT):
    """Each point's most of the photo: none where the head's paint share is under `kept`'s low end, all over its high
    end, smooth between. The camera sees the throat just under the chin's outline, so the fitted face's outline grown
    there (`body.PhotoView.face_region`) laid the photo's under-chin shade across a's throat as a thin dark and light
    line (6 and 10 sRGB levels off the skin round it)."""
    share = np.clip((np.asarray(head_share, float) - kept[0]) / (kept[1] - kept[0]), 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


class SkinField:
    """The person's own skin colour (linear) over the painted points: the photo's `colours` where it saw them (each
    by its `seen` share), smoothed over FIELD_M, continued harmonically where it did not, and the body's `tone`
    (linear) on every point the paint is not drawn on (not `painted`) that a painted face touches: minimise
    sum M s |c - colour|^2 + FIELD_M^2 c' (-L) c over the painted points (M the lumped mass, L the cotangent
    Laplacian), the tone held. `at` reads it anywhere by inverse distance off its FIELD_NEAREST nearest points."""

    def __init__(self, points, faces, colours, seen, painted, tone):
        points, colours, seen = np.asarray(points, float), np.asarray(colours, float), np.asarray(seen, float)
        if (seen[painted] > FIELD_SEEN).sum() < FIELD_SEEN_LEAST:
            raise ValueError("the photo saw too little of the body's face to continue its skin from")
        touched = faces[painted[faces].any(1)]
        used = np.unique(touched)
        local = np.full(len(points), -1)
        local[used] = np.arange(len(used))
        laplacian, mass = cotangent_laplacian(points[used], local[touched])
        free = painted[used]
        free_ids, held_ids = np.flatnonzero(free), np.flatnonzero(~free)
        data = mass * np.clip(seen[used], 0.0, 1.0)
        median = np.median(colours[used][seen[used] > FIELD_SEEN], axis=0)
        system = sparse.diags(data + FIELD_HOLD * mass) - FIELD_M ** 2 * laplacian
        known = np.tile(np.asarray(tone, float), (len(held_ids), 1))
        right = (data[:, None] * colours[used] + FIELD_HOLD * mass[:, None] * median)[free_ids] \
            - system[free_ids][:, held_ids] @ known
        solve = splinalg.factorized(system[free_ids][:, free_ids].tocsc())
        field = np.empty((len(used), 3))
        field[held_ids] = known
        field[free_ids] = np.column_stack([solve(np.ascontiguousarray(right[:, axis])) for axis in range(3)])
        self.points, self.colours = points[used], field
        self.tree = cKDTree(self.points)

    def at(self, queries):
        """The field's linear colour at `queries` (any places near the body)."""
        distance, nearest = self.tree.query(np.asarray(queries, float), FIELD_NEAREST, workers=-1)
        weight = 1.0 / np.maximum(distance, 1e-6)
        return np.einsum("pk,pkc->pc", weight, self.colours[nearest]) / weight.sum(1, keepdims=True)


def join_turns(points, faces, masks):
    """How sharply the surface turns across the join: the angle (degrees) between the normals of each pair of faces
    meeting along the jaw ring (one wholly on `masks["head"]`, the other not, neither in a bag), at its median and its
    90th percentile."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    pairs = mesh.face_adjacency
    head = masks["head"][faces].all(1)
    bags = (masks["eye"] | masks["mouth"])[faces].any(1)
    across = (head[pairs[:, 0]] != head[pairs[:, 1]]) & ~bags[pairs].any(1)
    angles = np.degrees(mesh.face_adjacency_angles[across])
    return np.round(np.percentile(angles, [50, 90]), 1).tolist() if len(angles) else [0.0, 0.0]
