"""The rough room of a measured view set (depth.py's <name>.npz beside turns.json).

    python -m score.stages.rough_model.room <set folder> --known <view>:<x0,x1,y0,y1>/<view>:<x0,x1,y0,y1>=<metres>
        [--check <name>=<view>:<box>/<view>:<box>=<metres> ...] [--hold <view> ...]

The first view in turns.json is the anchor (the base draw the others are turned from): its gain stays 1 and the
known size is best measured in it; `--hold` names more views whose own metres stand (the locked pair's other picture,
whose metres a second known size confirms), so only the generated views are aligned to them. Writes <set folder>/rough-room.json (rough_room's record, the views' turns and the model) and the pictures it is
judged by: top.jpg (the cloud from above, its ceiling cut off), side.jpg (from the left), out34.jpg (from above front
left) and views.jpg (the same, each view its own colour, so a view that disagrees shows). Prints one summary line.
"""
import argparse
import json
import pathlib

import numpy as np
from PIL import Image

from score.stages.rough_model import room

PALETTE = np.array([[230, 90, 60], [60, 160, 230], [90, 210, 90], [230, 200, 60], [200, 90, 220], [80, 220, 210],
                    [240, 140, 40], [150, 150, 255], [255, 120, 160], [170, 230, 120], [120, 120, 120],
                    [250, 250, 250]], np.uint8)
PICTURE = (960, 540)


def pair(words):
    """`<view>:<x0,x1,y0,y1>/<view>:<box>=<metres>` -> {between: ((view, box), (view, box)), metres}."""
    ends, metres = words.rsplit("=", 1)
    between = []
    for end in ends.split("/"):
        name, box = end.split(":")
        between.append((name, tuple(float(value) for value in box.split(","))))
    return {"between": tuple(between), "metres": float(metres)}


def loaded(folder):
    """The set's views: turns.json's turns with each view's measured points."""
    views = []
    for name, turn in json.loads((folder / "turns.json").read_text()).items():
        data = np.load(folder / f"{name}.npz")
        views.append({"name": name, "yaw": float(turn["yaw"]), "pitch": float(turn["pitch"]),
                      "fov": float(turn["fov"]), "points": data["points"], "mask": data["mask"], "rgb": data["rgb"]})
    return views


def look(eye, target):
    """(yaw, pitch) of a camera at `eye` looking at `target`."""
    direction = np.asarray(target, dtype=np.float64) - eye
    return (np.degrees(np.arctan2(direction[0], direction[2])),
            np.degrees(np.arctan2(direction[1], np.hypot(direction[0], direction[2]))))


def splat(points, colours, eye, target, fov=55.0):
    """The points drawn nearest last through a pinhole at `eye` looking at `target`."""
    camera = (points - eye) @ room.basis(*look(eye, target))
    ahead = camera[:, 2] > 0.05
    camera, colours = camera[ahead], colours[ahead]
    focal = PICTURE[0] / 2 / np.tan(np.radians(fov) / 2)
    u = (camera[:, 0] / camera[:, 2] * focal + PICTURE[0] / 2).astype(int)
    v = (camera[:, 1] / camera[:, 2] * focal + PICTURE[1] / 2).astype(int)
    picture = np.full((PICTURE[1], PICTURE[0], 3), 18, np.uint8)
    order = np.argsort(-camera[:, 2])
    for step_u in (-1, 0, 1):
        for step_v in (-1, 0, 1):
            across, down = u[order] + step_u, v[order] + step_v
            inside = (across >= 0) & (across < PICTURE[0]) & (down >= 0) & (down < PICTURE[1])
            picture[down[inside], across[inside]] = colours[order][inside]
    return picture


def pictures(views, scale, record, folder):
    """top, side, out34 and views pictures of the scaled cloud, its ceiling cut off."""
    clouds, colours, tags = [], [], []
    for index, view in enumerate(views):
        points, keep = room.in_room(view, scale)
        clouds.append(points[keep])
        colours.append(np.asarray(view["rgb"])[keep])
        tags.append(np.full(int(keep.sum()), index))
    cloud, colour, tag = np.concatenate(clouds), np.concatenate(colours), np.concatenate(tags)
    ceiling = record["shell"]["walls"]["ceiling"] or 1.0
    cut = cloud[:, 1] < ceiling - 0.25
    target = np.array([0.0, -0.4, 0.0])
    for name, eye, tint in (("top", np.array([0.0, 6.0, 0.01]), False), ("side", np.array([-6.0, 0.2, 0.0]), False),
                            ("out34", np.array([-3.2, 3.4, -3.0]), False), ("views", np.array([-3.2, 3.4, -3.0]), True)):
        drawn = PALETTE[tag[cut] % len(PALETTE)] if tint else colour[cut]
        Image.fromarray(splat(cloud[cut], drawn, eye, target)).save(folder / f"{name}.jpg", quality=88)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--known", required=True, type=pair)
    parser.add_argument("--check", action="append", default=[])
    parser.add_argument("--hold", action="append", default=[])
    options = parser.parse_args()
    views = loaded(options.folder)
    checks = [{"name": words.split("=", 1)[0], **pair(words.split("=", 1)[1])} for words in options.check]
    record = room.rough_room(views, options.known, checks, options.hold)
    depth = json.loads((options.folder / "depth.json").read_text())
    record = {"model": depth["model"], "views": {view["name"]: {key: view[key] for key in ("yaw", "pitch", "fov")}
                                                 for view in views}, **record}
    (options.folder / "rough-room.json").write_text(json.dumps(record, indent=1, default=list))
    pictures(room.aligned(views, options.hold), record["scale"], record, options.folder)
    shell = record["shell"]
    print(f"rough room: {shell['wide']} wide, {shell['deep']} deep, {shell['high']} high (m), scale "
          f"{record['scale']}, checks {[(check['name'], check['ratio']) for check in record['checks']]}; "
          f"{options.folder / 'rough-room.json'}")


if __name__ == "__main__":
    main()
