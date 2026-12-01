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
3. `narrowed`: each point's x about the pupils' middle scaled by 1 + (scale - 1) x its weight; y, z and the UVs as
   they are (the hair's cut, the neck and the chin stay at their heights).
Measured again after each change, up to ROUNDS times, until the x over y is within SETTLED of 1; a head whose x over y
stays outside LIMITS is refused.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from tools.characters.generated import eyes, skin

ROUNDS = 3
SETTLED = 0.01  # the measure stops changing the head once its x over y is this near 1
LIMITS = (0.97, 1.03)  # a head whose x over y stays outside these is refused
SCALE_RANGE = (0.8, 1.2)  # one round's scale is never past these (a registration gone wrong is refused, not laid)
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


def narrowed(points, middle_x, scale, weight):
    """`points` with each x about `middle_x` scaled by 1 + (scale - 1) x its weight; y and z kept."""
    moved = points.copy()
    moved[:, 0] = middle_x + (points[:, 0] - middle_x) * (1.0 + (scale - 1.0) * weight)
    return moved


def settled(x_over_y):
    """Whether a measured x over y needs no more change."""
    return abs(x_over_y - 1.0) <= SETTLED


def refused(x_over_y):
    """Whether a head's last x over y lies outside LIMITS."""
    return not LIMITS[0] <= x_over_y <= LIMITS[1]


def made(points, triangles, uv, texture, photo, marks):
    """The face's proportions laid on the photo's (`points` in metres, `texture` the raw paint, `marks` marks.json
    with its `face_oval`): (the moved points, stats). Raises ValueError for a head left outside LIMITS."""
    if "face_oval" not in marks:
        raise ValueError("marks.json holds no face_oval: read the close-up again with marks.py")
    measure = anisotropy(points, triangles, uv, texture, photo)
    first = measure
    rounds = []
    for _ in range(ROUNDS):
        if settled(measure["x_over_y"]):
            break
        scale = measure["x_over_y"]
        if not SCALE_RANGE[0] <= scale <= SCALE_RANGE[1]:
            raise ValueError(f"the photo's registration asks the face for an x scale of {scale:.3f}: refused")
        oval = model_xy(measure["similarity"], marks["face_oval"])
        weight = face_weight(points, oval, measure["tip"][2])
        moved = narrowed(points, float(measure["pupils"][:, 0].mean()), scale, weight)
        rounds.append({"scale": round(scale, 4), "points_moved": int((weight > 0.0).sum()),
                       "most_moved_mm": round(float(np.abs(moved[:, 0] - points[:, 0]).max() * 1000.0), 2)})
        points = moved
        measure = anisotropy(points, triangles, uv, texture, photo)
    stats = {"x_over_y_before": round(first["x_over_y"], 4), "x_over_y_after": round(measure["x_over_y"], 4),
             "x_vs_pupils": [round(first["x_vs_pupils"], 4), round(measure["x_vs_pupils"], 4)],
             "y_vs_pupils": [round(first["y_vs_pupils"], 4), round(measure["y_vs_pupils"], 4)],
             "correlation": [first["correlation"], measure["correlation"]], "rounds": rounds}
    if refused(measure["x_over_y"]):
        raise ValueError(f"the face's x over y stays {measure['x_over_y']:.3f} after {len(rounds)} rounds, outside "
                         f"{LIMITS}: refused ({stats})")
    return points, stats
