"""A generated man's beard split off and regrown as short facial-hair strands (`beard_split`, `beard_strands`).

TRELLIS.2 makes a beard and stubble as lumpy solid skin painted dark. Its triangles are the photo's own beard
(`beard_labels`: SAM 3's read, `beard_read.py`, laid on the head as the skin step lays the photo, `photo_on_front`):
what the head shows from the front within the jaw line carried down its own jaw front, and the jaw's underside down
to what is left of the photo's neckline (`under_jaw`, `underside_reach`), within the jaw's region: under the nose, over the throat (THROAT_M under the eyes),
in front of the ears.
Under it the skin is the same triangles smoothed in place (Taubin's, TAUBIN rounds, the beard's edge held, so the
lumps go and the jaw keeps its size): the head's own faces, wearing the photo's own beard (`skin.photo_beard`). The
strands are rooted on that skin at a beard's density (DENSITY: some 60 to 100 hairs a cm2 on a full beard's cheeks and
chin), the style's stubble at the beard's edge rising to its full length inside (`beard_lengths`: the
model's lumps stand only a millimetre or two, far short of the hairs the close-up shows), leaving the skin out at
OUT_ANGLE and lying down the jaw (gravity along the skin), curled a little each its own way (CURL), a beard hair's
thickness (RADIUS). Under the chin (NECK_UNDER_NOSE_M under the nose) the roots thin out towards the beard's edge over
NECK_FADE_M (`neck_kept`), the photo's neckline softened, and over the chin's line over EDGE_FADE_M. The chin
(`chin_point`) grows the style's chin length, the chin and under the mouth's corners its grey share (`beard_white`,
`grey_weight`, the grey strands WHITE_THICKER, the moustache's MOUSTACHE_THINNER); the cheeks and the moustache keep the
style's share of their roots (`beard_thinned`), the hairs lie flat (OUT_ANGLE); the moustache turns out to its sides
(`grown_way`). Its colour is read on the beard's darkest triangles (DARKEST), or on the close-up's beard hairs
(`photo_beard_colour`) when there is one.

No strand roots on the nose or grows into it (`nose_under`, `off_nose`): the nose under its tip down to its base (the
subnasale: the first place under the tip, NOSE["recede_m"] behind it, where the face's middle stops receding) is no
beard's, a root within over_cloth.NOSTRIL_CLEAR_M of it is dropped and a strand reaching it ends before it. The nostrils' dark
paint is labelled beard, and on the hoodie man moustache hairs rooted on the nose's underside grew up into his
nostrils (#223 hair fix, 2026-12-01: 134 roots within 12 mm under his nose's tip). The nose's places go to the groom
(`beard_nose`) so the drawing keeps the beard off it again once the strands are moved onto the body's skin.

No beard on the ear (`beard_room`, EARS_FRONT_M): TRELLIS.2 paints the crease along the ear's lower rim and its lobe
dark, joined to the beard at the jaw's corner, and while the room reached 1 cm behind the head's middle (the ears lie
some 2 to 5 cm in front of it on the hoodie man's head) 1672 of his beard's roots stood on his ears' rims and lobes
(#223 beard, 2026-12-01, read off groom.npz), drawn as a dark whisker clump at each earlobe and black blotches in the
ear once moved onto the body's skin. Each root's way out of its skin goes to the groom (`beard_normals`), so the
drawing moves it onto the body's skin along that way (`over_cloth.rooted_along`)."""
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from skimage.color import rgb2lab

from tools.characters.generated import eyes, labels, over_cloth, skin
from tools.characters.whole import hair

THROAT_M = 0.16
MOUTH_UNDER_NOSE_M = 0.035
EARS_FRONT_M = 0.02  # the beard reaches back to this far in front of the head's middle (the ears' front: the hoodie
# man's ear bands lay 0 to 2.3 cm in front of it, his beard's back edge at the jaw's corner 2.3 to 2.8 cm; at 1 cm
# behind it, the room took his ears in whole)
OVER_NOSE_M = 0.004  # and up to just over the nose's tip (the moustache under it)
# rounds, shrink, swell: the pass band (1/shrink + 1/swell, 0.01) keeps only the jaw's broad shape, some 5 cm and up.
# At (400, 0.5, -0.53) (pass band 0.11) and (1200, 0.5, -0.51) (0.04) the hoodie man's chin knobs, 1.5 to 2 cm across
# and some 5 mm high, passed and stood through his beard as pale lumps (2026-11-28)
TAUBIN = (4000, 0.5, -0.5025)
DENSITY = 0.8e6  # hairs a m2 (a full beard; a style's `beard_density_m2`, read off the close-up, before it)
FULL_FROM_EDGE_M = 0.004  # a beard hair's length rises from stubble at the beard's edge to full this far in: the
# photo's beard is trimmed, full to within some 4 mm of its cheek line and neckline. At 0.012 half the hoodie man's
# roots (SAM 3's edge is ragged, with holes) were stubble, his strands' median 4.7 mm for a style of 5 and 9
# (#223 beard55, 2026-12-05)
DARKEST = 30  # the beard's colour read on its darkest this percent (the paint mixes the skin between its hairs)
LENGTH_SPREAD = 0.3
OUT_ANGLE = 0.12  # the share of a strand's first direction straight out of the skin (a trimmed beard's hairs lie
# flat along their growth; at 0.3 the hoodie man's beard stood out as a heavy full mass, 2026-12-01)
POINTS = 8
CURL = 0.35  # a strand's tip turned off its way by up to this share of its length
RADIUS = 0.00005
WHITE_THICKER = 2.5  # a grey strand's radius over RADIUS: sub-pixel at the close-up, the photo's lit grey hairs read
# as lines a pixel or two wide and the drawn ones not at all (beard3, 2026-12-01)
MOUSTACHE_THINNER = 0.7  # a moustache strand's radius over RADIUS: the photo's moustache is lighter than the chin's
# beard, its skin showing between finer hairs (beard4, 2026-12-01)
GREY_FULL_M = 0.03  # the chin's grey share (a style's `beard_chin_white_share`) holds this far from the chin's point,
GREY_REACH_M = 0.06  # and fades out to the beard's own by this far: the photo's grey runs over the chin and under the
# mouth's corners and thins out up the cheeks; over CHIN_REACH_M it showed on the chin's point alone (beard4)
HAIR_SHARE = 15  # percent: the beard's hairs are the darkest this share of the photo beard's pigmented pixels, the
# dense jaw's own (the hoodie man's jaw median L 10.1, this share 12.6). The darker half mixed in the lit skin between
# the hairs (L 23.1, chroma 15: fitted melanin 0.68, the beard drawn ginger, #223 beard55, 2026-12-05)
GREY_HAIR = {"light": 40.0, "chroma": 10.0}  # a grey hair's pixel: lighter and greyer than this (the hoodie man's grey
# chin hairs L 64, chroma 6: 1.6% of his beard), their own share (`beard_white`), never in the pigmented hairs' colour
SEED = 226
UNDER_FACING = 0.0  # the jaw's underside: its outward normal points down (the neck's front, under it, faces up)
JAW_RECEDE_M = 0.01  # the head's own jaw front runs down from the photo's jaw line while it stays within this of the
# line's depth: the generated head's jaw is bigger than the photo's (the hoodie man's ends 10 to 17 mm under the
# photo's jaw line laid on it, its chin's front bare under a beard cut at the line, 2026-12-05)
JAW_LINE_M = 0.003  # the jaw's underside lies under the photo's jaw line (the beard's lowest place in its column,
# as carried down the head's jaw, `jaw_line`), at most this over it: facing down near the beard, the hoodie man's lips
# (half their lumpy faces face down) were read as the underside and settled into the beard, 96% of the faces the photo
# saw bare between his lips, the strands rooted over his mouth (#223 face, 2026-12-16)
NECKLINE_MAX_M = 0.04  # the photo's beard is read no further than this under its jaw line (a beard's neckline)
NECKLINE_SMOOTH_M = 0.005  # the neckline's depth under the jaw smoothed along the jaw over this (SAM 3's edge is
# ragged by a few pixels; a trimmed neckline is not)
NECK_UNDER_NOSE_M = 0.06
NECK_FADE_M = 0.004  # the photo's neckline is a trimmed line: softened over this, never faded down the neck (at
# 0.025, the paint's ragged edge's fade, the photo's 1 cm band under the jaw was thinned away, 2026-12-05)
EDGE_FADE_M = 0.006  # over the chin's line the roots thin out over this to the beard's edge (a soft cheek line: cut
# whole there, a dense beard ended on a drawn line, 2026-12-01)
CHIN_REACH_M = 0.045  # the chin's longer and greyer hairs (a style's `beard_chin_length_m`, `beard_chin_white_share`)
# fade out this far from the chin's point (`chin_point`); CHIN's place under the nose missed a generated head's chin
# (its head some 1.3 times a real one: the grey fell on the lip, 2026-12-01)
MIDDLE_BAND_M = 0.01  # the chin's point is looked for this close to the face's middle
MOUSTACHE_OUT = 0.5  # over the mouth (MOUTH_UNDER_NOSE_M under the nose) a hair turns out to its side by this share,
MOUSTACHE_HALF_M = 0.03  # within this of the face's middle (the cheeks beside it grow down)
# the nose: its middle column (COLUMN_M wide) read in BIN_M slices down from the tip over SEARCH_M; its base is the
# first slice RECEDE_M behind the tip after which the column recedes less than FLAT_M over the next AHEAD slices; the
# nose is what lies between the base and the tip within HALF_M of the face's middle
NOSE = {"column_m": 0.0015, "bin_m": 0.001, "search_m": 0.03, "recede_m": 0.005, "flat_m": 0.001, "ahead": 3,
        "half_m": 0.022}


def beard_room(points, faces, frame):
    """Where a beard may be: the jaw's region (under the nose's tip, over the throat, in front of the ears)."""
    middles = points[faces].mean(axis=1)
    eyes = frame["eyes_middle"]
    return ((middles[:, 1] < frame["nose"][1] + OVER_NOSE_M) & (middles[:, 1] > eyes[1] - THROAT_M)
            & (middles[:, 2] > frame["centre"][2] + EARS_FRONT_M))


def nose_base(points, frame):
    """The height (y) of the nose's base (the subnasale) under its tip, read on the face's front (in front of the
    head's middle), or the tip's less SEARCH_M when it is not found: see NOSE."""
    tip = frame["nose"]
    column = points[(np.abs(points[:, 0] - frame["middle_x"]) < NOSE["column_m"]) & (points[:, 2] > frame["centre"][2])]
    under = tip[1] - column[:, 1]
    inside = (under >= 0.0) & (under < NOSE["search_m"])
    column, under = column[inside], under[inside]
    slices = np.floor(under / NOSE["bin_m"]).astype(int)
    front = np.full(int(NOSE["search_m"] / NOSE["bin_m"]) + 1, -np.inf)
    np.maximum.at(front, slices, column[:, 2])
    for index in range(len(front) - NOSE["ahead"]):
        ahead = front[index + 1:index + 1 + NOSE["ahead"]]
        if (np.isfinite(front[index]) and tip[2] - front[index] >= NOSE["recede_m"]
                and np.isfinite(ahead).all() and front[index] - ahead.min() < NOSE["flat_m"]):
            return tip[1] - index * NOSE["bin_m"]
    return tip[1] - NOSE["search_m"]


def nose_under(points, faces, frame):
    """The nose's places under its tip (its triangles' middles from its base, `nose_base`, up to the tip, within
    NOSE's half_m of the face's middle): the nostrils, their wings and the column between them."""
    middles = points[faces].mean(axis=1)
    base = nose_base(points, frame)
    return middles[(middles[:, 1] >= base) & (middles[:, 1] <= frame["nose"][1])
                   & (np.abs(middles[:, 0] - frame["middle_x"]) < NOSE["half_m"])
                   & (middles[:, 2] > frame["centre"][2])]


def off_nose(strands, nose):
    """The strands (strands x points x 3, roots first) kept off the `nose` (places, `nose_under`) by
    over_cloth.NOSTRIL_CLEAR_M (`over_cloth.ended_before`): (the strands, which are kept)."""
    if not len(nose) or not len(strands):
        return strands, np.ones(len(strands), bool)
    near = cKDTree(nose).query(strands.reshape(-1, 3), workers=-1)[0] < over_cloth.NOSTRIL_CLEAR_M
    return over_cloth.ended_before(strands, near.reshape(strands.shape[:2]))


def photo_read(marks, shape):
    """SAM 3's beard read (bool, `shape`; marks.json's `beard`, `beard_read.py`) as it is, not clipped to the jaw line
    as `skin.photo_beard` clips it: the band under the jaw is read off it."""
    read = np.zeros(shape, bool)
    for row, first, past in marks["beard"]["runs"]:
        read[row, first:past] = True
    return read


def photo_on_front(head, raw, photo, marks, pupils):
    """The photo's beard laid on the head seen from the front as the skin step lays the photo (`skin.registered` on
    the model's own `raw` paint, from its painted `pupils` onto the photo's): {grid (`skin.front_grid`), front (within
    the jaw line, `skin.photo_beard`), whole (SAM 3's read, `photo_read`)}, each a share per front pixel. `head`: the
    head's (points in metres, triangles, uv)."""
    view = eyes.front_view(*head, raw)
    _, photo_pupils, _ = eyes.photo_iris(photo)
    grid = skin.front_grid(*head, raw, skin.face_box(eyes.nose_tip(view)), skin.STEP_M)
    warp, _ = skin.registered(grid, photo, skin.similarity(np.asarray(pupils), photo_pupils))
    column, row = skin.mapped(warp, grid["xs"], grid["ys"])

    def laid(mask):
        return ndimage.map_coordinates(mask.astype(float), [row, column], order=1, mode="constant")
    return {"grid": grid, "front": laid(skin.photo_beard(marks, photo.shape[:2])),
            "whole": laid(photo_read(marks, photo.shape[:2]))}


def jaw_front(grid, front, whole):
    """The photo's beard within the jaw line (`front`, a share per front pixel, rows going up) carried down the head's
    own jaw front where SAM 3's read (`whole`) goes on under the line: in each column, below the beard's lowest pixel
    while the read holds and the head is seen within JAW_RECEDE_M of that pixel's depth (no further than
    NECKLINE_MAX_M). Carried on depth alone, the jaw's sides ran 4 cm down the neck's sides, which stand as far
    forward."""
    carried = front > 0.5
    read = whole > 0.5
    depth = np.where(grid["seen"], grid["depth"], -np.inf)
    reach = int(NECKLINE_MAX_M / skin.STEP_M)
    for column in np.flatnonzero(carried.any(axis=0)):
        jaw = int(np.argmax(carried[:, column]))
        start = max(jaw - reach, 0)
        below = ((depth[start:jaw, column] >= depth[jaw, column] - JAW_RECEDE_M) & read[start:jaw, column])[::-1]
        rows = np.argmin(below) if not below.all() else len(below)
        carried[jaw - rows:jaw, column] = True
    return carried


def neckline_depth(front, whole):
    """How far the photo's beard reaches under its jaw line (m, one per front column; front pixels' rows going up):
    from the lowest pixel of the beard `front` (within the jaw line) down through SAM 3's `whole` read while it holds,
    no further than NECKLINE_MAX_M, smoothed along the jaw over NECKLINE_SMOOTH_M (0 where the column has no beard)."""
    inside, read = front > 0.5, whole > 0.5
    depth = np.zeros(front.shape[1])
    for column in np.flatnonzero(inside.any(axis=0)):
        jaw = int(np.argmax(inside[:, column]))
        below = read[:jaw, column][::-1]
        depth[column] = (np.argmin(below) if not below.all() else len(below)) * skin.STEP_M
    depth = np.minimum(depth, NECKLINE_MAX_M)
    held = inside.any(axis=0).astype(float)
    sigma = NECKLINE_SMOOTH_M / skin.STEP_M
    return ndimage.gaussian_filter1d(depth * held, sigma) / np.maximum(ndimage.gaussian_filter1d(held, sigma), 1e-6) \
        * held


def underside_reach(seen, carried, middles):
    """How far the jaw's underside is a beard's at each of the `middles` (m, `under_jaw`'s reach): the photo's read
    left under the beard the jaw's front already carries (`neckline_depth` from `jaw_front`'s `carried`, never from
    the jaw line, `photo_on_front`'s `seen` front). The read under the jaw line is one band, laid down the head's own
    jaw front first. Measured from the line, it was laid twice, down the hoodie man's jaw front (11.5 mm at his chin)
    and again under it, his beard hanging some 1 cm under the photo's at matched eyes (#223 face, 2026-12-16)."""
    return np.interp(middles[:, 0], seen["grid"]["xs"], neckline_depth(carried, seen["whole"]))


def jaw_line(grid, carried):
    """The beard's lowest height in each front column (m; `carried`, `jaw_front`'s, rows going up), -inf where the
    column has none."""
    beard = carried > 0.5
    lowest = np.asarray(grid["ys"], float)[np.argmax(beard, axis=0)]
    return np.where(beard.any(axis=0), lowest, -np.inf)


def under_jaw(points, faces, frame, front, reach, line):
    """Which triangles are the jaw's underside within the photo's beard: facing down (their outward normal, away from
    the head's middle, at least UNDER_FACING down), no further from the `front` beard (the jaw line) than `reach`
    (m, each triangle's: the photo's neckline depth under the jaw, `neckline_depth`) and under the jaw line's height
    `line` (m, each triangle's, `jaw_line`) or at most JAW_LINE_M over it (the lips face down too). The photo sees
    that band under the jaw edge-on, so it is read in the photo as depth under the jaw line and laid on the underside,
    never on the neck's front (laid straight, the band rooted down the throat)."""
    corners = points[faces]
    middles = corners.mean(axis=1)
    normal = hair.unit(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]))
    normal = normal * np.sign(np.einsum("pi,pi->p", normal, middles - frame["centre"]) + 1e-12)[:, None]
    if not front.any():
        return np.zeros(len(faces), bool)
    jaw = cKDTree(middles[front]).query(middles, workers=-1)[0]
    return (normal[:, 1] < -UNDER_FACING) & (jaw <= reach) & (middles[:, 1] <= line + JAW_LINE_M) & ~front


def beard_labels(points, faces, colours, frame, scalp_hair, seen):
    """Each triangle's beard label (never one of the scalp's hair) and the beard's colour model: the photo's own beard
    (`photo_on_front`'s `seen`) where the head shows it from the front, within the jaw line, and the jaw's underside
    down to the photo's neckline (`under_jaw`) under its jaw line (`jaw_line`, JAW_LINE_M), in one piece with it, all
    within the jaw's region (`beard_room`), its holes settled over the triangles' neighbours (`labels.settled`: the
    lumps' sides the front does not see left the hoodie man's beard a sieve, half its roots dropped as at an edge,
    2026-12-05). Read off the model's paint (to
    2026-12-05) the beard's edge under the jaw was the paint's ragged shade, rooted on the neck."""
    middles = points[faces].mean(axis=1)
    grid = seen["grid"]
    room = beard_room(points, faces, frame) & ~scalp_hair
    carried = jaw_front(grid, seen["front"], seen["whole"]).astype(float)
    front = room & skin.visible(grid, middles) & (skin.at_points(grid, carried, middles) > 0.5)
    reach = underside_reach(seen, carried, middles)
    line = jaw_line(grid, carried)[np.clip(np.searchsorted(grid["xs"], middles[:, 0]), 0, len(grid["xs"]) - 1)]
    under = room & under_jaw(points, faces, frame, front, reach, line)
    neighbours = labels.adjacency(points, faces)
    read = front | under
    beard = labels.connected_to(room & (read | (labels.settled(read.astype(float), neighbours) > 0.5)),
                                np.flatnonzero(front), neighbours)
    dark = colours[beard][:, 0] <= np.percentile(colours[beard][:, 0], DARKEST)
    return beard, labels.colour_model(colours[beard][dark])


def welded(points, faces):
    """The points merged where they coincide (a generated mesh splits them along its texture's seams): (unique
    points, each point's unique index)."""
    unique, index = np.unique(np.round(points / 1e-7).astype(np.int64), axis=0, return_inverse=True)
    merged = np.zeros((len(unique), 3))
    np.add.at(merged, index.ravel(), points)
    counts = np.bincount(index.ravel(), minlength=len(unique))[:, None]
    return merged / counts, index.ravel()


def taubin(points, faces, held):
    """The points smoothed TAUBIN rounds over the triangles' edges, the `held` points kept."""
    edges = np.vstack([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    count = len(points)
    graph = coo_matrix((np.ones(len(edges) * 2), (np.r_[edges[:, 0], edges[:, 1]], np.r_[edges[:, 1], edges[:, 0]])),
                       shape=(count, count)).tocsr()
    graph.data[:] = 1.0
    degree = np.maximum(np.asarray(graph.sum(axis=1)), 1.0)
    moved = points.copy()
    rounds, shrink, swell = TAUBIN
    for _ in range(rounds):
        for factor in (shrink, swell):
            step = factor * (graph @ moved / degree - moved)
            moved = moved + np.where(held[:, None], 0.0, step)
    return moved


def beard_split(points, faces, beard):
    """The skin under the beard: (smoothed points for every point of the model, outward normals per point of the
    smoothed skin). Only the beard's points move; its edge (points
    shared with other triangles) holds."""
    merged, index = welded(points, faces)
    welded_faces = index[faces]
    inside = np.zeros(len(merged), dtype=bool)
    inside[np.unique(welded_faces[beard])] = True
    edge = np.zeros(len(merged), dtype=bool)
    edge[np.unique(welded_faces[~beard])] = True
    smooth = taubin(merged, welded_faces[beard], ~inside | edge)
    normals = vertex_normals(smooth, welded_faces[beard])
    return smooth[index], normals[index]


def vertex_normals(points, faces):
    """Area-weighted point normals of the triangles (0 for a point on none)."""
    corners = points[faces]
    face_normal = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    normals = np.zeros_like(points)
    for corner in range(3):
        np.add.at(normals, faces[:, corner], face_normal)
    return hair.unit(normals)


def oriented(normals, places, frame):
    """The normals turned to face out of the head (away from its middle's upright, a little down)."""
    away = places - frame["centre"]
    away[:, 1] *= 0.3
    return normals * np.sign(np.einsum("pi,pi->p", normals, away) + 1e-12)[:, None]


def beard_lengths(places, smooth, faces, beard, chin, style):
    """Each root's beard length: the style's stubble at the beard's edge rising to its full length (both read off the
    close-up) FULL_FROM_EDGE_M in, the chin's own (`beard_chin_length_m`) on it (`chin_weight`)."""
    edge = smooth[np.unique(faces[~beard])]
    inward = cKDTree(edge).query(places, workers=-1)[0]
    stubble, full = style["beard_stubble_m"], style["beard_length_m"]
    full = full + (style.get("beard_chin_length_m", full) - full) * chin_weight(places, chin)
    return stubble + (full - stubble) * np.clip(inward / FULL_FROM_EDGE_M, 0.0, 1.0)


def neck_kept(places, smooth, faces, beard, frame, rng):
    """Which roots are kept: fewer towards the beard's edge (none at it), over NECK_FADE_M under the chin's line and
    EDGE_FADE_M over it."""
    edge = smooth[np.unique(faces[~beard])]
    inward = cKDTree(edge).query(places, workers=-1)[0]
    neck = places[:, 1] < frame["nose"][1] - NECK_UNDER_NOSE_M
    share = np.clip(inward / np.where(neck, NECK_FADE_M, EDGE_FADE_M), 0.0, 1.0)
    return rng.random(len(places)) < share * share * (3.0 - 2.0 * share)


def chin_point(places, frame):
    """The chin's point: of the roots within MIDDLE_BAND_M of the face's middle, the one furthest down and forward
    (its lowest y less z), the chin's front corner."""
    middle = places[np.abs(places[:, 0] - frame["middle_x"]) < MIDDLE_BAND_M]
    middle = middle if len(middle) else places
    return middle[np.argmax(middle[:, 2] - middle[:, 1])]


def chin_weight(places, chin):
    """How much each place is the chin's: one at the `chin` point (`chin_point`), none CHIN_REACH_M from it."""
    share = np.clip(1.0 - np.linalg.norm(places - chin, axis=1) / CHIN_REACH_M, 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


def grey_weight(places, chin):
    """How much each place takes the chin's grey: all within GREY_FULL_M of the `chin` point (`chin_point`), none from
    GREY_REACH_M, eased between."""
    share = np.clip((GREY_REACH_M - np.linalg.norm(places - chin, axis=1)) / (GREY_REACH_M - GREY_FULL_M), 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


def beard_white(places, chin, style, rng):
    """Which strands are grey (white): the style's `beard_white_share` over the beard, rising to its
    `beard_chin_white_share` on the chin and under the mouth's corners (`grey_weight`), both read off the close-up."""
    share = style.get("beard_white_share", 0.0)
    share = share + (style.get("beard_chin_white_share", share) - share) * grey_weight(places, chin)
    return rng.random(len(places)) < share


def over_mouth(places, frame):
    """Which places are the moustache's: over the mouth (MOUTH_UNDER_NOSE_M under the nose), MOUSTACHE_HALF_M either
    side of the face's middle."""
    return (places[:, 1] > frame["nose"][1] - MOUTH_UNDER_NOSE_M) \
        & (np.abs(places[:, 0] - frame["middle_x"]) < MOUSTACHE_HALF_M)


def grown_way(places, normal, frame):
    """Each root's way along the skin before its own scatter: down the cheeks and chin (down laid on the skin), and
    over the mouth (`over_mouth`) turned out to its side by MOUSTACHE_OUT."""
    side = np.zeros((len(places), 3))
    side[:, 0] = np.sign(places[:, 0] - frame["middle_x"])
    return hair.tangent(np.array([0.0, -1.0, 0.0]) + MOUSTACHE_OUT * side * over_mouth(places, frame)[:, None], normal)


def beard_thinned(places, chin, frame, style, rng):
    """Which roots are kept: the style's `beard_cheek_share` on the cheeks and `beard_moustache_share` over the mouth
    (`over_mouth`), all of them on the chin (`chin_weight`), both read off the close-up (a trimmed beard shows its
    skin on the cheeks; kept whole, the hoodie man's cheeks drew a dark mass, 2026-12-01)."""
    share = np.where(over_mouth(places, frame), style.get("beard_moustache_share", 1.0),
                     style.get("beard_cheek_share", 1.0))
    share = share + (1.0 - share) * chin_weight(places, chin)
    return rng.random(len(places)) < share


def photo_beard_colour(path, marks):
    """The close-up photo's (at `path`) beard hairs' colour (`hairs_colour`) over its beard (`skin.photo_beard`, off
    its `marks`, marks.json's with `beard_read.py`'s beard): (sRGB, CIELAB)."""
    photo = np.asarray(Image.open(path).convert("RGB"), float) / 255.0
    return hairs_colour(photo, skin.photo_beard(marks, photo.shape[:2]))


def hairs_colour(photo, beard):
    """The pigmented hairs' colour of the photo's (sRGB 0..1) `beard` pixels: (sRGB, CIELAB) medians over the darkest
    HAIR_SHARE percent of its pixels that are not a grey hair's (GREY_HAIR). The model's painted beard read darker
    (the hoodie man's L 11.4 against the photo's hairs' 14.1, 2026-12-01)."""
    lab = rgb2lab(photo)
    grey = (lab[..., 0] > GREY_HAIR["light"]) & (np.hypot(lab[..., 1], lab[..., 2]) < GREY_HAIR["chroma"])
    pigmented = beard & ~grey
    hairs = pigmented & (lab[..., 0] <= np.percentile(lab[..., 0][pigmented], HAIR_SHARE))
    return np.median(photo[hairs], axis=0), np.median(lab[hairs], axis=0)


def beard_strands(smooth, faces, beard, normals, frame, style, nose=np.zeros((0, 3))):
    """The beard's strands, kept off the `nose` (`off_nose`): (counts, points (n x 3), radius per point, which
    strands are grey, each root's way out of its skin)."""
    rng = np.random.default_rng(SEED)
    triangles = faces[beard]
    corners = smooth[triangles]
    area = np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1).sum() / 2.0
    places, picked, weights = hair.on_triangles(smooth, triangles, int(area * style.get("beard_density_m2", DENSITY)),
                                                rng)
    kept = neck_kept(places, smooth, faces, beard, frame, rng)
    places, picked, weights = places[kept], picked[kept], weights[kept]
    chin = chin_point(places, frame)
    kept = beard_thinned(places, chin, frame, style, rng)
    places, picked, weights = places[kept], picked[kept], weights[kept]
    normal = hair.unit(np.einsum("pc,pcd->pd", weights, normals[triangles[picked]]))
    normal = oriented(normal, places, frame)
    length = beard_lengths(places, smooth, faces, beard, chin, style) * (
        1.0 + rng.uniform(-LENGTH_SPREAD, LENGTH_SPREAD, len(places)))
    down = grown_way(places, normal, frame)
    way = hair.unit(down * (1.0 - OUT_ANGLE) + normal * OUT_ANGLE + rng.normal(0.0, 0.15, (len(places), 3)))
    curl = hair.unit(np.cross(way, rng.normal(size=(len(places), 3))))
    along = np.linspace(0.0, 1.0, POINTS)
    lying = hair.unit(way[:, None] * (1.0 - 0.5 * along[None, :, None]) + down[:, None] * 0.5 * along[None, :, None])
    steps = lying * (length / (POINTS - 1))[:, None, None]
    path = places[:, None] + np.concatenate([np.zeros((len(places), 1, 3)), np.cumsum(steps[:, 1:], axis=1)], axis=1)
    path += curl[:, None] * (CURL * rng.random(len(places)) * length)[:, None, None] * (along ** 2)[None, :, None]
    taper = 1.0 - 0.6 * np.clip((along - 0.7) / 0.3, 0.0, 1.0)
    white = beard_white(places, chin, style, rng)
    thick = np.where(white, WHITE_THICKER, np.where(over_mouth(places, frame), MOUSTACHE_THINNER, 1.0))
    radius = (RADIUS * thick)[:, None] * taper[None, :]
    path, kept = off_nose(path, nose)
    return (np.full(int(kept.sum()), POINTS, np.int64), path[kept].reshape(-1, 3), radius[kept].ravel(), white[kept],
            normal[kept])
