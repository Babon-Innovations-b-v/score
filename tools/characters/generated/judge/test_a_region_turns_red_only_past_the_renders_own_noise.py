"""The people round's judge lays each render on the photo and turns a region red only when the new render lies further
from the photo than the best by more than the region's own noise, on small made pictures (no DreamSim: its distances
are run in their own environment and enter here as numbers). Breaks (each applied once, seen red, reverted), in
judge: `verdict` with `new - best` read as `best - new` (a worse round green); `verdict` comparing against 0 rather
than the noise (a same round red); `noise_of` as the mean in place of the spread; `region_aligned` without its `near`
window (the white top laid on a white board beside her); `pupil_place` dividing the photo's gap by the
render's; `square_box` without its padding; `cropped` reading past the frame's edge; `region_mask` uniting when one
render has no mask pass; `masked` keeping the outside; `laid` with the photo's scale where the render's is;
`distance.cache_held` keeping a cache over its cap."""
import importlib.util
import pathlib

import numpy as np
import pytest

from tools.characters.generated import judge

SPEC = importlib.util.spec_from_file_location("judge_distance", pathlib.Path(judge.__file__).with_name("distance.py"))
distance = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(distance)

BACKDROP = (90, 140, 60)


def scene(scale, row, column, size=(300, 200), seed=0):
    """A made render: a noisy green park and a person of the photo's colours (`person_photo`) laid at `scale` with
    her photo pixel (r, c) at (scale * r + row, scale * c + column)."""
    rng = np.random.default_rng(seed)
    render = np.clip(np.array(BACKDROP) + rng.normal(0, 12, size + (3,)), 0, 255).astype(np.uint8)
    photo, held = person_photo()
    rows, columns = np.indices(size)
    source_rows, source_columns = (rows - row) / scale, (columns - column) / scale
    inside = (source_rows >= 0) & (source_rows < photo.shape[0] - 1) & (source_columns >= 0) & \
        (source_columns < photo.shape[1] - 1)
    picked_rows, picked_columns = source_rows[inside].round().astype(int), source_columns[inside].round().astype(int)
    on_person = held[picked_rows, picked_columns] > 0.5
    render[rows[inside][on_person], columns[inside][on_person]] = photo[picked_rows[on_person], picked_columns[on_person]]
    return render


def person_photo():
    """(photo, held): a 200 x 120 studio-grey photo holding a made person: a dark head, a white top, blue legs."""
    photo = np.full((200, 120, 3), 200, np.uint8)
    held = np.zeros((200, 120))
    for (top, bottom, left, right), colour in (((10, 40, 45, 75), (60, 40, 30)), ((40, 100, 35, 85), (245, 245, 240)),
                                               ((100, 190, 38, 82), (40, 70, 160))):
        photo[top:bottom, left:right] = colour
        held[top:bottom, left:right] = 1.0
    return photo, held


def verdicts():
    """A worse round past its noise is red, one within it the same, a better one past it green; none drawn says so."""
    return [judge.verdict(0.20, 0.25, 0.02), judge.verdict(0.20, 0.21, 0.02), judge.verdict(0.20, 0.15, 0.02),
            judge.verdict(None, 0.2, 0.02)]


def noise_spread():
    """The noise is the spread of the photo's distance over renders of one scene."""
    return round(judge.noise_of([0.30, 0.32, 0.31]), 6)


def person_laid():
    """The made person laid at 1.25 times, 20 rows and 30 columns in, is found within a pixel and 2%."""
    photo, held = person_photo()
    scale, row, column = judge.aligned(photo, held, scene(1.25, 20.0, 30.0))
    return [abs(scale / 1.25 - 1) < 0.02, abs(row - 20) <= 1.5, abs(column - 30) <= 1.5]


def garment_laid():
    """The white top, its render standing 6 px lower than the person's place lays it, is found where it is, not on a
    white board of its size standing beside her."""
    photo, held = person_photo()
    render = scene(1.25, 20.0, 130.0, size=(300, 320))
    top = np.zeros(held.shape, dtype=bool)
    top[40:100, 35:85] = True
    moved = render.copy()
    moved[20 + 50:20 + 125 + 6, 130 + 44:130 + 106] = render[20 + 50 - 6:20 + 125, 130 + 44:130 + 106]
    moved[60:150, 10:80] = (245, 245, 240)  # the board
    scale, row, column = judge.region_aligned(photo, top, held > 0.5, moved, (1.25, 20.0, 130.0))
    return [abs(row - 26) <= 2.0, abs(column - 130) <= 2.0]


def pupils_laid():
    """Two pupils 100 px apart laid on two 50 px apart, 10 rows and 20 columns in, make the place (0.5, 10, 20)."""
    photo = np.array([[100.0, 200.0], [200.0, 200.0]])
    render = photo * 0.5 + np.array([20.0, 10.0])
    return [round(value, 6) for value in judge.pupil_place(photo, render)]


def box_squared():
    """A 10 x 40 mask's box is square, 40 wide padded by PAD (0.08) each side to 46, about its middle (49.5)."""
    mask = np.zeros((100, 100), dtype=bool)
    mask[45:55, 30:70] = True
    return judge.square_box(mask, mask.shape)


def crop_padded():
    """A crop running past the frame's corner is padded with the fill."""
    picture = np.full((10, 10), 7, np.uint8)
    out = judge.cropped(picture, (-2, -2, 6), fill=1)
    return [int(out[0, 0]), int(out[2, 2]), int(out[5, 5]), out.shape]


def masks_united():
    """The renders' mask passes are united with the photo's only when every render has one."""
    photo, render = np.zeros((4, 4), bool), np.zeros((4, 4), bool)
    photo[0, 0], render[3, 3] = True, True
    both = judge.region_mask(photo, [render, render])
    one = judge.region_mask(photo, [render, None])
    return [both[1], int(both[0].sum()), one[1], int(one[0].sum())]


def outside_grey():
    """Outside the region the crop is MASK_GREY, inside its own."""
    picture = np.zeros((2, 2, 3), np.uint8)
    mask = np.array([[True, False], [False, False]])
    out = judge.masked(picture, mask)
    return [int(out[0, 0, 0]), int(out[1, 1, 0])]


def render_laid():
    """A render pixel at (scale * r + row, scale * c + column) lands at photo pixel (r, c) times the frame's scale."""
    render = np.zeros((40, 40))
    render[2 * 5 + 4, 2 * 7 + 6] = 1.0
    out = judge.laid(render, (2.0, 4.0, 6.0), 1.0, (20, 20), order=0)
    return [tuple(int(value) for value in np.argwhere(out == 1.0)[0])]


def cache_emptied():
    """A weights cache over its cap is emptied before the load; one under it is kept."""
    import tempfile
    held_cap = distance.CACHE_CAP_BYTES
    with tempfile.TemporaryDirectory() as folder:
        cache = pathlib.Path(folder) / "cache"
        cache.mkdir()
        (cache / "weights.pth").write_bytes(b"x" * 64)
        distance.CACHE_CAP_BYTES = 100
        kept = (distance.cache_held(cache) / "weights.pth").exists()
        (cache / "more.pth").write_bytes(b"x" * 64)
        emptied = not (distance.cache_held(cache) / "weights.pth").exists()
    distance.CACHE_CAP_BYTES = held_cap
    return [kept, emptied]


@pytest.mark.parametrize("case, made_value, wanted", [
    ("a worse round past its noise is red, within it the same, a better one green", verdicts,
     ["red", "same", "green", "not drawn"]),
    ("the noise is the spread over renders of one scene", noise_spread, 0.02),
    ("the person is laid on the render at her own scale and place", person_laid, [True, True, True]),
    ("a garment is laid where it stands, near the person's place", garment_laid, [True, True]),
    ("a head is laid pupil on pupil", pupils_laid, [0.5, 10.0, 20.0]),
    ("a region's crop is square and padded", box_squared, (26, 26, 46)),
    ("a crop past the frame is padded", crop_padded, [1, 7, 7, (6, 6)]),
    ("the renders' masks are united only when every render has one", masks_united, ["photo+render", 2, "photo", 1]),
    ("outside the region is grey", outside_grey, [0, judge.MASK_GREY]),
    ("a render is laid into the common frame by its place", render_laid, [(5, 7)]),
    ("the weights cache keeps under its cap", cache_emptied, [True, True]),
])
def test_a_region_turns_red_only_past_the_renders_own_noise(case, made_value, wanted):
    assert made_value() == wanted, case
