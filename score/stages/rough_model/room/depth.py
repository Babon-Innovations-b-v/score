"""Measure each picture of a view set in metres with Depth Anything 3's metric model, on this PC's card.

    $DA3_PYTHON score/stages/rough_model/room/depth.py <set folder>

Reads <set folder>/turns.json ({name: {yaw, pitch, fov, sha}}) and <name>.png beside it; writes <name>.npz (points: H x
W x 3 in metres in the camera's own OpenCV frame, x right, y down, z ahead; mask; rgb, the picture as the model saw
it) and depth.json (the model, its seconds and each view's median distance).

DA3METRIC-LARGE only (Apache-2.0, ByteDance-Seed/Depth-Anything-3; the owner on 2099 #270, 2026-12-03: DA3-GIANT,
DA3-LARGE and the Nested models are CC BY-NC 4.0 and never used). Its metric depth is the model's output times the
picture's focal length in pixels over 300 (the model card's rule); the focal length is the view's recorded lens. Runs
in its own environment (DA3_PYTHON, default {PROPS_HOME}/envs/da3/bin/python: Python 3.11, torch 2.11 cu128 and the
repository at 3d835ec1 installed editable), never the framework's; it holds the card through tools/props/card.py.
"""
import json
import pathlib
import sys
import time

import numpy as np
import torch
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools" / "props"))
from card import claimed  # noqa: E402

MODEL = "depth-anything/DA3METRIC-LARGE"  # Apache-2.0; never DA3-GIANT, DA3-LARGE or Nested (CC BY-NC 4.0)
METRIC_FOCAL = 300.0  # the model card's focal length its metric output is given at
SIZE = (1008, 563)  # the picture as sent: 16:9 at the model's 14-pixel patches


def intrinsics(width, height, fov):
    """The pinhole of a picture `width` wide with a lens `fov` degrees across it."""
    focal = width / 2 / np.tan(np.radians(fov) / 2)
    return np.array([[focal, 0, width / 2], [0, focal, height / 2], [0, 0, 1]], np.float64)


def points_of(depth, lens):
    """Every pixel's point in the camera's OpenCV frame at its `depth`."""
    height, width = depth.shape
    u, v = np.meshgrid(np.arange(width) + 0.5, np.arange(height) + 0.5)
    return np.stack([(u - lens[0, 2]) / lens[0, 0] * depth, (v - lens[1, 2]) / lens[1, 1] * depth, depth], -1)


def measured(model, picture, fov):
    """(points, mask, rgb) of one picture by the metric model, at the view's recorded lens."""
    prediction = model.inference([np.asarray(picture.convert("RGB").resize(SIZE, Image.LANCZOS))])
    raw = np.asarray(prediction.depth[0], dtype=np.float64)
    lens = intrinsics(raw.shape[1], raw.shape[0], fov)
    depth = lens[0, 0] * raw / METRIC_FOCAL
    return points_of(depth, lens).astype(np.float32), np.isfinite(depth) & (depth > 0), prediction.processed_images[0]


def main(folder):
    from depth_anything_3.api import DepthAnything3
    turns = json.loads((folder / "turns.json").read_text())
    report = {"model": MODEL, "views": {}}
    with claimed("Depth Anything 3 rough room"):
        started = time.time()
        model = DepthAnything3.from_pretrained(MODEL).to("cuda").eval()
        for name, turn in turns.items():
            points, mask, rgb = measured(model, Image.open(folder / f"{name}.png"), float(turn["fov"]))
            np.savez_compressed(folder / f"{name}.npz", points=points, mask=mask, rgb=rgb)
            report["views"][name] = {"median_m": round(float(np.median(points[..., 2][mask])), 3)}
        report["seconds"] = round(time.time() - started, 1)
    (folder / "depth.json").write_text(json.dumps(report, indent=1))
    print(json.dumps(report))


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
