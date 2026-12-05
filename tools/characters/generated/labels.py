"""Which of a generated person's triangles are its hair (`hair_labels`), read from the model's own paint and place.

TRELLIS.2 paints the hair onto one solid shell with the head (no separate hair part, no scalp under it). Each triangle
gets the base colour its texture shows over it (`face_colours`: the texture read at its corners and middle, in CIELAB),
and the hair's colour is read where only hair can be: the head's top (TOP_M under its highest point), the skin's on
the cheeks beside the nose (`head_frame` finds the nose as the head's frontmost point). A triangle looks like hair when
its colour lies nearer the hair's than the skin's (each measured in its own spread) and within HAIR_SPREAD of it; that
likeness is then settled by its neighbours (SETTLE rounds of averaging over the triangles' edges, so the hairline runs
where the paint's edge runs, not along single triangles) and kept only where it joins the top's hair (one connected
piece) and lies on the head or hangs from it: never on the face in front (FACE_BOX: a fringe stops over the brows)
and, for a style with a beard, never in front of the ears under the eyes (the beard stays paint, like the brows).
"""
import numpy as np
import trimesh
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from skimage.color import rgb2lab

from tools.characters.generated import eyes
from tools.characters.generated import fibre

TOP_M = 0.015  # the hair's colour is read on the triangles this far under the head's top
NOSE_BAND_M = (0.08, 0.26)  # the nose is the frontmost point this far under the top
SKIN_HUE = {"least_l": 35.0, "a": (4.0, 35.0), "b": (6.0, 40.0)}  # a skin's colour in CIELAB
EYES_OVER_NOSE_M = 0.035  # the eyes' line over the nose's tip
EYES_HALF_M = 0.031  # each eye's half the eyes' distance off the middle
EYES_BEHIND_NOSE_M = 0.02
CHEEK = {"beside_m": 0.035, "under_eyes_m": 0.03, "radius_m": 0.012}  # where the skin's colour is read
CLOTHES_UNDER_EYES_M = 0.34  # the clothes' colours are read this far under the eyes and lower
CLOTHES_SHARE = 0.75  # a bust's: its lowest this share of the way from the eyes down
NOT_HAIR_DELTA = 6.0
BOTTOM_M = 0.03  # the model's lowest this is clothes whatever its colour (a bust's cut through a dark coat)
K_NEAREST = 7  # a colour is the kind whose this many nearest examples lie nearest it
EXAMPLES = 6000  # each kind read from at most this many examples
READS = 4  # the hair's colour read again on what was labelled hair this many times
SEED = 223
STRAY_M = 0.02
BROWS_OVER_EYES_M = 0.05
BROWS_DARKER = 15.0  # brows' paint is at least this much darker (CIELAB L) than the skin's
# a collar or scarf never reaches higher than this under the eyes: over it a hair-white stray the clothes' colours
# claim is still hair (round 3, 2026-11-27: white bits of an older woman's painted fringe, read as her cream scarf, stood
# on her forehead and beside her cheek)
CLOTHES_HIGHEST_UNDER_EYES_M = 0.08
CLOSEUP = {"size": 512, "columns": (0.4, 0.6), "filled": 0.5, "rows": (0.015, 0.08), "chin": 0.4,
           "cheek": (0.35, 0.75, 0.2), "hair_delta": 25.0, "smooth": 0.8, "smooth_px": 5,
           "backdrop_delta": 25.0}
# (the cheeks: under each pupil, (from, to, half width) shares of the pupils' distance)
HAIR_SHARE = 0.65  # a triangle is hair when this share of its neighbourhood reads as hair (the paint's soft edge
# read at a half crept a few mm onto the face)
SKIN_REACH_M = 0.12  # the skin's colour read again on the skin this near the nose (its shaded sides too)
NEIGHBOURS = 10  # each triangle's neighbours: this many nearest
NEIGHBOUR_M = 0.006  # within this
SETTLE = 6  # rounds of averaging the likeness over the triangles' edges
FACE_BOX = {"half_m": 0.06, "over_eyes_m": 0.015, "under_eyes_m": 0.16, "behind_front_m": 0.05}
BEARD = {"under_eyes_m": 0.02}  # with a beard, nothing under this and in front of the head's middle is scalp hair
HANG_M = 0.32  # hair hangs at most this far under the eyes (to the shoulders)
SAMPLE_WEIGHTS = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1 / 3, 1 / 3, 1 / 3))
# The paint's hairline is not the photo's where TRELLIS.2 painted skin under hair the photo shows: at the stairwell
# woman's left temple its skin reached some 1 cm past her photo's hairline, no root grew there and the render showed a
# bare, sharp-edged patch of skin cutting into her hair (#223 face31, 2026-12-05: no strand within 4 mm of 44% of that
# temple's skin, its roots 17 mm off at the 90th percentile). A skin triangle the model's front shows (within
# PHOTO_HAIRLINE's `front_m` of the front-most surface) that the close-up photo, laid on the model by the pupils, sees
# as hair (`photo_hair`) is hair, over the pupils' line by `over_pupils` of their distance (the scalp's hairline, never
# a lock hanging over a cheek) and within `near_m` of the paint's hair.
PHOTO_HAIRLINE = {"over_pupils": 0.5, "near_m": 0.025, "front_m": 0.001}


def loaded(path, height_m):
    """The glb as one mesh scaled so it stands `height_m` tall (y up, the face looking along +z): (points, faces, uv,
    texture as an (h, w, 3) uint8 array)."""
    mesh = trimesh.load(str(path), force="mesh", process=False)
    points = np.asarray(mesh.vertices, float)
    points = points * (height_m / np.ptp(points[:, 1]))
    texture = np.asarray(mesh.visual.material.baseColorTexture.convert("RGB"))
    return points, np.asarray(mesh.faces), np.asarray(mesh.visual.uv, float), texture


def face_colours(faces, uv, texture):
    """Each triangle's base colour in CIELAB: the texture read at its corners and middle, averaged."""
    height, width = texture.shape[:2]
    corners = uv[faces]
    total = np.zeros((len(faces), 3))
    for weights in SAMPLE_WEIGHTS:
        at = np.einsum("c,fcd->fd", np.asarray(weights, float), corners)
        column = np.clip((at[:, 0] % 1.0) * (width - 1), 0, width - 1).astype(int)
        row = np.clip((1.0 - at[:, 1] % 1.0) * (height - 1), 0, height - 1).astype(int)
        total += texture[row, column] / 255.0
    return rgb2lab((total / len(SAMPLE_WEIGHTS))[None])[0]


def skin_like(colours):
    """Which colours (CIELAB) are a skin's: light enough and in skin's hues (warm, a little red, more yellow)."""
    return ((colours[:, 0] > SKIN_HUE["least_l"]) & (colours[:, 1] > SKIN_HUE["a"][0])
            & (colours[:, 1] < SKIN_HUE["a"][1])
            & (colours[:, 2] > SKIN_HUE["b"][0]) & (colours[:, 2] < SKIN_HUE["b"][1]))


def head_frame(points, faces, colours):
    """The head's frame: {top, middle_x, nose, eyes (2 x 3), eyes_middle, centre}. The nose is the frontmost
    skin-coloured triangle NOSE_BAND_M under the top (a lock of hair or a collar in front of the face is not); the
    centre is hair.py's: the eyes' height, the nose's x and the z of the head's cap."""
    top = points[:, 1].max()
    middles = points[faces].mean(axis=1)
    band = (middles[:, 1] < top - NOSE_BAND_M[0]) & (middles[:, 1] > top - NOSE_BAND_M[1]) & skin_like(colours)
    nose = middles[band][np.argmax(middles[band, 2])]
    middle_x = float(nose[0])
    cap = points[(points[:, 1] > top - 0.10) & (np.abs(points[:, 0] - middle_x) < 0.12)]
    eyes_y, eyes_z = nose[1] + EYES_OVER_NOSE_M, nose[2] - EYES_BEHIND_NOSE_M
    eyes = np.array([[middle_x - EYES_HALF_M, eyes_y, eyes_z], [middle_x + EYES_HALF_M, eyes_y, eyes_z]])
    centre = np.array([middle_x, eyes_y, float(np.median(cap[:, 2]))])
    return {"top": float(top), "middle_x": middle_x, "nose": nose, "eyes": eyes, "eyes_middle": eyes.mean(axis=0),
            "centre": centre}


def colour_model(colours):
    """A colour's median and spread (L, a, b; one sigma, read robustly)."""
    median = np.median(colours, axis=0)
    return median, 1.4826 * np.median(np.abs(colours - median), axis=0)


def seeds(points, faces, frame, colours):
    """Where each colour is read: {hair: the head's top triangles, skin: the cheeks' beside the nose, clothes: every
    triangle CLOTHES_UNDER_EYES_M under the eyes, or for a bust its lowest CLOTHES_SHARE under them (the clothes and
    whatever skin shows there), less any within NOT_HAIR_DELTA of the top's colours (hair hanging that low), and the
    model's lowest BOTTOM_M}."""
    middles = points[faces].mean(axis=1)
    top = np.flatnonzero(middles[:, 1] > frame["top"] - TOP_M)
    cheeks = []
    for side in (-1.0, 1.0):
        target = frame["eyes_middle"] + np.array([side * CHEEK["beside_m"], -CHEEK["under_eyes_m"], 0.0])
        near = middles[np.abs(middles[:, 0] - target[0]) < CHEEK["radius_m"]]
        near = near[np.abs(near[:, 1] - target[1]) < CHEEK["radius_m"]]
        front = near[:, 2].max()
        cheeks.append(np.flatnonzero((np.linalg.norm(middles[:, [0, 1]] - target[[0, 1]], axis=1) < CHEEK["radius_m"])
                                     & (middles[:, 2] > front - 0.01)))
    eyes = frame["eyes_middle"][1]
    under = min(CLOTHES_UNDER_EYES_M, CLOTHES_SHARE * (eyes - points[:, 1].min()))
    clothes = np.flatnonzero(middles[:, 1] < eyes - under)
    near_hair = cKDTree(colours[top]).query(colours[clothes], workers=-1)[0] < NOT_HAIR_DELTA
    bottom = np.flatnonzero(middles[:, 1] < points[:, 1].min() + BOTTOM_M)
    return {"hair": top, "skin": np.concatenate(cheeks), "clothes": np.union1d(clothes[~near_hair], bottom)}


def nearest_kind(colours, examples, rng):
    """Each colour's kind by its K_NEAREST nearest example colours (CIELAB) of each kind, the kind whose are nearest
    on average: (kind index per colour, in the order of `examples`)."""
    distances = []
    for found in examples:
        picked = found if len(found) <= EXAMPLES else found[rng.choice(len(found), EXAMPLES, replace=False)]
        distances.append(cKDTree(picked).query(colours, k=min(K_NEAREST, len(picked)), workers=-1)[0]
                         .reshape(len(colours), -1).mean(axis=1))
    return np.argmin(np.stack(distances, axis=1), axis=1)


def adjacency(points, faces):
    """The triangles' neighbours as a symmetric sparse matrix: the NEIGHBOURS nearest by their middles within
    NEIGHBOUR_M (a generated mesh's triangles are often joined at a corner only, or not at all, across its seams)."""
    middles = points[faces].mean(axis=1)
    distance, index = cKDTree(middles).query(middles, k=NEIGHBOURS + 1, distance_upper_bound=NEIGHBOUR_M, workers=-1)
    rows = np.repeat(np.arange(len(faces)), NEIGHBOURS)
    columns = index[:, 1:].ravel()
    kept = np.isfinite(distance[:, 1:].ravel())
    rows, columns = rows[kept], columns[kept]
    count = len(faces)
    ones = np.ones(len(rows) * 2)
    return coo_matrix((ones, (np.r_[rows, columns], np.r_[columns, rows])), shape=(count, count)).tocsr()


def settled(score, neighbours):
    """The likeness averaged with its edge neighbours SETTLE times."""
    degree = np.asarray(neighbours.sum(axis=1)).ravel()
    for _ in range(SETTLE):
        score = (score + neighbours @ score) / (1.0 + degree)  # (a pair met twice counts twice)
    return score


def allowed(points, faces, frame, beard, reach_m):
    """Where scalp hair may be: on the head or hanging from it to the shoulders, never further under the top than the
    style's length (`reach_m`: a bob's ends over the scarf under them), never on the face in front (over the
    brows a fringe may lie), and with a beard never in front of the head's middle under the eyes."""
    middles = points[faces].mean(axis=1)
    eyes = frame["eyes_middle"]
    under = eyes[1] - middles[:, 1]
    face = ((np.abs(middles[:, 0] - frame["middle_x"]) < FACE_BOX["half_m"])
            & (middles[:, 1] < eyes[1] + FACE_BOX["over_eyes_m"]) & (under < FACE_BOX["under_eyes_m"])
            & (middles[:, 2] > frame["nose"][2] - FACE_BOX["behind_front_m"]))
    keep = ~face & (under < HANG_M) & (middles[:, 1] > frame["top"] - reach_m)
    if beard:
        keep &= ~((under > BEARD["under_eyes_m"]) & (middles[:, 2] > frame["centre"][2]))
    return keep


def hair_labels(points, faces, colours, frame, beard, reach_m):
    """Each triangle's label (True: hair) and the colours' models: (labels, {hair, skin: (median Lab, spread)}). The
    hair's colour is read on the head's top and the skin's on the cheeks, then READS times again on all the triangles
    labelled so (their lights and shadows; the skin's within SKIN_REACH_M of the nose), against the clothes'."""
    rng = np.random.default_rng(SEED)
    found = seeds(points, faces, frame, colours)
    neighbours = adjacency(points, faces)
    room = allowed(points, faces, frame, beard, reach_m)
    clothes = found["clothes"][~np.isin(found["clothes"], found["hair"])]
    hair_examples, skin_examples = colours[found["hair"]], colours[found["skin"]]
    face = np.linalg.norm(points[faces].mean(axis=1) - frame["nose"], axis=1) < SKIN_REACH_M
    labels = np.zeros(len(faces), dtype=bool)
    for _ in range(READS):
        kind = nearest_kind(colours, [hair_examples, skin_examples, colours[clothes]], rng)
        candidate = (settled((kind == 0).astype(float), neighbours) > HAIR_SHARE) & room
        labels = connected_to(candidate, found["hair"], neighbours)
        hair_examples = colours[labels]
        skin_examples = colours[face & (kind == 1) & ~labels]
    skin = colour_model(colours[found["skin"]])
    hair_like = (kind == 0) | ((kind == 2) & over_clothes(points, faces, frame))
    dark_brows = brows(points, faces, frame) & (colours[:, 0] < skin[0][0] - BROWS_DARKER)
    labels |= strays_of(points, faces, hair_like & room & ~labels & ~dark_brows, labels)
    return labels, {"hair": colour_model(colours[labels]), "skin": skin}


def over_clothes(points, faces, frame):
    """The triangles higher than any collar or scarf reaches (CLOTHES_HIGHEST_UNDER_EYES_M under the eyes)."""
    return points[faces].mean(axis=1)[:, 1] > frame["eyes_middle"][1] - CLOTHES_HIGHEST_UNDER_EYES_M


def brows(points, faces, frame):
    """The face's front from the cheeks to BROWS_OVER_EYES_M over the eyes: paint there BROWS_DARKER than the skin is
    brows, never a stray."""
    middles = points[faces].mean(axis=1)
    return ((np.abs(middles[:, 0] - frame["middle_x"]) < FACE_BOX["half_m"])
            & (middles[:, 1] < frame["eyes_middle"][1] + BROWS_OVER_EYES_M)
            & (middles[:, 2] > frame["nose"][2] - FACE_BOX["behind_front_m"]))


def strays_of(points, faces, loose, labels):
    """The `loose` hair-coloured triangles within STRAY_M of the labelled hair: a generated model's thin painted
    tendrils and wisps round the hair's outline, too thin to settle or to join over their neighbours (left on the
    model, they stood as dark wires round the regrown hair, 2026-11-26)."""
    middles = points[faces].mean(axis=1)
    near = cKDTree(middles[labels]).query(middles[loose], distance_upper_bound=STRAY_M, workers=-1)[0] < STRAY_M
    found = np.zeros(len(faces), dtype=bool)
    found[np.flatnonzero(loose)[near]] = True
    return found


def connected_to(candidate, top, neighbours):
    """The candidate triangles in a piece (joined over the triangles' edges) holding one of the `top` triangles."""
    inside = np.flatnonzero(candidate)
    _, piece = connected_components(neighbours[candidate][:, candidate], directed=False)
    top_pieces = np.unique(piece[np.searchsorted(inside, np.intersect1d(top, inside))])
    labels = np.zeros(len(candidate), dtype=bool)
    labels[inside[np.isin(piece, top_pieces)]] = True
    return labels


def closeup_picture(path):
    """The close-up photograph at CLOSEUP's size (sRGB, 0 to 1)."""
    return np.asarray(Image.open(path).convert("RGB").resize((CLOSEUP["size"], CLOSEUP["size"]))) / 255.0


def on_photo(places, model_pupils, photo_pupils):
    """`places` (x, y on the model's front, y up) laid on the photo (column, row) by the similarity taking the model's
    pupils onto the photo's, the subject's right first on both."""
    model = model_pupils[:, 0] + 1j * model_pupils[:, 1]
    photo = photo_pupils[:, 0] - 1j * photo_pupils[:, 1]
    scale = (photo[1] - photo[0]) / (model[1] - model[0])
    laid = scale * (places[:, 0] + 1j * places[:, 1]) + photo[0] - scale * model[0]
    return np.c_[laid.real, -laid.imag]


def front_seen(middles, view):
    """Which triangle `middles` the model's front view (`eyes.front_view`) shows: within PHOTO_HAIRLINE's `front_m`
    of its front-most surface at their place."""
    cols = np.round((middles[:, 0] - view["xs"][0]) / eyes.STEP_M).astype(int)
    rows = np.round((middles[:, 1] - view["ys"][0]) / eyes.STEP_M).astype(int)
    inside = (cols >= 0) & (cols < len(view["xs"])) & (rows >= 0) & (rows < len(view["ys"]))
    seen = np.zeros(len(middles), dtype=bool)
    seen[inside] = middles[inside, 2] > view["depth"][rows[inside], cols[inside]] - PHOTO_HAIRLINE["front_m"]
    return seen


def photo_hairline(points, faces, uv, texture, picture, labels):
    """The skin triangles beside the paint's hair (`labels`) that the close-up `picture` (`closeup_picture`) sees as
    hair over the model's front (PHOTO_HAIRLINE): the photo's hairline where the paint's lies outside it."""
    view = eyes.front_view(points, faces, uv, texture)
    model_pupils = eyes.pupils(view, eyes.nose_tip(view))
    middles = points[faces].mean(axis=1)
    laid = np.floor(on_photo(middles, model_pupils, eyes.photo_pupils(picture))).astype(int)
    inside = ((laid >= 0) & (laid < CLOSEUP["size"])).all(axis=1)
    seen_hair = np.zeros(len(faces), dtype=bool)
    seen_hair[inside] = photo_hair(picture)[laid[inside, 1], laid[inside, 0]]
    over = middles[:, 1] > model_pupils[:, 1].mean() + PHOTO_HAIRLINE["over_pupils"] * np.linalg.norm(
        model_pupils[1] - model_pupils[0])
    near = cKDTree(middles[labels]).query(middles, distance_upper_bound=PHOTO_HAIRLINE["near_m"], workers=-1)[0] \
        < PHOTO_HAIRLINE["near_m"]
    return seen_hair & front_seen(middles, view) & over & near & ~labels


def closeup_hair(path):
    """The hair's colour in the close-up photograph the model was made from (`fibre.measured`: sRGB and CIELAB
    medians, the lightness's spread), read over the photo's whole hair (`photo_hair`)."""
    picture = closeup_picture(path)
    return fibre.measured(picture[photo_hair(picture)])


def backdrop_of(lab):
    """The photo's plain backdrop: the pixels joined to the picture's edge that are smooth (the lightness's local
    spread under CLOSEUP["smooth"]) and within CLOSEUP["backdrop_delta"] of its top corners' colour (a studio
    backdrop lightens toward its middle). A silver bob is the
    backdrop's light grey (round 3, 2026-11-27: L 74 to 82 against 81), but never smooth: its strands' spread is 3 to
    7, the backdrop's 0.15."""
    size = len(lab)
    corner = size // 16
    backdrop = np.median(np.concatenate([lab[:corner, :corner].reshape(-1, 3), lab[:corner, -corner:].reshape(-1, 3)]),
                         axis=0)
    mean = ndimage.uniform_filter(lab[..., 0], CLOSEUP["smooth_px"])
    spread = np.sqrt(np.maximum(ndimage.uniform_filter(lab[..., 0] ** 2, CLOSEUP["smooth_px"]) - mean ** 2, 0.0))
    plain = (spread < CLOSEUP["smooth"]) & (np.linalg.norm(lab - backdrop, axis=-1) < CLOSEUP["backdrop_delta"])
    pieces, _ = ndimage.label(plain)
    edge = np.unique(np.concatenate([pieces[0], pieces[-1], pieces[:, 0], pieces[:, -1]]))
    return np.isin(pieces, edge[edge > 0])


def photo_hair(picture):
    """The photo's hair (sRGB 0..1, a plain backdrop): its colour read first under the head's top (the first rows of
    the picture's middle, CLOSEUP["columns"], off the backdrop, `backdrop_of`, then CLOSEUP["rows"] of the picture
    under them); then every pixel off the backdrop down to CLOSEUP["chin"] of the pupils' distance under them (a
    scarf's cream is a silver bob's colour, a beard the hair's) that lies nearer that colour than the cheeks' and
    within CLOSEUP["hair_delta"] of it, joined to the top.
    Round 3 (2026-11-27): read under the top alone, a wavy head's lighter lengths were left out."""
    size = len(picture)
    lab = rgb2lab(picture)
    differs = ~backdrop_of(lab)
    left, right = (int(share * size) for share in CLOSEUP["columns"])
    rows = np.flatnonzero(differs[:, left:right].mean(axis=1) > CLOSEUP["filled"])
    first = int(rows[0])
    low, high = (first + int(share * size) for share in CLOSEUP["rows"])
    top = np.zeros(differs.shape, dtype=bool)
    top[low:high, left:right] = differs[low:high, left:right]
    hair = np.median(lab[top], axis=0)
    pupils = eyes.photo_pupils(picture)
    gap = float(np.linalg.norm(pupils[1] - pupils[0]))
    cheeks = np.zeros(differs.shape, dtype=bool)
    for column, row in pupils:
        cheeks[int(row + CLOSEUP["cheek"][0] * gap):int(row + CLOSEUP["cheek"][1] * gap),
               int(column - CLOSEUP["cheek"][2] * gap):int(column + CLOSEUP["cheek"][2] * gap)] = True
    skin = np.median(lab[cheeks], axis=0)
    to_hair, to_skin = np.linalg.norm(lab - hair, axis=-1), np.linalg.norm(lab - skin, axis=-1)
    candidate = differs & (to_hair < to_skin) & (to_hair < CLOSEUP["hair_delta"])
    candidate[int(pupils[:, 1].mean() + CLOSEUP["chin"] * gap):] = False
    pieces, _ = ndimage.label(candidate | top)
    return np.isin(pieces, np.unique(pieces[top])) & (candidate | top)
