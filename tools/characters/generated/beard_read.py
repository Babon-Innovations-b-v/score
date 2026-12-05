"""The close-up photo's beard (#223), read by SAM 3 (Meta's Segment Anything 3, SAM License: commercial use allowed;
weights WEIGHTS at REVISION, as tools/cloud/images/sam/models.json pins them) on the card, for `skin.photo_beard`:
the photo's instances of "beard" that hold one of the face's beard places (marks.json's MediaPipe points, `marks.py`:
the moustache under the nose, the chin, both lower cheeks), written into the same marks.json as `beard`, run-length
rows of the photo's pixels.

    uv run --no-project -p 3.12 --with torch==2.13.0 --with torchvision==0.28.0 --with transformers==5.24.1 \
        --with pillow python -m tools.characters.generated.beard_read <close-up photo> <marks.json>

SAM 3 is not one of the repo's own dependencies (torch alone is gigabytes), so this one reading runs in its own
throwaway environment like `marks.py`'s; its weights (3.3 GB) come from the Hugging Face cache. Read by colour and
texture alone (the old `photo_beard`, b_hoodie_man, 2026-12-05) the beard lost his moustache, his chin's middle and
his left cheek and took a blob of the hood's shade on his neck; SAM 3's "beard" holds all four parts (0.92 sure).
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image

WEIGHTS = "jetjodh/sam3"
REVISION = "1aa50ce07302cb375f85d8084b68a0fb378b8d85"
PROMPT = "beard"
THRESHOLD = 0.5  # how sure SAM 3 must be of an instance
MASK_THRESHOLD = 0.5  # and of each pixel in it
# Face Mesh's indices on a beard's parts: (a, b) pairs whose middle is the place, the moustache (under the nose's
# base, 164, over the upper lip's top, 0) and its sides, the chin's middle, both lower cheeks over the jaw's angle.
PLACES = [(164, 0), (165, 165), (391, 391), (199, 199), (200, 200), (138, 138), (367, 367), (214, 214), (434, 434)]


def places_of(points):
    """The beard's places (columns, rows) out of the photo's 478 MediaPipe points (PLACES)."""
    points = np.asarray(points, np.float64)
    return np.array([(points[first] + points[second]) / 2.0 for first, second in PLACES])


def holding(masks, places):
    """The union of the `masks` (n x H x W, bool) that hold at least one of the `places` (columns, rows); raises when
    none does (no beard on the photo's beard places)."""
    columns = np.clip(np.round(places[:, 0]).astype(int), 0, masks.shape[2] - 1)
    rows = np.clip(np.round(places[:, 1]).astype(int), 0, masks.shape[1] - 1)
    kept = [mask for mask in masks if mask[rows, columns].any()]
    if not kept:
        raise ValueError(f"SAM 3 found no {PROMPT!r} on the face's beard places")
    return np.logical_or.reduce(kept)


def runs_of(mask):
    """`mask` (H x W, bool) as run-length rows: [row, first column, column past the last] per run."""
    padded = np.pad(mask.astype(np.int8), ((0, 0), (1, 1)))
    rows, columns = np.nonzero(np.diff(padded, axis=1))
    edges = np.column_stack([rows, columns]).reshape(-1, 2, 2)
    return [[int(run[0, 0]), int(run[0, 1]), int(run[1, 1])] for run in edges]


def instances(photo):
    """SAM 3's instances of PROMPT on `photo` (PIL): (masks n x H x W bool, scores)."""
    import torch
    from transformers import Sam3Model, Sam3Processor
    processor = Sam3Processor.from_pretrained(WEIGHTS, revision=REVISION)
    model = Sam3Model.from_pretrained(WEIGHTS, revision=REVISION, torch_dtype=torch.float32).to("cuda").eval()
    tensors = processor(images=photo, text=PROMPT, return_tensors="pt").to("cuda")
    with torch.no_grad():
        outputs = model(**tensors)
    found = processor.post_process_instance_segmentation(
        outputs, threshold=THRESHOLD, mask_threshold=MASK_THRESHOLD,
        target_sizes=tensors["original_sizes"].tolist())[0]
    masks = np.stack([mask.cpu().numpy().astype(bool) for mask in found["masks"]]) if len(found["masks"]) else (
        np.zeros((0, photo.height, photo.width), bool))
    return masks, found["scores"].cpu().numpy()


def main():
    photo_path, marks_path = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    photo = Image.open(photo_path).convert("RGB")
    marks = json.loads(marks_path.read_text())
    if "points" not in marks:
        raise SystemExit("marks.json holds no points: read the close-up again with marks.py")
    masks, scores = instances(photo)
    beard = holding(masks, places_of(marks["points"]))
    marks["beard"] = {"read": f"SAM 3 ({WEIGHTS}@{REVISION[:8]}) {PROMPT!r}",
                      "scores": [round(float(score), 3) for score in scores], "runs": runs_of(beard)}
    marks_path.write_text(json.dumps(marks, indent=1))
    print(f"beard: {int(beard.sum())} pixels from {len(masks)} instances (scores {marks['beard']['scores']}) "
          f"into {marks_path}")


if __name__ == "__main__":
    main()
