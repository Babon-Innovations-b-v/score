"""A generated head's face given its photo's proportions (#223, 2026-12-01): TRELLIS.2 made the close-up heads about
10% too wide for their height across the face (the photo registered onto the model's front, `skin.registered`: an
affine x over y scale of 0.89 for the hoodie man, 0.92 for the older woman), and every later step kept it: the skin's
displacement field hid it in the texture while the geometry stayed wide, and the body's pull reproduced the head to a
tenth of a millimetre. So between the colour and the eyes the face is narrowed (or widened) across, never up or down,
until the photo lies on it with one scale both ways.

1. `anisotropy`: the model's front (`skin.front_grid` round `eyes.nose_tip`) registered onto the photo from the
   pupils (`eyes.pupils` onto `eyes.photo_iris`, `skin.similarity`), on the raw paint as the skin step registers; the
   affine's x scale over its y scale is how much wider (under 1) or narrower the model is than the photo.
2. `face_weight`: how much each point takes the change, 1 on the face and nothing on the crown, the back of the head,
   the ears and the neck: the photo's face oval (`marks.json`'s `face_oval`, MediaPipe's FACE_OVAL, `marks.py`)
   laid on the model through the pupils' similarity, grown by OVAL_GROW_M (the model's outline lies outside the
   photo's where it is too wide) and eased out over OVAL_EASE_M; and in depth, 1 to DEPTH_M[0] behind the nose tip,
   eased out by DEPTH_M[1] (the jaw's corner in, the ears and the back of the head out).
3. `narrowed`: each point's x moved across by (scale - 1) x its weight x its distance outside the pupils (eased in
   over HOLD_EASE_M from each pupil outward, none between them) x the oval's `reach`: the pupils and the nose between
   them hold their places and the cheeks, temples and jaw narrow, so the face's width over the eyes' distance falls
   toward the photo's (round 1, 2026-12-01: scaled about the pupils' middle, the older woman's eyes moved from 58 to
   52 mm apart); y, z and the UVs as they are (the hair's cut, the neck and the chin stay at their heights). The
   reach makes the scale the whole face's width at the oval's edge, the outer part narrowing for the held middle
   too (round 3, 2026-12-01: the outer part alone scaled, a third of the oval's width held, the older woman's 0.920
   rose only 0.2 a unit of scale and stopped at 0.961 on the 0.8 floor; the hoodie man's 0.892 at 0.987).
4. `next_scale`: the whole scale (always laid on the head as it came) is searched, never compounded round on round:
   the first step goes NEAR_SHARE of the way the measure asks (the response to a scale is not one: laid whole, the
   stairwell woman's 1.033 measured 0.952, then 1.041, then 0.961 and was refused), each later one along the line
   fitted through every scale tried (its slope held within SLOPE_RANGE), STEP_SHARE of the way.
5. `laws_searched`: the search runs under each of the narrowing's laws in turn (`stretches`: the oval's `reach`, then
   the part outward of the pupils alone) until one settles, the scale and law measured nearest 1 kept (face4,
   2026-12-01: the hoodie man's measure, read on his face between the beard and the hood, peaked at 0.936 under the
   stretch and was refused; outward of the pupils alone it read 0.917, 0.915, 0.908 and 0.987 at 0.95 to 0.8, while
   the older woman's stops at 0.961 that way and settles stretched).
A head whose first x over y lies within LIMITS is taken untouched. Measured again after each change, up to ROUNDS
times, until the x over y is within SETTLED of 1; the scale measured nearest 1 is kept, and a head whose best x over y
stays outside LIMITS is refused.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from tools.characters.generated import eyes, skin

ROUNDS = 4
SETTLED = 0.01  # the measure stops changing the head once its x over y is this near 1
LIMITS = (0.97, 1.03)  # a head whose x over y stays outside these is refused
SCALE_RANGE = (0.8, 1.2)  # the whole scale is never past these (a registration gone wrong is refused, not laid)
NEAR_SHARE = 0.6  # the first step's share of what the measure asks
STEP_SHARE = 0.8  # each later step's share of the way to 1 along the fitted line
SLOPE_RANGE = (0.3, 3.0)  # how much the x over y falls for each unit of scale, as fitted, is held within these
HOLD_EASE_M = 0.01  # the narrowing eases in over this much outward of each pupil
OVAL_GROW_M = 0.015
OVAL_EASE_M = 0.025
DEPTH_M = (0.10, 0.14)
WEIGHT_STEP_M = 0.001  # the oval's weight is read off a raster at this pixel


def anisotropy(points, triangles, uv, texture, photo):
    """The photo registered onto the model's front (metres): {x_over_y: the affine's x scale over its y scale,
    x_vs_pupils, y_vs_pupils: each over the pupils' similarity's, pupils: the model's painted pupils (x, y), tip: the
    nose tip (x, y, z), similarity: the 2 x 3 pupils' map from model (x, y) to photo (column, row), correlation: the
    detail correlation before and after}."""
    view = eyes.front_view(points, triangles, uv, texture)
    tip = eyes.nose_tip(view)
    model_pupils = eyes.pupils(view, tip)
    _, photo_pupils, _ = eyes.photo_iris(photo)
    grid = skin.front_grid(points, triangles, uv, texture, skin.face_box(tip), skin.STEP_M)
    start = skin.similarity(model_pupils, photo_pupils)
    warp, stats = skin.registered(grid, photo, start)
    pupil_scale = np.linalg.norm(start[:, :2], axis=0)
    affine_scale = np.linalg.norm(warp["matrix"][:, :2], axis=0)
    return {"x_over_y": float(affine_scale[0] / affine_scale[1]),
            "x_vs_pupils": float(affine_scale[0] / pupil_scale[0]),
            "y_vs_pupils": float(affine_scale[1] / pupil_scale[1]), "pupils": model_pupils, "tip": tip,
            "similarity": start,
            "correlation": [stats["detail_correlation_before"], stats["detail_correlation_after"]]}


def model_xy(similarity, pixels):
    """Photo pixels (column, row) as model (x, y) through the inverse of `similarity` (model to photo, 2 x 3)."""
    return np.linalg.solve(similarity[:, :2], (np.asarray(pixels, float) - similarity[:, 2]).T).T


def ramp(values, low, high):
    """0 at `low` rising smoothly to 1 at `high` (either way round)."""
    share = np.clip((values - low) / (high - low), 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


def oval_weight(xy, oval):
    """Each point's (x, y) weight from the face oval (model x, y, a closed outline): 1 inside it grown by
    OVAL_GROW_M, falling smoothly to 0 over OVAL_EASE_M beyond."""
    reach = OVAL_GROW_M + OVAL_EASE_M
    low, high = oval.min(0) - reach - WEIGHT_STEP_M, oval.max(0) + reach + WEIGHT_STEP_M
    shape = tuple(int(np.ceil(size / WEIGHT_STEP_M)) + 1 for size in (high - low)[::-1])
    picture = Image.new("L", shape[::-1], 0)
    ImageDraw.Draw(picture).polygon([tuple(point) for point in (oval - low) / WEIGHT_STEP_M], fill=255)
    outside = ndimage.distance_transform_edt(np.asarray(picture) == 0) * WEIGHT_STEP_M
    cols, rows = ((xy - low) / WEIGHT_STEP_M).T
    distance = ndimage.map_coordinates(outside, [rows, cols], order=1, mode="nearest")
    off_raster = ((cols < 0) | (rows < 0) | (cols > shape[1] - 1) | (rows > shape[0] - 1))
    return np.where(off_raster, 0.0, 1.0 - ramp(distance, OVAL_GROW_M, reach))


def face_weight(points, oval, tip_z):
    """How much each point (metres) takes the face's change: `oval_weight` across, times 1 to DEPTH_M[0] behind the nose
    tip's depth `tip_z`, falling to 0 by DEPTH_M[1]."""
    return oval_weight(points[:, :2], oval) * (1.0 - ramp(tip_z - points[:, 2], *DEPTH_M))


def held(outside):
    """How far each point (its distance outward of the pupils, metres; under 0 between them) is moved per unit of
    scale change: none up to the pupil, easing in over HOLD_EASE_M, then its distance less HOLD_EASE_M / 2."""
    over = np.clip(outside, 0.0, None)
    return np.where(over < HOLD_EASE_M, over * over / (2.0 * HOLD_EASE_M), over - HOLD_EASE_M / 2.0)


def reach(pupils_x, oval_x):
    """How much the narrowing outward of the pupils (`pupils_x`) is stretched so that `scale` is the whole face's
    width at the edge of its oval (`oval_x`, the oval's model x): its half width about the pupils' middle over what
    `held` moves there."""
    middle = float(np.mean(pupils_x))
    half = abs(float(pupils_x[1]) - float(pupils_x[0])) / 2.0
    oval_half = (float(np.max(oval_x)) - float(np.min(oval_x))) / 2.0
    return oval_half / float(held(np.array(oval_half - half)))


def stretches(pupils_x, oval_x):
    """The narrowing's laws searched in turn: stretched by the oval's `reach` (the scale the face's whole width at its
    edge), then the part outward of the pupils alone (stretch 1). The older woman's measure answers only the first (the
    outer part alone stopped at 0.961 on the 0.8 floor), the hoodie man's only the second: measured on his face between
    the beard and the hood, stretched it peaked at 0.936 by a scale of 0.82 and fell to 0.903 at 0.8 (face3, refused),
    the outer part alone reached 0.987 (round 3)."""
    return (reach(pupils_x, oval_x), 1.0)


def narrowed(points, pupils_x, scale, weight, stretch):
    """`points` narrowed across by `scale` outward of the pupils (`pupils_x`, the two pupils' x), each point by its
    weight times `stretch` (`reach`): the pupils and everything between them kept; y and z kept."""
    middle = float(np.mean(pupils_x))
    half = abs(float(pupils_x[1]) - float(pupils_x[0])) / 2.0
    offset = points[:, 0] - middle
    moved = points.copy()
    moved[:, 0] = points[:, 0] + (scale - 1.0) * stretch * weight * np.sign(offset) * held(np.abs(offset) - half)
    return moved


def next_scale(tried):
    """The next whole scale to lay, from `tried` [(scale, x over y measured at it), ...] beginning with (1, the head's
    own): NEAR_SHARE of what the first measure asks, then STEP_SHARE of the way to 1 along the line fitted through
    every pair tried (the first rule again while one scale only was tried), its slope held within SLOPE_RANGE; never past SCALE_RANGE."""
    scales, measures = np.array(tried, float).T
    if np.ptp(scales) < 1e-6:
        step = NEAR_SHARE * (measures[0] - 1.0)
    else:
        slope = -np.polyfit(scales, measures, 1)[0]
        slope = float(np.clip(slope, *SLOPE_RANGE))
        step = STEP_SHARE * (measures[-1] - 1.0) / slope
    return float(np.clip(scales[-1] + step, *SCALE_RANGE))


def best(tried):
    """The (scale, x over y) of `tried` measured nearest 1."""
    return min(tried, key=lambda pair: abs(pair[1] - 1.0))


def settled(x_over_y):
    """Whether a measured x over y needs no more change."""
    return abs(x_over_y - 1.0) <= SETTLED


def refused(x_over_y):
    """Whether a head's last x over y lies outside LIMITS."""
    return not LIMITS[0] <= x_over_y <= LIMITS[1]


def searched(first, measured_at):
    """Every (scale, x over y) tried, from the head's own (1, `first`): none more when it lies within LIMITS, else up to
    ROUNDS scales by `next_scale`, each measured by `measured_at(scale)`, until one is `settled`."""
    tried = [(1.0, first)]
    if not refused(first):
        return tried
    for _ in range(ROUNDS):
        scale = next_scale(tried)
        tried.append((scale, measured_at(scale)))
        if settled(tried[-1][1]):
            break
    return tried


def laws_searched(first, laws, measured_at):
    """Every (law, scale, x over y) tried, from the head's own `first`: `searched` with each of the narrowing's `laws`
    (`stretches`) in turn, each scale measured by `measured_at(law, scale)`, until one is `settled`."""
    tried = []
    for law in laws:
        tried += [(law, scale, measured)
                  for scale, measured in searched(first, lambda scale, law=law: measured_at(law, scale))]
        if settled(best([row[1:] for row in tried])[1]):
            break
    return tried


def made(points, triangles, uv, texture, photo, marks):
    """The face's proportions laid on the photo's (`points` in metres, `texture` the raw paint, `marks` marks.json
    with its `face_oval`): (the moved points, stats). Raises ValueError for a head left outside LIMITS."""
    if "face_oval" not in marks:
        raise ValueError("marks.json holds no face_oval: read the close-up again with marks.py")
    first = anisotropy(points, triangles, uv, texture, photo)
    pupils_x = first["pupils"][:, 0]
    oval = model_xy(first["similarity"], marks["face_oval"])
    weight = face_weight(points, oval, first["tip"][2])
    measures = {}

    def measured_at(stretch, scale):
        laid = narrowed(points, pupils_x, scale, weight, stretch)
        measures[(stretch, scale)] = anisotropy(laid, triangles, uv, texture, photo)
        return measures[(stretch, scale)]["x_over_y"]
    tried = laws_searched(first["x_over_y"], stretches(pupils_x, oval[:, 0]), measured_at)
    stretch, scale, _ = min(tried, key=lambda row: abs(row[2] - 1.0))
    kept = narrowed(points, pupils_x, scale, weight, stretch)
    last = measures.get((stretch, scale), first)
    stats = {"x_over_y_before": round(first["x_over_y"], 4), "x_over_y_after": round(last["x_over_y"], 4),
             "x_vs_pupils": [round(first["x_vs_pupils"], 4), round(last["x_vs_pupils"], 4)],
             "y_vs_pupils": [round(first["y_vs_pupils"], 4), round(last["y_vs_pupils"], 4)],
             "pupils_apart_mm": [round(float(np.ptp(first["pupils"][:, 0])) * 1000.0, 2),
                                 round(float(np.ptp(last["pupils"][:, 0])) * 1000.0, 2)],
             "correlation": [first["correlation"], last["correlation"]], "scale": round(scale, 4),
             "reach": round(stretch, 4),
             "most_moved_mm": round(float(np.abs(kept[:, 0] - points[:, 0]).max() * 1000.0), 2),
             "points_moved": int((weight > 0.0).sum()),
             "rounds": [{"reach": round(law, 4), "scale": round(laid, 4), "x_over_y": round(measured, 4)}
                        for law, laid, measured in tried if laid != 1.0]}
    if refused(last["x_over_y"]):
        raise ValueError(f"the face's x over y stays {last['x_over_y']:.3f} at best after {len(stats['rounds'])} "
                         f"rounds, "
                         f"outside {LIMITS}: refused ({stats})")
    return kept, stats
