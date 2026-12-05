"""A person's denim: the library recipe's settings fitted to her photo's jeans in one solve (#223 denim35, owner on a's
jeans beside her photo: colour, seams, zip and stitching wrong; "a foundational method instead of a stack of patches").

The library denim (fabrics.py `denim_maps`, its spec `fabrics.DENIM`) stays the finish; what a person's jeans change
is only that recipe's settings (`FITTED`: the mean colour, the weft's grey, each float's shade and each crossing's
show, the slubs' run, the face's wash and mottle and their sizes). They are the unknowns of one least-squares solve
whose residuals are the photo's measured statistics (`cloth_read`) against the same statistics of the recipe's tile
read flat-lit at the photo's own pixel (`recipe_read`: the tile's linear colour averaged over each photo pixel's
square), carried through what the last render did to the tile it drew (`render_carry`, read on its shins, where no
wash or whisker lies): its lightness added, its chroma and each band's and spread's contrast kept, its hue turned.
Before this the tile was toned to the photo (`fabric_toned`), its far tile's fine texture raised by one gain
(`fine_gained`, over a render's kept share) and its near tile rescaled again by a scratch script onto an older far
tile's mean (retone): three patches each undoing the last's side effects (a salt and pepper, a lost twill, the colour
off). The fitted settings are a's recipe parameters (data/people/fabrics/<person>.json), never a baked texture: the
tile is drawn from them (`sheet_bound denim`).

The statistics (`cloth_read`), each over the photo's jeans eroded off their edge (sheet_bound.FINE_ERODE_M):
- the median colour, linear and CIELAB (L, chroma, hue), and its spread: the robust sd of L, a and b finer than
  SPREAD_M's band (the broad light and folds off; the finest left out, below);
- the robust sd of L in each size band (`BANDS_M`: L blurred over half the size less over the size), fitted only
  from BAND_LEAST_PX of the photo's pixels up;
- the fine texture's lines (L less its TWILL_M blur), off its power spectrum: their direction, degrees off the
  picture's up (positive rising to the right; reported, not fitted: `residuals`), its coherence, their
  power-weighted period (mm) and the energy of their
  gradients across over up;
- the wash's broad pattern (`wash_read`, reported, not fitted: the library wash marks lay it by the legs,
  sheet_bound `wash_places`): L blurred over WASH_M by the jeans' height, thigh, knee and shin, and its 8 to 30 mm
  band.

    python -m tools.characters.generated.denim_fit <photo> <jeans mask> <jeans length m> <render> <render's jeans mask>
        <the fabrics folder it drew> <person> <out json>
      writes <out json> ({"denim_indigo_twill": {"spec": the fitted settings, "px_per_m", "photo", "fitted",
      "library", "carry", "wash"}}) and prints the table photo / fitted / library.
"""
import json
import pathlib
import sys

import numpy as np

BANDS_M = (0.0005, 0.001, 0.002, 0.004, 0.008)  # the size bands read (owner's brief: 0.5 to 8 mm)
SPREAD_M = (0.002, 0.008)  # a colour's spread read between these sizes: the photo's broad light and folds are not
# the cloth's, and a photo carries its colour at half its pixels (a camera's mosaic, JPEG's chroma at half size), so
# its finest chroma is not the cloth's (a's photo: b's sd 1.29 finer than 8 mm, L's 6.9; the twill's warp and weft
# differ in b far more than that)
TWILL_M = 0.002  # the fine texture whose lines are read: L less its blur over this
WASH_M = 0.03  # the wash's broad pattern: L blurred over this
WASH_PARTS = {"thigh": (0.55, 0.85), "knee": (0.35, 0.55), "shin": (0.05, 0.3)}  # shares of the jeans' height
CARRY_SHINS = (0.03, 0.3)  # the render's carry read on its jeans between these shares of their height (no wash there)
BAND_LEAST_PX = 2.0  # a band finer than this many of the photo's pixels is read, never fitted: there it holds the
# camera's mosaic and compression and the render's sampler, not the cloth (a's photo at 0.86 mm a pixel: its 0.5 mm
# band 3.07 L, the last render's 0.40 of what it was given; fitted, the solve laid a weft speck at its limit)
FIT_PX = 1024  # the recipe's tile drawn this many pixels a side for the fit (4 a warp end: the twill's cells whole)
FITTED = {  # the recipe's settings the solve moves: (lowest, highest); `mean` is three linear channels. The
    # heather is never finer than a yarn (an end 0.39 mm across, a float 2.2 mm up): left free, the solve met the
    # photo's finest band with a 0.1 mm heather at 1.16, a salt and pepper the waist's close-up would draw
    # The weft is an ecru cotton that takes some indigo in the wash, never the warp's own depth: let free, the solve
    # dyed it to the warp (tint 0.98, grey 0.05) to quiet the photo's chroma spread and the twill was gone
    "mean": (0.01, 0.6), "weft_grey": (0.2, 0.7), "weft_tint": (0.0, 0.5), "float_shade": (0.0, 0.5),
    "weft_show": (0.0, 0.5),
    "slub_floats": (1.0, 8.0), "heather": (0.0, 1.2), "heather_up_mm": (0.4, 3.0), "heather_across_mm": (0.2, 2.0),
    "mottle": (0.0, 0.4), "mottle_mm": (0.5, 6.0), "wash_longest_mm": (2.0, 12.0)}
SCALES = {"L": 0.3, "chroma": 0.015, "hue_deg": 0.5, "spread": 0.1, "band": 0.1, "coherence": 0.03,
          "across_over_up": 0.1}  # each residual's unit: CIELAB units, degrees, or a log ratio for contrasts (the
# colour first: the owner's first fault was the colour)
LUMINANCE = np.array([0.2126, 0.7152, 0.0722])


def lab_of(linear):
    """CIELAB of linear sRGB colours (any shape, channels last)."""
    from skimage.color import rgb2lab
    from tools.characters.garments import fabrics
    return rgb2lab(fabrics.encoded(linear))


def robust_sd(values):
    """1.4826 times the median absolute deviation."""
    return float(1.4826 * np.median(np.abs(values - np.median(values))))


def blurred(field, sigma, wrap):
    """`field` blurred by a Gaussian of `sigma` pixels, wrapping round a tile or reflected at a picture's edge."""
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(field, sigma, mode="wrap" if wrap else "reflect")


def lines_read(fine, held, per_m):
    """The fine texture's lines, read off its power spectrum over the held pixels (exact derivatives, so no direction
    is favoured as a small filter's are): their direction (degrees off up, positive rising to the right), the
    coherence of its doubled-angle mean, their power-weighted period (mm) and the gradients' energy across over up."""
    centred = np.where(held, fine - np.median(fine[held]), 0.0)
    power = np.abs(np.fft.fft2(centred)) ** 2
    rows, cols = np.meshgrid(np.fft.fftfreq(fine.shape[0]), np.fft.fftfreq(fine.shape[1]), indexing="ij")
    power[0, 0] = 0.0
    turn = np.sum(power * np.exp(2j * np.arctan2(rows, cols))) / np.sum(power)  # the gradients' way, x right, y down
    line = np.angle(turn) / 2.0 + np.pi / 2.0
    degrees = (np.degrees(np.arctan2(np.cos(line), -np.sin(line))) + 90.0) % 180.0 - 90.0  # off -y, towards +x
    radius = np.hypot(rows, cols) * per_m / 1000.0  # cycles a mm
    return {"lines_deg": round(float(degrees), 1), "coherence": round(float(np.abs(turn)), 3),
            "period_mm": round(float(np.sum(power) / np.sum(power * radius)), 2),
            "across_over_up": round(float(np.sum(power * cols ** 2) / np.sum(power * rows ** 2)), 3)}


def cloth_read(linear, held, per_m, wrap=False):
    """A cloth picture's statistics (module docstring): `linear` its colour, `held` the pixels read, `per_m` its
    pixels a metre; `wrap` for a tile (its blurs wrap round it)."""
    lab = lab_of(linear)
    median = np.median(lab[held], axis=0)
    chroma = float(np.hypot(median[1], median[2]))
    read = {"linear": [round(float(value), 4) for value in np.median(linear[held], axis=0)],
            "L": round(float(median[0]), 2), "chroma": round(chroma, 2),
            "hue_deg": round(float(np.degrees(np.arctan2(median[2], median[1]))), 1)}
    for index, name in enumerate(("L", "a", "b")):
        channel = lab[..., index]
        band = blurred(channel, SPREAD_M[0] * per_m / 2.0, wrap) - blurred(channel, SPREAD_M[1] * per_m, wrap)
        read[f"spread_{name}"] = round(robust_sd(band[held]), 3)
    lightness = lab[..., 0]
    for size in BANDS_M:
        band = blurred(lightness, size * per_m / 2.0, wrap) - blurred(lightness, size * per_m, wrap)
        read[f"band_{size * 1000:g}mm"] = round(robust_sd(band[held]), 3)
    fine = lightness - blurred(lightness, TWILL_M * per_m, wrap)
    read.update(lines_read(fine, held, per_m))
    return read


def wash_read(linear, held, per_m):
    """The wash's broad pattern: the median L blurred over WASH_M in each WASH_PARTS share of the held pixels' height
    (from their lowest row up), and the robust sd of its 8 to 30 mm band."""
    lightness = lab_of(linear)[..., 0]
    broad = blurred(lightness, WASH_M * per_m, False)
    rows = np.flatnonzero(held.any(axis=1))
    height = np.arange(held.shape[0])[:, None] * np.ones(held.shape[1])
    share = (rows.max() - height) / max(rows.max() - rows.min(), 1)
    read = {part: round(float(np.median(broad[held & (share >= low) & (share < high)])), 2)
            for part, (low, high) in WASH_PARTS.items()}
    band = blurred(lightness, 0.008 * per_m, False) - broad
    read["band_8_30mm"] = round(robust_sd(band[held]), 3)
    return read


def picture_read(picture, mask, length_m):
    """A picture's garment: its linear colour, its mask (a cut-out's alpha, else its lightness) eroded by
    sheet_bound.FINE_ERODE_M, its pixels a metre (the
    mask's height over the garment's `length_m`) and each pixel's share of the mask's height over its lowest row."""
    from PIL import Image
    from scipy.ndimage import binary_erosion
    from tools.characters.generated import sheet_bound
    opened = Image.open(mask)
    cover = np.asarray(opened.getchannel("A") if "A" in opened.getbands() else opened.convert("L")) > 127
    rows = np.flatnonzero(cover.any(axis=1))
    per_m = (rows.max() - rows.min()) / float(length_m)
    held = binary_erosion(cover, iterations=max(int(round(sheet_bound.FINE_ERODE_M * per_m)), 1))
    coded = np.asarray(Image.open(picture).convert("RGB"), float) / 255.0
    linear = np.where(coded <= 0.04045, coded / 12.92, ((coded + 0.055) / 1.055) ** 2.4)
    share = (rows.max() - np.arange(cover.shape[0]))[:, None] / max(rows.max() - rows.min(), 1) * np.ones(
        cover.shape[1])
    return linear, held, per_m, share


def flat_seen(linear, tile_m, per_m):
    """A tile's linear colour as a camera at `per_m` pixels a metre sees it flat-lit: each pixel the mean over its
    square, four tiles side by side (so a small picture still holds enough pixels)."""
    from PIL import Image
    tiled = np.tile(linear, (4, 4, 1))
    size = max(int(round(4 * tile_m * per_m)), 8)
    return np.stack([np.asarray(Image.fromarray(tiled[..., channel].astype(np.float32), "F").resize(
        (size, size), Image.BOX)) for channel in range(3)], axis=-1).astype(float)


def spec_of(values, base=None):
    """The library denim's spec with the solve's `values` (FITTED's order, `mean` three) in place."""
    from tools.characters.garments import fabrics
    base = fabrics.DENIM if base is None else base
    named = dict(zip(names(), values))
    ecru, warp = (np.asarray(fabrics.DENIM[key]) / np.mean(fabrics.DENIM[key]) for key in ("weft", "warp"))
    grey = ((1.0 - named["weft_tint"]) * ecru + named["weft_tint"] * warp) * named["weft_grey"]
    return {**base, "mean": tuple(named[f"mean_{channel}"] for channel in "rgb"), "weft": tuple(grey),
            "weft_tint": named["weft_tint"], "float_shade": named["float_shade"], "weft_show": named["weft_show"],
            "slub_floats": named["slub_floats"],
            "heather": named["heather"], "heather_mm": (named["heather_up_mm"], named["heather_across_mm"]),
            "mottle": named["mottle"], "mottle_mm": (named["mottle_mm"], named["mottle_mm"]),
            "wash_longest_mm": named["wash_longest_mm"]}


def values_of(spec):
    """The solve's values (FITTED's order) read off a denim spec."""
    named = {**{f"mean_{channel}": value for channel, value in zip("rgb", spec["mean"])},
             "weft_grey": float(np.mean(spec["weft"])), "weft_tint": spec.get("weft_tint", 0.0),
             "heather_up_mm": spec["heather_mm"][0],
             "heather_across_mm": spec["heather_mm"][1], "mottle_mm": float(np.mean(spec["mottle_mm"]))}
    return np.array([named.get(name, spec.get(name)) for name in names()], float)


def names():
    """The solve's unknowns in order, `mean` as its three channels."""
    return [name for key in FITTED for name in ([f"mean_{channel}" for channel in "rgb"] if key == "mean" else [key])]


def bounds():
    """The unknowns' (lowest, highest) arrays."""
    pairs = [FITTED["mean"] if name.startswith("mean_") else FITTED[name] for name in names()]
    return np.array([low for low, _ in pairs]), np.array([high for _, high in pairs])


def recipe_read(spec, per_m, size=FIT_PX):
    """The statistics of the recipe's tile drawn from `spec` (`size` pixels a side) read flat-lit at `per_m`."""
    from tools.characters.garments import fabrics
    seen = flat_seen(fabrics.denim_maps(spec, size)[0], fabrics.TILE_M, per_m)
    return cloth_read(seen, np.ones(seen.shape[:2], bool), per_m, wrap=True)


def render_carry(rendered, drawn):
    """What a render did to the statistics of the tile it drew (`drawn`, read flat at the render's pixels) as it
    `rendered` them: lightness added, hue turned, each contrast (chroma, spreads, bands) kept as a share."""
    carry = {"L": rendered["L"] - drawn["L"], "hue_deg": rendered["hue_deg"] - drawn["hue_deg"]}
    carry.update({key: rendered[key] / max(drawn[key], 1e-9) for key in drawn
                  if key == "chroma" or key.startswith(("spread_", "band_"))})
    return {key: round(float(value), 4) for key, value in carry.items()}


def carried(read, carry):
    """Statistics `read` flat moved by a render's `carry` (`render_carry`): as the render would draw them."""
    moved = dict(read)
    for key, value in carry.items():
        moved[key] = read[key] + value if key in ("L", "hue_deg") else read[key] * value
    return moved


def residuals(made, wanted):
    """The solve's residuals of statistics `made` against `wanted` (SCALES' units; contrasts as log ratios). The lines'
    direction is read, never fitted: the twill's lines lie some 1.3 mm apart, finer than two of the photo's 0.86 mm
    pixels, so the photo's direction is its aliasing; the twill's hand stays the recipe's construction."""
    out = [(made["L"] - wanted["L"]) / SCALES["L"], np.log(made["chroma"] / wanted["chroma"]) / SCALES["chroma"],
           np.angle(np.exp(1j * np.radians(made["hue_deg"] - wanted["hue_deg"]))) * 180 / np.pi / SCALES["hue_deg"]]
    for key in wanted:
        if key.startswith("spread_"):
            out.append(np.log(max(made[key], 1e-6) / wanted[key]) / SCALES["spread"])
        if key.startswith("band_"):
            out.append(np.log(max(made[key], 1e-6) / wanted[key]) / SCALES["band"])
    out += [(made["coherence"] - wanted["coherence"]) / SCALES["coherence"],
            np.log(made["across_over_up"] / wanted["across_over_up"]) / SCALES["across_over_up"]]
    return np.array(out, float)


def _residual_at(arguments):
    """One residual vector (a worker's task): (values, per_m, carry, wanted, size, base)."""
    values, per_m, carry, wanted, size, base = arguments
    return residuals(carried(recipe_read(spec_of(values, base), per_m, size), carry), wanted)


def fitted_of(wanted, per_m, least=BAND_LEAST_PX):
    """The statistics the solve fits: `wanted` less its bands finer than `least` pixels at `per_m`."""
    return {key: value for key, value in wanted.items()
            if not (key.startswith("band_") and float(key[5:-2]) / 1000.0 * per_m < least)}


def fitted(wanted, per_m, carry, base=None, size=FIT_PX, workers=8, rounds=100):
    """The library denim's settings (FITTED) whose tile, read flat at `per_m` and carried by the render's `carry`,
    holds the photo's statistics `wanted`, in one least-squares solve (its Jacobian's columns drawn side by side by
    `workers` processes): (spec, its carried statistics, the solve's cost)."""
    import concurrent.futures
    import multiprocessing
    from scipy.optimize import least_squares
    from tools.characters.garments import fabrics
    base = fabrics.DENIM if base is None else base
    low, high = bounds()
    start = np.clip(values_of(base), low, high)
    held = fitted_of(wanted, per_m)
    step = 0.03 * (high - low)
    pool = concurrent.futures.ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) \
        if workers > 1 else None

    def many(points):
        tasks = [(point, per_m, carry, held, size, base) for point in points]
        return list(pool.map(_residual_at, tasks)) if pool else [_residual_at(task) for task in tasks]

    def jacobian(values):
        moved = [np.clip(values + np.eye(len(values))[index] * step[index], low, high) for index in range(len(values))]
        made = many([values, *moved])
        return np.stack([(made[index + 1] - made[0]) / max(moved[index][index] - values[index], 1e-12)
                         for index in range(len(values))], axis=1)
    try:
        solved = least_squares(lambda values: many([values])[0], start, jac=jacobian, bounds=(low, high),
                               x_scale=high - low, max_nfev=rounds)
    finally:
        if pool:
            pool.shutdown()
    spec = spec_of(solved.x, base)
    return spec, carried(recipe_read(spec, per_m, size), carry), float(solved.cost)


def recorded_spec(spec):
    """A fitted spec's settings as a record: FITTED's keys and the weft, rounded (the rest is the library's)."""
    keys = ("mean", "weft", "weft_tint", "float_shade", "weft_show", "slub_floats", "heather", "heather_mm", "mottle",
            "mottle_mm",
            "wash_longest_mm")
    return {key: ([round(float(value), 4) for value in spec[key]] if isinstance(spec[key], (tuple, list))
                  else round(float(spec[key]), 4)) for key in keys}


def table(columns):
    """The statistics side by side, one row each: {column name: read}."""
    first = next(iter(columns.values()))
    lines = ["stat".ljust(16) + "".join(name.rjust(24) for name in columns)]
    for key in first:
        lines.append(key.ljust(16) + "".join(str(read.get(key)).rjust(24) for read in columns.values()))
    return "\n".join(lines)


def main():
    given = sys.argv[1:]
    if len(given) != 8:
        raise SystemExit(__doc__)
    photo, mask, length_m, render, render_mask, fabrics_dir, person, out = given
    from PIL import Image
    from tools.characters.garments import fabrics
    linear, held, per_m, _ = picture_read(photo, mask, float(length_m))
    wanted = cloth_read(linear, held, per_m)
    wash = wash_read(linear, held, per_m)
    seen, seen_held, seen_per_m, share = picture_read(render, render_mask, float(length_m))
    shins = seen_held & (share >= CARRY_SHINS[0]) & (share < CARRY_SHINS[1])
    tile_dir = pathlib.Path(fabrics_dir) / "denim_toned"
    tile_m = float(json.loads((tile_dir / "surface.json").read_text())["tile_m"])
    coded = np.asarray(Image.open(tile_dir / "colour_far.png").convert("RGB"), float) / 255.0
    drawn_linear = np.where(coded <= 0.04045, coded / 12.92, ((coded + 0.055) / 1.055) ** 2.4)
    drawn = flat_seen(drawn_linear, tile_m, seen_per_m)
    carry = render_carry(cloth_read(seen, shins, seen_per_m),
                         cloth_read(drawn, np.ones(drawn.shape[:2], bool), seen_per_m, wrap=True))
    spec, made, cost = fitted(wanted, per_m, carry)
    library = carried(recipe_read(fabrics.DENIM, per_m), carry)
    record = {"denim_indigo_twill": {
        "spec": recorded_spec(spec), "px_per_m": round(per_m, 1), "photo": wanted, "fitted": made, "library": library,
        "carry": carry, "wash": wash, "cost": round(cost, 3),
        "how": "tools/characters/generated/denim_fit.py: the recipe's FITTED settings solved at once against the "
               "photo's jeans, read flat at its pixel and carried through the last render's shins"}}
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out).write_text(json.dumps({"person": person, **record}, indent=1) + "\n")
    print(table({"photo": wanted, "fitted": made, "library": library}))
    print("wash (photo)", json.dumps(wash))
    print("carry", json.dumps(carry))


if __name__ == "__main__":
    main()
