"""The checks a worn garment must pass (#223 garment foundation, build step 1): each gate measured on plain arrays
(points in metres, y up, the floor at 0; faces as point numbers), so the same gate judges a Newton run's sim mesh, a
drawn mesh exported from Blender, a garment picture's alpha or a built body. Meshes come in welded (one point per
place: a glTF's seam copies merged first, `welded`), and every sampled gate uses a fixed seed.

The gates and what turns each red (`TARGETS`, `judged`):

- **self crossings** (`crossing_edges` of a mesh against itself): edges passing through a face of the same garment
  that shares no point with them; a few hundred at most (SELF_MOST).
- **layer crossings** (`crossing_edges` of one garment against another): none.
- **inner cloth outside** (`outside_share`): an inner garment's points lying under the outer garment's cloth (within
  COVER_NEAR_M of its guide surface, over RIM_KEEP_M from its rims) whose ray out along the guide's normal meets no
  outer face within OUT_REACH_M; none.
- **tears** (`stretched_share`, `tiny_faces`): faces stretched past STRETCH_MOST times their rest under TORN_SHARE_MOST
  of all, and no face at rest under TINY_SHARE of its reference area.
- **open edge** (`open_edge_m`): a drawn garment open only at its sheet's rims, within OPEN_EXTRA_MOST_M.
- **walls and thickness** (`walls`): rays from the sheet into the drawn mesh meet one solid wall (two surfaces) and the
  stack is the fabric's thickness within THICK_KEEP_M.
- **sleeve to side** (`sleeve_gap`): on a garment picture's alpha the gap between sleeve and side opens no more than
  GAP_OPEN_MOST_M below the armpit and is GAP_WIDE_LEAST_M wide GAP_BELOW_M lower.
- **underarm squeeze** (`underarm_squeeze`): the share of underarm faces (arm share 0.2 to 0.8) squeezed under half
  their rest area in the walk no higher than the rest's, their 5th-percentile area ratio at least SQUEEZE_P5_LEAST.
- **neck** (`neck`): chin to the shoulder's top NECK_OUT_M out at most NECK_GAP_MOST_M, the column from the chin down
  to where the body is NECK_BASE_WIDTH_M wide at most NECK_COLUMN_MOST_M.
- **hem** (`hem_heights`, `ring_heights`): each trouser leg's median hem at least HEM_UNDER_TOP_M below the drawn shoe's
  top at rest and below the body's ring at the shoe's top in every walk frame.
- **forearm in its sleeve** (`forearm_bare`): no forearm skin point whose ray out meets no garment within
  SLEEVE_REACH_M.

Run on saved outputs: `python -m tools.characters.generated.worn_checks run <run.npz> <out.json>` (the sim gates
over a Newton run, one summary line). Test: `test_each_cloth_gate_turns_red_on_its_own_fault.py`.
"""
import numpy as np
import trimesh
from scipy.spatial import cKDTree

from tools.characters.generated.cloth_mesh import areas, rims

SELF_MOST = 300
STRETCH_MOST = 2.0
TORN_SHARE_MOST = 0.001
TINY_SHARE = 0.01
OPEN_EXTRA_MOST_M = 0.1
COVER_NEAR_M = 0.04
RIM_KEEP_M = 0.03
OUT_REACH_M = 0.05
WALL_JOIN_M = 0.006  # a next surface within this of the last is the same stack (one fabric, its lining, a fold)
WALL_START_M = 0.015  # the walls ray starts this far out of the sheet
THICK_KEEP_M = 0.0003
THICK_MOST_M = 0.004  # with no fabric thickness given: melton's upper end
TWO_WALLS_LEAST = 0.95
RIM_NEAR_M = 0.03
BODY_FAR_M = 0.08
GAP_OPEN_MOST_M = 0.03
GAP_BELOW_M = 0.06
GAP_WIDE_LEAST_M = 0.03
UNDERARM = (0.2, 0.8)
SQUEEZED = 0.5
SQUEEZE_P5_LEAST = 0.55
ARM_BONES = ("LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand")
NECK_OUT_M = 0.10
NECK_BAND_M = 0.005
NECK_BASE_WIDTH_M = 0.20
NECK_GAP_MOST_M = 0.04
NECK_COLUMN_MOST_M = 0.04
HEM_UNDER_TOP_M = 0.02
RING_BAND_M = 0.005
SLEEVE_REACH_M = 0.15
FOREARM_LEAST = 0.6  # a skin point this much on a forearm bone
SEED = 0

TARGETS = {  # gate: (limit, "most" or "least")
    "self_crossing_edges": (SELF_MOST, "most"),
    "layer_crossing_edges": (0, "most"),
    "inner_outside_share": (0.0, "most"),
    "stretched_share": (TORN_SHARE_MOST, "most"),
    "tiny_faces": (0, "most"),
    "open_edge_extra_m": (OPEN_EXTRA_MOST_M, "most"),
    "two_walls_share": (TWO_WALLS_LEAST, "least"),
    "thickness_miss_m": (THICK_KEEP_M, "most"),
    "gap_opens_below_armpit_m": (GAP_OPEN_MOST_M, "most"),
    "gap_wide_below_m": (GAP_WIDE_LEAST_M, "least"),
    "underarm_squeezed_over_rest": (0.0, "most"),
    "underarm_area_p5": (SQUEEZE_P5_LEAST, "least"),
    "chin_to_shoulder_m": (NECK_GAP_MOST_M, "most"),
    "neck_column_m": (NECK_COLUMN_MOST_M, "most"),
    "hem_over_shoe_top_m": (-HEM_UNDER_TOP_M, "most"),
    "hem_over_ring_m": (0.0, "most"),
    "forearm_bare_share": (0.0, "most"),
}


def judged(gate, value):
    """'green' when `value` keeps `gate`'s limit (TARGETS), else 'red'."""
    limit, side = TARGETS[gate]
    return "green" if (value <= limit if side == "most" else value >= limit) else "red"


def welded(points, faces, at=1e-6):
    """(points, faces, into): coincident points (a glTF's seam copies) made one, faces losing a corner dropped; `into`
    maps each given point to its welded one, so another frame of the same mesh welds as `frame[first]` where
    `first` is each welded point's first given point."""
    _, first, into = np.unique(np.round(points / at).astype(np.int64), axis=0, return_index=True,
                               return_inverse=True)
    into = into.ravel()
    faces = into[faces]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    return points[first], faces, into


def unique_edges(faces):
    """Each edge once, its two point numbers sorted."""
    return np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)


def crossing_edges(points, faces, target_points=None, target_faces=None):
    """How many of the mesh's edges pass through a face of the target (the mesh itself when none is given; a face
    met only at the edge's own ends never counts)."""
    own = target_points is None
    target = trimesh.Trimesh(points if own else target_points, faces if own else target_faces, process=False)
    edges = unique_edges(faces)
    start, end = points[edges[:, 0]], points[edges[:, 1]]
    length = np.linalg.norm(end - start, axis=1)
    keep = length > 1e-9
    edges, start, length = edges[keep], start[keep], length[keep]
    direction = (end[keep] - start) / length[:, None]
    places, ray, _ = target.ray.intersects_location(start, direction, multiple_hits=True)
    along = np.einsum("ij,ij->i", places - start[ray], direction[ray])
    inside = (along > 1e-6) & (along < length[ray] - 1e-6)
    return int(np.unique(ray[inside]).size)


def open_edge_m(points, faces):
    """The length of the mesh's open edge (edges used by one face), metres."""
    return float(sum(np.linalg.norm(points[loop] - points[np.roll(loop, -1)], axis=1).sum() for loop in
                     map(np.asarray, rims(faces))))


def stretched_share(rest, now, faces, most=STRETCH_MOST):
    """The share of faces whose longest edge stretch from `rest` to `now` passes `most` times."""
    def lengths(points):
        return np.stack([np.linalg.norm(points[faces[:, a]] - points[faces[:, b]], axis=1)
                         for a, b in ((0, 1), (1, 2), (2, 0))], 1)
    return float(((lengths(now) / np.maximum(lengths(rest), 1e-9)).max(1) > most).mean())


def tiny_faces(rest, faces, reference, least=TINY_SHARE):
    """How many faces at `rest` have under `least` of their area on `reference` (the same faces' made shape)."""
    return int((areas(rest, faces) < least * areas(reference, faces)).sum())


def rim_distance(points, faces, at):
    """Each of `at`'s distance to the nearest rim point of (points, faces) (inf when it has no rim)."""
    loops = rims(faces)
    if not loops:
        return np.full(len(at), np.inf)
    return cKDTree(points[np.unique(np.concatenate(loops))]).query(at)[0]


def vertex_normals(points, faces):
    """Each point's area-weighted normal (unit; zero where no face meets it)."""
    face = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    summed = np.zeros_like(points)
    for corner in range(3):
        np.add.at(summed, faces[:, corner], face)
    return summed / np.maximum(np.linalg.norm(summed, axis=1, keepdims=True), 1e-12)


def outside_share(inner_points, outer_points, outer_faces, guide_points=None, guide_faces=None, every=3):
    """The share of an inner garment's points lying under the outer one's cloth (every `every`-th point within
    COVER_NEAR_M of the guide surface and over RIM_KEEP_M from its rims) whose ray out along the guide's normal meets
    no outer face within OUT_REACH_M. The guide is the outer garment's sheet (its sim mesh), the outer mesh itself when
    none is given. (share, covered points)."""
    if guide_points is None:
        guide_points, guide_faces = outer_points, outer_faces
    sample = inner_points[::every]
    near, nearest = cKDTree(guide_points).query(sample)
    covered = (near < COVER_NEAR_M) & (rim_distance(guide_points, guide_faces, guide_points[nearest]) > RIM_KEEP_M)
    if not covered.any():
        return 0.0, 0
    start = sample[covered]
    normal = vertex_normals(guide_points, guide_faces)[nearest[covered]]
    places, ray, _ = trimesh.Trimesh(outer_points, outer_faces, process=False).ray.intersects_location(
        start + normal * 1e-5, normal, multiple_hits=True)
    along = np.einsum("ij,ij->i", places - start[ray], normal[ray])
    hits = np.bincount(ray[along < OUT_REACH_M], minlength=len(start))
    return float((hits == 0).mean()), int(len(start))


def walls(drawn_points, drawn_faces, sheet_points, sheet_faces):
    """Rays from WALL_START_M out of each sheet point back in along its normal through the drawn mesh: the surfaces of
    the first stack each meets (a next surface within WALL_JOIN_M of the last joins it) and the stack's depth.
    {two_walls_share, walls (count of rays by surfaces met), thickness_m [p25, p50, p75, p95] over the body (over
    BODY_FAR_M from the sheet's rims) and within RIM_NEAR_M of them}."""
    normal = vertex_normals(sheet_points, sheet_faces)
    start = sheet_points + normal * WALL_START_M
    places, ray, _ = trimesh.Trimesh(drawn_points, drawn_faces, process=False).ray.intersects_location(
        start, -normal, multiple_hits=True)
    depth = np.einsum("ij,ij->i", places - start[ray], -normal[ray]) - WALL_START_M
    order = np.lexsort((depth, ray))
    ray, depth = ray[order], depth[order]
    first = np.full(len(sheet_points), np.nan)
    last = np.full(len(sheet_points), np.nan)
    count = np.zeros(len(sheet_points), int)
    for point, here in zip(ray, depth):
        if np.isnan(first[point]):
            first[point] = last[point] = here
            count[point] = 1
        elif here - last[point] < WALL_JOIN_M:
            last[point] = here
            count[point] += 1
    met = count > 0
    stack = last - first
    away = rim_distance(sheet_points, sheet_faces, sheet_points)

    def spread(chosen):
        values = stack[chosen & met]
        return [round(float(value), 4) for value in np.percentile(values, [25, 50, 75, 95])] if len(values) else None
    return {"two_walls_share": float((count[met] == 2).mean()) if met.any() else 0.0,
            "walls": np.bincount(count[met], minlength=5)[:8].tolist(),
            "thickness_body_m": spread(away > BODY_FAR_M), "thickness_rim_m": spread(away < RIM_NEAR_M)}


def thickness_miss(figures, thickness_m=None):
    """How far the drawn stack's median over the body lies past the fabric's thickness (past THICK_MOST_M when the
    fabric names none), metres."""
    return float(figures["thickness_body_m"][1] - (THICK_MOST_M if thickness_m is None else thickness_m))


def sleeve_gap(alpha, metres_per_px, armpit_row):
    """Each side's gap between sleeve and side on a picture's alpha (bool, rows down), against the armpit's row:
    {"left"/"right": {opens_below_armpit_m (where the first row with two pieces of garment on that side lies under
    the armpit; inf when it never opens), wide_below_m (the gap's width GAP_BELOW_M under that)}}."""
    columns = np.flatnonzero(alpha.any(0))
    middle = (columns[0] + columns[-1]) // 2
    found = {}
    for side, half in (("right", alpha[:, middle:]), ("left", alpha[:, :middle][:, ::-1])):
        opening, wide = None, 0.0
        for row in range(int(armpit_row) - int(0.1 / metres_per_px), half.shape[0]):
            filled = np.flatnonzero(half[max(row, 0)])
            if len(filled) and (np.diff(filled) > 1).any():
                opening = max(row, 0)
                break
        if opening is not None:
            below = min(opening + int(round(GAP_BELOW_M / metres_per_px)), half.shape[0] - 1)
            jumps = np.diff(np.flatnonzero(half[below]))
            wide = float((jumps.max() - 1) * metres_per_px) if len(jumps) and jumps.max() > 1 else 0.0
        found[side] = {"opens_below_armpit_m": np.inf if opening is None else float((opening - armpit_row)
                                                                                    * metres_per_px),
                       "wide_below_m": wide}
    return found


def arm_share(weights, names):
    """Each cloth point's skin weight on the arm bones (ARM_BONES)."""
    names = [str(name) for name in names]
    return weights[:, [names.index(bone) for bone in ARM_BONES]].sum(1)


def underarm_squeeze(rest, frames, faces, share):
    """Underarm faces (a corner's arm share within UNDERARM) against the rest over the frames: {underarm_squeezed,
    rest_squeezed (shares of face-frames under SQUEEZED of their rest area), underarm_area_p5, rest_area_p5}."""
    mixed = ((share > UNDERARM[0]) & (share < UNDERARM[1]))[faces].any(1)
    ratio = np.stack([areas(frame, faces) for frame in frames]) / np.maximum(areas(rest, faces), 1e-12)
    return {"underarm_squeezed": float((ratio[:, mixed] < SQUEEZED).mean()),
            "rest_squeezed": float((ratio[:, ~mixed] < SQUEEZED).mean()),
            "underarm_area_p5": float(np.percentile(ratio[:, mixed], 5)),
            "rest_area_p5": float(np.percentile(ratio[:, ~mixed], 5))}


def neck(points, chin):
    """{chin_to_shoulder_m (the chin's height `chin`, body.npz's `chin_level`, over the body's top NECK_OUT_M out each
    side, both sides' mean), neck_column_m (the chin over the highest band under it where the body is
    NECK_BASE_WIDTH_M wide)} of a body in its bind (x across, y up)."""
    tops = [points[(np.abs(points[:, 0] - side * NECK_OUT_M) < NECK_BAND_M) & (points[:, 1] < chin), 1]
            for side in (1, -1)]
    shoulder = float(np.mean([column.max() for column in tops]))
    under = points[(points[:, 1] < chin) & (points[:, 1] > chin - 0.2)]
    rows = np.floor((chin - under[:, 1]) / NECK_BAND_M).astype(int)
    wide = [row for row in np.unique(rows) if np.ptp(under[rows == row, 0]) >= NECK_BASE_WIDTH_M]
    return {"chin_to_shoulder_m": float(chin - shoulder), "neck_column_m": float(min(wide) * NECK_BAND_M) if wide
            else np.inf}


def hem_loops(points, faces, count=2):
    """The `count` lowest rims of a garment (a trouser's two hems), lowest first, each its point numbers."""
    loops = [np.asarray(loop) for loop in rims(faces)]
    return sorted(loops, key=lambda loop: points[loop, 1].mean())[:count]


def ring_points(body_points, side, height, band=RING_BAND_M):
    """The body's skin points within `band` of `height` on one leg (x's sign `side`): the ring round the leg there."""
    return np.flatnonzero((np.abs(body_points[:, 1] - height) < band) & (np.sign(body_points[:, 0]) == side))


def hem_over(hem, ring, cloth_frames, body_frames):
    """Each frame's median hem height over the ring's mean height (hem: point numbers on the cloth, ring: on the
    body), metres."""
    return np.array([np.median(cloth[hem, 1]) - body[ring, 1].mean() for cloth, body in zip(cloth_frames,
                                                                                               body_frames)])


def forearm_bare(body_points, body_faces, forearm, garments):
    """The share of forearm skin points (`forearm` their point numbers) whose ray out along the skin's normal meets no
    garment (a list of (points, faces)) within SLEEVE_REACH_M."""
    normal = vertex_normals(body_points, body_faces)[forearm]
    start = body_points[forearm] + normal * 1e-4
    covered = np.zeros(len(forearm), bool)
    for points, faces in garments:
        places, ray, _ = trimesh.Trimesh(points, faces, process=False).ray.intersects_location(
            start, normal, multiple_hits=False)
        near = np.linalg.norm(places - start[ray], axis=1) < SLEEVE_REACH_M
        covered[ray[near]] = True
    return float((~covered).mean())
