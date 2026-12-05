"""Photo reads (#223 garm48, garm56, outfit58): a garment's lengths and widths read off its masks on the person's
photo, in the body's centimetres, as inside/pattern.py's `trousers_read` and `top_read` take them. An outfit garment's
`read` names its masks and where each part is read; this module reads them and writes the outfit with each garment's
read set (the design paths a read sets taken out of its `set`).

    python -m tools.characters.garments.photo <outfit.json> <body.npz> <measured.json> <face points.json> \
        --sources <folder> --out <outfit out.json>

The outfit's `photo` names the person's photo and its cut-out (`picture`, `cutout`), every path relative to
`--sources` (the folder the person's sources were made in). The body is the one the garments are sewn on (its bind,
joints and names: the scale's nose tip, the shoulder joints); measured.json its measurements (`knee_h`, `height`,
`head_l`); the face points MediaPipe's 478 on the photo (landmark 1 the nose's tip).

The scale is set from the nose's tip to the sole (`measure.nose_tip_height`, `cm_per_pixel`), never from the crown:
a's hair stands some 3 cm over her skull (garm51). The sole and the middle column are `mannequin.person_in_photo`'s.

A garment's `read`:
    {"kind": "trousers", "photo": <mask>, "break": {"front": [<trousers mask>, <shoes mask>], "back": [...]}}
        the top, hem, thigh, knee and hem widths off the photo; with `break`, the back's hem under the front's read
        off a generated front and back view of the same model (`back_hem`, the break: the front rests on the shoe)
    {"kind": "top", "photo": <mask>, "sleeves": "photo" or {"view": <mask>}, "collar": "stand" or "over_neck"}
        the hem off the photo; the sleeves (`sleeve_along`, `sleeve_across`, `cuff_across`) off the photo, or off a
        generated front view when the photo's sleeves never stand apart from the body (the man's arms hang against his
        jacket), or left out (a top worn under another, its sleeves hidden: cut by its `set`); the collar's height a
        stand's rise over the shoulder line (`stand`) or the collar's top over the neck's base (`over_neck`, `neck_base`:
        a turtleneck under a scarf, its shoulder line hidden), or left out.
    A trousers read's `unread` names the parts not taken from the photo, left to the design's `set`: hidden under
        another garment (the man's waistband under his hoodie read 90.2 cm, the hoodie's hem; c's thighs under her
        coat read 4 cm across), or read outside what GarmentCode cuts (c's hem, 26.3 cm round, under its least, half
        the leg's girth less than the thigh's: 29.5 cm on her). The outfit's `about` says which and why.
"""
import argparse
import json
import pathlib

import numpy as np
from PIL import Image

from tools.characters.garments import measure

# The design paths each read key sets (inside/pattern.py `trousers_read`, `top_read`): taken out of a garment's `set`.
SETS = {"trousers_read": {"top": ("pants.rise",), "hem": ("pants.length", "waistband.waist"),
                          "thigh_across": ("pants.width",), "hem_across": ("pants.flare",)},
        "top_read": {"hem": ("shirt.length",),
                     "sleeve_along": ("sleeve.length", "sleeve.connecting_width", "sleeve.end_width"),
                     "collar": ("collar.component.depth",)}}
HEM_BAND_CM = 12.0  # a top's hem read within this of the middle (a's: 150 pixels at 0.079 cm)
NECK_SIDE_CM = 20.0  # a stand collar's outer edge lies within this of the middle
COLLAR_STEP_CM = 2.0  # the rise a stand collar's edge is looked for over
RUN_GAP_PX = 3  # pixels off between two runs of one mask row
RUN_LEAST_PX = 5  # a run narrower than this is a speck
SLEEVE_GAP_ROWS = 10  # sleeve rows further apart than this are two pieces; the lowest is the sleeve
SLEEVE_LEAST_CM = 8.0  # a sleeve read off fewer rows than this is no read: its arm hangs against the body
HEM_EDGE_CM = 3.0  # a top's reach at its hem read over this much above it (its lowest row may be a speck)
HEM_CLEAR_ROWS = 5  # a sleeve hanging alone is read from this many rows under the hem (a's garm56 read)


def mask(path):
    """A mask picture as booleans (its grey over half)."""
    return np.asarray(Image.open(path).convert("L")) > 127


def rows_on(picture):
    """The rows with any of the mask on."""
    return np.flatnonzero(picture.any(axis=1))


class Scale:
    """The photo's frame: the sole's row, the middle column and the centimetres a pixel."""

    def __init__(self, sole, middle, cm):
        self.sole, self.middle, self.cm = float(sole), int(round(middle)), float(cm)

    def up(self, row):
        """A row's height over the sole (cm)."""
        return float((self.sole - row) * self.cm)


def photo_scale(body, face_points, picture, cutout):
    """The photo's Scale: its sole and middle off the person's cut-out laid on it, its centimetres a pixel from the
    body's nose tip over the sole and the photo's nose tip (MediaPipe landmark 1)."""
    from tools.characters.generated import mannequin
    _, sole, middle = mannequin.person_in_photo(str(cutout), str(picture))
    nose_row = float(face_points[1][1])
    names = [str(name) for name in body["names"]]
    cm = measure.cm_per_pixel(measure.nose_tip_height(body["bind"], body["joints"], names), nose_row, sole)
    return Scale(sole, middle, cm)


def shoulder_height(body):
    """The shoulder joints' mean height over the sole (cm), the body's bind (stood as in the photo)."""
    names = [str(name) for name in body["names"]]
    low = float(np.asarray(body["bind"])[:, 1].min())
    return 100.0 * (float(np.mean([body["joints"][names.index(name)][1, 3] for name in ("LeftArm", "RightArm")]))
                    - low)


def neck_base(body):
    """The neck's base over the sole (cm): the body's Neck1 joint at the bind (c's 138.5 cm; GarmentCode's height less
    head_l stands at her chin, and a turtleneck's top read over it was 0.04 cm high)."""
    names = [str(name) for name in body["names"]]
    low = float(np.asarray(body["bind"])[:, 1].min())
    return 100.0 * (float(body["joints"][names.index("Neck1")][1, 3]) - low)


def legs_across(trousers, row, middle, cm):
    """Each leg's width across at a row (cm), the mean of the two."""
    cols = np.flatnonzero(trousers[row])
    left, right = cols[cols < middle], cols[cols > middle]
    return float(np.mean([np.ptp(left) + 1, np.ptp(right) + 1]) * cm)


def hems_over_soles(worn, shod):
    """A generated view's hem height over the soles under it (px: each leg's lowest garment row under its shoe's
    lowest, the mean of the two) and its garment's top over the soles (px)."""
    middle = int(round(np.flatnonzero(worn.any(axis=0)).mean()))
    rows = [(np.flatnonzero(shod[:, part].any(axis=1)).max(), np.flatnonzero(worn[:, part].any(axis=1)).max())
            for part in (slice(0, middle), slice(middle, None))]
    soles = float(np.mean([sole for sole, _ in rows]))
    return float(np.mean([sole - hem for sole, hem in rows])), soles - rows_on(worn).min()


def break_drop(views, sources, top_cm):
    """The back's hem under the front's (cm): read off a generated front and back view of the same model and framing,
    in the front view's own scale (its garment's top over its soles is the photo's read top)."""
    front_hem, front_top = hems_over_soles(*(mask(sources / path) for path in views["front"]))
    back_hem, _ = hems_over_soles(*(mask(sources / path) for path in views["back"]))
    return (front_hem - back_hem) * top_cm / front_top


def trousers_read(trousers, scale, knee_cm, drop=None, unread=()):
    """pattern.py's `trousers_read` off a trousers mask: its top and hem over the sole, a leg's width across at a
    tenth of the way from the crotch to the hem (the thigh), at the knee and at 95% of the way (the hem); with `drop`
    (cm, `break_drop`) the back's hem that much under the front's; the `unread` parts left out."""
    rows = rows_on(trousers)
    top, low = rows.min(), rows.max()
    middle = scale.middle
    crotch = next(row for row in range(top + 150, low) if not trousers[row, middle - 3:middle + 4].any())
    knee_row = int(round(scale.sole - knee_cm / scale.cm))
    read = {"top": scale.up(top), "hem": scale.up(low),
            "thigh_across": legs_across(trousers, int(round(crotch + 0.1 * (low - crotch))), middle, scale.cm),
            "knee_across": legs_across(trousers, knee_row, middle, scale.cm),
            "hem_across": legs_across(trousers, int(round(crotch + 0.95 * (low - crotch))), middle, scale.cm)}
    if drop is not None:
        read["back_hem"] = read["hem"] - drop
    return {name: value for name, value in read.items() if name not in unread}


def hem_row(top, scale):
    """A top's hem row: its lowest within HEM_BAND_CM of the middle."""
    reach = int(round(HEM_BAND_CM / scale.cm))
    return int(rows_on(top[:, scale.middle - reach:scale.middle + reach]).max())


def runs(line):
    """A mask row's runs (start, end columns), specks left out."""
    on = np.flatnonzero(line)
    if not len(on):
        return []
    cuts = np.flatnonzero(np.diff(on) > RUN_GAP_PX)
    found = zip(np.r_[on[0], on[cuts + 1]], np.r_[on[cuts], on[-1]])
    return [(int(start), int(end)) for start, end in found if end - start + 1 >= RUN_LEAST_PX]


def sleeve_runs(top, middle, side, hem, cm):
    """One side's sleeve, row by row: (row, centre, width px) of the run outermost on that side below the hem, where
    it hangs alone (a's puffer); with fewer than SLEEVE_LEAST_CM of those (a long coat's sleeves end over its hem),
    where it stands apart from the rest of the top (another run beside it on that side), the longest piece of such
    rows (pieces SLEEVE_GAP_ROWS apart) lying outside the top's reach over its last HEM_EDGE_CM on that side: under c's coat's sleeves its fronts
    stand apart from the lining shown inside them, lower than the sleeve and inside the hem's reach. Taking the rows
    apart over a's hem too turned her read sleeve 4 degrees further off the vertical (the upper arm's slope) and
    0.9 cm longer."""
    below, apart = [], []
    for row in range(int(rows_on(top).min()), top.shape[0]):
        pieces = runs(top[row, :middle] if side < 0 else top[row, middle:])
        if not pieces:
            continue
        start, end = pieces[0] if side < 0 else pieces[-1]
        found = (row, (start + end) / 2.0, end - start + 1.0)
        if row >= hem + HEM_CLEAR_ROWS:
            below.append(found)
        elif len(pieces) >= 2:
            apart.append(found)
    if len(below) * cm >= SLEEVE_LEAST_CM:
        return np.asarray(below)
    near_hem = top[max(hem - int(round(HEM_EDGE_CM / cm)), 0):hem + 1]
    cols = np.flatnonzero((near_hem[:, :middle] if side < 0 else near_hem[:, middle:]).any(axis=0))
    if not apart or not len(cols):
        return np.zeros((0, 3))
    apart = np.asarray(apart)
    pieces = np.split(apart, np.flatnonzero(np.diff(apart[:, 0]) > SLEEVE_GAP_ROWS) + 1)
    # a half's columns count from the middle outward on the right, from the picture's edge on the left
    outside = [piece for piece in pieces if (float(np.median(piece[:, 1])) < cols.min() if side < 0
                                            else float(np.median(piece[:, 1])) > cols.max())]
    return max(outside, key=len) if outside else np.zeros((0, 3))


def sleeve(top, middle, side, hem, cm):
    """One sleeve (`sleeve_runs`): its centre line's angle off the vertical (degrees), its width square to it at its
    middle and at its cuff (cm), and its cuff's centre row (the line's lowest row lifted half the cuff's slant).
    Refused when fewer than SLEEVE_LEAST_CM of rows stand apart."""
    rows = sleeve_runs(top, middle, side, hem, cm)
    if len(rows) * cm < SLEEVE_LEAST_CM:
        raise ValueError(f"the sleeve stands apart over {len(rows) * cm:.1f} cm of rows, under {SLEEVE_LEAST_CM}: "
                         "read it off a view")
    line = slice(0, int(len(rows) * 0.8))  # the cuff's slanted end left out of the line
    slope = np.polyfit(rows[line, 0], rows[line, 1], 1)[0]  # columns per row
    angle = np.arctan(abs(slope))
    square = rows[:, 2] * np.cos(angle)
    middle_across = float(np.median(square[:max(len(rows) // 3, 1)]) * cm)
    cuff_across = float(np.median(square[int(len(rows) * 0.6):int(len(rows) * 0.8)]) * cm)
    cuff_row = rows[-1, 0] - 0.5 * cuff_across * np.sin(angle) / cm
    return float(np.degrees(angle)), middle_across, cuff_across, float(cuff_row)


def sleeves_read(top, middle, hem, cm, hem_cm, shoulder_cm):
    """Both sleeves' read (`sleeve`), in a frame whose hem row stands at `hem_cm` over the sole: `sleeve_along` the
    reach from the shoulder joints' height to the cuff's centre along the sleeve's angle, `sleeve_across` and
    `cuff_across` the means of the two. Returns the read and what was seen."""
    both = [sleeve(top, middle, side, hem, cm) for side in (-1, 1)]
    angle = float(np.mean([one[0] for one in both]))
    cuff_cm = hem_cm + (hem - float(np.mean([one[3] for one in both]))) * cm
    read = {"sleeve_along": (shoulder_cm - cuff_cm) / np.cos(np.radians(angle)),
            "sleeve_across": float(np.mean([one[1] for one in both])),
            "cuff_across": float(np.mean([one[2] for one in both]))}
    return read, {"arm_off_vertical_deg": round(angle, 1), "cuff_centre_cm": round(cuff_cm, 2),
                  "sleeves": [[round(value, 2) for value in one] for one in both]}


def view_sleeves(view, photo_top, photo_hem, scale, shoulder_cm):
    """The sleeves read off a generated front view (`sleeves_read`): the view's scale the top's length from its
    highest row to its hem as the photo reads it, its hem at the photo's hem height."""
    middle = int(round(np.flatnonzero(view.any(axis=0)).mean()))
    reach = int(round(HEM_BAND_CM / scale.cm))
    hem = int(rows_on(view[:, middle - reach:middle + reach]).max())
    cm = (photo_hem - rows_on(photo_top).min()) * scale.cm / (hem - rows_on(view).min())
    return sleeves_read(view, middle, hem, cm, scale.up(photo_hem), shoulder_cm)


def stand_collar(top, scale):
    """A stand collar's height (cm): the top of the garment by column on the photo's left half; its outer edge the
    steepest COLLAR_STEP_CM rise within NECK_SIDE_CM of the middle (further out, the shoulder's own slope into the
    sleeve), its height the highest column past the edge over the edge."""
    cols = np.flatnonzero(top.any(axis=0))
    tops = {col: scale.up(np.flatnonzero(top[:, col]).min()) for col in range(cols.min(), scale.middle)
            if top[:, col].any()}
    step = int(round(COLLAR_STEP_CM / scale.cm))
    near = scale.middle - int(round(NECK_SIDE_CM / scale.cm))
    _, edge = max((tops[col + step] - tops[col], col) for col in tops if col + step in tops and col >= near)
    return max(tops[col] for col in tops if col >= edge) - tops[edge], int(edge)


def top_read(top, read, sources, scale, body, measured):
    """pattern.py's `top_read` off a top's mask (the module docstring's `read`), and what was seen."""
    hem = hem_row(top, scale)
    found, seen = {"hem": scale.up(hem)}, {}
    shoulder_cm = shoulder_height(body)
    if read.get("sleeves") == "photo":
        sleeves, seen = sleeves_read(top, scale.middle, hem, scale.cm, scale.up(hem), shoulder_cm)
        found.update(sleeves)
    elif isinstance(read.get("sleeves"), dict):
        sleeves, seen = view_sleeves(mask(sources / read["sleeves"]["view"]), top, hem, scale, shoulder_cm)
        found.update(sleeves)
    if read.get("collar") == "stand":
        found["collar"], seen["collar_edge_col"] = stand_collar(top, scale)
    elif read.get("collar") == "over_neck":
        found["collar"] = scale.up(rows_on(top).min()) - neck_base(body)
    seen["shoulder_cm"] = round(shoulder_cm, 2)
    return found, seen


def read_garment(garment, sources, scale, body, measured):
    """One outfit garment's read: (its pattern.py key, the read rounded to 0.01 cm, what was seen)."""
    read = garment["read"]
    worn = mask(sources / read["photo"])
    if read["kind"] == "trousers":
        drop = break_drop(read["break"], sources, scale.up(rows_on(worn).min())) if "break" in read else None
        found = trousers_read(worn, scale, measured["knee_h"], drop, read.get("unread", ()))
        seen = {} if drop is None else {"break_cm": round(drop, 2)}
        key = "trousers_read"
    elif read["kind"] == "top":
        found, seen = top_read(worn, read, sources, scale, body, measured)
        key = "top_read"
    else:
        raise ValueError(f"{garment['name']}: no read of kind {read['kind']!r}")
    return key, {name: round(float(value), 2) for name, value in found.items()}, seen


def with_reads(outfit, reads):
    """The outfit with each read garment's read set and the design paths it sets taken out of its `set`."""
    dressed = json.loads(json.dumps(outfit))
    for garment in dressed["garments"]:
        if garment["name"] not in reads:
            continue
        key, found = reads[garment["name"]]
        garment[key] = found
        taken = {path for name in found for path in SETS[key].get(name, ())}
        garment["set"] = {path: value for path, value in garment.get("set", {}).items() if path not in taken}
    return dressed


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    for name in ("outfit", "body", "measured", "face_points"):
        parser.add_argument(name, type=pathlib.Path)
    parser.add_argument("--sources", type=pathlib.Path, required=True)
    parser.add_argument("--out", type=pathlib.Path, required=True)
    given = parser.parse_args()
    outfit = json.loads(given.outfit.read_text())
    body = dict(np.load(given.body))
    measured = json.loads(given.measured.read_text())
    photo = outfit["photo"]
    scale = photo_scale(body, json.loads(given.face_points.read_text()), given.sources / photo["picture"],
                        given.sources / photo["cutout"])
    reads, seen = {}, {"cm_per_px": scale.cm, "sole_row": scale.sole, "middle_col": scale.middle}
    for garment in outfit["garments"]:
        if "read" in garment:
            key, found, garment_seen = read_garment(garment, given.sources, scale, body, measured)
            reads[garment["name"]] = (key, found)
            seen[garment["name"]] = garment_seen
    given.out.write_text(json.dumps(with_reads(outfit, reads), indent=1))
    print(json.dumps({"reads": {name: found for name, (_, found) in reads.items()}, "seen": seen}))


if __name__ == "__main__":
    main()
