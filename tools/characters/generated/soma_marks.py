"""SOMA's head marks, picked once on its mean (#223 head foundation, step 1): the vertex ids the head's registration
(`head_fit`) reads off every person's SOMA mesh, which shares the template's topology.

    python -m tools.characters.generated.soma_marks [SOMA_neutral.npz] [out.json]

Written to data/people/head/soma.json:
- `landmarks`: the skull's and face's points of SCORE's landmark set (score/stages/sim_body/inside/landmarks, its
  heaviest corner on SOMA's mid detail): nasion, menton, head_vertex, forehead, opisthocranion, head_side_l/r and the
  jugular notch (the neck's measure, `head_fit.neck_ratio`); the
  nose's tip (`nose_tip` on the mean); the mouth's two corners (its rim's ends across).
- `eye_rims` (two closed loops, the lid margins: the rims of SOMA's eye bags) and `mouth_rim` (the lips' seam: the
  mouth bag's rim).
- `jaw_outline`: the lower face's outline seen from the front, JAW_LEVELS levels per side from the mouth's corners
  down to over the menton, and the menton between them.
- `jaw_ring`: the head region's border as one closed edge loop: the rim of the faces over a plane level across that
  meets the throat's front JAW_UNDER_MENTON under the menton and the nape at the haircap's lowest point at the back
  (the occipital hairline), so it runs under the chin, under the jaw's angles and the ears' lobes to the nape; the
  eye and mouth bags are wholly the head's (the plane cuts the mouth bag's floor inside the neck).
- `neck_ring`: the neck's level loop NECK_UNDER_JAW under the jaw ring's lowest point, over the collar.
- `masks`: `head` (the jaw ring and everything over it), `band` (between the rings, neither ring), `beard` (the head
  region's face under BEARD_UNDER_EYES and in front of the head's middle depth, never the nose, scalp, a bag or the
  band) and
  `scalp` (SOMA's haircap in the head region).
"""
import json
import pathlib
import sys

import numpy as np

from tools.characters.generated import body

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / "data/people/head/soma.json"
LANDMARK_FOLDER = REPO / "score/stages/sim_body/inside"
TABLE_MARKS = ("nasion", "menton", "head_vertex", "forehead", "opisthocranion", "head_side_l", "head_side_r",
               "jugular_notch")
FRAME = np.eye(3)  # SOMA's across, up and front are its x, y and z (its metadata: +Y up, +Z forward)
NOSE_ACROSS = 0.012  # m: the nose's tip is sought this near the middle between the eyes, across
NOSE_UNDER_EYES = (0.015, 0.06)  # m: and between these under the eyes
JAW_UNDER_MENTON = 0.012  # m: the jaw ring meets the throat's front this far under the menton (the submental crease)
NECK_UNDER_JAW = 0.04  # m: the neck ring lies level this far under the jaw ring's lowest point (over the collar)
MIDLINE_M = 0.006  # a point this near the midline (either side) is on it
JAW_LEVELS = 4  # levels of the jaw's outline each side
OUTLINE_OVER_MENTON = 0.01  # m: the outline's lowest level stands this over the menton
BEARD_UNDER_EYES = 0.03  # m: the beard zone is the face under this under the eyes' middle (under the cheekbones),
NOSE_HALF = 0.02  # never the nose: within this of the midline
NOSE_UNDER_TIP = 0.012  # and over this under its tip (its base; the upper lip under it is the moustache's)
RIM_LEAST = 8  # a bag's rim is a loop of more points than this


def table_ids(mean, low_faces, mid_of_low, names=TABLE_MARKS):
    """Each named landmark's SOMA mid point: its low-detail face's heaviest corner. {name: id}."""
    sys.path.insert(0, str(LANDMARK_FOLDER))
    from landmarks._table import LANDMARKS
    return {name: int(mid_of_low[low_faces[LANDMARKS[name][0]]][int(np.argmax(LANDMARKS[name][1]))])
            for name in names}


def bag_rims(faces, bag):
    """The rims of a bag's faces as closed loops of more than RIM_LEAST points (`body.bag_margins`)."""
    return [loop for loop in body.bag_margins(faces, bag) if len(loop) > RIM_LEAST]


def nose_tip(points, eyes_middle, frame):
    """The most forward point within NOSE_ACROSS of the middle between the eyes and NOSE_UNDER_EYES under them."""
    across, up, front = frame
    relative = points - eyes_middle
    rise = relative @ up
    near = (np.abs(relative @ across) < NOSE_ACROSS) & (rise < -NOSE_UNDER_EYES[0]) & (rise > -NOSE_UNDER_EYES[1])
    if not near.any():
        raise SystemExit("no nose under the eyes")
    return points[near][np.argmax(relative[near] @ front)]


def nose_tip_id(points, skin, eyes_middle):
    """The nose's tip (`nose_tip` over the `skin` points on SOMA's frame under `eyes_middle`): its point's id."""
    tip = nose_tip(points[skin], eyes_middle, FRAME)
    return int(np.argmin(np.linalg.norm(points - tip, axis=1)))


def mouth_corners(points, rim):
    """The mouth `rim`'s two ends across: (left, right) ids (left at +x, SOMA's own left)."""
    return int(rim[np.argmax(points[rim, 0])]), int(rim[np.argmin(points[rim, 0])])


def jaw_outline(points, head, top, bottom, levels=JAW_LEVELS):
    """The lower face's outline from the front: at `levels` heights from `top` down to `bottom`, the `head` point in
    front of the head's middle depth that stands furthest out across on each side. (ids: the left side's top down,
    then the right's)."""
    middle_depth = (points[head, 2].min() + points[head, 2].max()) / 2.0
    front = np.flatnonzero(head & (points[:, 2] > middle_depth))
    spacing = abs(top - bottom) / max(levels - 1, 1)
    found = []
    for sign in (1.0, -1.0):
        for height in np.linspace(top, bottom, levels):
            near = front[np.abs(points[front, 1] - height) < spacing / 2.0]
            found.append(int(near[np.argmax(sign * points[near, 0])]))
    return found


def cut_height(points, front, back):
    """The height of a plane level across through the `front` and `back` points (y, z), at each point's depth."""
    slope = (front[0] - back[0]) / (front[1] - back[1])
    return back[0] + (points[:, 2] - back[1]) * slope


def region_over(faces, over):
    """The faces wholly `over` (points), their largest piece: (which points it holds, its one rim as an ordered closed
    loop of ids). A region with more than one rim is refused."""
    kept = body.largest_piece(faces, over[faces].all(1))
    rims = body.boundary_loops(faces[kept])
    if len(rims) != 1:
        raise SystemExit(f"the region has {len(rims)} rims, not one")
    held = np.zeros(len(over), bool)
    held[np.unique(faces[kept])] = True
    return held, rims[0]


def throat_front(points, level):
    """The throat's front at `level` on the midline: (y, z) of its most forward point within 3 mm of the level."""
    near = (np.abs(points[:, 0]) < MIDLINE_M) & (np.abs(points[:, 1] - level) < 0.003)
    return np.array([level, points[near, 2].max()])


def nape(points, scalp):
    """The occipital hairline: the scalp's lowest midline point at the back, (y, z)."""
    back = scalp & (np.abs(points[:, 0]) < MIDLINE_M) & (points[:, 2] < 0.0)
    lowest = np.flatnonzero(back)[np.argmin(points[back, 1])]
    return points[lowest, [1, 2]]


def masks(points, head, neck, neck_ring, scalp, bags, eyes_middle, nose):
    """The disjoint marks on SOMA's points: {head, band, beard, scalp} (boolean); `nose` its tip."""
    band = neck & ~head
    band[neck_ring] = False
    middle_depth = (points[head, 2].min() + points[head, 2].max()) / 2.0
    face = head & (points[:, 1] < eyes_middle[1] - BEARD_UNDER_EYES) & (points[:, 2] > middle_depth)
    on_nose = (np.abs(points[:, 0]) < NOSE_HALF) & (points[:, 1] > nose[1] - NOSE_UNDER_TIP)
    return {"head": head, "band": band, "beard": face & ~on_nose & ~scalp & ~bags.any(1), "scalp": scalp & head}


def marks_of(model):
    """Every head mark on SOMA's mean (`model`: SOMA_neutral.npz's arrays): the record written to soma.json."""
    points = model["mean"].astype(float) / 100.0
    faces = model["triangles"].astype(np.int64)
    bags = np.zeros((len(points), 2), bool)
    bags[model["segment_eye_bags"], 0] = True
    bags[model["segment_mouth_bag"], 1] = True
    scalp = np.zeros(len(points), bool)
    scalp[model["segment_haircap"]] = True
    eye_rims = sorted(bag_rims(faces, bags[:, 0]), key=lambda loop: -points[loop, 0].mean())
    mouth_rim = np.concatenate(bag_rims(faces, bags[:, 1]))
    eyes_middle = points[np.concatenate(eye_rims)].mean(0)
    landmarks = table_ids(points, model["triangles_low"].astype(np.int64), model["lod_mid_to_low"].astype(np.int64))
    landmarks["nose_tip"] = nose_tip_id(points, ~bags.any(1), eyes_middle)
    landmarks["mouth_corner_l"], landmarks["mouth_corner_r"] = mouth_corners(points, mouth_rim)
    menton = points[landmarks["menton"]]
    front = throat_front(points, menton[1] - JAW_UNDER_MENTON)
    head, jaw_ring = region_over(faces, (points[:, 1] > cut_height(points, front, nape(points, scalp))) | bags.any(1))
    neck, neck_ring = region_over(faces, points[:, 1] > points[jaw_ring, 1].min() - NECK_UNDER_JAW)
    outline = jaw_outline(points, head & ~bags.any(1), points[[landmarks["mouth_corner_l"]], 1][0],
                          menton[1] + OUTLINE_OVER_MENTON)
    marked = masks(points, head, neck, neck_ring, scalp, bags, eyes_middle, points[landmarks["nose_tip"]])
    return {"source": "SOMA_neutral.npz mid detail (18056 points), its mean", "landmarks": landmarks,
            "eye_rims": [loop.tolist() for loop in eye_rims], "mouth_rim": mouth_rim.tolist(),
            "jaw_outline": outline[:JAW_LEVELS] + [landmarks["menton"]] + outline[JAW_LEVELS:][::-1],
            "jaw_ring": jaw_ring.tolist(), "neck_ring": neck_ring.tolist(),
            "masks": {name: np.flatnonzero(mask).tolist() for name, mask in marked.items()}}


def main():
    source = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else body.SOMA
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else OUT
    record = marks_of(np.load(source))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, separators=(",", ":")))
    print(f"soma marks: {len(record['jaw_ring'])} jaw ring, {len(record['neck_ring'])} neck ring, "
          f"{len(record['masks']['head'])} head, {len(record['masks']['band'])} band points -> {out}")


if __name__ == "__main__":
    main()
