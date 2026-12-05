"""The photo twin (#223): the person drawn in her photo's studio, framed as the photo is, beside the photo, so a render
and its photo are compared under one light. numpy only (scipy for the photo's person), so it is the same inside
Blender and in the test; `render.py` builds the studio from it.

    capture = capture_of(photo, regions)        # the photo's framing, backdrop, garments and the studio's light
    stops, gain = exposure_fitted(rendered, photo_regions)  # the twin's exposure and its backdrop's albedo gain
    neutral(linear)                             # Khronos PBR Neutral, the people's view transform (VIEW)
    framing(sole, crown, capture)               # the camera that frames her as the photo does

The park (`render.place`) stays the people's shipped light; the twin is the comparison render and the light check,
never the shipped look (owner, 2026-11-25: the white studio read flat and overexposed). Every judged round draws
both.

What the photo gives and what it does not. Its framing (the person's top and soles, `person_of`), its backdrop's
colour and brightness at her side (`backdrop_band`) and her garments' colours (the photo's masks) are read off it.
One photo does not tell the backdrop's albedo from the light on it, nor the garments' albedos from theirs; so the
exposure is one global gain fitted to her regions together (`exposure_fitted`) and the backdrop's albedo is then
scaled to its band. Only a region's drift from the others is evidence; the mean level is fitted. A first try that
exposed by the backdrop alone (2026-12-05) lit a29 0.9 to 1.4 stops over her photo (jeans, puffer) and clipped
86% of her tee: the key falls off toward a backdrop 2 m
behind her, where the photo's backdrop is lit about as her front is. The key's direction, size and the fill's share
are the studio's defaults (`STUDIO`), not solved: a's photo shows a large soft key from in front and above (the
backdrop even left to right, 192 and 193; the shadow under the chin; skin.py's light fit for a's head, head8, mostly
from above), and nothing in one photo separates the key's height from its size.
"""
import math

import numpy as np

# The people's view transform (blender_cloth.VIEW): Khronos PBR Neutral, a base colour under unit light shown as its
# own sRGB value (colour.py's assumption) with a highlight shoulder. "Standard" clipped a29's white tee (30.4% of its
# pixels at 250 or over, 2026-12-05) where the photo's has 1%; AgX's medium high contrast look took lit skin's chroma
# down (2026-11-27).
VIEW = ("Khronos PBR Neutral", "None")
LUMA = np.array([0.2126, 0.7152, 0.0722])  # Rec. 709 luminance of linear sRGB
# Khronos PBR Neutral's constants (the Khronos reference, as Blender's OCIO config ships it).
NEUTRAL = {"start": 0.8 - 0.04, "desaturation": 0.15, "toe": 0.08, "offset": 0.04}
# The photo's backdrop is read at the person's side: the outer BAND share of the width on each side, over the
# BAND_HEIGHT shares of the height (from the top), away from the head's hair and the floor's light.
BAND = 0.08
BAND_HEIGHT = (0.35, 0.65)
DEVIATION = 30  # a photo pixel this far (0-255, any channel) from its row's backdrop is the person's
# The studio (render.studio): a seamless backdrop BEHIND_M behind her, a large softbox key from the camera's side
# (azimuth 0 at the camera, positive to the camera's right; elevation over her chest), the rest of the light an even
# fill (the studio's bounce), as shares of the light on a card facing the camera; the camera at camera_share of her
# height (render_27's 0.685 for a: at her chest) with an 85 mm lens.
STUDIO = {"key": {"azimuth_degrees": 0.0, "elevation_degrees": 35.0, "distance_m": 2.5, "size_m": 1.5, "share": 0.75},
          "fill_share": 0.25, "behind_m": 2.0, "backdrop_albedo": 0.35, "camera_share": 0.685, "lens_mm": 85.0}
# The light check's set, placed out of the twin's frame: an 18% grey ball, a chrome ball and a ColorChecker Classic
# (its 24 patches' sRGB, BabelColor's averages for the post-2009 chart, row by row from dark skin to black).
GREY_BALL = 0.18
CHART_SRGB = ((115, 82, 68), (194, 150, 130), (98, 122, 157), (87, 108, 67), (133, 128, 177), (103, 189, 170),
              (214, 126, 44), (80, 91, 166), (193, 90, 99), (94, 60, 108), (157, 188, 64), (224, 163, 46),
              (56, 61, 150), (70, 148, 73), (175, 54, 60), (231, 199, 31), (187, 86, 149), (8, 133, 161),
              (243, 243, 242), (200, 200, 200), (160, 160, 160), (122, 122, 121), (85, 85, 85), (52, 52, 52))


def to_linear(srgb):
    """sRGB 0-255 to linear 0-1."""
    value = np.asarray(srgb, np.float64) / 255.0
    return np.where(value <= 0.04045, value / 12.92, ((value + 0.055) / 1.055) ** 2.4)


def chart_albedos():
    """The ColorChecker's 24 patches as linear albedos (24 x 3)."""
    return to_linear(CHART_SRGB)


def neutral(linear):
    """Khronos PBR Neutral of linear RGB (... x 3): the display's linear value before its sRGB encoding."""
    colour = np.asarray(linear, np.float64)
    low = colour.min(axis=-1, keepdims=True)
    offset = np.where(low < NEUTRAL["toe"], low - 6.25 * low * low, NEUTRAL["offset"])
    colour = colour - offset
    peak = colour.max(axis=-1, keepdims=True)
    width = 1.0 - NEUTRAL["start"]
    new_peak = 1.0 - width * width / np.maximum(peak + width - NEUTRAL["start"], 1e-9)
    squeezed = colour * new_peak / np.maximum(peak, 1e-9)
    grey = 1.0 - 1.0 / (NEUTRAL["desaturation"] * (peak - new_peak) + 1.0)
    squeezed = squeezed * (1.0 - grey) + new_peak * grey
    return np.where(peak < NEUTRAL["start"], colour, squeezed)


def neutral_grey_inverse(shown):
    """The scene's linear grey that PBR Neutral shows as the linear grey `shown` (0 to under 1), by bisection."""
    low, high = 0.0, 64.0
    for _ in range(80):
        middle = (low + high) / 2.0
        if neutral(np.full(3, middle))[0] < shown:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


def backdrop_band(height, width):
    """The picture's backdrop band at the person's side (BAND, BAND_HEIGHT): a boolean mask."""
    mask = np.zeros((height, width), bool)
    rows = slice(int(BAND_HEIGHT[0] * height), int(BAND_HEIGHT[1] * height))
    side = max(1, int(BAND * width))
    mask[rows, :side] = True
    mask[rows, width - side:] = True
    return mask


def person_of(photo):
    """The photo's person (a boolean mask): the pixels DEVIATION from their row's backdrop (its two outer BAND
    columns' median), the largest such region with its holes filled."""
    from scipy import ndimage

    picture = np.asarray(photo, np.float64)[..., :3]
    side = max(1, int(BAND * picture.shape[1]))
    backdrop = np.median(np.concatenate([picture[:, :side], picture[:, -side:]], axis=1), axis=1)
    off = np.abs(picture - backdrop[:, None, :]).max(axis=-1) > DEVIATION
    labels, count = ndimage.label(off)
    if count == 0:
        raise ValueError("the photo shows no person against its backdrop")
    sizes = ndimage.sum(off, labels, range(1, count + 1))
    return ndimage.binary_fill_holes(labels == int(np.argmax(sizes)) + 1)


def capture_of(photo, regions=None, studio=STUDIO):
    """The photo's capture: its framing (the person's height as a share of the frame, the share under her soles),
    its backdrop band's median sRGB and linear colour, each of `regions`' ({name: the photo's boolean mask}, her
    garments) median sRGB, and the studio's light (`studio`, not read off the photo)."""
    picture = np.asarray(photo)[..., :3]
    rows = np.nonzero(person_of(picture).any(axis=1))[0]
    height = picture.shape[0]
    backdrop = np.median(picture[backdrop_band(*picture.shape[:2])].astype(np.float64), axis=0)
    return {"photo_share": round(float((rows[-1] + 1 - rows[0]) / height), 4),
            "photo_under": round(float((height - 1 - rows[-1]) / height), 4),
            "size": [int(picture.shape[1]), int(height)],
            "backdrop_srgb": backdrop.round(1).tolist(), "backdrop_linear": to_linear(backdrop).round(4).tolist(),
            "regions": {name: np.median(picture[mask].astype(np.float64), axis=0).round(1).tolist()
                        for name, mask in (regions or {}).items()},
            **{key: value for key, value in studio.items()}}


def framing(sole, crown, capture, sensor_mm=36.0):
    """The photo's framing for a person standing from `sole` to `crown` (m, up): {"distance_m" (the camera back from
    her), "eye_m" (its height, `camera_share` of hers, looking level), "shift" (the frame's vertical shift, frame
    heights, so she fills `photo_share` of it with `photo_under` of it under her soles)}, through the capture's lens
    on an upright sensor `sensor_mm` high."""
    height = float(crown) - float(sole)
    seen = height / capture["photo_share"]
    eye = float(sole) + capture["camera_share"] * height
    centre = float(sole) - capture["photo_under"] * seen + seen / 2.0
    return {"distance_m": seen * capture["lens_mm"] / sensor_mm, "eye_m": eye, "shift": (centre - eye) / seen}


def stops_to(rendered_linear, photo_srgb):
    """The stops that make a twin's region (`rendered_linear`, its scene-linear pixels, N x 3) show through PBR
    Neutral as the photo's (`photo_srgb`, 0-255, N x 3 or its median) shows: their median luminances."""
    shown = float(np.median(to_linear(photo_srgb).reshape(-1, 3) @ LUMA))
    drawn = float(np.median(np.asarray(rendered_linear, np.float64).reshape(-1, 3) @ LUMA))
    if drawn <= 0.0:
        raise ValueError("a twin's region is black: no light reached it")
    return math.log2(neutral_grey_inverse(shown) / drawn)


def exposure_fitted(rendered, photo_regions):
    """The twin's exposure (stops) and its backdrop's albedo gain. One photo does not tell the backdrop's albedo
    from the light on it, so the exposure is fitted to the person: the mean of her regions' `stops_to` (`rendered`
    {name: scene-linear pixels}, the "backdrop" band among them; `photo_regions` {name: the photo's sRGB}), one
    global gain, so a region's drift from that mean is its own; then the backdrop's albedo is scaled until its band
    reads as the photo's."""
    person = [stops_to(rendered[name], photo_regions[name]) for name in photo_regions
              if name != "backdrop" and name in rendered]
    if not person:
        raise ValueError("no region of the person to fit the twin's exposure to")
    stops = float(np.mean(person))
    return stops, 2.0 ** (stops_to(rendered["backdrop"], photo_regions["backdrop"]) - stops)
