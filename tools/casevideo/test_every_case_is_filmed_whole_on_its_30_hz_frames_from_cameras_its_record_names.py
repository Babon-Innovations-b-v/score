"""Level 1's cases filmed (_case.py, cloud.py; render_case.py is Blender's and is not run here): a synthetic body of
cube clusters, each held by one joint of a SOMA-named rig whose bind is turned, moves along a straight line at a known
speed with fixed turns, at the clip rates the set could hold. Its skin is the bind's points carried by each joint's
move from the bind, its video's frames are 1/30 s apart at their exact clip times, every vertex of every video frame
lies inside the picture by the margin through the camera its record names (intrinsics and world-from-camera, read back
from JSON), each view at its angle from the known heading and a height in range; the garments follow the joints, the
hair only where drawn; a case filmed already is no job, and a job carries the targets beside its job.json. Nothing is
rendered or rented.

Breaks, each applied once and seen red (2026-12-03):
- _case.skin's `np.linalg.inv(case["bind"][joints])` made `case["bind"][joints]` -> the skin is off its points.
- _case.timeline's `times * rate` made `times * RATE` -> the 60 Hz clip's video frames name half its clip frames.
- _case.framed's left `MARGIN * width` made `0.0 * width` -> the body is filmed up to the picture's left edge.
- _case.heading's `turns @` dropped (the bind's front) -> the turned walker's front camera films its side.
- _case.parts' FOREARMS line dropped -> a long sleeve leaves the forearm bare.
- cloud.still_to_make's done.json test dropped -> a case filmed already is bought again.
"""
import json
import pathlib
import sys

import numpy as np
import pytest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _case  # noqa: E402
import cloud  # noqa: E402

JOINTS = {"Root": (0.0, 0.0, 0.0), "Hips": (0.0, 0.95, 0.0), "Chest": (0.0, 1.3, 0.0), "Head": (0.0, 1.6, 0.0),
          "LeftForeArm": (0.4, 1.15, 0.0), "LeftFoot": (0.1, 0.1, -0.02), "LeftToeBase": (0.1, 0.04, 0.12),
          "RightFoot": (-0.1, 0.1, -0.02), "RightToeBase": (-0.1, 0.04, 0.12)}
SIZES = {"Head": 0.2}  # each joint's cube of points is 0.08 m across, the head's this
SEGMENTS = [name for name in JOINTS if name != "Root"]


def turn(axis, degrees):
    """A 4 x 4 turn about a world axis (0 x, 1 y, 2 z)."""
    cosine, sine = np.cos(np.radians(degrees)), np.sin(np.radians(degrees))
    first, second = [index for index in range(3) if index != axis]
    found = np.eye(4)
    found[first, first], found[first, second], found[second, first], found[second, second] = (cosine, -sine, sine,
                                                                                              cosine)
    return found


def rig():
    """The bind (each joint at its place, turned 90 degrees about X as SOMA's are), points and one-joint weights."""
    bind = np.stack([np.eye(4) for _ in JOINTS])
    for index, place in enumerate(JOINTS.values()):
        bind[index] = turn(0, 90.0)
        bind[index, :3, 3] = place
    corners = np.array([(x, y, z) for x in (-0.5, 0.5) for y in (-0.5, 0.5) for z in (-0.5, 0.5)])
    points, weights = [], []
    for index, (name, place) in enumerate(JOINTS.items()):
        if name == "Root":
            continue
        points.append(np.asarray(place) + corners * SIZES.get(name, 0.08))
        weights += [np.eye(len(JOINTS))[index]] * len(corners)
    return bind, np.concatenate(points), np.array(weights)


def walker(rate, seconds, speed, yaw, folder):
    """A case of the rig walking `speed` m/s along its front turned `yaw` degrees about the up (from +Z), the head
    bowed 20 degrees throughout; its job.json in `folder`, and {joint: the 4 x 4 carrying its bind points at clip time
    t} as a function of t."""
    bind, points, weights = rig()
    frames = int(round(seconds * rate)) + 1
    along = turn(1, yaw)[:3, :3] @ (0.0, 0.0, speed)

    def carried(joint, time):
        nod = turn(0, 20.0) if joint == "Head" else np.eye(4)
        pivot = np.eye(4)
        pivot[:3, 3] = JOINTS["Head"] if joint == "Head" else (0.0, 0.0, 0.0)
        moved = turn(1, yaw) @ pivot @ nod @ np.linalg.inv(pivot)
        moved[:3, 3] += along * time
        return moved

    world = np.stack([[carried(name, frame / rate) @ bind[list(JOINTS).index(name)] for name in SEGMENTS]
                      for frame in range(frames)])
    folder.mkdir(parents=True)
    np.savez(folder / "targets.npz", world=world, points=points, faces=np.zeros((0, 3), dtype=int), weights=weights)
    (folder / "job.json").write_text(json.dumps({"rate": rate, "people": [{
        "name": "synthetic", "rig": {"names": list(JOINTS), "parents": [-1] + [0] * (len(JOINTS) - 1),
                                     "bind": bind.tolist()},
        "segments": SEGMENTS, "targets": "targets.npz"}]}))
    return carried


@pytest.mark.parametrize("rate, seconds, speed, yaw, sleeves, hair", [
    (30.0, 2.0, 1.0, 0.0, True, True),  # the set's rate, walking along +Z
    (60.0, 1.5, 1.4, 0.0, False, True),  # twice the rate: every other clip frame filmed
    (25.0, 2.0, 0.8, 90.0, True, False),  # a rate below: clip frames between frames; walking along +X
    (30.0, 6.0, 1.2, -135.0, False, False),  # the flat walk's length, turned
])
def test_every_case_is_filmed_whole_on_its_30_hz_frames_from_cameras_its_record_names(tmp_path, rate, seconds, speed,
                                                                                       yaw, sleeves, hair):
    carried = walker(rate, seconds, speed, yaw, tmp_path / "run" / "cases" / "walker" / "squat")
    case = _case.person(tmp_path / "run" / "cases" / "walker" / "squat" / "job.json")
    owner = np.argmax(case["weights"], axis=1)
    points = np.c_[case["points"], np.ones(len(case["points"]))]

    def truth(time):
        return np.stack([(carried(case["names"][joint], time) @ point)[:3] for joint, point in zip(owner, points)])

    clip_frames, clip_times = _case.timeline(case["rate"], len(case["world"]))
    assert np.allclose(np.diff(clip_times), 1.0 / 30.0) and np.allclose(clip_frames, clip_times * rate)
    assert clip_times[-1] <= seconds + 1e-9 and seconds - clip_times[-1] < 1.0 / 30.0
    skins = _case.on_timeline(case, clip_frames)
    assert np.allclose(skins, np.stack([truth(time) for time in clip_times]), atol=1e-9)

    look = {**_case.look_of(_case.seed_of("walker_squat")), "long sleeves": sleeves, "has hair": hair}
    assert _case.look_of(_case.seed_of("walker_squat")) == _case.look_of(_case.seed_of("walker_squat"))
    worn = _case.parts(case, look)
    wearing = {name: {_case.PARTS[part] for part in np.flatnonzero(worn[owner == index].max(axis=0) > 0.5)}
               for index, name in enumerate(case["names"]) if name in SEGMENTS}
    assert wearing["LeftFoot"] == {"shoes"} and wearing["Chest"] == {"top"} and wearing["Hips"] == {"trousers"}
    assert wearing["LeftForeArm"] == {"top" if sleeves else "skin"}
    assert wearing["Head"] == ({"skin", "hair"} if hair else {"skin"})

    camera = _case.intrinsics()
    front = turn(1, yaw)[:3, :3] @ (0.0, 0.0, 1.0)
    assert np.allclose(_case.heading(case), front, atol=1e-9)
    middle = (skins.reshape(-1, 3).min(axis=0) + skins.reshape(-1, 3).max(axis=0)) / 2.0
    for view, filmed in _case.filmed(skins, _case.heading(case), look, camera).items():
        record = json.loads(json.dumps(_case.view_record("walker_squat", view, filmed, camera, clip_frames,
                                                         clip_times, rate)))
        pose = np.array(record["world_from_camera"])
        inside = (skins - pose[:3, 3]) @ pose[:3, :3]
        pixels = inside[..., :2] / inside[..., 2:] * (record["fx"], record["fy"]) + (record["cx"], record["cy"])
        size = np.array([record["width"], record["height"]])
        assert np.all(inside[..., 2] > _case.NEAREST)
        assert np.all(pixels >= _case.MARGIN * size - 1e-6) and np.all(pixels <= (1 - _case.MARGIN) * size + 1e-6)
        assert _case.HEIGHTS[0] <= pose[1, 3] <= _case.HEIGHTS[1] and np.allclose(record["clip times"], clip_times)
        away = (pose[:3, 3] - middle) * (1.0, 0.0, 1.0)
        assert np.isclose(np.degrees(np.arccos(away @ front / np.linalg.norm(away))), _case.VIEWS[view], atol=1e-3)

    out = tmp_path / "out"
    (out / "mean_running").mkdir(parents=True)
    (out / "mean_running" / "done.json").write_text("{}")
    (tmp_path / "run" / "cases.json").write_text(json.dumps({"walker_squat": "cases/walker/squat/job.json",
                                                              "mean_running": "cases/mean/running/job.json"}))
    left = cloud.still_to_make(cloud.laid(tmp_path / "run"), out)
    assert list(left) == ["walker_squat"]
    job = cloud.job("walker_squat", left["walker_squat"], out)
    assert job["inputs"] == [str(left["walker_squat"]), str(left["walker_squat"].parent / "targets.npz")]
    assert job["outputs"] == [str(out / "walker_squat")] and job["script"] == "tools/casevideo/render_case.py"
    per_frame = cloud.FRAME_SECONDS + cloud.SAMPLE_SECONDS * cloud.SAMPLES
    assert job["minutes"] == round(cloud.HEADROOM * (cloud.JOB_MINUTES + (6.0 * 30 + 1) * 3 * per_frame / 60.0), 1)
    assert f"--samples={cloud.SAMPLES}" in json.dumps(job)
