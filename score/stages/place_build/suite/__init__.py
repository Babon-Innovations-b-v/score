"""Suite 1 (#246, PRD #243): the one template suite every place passes in SCORE before take-in to score_lib, and the
take-in it gates. The owner's 11-30 playtest found dozens of faults in places that had passed SCORE's checks: every
shipped version was checked with no plan and no settle, behind role and mark exemptions and loose limits (#244). The
suite runs every check, always; nothing is skipped, and a check that cannot run is a failure, never a pass.

    suite(folder, neighbours=None, plans=None) -> <folder>/suite.json {"pass", "failures": [{"check", "object", "why"}],
                                                  "ran": [check names], "scene_sha", "place"}
    take_in(folder) -> the place version's address    refused without a passing suite.json of the scene as it is;
                                                      its piece list (pieces/scene.json, rests []) taken in with it

The checks (`ran`, CHECKS):
- `plan`: the place's plan taken in (`plan`); no plan, no pass. Its strays (plan_fit/) are failures.
- `physics`: ready/'s whole check with the settle (ready.check: floating, tips, tilted, penetration within
  ready.PENETRATION, door in an opening and its fit, people's feet and bodies, walkway at the game player's step and
  height, connectors, open to the outside), its finishes (finished/) and shapes (shapes/).
- `settle`: the MuJoCo let-go; a settle that could not run (no physics trial Python) is a failure.
- `doubled door`: two door leaves in one doorway (#244's 19a, two identical doors side by side): leaves facing the
  same way within DOUBLED_TURN, their planes within DOUBLED apart and their edges within DOUBLED of each other.
- `footprint`: a structure or fixed piece standing on its support over less than FOOTPRINT of its foot (the outline of
  the points it is held at against the outline of its lowest points: #244's 17, the lattice hung on the rocket by one
  touching point).
- `drop edge`: the floor a player walks (player_floor: the game's step, height and radius, ready.PLAYER_*) ending in a
  fall of over DROP onto the floor within the game's look past it (its highest surface within LANDING_OVER over the
  walked one: a level or roof over it is no floor beside it) where the player's body stepping out over it meets no
  solid (`stopped`: its swept cells, between its step and its height), as the game's suite 2 sweeps it: a handrail and
  knee rail guard, a kerb or posts wider apart than the body do not (pad@34's tower, 2026-12-01: the cabin's deck over
  every level hid 28 open edges).
- `ridge`: a strip of built floor (ground, structure, shell, connector) standing over the player's step and under
  RIDGE_HIGH across the walked floor, the floor beyond it back within a step (#244's 13: the pad's ridges to jump).
- `outside the plan`: walked floor standing where no one may go (plan_fit.keep_out: past the plan's floor and every
  planned or joined doorway's reach, the boxes place.json `keep_out` gives suite 2): an opening leading where walkers
  must not get (#244's 9 and 14).
- `door through`: every opening door walked through from the ways in (ways_in: each join's, WAY_IN in from its
  doorway, else each view's eye EYE over a floor), as suite 2 walks it: a door no way in reaches, one whose sides stand
  apart and one opening onto no floor that joins no place fail; so does a place with no way in. The floor measures
  above are seeded wider (every door side and planned spot), so no reached floor goes unjudged.
- `plan row`: a laid piece no row of the plan names: its `score:plan_row` (written by the relation step) naming an item
  or row of the plan; until that is written, by its name's words against the plan's rows (plan_fit.named_by), told
  as read by name. The ground, lights, people, scenery, effects and dressings (`score:dress`) are the plan's own.
- `relation`: a laid piece set by hand (`put`, its score:relation "put" or none) rather than placed by a relation
  (relation/, the batch step `place`); the plan's own roles, walls and dressings excepted.
- `held`: a holder not holding what the plan puts on or in it: the place's relations (score/review/holders, from its
  kept plan and scene reading in the home's design, `--plans`) each `top` or `within` its holder row; as many of the
  row's laid pieces (`score:plan_row`) as the relations name must stand in a laid piece of the holder row (`within`:
  its box in the holder's, HELD_REACH loose) or on it (`top`: its middle over the holder's foot, its foot over the
  holder's lowest by more than HELD_REACH). 2099's playtest, 12-01: the flat's bucket, read "under wash stand", stood
  on the floor beside the stand. A place with no scene reading kept (no inventory) has no relations: nothing to hold;
  one with a reading but no kept plan fails.
- `area joins`: a doorway of the plan leading to another place with no join to it recorded fails (`unjoined_openings`:
  the game pairs no door back); a place joined to a neighbour (place.json `joins`) is judged among each joined neighbour, seated
  (`--among`), with area/'s joins check over the kept plans (`--plans`, else {home}/design/plans): a join not judged is
  a failure, so a joined leaf's far side is never left unjudged. Each area fault naming the place is told on the
  place's object it names; one between two neighbours alone is left to their suites.
- `backdrop`: a backdrop object (place.json `backdrop`) standing over BACKDROP_CROSSED cubic metres inside a seated
  neighbour's solid (`--among`; its own backdrop, props and people aside). The game draws a backdrop copy (2099 only
  keeps the player off it: the square's terraces, its backdrop, filled the stairwell and the street's west row, 12-01),
  so a place lays only what its plan names, never a stand-in where its area seats a neighbour. A backdrop judged among
  no neighbour is a failure.
- `library`: complete/library's trace of the scene (SCORE_LIB_ROOT required).
- `usd`: complete/usd's rule set on the scene; its errors fail, its warnings do not.

Kept escape hatches, each re-judged (#246): an outside place's looks judge only its built rooms, and an open frame
(`score:lattice`) or a stair's marked ways (`score:ways`) is no room for a look (a look through a frame's bars is no
fault); the walking faults those marks hid are judged by `drop edge` and `outside the plan`, which honour no mark. A
seat door's seat side is judged by ready's seat check. A bedded piece (fixed, structure) may sink into its support;
`footprint` judges how much of it stands. A joined leaf's far side is judged only by `area joins`.
"""
import gc
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

import numpy as np

from score.stages import place_build
from score.stages.place_build import plan_fit, ready
from score.stages.place_build.ready import reach

SUITE = "suite.json"
PIECES = "pieces"  # the piece list's folder, score-lib take-in's pieces/ (taken in with the version)
SCRIPT = "script.json"  # the version's build script (place_build build), stored with the version at take-in
CHECKS = ("plan", "physics", "settle", "doubled door", "footprint", "drop edge", "ridge", "outside the plan",
          "door through", "plan row", "relation", "held", "area joins", "backdrop", "library", "usd")
DROP = 1.0  # metres of fall past which an edge needs a rail (Bouwbesluit 2012, art. 2.16: a floor more than 1 m over
# what lies beside it is guarded)
LANDING_OVER = 0.9  # metres over the walked floor a surface beside it may lie and still be what a step off lands on;
# one higher (a level over it, a roof) is no floor beside it (2099 SuiteProbes.Beyond casts down from 0.9 m)
RAIL_REACH = 0.7  # metres past the game's map's rim it looks for the floor a fall lands on, and sweeps the player's
# body out to find a guard (2099 SuiteRules.Reach): the rim stands the body's radius in from what stops it
WAY_IN = 0.6  # metres in from a joined doorway its way in stands (2099 PlaceSuite.InsideTheWay; out of it for a
# seat's)
EYE = (1.3, 2.0)  # metres a view's eye stands over its floor to be a way in (2099 PlaceSuite.LowestEye, HighestEye)
RIDGE_HIGH = 1.0  # metres over the walked floor under which a built strip is a ridge to jump, not a wall
RIDGE_WIDE = 1.0  # metres across a ridge at most: the floor beyond it within a step again
FOOTPRINT = 0.5  # of an object's foot it stands on at least (its held points' outline against its lowest points')
INWARD = 0.01  # metres a foot's point is moved in before it is cast down (`inward`)
DOUBLED = 0.15  # metres: two leaves' planes, and their edges, this near stand in one doorway
DOUBLED_TURN = 10.0  # degrees two leaves in one doorway may turn off facing the same way
OWNED = 0.1  # metres down from a fault's spot (5 cm over its floor) its floor's owner is looked for
SHOWN = 6  # spots shown a fault (the rest counted)
PLAN_OWN = ("ground", "light", "character", "scenery", "effect")  # roles that are the plan's floor, light or cast
BUILT_FLOOR = ("ground", "structure", "shell", "connector")  # what a ridge is built of (a crate is in the way, no ridge)
HELD_WORDS = {"within": "in", "hangs": "hung on", "top": "on"}  # how a holder holds, as a failure tells it
HELD_REACH = 0.05  # metres a piece may stand past its holder's box and still be in it, and over its lowest to be on it
BACKDROP_CROSSED = 0.01  # cubic metres a backdrop object may stand inside a seated neighbour's solid (a face laid
# flush on it, counted at a few of area.crossed's points)


def failure(check, name, why):
    return {"check": check, "object": name, "why": why}


def scene_sha(folder):
    """The scene's digest: scene.usda, place.json and plan.json by their bytes, every file under assets/ and layers/
    by its path, size and time, so a re-laid scene is never taken for the one the suite judged."""
    folder = pathlib.Path(folder)
    digest = hashlib.sha256()
    for name in ("scene.usda", "place.json", plan_fit.PLAN):
        path = folder / name
        digest.update(name.encode() + (path.read_bytes() if path.exists() else b"\0missing"))
    for part in ("assets", "layers"):
        for path in sorted((folder / part).rglob("*")) if (folder / part).is_dir() else ():
            if path.is_file():
                stat = path.stat()
                digest.update(f"{path.relative_to(folder)}:{stat.st_size}:{stat.st_mtime_ns}".encode())
    return digest.hexdigest()


# --- the physics check, whole -------------------------------------------------------------------------------------

def physics_failures(folder, neighbours, laid=None):
    """ready.check with the settle (on `laid`, the place's Place seated among `neighbours`, when made already), its
    ready.json read as failures: (failures, the settle's engine)."""
    answer = ready.check(folder, True, neighbours, laid)
    record = json.loads(pathlib.Path(answer["file"]).read_text())
    found = [failure(fault["fault"], name, fault["why"]) for name, faults in record["objects"].items()
             for fault in faults]
    found += [failure(fault["fault"], fault.get("object") or record["place"], fault.get("why") or fault["fault"])
              for fault in record["open"]]
    found += [failure(check, name, fault.get("why") or fault.get("fault") or json.dumps(fault))
              for check in ("finishes", "shapes") for name, faults in record[check].items() for fault in faults]
    found += [failure("plan", fault.get("item") or fault.get("object") or record["place"], fault["why"])
              for fault in record["plan"] or []]
    return found, record["settle"]


def settle_failures(engine):
    """The settle's own failure: one that did not run is no pass."""
    if str(engine).startswith("not run"):
        return [failure("settle", None, f"the MuJoCo settle did not run ({engine})")]
    return []


# --- doors and footprints -----------------------------------------------------------------------------------------

def doubled_doors(laid):
    """Each two door leaves standing in one doorway (DOUBLED, DOUBLED_TURN)."""
    doors = laid.with_role("door")
    frames = {name: ready.frame_of(laid, name) for name in doors}
    found = []
    for index, name in enumerate(doors):
        middle, axes, half = frames[name]
        for other in doors[index + 1:]:
            other_middle, other_axes, other_half = frames[other]
            facing = abs(float(axes[2] @ other_axes[2])) >= np.cos(np.radians(DOUBLED_TURN))
            off = other_middle - middle
            apart = abs(float(off @ axes[2]))
            edges = abs(float(off @ axes[0])) - half[0] - other_half[0]
            level = abs(float(off[1])) < max(half[1], other_half[1])
            if facing and level and apart <= DOUBLED and edges <= DOUBLED:
                found.append(failure("doubled door", other, f"its leaf stands in {name}'s doorway beside it "
                                     f"({max(edges, 0.0) * 100:.0f} cm apart): one leaf a doorway"))
    return found


def held_share(lowest, held):
    """The share of an object's foot (its lowest points, x z) its held points' outline covers: by area, or along its
    longest side when its foot is a line (a rail's posts)."""
    foot = ready.outline_area(lowest)
    if foot > 1e-4:
        return ready.outline_area(held) / foot
    spread = np.ptp(lowest, axis=0)
    axis = int(np.argmax(spread))
    return float(np.ptp(held[:, axis])) / float(spread[axis]) if len(held) and spread[axis] > 0 else 1.0


def inward(points, by=INWARD):
    """The points moved `by` toward their middle on the plan (at most to it), so one on an edge of a foot is cast
    down inside its face, never along a side face that a ray running along misses."""
    toward = points[:, [0, 2]].mean(axis=0) - points[:, [0, 2]]
    length = np.linalg.norm(toward, axis=1)
    moved = points.copy()
    moved[:, [0, 2]] += toward * (np.minimum(by, length) / np.maximum(length, 1e-9))[:, None]
    return moved


def footprint_faults(laid):
    """Each structure or fixed piece held over less than FOOTPRINT of its foot (its rays cast as ready's bedded
    support's are: from its own top, so a sunk footing is held); one held nowhere is ready's `floating`. A neighbour's
    piece lent in (Place.lent) is its own suite's, never cast here."""
    found = []
    for name in [name for name in laid.with_role("structure", "fixed") if name not in laid.lent]:
        mesh = laid.meshes[name]
        lowest = inward(ready.lowest_points(mesh))
        others = [other for other in laid.names if other != name]  # its own faces never cast: its bottom flush on
        gaps, _ = ready.gaps_down(laid, name, lowest, others, float(np.ptp(mesh.bounds[:, 1])))  # its support hides it
        held = gaps <= ready.TOLERANCE
        if not held.any():
            continue
        share = held_share(lowest[:, [0, 2]], lowest[held][:, [0, 2]])
        if share < FOOTPRINT:
            found.append(failure("footprint", name, f"it stands on {share * 100:.0f}% of its foot (at least "
                                 f"{FOOTPRINT * 100:.0f}%): it hangs off what holds it"))
    return found


# --- the player's floor -------------------------------------------------------------------------------------------

def player_floor(laid):
    """The floor the game's player walks, its doors as they stand for the walkers (shut, or opened when marked): the
    grid, every span's cell and height, which spans are clear for the player's height, the steps between spans
    no higher than its step (ready.PLAYER_STEP), and the meshes it was read from."""
    grid, meshes, span_cells, span_heights = ready.floor_spans(laid, ready.doors_standing(laid))
    clear = reach.clear_overhead(grid, meshes, span_cells, span_heights, ready.PLAYER_HEIGHT)
    steps = reach.steps_between(grid, span_cells, span_heights, ready.PLAYER_STEP)
    return grid, span_cells, span_heights, clear, steps, meshes


def grown(mask, steps, within, times):
    """`mask` grown `times` steps over the spans `within`."""
    starts, ends, _ = steps
    for _ in range(times):
        more = mask.copy()
        more[ends[mask[starts] & within[ends]]] = True
        more[starts[mask[ends] & within[starts]]] = True
        mask = more
    return mask


def stood_on(reached, near, steps, heights, times):
    """Each span of `near` (`reached` grown `times` steps) with the floor the player stands on beside it: the lowest
    height of the reached spans it was grown from (its own for a reached span; inf off `near`). A span the body only
    reaches over (a crowd barrier's foot plate a step up off the sidewalk) is never the floor a strip rises from."""
    starts, ends, _ = steps
    base = np.where(reached, heights, np.inf)
    for _ in range(times):
        for here, there in ((starts, ends), (ends, starts)):
            onto = near[there] & ~reached[there] & np.isfinite(base[here])
            np.minimum.at(base, there[onto], base[here[onto]])
    return base


def seeds(laid, plan, joins):
    """Where walkers are sent: ready's walkway targets (door sides, joined doorways, marked ways), the plan's person
    spots and a body's depth in from each planned doorway, as (x, y, z)."""
    spots = list(ready.walkway_targets(laid, joins)[0].values())
    spots += [np.array([spot["at"][0], spot["level"], spot["at"][1]]) for spot in plan.get("standing") or []]
    for doorway in plan.get("doorways") or []:
        inward = np.asarray(doorway["inward"], float)
        spots.append(np.asarray(doorway["middle"], float) + inward / (np.linalg.norm(inward) or 1.0) * 0.6)
    return spots


def walked(laid, floor, plan, joins):
    """The spans the player gets to: (standing, its centre's spans in every piece a seed stands in, eroded by
    ready.PLAYER_RADIUS; near, those and the clear spans its body reaches past them)."""
    grid, span_cells, span_heights, clear, steps, _ = floor
    cells = int(np.ceil(ready.PLAYER_RADIUS / reach.CELL - 0.5))  # 2: reach.room_for_body's own erosion
    standing = reach.room_for_body(len(span_cells), steps, clear)
    pieces = reach.components(len(span_cells), steps, standing)
    hit = set()
    for spot in seeds(laid, plan, joins):
        hit.update(pieces[ready.spans_near(grid, span_cells, span_heights, standing, spot)].tolist())
    if not hit and standing.any():
        hit = {int(np.bincount(pieces[standing]).argmax())}
    reached = standing & np.isin(pieces, sorted(hit))
    return reached, grown(reached, steps, clear, cells)


def cell_lookup(grid, span_cells):
    """(first, count): each cell's first span's index and how many spans it holds."""
    total = grid.shape[0] * grid.shape[1]
    first = np.searchsorted(span_cells, np.arange(total), side="left")
    return first, np.searchsorted(span_cells, np.arange(total), side="right") - first


def neighbour_cells(grid, span_cells, picked, step_x, step_z, times=1):
    """Each picked span's cell `times` cells along (step_x, step_z), -1 past the grid."""
    columns, rows = np.unravel_index(span_cells[picked], grid.shape)
    columns, rows = columns + step_x * times, rows + step_z * times
    inside = (columns >= 0) & (columns < grid.shape[0]) & (rows >= 0) & (rows < grid.shape[1])
    cells = np.full(len(picked), -1)
    cells[inside] = np.ravel_multi_index((columns[inside], rows[inside]), grid.shape)
    return cells


WAYS4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def drop_edges(floor, near):
    """Spots of the walked floor (`near`, each its span's middle) beside a fall: a cell within the game's look past its
    rim (RAIL_REACH less the player's radius: the map's rim stands a body's radius in from what stops it) whose floor a
    step off lands on (its highest surface within LANDING_OVER over the walked one: a level or roof over it is no floor
    beside it) lies over DROP under it, where the player's body stepping out over it meets no guard (`stopped`).
    (spots (x, y, z), each fall in metres; inf over nothing.) A deck over a stair's column never hides a fall under it
    (pad@34's tower, 2026-12-01: its cabin's deck over every level read as the floor beside each open edge, so suite 1
    passed 28 edges the game's suite 2 fell from)."""
    grid, span_cells, span_heights, _, _, meshes = floor
    picked = np.flatnonzero(near)
    middles = grid.middles()
    out = int(np.ceil((RAIL_REACH - ready.PLAYER_RADIUS) / reach.CELL))
    spots, falls = [], []
    for step_x, step_z in WAYS4:
        fall = np.zeros(len(picked))
        for times in range(1, out + 1):
            cells = neighbour_cells(grid, span_cells, picked, step_x, step_z, times)
            known = cells >= 0
            fall[known] = np.maximum(fall[known], span_heights[picked[known]] - landing(
                span_cells, span_heights, cells[known], span_heights[picked[known]] + LANDING_OVER))
        over = fall > DROP
        here, fall = picked[over], fall[over]
        bare = ~stopped(grid, meshes, body_cells(grid, span_cells, here, step_x, step_z, out), span_heights[here])
        edge = middles[span_cells[here[bare]]]  # the walked span's own middle, on what it stands on
        spots.append(np.column_stack([edge[:, 0], span_heights[here[bare]], edge[:, 1]]))
        falls.append(fall[bare])
    return np.concatenate(spots), np.concatenate(falls)


def body_cells(grid, span_cells, picked, step_x, step_z, out):
    """The cells the player's body sweeps stepping out over each picked span's edge along (step_x, step_z): `out` cells
    out and its radius (ready.PLAYER_RADIUS) to either side; a row a span, -1 past the grid."""
    columns, rows = np.unravel_index(span_cells[picked], grid.shape)
    side = int(round(ready.PLAYER_RADIUS / reach.CELL))
    found = []
    for times in range(1, out + 1):
        for aside in range(-side, side + 1):
            column, row = columns + step_x * times + abs(step_z) * aside, rows + step_z * times + abs(step_x) * aside
            inside = (column >= 0) & (column < grid.shape[0]) & (row >= 0) & (row < grid.shape[1])
            cells = np.full(len(picked), -1)
            cells[inside] = np.ravel_multi_index((column[inside], row[inside]), grid.shape)
            found.append(cells)
    return np.column_stack(found) if found else np.zeros((len(picked), 0), dtype=int)


def landing(span_cells, span_heights, cells, under):
    """Each cell's highest span at or under its height in `under` (-inf for none)."""
    bottom = float(min(span_heights.min(initial=0.0), under.min(initial=0.0))) - 10.0
    stride = float(max(span_heights.max(initial=0.0), under.max(initial=0.0))) - bottom + 10.0
    keys = span_cells * stride + (span_heights - bottom)
    found = np.searchsorted(keys, cells * stride + (under - bottom), side="right") - 1
    ok = (found >= 0) & (span_cells[np.maximum(found, 0)] == cells)
    return np.where(ok, span_heights[np.maximum(found, 0)], -np.inf)


def stopped(grid, meshes, swept, heights):
    """Whether a solid stands in the player's body's way out over each edge: in any of its swept cells (`swept`, a row
    an edge, -1 past the grid) between its step (ready.PLAYER_STEP: what it steps over is no guard) and its height
    (ready.PLAYER_HEIGHT) over its walked floor (`heights`), so a handrail and knee rail of thin tubes guard while a
    kerb, or posts further apart than the body is wide, do not (the game's suite 2 sweeps the same body, 2099
    SuiteProbes.Railed). The meshes' points are read a mesh at a time, only those over the edges' box."""
    count = len(heights)
    found = np.zeros(count, dtype=bool)
    if not count or not swept.size:
        return found
    edge = np.repeat(np.arange(count), swept.shape[1])
    cells, floors = swept.reshape(-1), np.repeat(heights, swept.shape[1])
    kept = cells >= 0
    edge, cells, floors = edge[kept], cells[kept], floors[kept]
    if not len(cells):
        return found
    low, high = ready.PLAYER_STEP, ready.PLAYER_HEIGHT
    bottom = float(floors.min()) - 10.0
    stride = float(floors.max()) - bottom + 10.0
    keys = cells * stride + (floors - bottom)
    order = np.argsort(keys, kind="stable")
    edge, keys = edge[order], keys[order]
    xs, zs = grid.middles()[cells, 0], grid.middles()[cells, 1]
    within = (xs.min() - reach.CELL, zs.min() - reach.CELL, xs.max() + reach.CELL, zs.max() + reach.CELL)
    marks = np.zeros(len(keys) + 1, dtype=np.int64)
    for mesh in meshes:
        box = mesh.bounds
        if box[1][0] < within[0] or box[0][0] > within[2] or box[1][2] < within[1] or box[0][2] > within[3] \
                or box[1][1] < floors.min() + low or box[0][1] > floors.max() + high:
            continue
        for points, _ in reach.surface_chunks(mesh, within=within):
            which, touched = grid.cells_touched(points)
            ys = points[which, 1] - bottom
            first = np.searchsorted(keys, touched * stride + ys - high, side="left")
            last = np.searchsorted(keys, touched * stride + ys - low, side="right")
            met = last > first
            np.add.at(marks, first[met], 1)
            np.add.at(marks, last[met], -1)
    found[edge[np.cumsum(marks)[:-1] > 0]] = True
    return found


def clear_within(span_cells, span_heights, clear, cells, heights):
    """Whether each cell holds a clear span within a step (ready.PLAYER_STEP) of its height."""
    kept = np.flatnonzero(clear)
    bottom = float(span_heights.min(initial=0.0)) - 10.0
    stride = float(span_heights.max(initial=0.0)) - bottom + 10.0
    keys = span_cells[kept] * stride + (span_heights[kept] - bottom)
    low = np.searchsorted(keys, cells * stride + (heights - ready.PLAYER_STEP - bottom), side="left")
    high = np.searchsorted(keys, cells * stride + (heights + ready.PLAYER_STEP - bottom), side="right")
    return (high > low) & (cells >= 0)


def ridges(floor, walked_spans, base):
    """Spots where a strip over a step (ready.PLAYER_STEP) and under RIDGE_HIGH over the floor the player stands on
    (`base`, stood_on) stands across the walked floor, the floor within a step again past it within RIDGE_WIDE: (spots
    on the strip's top (x, y, z), its heights over that floor). 2099's square, 12-01: its crowd barriers, 1.1 m over
    the sidewalk, read 0.9 m ridges from their own foot plates a step up."""
    grid, span_cells, span_heights, clear, _, _ = floor
    first, count = cell_lookup(grid, span_cells)
    middles = grid.middles()
    widest = int(round(RIDGE_WIDE / reach.CELL))
    spots, heights = [], []
    for step_x, step_z in WAYS4:
        alive = np.flatnonzero(walked_spans)
        ridge_tops = None
        for times in range(1, widest + 2):
            cells = neighbour_cells(grid, span_cells, alive, step_x, step_z, times)
            floor_again = clear_within(span_cells, span_heights, clear, cells, span_heights[alive])
            if times > 1:
                ended = floor_again
                spots.append(ridge_tops[ended])
                heights.append(ridge_tops[ended][:, 1] - base[alive[ended]])
                alive, ridge_tops = alive[~ended], ridge_tops[~ended]
                cells, floor_again = cells[~ended], floor_again[~ended]
            top = np.where((cells >= 0) & (count[np.maximum(cells, 0)] > 0),
                           span_heights[np.maximum(first[np.maximum(cells, 0)] + count[np.maximum(cells, 0)] - 1, 0)],
                           -np.inf)
            raised = (cells >= 0) & ~floor_again & (top - span_heights[alive] > ready.PLAYER_STEP) \
                & (top - base[alive] <= RIDGE_HIGH)
            if times == 1:
                ridge_tops = np.column_stack([middles[np.maximum(cells, 0), 0], top, middles[np.maximum(cells, 0), 1]])
            alive, ridge_tops = alive[raised], ridge_tops[raised]
            if not len(alive):
                break
    return (np.concatenate(spots) if spots else np.zeros((0, 3)),
            np.concatenate(heights) if heights else np.zeros(0))


def outside_plan(floor, reached, plan, joins):
    """Spots of the walked floor where no one may go (plan_fit.keep_out, the same boxes the game's suite 2 reads): past
    the plan's floor and every planned and joined doorway's reach; (x, y, z)."""
    grid, span_cells, span_heights, _, _, _ = floor
    middles = grid.middles()[span_cells[reached]]
    spots = np.column_stack([middles[:, 0], span_heights[reached], middles[:, 1]])
    return spots[plan_fit.kept_out(spots, plan_fit.keep_out(plan, joins))]


def owners(laid, spots):
    """The object whose surface each spot stands on (the first straight under it within OWNED, looked for at the
    spot and half a cell and reach.TOUCH round it: a surface within TOUCH of a cell's edge counts in both cells,
    reach.Grid.cells_touched), or None."""
    named = [None] * len(spots)
    half = reach.CELL / 2 + reach.TOUCH
    for off_x, off_z in ((0.0, 0.0),) + tuple((way_x * half, way_z * half) for way_x, way_z in WAYS4):
        left = [index for index, owner in enumerate(named) if owner is None]
        if not left:
            break
        found = ready.nearest_owners(laid, np.asarray(spots)[left] + [off_x, 0.05, off_z],
                                     np.tile([0.0, -1.0, 0.0], (len(left), 1)), OWNED)
        for index, owner in zip(left, found):
            named[index] = owner
    return named


def told_by_owner(check, spots, measures, named, said, kept=None):
    """The spots of one check as failures, one an owner: how many spots, the worst measure and a few of them."""
    by_owner = {}
    for spot, measure, owner in zip(spots, measures, named):
        if kept is not None and not kept(owner):
            continue
        by_owner.setdefault(owner, []).append((float(measure), [round(float(value), 2) for value in spot]))
    found = []
    for owner, items in sorted(by_owner.items(), key=lambda item: str(item[0])):
        worst = max(measure for measure, _ in items)
        shown = [spot for _, spot in items[:SHOWN]]
        found.append(failure(check, owner, f"{said(worst)} at {len(items)} spots, e.g. {shown}"))
    return found


def floor_failures(laid, plan, joins, lent, record):
    """The player's floor judged: drop edges, ridges and floor outside the plan, each told by the object it stands on
    (a neighbour's own, `lent`, left to its own suite), and every opening door walked through from the ways in (the
    place's record, place.json: its `joins`, else its `views`)."""
    floor = player_floor(laid)
    found = door_through_failures(laid, floor, record, lent)
    reached, near = walked(laid, floor, plan, joins)
    base = stood_on(reached, near, floor[4], floor[2], int(np.ceil(ready.PLAYER_RADIUS / reach.CELL - 0.5)))
    own = lambda owner: owner is not None and owner not in lent  # noqa: E731
    spots, falls = drop_edges(floor, near)
    found += told_by_owner("drop edge", spots, falls, owners(laid, spots),
                          lambda worst: f"a fall of {'over' if np.isinf(worst) else ''} "
                                        f"{DROP if np.isinf(worst) else worst:.1f} m with no rail or wall",
                          lambda owner: owner not in lent)
    spots, rises = ridges(floor, near, base)
    named = owners(laid, spots)
    found += told_by_owner("ridge", spots, rises, named,
                           lambda worst: f"a ridge {worst:.2f} m high across the floor (the player steps "
                                         f"{ready.PLAYER_STEP} m)",
                           lambda owner: own(owner) and laid.roles[owner] in BUILT_FLOOR)
    if plan.get("floor") is None:
        return found + [failure("outside the plan", None, "the plan has no floor to judge the walked floor by")]
    spots = outside_plan(floor, reached, plan, joins)
    found += told_by_owner("outside the plan", spots, np.zeros(len(spots)), owners(laid, spots),
                           lambda worst: "walked floor outside the plan's floor and doorways", own)
    return found


def ways_in(floor, record):
    """Where the game's suite 2 starts its walker (2099 PlaceSuite.WaysIn): each join WAY_IN in from its doorway's
    middle along its `inward` at its sill (out of it, on the neighbour's floor, for a join into a `seat`), else each
    view whose eye stands EYE over a floor, on that floor: [(x, y, z)]."""
    ways = []
    for joined in (record.get("joins") or {}).values():
        inward = np.asarray(joined["inward"], float)
        spot = np.asarray(joined["middle"], float) + inward / (np.linalg.norm(inward) or 1.0) * WAY_IN \
            * (-1.0 if joined.get("seat") else 1.0)
        spot[1] = float(joined.get("sill", joined["middle"][1]))
        ways.append(spot)
    if ways:
        return ways
    grid, span_cells, span_heights = floor[:3]
    for view in (record.get("views") or {}).values():
        eye = np.asarray(view["eye"], float)
        which, cells = grid.cells_touched(eye[None, :])
        if not len(cells):
            continue
        level = float(landing(span_cells, span_heights, cells[:1], eye[1:2])[0])
        if EYE[0] <= eye[1] - level <= EYE[1]:
            ways.append(np.array([eye[0], level, eye[2]]))
    return ways


def door_through_failures(laid, floor, record, lent):
    """Every opening door (ready.OPENS) of the place's own walked through from the ways in (ways_in), as the game's
    suite 2 walks it (2099 PlaceSuite.DoorsThrough): a side of it on the player's floor reached from a way in, its two
    sides on one floor, or its far side a join's. A door no way in reaches, one whose sides stand apart and one opening
    onto no floor are failures (pad@34, 2026-12-01: its tower's base door, seeded as a walkers' target, read as
    reached though no way from the crew arm led to it); so is a place with no way in, or a way in on no floor."""
    grid, span_cells, span_heights, clear, steps, _ = floor
    standing = reach.room_for_body(len(span_cells), steps, clear)
    pieces = reach.components(len(span_cells), steps, standing)
    def on(spot):
        return set(pieces[ready.spans_near(grid, span_cells, span_heights, standing, spot)].tolist())
    ways = ways_in(floor, record)
    found = [] if ways else [failure("door through", record.get("place"), "place.json names no join and no view a "
                                     "player stands at: no way in to walk from")]
    reachable = set()
    for spot in ways:
        hit = on(spot)
        if not hit:
            found.append(failure("door through", record.get("place"),
                                 f"the way in at {np.round(spot, 2).tolist()} stands on no floor the player walks"))
        reachable |= hit
    joined = {str(item.get("from", "")).replace("the door leaf ", "") for item in (record.get("joins") or {}).values()}
    for name in laid.with_role("door"):
        if name in lent or not ready.opens(laid, name):
            continue
        onto_seat = (ready.seat_side(laid, name) or (None,))[0]
        sides = [(spot, on(spot)) for side, (spot, _) in ready.door_sides(laid, name).items() if side != onto_seat]
        floored = [(spot, hit) for spot, hit in sides if hit]
        if not any(hit & reachable for _, hit in floored):
            found.append(failure("door through", name, "no way in reaches either side of it"))
        elif len(floored) == 2 and not floored[0][1] & floored[1][1]:
            found.append(failure("door through", name, "open, it still leads nowhere the player can walk: its two "
                                 f"sides, {[np.round(spot, 2).tolist() for spot, _ in floored]}, are apart"))
        elif len(floored) < len(sides) and name not in joined:
            bare = next(spot for spot, hit in sides if not hit)
            found.append(failure("door through", name, f"it opens onto no floor at {np.round(bare, 2).tolist()} and "
                                 "joins no other place"))
    return found


# --- the plan's rows ----------------------------------------------------------------------------------------------

def plan_names(plan):
    """Every item name and inventory row the plan names."""
    return {item["name"] for item in plan.get("items") or []} | {
        row for item in plan.get("items") or [] for row in item.get("rows") or []}


def plan_row_failures(stage, place, plan, backdrop):
    """Each laid piece no row of the plan names (its `score:plan_row`, else its name's words: plan_fit.named_by)."""
    names = plan_names(plan)
    found = []
    for each in plan_fit.laid_objects(stage, place, ready.role_of, backdrop):
        if each["role"] in PLAN_OWN or each["dress"]:
            continue
        row = each["row"]
        if row is not None:
            if row not in names:
                found.append(failure("plan row", each["name"], f"its plan row {row} is none of the plan's"))
            continue
        if each["role"] in ("structure", "shell", "connector") and plan.get("walls"):
            continue  # the plan's walls (no row ids yet: by role)
        if each["role"] == "door" and (plan.get("doors") or plan.get("doorways")):
            continue  # the plan's doors
        if not any(plan_fit.named_by(item, each) for item in plan.get("items") or []):
            found.append(failure("plan row", each["name"], "no row of the plan names it (read by name: no "
                                 "score:plan_row written yet)"))
    return found


def plan_relations(place, plans):
    """The relations of `place`'s kept plan and scene reading (score/review/holders) in the home's design (`plans`, its
    kept plans' folder; the reading in its sibling inventory/): [] when no reading is kept, None when a reading is kept
    but no plan."""
    from score.review import holders
    plans = pathlib.Path(plans) if plans else None
    if plans is None or not (plans.parent / "inventory" / f"{place}.json").is_file():
        return []
    plan_path = plans / f"{place}.json"
    if not plan_path.is_file():
        return None
    text = plan_path.read_text()
    inventory = json.loads((plans.parent / "inventory" / f"{place}.json").read_text())
    return holders.relations(json.loads(text), inventory, holders.plan_sha(text))["relations"]


def holds(piece, holder, how):
    """Whether the laid `holder` ({low, high}) holds `piece`: `within`, its box in the holder's (HELD_REACH loose);
    `hangs` (within, hung: a cloth on its rack's pole), its middle over the holder's foot and its top at the holder's
    height; `top`, its middle over the holder's foot and its foot over the holder's lowest by more than HELD_REACH."""
    if how == "within":
        return bool(np.all(piece["low"] >= holder["low"] - HELD_REACH) and np.all(piece["high"] <= holder["high"]
                                                                                   + HELD_REACH))
    middle = (piece["low"] + piece["high"]) / 2.0
    over = all(holder["low"][axis] - HELD_REACH <= middle[axis] <= holder["high"][axis] + HELD_REACH for axis in (0, 2))
    if how == "hangs":
        return over and holder["low"][1] - HELD_REACH <= piece["high"][1] <= holder["high"][1] + HELD_REACH
    return over and float(piece["low"][1]) > float(holder["low"][1]) + HELD_REACH


def held_failures(stage, place, relations, backdrop):
    """Each holder row holding fewer of a row's laid pieces than the plan's relations put on or in it (holds): one
    failure a piece short, told on a piece of the row it does not hold (or the row, none laid)."""
    if relations is None:
        return [failure("held", place, "its scene reading is kept but no plan: nothing says what holds what")]
    laid = plan_fit.laid_objects(stage, place, ready.role_of, backdrop)
    rows = {}
    for relation in relations:
        rows.setdefault(relation["row"], set()).add(relation["item"])
        if relation.get("holder row"):
            rows.setdefault(relation["holder row"], set()).add(relation.get("holder"))
    of_row = {row: [each for each in laid if each["row"] == row or each["row"] in names] for row, names in rows.items()}
    wanted = {}
    for relation in relations:
        if relation.get("how") in ("top", "within") and relation.get("holder row"):
            key = (relation["row"], relation["holder row"], "hangs" if relation.get("hangs") else relation["how"])
            wanted[key] = wanted.get(key, []) + [relation]
    found = []
    for (row, holder_row, how), named in wanted.items():
        held = [piece for piece in of_row[row] if any(holds(piece, holder, how) for holder in of_row[holder_row]
                                                      if holder is not piece)]
        loose = [piece["name"] for piece in of_row[row] if piece not in held] or [row]
        for number in range(len(named) - len(held)):
            words = named[number].get("why") or f"{how} {holder_row}"
            found.append(failure("held", loose[min(number, len(loose) - 1)], f"its plan puts {named[number]['item']} "
                                 f"{HELD_WORDS[how]} {holder_row} ({words}), but only {len(held)} of {len(named)} laid "
                                 f"{row} stand {HELD_WORDS[how]} one"))
    return found


# --- the area, library and USD checks ------------------------------------------------------------------------------

def area_failures(folder, record, neighbours, plans):
    """A joined place's joins judged among its neighbours (area.area over the kept plans); a join not judged fails."""
    joins = record.get("joins") or {}
    if not joins:
        return []
    unjudged = unjudged_joins(record.get("place"), joins, neighbours or {})
    if unjudged:
        return unjudged
    seat = record.get("seat") or {}
    if not seat.get("area"):
        return [failure("area joins", None, "not seated in its area (area --seat)")]
    plans = plans or default_plans()
    if plans is None or not pathlib.Path(plans).is_dir():
        return [failure("area joins", None, f"no kept plans to judge the joins by ({plans}): give --plans")]
    from score.stages.place_build import area
    place = record["place"]
    judged = area.area(plans, seat["area"], {place: str(folder), **neighbours},
                       pathlib.Path(folder) / "suite-area.json")
    return area_told(place, judged["faults"])


def unjudged_joins(place, joins, neighbours):
    """An `area joins` failure for each place joined to `place` (its `joins`) or, through them, to a neighbour it is
    judged among (`neighbours`, {place: folder}, each one's place.json `joins`), that is not among them: a neighbour
    seated without the place it joins stands where its area seats it alone, and every seat taken from it with it
    (2099's flat@51/@52, 2026-11-30: seated and judged among a stairwell seated without its street, so the game's
    stairwell, seated by its street door, stood 7.6 m off the flat's front door, turned)."""
    found, seen, waiting = [], {place}, [(place, joins)]
    while waiting:
        joined_from, its_joins = waiting.pop(0)
        for to in sorted({joined.get("to") for joined in (its_joins or {}).values()} - seen):
            seen.add(to)
            if to not in neighbours:
                found.append(failure("area joins", None, f"{joined_from} is joined to {to}, not judged among it: "
                                     f"give --among {to}=<folder> (each place its neighbours join seats them)"))
                continue
            waiting.append((to, place_build.record_of(neighbours[to]).get("joins")))
    return found


def unjoined_openings(plan, joins):
    """Each doorway of the plan leading to another place (`to`) past the joins recorded to that place (place.json
    `joins`, one each), as an `area joins` failure on the doorway: a door the plan leads to a neighbour with no join
    is paired with no door back in the game (2099's street@25: its stairwell opening joined to nothing, so the game
    walked it from its views, the stairwell's door left unpaired), and the area's check judges only the joins
    recorded. A doorway leading to `sealed` or `outside` (the plan's words for a door no place lies past,
    scene_record/plan.LEADS: a neighbour's flat behind its gate, a balcony) has no place to join, so it is none of
    these (2099's stairwell, 2026-12-01: its first and second floors' neighbours' doors; the flat's balcony doors)."""
    from score.stages.scene_record.plan import LEADS
    joined = {}
    for spot in (joins or {}).values():
        joined[spot.get("to")] = joined.get(spot.get("to"), 0) + 1
    found = []
    for doorway in plan.get("doorways") or []:
        to = doorway.get("to")
        if not to or to in LEADS:
            continue
        if joined.get(to, 0) > 0:
            joined[to] -= 1
            continue
        found.append(failure("area joins", doorway.get("name"), f"the plan's doorway leads to {to}, but no join to "
                             f"{to} is recorded: `join <folder> {doorway.get('name')} {to}` in its script"))
    return found


def area_told(place, faults):
    """The area's faults (area.area's sentences) that name `place`, each a failure on the place's object it names
    (`<place>'s <object>`), else on none; a fault between two neighbours alone is left to their own suites."""
    named = re.compile(rf"(?<![\w.-]){re.escape(place)}(?![\w-])")
    owned = re.compile(rf"(?<![\w.-]){re.escape(place)}'s ([\w.-]+)")
    told = []
    for fault in faults:
        if not named.search(fault):
            continue
        found = owned.search(fault)
        told.append(failure("area joins", found.group(1) if found else None, fault))
    return told


def default_plans():
    """The kept plans' folder ({home}/design/plans), None when the home is not known."""
    from score.store import PROPS_HOME
    return pathlib.Path(PROPS_HOME) / "design/plans" if PROPS_HOME else None


def seated_pieces(prim, seat):
    """An object's closed pieces (its solid, ready.solid_of) put by `seat` (a 4 x 4 column matrix) into the area; []
    when it draws nothing."""
    mesh = ready.solid_of(prim)
    if mesh is None or not len(mesh.faces):
        return []
    mesh.apply_transform(seat)
    return [piece for piece in mesh.split(only_watertight=False) if abs(piece.volume) > 1e-6]


def backdrop_failures(folder, record, neighbours):
    """Each backdrop object of the place standing over BACKDROP_CROSSED cubic metres inside a solid of a neighbour
    (`neighbours`, {place: folder}), both seated in their area (area.crossed); a backdrop with no neighbour to judge
    it among is a failure."""
    names = sorted(record.get("backdrop") or [])
    if not names:
        return []
    if not neighbours:
        return [failure("backdrop", None, f"its backdrop ({len(names)} objects and lights) is drawn in the game, judged "
                        "among no neighbour: give --among <place>=<folder> for each its area seats round it")]
    from pxr import Usd, UsdGeom
    from score.stages.place_build import area
    own, _ = ready.seat_of(folder)
    stage, place = place_build.opened(folder)
    pieces = {name: seated_pieces(stage.GetPrimAtPath(f"/{place}/Objects/{name}"), own) for name in names
              if stage.GetPrimAtPath(f"/{place}/Objects/{name}")}
    spans = {name: (np.min([piece.bounds[0] for piece in found], axis=0),
                    np.max([piece.bounds[1] for piece in found], axis=0)) for name, found in pieces.items() if found}
    found = []
    for neighbour, other in sorted(neighbours.items()):
        seat, _ = ready.seat_of(other)
        source, source_place = place_build.opened(other)
        left_out = set(place_build.record_of(other).get("backdrop") or [])
        boxes = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default", "render"])
        for prim in source.GetPrimAtPath(f"/{source_place}/Objects").GetChildren():
            if prim.GetName() in left_out or ready.role_of(prim) in ready.LENT + ready.UNSOLID:
                continue
            box = boxes.ComputeWorldBound(prim).ComputeAlignedRange()
            if box.IsEmpty():
                continue
            corners = np.array([[x, y, z] for x in (box.GetMin()[0], box.GetMax()[0])
                                for y in (box.GetMin()[1], box.GetMax()[1]) for z in (box.GetMin()[2], box.GetMax()[2])])
            put = corners @ seat[:3, :3].T + seat[:3, 3]
            low, high = put.min(axis=0), put.max(axis=0)
            met = [name for name, (near, far) in spans.items() if np.all(near < high) and np.all(low < far)]
            if not met:
                continue
            theirs = seated_pieces(prim, seat)
            for name in met:
                volume = area.crossed(pieces[name], theirs)
                if volume > BACKDROP_CROSSED:
                    found.append(failure("backdrop", name, f"drawn in the game, it stands {volume:.2f} m3 inside "
                                         f"{neighbour}'s {prim.GetName()}, seated: a place lays only what its plan "
                                         "names, never a stand-in where its area seats a neighbour"))
    return found


def library_failures(folder):
    """complete/library's trace of the scene: each finding a failure; no library configured is one."""
    from score.stages.complete.library import __main__ as library_check
    from score.stages.complete.library import entries, exceptions
    shelf = entries.from_environment()
    if shelf is None:
        return [failure("library", None, "SCORE_LIB_ROOT is not set: nothing to trace the scene to")]
    written = library_check.scene_judged(pathlib.Path(folder), shelf, exceptions.read(),
                                         pathlib.Path(folder) / "suite-library")
    if written["answer"] == "pass":
        return []
    return [failure("library", item.get("name") or item.get("prim"), item.get("sentence") or item.get("rule"))
            for item in written["findings"]] or [failure("library", None, written["reason"])]


def usd_failures(folder):
    """complete/usd's rule set on the scene: each error group a failure."""
    from score.stages.complete.usd import judged
    found = judged.issues(judged.opened(place_build.scene_path(folder)))
    return [failure("usd", group["prim"], group["sentence"]) for group in judged.grouped(found)
            if group["severity"] == "error"]


def hand_laid_failures(stage, place, backdrop):
    """Each laid piece set by hand, not placed by a relation (the owner's decision, PRD #243: pieces placed by
    relations from the plan, never raw coordinates): its `score:relation` "put" or none. The plan's own roles
    (PLAN_OWN), its walls (structure, shell, connector) and dressings are laid by their own steps."""
    found = []
    for each in plan_fit.laid_objects(stage, place, ready.role_of, backdrop):
        if each["role"] in PLAN_OWN + ("structure", "shell", "connector") or each["dress"]:
            continue
        relation = ready.text_of(stage.GetPrimAtPath(f"/{place}/Objects/{each['name']}"), "score:relation")
        if relation in (None, "put"):
            found.append(failure("relation", each["name"], "set by hand at raw coordinates, not placed by a relation "
                                 "(the batch step `place`)"))
    return found


# --- the suite and the take-in ------------------------------------------------------------------------------------

def suite(folder, neighbours=None, plans=None):
    """Every check of CHECKS on the place at `folder` (among `neighbours`, {place: folder}, seated), written to
    <folder>/suite.json; that record."""
    folder = pathlib.Path(folder)
    sha = scene_sha(folder)
    record = place_build.record_of(folder)
    plan = plan_fit.plan_of(folder)
    found = [] if plan is not None else [failure("plan", None, "no plan taken in (`plan <folder> <plan.json>`)")]
    stage, place = place_build.opened(folder)
    lent = set()
    if neighbours:
        stage, place, lent = ready.seated_among(folder, neighbours)
    ready.told("opened")
    laid = ready.Place(stage, place, lent)  # one Place for the physics check and the player's floor (2099's stairwell
    # among the flat, square and street, 2026-11-30: 97 million faces, made twice and held into the area's check)
    physics, engine = physics_failures(folder, neighbours, laid)
    found += physics + settle_failures(engine)
    laid.forget(whole=True)  # each step's caches let go before the next (2099's square, 2026-12-01: its player's
    found += [item for item in doubled_doors(laid) + footprint_faults(laid) if item["object"] not in lent]
    laid.forget(whole=True)  # floor refused at 17.7 GB of 18, 2.2 GB grown past the settle)
    if plan is not None:
        found += floor_failures(laid, plan, ready.unseated_joins(record.get("joins"), neighbours), lent, record)
    del laid, stage
    gc.collect()  # the Place's meshes (trimesh holds them in cycles) let go before the area's check seats them again
    own_stage, own_place = place_build.opened(folder)
    if plan is not None:
        found += plan_row_failures(own_stage, own_place, plan, set(record.get("backdrop") or []))
    else:
        found += [failure(check, None, "no plan: nothing to judge it by")
                  for check in ("drop edge", "ridge", "outside the plan", "door through", "plan row")]
    found += hand_laid_failures(own_stage, own_place, set(record.get("backdrop") or []))
    found += held_failures(own_stage, own_place, plan_relations(record.get("place") or own_place,
                                                                plans or default_plans()),
                           set(record.get("backdrop") or []))
    if plan is not None:
        found += unjoined_openings(plan, record.get("joins"))
    found += area_failures(folder, record, neighbours, plans) + backdrop_failures(folder, record, neighbours)
    found += library_failures(folder) + usd_failures(folder)
    written = {"place": record.get("place"), "pass": not found, "failures": found, "ran": list(CHECKS),
               "scene_sha": sha, "among": sorted(neighbours or {})}
    if scene_sha(folder) != sha:
        raise place_build.Refused("the scene changed while the suite ran: run it again")
    (folder / SUITE).write_text(json.dumps(written, indent=1))
    return written


def take_in_refused(folder):
    """Why the place at `folder` may not be taken in: no build script, no suite.json, a failing one, or one older
    than the scene as it is now; None when it may."""
    folder = pathlib.Path(folder)
    path = folder / SUITE
    if not (folder / SCRIPT).is_file():
        return f"no {SCRIPT}: a version is built from its script and kept with it (place_build build)"
    if not path.is_file():
        return f"no {SUITE}: run `suite {folder}` first"
    record = json.loads(path.read_text())
    if not record.get("pass"):
        return f"its suite failed ({len(record.get('failures') or [])} failures): fix the script and build again"
    if record.get("scene_sha") != scene_sha(folder):
        return "its suite judged another scene: the scene changed since, run the suite again"
    return None


def take_in(folder):
    """The place at `folder` taken into score_lib as its next place version (score-lib take-in --place, its
    script.json, suite.json and piece list with it), refused without a passing suite of the scene as it is or
    without a piece list every copy of which rests; its address."""
    why = take_in_refused(folder)
    if why:
        raise place_build.Refused(why)
    pieces_written(folder)
    return saved_in_library(folder)


def pieces_written(folder):
    """The piece list (pieces.py, score.scene version 2: what 2099 loads) written to <folder>/pieces from the scene the
    suite passed, its `rests` read from the suite's own ready.json; Refused when it fails its check, or when its
    `rests` is not [] (a copy floating or tipping, or no check of this scene to tell). The package's summary."""
    from score.stages.place_build import pieces
    out = pathlib.Path(folder) / PIECES
    written = pieces.packaged(folder, out)
    rests = json.loads((out / "scene.json").read_text())["rests"]
    if rests != []:
        raise place_build.Refused(f"the piece list's rests are {rests}, not []: no ready.json of this scene (run the "
                                  "suite again)" if rests is None else f"the piece list's copies do not rest: {rests}")
    return written


def saved_in_library(folder):
    """The place at `folder` taken into the configured library under its take-in lock; its address."""
    from score.stages.place_build import maker
    sys.path.insert(0, str(ready.REPO / "tools/library"))
    import fcntl
    import library_files
    values = library_files.settings()
    root = values.get("SCORE_LIB_ROOT")
    if not root:
        raise place_build.Refused("no library is configured (SCORE_LIB_ROOT)")
    with open(maker.lock_file(root), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)  # one take-in at a time a library checkout (one commit, one push each)
        return taken_in(values, root, pathlib.Path(folder).resolve())


def taken_in(values, root, folder):
    """score-lib take-in --place --save under the caller's lock: the new version, or the version an unchanged place
    already is; refused when nothing reached the library's main."""
    import pixal_takes
    from score.stages.place_build import maker
    maker.brought_forward(root)
    commit = subprocess.run(["git", "-C", str(ready.REPO), "rev-parse", "HEAD"], capture_output=True,
                            text=True).stdout.strip()
    report = folder / "take-in-report.json"
    report.unlink(missing_ok=True)
    done = pixal_takes.library_command(values, "take-in", "--place", str(folder), "--commit", commit, "--world",
                                       os.environ.get("SCORE_WORLD", "world1"), "--without-package", "--report",
                                       str(report), "--save")
    if not report.is_file():
        raise place_build.Refused(f"score-lib take-in exited {done.returncode}: {(done.stderr or done.stdout)[-600:]}")
    answer = json.loads(report.read_text())
    if answer.get("refused"):
        raise place_build.Refused(f"score-lib refused the place: {answer['refused']}")
    written = answer.get("new version") or answer.get("new") or []
    if not written:
        if answer.get("unchanged"):
            return answer["unchanged"][0]
        raise place_build.Refused(f"score-lib wrote nothing: {answer}")
    if not (answer.get("saved") or {}).get("pushed"):
        raise place_build.Refused(f"score-lib wrote {written[0]} but did not push it: {answer.get('saved')}")
    return written[0]
