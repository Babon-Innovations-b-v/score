"""A rough room's invariant: views turned round one eye, fused by their recorded turns alone, give back the room's
walls in metres once one known size scales them, whatever metric scale the depth model gave the set and whatever
scale it gave one generated view on its own; a check measured after that reads its own size.

The fixture is a drum room drawn exactly (no model): a vertical cylinder round an axis beside the eye, floor and
ceiling flat, seen by the capsule's set of turns (a level ring, 45-degree rows up and down, a floor view) at a 98-degree
lens, 64 x 36 pixels a view. Cases are rows: the set as drawn, the set measured 1.3 times too big, and the set with one
side view 1.6 times too big on its own.

Breaks, each applied once and seen red (2026-12-03):
- __init__.py basis: `right = [np.cos(psi), 0.0, -np.sin(psi)]` made `right = [np.cos(psi), 0.0, np.sin(psi)]` (the
  views fused mirrored: the walls no longer meet)
- __init__.py aligned: `gain = (float(np.median(...` made `gain = 1.0` (a generated view's own scale left in: the
  third row's wall pushed out)
- __init__.py rough_room: `scale = scale_of(views, known)` made `scale = 1.0` (the known size not applied)
"""
import numpy as np
import pytest

from score.stages.rough_model import room

RADIUS, AXIS, FLOOR, CEILING = 1.1, (-0.1, -0.15), -0.95, 0.62  # metres, the eye at the origin
TURNS = {"front": (0, -17.2), "behind": (180, 0), "right": (90, 0), "left": (-90, 0), "up_f": (0, 45),
         "up_rb": (120, 45), "up_lb": (-120, 45), "down_r": (90, -45), "down_l": (-90, -45), "down_b": (180, -45),
         "floor": (0, -90)}
FOV, SIZE = 98.0, (64, 36)


def turned(yaw, pitch):
    """The fixture's own room-from-camera turn, apart from room.basis: OpenCV's y flipped up, pitched up about x, then
    yawed from ahead (+z) toward the right (+x) about y."""
    psi, theta = np.radians(yaw), np.radians(pitch)
    pitched = np.array([[1, 0, 0], [0, np.cos(theta), np.sin(theta)], [0, -np.sin(theta), np.cos(theta)]])
    yawed = np.array([[np.cos(psi), 0, np.sin(psi)], [0, 1, 0], [-np.sin(psi), 0, np.cos(psi)]])
    return yawed @ pitched @ np.diag([1.0, -1.0, 1.0])


def drawn(yaw, pitch, gain):
    """The drum's points as a view at (yaw, pitch) sees them, in its OpenCV frame, times `gain`."""
    width, height = SIZE
    focal = width / 2 / np.tan(np.radians(FOV) / 2)
    u, v = np.meshgrid(np.arange(width) + 0.5, np.arange(height) + 0.5)
    rays = np.stack([(u - width / 2) / focal, (v - height / 2) / focal, np.ones_like(u)], -1)
    across = rays @ turned(yaw, pitch).T
    flat = across[..., [0, 2]]
    centre = np.array(AXIS)
    a, b = (flat ** 2).sum(-1), -2 * (flat @ centre)
    c = centre @ centre - RADIUS ** 2
    wall = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
    with np.errstate(divide="ignore", invalid="ignore"):
        lid = np.where(across[..., 1] < 0, FLOOR / across[..., 1], CEILING / across[..., 1])
    return rays * np.minimum(wall, np.where(lid > 0, lid, np.inf))[..., None] * gain


def view_set(gain, odd):
    return [{"name": name, "yaw": yaw, "pitch": pitch, "fov": FOV,
             "points": drawn(yaw, pitch, gain * (1.6 if name == odd else 1.0)), "mask": np.ones(SIZE[::-1], bool)}
            for name, (yaw, pitch) in TURNS.items()]


def truth(name, box):
    """The true metres-apart of two box middles is read off the drawn set at gain 1."""
    return room.measure(view_set(1.0, None)[list(TURNS).index(name)], box)


@pytest.mark.parametrize("gain, odd", [(1.0, None), (1.3, None), (1.0, "left")])
def test_a_rough_room_is_fused_by_its_turns_and_sized_by_one_known_size(gain, odd):
    ends = (("front", (0.30, 0.34, 0.45, 0.55)), ("front", (0.66, 0.70, 0.45, 0.55)))
    hatch = (("behind", (0.30, 0.34, 0.45, 0.55)), ("behind", (0.66, 0.70, 0.45, 0.55)))
    known = {"between": ends, "metres": float(np.linalg.norm(truth(*ends[0]) - truth(*ends[1])))}
    check = {"name": "hatch", "between": hatch,
             "metres": float(np.linalg.norm(truth(*hatch[0]) - truth(*hatch[1])))}
    record = room.rough_room(view_set(gain, odd), known, [check], held=("behind",))
    shell, walls = record["shell"], record["shell"]["walls"]
    assert record["scale"] == pytest.approx(1 / gain, rel=0.02)
    assert record["checks"][0]["ratio"] == pytest.approx(1.0, abs=0.03)
    assert walls["floor"] == pytest.approx(FLOOR, abs=0.05) and walls["ceiling"] == pytest.approx(CEILING, abs=0.05)
    assert shell["wide"] == pytest.approx(2 * np.sqrt(RADIUS ** 2 - AXIS[1] ** 2), abs=0.08)
    assert shell["deep"] == pytest.approx(2 * np.sqrt(RADIUS ** 2 - AXIS[0] ** 2), abs=0.08)
    assert shell["ellipsoid"]["axes"][0] == pytest.approx(2 * RADIUS, rel=0.15)
    assert record["disagreement"]["after"] < 0.02
