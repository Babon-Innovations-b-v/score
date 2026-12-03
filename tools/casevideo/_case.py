"""One level 1 case made ready to film, in NumPy alone (Blender's Python and the score venv both import it): the
person's skin on each video frame, the video's timeline, the look its seed draws and the static cameras that keep the
whole body in frame.

- `skin`: SOMA's linear blend skinning, each vertex the weighted sum of its joints' moves (world @ inv(bind)); the rig
  joints not in the person's segments carry no weight (MOTOR's motor/landmarks `posed`, for every vertex).
- `timeline`: one video frame each 1/RATE s from the clip's first frame to its last, each at its clip frame (a
  fraction when the clip's rate is not RATE) and its clip time; `on_timeline` the skin there, the two clip frames
  around it blended linearly.
- `parts`: each vertex's share of each garment, from the skin weights of the joint groups it hangs on.
- `look_of`: the skin tone, the clothes, the hair, the floor, the walls and the light a case's seed draws.
- `filmed`: each view's camera, at its angle from the clip's heading and its height, as close as keeps every skinned
  vertex of every frame inside the picture by MARGIN, looking at the middle of the whole clip's skin.
"""
import json
import pathlib
import zlib

import numpy as np

RATE = 30.0  # GEM-X reads every clip at 30 Hz (tools/cloud/gemx/on_machine.py FPS)
# LabValidation's phone videos as GEM-X reads them there: 720 x 1280, upright; the lab's calibration's horizontal
# field of view, 43.0 degrees (tools/labval/CLAUDE.md).
SIZE = (720, 1280)
FIELD_DEGREES = 43.0
# The views: their angle from the clip's heading (0 the person's front), their side drawn per case.
VIEWS = {"front_oblique": 45.0, "side": 90.0, "front": 0.0}
HEIGHTS = (1.0, 1.4)  # the camera's height over the floor, metres, drawn per view
MARGIN = 0.05  # of the picture's width and height kept clear around the body on every frame
NEAREST = 0.5  # metres: no skin closer to the camera
DISTANCES = 1.0 * 1.02 ** np.arange(220)  # the horizontal distances tried, 1 m to about 78 m
FIT_FRAMES = 48  # frames of the clip checked for the fit (evenly spread, first and last among them)

# The garments: each a set of SOMA joints whose summed weight puts a vertex in it.
SKIN_JOINTS = ("Head", "HeadEnd", "Neck1", "Neck2", "LeftHand", "RightHand")
TOP_JOINTS = ("Spine1", "Spine2", "Chest", "LeftShoulder", "RightShoulder", "LeftArm", "RightArm")
TROUSER_JOINTS = ("Root", "Hips", "LeftLeg", "RightLeg")
SHOE_JOINTS = ("LeftFoot", "LeftToeBase", "LeftToeEnd", "RightFoot", "RightToeBase", "RightToeEnd")
FOREARMS = ("LeftForeArm", "RightForeArm")
SHINS = ("LeftShin", "RightShin")
PARTS = ("skin", "top", "trousers", "shoes", "hair")
# The hair: the head's vertices above HAIR_TOP under its highest point, and behind its front by HAIR_BACK of its depth
# above the ears' height (HAIR_EARS under the top), in the bind; its edge rises over HAIR_EDGE.
HAIR_TOP = 0.075
HAIR_EARS = 0.14
HAIR_BACK = 0.6
HAIR_EDGE = 0.02

# What a seed draws from, linear RGB.
SKIN_TONES = ((0.80, 0.56, 0.44), (0.72, 0.47, 0.35), (0.58, 0.36, 0.24), (0.42, 0.25, 0.16), (0.27, 0.15, 0.09),
              (0.16, 0.09, 0.06), (0.86, 0.64, 0.53))
TOPS = ((0.70, 0.08, 0.07), (0.05, 0.12, 0.40), (0.85, 0.85, 0.83), (0.03, 0.03, 0.035), (0.10, 0.32, 0.12),
        (0.80, 0.55, 0.06), (0.35, 0.36, 0.38), (0.45, 0.20, 0.45), (0.10, 0.45, 0.55), (0.02, 0.25, 0.15))
TROUSERS = ((0.04, 0.08, 0.20), (0.02, 0.02, 0.025), (0.25, 0.25, 0.27), (0.45, 0.36, 0.22), (0.10, 0.15, 0.10),
            (0.08, 0.14, 0.30), (0.55, 0.52, 0.48))
SHOES = ((0.70, 0.70, 0.70), (0.02, 0.02, 0.02), (0.20, 0.20, 0.22), (0.12, 0.06, 0.03), (0.45, 0.04, 0.04))
HAIRS = ((0.01, 0.008, 0.006), (0.06, 0.03, 0.015), (0.18, 0.09, 0.04), (0.55, 0.38, 0.17), (0.40, 0.40, 0.40))
FLOORS = ("concrete", "wood", "tiles")
FLOOR_COLOURS = ((0.30, 0.30, 0.30), (0.12, 0.12, 0.13), (0.40, 0.25, 0.12), (0.50, 0.48, 0.44), (0.20, 0.22, 0.25))
WALL_COLOURS = ((0.70, 0.70, 0.68), (0.40, 0.42, 0.45), (0.55, 0.50, 0.42), (0.20, 0.22, 0.25), (0.60, 0.65, 0.70))


def person(job_path):
    """A case's one person: its rig, segments and targets (world, points, faces, weights), the targets read from the
    path its job.json names (relative to the job's folder)."""
    job_path = pathlib.Path(job_path)
    job = json.loads(job_path.read_text())
    if len(job["people"]) != 1:
        raise ValueError(f"{job_path}: {len(job['people'])} people; a case films one")
    entry = job["people"][0]
    with np.load(job_path.parent / entry["targets"]) as targets:
        found = {name: targets[name] for name in ("world", "points", "faces", "weights")}
    return {"rate": float(job["rate"]), "name": entry["name"], "names": [str(name) for name in entry["rig"]["names"]],
            "bind": np.asarray(entry["rig"]["bind"], dtype=float),
            "segments": [str(name) for name in entry["segments"]],
            **found}


def skin(case, frames=None):
    """The skin's vertices on clip frames `frames` (all when None), frames x vertices x 3, the case's world."""
    world = np.asarray(case["world"], dtype=float)
    world = world if frames is None else world[frames]
    joints = [case["names"].index(segment) for segment in case["segments"]]
    moves = world @ np.linalg.inv(case["bind"][joints])  # frames x segments x 4 x 4
    weights = np.asarray(case["weights"], dtype=float)[:, joints]  # vertices x segments
    blended = np.einsum("vs,fsij->fvij", weights, moves[:, :, :3, :])  # frames x vertices x 3 x 4
    points = np.asarray(case["points"], dtype=float)
    return np.einsum("fvij,vj->fvi", blended[..., :3], points) + blended[..., 3]


def timeline(rate, frames):
    """The video's frames at RATE over a clip of `frames` frames at `rate`: (clip frame of each, a float; clip time of
    each, seconds)."""
    count = int(np.floor((frames - 1) / rate * RATE + 1e-9)) + 1
    times = np.arange(count) / RATE
    return times * rate, times


def on_timeline(case, clip_frames):
    """The skin at each of `clip_frames` (floats), the clip frames on either side blended linearly."""
    below = np.floor(clip_frames).astype(int)
    above = np.minimum(below + 1, len(case["world"]) - 1)
    share = (clip_frames - below)[:, None, None]
    needed = np.unique(np.concatenate([below, above]))
    skins = dict(zip(needed.tolist(), skin(case, needed)))
    return np.stack([skins[low] * (1.0 - part) + skins[high] * part
                     for low, high, part in zip(below.tolist(), above.tolist(), share[:, 0, 0].tolist())])


def seed_of(name):
    """A case's seed, from its name alone: the same case always looks the same."""
    return zlib.crc32(name.encode())


def look_of(seed):
    """What the seed draws: tones, garments, hair, floor, walls, light and the views' side and heights."""
    draw = np.random.default_rng(seed)
    pick = lambda options: options[int(draw.integers(len(options)))]  # noqa: E731
    return {"seed": int(seed), "skin": pick(SKIN_TONES), "top": pick(TOPS), "trousers": pick(TROUSERS),
            "shoes": pick(SHOES), "hair": pick(HAIRS), "long sleeves": bool(draw.random() < 0.4),
            "long trousers": bool(draw.random() < 0.75), "has hair": bool(draw.random() < 0.85),
            "floor": pick(FLOORS), "floor colour": pick(FLOOR_COLOURS), "walls": pick(WALL_COLOURS),
            "sun azimuth": float(draw.uniform(0.0, 360.0)), "sun elevation": float(draw.uniform(35.0, 70.0)),
            "sun strength": float(draw.uniform(2.0, 4.0)), "sky strength": float(draw.uniform(0.25, 0.5)),
            "side": float(pick((-1.0, 1.0))), "heights": [float(draw.uniform(*HEIGHTS)) for _ in VIEWS]}


def parts(case, look):
    """Each vertex's share of each garment, vertices x PARTS in [0, 1]: a vertex wears the part whose share is over a
    half. The skin, top, trousers and shoes are the summed skin weights of their joint groups (smooth over the skin, so
    a garment's edge runs between vertices, not along faces); the hair, where drawn, takes the scalp from the rest."""
    names, weights = case["names"], np.asarray(case["weights"], dtype=float)
    groups = {"skin": SKIN_JOINTS, "top": TOP_JOINTS, "trousers": TROUSER_JOINTS, "shoes": SHOE_JOINTS}
    groups = {part: list(joints) for part, joints in groups.items()}
    groups["top" if look["long sleeves"] else "skin"] += FOREARMS
    groups["trousers" if look["long trousers"] else "skin"] += SHINS
    shares = np.stack([weights[:, [names.index(joint) for joint in groups[part] if joint in names]].sum(axis=1)
                       for part in PARTS[:4]] + [np.zeros(len(weights))], axis=1)
    if look["has hair"]:
        shares[:, -1] = hair(case)
        shares[:, :-1] *= 1.0 - shares[:, -1:]
    return np.clip(shares, 0.0, 1.0)


def bind_front(case):
    """The bind's front, a horizontal unit vector: from the feet to the toes."""
    names, bind = case["names"], case["bind"]
    toes = [names.index(name) for name in ("LeftToeBase", "RightToeBase")]
    feet = [names.index(name) for name in ("LeftFoot", "RightFoot")]
    front = (bind[toes, :3, 3] - bind[feet, :3, 3]).mean(axis=0) * (1.0, 0.0, 1.0)
    return front / np.linalg.norm(front)


def hair(case):
    """Each vertex's share of the scalp in the bind: the head's (weighted) near its top, or above the ears behind its
    front, rising over HAIR_EDGE metres."""
    points = np.asarray(case["points"], dtype=float)
    head = np.asarray(case["weights"])[:, case["names"].index("Head")]
    held = head > 0.5
    top = points[held, 1].max()
    ahead = points @ bind_front(case)
    front, back = ahead[held].max(), ahead[held].min()
    rise = lambda over: np.clip(over / HAIR_EDGE + 0.5, 0.0, 1.0)  # noqa: E731
    crown = rise(points[:, 1] - (top - HAIR_TOP))
    behind = np.minimum(rise(points[:, 1] - (top - HAIR_EARS)), rise(front - HAIR_BACK * (front - back) - ahead))
    return np.clip(head * 2.0 - 1.0, 0.0, 1.0) * np.maximum(crown, behind)


def heading(case):
    """The clip's heading, a horizontal unit vector: the bind's front (heels to toes) turned by the Hips each frame,
    averaged."""
    hips = np.linalg.inv(case["bind"][case["names"].index("Hips"), :3, :3])
    turns = np.asarray(case["world"])[:, case["segments"].index("Hips"), :3, :3] @ hips
    facing = (turns @ bind_front(case)) * (1.0, 0.0, 1.0)
    mean = facing.mean(axis=0)
    mean = mean if np.linalg.norm(mean) > 1e-3 else facing[0]
    return mean / np.linalg.norm(mean)


def intrinsics(size=SIZE, field_degrees=FIELD_DEGREES):
    """A pinhole camera of `size` (width, height) and horizontal field of view: width, height, fx, fy, cx, cy."""
    width, height = size
    focal = width / 2.0 / np.tan(np.radians(field_degrees) / 2.0)
    return {"width": int(width), "height": int(height), "fx": float(focal), "fy": float(focal),
            "cx": width / 2.0, "cy": height / 2.0}


def looking(place, target):
    """The world-from-camera pose of a camera at `place` looking at `target` (OpenCV axes: x right, y down, z ahead;
    the world's up is +Y)."""
    ahead = (target - place) / np.linalg.norm(target - place)
    right = np.cross(ahead, (0.0, 1.0, 0.0))
    right /= np.linalg.norm(right)
    pose = np.eye(4)
    pose[:3, :3] = np.stack([right, np.cross(ahead, right), ahead], axis=1)
    pose[:3, 3] = place
    return pose


def projected(points, pose, camera):
    """`points` (... x 3, world) in the picture: (... x 2 pixels, ... depths)."""
    inside = (points - pose[:3, 3]) @ pose[:3, :3]
    depth = inside[..., 2]
    safe = np.where(depth > 1e-6, depth, 1e-6)
    return np.stack([camera["fx"] * inside[..., 0] / safe + camera["cx"],
                     camera["fy"] * inside[..., 1] / safe + camera["cy"]], axis=-1), depth


def framed(pixels, depth, camera):
    """Whether every point is ahead of the camera by NEAREST and inside the picture by MARGIN."""
    width, height = camera["width"], camera["height"]
    return bool(np.all(depth > NEAREST) and np.all(pixels[..., 0] >= MARGIN * width)
                and np.all(pixels[..., 0] <= (1.0 - MARGIN) * width) and np.all(pixels[..., 1] >= MARGIN * height)
                and np.all(pixels[..., 1] <= (1.0 - MARGIN) * height))


def filmed(skins, front, look, camera):
    """Each view's camera for the clip's skins (frames x vertices x 3): {view: {"pose", "angle", "height",
    "distance", "body pixels"}}. Raises when no distance keeps the body in frame."""
    picked = skins[np.unique(np.linspace(0, len(skins) - 1, FIT_FRAMES).round().astype(int))]
    low, high = picked.reshape(-1, 3).min(axis=0), picked.reshape(-1, 3).max(axis=0)
    target = np.array([(low[0] + high[0]) / 2.0, (low[1] + high[1]) / 2.0, (low[2] + high[2]) / 2.0])
    views = {}
    for (view, angle), height in zip(VIEWS.items(), look["heights"]):
        turn = np.radians(angle * look["side"])
        away = np.array([np.cos(turn) * front[0] + np.sin(turn) * front[2], 0.0,
                         -np.sin(turn) * front[0] + np.cos(turn) * front[2]])
        for distance in DISTANCES:
            place = target + away * distance
            place[1] = height
            pose = looking(place, target)
            pixels, depth = projected(picked, pose, camera)
            if framed(pixels, depth, camera):
                break
        else:
            raise ValueError(f"{view}: no distance up to {DISTANCES[-1]:.0f} m keeps the body in frame")
        tall = np.ptp(projected(skins, pose, camera)[0][..., 1], axis=1)
        views[view] = {"pose": pose, "angle": float(angle * look["side"]), "height": float(height),
                       "distance": float(distance),
                       "body pixels": {"least": float(tall.min()), "median": float(np.median(tall)),
                                       "most": float(tall.max())}}
    return views


def view_record(case_name, view, filmed_view, camera, clip_frames, clip_times, rate):
    """A view's JSON beside its video: the camera (intrinsics, world-from-camera in OpenCV axes, the world the case's:
    metres, +Y up) and each video frame's place on the clip."""
    return {"case": case_name, "view": view, **camera,
            "world_from_camera": filmed_view["pose"].round(6).tolist(),
            "camera axes": "x right, y down, z ahead (OpenCV)", "world": "the case's: metres, +Y up",
            "angle from heading degrees": filmed_view["angle"], "height m": filmed_view["height"],
            "distance m": filmed_view["distance"], "body pixels": filmed_view["body pixels"],
            "video rate": RATE, "clip rate": rate,
            "clip frames": [round(float(frame), 6) for frame in clip_frames],
            "clip times": [round(float(time), 6) for time in clip_times]}
