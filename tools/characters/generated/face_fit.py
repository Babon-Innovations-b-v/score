"""The face fitted to the close-up photo (#223, the head's first pass): ICT-FaceKit's face (MIT, `../face/ict.py`)
solved by least squares on MediaPipe's 478 points of the close-up (`marks.py`, Apache-2.0) for its identity, its
expression and a pinhole camera, then laid in the head model's frame. The photo is the one input that resolves the
lids, the lips and the irises (2048 pixels, an iris some 60 across); TRELLIS.2's head never drives them (its lid
openings and lip seam re-found on a blurred sheet missed the photo's by 4 to 12 pixels, #223 face45).

    python -m tools.characters.generated.face_fit <head out> <close-up photo> <marks.json> [--overlay <png>]

The solve (`solved`), on the processor in under a minute:
- the camera: a rotation, a translation and one focal length in pixels (held near FOCAL_PRIOR of the photo's width,
  within FOCAL_RANGE), its centre the photo's;
- the identity: ICT's first IDENTITIES modes, held to its mean by IDENTITY_PULL;
- the expression: EXPRESSIONS (ICT's ARKit shapes a resting face holds: the lids, the jaw and the lips; never a puffed
  cheek, a sneer or the eyes' looks), 0 to 1, held to none by EXPRESSION_PULL;
- each eyeball turned about its middle (two angles, within GAZE_MOST).
Its terms: the features (`FEATURES`: the brows, the nose, the eyes' and the mouth's corners, point to point), the
lid margins and the lips' outer and inner lines (`CONTOURS`: each MediaPipe point to its ICT chain, `CHAINS`, as
projected and smoothed, CONTOUR_WEIGHT) and each iris's middle and radius (the eyeball's ring at ICT's iris edge in
its UV, `face.IRIS_UV`, IRIS_WEIGHT). Its measure (`contour_errors`) is each region's MediaPipe points off the
projected line, in the photo's pixels.

`laid` lays the solved face in the head model's frame: its turn the camera's (the head model looks down its own z, as
the close-up's camera does), its scale and place by trimmed closest points of its narrow face onto the head model's
skin (TRELLIS.2's head kept only for the face's size and depth, which one photo cannot see).

Writes <head out>/face/face.npz (the fitted ICT points in the head model's units and frame, the camera, the solve)
and face.json (its measures).
"""
import argparse
import heapq
import json
import pathlib

import numpy as np
import trimesh
from PIL import Image, ImageDraw
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

from tools.characters.generated import eyes as eyes_step
from tools.characters.generated import head_swap

face_module, ict = eyes_step.face_modules()

CM = 0.01  # ICT's units are centimetres
IDENTITIES = 60
IDENTITY_PULL = 10.0  # pixels' worth per unit of an identity mode
EXPRESSION_PULL = 5.0
FOCAL_PULL = 5.0  # pixels' worth per unit of the focal length's log off its prior
FOCAL_PRIOR = 2.44  # the focal length over the photo's width (some 85 mm on a full frame)
FOCAL_RANGE = (0.5, 10.0)
GAZE_MOST = 0.5  # radians either way
CONTOUR_WEIGHT = 2.0
IRIS_WEIGHT = 2.0
CHAIN_SMOOTH = 2  # rounds of 1-2-1 smoothing along a projected chain (the mesh's zigzag between ICT's landmarks)
EXPRESSIONS = ("eyeBlink", "eyeWide", "eyeSquint", "jawOpen", "mouthClose", "mouthPress", "mouthRoll", "mouthShrug",
               "mouthSmile", "mouthFrown", "mouthStretch", "mouthLowerDown", "mouthUpperUp", "browDown", "browInnerUp",
               "browOuterUp")
# MediaPipe's contours, the subject's right (the picture's left) first; each lid from its inner corner out, each lip
# line from the subject's right corner.
CONTOURS = {
    "lid_upper_right": [133, 173, 157, 158, 159, 160, 161, 246, 33],
    "lid_lower_right": [133, 155, 154, 153, 145, 144, 163, 7, 33],
    "lid_upper_left": [362, 398, 384, 385, 386, 387, 388, 466, 263],
    "lid_lower_left": [362, 382, 381, 380, 374, 373, 390, 249, 263],
    "lip_outer_upper": [61, 185, 40, 39, 37, 0, 267, 269, 270, 409, 291],
    "lip_outer_lower": [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291],
    "lip_inner_upper": [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308],
    "lip_inner_lower": [78, 95, 88, 178, 87, 14, 317, 402, 318, 324, 308],
}
# The same lines on ICT through its 68 landmarks (iBUG's order), the same ends.
CHAIN_MARKS = {
    "lid_upper_right": [39, 38, 37, 36], "lid_lower_right": [39, 40, 41, 36],
    "lid_upper_left": [42, 43, 44, 45], "lid_lower_left": [42, 47, 46, 45],
    "lip_outer_upper": [48, 49, 50, 51, 52, 53, 54], "lip_outer_lower": [48, 59, 58, 57, 56, 55, 54],
    "lip_inner_upper": [60, 61, 62, 63, 64], "lip_inner_lower": [60, 67, 66, 65, 64],
}
REGIONS = {"lid_upper": ("lid_upper_right", "lid_upper_left"), "lid_lower": ("lid_lower_right", "lid_lower_left"),
           "lip_outer": ("lip_outer_upper", "lip_outer_lower"), "lip_inner": ("lip_inner_upper", "lip_inner_lower")}
# iBUG landmark -> MediaPipe point, for the features (never the jaw's: a silhouette, no point of the face).
FEATURES = {17: 70, 18: 63, 19: 105, 20: 66, 21: 107, 22: 336, 23: 296, 24: 334, 25: 293, 26: 300, 27: 168, 28: 197,
            29: 5, 30: 4, 31: 98, 32: 97, 33: 2, 34: 326, 35: 327, 36: 33, 39: 133, 42: 362, 45: 263, 48: 61, 54: 291,
            51: 0, 57: 17}
IRISES = ([468, 469, 470, 471, 472], [473, 474, 475, 476, 477])  # the subject's right, then left: middle, then edge
SIDES = ("right", "left")  # the subject's, as ICT's pieces name them
FACE_LAST = ict.PIECES["face"][1]
NARROW_KEEP = 0.8  # of the narrow face's points, the closest share fits the scale and place each round
LAY_ROUNDS = 30
LAY_SAMPLES = 3000
LIP_SAMPLES = 41  # points along the lips' seam
WET_REACH_M = 0.0015  # the wet line's strip is about this wide
IRIS_SPAN = (0.4, 0.95)  # of a photo iris's radius: its colour read between (the pupil inside, the limbus outside)
IRIS_KEEP = (0.1, 0.85)  # lightness quantiles of the iris's pixels kept (lashes and the pupil's edge, highlights off)


def face_graph(neutral, triangles):
    """The face piece's edges as {point: {neighbour: length}}."""
    face = triangles[(triangles <= FACE_LAST).all(1)]
    graph = {}
    for start, end in np.concatenate([face[:, [0, 1]], face[:, [1, 2]], face[:, [2, 0]]]):
        length = float(np.linalg.norm(neutral[start] - neutral[end]))
        graph.setdefault(int(start), {})[int(end)] = length
        graph.setdefault(int(end), {})[int(start)] = length
    return graph


def shortest_path(graph, start, goal):
    """The points along the shortest edge path from `start` to `goal` (Dijkstra), both ends included."""
    distance, previous, heap = {start: 0.0}, {}, [(0.0, start)]
    while heap:
        reached, point = heapq.heappop(heap)
        if point == goal:
            break
        if reached > distance[point]:
            continue
        for neighbour, length in graph[point].items():
            if reached + length < distance.get(neighbour, np.inf):
                distance[neighbour], previous[neighbour] = reached + length, point
                heapq.heappush(heap, (reached + length, neighbour))
    path = [goal]
    while path[-1] != start:
        path.append(previous[path[-1]])
    return path[::-1]


def chains_of(model):
    """Each contour's ICT points (`CHAIN_MARKS` joined by shortest edge paths over the face piece)."""
    graph = face_graph(model["neutral"], model["triangles"])
    landmarks = model["landmarks"]
    chains = {}
    for name, marks in CHAIN_MARKS.items():
        chain = [int(landmarks[marks[0]])]
        for start, goal in zip(marks[:-1], marks[1:]):
            chain += shortest_path(graph, int(landmarks[start]), int(landmarks[goal]))[1:]
        chains[name] = np.array(chain)
    return chains


def eyeball_rings(model):
    """Per eye (`SIDES`): {all: its eyeball's points, ring: those on its iris's edge (its UV's `face.IRIS_UV` out
    from the middle), out: each of its points' distance out from its UV's middle}."""
    rings = []
    for side in SIDES:
        first, last = ict.PIECES[f"eyeball_{side}"]
        triangles = model["triangles"]
        rows = np.flatnonzero(((triangles >= first) & (triangles <= last)).all(1))
        out = np.linalg.norm(face_module.corner_values(triangles[rows] - first, model["uvs"][model["corners"][rows]],
                                                       last - first + 1) - 0.5, axis=1)
        points = np.arange(first, last + 1)
        rings.append({"all": points, "ring": points[np.abs(out - face_module.IRIS_UV) < 0.01], "out": out})
    return rings


class Basis:
    """ICT's model on the points the solve reads (the landmarks, the chains, the iris rings) and each eyeball's middle
    as one more point each, in metres: the neutral, the identity modes and the kept expressions."""

    def __init__(self, model):
        self.chains, self.eyes = chains_of(model), eyeball_rings(model)
        names = [str(name) for name in model["expression_names"]]
        self.expressions = np.array([index for index, name in enumerate(names) if name.startswith(EXPRESSIONS)])
        self.expression_names = [names[index] for index in self.expressions]
        used = np.unique(np.concatenate([model["landmarks"], *self.chains.values(),
                                         *[eye["ring"] for eye in self.eyes]]))
        where = np.full(len(model["neutral"]), -1)
        where[used] = np.arange(len(used))
        self.landmarks = where[model["landmarks"]]
        self.local_chains = {name: where[chain] for name, chain in self.chains.items()}
        self.rings = [where[eye["ring"]] for eye in self.eyes]
        self.middles = len(used) + np.arange(len(self.eyes))
        identities = model["identities"][:IDENTITIES].astype(np.float64)
        expressions = model["expressions"][self.expressions].astype(np.float64)

        def with_middles(values):
            middles = np.stack([values[..., eye["all"], :].mean(-2) for eye in self.eyes], -2)
            return np.concatenate([values[..., used, :], middles], -2) * CM

        self.neutral = with_middles(model["neutral"])
        self.identity = with_middles(identities)
        self.expression = with_middles(expressions)

    def shaped(self, identity, expression, gaze):
        """The points for the identity and expression weights, each eyeball's ring turned about its middle by its
        (yaw, pitch) in `gaze`."""
        # einsum's own loop: BLAS's threads on these small products are slower than one core
        points = (self.neutral + np.einsum("m,mpa->pa", identity, self.identity)
                  + np.einsum("m,mpa->pa", expression, self.expression))
        for ring, middle, turn in zip(self.rings, self.middles, gaze.reshape(-1, 2)):
            points[ring] = turned(points[ring], points[middle], turn)
        return points


def turned(points, middle, turn):
    """`points` turned about `middle` by (yaw about y, pitch about x), radians."""
    return (points - middle) @ Rotation.from_euler("yx", turn).as_matrix().T + middle


def projected(points, camera):
    """Points through the pinhole `camera` ({rotation 3x3, shift, focal, centre}) as photo (column, row)."""
    seen = points @ camera["rotation"].T + camera["shift"]
    return camera["focal"] * seen[:, :2] / seen[:, 2:3] + camera["centre"]


def smoothed_line(line, rounds=CHAIN_SMOOTH):
    """A projected chain smoothed 1-2-1 along itself `rounds` times, its ends kept."""
    for _ in range(rounds):
        line = np.r_[line[:1], (line[:-2] + 2.0 * line[1:-1] + line[2:]) / 4.0, line[-1:]]
    return line


def off_line(points, line):
    """Each point's offset to its nearest place on the polyline `line` (the place less the point)."""
    starts, ends = line[:-1], line[1:]
    along = ends - starts
    share = np.clip(((points[:, None] - starts[None]) * along[None]).sum(2)
                    / np.maximum((along ** 2).sum(1), 1e-12)[None], 0.0, 1.0)
    nearest = starts[None] + share[..., None] * along[None]
    pick = np.linalg.norm(points[:, None] - nearest, axis=2).argmin(1)
    return nearest[np.arange(len(points)), pick] - points


def iris_circle(projected_ring):
    """A projected iris ring's middle and mean radius (pixels)."""
    middle = projected_ring.mean(0)
    return middle, float(np.linalg.norm(projected_ring - middle, axis=1).mean())


def photo_irises(marks):
    """Each photo iris's (middle, radius) off MediaPipe's iris points, the subject's right first."""
    return [(marks[points[0]], float(np.linalg.norm(marks[points[1:]] - marks[points[0]], axis=1).mean()))
            for points in IRISES]


def camera_of(values, centre):
    """The camera of the solve's first seven values (a rotation vector, the shift, the focal length's log)."""
    return {"rotation": Rotation.from_rotvec(values[:3]).as_matrix(), "shift": values[3:6],
            "focal": float(np.exp(values[6])), "centre": centre}


class Solve:
    """The least squares problem of one photo's 478 `marks` (pixels) on the `basis`: its values are the camera's seven,
    the identity's, the expressions' and the gazes' (two per eye)."""

    def __init__(self, basis, marks, size):
        self.basis, self.marks = basis, np.asarray(marks, float)
        self.centre = np.asarray(size, float) / 2.0
        self.focal_prior = np.log(FOCAL_PRIOR * size[0])
        self.irises = photo_irises(self.marks)
        self.features = np.array(list(FEATURES))
        self.feature_marks = self.marks[[FEATURES[feature] for feature in self.features]]
        self.counts = (7, IDENTITIES, len(basis.expressions), 2 * len(basis.rings))

    def parts(self, values):
        """(camera, identity, expression, gaze) of the solve's values."""
        edges = np.cumsum(self.counts)
        return (camera_of(values[:7], self.centre), values[edges[0]:edges[1]], values[edges[1]:edges[2]],
                values[edges[2]:edges[3]])

    def residuals(self, values, contours=True):
        """The residuals: the features, then (with `contours`) the contours and irises, then the priors."""
        camera, identity, expression, gaze = self.parts(values)
        seen = projected(self.basis.shaped(identity, expression, gaze), camera)
        terms = [(seen[self.basis.landmarks[self.features]] - self.feature_marks).ravel()]
        if contours:
            terms.append(CONTOUR_WEIGHT * contour_offsets(seen, self.basis.local_chains, self.marks, CONTOURS))
            for ring, (middle, radius) in zip(self.basis.rings, self.irises):
                found_middle, found_radius = iris_circle(seen[ring])
                terms.append(IRIS_WEIGHT * np.r_[found_middle - middle, found_radius - radius])
        terms += [IDENTITY_PULL * identity, EXPRESSION_PULL * expression,
                  [FOCAL_PULL * (np.log(camera["focal"]) - self.focal_prior)]]
        return np.concatenate(terms)

    def rigid_residuals(self, camera, values):
        """The features' residuals and the focal's prior for the `camera`'s seven values, the rest of `values` (the
        mean face) held."""
        return self.residuals(np.r_[camera, values[7:]], contours=False)

    def start(self):
        """The first values: the mean face, facing the camera (its x the photo's columns, its y up the rows), its
        pupils' middle on the photo's and as far away as the photo's pupils' distance asks at the prior focal."""
        values = np.zeros(sum(self.counts))
        values[:3] = [np.pi, 0.0, 0.0]
        values[6] = self.focal_prior
        focal = np.exp(self.focal_prior)
        eyes = self.basis.neutral[self.basis.middles]
        distance = focal * np.linalg.norm(eyes[0] - eyes[1]) / np.linalg.norm(self.irises[0][0] - self.irises[1][0])
        middle = eyes.mean(0) @ Rotation.from_rotvec(values[:3]).as_matrix().T
        photo_middle = (self.irises[0][0] + self.irises[1][0]) / 2.0
        values[3:6] = np.r_[(photo_middle - self.centre) * distance / focal - middle[:2], distance - middle[2]]
        return values

    def bounds(self):
        """The values' bounds: the focal length within FOCAL_RANGE of the width, identities within 3, expressions 0
        to 1, gazes within GAZE_MOST."""
        edges = np.cumsum(self.counts)
        lower, upper = np.full(edges[-1], -np.inf), np.full(edges[-1], np.inf)
        lower[6], upper[6] = (np.log(share * 2.0 * self.centre[0]) for share in FOCAL_RANGE)
        lower[edges[0]:edges[1]], upper[edges[0]:edges[1]] = -3.0, 3.0
        lower[edges[1]:edges[2]], upper[edges[1]:edges[2]] = 0.0, 1.0
        lower[edges[2]:], upper[edges[2]:] = -GAZE_MOST, GAZE_MOST
        return lower, upper


def contour_offsets(seen, chains, marks, contours):
    """Each contour's MediaPipe points to its projected chain (`off_line` on `smoothed_line`), then its two ends point
    to point, flattened."""
    terms = []
    for name in contours:
        line = smoothed_line(seen[chains[name]])
        terms += [off_line(marks[CONTOURS[name]], line).ravel(), (line[[0, -1]] - marks[CONTOURS[name]][[0, -1]]).ravel()]
    return np.concatenate(terms)


def solved(model, marks, size, basis=None):
    """The face solved on the photo's 478 `marks` (pixels) of a photo `size` (width, height): a rigid round on the
    features first (the camera's seven values alone, the face the mean), then everything. {camera, identity,
    expression, gaze, basis, cost}."""
    basis = basis or Basis(model)
    problem = Solve(basis, marks, size)
    bounds = problem.bounds()
    start = problem.start()
    rigid = least_squares(problem.rigid_residuals, start[:7], args=(start,), bounds=(bounds[0][:7], bounds[1][:7]),
                          x_scale="jac", max_nfev=200)
    whole = least_squares(problem.residuals, np.r_[rigid.x, start[7:]], bounds=bounds, x_scale="jac", max_nfev=400)
    camera, identity, expression, gaze = problem.parts(whole.x)
    return {"camera": camera, "identity": identity, "expression": expression, "gaze": gaze, "basis": basis,
            "cost": float(whole.cost)}


def contour_errors(seen, chains, rings, marks):
    """The fit's measure in photo pixels: each region's MediaPipe points off its projected chain (mean, most) and the
    irises' middles and radii off the photo's (mean, most). `seen` the projected points, `chains` per CONTOURS name
    (the regions whose chains are all given), `rings` per eye (or None)."""
    record = {}
    for region, names in REGIONS.items():
        if all(name in chains for name in names):
            misses = np.concatenate([np.linalg.norm(off_line(marks[CONTOURS[name]], smoothed_line(seen[chains[name]])),
                                                    axis=1) for name in names])
            record[region] = [round(float(misses.mean()), 2), round(float(misses.max()), 2)]
    if rings is not None:
        middles, radii = [], []
        for ring, (middle, radius) in zip(rings, photo_irises(marks)):
            found_middle, found_radius = iris_circle(seen[ring])
            middles.append(float(np.linalg.norm(found_middle - middle)))
            radii.append(abs(found_radius - radius))
        record["iris_middle"] = [round(float(np.mean(middles)), 2), round(float(max(middles)), 2)]
        record["iris_radius"] = [round(float(np.mean(radii)), 2), round(float(max(radii)), 2)]
    return record


def whole_face(model, fit):
    """Every ICT point (metres, ICT's frame) of the fit's identity and expression, each eyeball turned by its gaze."""
    basis = fit["basis"]
    points = (model["neutral"] + np.tensordot(fit["identity"], model["identities"][:IDENTITIES].astype(np.float64), 1)
              + np.tensordot(fit["expression"], model["expressions"][basis.expressions].astype(np.float64), 1)) * CM
    for eye, turn in zip(basis.eyes, fit["gaze"].reshape(-1, 2)):
        points[eye["all"]] = turned(points[eye["all"]], points[eye["all"]].mean(0), turn)
    return points


def narrow_face(model):
    """ICT's narrow face's points (its face area table's, `ict.NARROW_FACE`)."""
    return np.arange(ict.NARROW_FACE + 1)


def laid(points, camera, head, eye_middles, rounds=LAY_ROUNDS, keep=NARROW_KEEP, samples=LAY_SAMPLES):
    """The similarity (scale, rotation, translation) laying ICT's `points` (metres, its frame) in the head model's
    frame: its turn the camera's (the head model's x the photo's columns, y up its rows, z towards the camera), its
    scale and place first from the eyes (`eye_middles`, the head's eyeballs' middles, its units) then by trimmed
    closest points of the narrow face onto the `head` mesh (its units), the `keep` share closest each round."""
    rotation = np.diag([1.0, -1.0, -1.0]) @ camera["rotation"]
    turned_points = points @ rotation.T
    first, last = ict.PIECES["eyeball_right"], ict.PIECES["eyeball_left"]
    ict_eyes = np.array([turned_points[first[0]:first[1] + 1].mean(0), turned_points[last[0]:last[1] + 1].mean(0)])
    scale = np.linalg.norm(eye_middles[1] - eye_middles[0]) / np.linalg.norm(ict_eyes[1] - ict_eyes[0])
    shift = eye_middles.mean(0) - scale * ict_eyes.mean(0)
    rng = np.random.default_rng(0)
    narrow = turned_points[rng.choice(narrow_face(None), samples, replace=False)]
    for _ in range(rounds):
        moved = scale * narrow + shift
        nearest, distance, _ = trimesh.proximity.closest_point(head, moved)
        kept = distance <= np.quantile(distance, keep)
        source, target = narrow[kept], nearest[kept]
        source_middle, target_middle = source.mean(0), target.mean(0)
        scale = float(((source - source_middle) * (target - target_middle)).sum() / ((source - source_middle) ** 2).sum())
        shift = target_middle - scale * source_middle
    return scale, rotation, shift


def eye_middles_of(eyes_npz):
    """The head's two eyeballs' middles (its units), the subject's right (smaller x) first."""
    points = eyes_npz["eyes.points"]
    half = len(points) // 2
    middles = np.array([points[:half].mean(0), points[half:].mean(0)])
    return middles[np.argsort(middles[:, 0])]


def chain_laid(points, chain):
    """A chain's points as laid, smoothed along it as the solve's projected chains are (`smoothed_line`)."""
    return smoothed_line(points[chain])


def lid_loops(points, chains):
    """Each eye's lid margin (`SIDES`) as one closed loop of laid points: its upper chain from the inner corner out,
    then its lower chain back."""
    return [np.r_[chain_laid(points, chains[f"lid_upper_{side}"]), chain_laid(points, chains[f"lid_lower_{side}"])[::-1][1:-1]]
            for side in SIDES]


def lips_seam(points, chains, samples=LIP_SAMPLES):
    """Where the closed lips meet: the inner upper and inner lower lines, each resampled evenly along itself to
    `samples` points, averaged."""
    def even(line):
        along = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]
        wanted = np.linspace(0.0, along[-1], samples)
        return np.column_stack([np.interp(wanted, along, line[:, axis]) for axis in range(3)])

    return (even(chain_laid(points, chains["lip_inner_upper"])) + even(chain_laid(points, chains["lip_inner_lower"]))) / 2.0


def face_marks(points, chains, landmarks):
    """The fitted face's marks for the body's registration, in `points`' frame: {margins (each eye's lid loop,
    `SIDES`), seam (the lips' meeting line), nose (the nose's tip, iBUG 30), menton (iBUG 8)}."""
    return {"margins": lid_loops(points, chains), "seam": lips_seam(points, chains), "nose": points[landmarks[30]],
            "menton": points[landmarks[8]]}


def fitted_eyes(points, rings, sources):
    """The eyes as `eyes.py` places them, each on its fitted eyeball (`points` laid, `rings` from `eyeball_rings`):
    the source eye (`eyes.ict_eye`'s, per `SIDES`) at the fitted ball's middle, along its pupil's way out and at its
    radius (read as `eyes.ict_eye` reads them). (the joined eyes, each eye's (middle, gaze, radius))."""
    placed, balls = [], []
    for side, ring in zip(SIDES, rings):
        ball = points[ring["all"]]
        middle = ball.mean(0)
        gaze = (ball[ring["out"] < face_module.PUPIL_UV / 2] - middle).mean(0)
        gaze /= np.linalg.norm(gaze)
        shell = (ring["out"] > face_module.IRIS_UV * 1.3) & (ring["out"] < 0.25)
        radius = float(np.median(np.linalg.norm(ball[shell] - middle, axis=1)))
        placed.append(eyes_step.placed(sources[side], middle, gaze, radius))
        balls.append((middle, gaze, radius))
    return eyes_step.joined(placed), balls


def lashes_moved(counts, strands, margins):
    """Each lash strand (`counts` points each, `strands` stacked) moved whole so its root lies on the nearest fitted
    lid margin (`margins`' loops): rooted on the head model's old margin, it stood off the photo's."""
    roots = np.r_[0, np.cumsum(counts)[:-1]]
    loop = np.concatenate(margins)
    offset = loop[cKDTree(loop).query(strands[roots])[1]] - strands[roots]
    return strands + np.repeat(offset, counts, axis=0)


def wet_moved(points, margins, reach):
    """The wet line's points moved onto the fitted lid margins: each by the mean of its neighbours' (within `reach`)
    offsets to their nearest margin point, so the strip's middle lies on the margin and its width is kept."""
    loop = np.concatenate(margins)
    offset = loop[cKDTree(loop).query(points)[1]] - points
    near = cKDTree(points).query_ball_point(points, reach)
    return points + np.array([offset[group].mean(0) for group in near])


def overlay(photo, marks, seen, chains, rings, out):
    """The photo's face (MediaPipe's contour points white, its irises' circles white) with the fitted chains and
    iris circles green, twice the size, written to `out`."""
    box = np.r_[marks.min(0) - 40, marks.max(0) + 40].astype(int)
    picture = photo.crop(tuple(box))
    picture = picture.resize((picture.width * 2, picture.height * 2), Image.LANCZOS)
    draw = ImageDraw.Draw(picture)

    def at(point):
        return ((point[0] - box[0]) * 2, (point[1] - box[1]) * 2)

    for name, chain in chains.items():
        draw.line([at(point) for point in smoothed_line(seen[chain])], fill=(60, 255, 60), width=2)
    for ring, (middle, radius) in zip(rings, photo_irises(marks)):
        found_middle, found_radius = iris_circle(seen[ring])
        draw.ellipse([at(found_middle - found_radius), at(found_middle + found_radius)], outline=(60, 255, 60), width=2)
        draw.ellipse([at(middle - radius), at(middle + radius)], outline=(255, 255, 255), width=1)
    for name in CONTOURS:
        for point in marks[CONTOURS[name]]:
            x, y = at(point)
            draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 255, 255))
    picture.save(out)


def iris_lab(photo, marks, keep=IRIS_KEEP):
    """The photo's iris colour in CIELAB: the median of both irises' pixels inside their lid opening (MediaPipe's
    lid loop) between IRIS_SPAN of its radius out (the pupil inside), the darkest and brightest of them (lashes, the
    pupil's edge, the highlights) dropped by `keep`'s lightness quantiles."""
    picture = np.asarray(photo, np.float64) / 255.0
    rows, columns = np.mgrid[:picture.shape[0], :picture.shape[1]]
    chosen = np.zeros(picture.shape[:2], bool)
    for side, (middle, radius) in zip(SIDES, photo_irises(marks)):
        loop = np.r_[marks[CONTOURS[f"lid_upper_{side}"]], marks[CONTOURS[f"lid_lower_{side}"]][::-1]]
        opening = Image.new("L", photo.size, 0)
        ImageDraw.Draw(opening).polygon([tuple(point) for point in loop], fill=1)
        out = np.hypot(columns - middle[0], rows - middle[1]) / radius
        chosen |= np.asarray(opening, bool) & (out > IRIS_SPAN[0]) & (out < IRIS_SPAN[1])
    lab = head_swap.lab_of(picture[chosen])
    low, high = np.quantile(lab[:, 0], keep)
    return np.median(lab[(lab[:, 0] >= low) & (lab[:, 0] <= high)], axis=0)


def iris_linear(lab):
    """A CIELAB iris colour (`iris_lab`'s) as the linear colour `blender_eyes.iris_toned` takes."""
    return head_swap.linear_of(head_swap.srgb_of(lab))


def iris_picture_toned(picture, wanted, keep=IRIS_KEEP):
    """The iris picture (`eyes.iris_picture`'s, on the eyeball's UV) moved in CIELAB so its iris (between the pupil's
    and the iris's UV rings, `keep`'s lightness quantiles as `iris_lab`) has the `wanted` median: (the picture, its
    iris's CIELAB before)."""
    values = np.asarray(picture, np.float64) / 255.0
    rows, columns = np.mgrid[:values.shape[0], :values.shape[1]]
    out = np.hypot((columns + 0.5) / values.shape[1] - 0.5, (rows + 0.5) / values.shape[0] - 0.5)
    iris = (out > face_module.PUPIL_UV) & (out < face_module.IRIS_UV)
    lab = head_swap.lab_of(values)
    band = lab[iris]
    low, high = np.quantile(band[:, 0], keep)
    before = np.median(band[(band[:, 0] >= low) & (band[:, 0] <= high)], axis=0)
    inside = out < face_module.IRIS_UV
    lab[inside] += wanted - before
    toned = np.round(head_swap.srgb_of(lab) * 255.0).astype(np.uint8)
    return Image.fromarray(toned), before


def made(head_out, photo_path, marks_path, overlay_path=None):
    """The face solved on the close-up and laid in the head model's frame (its units): {points (every ICT point),
    placement (scale, rotation, translation from ICT's metres), camera, fit, marks (`face_marks`), eyes (the joined
    eyes), balls (each eye's middle, gaze, radius), lashes and wet (lids.npz's moved onto the fitted margins), iris
    (the photo's iris colour, linear, as `eyes.made`'s), iris_picture (iris.png toned to the photo's iris), record}."""
    head_out = pathlib.Path(head_out)
    model = ict.load()
    marks = np.asarray(json.loads(pathlib.Path(marks_path).read_text())["points"], float)
    photo = Image.open(photo_path).convert("RGB")
    fit = solved(model, marks, photo.size)
    points = whole_face(model, fit)
    basis = fit["basis"]
    seen = projected(points, fit["camera"])
    rings = [eye["ring"] for eye in basis.eyes]
    head = trimesh.load(head_out / "head.glb", process=False).geometry["head"]
    eyes_npz = np.load(head_out / "eyes/eyes.npz")
    lids = np.load(head_out / "lids/lids.npz")
    placement = laid(points, fit["camera"], head, eye_middles_of(eyes_npz))
    points = placement[0] * points @ placement[1].T + placement[2]
    marks_laid = face_marks(points, basis.chains, model["landmarks"])
    joined, balls = fitted_eyes(points, basis.eyes, {side: eyes_step.ict_eye(model, side) for side in SIDES})
    photo_iris = iris_lab(photo, marks)
    iris_picture, picture_iris = iris_picture_toned(Image.open(head_out / "iris.png").convert("RGB"), photo_iris)
    unit = float(eyes_npz["scale"])  # the head's units to metres
    record = {"contour_px": contour_errors(seen, basis.chains, rings, marks),
              "focal_px": round(fit["camera"]["focal"], 1),
              "distance_m": round(float(fit["camera"]["shift"][2]), 3),
              "scale_to_head": round(float(placement[0]), 5), "cost": round(fit["cost"], 1),
              "expressions": {name: round(float(weight), 3) for name, weight in
                              zip(basis.expression_names, fit["expression"]) if weight > 0.05},
              "identity_rms": round(float(np.sqrt(np.mean(fit["identity"] ** 2))), 3),
              "eye_diameter_mm": [round(2000.0 * radius * unit, 2) for _, _, radius in balls],
              "iris_lab_photo": np.round(photo_iris, 1).tolist(), "iris_lab_picture": np.round(picture_iris, 1).tolist()}
    if overlay_path is not None:
        overlay(photo, marks, seen, basis.chains, rings, overlay_path)
    triangles = model["triangles"]
    return {"points": points, "placement": placement, "camera": fit["camera"], "fit": fit, "marks": marks_laid,
            "narrow_triangles": triangles[(triangles <= ict.NARROW_FACE).all(1)],
            "eyes": joined, "balls": balls, "iris": iris_linear(photo_iris),
            "iris_picture": iris_picture, "record": record,
            "lashes": lashes_moved(lids["lashes.counts"], lids["lashes.points"], marks_laid["margins"]),
            "lids": lids, "wet": wet_moved(lids["wet.points"], marks_laid["margins"], WET_REACH_M / unit),
            "unit": unit}


def eyes_arrays(result, cornea):
    """eyes.npz's arrays as `eyes.written` writes them (what `blender_eyes.laid` reads): the fitted eyes, their
    `cornea`, the cornea apexes, the wet line, the photo's iris colour (linear) and the head's unit."""
    apexes = np.array([middle + gaze * radius * (1.0 + eyes_step.CORNEA_RISE) for middle, gaze, radius in
                       result["balls"]])
    return {"scale": np.array(result["unit"]), "cornea_apex": apexes, "iris": np.asarray(result["iris"], np.float64),
            **{f"eyes.{field}": values for field, values in result["eyes"].items()},
            **{f"cornea.{field}": values for field, values in cornea.items()},
            "wet.points": result["wet"], "wet.triangles": result["lids"]["wet.triangles"]}


def written(result, out):
    """<out>/face.npz (the fit and its marks), eyes.npz (as `eyes.written` writes one: the fitted eyes, their corneas,
    the wet line), lids.npz (the lashes and the wet line moved onto the fitted margins), iris.png and face.json."""
    out.mkdir(parents=True, exist_ok=True)
    fit, camera, marks = result["fit"], result["camera"], result["marks"]
    scale, rotation, translation = result["placement"]
    np.savez_compressed(out / "face.npz", points=result["points"], scale=scale, rotation=rotation,
                        translation=translation, camera_rotation=camera["rotation"], camera_shift=camera["shift"],
                        focal=camera["focal"], centre=camera["centre"], identity=fit["identity"],
                        expression=fit["expression"], expression_index=fit["basis"].expressions, gaze=fit["gaze"],
                        margin_right=marks["margins"][0], margin_left=marks["margins"][1], seam=marks["seam"],
                        nose=marks["nose"], menton=marks["menton"], narrow_triangles=result["narrow_triangles"],
                        **{f"chain.{name}": chain for name, chain in fit["basis"].chains.items()},
                        **{f"ring.{side}": eye["ring"] for side, eye in zip(SIDES, fit["basis"].eyes)})
    lids = result["lids"]
    np.savez_compressed(out / "eyes.npz", **eyes_arrays(result, eyes_step.cornea_of(result["eyes"])))
    np.savez_compressed(out / "lids.npz", **{name: lids[name] for name in ("lashes.counts", "lashes.radius",
                                                                            "wet.triangles")},
                        **{"lashes.points": result["lashes"], "wet.points": result["wet"]})
    result["iris_picture"].save(out / "iris.png")
    (out / "face.json").write_text(json.dumps(result["record"], indent=1))
    return out / "face.npz"


def arguments():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("head", type=pathlib.Path, help="head.py's out folder (head.glb, eyes/eyes.npz)")
    parser.add_argument("photo", type=pathlib.Path)
    parser.add_argument("marks", type=pathlib.Path, help="marks.py's marks.json (with all 478 points)")
    parser.add_argument("--overlay", type=pathlib.Path, help="the fit drawn on the photo")
    return parser.parse_args()


def main():
    options = arguments()
    result = made(options.head, options.photo, options.marks, options.overlay)
    path = written(result, options.head / "face")
    print(f"face: {path}, contours {json.dumps(result['record']['contour_px'])}")


if __name__ == "__main__":
    main()
