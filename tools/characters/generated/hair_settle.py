"""The photo groom's guides settled from their roots (#223 hair47 settle, 2026-12-05): each guide a chain whose root
and the point after it hold the follicle's way out of the scalp, the rest free under gravity, bending with a lock's
own stiffness (`swing.lock_of`: Robbins' fibre times the fibres a guide stands for), kept off the bare head and neck
and given room by the hair's own volume, so the guides pile up over each other instead of lying in one flat layer.

Solved as a quasi-static XPBD settle (Macklin, Mueller and Chentanez, XPBD: Position-Based Simulation of Compliant
Constrained Dynamics, MIG 2016), vectorised over the guides:
- links: inextensible, root to tip (follow the leader; Mueller et al., Fast Simulation of Inextensible Hair and Fur,
  VRIPHYS 2012);
- bending: each inner point's second difference held to its rest at the compliance l^3 / EI
  (`swing.bending_coefficient`'s energy), the rest straight but over a bob's last TURN_UNDER_M, which curls in toward the neck (a blow-dried bob's
  turned-under ends, radius TURN_UNDER_RADIUS_M);
- the head: every free point SKIN_CLEAR_M or more in front of the nearest sample of the bare head
  (`photo_groom.surface_of`);
- volume: the guides' points splatted on a grid as the room their fibres take at PACKING (the share of the hair's
  volume its fibres fill), and moved down the gradient of what is over full (Petrovic, Henne and Anderson, Volumetric
  Methods for Simulation and Rendering of Hair, Pixar 2005: the hair's pressure).

The photo's end line and fringe line are what the settle is judged on, never a cut: after a settle each guide's length
is mended by how far its tip ends over or under its own target (its line plus its soft, `photo_groom.grown`) and
settled again (LENGTH_ROUNDS), so a lock lands at its own height and the edge stays as ragged as the softs.

    python -m tools.characters.generated.hair_settle <guides.npz> <hair folder> <out guides.npz>

The out file is the guides' file with `guides` settled (and `settled_tips_m`, each tip's miss of its target), its
fringe the fringe's guides alone (`fringe_of`). `photo_groom groom` then clumps the strands per lock (`clumped`) and
cuts only a strand SETTLED_SLACK_M past its line.

Experimental (#223 hair47 settle, 2026-12-05), nothing in the route runs it. On c (some 3 minutes on the processor) the
locks land at their targets (miss p95 2 mm) and part at the ends, but at full size it loses to today's shell groom:
the fringe a ragged flat block standing off the forehead, the sides a flat sheet bulging at the cheeks and flaring at
the ends; front silhouette IoU 0.60 against today's 0.62 (widths at the eyes and mouth 26.1 and 28.8 cm, the photo's
25.4 and 27.8). The volume term is inert on c at PACKING 0.1 and over (the guide widths unchanged to 0.1 mm) and at
0.03 flared the ends 9 cm wider than the photo's: the volume a bob stands with is not yet made by this settle.
"""
import argparse
import json
import pathlib

import numpy as np
import trimesh
from scipy import ndimage
from scipy.spatial import cKDTree

from tools.characters.generated import photo_groom, swing

POINTS = 32  # points along a settled guide, even in arc
CLAMPED = 2  # the root and the point after it hold the follicle's way out
SHORT_M = 0.03  # a guide shorter than this keeps its grown shape (a nape's stub under the end line)
SKIN_CLEAR_M = 0.002  # a guide's point stays this far in front of the bare head
PACKING = 0.15  # the share of the hair's volume its fibres fill (loose, dry hair; on c inert from 0.1, see above)
CELL_M = 0.005  # the volume's grid
HEAD_CELL_M = 0.002  # the bare head's grid
HEAD_PUSH_MOST_M = 0.002
FIELD_MARGIN_M = 0.04  # reaching this far past the grown guides
PRESSURE_STEP = 0.4  # a point moves this share of a cell per unit of over-full gradient a pass
PRESSURE_MOST_M = 0.001  # and never more than this a pass
TURN_UNDER_M = 0.04  # a bob's guide curls in over this last length
TURN_UNDER_RADIUS_M = 0.025
DT = 1.0 / 600.0
SECONDS = 1.0
DAMPING_S = 0.08  # speeds fall by e over this (s): a settle, not a swing
PASSES = 3  # the links' and bending's Gauss-Seidel passes a step
VOLUME_EVERY = 2  # the volume and the head are laid every this many steps
LENGTH_ROUNDS = 2
FRINGE_REACH_M = 0.03  # a fringe guide grown to end further than this under the fringe line hangs to the end line
LENGTH_SHARE = 0.8  # each round mends this share of a tip's miss
LENGTH_MOST_M = 0.03  # a guide's length never more than this off its grown one (a lock caught on an ear never lands)
DOWN = np.array([0.0, -1.0, 0.0])


def arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("guides", help="photo_groom guides' npz")
    parser.add_argument("hair", help="the hair step's folder (groom.npz, kept.glb)")
    parser.add_argument("out")
    parser.add_argument("--packing", type=float, default=PACKING)
    parser.add_argument("--seconds", type=float, default=SECONDS)
    return parser.parse_args()


def even(paths, lengths, points=POINTS):
    """Each path (n x k x 3) resampled to `points` evenly along its first `lengths` metres (run on straight past its
    end where a length is longer)."""
    out = np.zeros((len(paths), points, 3))
    for number, (path, length) in enumerate(zip(paths, lengths)):
        along = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        if length > along[-1]:
            way = path[-1] - path[-2]
            path = np.vstack([path, path[-1] + way / max(np.linalg.norm(way), 1e-9) * (length - along[-1])])
            along = np.r_[along, length]
        wanted = np.linspace(0.0, length, points)
        out[number] = np.stack([np.interp(wanted, along, path[:, axis]) for axis in range(3)], axis=1)
    return out


def arc_lengths(paths):
    """Each path's length."""
    return np.linalg.norm(np.diff(paths, axis=1), axis=2).sum(axis=1)


def turn_rest(chains, link, axis_place, fringe):
    """Each inner point's rest second difference (G x (K-2) x 3): none, but over a bob's last TURN_UNDER_M, where it
    bends in toward the head's upright through `axis_place` at TURN_UNDER_RADIUS_M (the fringe never turns)."""
    ways = chains[:, 2:] - chains[:, :-2]
    ways /= np.maximum(np.linalg.norm(ways, axis=2, keepdims=True), 1e-12)
    inward = axis_place - chains[:, 1:-1]
    inward[..., 1] = 0.0
    inward -= np.sum(inward * ways, axis=2, keepdims=True) * ways
    inward /= np.maximum(np.linalg.norm(inward, axis=2, keepdims=True), 1e-12)
    from_tip = (chains.shape[1] - 1 - np.arange(1, chains.shape[1] - 1))[None, :] * link[:, None]
    turning = (from_tip < TURN_UNDER_M) & ~fringe[:, None]
    return np.where(turning[..., None], inward * (link ** 2 / TURN_UNDER_RADIUS_M)[:, None, None], 0.0)


def linked(points, link):
    """The links held to `link` (G) root to tip, the child moved (follow the leader)."""
    for number in range(CLAMPED - 1, points.shape[1] - 1):
        way = points[:, number + 1] - points[:, number]
        long = np.maximum(np.linalg.norm(way, axis=1, keepdims=True), 1e-12)
        points[:, number + 1] = points[:, number] + way / long * link[:, None]
    return points


def bent(points, rest, inverse_mass, compliance, multipliers):
    """One XPBD pass over the bending constraints, in three colours so a pass moves no point twice at once."""
    count = points.shape[1]
    for colour in range(3):
        before, inner, after = slice(colour, count - 2, 3), slice(1 + colour, count - 1, 3), slice(2 + colour, count, 3)
        weights = inverse_mass[:, before, None], inverse_mass[:, inner, None], inverse_mass[:, after, None]
        off = points[:, after] - 2.0 * points[:, inner] + points[:, before] - rest[:, before]
        total = weights[0] + 4.0 * weights[1] + weights[2] + compliance[:, None, None]
        step = (-off - compliance[:, None, None] * multipliers[:, before]) / np.maximum(total, 1e-30)
        multipliers[:, before] += step
        points[:, before] += weights[0] * step
        points[:, inner] -= 2.0 * weights[1] * step
        points[:, after] += weights[2] * step
    return points


def head_field(surface, low, high):
    """The bare head as a grid of HEAD_CELL_M over [low, high]: each node's height over its nearest head sample along
    that sample's normal, and the normal ((origin, heights, normals 3 x grid))."""
    tree, places, normals = surface
    axes = [np.arange(low[axis], high[axis] + HEAD_CELL_M, HEAD_CELL_M) for axis in range(3)]
    nodes = np.stack(np.meshgrid(*axes, indexing="ij"), axis=-1).reshape(-1, 3)
    _, nearest = tree.query(nodes, workers=-1)
    shape = tuple(len(axis) for axis in axes)
    heights = np.einsum("pi,pi->p", nodes - places[nearest], normals[nearest]).reshape(shape)
    return low, heights, normals[nearest].T.reshape((3,) + shape)


def off_head(points, field):
    """Every point moved toward SKIN_CLEAR_M in front of the bare head (`head_field`, read trilinearly), at most
    HEAD_PUSH_MOST_M a pass: a point deep in an ear's folds reads its nearest sample's normal across them."""
    origin, heights, normals = field
    flat = points.reshape(-1, 3)
    place = ((flat - origin) / HEAD_CELL_M).T
    over = ndimage.map_coordinates(heights, place, order=1, mode="nearest")
    way = np.stack([ndimage.map_coordinates(part, place, order=1, mode="nearest") for part in normals], axis=1)
    way /= np.maximum(np.linalg.norm(way, axis=1, keepdims=True), 1e-12)
    pushed = over < SKIN_CLEAR_M
    flat[pushed] += (np.minimum(SKIN_CLEAR_M - over, HEAD_PUSH_MOST_M)[:, None] * way)[pushed]
    return flat.reshape(points.shape)


def room_taken(points, room, origin, shape):
    """The share of each CELL_M cell the guides' fibres take at their packing: each point's `room` (m^3) splatted
    trilinearly."""
    grid = np.zeros(shape)
    place = (points.reshape(-1, 3) - origin) / CELL_M
    base = np.floor(place).astype(int)
    frac = place - base
    for corner in range(8):
        offset = np.array([(corner >> axis) & 1 for axis in range(3)])
        weight = np.prod(np.where(offset, frac, 1.0 - frac), axis=1)
        cell = np.ravel_multi_index(tuple(np.clip(base + offset, 0, np.array(shape) - 1).T), shape)
        grid += np.bincount(cell, weight * room.ravel(), minlength=grid.size).reshape(shape)
    return grid / CELL_M ** 3


def spread(points, room, origin, shape):
    """Each point moved down the gradient of the grid's over-full share (`room_taken` over one), at most
    PRESSURE_MOST_M."""
    over = np.maximum(room_taken(points, room, origin, shape) - 1.0, 0.0)
    over = ndimage.gaussian_filter(over, 1.0)
    place = ((points.reshape(-1, 3) - origin) / CELL_M).T
    push = -np.stack([ndimage.map_coordinates(np.gradient(over, axis=axis), place, order=1, mode="nearest")
                      for axis in range(3)], axis=1) * PRESSURE_STEP * CELL_M
    long = np.linalg.norm(push, axis=1, keepdims=True)
    push *= np.minimum(1.0, PRESSURE_MOST_M / np.maximum(long, 1e-12))
    return points + push.reshape(points.shape)


def settled(chains, field, axis_place, fringe, packing, seconds):
    """The chains (G x K x 3, the first CLAMPED held) settled under gravity (`hair_settle`'s docstring)."""
    count = len(chains)
    fibres, stiffness, per_metre, _ = swing.lock_of(count)
    link = np.linalg.norm(chains[:, 1] - chains[:, 0], axis=1)
    mass = per_metre * link
    inverse_mass = np.broadcast_to(1.0 / mass[:, None], chains.shape[:2]).copy()
    inverse_mass[:, :CLAMPED] = 0.0
    compliance = 1.0 / (2.0 * swing.bending_coefficient(np.full(count, stiffness), link)) / DT ** 2
    room = fibres * np.pi * swing.HAIR_RADIUS_M ** 2 * link[:, None] * np.ones(chains.shape[1]) / packing
    low, high = chains.reshape(-1, 3).min(axis=0) - 0.06, chains.reshape(-1, 3).max(axis=0) + 0.06
    shape = tuple(np.ceil((high - low) / CELL_M).astype(int) + 1)
    points, speeds = chains.copy(), np.zeros_like(chains)
    held = chains[:, :CLAMPED].copy()
    keep = np.exp(-DT / DAMPING_S)
    for step in range(int(seconds / DT)):
        before = points.copy()
        speeds = speeds * keep + DT * swing.GRAVITY * DOWN
        points[:, CLAMPED:] += DT * speeds[:, CLAMPED:]
        rest = turn_rest(points, link, axis_place, fringe)
        multipliers = np.zeros_like(rest)
        for _ in range(PASSES):
            points = bent(points, rest, inverse_mass, compliance, multipliers)
            points[:, :CLAMPED] = held
            points = linked(points, link)
        speeds = (points - before) / DT
        if step % VOLUME_EVERY == 0:  # placed, never sped: a push taken as speed threw locks off (swing.kept_off)
            points[:, CLAMPED:] = spread(points, room, low, shape)[:, CLAMPED:]
            points = linked(points, link)
            points[:, CLAMPED:] = off_head(points[:, CLAMPED:], field)  # last: the head wins over a link's length
    return points


def fringe_of(record):
    """The guides that are the fringe's: grown in front over the forehead and ending within FRINGE_REACH_M under its
    line (a guide grown in front of the temple down to the bob's end is the side's: in the fringe's group, the strands
    interpolated between it and the short fringe hung over the eyes)."""
    grown_tips = record["guides"][:, -1, 1]
    return record["fringe"].astype(bool) & (grown_tips > float(record["fringe_line"]) - FRINGE_REACH_M)


def targets_of(record, tips, frame):
    """Each guide's tip target height: its line under its tip (the fringe's for `fringe_of`'s, the end line for the
    rest) plus its own soft."""
    lines = {"end_right": float(record["end_right"]), "end_left": float(record["end_left"]),
             "fringe": float(record["fringe_line"])}
    fringe = record["fringe"]
    line = np.where(fringe, photo_groom.fringe_y(tips, lines), photo_groom.end_y(tips, lines, frame))
    return line + record["soft"]


def guides_settled(record, surface, frame, packing=PACKING, seconds=SECONDS, rounds=LENGTH_ROUNDS):
    """The record's guides settled (each SHORT_M or longer), their lengths mended `rounds` times toward their
    targets: (guides as the record's, each settled tip's miss of its target in m)."""
    grown = record["guides"]
    grown_lengths = arc_lengths(grown)
    lengths = grown_lengths.copy()
    free = lengths >= SHORT_M
    fringe = fringe_of(record)
    axis_place = np.array([frame["middle_x"], 0.0, frame["centre"][2]])
    chains = even(grown[free], lengths[free])
    subset = {**record, "fringe": fringe[free], "soft": record["soft"][free]}
    reach = grown.reshape(-1, 3)
    field = head_field(surface, reach.min(axis=0) - FIELD_MARGIN_M, reach.max(axis=0) + FIELD_MARGIN_M)
    for _ in range(rounds):
        chains = settled(chains, field, axis_place, fringe[free], packing, seconds)
        tips = chains[:, -1]
        mended = lengths[free] + LENGTH_SHARE * (tips[:, 1] - targets_of(subset, tips, frame))
        lengths[free] = np.clip(mended, np.maximum(grown_lengths[free] - LENGTH_MOST_M, SHORT_M),
                                grown_lengths[free] + LENGTH_MOST_M)
        chains = even(chains, lengths[free])
    chains = settled(chains, field, axis_place, fringe[free], packing, seconds)
    out = even(grown, lengths, grown.shape[1])
    out[free] = even(chains, arc_lengths(chains), grown.shape[1])
    return out, out[free, -1, 1] - targets_of(subset, out[free, -1], frame)


def main():
    args = arguments()
    record = dict(np.load(args.guides))
    if "soft" not in record:
        raise SystemExit(f"{args.guides}: no guide softs; grow the guides again")
    folder = pathlib.Path(args.hair)
    groom = dict(np.load(folder / "groom.npz"))
    frame = photo_groom.frame_of(groom)
    kept = trimesh.load(str(folder / "kept.glb"), force="mesh", process=False)
    surface = photo_groom.surface_of(groom, np.asarray(kept.vertices, float), np.asarray(kept.faces), frame)
    fringe = fringe_of(record)
    nearest = cKDTree(record["guides"][:, 0]).query(record["roots"], workers=-1)[1]
    guides, miss = guides_settled(record, surface, frame, args.packing, args.seconds)
    record.update(guides=guides, settled_tips_m=miss, fringe=fringe, root_fringe=fringe[nearest])
    np.savez_compressed(args.out, **record)
    print(json.dumps({"guides": len(miss), "tip_miss_m_p50_p95": [round(float(np.median(np.abs(miss))), 4),
                                                                  round(float(np.percentile(np.abs(miss), 95)), 4)],
                      "out": args.out}), flush=True)


if __name__ == "__main__":
    main()
