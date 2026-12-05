"""A head of hair grown from its roots by the photo's lines (#223 hair47): guides combed off the crown along the
skull, lifted to a thickness, falling under gravity past the skull's widest place, cut where the photo's hair ends
(the bob's end line beside the face, the fringe's over the brows) and turned under over the last of their length.
The shell TRELLIS.2 paints is not read for the shape; the hair step's scalp and roots are kept.

`blender_groom.py` (Blender, Geometry Nodes) grows every root's strand off these guides and draws the locks.

    python -m tools.characters.generated.photo_groom guides <hair folder> <head.glb> <photo> <guides.npz> [--layer-scale s]
    python -m tools.characters.generated.hair_settle <guides.npz> <hair folder> <settled.npz>  (optional: settled)
    blender -b --python blender_groom.py -- <guides.npz> <strands.npz>
    python -m tools.characters.generated.photo_groom groom <strands.npz> <guides.npz> <hair folder> <out folder>

Experimental (#223 hair47, 2026-12-05): measured and drawn on c against the shell groom, not yet better at full size
(the fringe a blunt shelf, the sides a straight curtain); nothing in the route runs it.
"""
import argparse
import json
import pathlib

import numpy as np
import trimesh
from scipy import ndimage
from scipy.spatial import cKDTree
from skimage.color import rgb2lab

from tools.characters.generated import eyes, labels, scalp, strands
from tools.characters.whole import hair

GUIDES = 4000
STEP_M = 0.002  # a guide grows this far a step
STEPS = 200
LIFT = 0.8  # leaving its root a guide stands out of the scalp this much against its comb
LAYER_M = (0.003, 0.016)  # a guide's height over the skull: the hairline's, and how much more the crown's lies over it
LAYER_RISE_M = 0.08
HOLD = 0.5  # how much of its height's error a guide mends a step
FALL = 0.22  # how far each step turns toward gravity (along the skull where it lies on it, straight down off it)
FREE_M = 0.012  # further than this over its height a guide hangs free of the skull
TURN_UNDER_M = 0.02  # over this last length before its cut a bob's guide turns in under itself
TURN_UNDER = 0.35
TURN_DOWN = 0.7
FALL_BESIDE = 0.5
FRINGE_DEG = 50.0  # a guide falling in front of this angle round the head, under the hairline, is the fringe's
SURFACE_SAMPLES = 600000
GRID_M = 0.0005  # the photo's hair read on the model's front at this pixel
SIDE_M = 0.06  # the photo's end line is read this far and more beside the face's middle
FRINGE_HALF = 0.55  # the fringe's line is read this share of the pupils' distance either side of their middle
FRINGE_CHROMA = 0.55  # a fringe's tip over the forehead is greyer than this share of the cheeks' chroma
FRINGE_OVER_PUPILS = 0.1  # and never read lower than this share of the pupils' distance over them
FRINGE_CENTILE = 90.0
FACE_UNDER_FRINGE_M = 0.015  # the face's width is read this far under the fringe
FRINGE_LAYER_M = 0.004
FRINGE_TOP_M = 0.008  # a root combed forward over the forehead's width lies no higher than this over the skull
FRINGE_COMB_Z = 0.3
FRINGE_SOFT_M = 0.025  # a fringe lock's cut lies up to this over the fringe's line
END_SOFT_M = 0.005  # an end lock's cut lies up to this over or under the end line
GUIDE_SOFT_M = 0.002  # a guide's own cut over or under its lock's
LOCK_SOFT_M = 0.003  # a strand's own cut over its lock's
LOCK_M = 0.012  # locks' roots lie this far apart: a lock's guides share its cut, so its tips end together
CLUMP_TIP = 0.7  # a settled groom's strand is drawn this share of the way onto its lock's middle at its tip
CLUMP_SHAPE = 1.5  # and by the share along it to this power (none at the root)
SETTLED_SLACK_M = 0.02  # a settled groom's strand is cut only this far under its line (the settle lands the locks)
SEED = 47


def arguments():
    parser = argparse.ArgumentParser()
    steps = parser.add_subparsers(dest="step", required=True)
    guides = steps.add_parser("guides", help="the guides from the photo's lines")
    guides.add_argument("hair", help="the hair step's folder (groom.npz, kept.glb)")
    guides.add_argument("head", help="the head model the hair step read (head.glb)")
    guides.add_argument("photo", help="the close-up photograph")
    guides.add_argument("out")
    guides.add_argument("--layer-scale", type=float, default=1.0, help="LAYER_M times this")
    groom = steps.add_parser("groom", help="blender_groom.py's strands kept off the skin, as the hair step's groom")
    groom.add_argument("strands", help="blender_groom.py's out.npz")
    groom.add_argument("guides", help="the guides' npz (their lines and each root's group)")
    groom.add_argument("hair", help="the hair step's folder the guides were grown in")
    groom.add_argument("out", help="a folder: groom.npz and fibre.json as the hair step writes them")
    return parser.parse_args()


def frame_of(groom):
    """The head's frame as the hair step saved it in groom.npz."""
    return {"eyes": groom["eyes"], "centre": groom["centre"], "eyes_middle": groom["eyes"].mean(axis=0),
            "middle_x": float(groom["centre"][0]), "top": float(groom["top"])}


def on_photo_upright(places, model_pupils, photo_pupils):
    """`places` (x, y on the model's front) laid on the photo (column, row) by the scale between the pupils and their
    middles, upright (`labels.on_photo` takes the roll off the pupils too, and a painted pupil a millimetre off rolls
    a whole bob)."""
    scale = np.linalg.norm(photo_pupils[1] - photo_pupils[0]) / abs(model_pupils[1, 0] - model_pupils[0, 0])
    return np.c_[photo_pupils[:, 0].mean() + scale * (places[:, 0] - model_pupils[:, 0].mean()),
                 photo_pupils[:, 1].mean() - scale * (places[:, 1] - model_pupils[:, 1].mean())]


def photo_hair_full(picture):
    """`labels.photo_hair` down to the bob's ends (its chin cut at 2 pupils' distances), closed and its holes filled."""
    kept = labels.CLOSEUP["chin"]
    labels.CLOSEUP["chin"] = 2.0
    try:
        mask = labels.photo_hair(picture)
    finally:
        labels.CLOSEUP["chin"] = kept
    return ndimage.binary_fill_holes(ndimage.binary_closing(mask, iterations=2))


def front_grid(frame, model_pupils, photo_pupils, mask):
    """The photo's hair on the model's front: (xs, ys, hair (rows going up))."""
    start = scalp.origin(frame)
    xs = np.arange(start[0] - 0.16, start[0] + 0.16, GRID_M)
    ys = np.arange(frame["top"] - 0.36, frame["top"] + 0.03, GRID_M)
    grid_x, grid_y = np.meshgrid(xs, ys)
    laid = np.floor(on_photo_upright(np.c_[grid_x.ravel(), grid_y.ravel()], model_pupils, photo_pupils)).astype(int)
    inside = ((laid >= 0) & (laid < len(mask))).all(axis=1)
    seen = np.zeros(len(laid), dtype=bool)
    seen[inside] = mask[laid[inside, 1], laid[inside, 0]]
    return xs, ys, seen.reshape(grid_x.shape)


def fringe_row(picture, mask, photo_pupils):
    """The photo's fringe's lowest row (pixels): down each column within FRINGE_HALF of the pupils' distance round
    their middle, from the hair's lowest row over the pupils on while the colour stays greyer than FRINGE_CHROMA of the
    cheeks' (the tips over the forehead, thinner than `labels.photo_hair` reads), its FRINGE_CENTILE over the columns
    (a fringe's tips are uneven; its strands' lengths are spread under it, FRINGE_SOFT_M)."""
    lab = rgb2lab(picture)
    chroma = ndimage.uniform_filter(np.hypot(lab[..., 1], lab[..., 2]), 3)
    middle_row, middle_column = photo_pupils[:, 1].mean(), photo_pupils[:, 0].mean()
    gap = float(np.linalg.norm(photo_pupils[1] - photo_pupils[0]))
    cheeks = chroma[int(middle_row + 0.5 * gap):int(middle_row + 0.7 * gap),
                    int(photo_pupils[0, 0]):int(photo_pupils[1, 0])]
    greyer = chroma < FRINGE_CHROMA * np.median(cheeks)
    lowest = []
    for column in range(int(middle_column - FRINGE_HALF * gap), int(middle_column + FRINGE_HALF * gap)):
        rows = np.flatnonzero(mask[:int(middle_row), column])
        if not len(rows):
            continue
        row = int(rows.max())
        while row < middle_row - FRINGE_OVER_PUPILS * gap and greyer[row + 1, column]:
            row += 1
        lowest.append(row)
    return float(np.percentile(lowest, FRINGE_CENTILE))


def photo_lines(xs, ys, seen, frame, fringe_m):
    """The photo's hair lines on the model: {end_left, end_right (the bob's lowest y beside the face, the subject's
    right (-x) first), fringe (the fringe's lowest y), fringe_half_m (half the face's width under the fringe: hair
    falling beside it is the sides', never cut at the fringe)}."""
    middle = frame["middle_x"]
    row = seen[int(np.argmin(np.abs(ys - (fringe_m - FACE_UNDER_FRINGE_M))))]
    centre = int(np.argmin(np.abs(xs - middle)))
    hair_right, hair_left = np.flatnonzero(row[:centre]), np.flatnonzero(row[centre:])
    if not len(hair_right) or not len(hair_left):
        raise SystemExit("photo_groom: no hair beside the face under the fringe in the photo")
    half = 0.5 * (xs[centre + hair_left[0]] - xs[hair_right[-1]])
    lowest = np.array([ys[np.flatnonzero(column)].min() if column.any() else np.nan for column in seen.T])
    right, left = xs < middle - SIDE_M, xs > middle + SIDE_M
    return {"end_right": float(np.nanpercentile(lowest[right], 10)),
            "end_left": float(np.nanpercentile(lowest[left], 10)), "fringe": float(fringe_m),
            "fringe_half_m": float(half)}


def end_y(places, lines, frame):
    """The bob's end line's height at each place round the head: the photo's right end at the right, left at the
    left, their mean behind (the photo does not see the back)."""
    side = np.clip((places[:, 0] - frame["middle_x"]) / 0.08, -1.0, 1.0)
    return 0.5 * (lines["end_right"] + lines["end_left"]) + 0.5 * side * (lines["end_left"] - lines["end_right"])


def fringe_y(places, lines):
    """The fringe's cut height at each place."""
    return np.full(len(places), lines["fringe"])


def head_and_neck(points, faces, frame):
    """The model's faces on the head or the neck (`__main__.body_of`'s reach): over HEAD_UNDER_EYES_M under the eyes
    or within NECK_RADIUS_M of the head's upright. The bust's coat and scarf are not the body the hair is drawn on
    (rested on them, a bob's ends flipped out in the air over the bare shoulders)."""
    from tools.characters.generated import __main__ as step
    middles = points[faces].mean(axis=1)
    off_axis = np.linalg.norm((middles - frame["centre"])[:, [0, 2]], axis=1)
    return faces[(middles[:, 1] > frame["eyes_middle"][1] - step.HEAD_UNDER_EYES_M) | (off_axis < step.NECK_RADIUS_M)]


def surface_of(groom, kept_points, kept_faces, frame):
    """The bare head as samples with normals facing away from the head's upright (a cKDTree, points, normals): the
    kept model's head and neck, the hair step's scalp and the neck's back it closed."""
    pieces = [(kept_points, head_and_neck(kept_points, kept_faces, frame)),
              (groom["scalp_points"], groom["scalp_triangles"])]
    if len(groom["neck_triangles"]):
        pieces.append((groom["neck_points"], groom["neck_triangles"]))
    meshes = [trimesh.Trimesh(points, faces, process=False) for points, faces in pieces]
    mesh = trimesh.util.concatenate(meshes)
    places, face = trimesh.sample.sample_surface(mesh, SURFACE_SAMPLES, seed=SEED)
    normals = np.asarray(mesh.face_normals)[face]
    start = scalp.origin(frame)
    axis = np.repeat(start[None], len(places), axis=0)
    axis[:, 1] = np.minimum(places[:, 1], start[1])
    normals *= np.sign(np.einsum("pi,pi->p", normals, places - axis) + 1e-12)[:, None]
    return cKDTree(places), places, normals


def comb_way(roots, normals, whorl):
    """Each root's comb: away from the crown's whorl along the scalp."""
    away = roots - whorl
    away -= np.einsum("pi,pi->p", away, normals)[:, None] * normals
    return away / np.maximum(np.linalg.norm(away, axis=1, keepdims=True), 1e-9)


def layer_of(roots, frame):
    """Each guide's height over the skull: LAYER_M's least on the hairline, its most more from LAYER_RISE_M over
    it (`hair.over_hairline`): hair from further in lies over the hair rooted nearer the edge, so a fringe lies on
    the forehead and the crown's hair over everything."""
    over = hair.over_hairline(roots, frame["eyes"], frame["centre"])
    return LAYER_M[0] + LAYER_M[1] * np.clip(over / LAYER_RISE_M, 0.0, 1.0) ** 1.5


def locks_of(places, spacing, rng):
    """Each place's lock (an index): lock middles picked in a random order no nearer than `spacing` to one picked
    before, each place the nearest middle's."""
    picked = []
    for number in rng.permutation(len(places)):
        if not picked or np.min(np.linalg.norm(places[picked] - places[number], axis=1)) >= spacing:
            picked.append(number)
    return cKDTree(places[picked]).query(places, workers=-1)[1]


def grown(roots, surface, frame, lines, rng, layer_scale=1.0):
    """The guides grown from `roots` (n x 3): (paths, STEPS + 1 points each, how many points each keeps, fringe, each
    one's cut over its line, each one's lock).
    Each is cut at its lock's height round the photo's line (`locks_of`; FRINGE_SOFT_M over a fringe's, END_SOFT_M
    about an end's) and GUIDE_SOFT_M of its own: a cut that is one line reads as a wig's, and one soft a guide drawn
    apart from its neighbours' is averaged back into one line by the strands interpolated off them."""
    locks = locks_of(roots, LOCK_M, rng)
    fringe_soft = np.clip(rng.uniform(0.0, FRINGE_SOFT_M, locks.max() + 1)[locks]
                          + rng.uniform(-GUIDE_SOFT_M, GUIDE_SOFT_M, len(roots)), 0.0, None)
    end_soft = (rng.uniform(-END_SOFT_M, END_SOFT_M, locks.max() + 1)[locks]
                + rng.uniform(-GUIDE_SOFT_M, GUIDE_SOFT_M, len(roots)))
    tree, places, normals = surface
    _, nearest = tree.query(roots, workers=-1)
    root_normals = normals[nearest]
    whorl = strands.crown_whorl(roots, frame)
    way = LIFT * root_normals + comb_way(roots, root_normals, whorl)
    way /= np.linalg.norm(way, axis=1, keepdims=True)
    height = layer_of(roots, frame) * layer_scale
    combed = comb_way(roots, root_normals, whorl)
    to_fringe = (combed[:, 2] > FRINGE_COMB_Z) & (np.abs(roots[:, 0] - frame["middle_x"]) < lines["fringe_half_m"])
    height = np.where(to_fringe, np.minimum(height, FRINGE_TOP_M), height)  # a fringe lies flat from its root
    paths = np.zeros((len(roots), STEPS + 1, 3))
    paths[:, 0] = roots
    alive = np.ones(len(roots), dtype=bool)
    ends = np.full(len(roots), STEPS + 1)
    fringe = np.zeros(len(roots), dtype=bool)
    down = np.array([0.0, -1.0, 0.0])
    place = roots.copy()
    for step in range(1, STEPS + 1):
        _, nearest = tree.query(place, workers=-1)
        normal = normals[nearest]
        over = np.einsum("pi,pi->p", place - places[nearest], normal)
        beside = place[:, 1] < frame["eyes_middle"][1]  # beside the face hair hangs: it never follows the jaw in
        lying = ((over < height + FREE_M) & ~beside)[:, None]
        tangent = way - np.einsum("pi,pi->p", way, normal)[:, None] * normal
        gravity = down - np.einsum("i,pi->p", down, normal)[:, None] * normal
        gravity = np.where(lying & (gravity[:, 1:2] < -1e-3), gravity, down)
        way = np.where(lying, tangent, way) * (1.0 - FALL) + FALL * gravity / np.maximum(
            np.linalg.norm(gravity, axis=1, keepdims=True), 1e-9)
        mend = np.clip(HOLD * (height - over) / STEP_M, -0.5, 1.0)
        way += np.where(lying[:, 0] | (over < height), mend, 0.0)[:, None] * np.where(
            beside[:, None], normal * [1.0, 0.0, 1.0], normal)  # beside the face pushed out, never up
        angle, _ = hair.around(place, frame["centre"])
        in_front = ((angle < FRINGE_DEG) & (np.abs(place[:, 0] - frame["middle_x"]) < lines["fringe_half_m"])
                    & (place[:, 1] < frame["eyes_middle"][1] + 0.06) & (way[:, 1] < -0.3))
        fringe |= in_front & alive
        height = np.where(fringe, np.minimum(height, FRINGE_LAYER_M), height)  # a fringe lies on the forehead
        cut = np.where(fringe, fringe_y(place, lines) + fringe_soft, end_y(place, lines, frame) + end_soft)
        inward = place - np.array([frame["middle_x"], 0.0, frame["centre"][2]])
        inward[:, 1] = 0.0
        inward /= np.maximum(np.linalg.norm(inward, axis=1, keepdims=True), 1e-9)
        turning = (~fringe & (place[:, 1] - cut < TURN_UNDER_M))[:, None]
        way -= np.where(turning, TURN_UNDER * inward, 0.0)
        way /= np.linalg.norm(way, axis=1, keepdims=True)
        way[:, 1] = np.where(turning[:, 0], np.minimum(way[:, 1], -TURN_DOWN), way[:, 1])  # turned in, still falling
        way[:, 1] = np.where(beside, np.minimum(way[:, 1], -FALL_BESIDE), way[:, 1])
        way /= np.linalg.norm(way, axis=1, keepdims=True)
        place = np.where(alive[:, None], place + STEP_M * way, place)
        paths[:, step] = place
        stopped = alive & (place[:, 1] <= cut)
        ends[stopped] = step + 1
        alive &= ~stopped
    return paths, ends, fringe, np.where(fringe, fringe_soft, end_soft), locks


def resampled(paths, ends, points=hair.POINTS):
    """Each path's kept points resampled to `points` evenly along its length."""
    out = np.zeros((len(paths), points, 3))
    for number, (path, end) in enumerate(zip(paths, ends)):
        kept = path[:max(end, 2)]
        along = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(kept, axis=0), axis=1))]
        wanted = np.linspace(0.0, along[-1], points)
        out[number] = np.stack([np.interp(wanted, along, kept[:, axis]) for axis in range(3)], axis=1)
    return out


def cut_at(strands_made, cut):
    """Each strand (n x points x 3) ended where it first falls under its `cut` height and resampled to its points
    again: a root's strand interpolated off guides rooted higher hangs as far under its root as they do, past the
    line (interpolated, c's nape ran 5 cm under her bob's end line)."""
    under = strands_made[:, :, 1] < cut[:, None]
    under[:, 0] = False
    first = np.where(under.any(axis=1), under.argmax(axis=1), strands_made.shape[1])
    return resampled(strands_made, np.maximum(first, 2), strands_made.shape[1])


def clumped(strands_made, lock, fringe):
    """Each strand drawn toward its lock's middle (the mean of the strands of its lock and group, point by point) by
    CLUMP_TIP times its share along it to CLUMP_SHAPE: the locks part at their tips, never at the root."""
    key = np.unique(lock.astype(np.int64) * 2 + fringe.astype(np.int64), return_inverse=True)[1]
    sizes = np.bincount(key)
    flat = strands_made.reshape(len(key), -1)
    middles = np.stack([np.bincount(key, flat[:, column]) for column in range(flat.shape[1])], axis=1) / sizes[:, None]
    share = CLUMP_TIP * np.linspace(0.0, 1.0, strands_made.shape[1]) ** CLUMP_SHAPE
    return strands_made + share[None, :, None] * (middles[key].reshape(strands_made.shape) - strands_made)


def cuts_of(strands_made, record, frame, rng):
    """Each strand's cut height: the fringe's line under a fringe root's, the end line under the others', read where
    the strand ends, raised by its nearest guide's own (so a lock ends together, the locks unevenly) and LOCK_SOFT_M
    of its own."""
    lines = {"end_right": float(record["end_right"]), "end_left": float(record["end_left"]),
             "fringe": float(record["fringe_line"])}
    tips = strands_made[:, -1]
    fringe = record["root_fringe"].astype(bool)
    line = np.where(fringe, fringe_y(tips, lines), end_y(tips, lines, frame))
    return line + record["root_soft"] + rng.uniform(0.0, LOCK_SOFT_M, len(tips))


def bare_skin(folder, groom):
    """The bare head the strands keep off (`strands.off_skin`): the kept model, the scalp and the neck's back."""
    kept = trimesh.load(str(folder / "kept.glb"), force="mesh", process=False)
    kept_points = np.asarray(kept.vertices, float)
    pieces = [(kept_points, head_and_neck(kept_points, np.asarray(kept.faces), frame_of(groom))),
              (groom["scalp_points"], groom["scalp_triangles"]), (groom["neck_points"], groom["neck_triangles"])]
    points, faces, offset = [], [], 0
    for piece_points, piece_faces in pieces:
        points.append(piece_points)
        faces.append(np.asarray(piece_faces, np.int64).reshape(-1, 3) + offset)
        offset += len(piece_points)
    return np.vstack(points), np.vstack(faces)


def groom_written(args):
    """blender_groom.py's strands kept off the bare head and written with the hair step's scalp, frame, beard and
    radii (each root's own: the roots are the hair step's, in its order) to <out>/groom.npz, its fibre.json beside."""
    folder, out = pathlib.Path(args.hair), pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    groom = dict(np.load(folder / "groom.npz"))
    made = np.load(args.strands)
    counts = made["counts"]
    if len(counts) != len(groom["counts"]) or (counts != counts[0]).any():
        raise SystemExit(f"{args.strands}: {len(counts)} strands, the hair step's {len(groom['counts'])}")
    strands_made = made["points"].astype(float).reshape(len(counts), -1, 3)
    record = np.load(args.guides)
    cuts = cuts_of(strands_made, record, frame_of(groom), np.random.default_rng(SEED))
    if "settled_tips_m" in record:  # settled: the locks land at their lines, a strand is cut only far past its own
        strands_made = clumped(strands_made, record["root_lock"], record["root_fringe"].astype(bool))
        cuts -= SETTLED_SLACK_M
    strands_made = cut_at(strands_made, cuts)
    kept, moved = strands.off_skin(strands_made, bare_skin(folder, groom))
    groom.update(counts=counts.astype(np.int64), points=kept.reshape(-1, 3).astype(np.float32))
    np.savez_compressed(out / "groom.npz", **groom)
    (out / "fibre.json").write_text((folder / "fibre.json").read_text())
    print(json.dumps({"strands": int(len(counts)), "off_skin_moved": int(moved), "out": str(out)}), flush=True)


def main():
    args = arguments()
    if args.step == "groom":
        groom_written(args)
        return
    folder = pathlib.Path(args.hair)
    groom = dict(np.load(folder / "groom.npz"))
    frame = frame_of(groom)
    points, faces, uv, texture = labels.loaded(args.head, float(groom["height"]))
    view = eyes.front_view(points, faces, uv, texture)
    model_pupils = eyes.pupils(view, eyes.nose_tip(view))
    picture = labels.closeup_picture(args.photo)
    photo_pupils = eyes.photo_pupils(picture)
    mask = photo_hair_full(picture)
    xs, ys, seen = front_grid(frame, model_pupils, photo_pupils, mask)
    scale = np.linalg.norm(photo_pupils[1] - photo_pupils[0]) / abs(model_pupils[1, 0] - model_pupils[0, 0])
    fringe_m = model_pupils[:, 1].mean() - (fringe_row(picture, mask, photo_pupils) - photo_pupils[:, 1].mean()) / scale
    lines = photo_lines(xs, ys, seen, frame, fringe_m)
    kept = trimesh.load(str(folder / "kept.glb"), force="mesh", process=False)
    surface = surface_of(groom, np.asarray(kept.vertices, float), np.asarray(kept.faces), frame)
    counts = groom["counts"]
    roots = groom["points"].reshape(len(counts), -1, 3)[:, 0].astype(float)
    rng = np.random.default_rng(SEED)
    guide_roots = roots[rng.choice(len(roots), GUIDES, replace=False)]
    paths, ends, fringe, soft, locks = grown(guide_roots, surface, frame, lines, rng, args.layer_scale)
    guides = strands.smoothed(resampled(paths, ends))  # bent round the forehead's corner, not folded at it
    nearest_guide = cKDTree(guide_roots).query(roots, workers=-1)[1]
    root_fringe, root_soft, root_lock = fringe[nearest_guide], soft[nearest_guide], locks[nearest_guide]
    root_up = surface[2][surface[0].query(roots, workers=-1)[1]]
    guide_up = surface[2][surface[0].query(guide_roots, workers=-1)[1]]
    np.savez_compressed(args.out, guides=guides, fringe=fringe, soft=soft, locks=locks, root_lock=root_lock, roots=roots,
                        root_fringe=root_fringe, root_soft=root_soft, root_up=root_up,
                        guide_up=guide_up, model_pupils=model_pupils,
                        end_right=lines["end_right"], end_left=lines["end_left"], fringe_line=lines["fringe"], ends=ends)
    print(json.dumps({"guides": len(guides), "fringe": int(fringe.sum()), "uncut": int((ends > STEPS).sum()),
                      "end_right_m": round(lines["end_right"], 4), "end_left_m": round(lines["end_left"], 4),
                      "fringe_m": round(lines["fringe"], 4),
                      "fringe_half_m": round(lines["fringe_half_m"], 4), "out": args.out}), flush=True)


if __name__ == "__main__":
    main()
