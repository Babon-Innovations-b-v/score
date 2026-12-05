"""The people round's judge (#223, the people plateau report's rank 1): every round's renders laid beside the photo and
the best earlier round at one scale and framing, and a paired score per body region, so a round that moves a region
away from the photo shows red before anyone calls it better.

1. `aligned`: a render's frame found in the photo's by the photo's own person (or head): the render's pixels scored
   as the subject's colours (the photo under its held mask) against the render's own backdrop (its top and upper
   sides' strips), and the held mask laid where it covers the most subject and least backdrop, across scales (coarse,
   then fine; the subject FRAMED of the render's height). The photo's studio grey never enters the match. (Edge
   correlation was tried first: it laid a's 0.73 front at 0.57, the park's leaves matching as well as her.) A head
   view is laid pupil on pupil instead (`pupil_place`, the irises MediaPipe's Face Landmarker reads off photo and
   render alike, `marks.py`): by colour its long curly hair against the render's bob laid a's head a nose low or a
   brow high. Returns (scale, row, column): a photo pixel
   (r, c) lies at (scale * r + row, scale * c + column) in the render.
2. `laid`: a picture (or mask) resampled into a common frame, the photo's at `scale` (the larger render's, so no
   render is shrunk).
3. `square_box`: each region's crop, the bounding box of its mask squared and widened by PAD (DreamSim squashes a
   crop to 224 x 224; a square crop is never squashed).
4. `masked`: the crop with everything outside the region's mask set to MASK_GREY, the same for photo and render,
   so the backdrops (studio grey, park) never count. A region's mask is the photo's (the mannequin, skin, labels and
   eyes readers) united with the render's own mask pass when every render compared has one.
5. `verdict`: a region is red when the new render lies further from the photo than the best by more than the
   region's noise (`noise_of`: the spread of the photo's distance over renders of one unchanged scene), green when
   nearer by more than it, else same.
6. `sheet`: photo, best and new crops side by side at the common frame's full size, one picture per region.

The light needs no balls: both routes draw under the score_lib sky (`whole/render.place`: the library panorama at a
fixed turn, exposure and white balance from its incident meter at the person, `meter.py`), so it moves only when
that code or the sky entry changes (LIGHT, written into every round's record).
The distances are DreamSim's (`distance.py`, run in its own throwaway environment: `uv run --no-project`, never the
repo's)."""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw

WORK_ROWS = (240, 720)    # the coarse and the fine search: the render matched at these heights
FRAMED = (0.4, 1.0)        # a render frames its subject: the held part's height is this share of the render's
SCALE_STEP = 0.015         # the coarse search's step (a share of the scale); the fine one is a fifth of it
BINS = 16                  # colour histogram levels a channel (`likeness`)
PRIOR = 0.5                # added to every histogram bin
BORDER = 0.06              # the render's backdrop strips: this share of its height and width
PAD = 0.08                 # a region's square crop widened by this share each side
REGION_SCALE = 0.12       # a garment's own scale searched within this (log) of the person's
REGION_REACH = 0.06       # ... and its place within this share of the person's height of hers
MASK_GREY = 128            # outside a region's mask, in photo and render alike
LIGHT = ("fixed: the score_lib sky panorama at a fixed turn lights every round, exposure and white balance from its "
         "incident meter at the person (tools/characters/whole/render.place, meter.py); no calibration balls")


def resized(array, factor, order=1):
    """A 2-D array scaled by `factor` (bilinear; a bool mask comes back as float)."""
    from scipy import ndimage
    return ndimage.zoom(np.asarray(array, np.float64), factor, order=order, grid_mode=True, mode="nearest")


def colour_bins(picture):
    """Each pixel's colour bin (BINS levels a channel) of an RGB uint8 picture, flat index."""
    levels = np.asarray(picture, np.int64)[..., :3] * BINS // 256
    return (levels[..., 0] * BINS + levels[..., 1]) * BINS + levels[..., 2]


def backdrop_of(shape):
    """The render's backdrop strips (bool): its top BORDER of rows and its sides' BORDER of columns over its upper
    half (a framed subject reaches the bottom and, in a head close-up, the lower sides)."""
    rows, columns = shape[:2]
    strip = np.zeros(shape[:2], dtype=bool)
    band, side = max(int(BORDER * rows), 1), max(int(BORDER * columns), 1)
    strip[:band] = True
    strip[:rows // 2, :side] = True
    strip[:rows // 2, -side:] = True
    return strip


def likeness(photo, held, render, other=None):
    """The render's pixels as the photo's subject (+1) or the backdrop (-1): the share of the subject's colour
    histogram (the photo under `held`) against the render's backdrop strips' (`backdrop_of`) and, given, the photo's
    pixels under `other` (the rest of the person, for one garment), 2p - 1."""
    size = BINS ** 3
    subject = np.bincount(colour_bins(photo)[held > 0.5], minlength=size) + PRIOR
    backdrop = np.bincount(colour_bins(render)[backdrop_of(render.shape)], minlength=size) + PRIOR
    if other is not None:
        backdrop = backdrop + np.bincount(colour_bins(photo)[other], minlength=size)
    subject, backdrop = subject / subject.sum(), backdrop / backdrop.sum()
    share = subject / (subject + backdrop)
    return 2.0 * share[colour_bins(render)] - 1.0


def best_place(held, signed, scales, near=None):
    """(score, scale, row, column) of the best of `scales` (render pixels per photo pixel, at the search's size):
    the held mask laid where it covers the most subject and least backdrop (the sum of `signed` under it), wholly
    inside the render; given `near` ((row, column) at scale 1 and a reach in pixels), only within that reach of
    where it lays the mask."""
    from scipy.signal import fftconvolve
    rows, columns = np.nonzero(held > 0.5)
    top, left = rows.min(), columns.min()
    template = held[top:rows.max() + 1, left:columns.max() + 1]
    found = (-np.inf, None, 0.0, 0.0)
    for scale in scales:
        laid_mask = np.clip(resized(template, scale), 0.0, 1.0)
        if laid_mask.shape[0] > signed.shape[0] or laid_mask.shape[1] > signed.shape[1]:
            continue
        score = fftconvolve(signed, laid_mask[::-1, ::-1], mode="valid")
        if near is not None:
            (row_at, column_at), reach = near
            rows_of, columns_of = np.indices(score.shape)
            wanted_row, wanted_column = row_at + scale * top, column_at + scale * left
            score = np.where((np.abs(rows_of - wanted_row) <= reach) & (np.abs(columns_of - wanted_column) <= reach),
                             score, -np.inf)
        row, column = np.unravel_index(int(np.argmax(score)), score.shape)
        if score[row, column] > found[0]:
            found = (float(score[row, column]), float(scale), float(row - scale * top), float(column - scale * left))
    if found[1] is None:
        raise ValueError("the photo's subject fits the render at none of the scales searched")
    return found


def aligned(photo, held, render):
    """(scale, row, column): photo pixel (r, c) lies at (scale * r + row, scale * c + column) in `render`, found by
    laying the photo's subject (`held`, 0..1 in the photo's frame) where the render's pixels look like it and not
    like its backdrop (`likeness`), coarse then fine."""
    signed_full = likeness(photo, held, render)
    tall = np.ptp(np.nonzero(held > 0.5)[0]) + 1
    found = None
    for rows in WORK_ROWS:
        shrink = min(rows / render.shape[0], 1.0)
        signed = resized(signed_full, shrink)
        if found is None:
            low, high = (np.log(share * render.shape[0] / tall) for share in FRAMED)
            scales = np.exp(np.arange(low, high, np.log1p(SCALE_STEP)))
        else:
            scales = found[0] * np.exp(np.arange(-6, 7) * np.log1p(SCALE_STEP / 5.0))
        photo_shrink = float(np.median(scales)) * shrink
        mask = np.clip(resized(held, photo_shrink), 0.0, 1.0)
        _, scale, row, column = best_place(mask, signed, scales * shrink / photo_shrink)
        found = (scale * photo_shrink / shrink, row / shrink, column / shrink)
    return found


def pupil_place(photo_pupils, render_pupils):
    """(scale, row, column) laying the photo's two pupils (column, row) on the render's: the scale their distances'
    ratio, the shift their middles' (no turn: both look straight into the camera)."""
    scale = float(np.linalg.norm(render_pupils[1] - render_pupils[0]) /
                  np.linalg.norm(photo_pupils[1] - photo_pupils[0]))
    middle_photo, middle_render = photo_pupils.mean(axis=0), render_pupils.mean(axis=0)
    return scale, float(middle_render[1] - scale * middle_photo[1]), float(middle_render[0] - scale * middle_photo[0])


def region_aligned(photo, region, person, render, place):
    """A garment's own place (scale, row, column) about the person's `place`: its photo mask (`region`, bool) laid
    where the render looks like it and not like the backdrop nor the rest of the `person` (bool), at scales within
    REGION_SCALE of the person's and within REGION_REACH of her height of where the person's place lays it. The
    person's one place laid a's narrow tee onto her puffer's front (her render's arms and legs stand otherwise)."""
    signed_full = likeness(photo, region.astype(float), render, other=person & ~region)
    shrink = min(WORK_ROWS[-1] / render.shape[0], 1.0)
    signed = resized(signed_full, shrink)
    scales = place[0] * np.exp(np.arange(-REGION_SCALE, REGION_SCALE + 1e-9, np.log1p(SCALE_STEP / 2.0)))
    photo_shrink = float(place[0]) * shrink
    mask = np.clip(resized(region.astype(float), photo_shrink), 0.0, 1.0)
    reach = REGION_REACH * np.ptp(np.nonzero(person)[0]) * place[0] * shrink
    near = ((place[1] * shrink, place[2] * shrink), reach)
    _, scale, row, column = best_place(mask, signed, scales * shrink / photo_shrink, near)
    return scale * photo_shrink / shrink, row / shrink, column / shrink


def laid(picture, place, frame_scale, shape, order=1, fill=0.0):
    """`picture` (a render's, H x W or H x W x C) resampled into the common frame (the photo's frame at
    `frame_scale`, `shape` rows x columns): `place` is its (scale, row, column) from `aligned`; the photo itself is
    (1, 0, 0). Past its edges `fill`. Float out."""
    from scipy import ndimage
    scale, row, column = place
    ratio = scale / frame_scale
    array = np.asarray(picture, np.float64)
    channels = [array] if array.ndim == 2 else [array[..., index] for index in range(array.shape[2])]
    out = [ndimage.affine_transform(channel, [ratio, ratio], offset=[row, column], output_shape=shape, order=order,
                                    mode="constant", cval=fill) for channel in channels]
    return out[0] if array.ndim == 2 else np.stack(out, axis=-1)


def square_box(mask, shape):
    """(top, left, side) of `mask`'s bounding box squared about its middle and widened by PAD each side; it may run
    past the frame (the crop pads)."""
    rows, columns = np.nonzero(mask)
    if len(rows) == 0:
        raise ValueError("the region's mask is empty in this frame")
    side = int(np.ceil(max(np.ptp(rows), np.ptp(columns)) + 1) * (1.0 + 2.0 * PAD))
    middle_row, middle_column = (rows.min() + rows.max()) / 2.0, (columns.min() + columns.max()) / 2.0
    return int(round(middle_row - side / 2.0)), int(round(middle_column - side / 2.0)), side


def cropped(picture, box, fill=MASK_GREY):
    """The square `box` (top, left, side) of `picture` (H x W or H x W x C), padded with `fill` past its edges."""
    top, left, side = box
    shape = (side, side) + tuple(picture.shape[2:])
    out = np.full(shape, fill, dtype=picture.dtype)
    rows = slice(max(top, 0), min(top + side, picture.shape[0]))
    columns = slice(max(left, 0), min(left + side, picture.shape[1]))
    out[rows.start - top:rows.stop - top, columns.start - left:columns.stop - left] = picture[rows, columns]
    return out


def masked(picture, mask):
    """An RGB uint8 picture with everything outside `mask` (bool, same frame) set to MASK_GREY."""
    out = np.asarray(picture, np.uint8)[..., :3].copy()
    out[~mask] = MASK_GREY
    return out


def region_mask(photo_mask, render_masks):
    """A region's mask in the common frame: the photo's, united with the renders' own mask passes only when every
    render compared has one (a render without one would be judged on another area than the others). (mask, which)."""
    if render_masks and all(mask is not None for mask in render_masks):
        return photo_mask | np.logical_or.reduce(render_masks), "photo+render"
    return photo_mask, "photo"


def noise_of(distances):
    """A region's noise: the spread (max - min) of the photo's distance over renders of one unchanged scene."""
    if len(distances) < 2:
        raise ValueError("the noise needs at least two renders of one scene")
    return float(max(distances) - min(distances))


def verdict(best, new, noise):
    """'red' when `new` lies further from the photo than `best` by more than `noise`, 'green' when nearer by more,
    else 'same'; 'not drawn' when either render lacks the region."""
    if best is None or new is None:
        return "not drawn"
    if new - best > noise:
        return "red"
    if best - new > noise:
        return "green"
    return "same"


def sheet(panels, labels, title):
    """One picture: `panels` (equal square RGB uint8 crops) side by side at full size under a title band, each with
    its label under it."""
    side = panels[0].shape[0]
    band = max(28, side // 20)
    out = Image.new("RGB", (side * len(panels), side + 2 * band), (24, 24, 24))
    draw = ImageDraw.Draw(out)
    draw.text((8, band // 4), title, fill=(240, 240, 240), font_size=int(band * 0.6))
    for index, (panel, label) in enumerate(zip(panels, labels)):
        out.paste(Image.fromarray(np.asarray(panel, np.uint8)[..., :3]), (index * side, band))
        draw.text((index * side + 8, side + band + band // 4), label, fill=(240, 240, 240), font_size=int(band * 0.6))
    return out


def picture_of(path):
    """An image file as an RGB uint8 array."""
    return np.asarray(Image.open(path).convert("RGB"))


def alpha_of(path):
    """A mask file as bool: its alpha over half where it has one, else its grey over half."""
    image = Image.open(path)
    if "A" in image.getbands():
        return np.asarray(image.getchannel("A")) > 127
    return np.asarray(image.convert("L")) > 127


def record(path, found):
    """`found` written as indented JSON to `path` (its folder made)."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(found, indent=1))
