"""Invariant: a piece placed by relation (the batch step `place`) lands where its relation says, from the target's laid
geometry or the plan, carrying `score:relation` and `score:plan_row`; a relation it cannot meet is refused by name and
leaves nothing laid; `on` is a batch step and a hand `put` is marked `put`.

Each row is one batch on a small scene of boxes (no Blender, no real library). The break that turns a row red:
- on: relation.on_pose's placed_on left out -> the cup hangs at the slab's middle, not on its top
- on off its top: the holders.inside check left out -> a cup set beside the slab is laid
- in: in_pose's level 0 replaced by the top (-1) -> the cup stands on the bin's rim, not its bottom
- against: ready.mounted left out -> the lamp stays START_OFF off the wall
- against by a heading: relation.side_way reading only holders.FACES' letters -> a side given as the heading 270
  (west, as a porthole on the capsule's round wall names its way) is refused
- against facing: relation.facing left out -> the lamp's front (+z) is not turned away from the wall (-x way)
- hung: hung_pose's underside read as the target's top -> the lamp's top stands 0.2 m over the ceiling's underside
- floor: floor_pose ignoring the plan item's box -> the crate stands at the scene's middle, not the item's
- floor off its item: the box check left out -> a spot outside the plan item is laid
- doorway: doorway_pose's sill lift left out -> the leaf hangs at its laid start, not on the sill
- doorway too wide: the width check left out -> a 1.5 m leaf is laid in a 0.9 m doorway
- along: plan_fit.runs / the count's spread left out -> the copies stand at one spot
- collides: clear_of_others left out -> a cup laid inside the post on the slab is kept
- on as a batch step: "on" left out of STEPS -> the batch refuses the step
- put marked: put's score:relation left out -> a hand-laid piece reads as placed by relation
- a plan row target: object_named's score:plan_row lookup left out -> a cup on "table_row" is refused
- against over a ledge: ready.mounted's wall face found at the laid start's height (the ledge's top) and not the side's
  way, or ready.floor_under reading the piece's own top as its floor (a bulkhead lamp is a structure) -> the lamp
  over the ledge is refused or hangs off its height (the stairwell's lamps over its flights, 2026-11-30)
- against by its spot: relation.against_pose sliding a piece set at a spot with no side named along the guessed
  side's way (the wall's west, toward the plan's middle) instead of to the nearest face -> the lamp east of the wall
  is refused ("lies in no straight line"; the pad's streaks round its silo, 2026-11-30)
- against over a flush underside: ready.floor_under casting the faces looking down too -> the screen's foot, laid
  flush on the plinth's top and kept by the caster in its place (as embree keeps one of two faces met at one spot),
  hides the plinth, and the lamp hangs its height over the ground, 1 m low (2099's square, 12-01: its red flags over
  the platform wall's foot read the coast 3.4 m down and were refused, one in three)
- on, rooted: ready.placed_on resting a rooted piece on its lowest point (rooted_depth left out) -> the palm stands on
  its root's tip, its trunk's foot 5 cm over the slab (2099's square, 12-01: its big palms on 18% of their foot)
- against over a band: ready.floor_under reading a band mounted on the wall (support wall:<wall>, a cornice) as the
  floor -> the lamp hangs its height over the band's top, not the ground's (the square's shop sign, 2026-11-30)
- a pipe between its ends: place_build.pipe's `ends` unread (no score:relation written) -> the cord from the slab to
  the wall reads as set by hand; place_build.between_ends left out -> the cord ending 0.3 m short of the slab is laid
- hung under a slope: relation.hung_pose setting the piece's top at the target's lowest underside over its whole
  width -> the hook lamp's knob hangs short of a sloping ceiling (the square's lanterns along a string, 2026-11-30)
- against a leaning wall: ready.floor_under taking any face under the piece (not only one that looks up) -> the
  lamp started at its panel's middle reads the hull leaning in over it as its floor and is lifted into the hull (#250:
  the capsule's fire extinguisher under its hull)
- against from its own origin: relation.level_with left out -> the lamp whose origin stands 2 m under it starts
  over the shelf (put at the wall's middle by its origin), reads the shelf's top as its floor and hangs 0.5 m over
  it, not over the ground (the capsule's porthole read its hull's hole sill, 2026-11-30)
- against under an overhang: ready.floor_under taking a face that looks down (its normal's height read unsigned) ->
  the lamp started inside the overhang reads its underside as its floor and is lifted into it (#243: the street's
  shutters started inside bld_l1_bays)
- against over a tile seam: ready.floor_under reading only straight under the piece's middle -> the lamp started 2 mm
  onto a tile's chamfer (no face there looks up) reads the ground's 0 under the 0.2 m tiles and hangs 0.3 m up, not
  0.5 m (#243: the street's shutters read the road under their pavement)
- on a ground called floor: relation.on_pose's lift over the target's top left out -> the cup starts at the 1 m
  slab's middle, and its target's name read as `floor` (any ground under it) it rests on the slab's underside, inside
  it (the capsule's console on its cabin floor sank 12 cm to the joists, 2026-11-30)
- on what moved: ready.Kept not told of the stage's changes (its ObjectsChanged listener left out, or a change under
  an object not letting that object go) -> the batch's kept solid of the box still stands where it was put, 2 m up,
  so the cup placed on it after `on` moved it down onto the slab is laid at 2.2 m, not 1.2 m (a kept Place, 2026-11-30)
- on what was let go (ready.KEPT_ROOM one byte): Kept.kept not letting the least lately read mesh go past KEPT_ROOM ->
  it holds more than one mesh at once (the street's build past 20 GB, 2026-11-30); Kept.mesh not making a let-go mesh
  again from the stage -> the box, let go when the post was read, has no shape and the cup on it is refused
- on past the plan's reach: ready.Place's walkers' reach taken from the plan's floor when a piece is laid (its
  `laying` left out of placed_on) -> the cup set on a slab 40 m past the plan's floor reads as scenery, no object with
  a shape, and is refused (2099's street, 2026-11-30: its far flags on the square's backdrop)
- blocks against: place_build.touching left out of blocks -> the label set on the wall reads as set by hand (no
  score:relation); its gap check left out -> the label 5 cm off the wall is laid (blocks off their wall)
- a door wall against: relation.place not recording a model's doorways again where it ends -> the door wall's
  doorway stays recorded where `put` started it, 0.5 m off the wall (the pad's arm end, 2026-11-30: its doorway 5 m
  into the arm, where a joined capsule would seat)
- against through an opening: ready.past_middle left out of ready.mounted -> the lamp set against the hollow's east
  side at its hole slides through the hole and is laid on the hollow's far (west) inside wall (2099's pad, 2026-12-01:
  the rocket's crew hatch through the capsule's cavity onto the rocket's far inside wall)
- against inside a room: ready.past_middle refusing a piece that starts inside the wall's cut -> the lamp set inside
  the hollow against its east inner wall, under the hole, is refused (2099's stairwell, 2026-12-01: its lamp in the
  shaft against the stair core's left wall)
- a pipe against its wall: place_build.touching left out of pipe -> the riser run up the wall reads as set by hand (no
  score:relation); its gap check left out -> the riser 10 cm off the wall is laid (a pipe off its wall; the pad's
  cable tray 6 cm off the tower's frame, suite 1 2026-11-30)
"""
import json

import numpy as np
import pytest
from PIL import Image
from pxr import Gf, Usd, UsdGeom

from score.stages import place_build
from score.stages.place_build import ready

SIZES = {"ground": (10.0, 0.1, 10.0), "slab": (2.0, 1.0, 2.0), "cup": (0.2, 0.2, 0.2), "wall": (0.2, 3.0, 4.0),
         "lamp": (0.3, 0.3, 0.3), "ceiling": (2.0, 0.2, 2.0), "leaf": (0.9, 2.0, 0.05), "wide_leaf": (1.5, 2.0, 0.05),
         "post": (0.4, 1.0, 0.4), "bulkhead_lamp": (0.3, 0.3, 0.3),
         "band_frame": (2.0, 0.2, 2.0)}
# A bin: a 2 x 1 x 2 m box open at its top, its bottom 0.05 m thick (each [x0, y0, z0, x1, y1, z1] of its frame).
BIN = [[-1, 0, -1, 1, 0.05, 1], [-1, 0, -1, -0.95, 1, 1], [0.95, 0, -1, 1, 1, 1], [-1, 0, -1, 1, 1, -0.95],
       [-1, 0, 0.95, 1, 1, 1]]
# A lamp hung by a knob: a 0.6 x 0.4 x 0.6 m body with a 0.1 m knob on its top's middle (a lantern and its hook).
HOOK_LAMP = [[-0.3, 0, -0.3, 0.3, 0.4, 0.3], [-0.05, 0.4, -0.05, 0.05, 0.5, 0.05]]
# A wall 3 m tall with a ledge 0.6 m out from its west face at 1.4 to 1.6 m (a landing slab against a stair core's wall).
# A palm: a trunk 0.6 m across whose foot stands 5 cm up on a root 0.2 m across (a root flare's tip).
PALM = [[-0.3, 0.05, -0.3, 0.3, 2.0, 0.3], [-0.1, 0, -0.1, 0.1, 0.05, 0.1]]
# A lamp whose origin stands 2 m under it (a code-built model kept in its kit step's frame).
RAISED_LAMP = [[-0.15, 2.0, -0.15, 0.15, 2.3, 0.15]]
LEDGE_WALL = [[-0.1, 0, -0.5, 0.1, 3, 0.5], [-0.7, 1.4, -0.5, -0.1, 1.6, 0.5]]
# A hollow 2 x 3 x 2 m with 0.1 m walls, a 0.6 x 0.6 m hole through its east wall 1.2 to 1.8 m up (a hull's cut).
HOLLOW = [[-1, 0, -1, -0.9, 3, 1], [-1, 0, -1, 1, 3, -0.9], [-1, 0, 0.9, 1, 3, 1], [0.9, 0, -1, 1, 1.2, 1],
          [0.9, 1.8, -1, 1, 3, 1], [0.9, 1.2, -1, 1, 1.8, -0.3], [0.9, 1.2, 0.3, 1, 1.8, 1]]


def boxes_usda(boxes, doorways=None):
    """A kit piece of solid boxes standing on its origin: each [x0, y0, z0, x1, y1, z1]; `doorways` stated on it as
    a code-built model states them (place_build.DOORWAYS)."""
    piece = Usd.Stage.CreateInMemory()
    UsdGeom.SetStageUpAxis(piece, UsdGeom.Tokens.y)
    piece.SetDefaultPrim(UsdGeom.Xform.Define(piece, "/piece").GetPrim())
    if doorways:
        piece.GetDefaultPrim().CreateAttribute(place_build.DOORWAYS, place_build.Sdf.ValueTypeNames.String).Set(
            json.dumps(doorways))
    for number, box in enumerate(boxes):
        low, high = np.array(box[:3], dtype=float), np.array(box[3:], dtype=float)
        cube = UsdGeom.Cube.Define(piece, f"/piece/geo{number}")
        cube.AddTranslateOp().Set(Gf.Vec3d(*((low + high) / 2.0)))
        cube.AddScaleOp().Set(Gf.Vec3f(*((high - low) / 2.0)))
    return piece.GetRootLayer().ExportToString()


def library(root, files):
    """Kit entries of boxes: SIZES' each centred on its foot, and the open bin."""
    pieces = {name: boxes_usda([[-wide / 2, 0, -deep / 2, wide / 2, tall, deep / 2]])
              for name, (wide, tall, deep) in SIZES.items()}
    pieces["bin"] = boxes_usda(BIN)
    pieces["ledge_wall"] = boxes_usda(LEDGE_WALL)
    pieces["hollow"] = boxes_usda(HOLLOW)
    pieces["hook_lamp"] = boxes_usda(HOOK_LAMP)
    pieces["raised_lamp"] = boxes_usda(RAISED_LAMP)
    pieces["palm"] = boxes_usda(PALM)
    pieces["end_panel"] = boxes_usda([[-0.05, 0, -0.8, 0.05, 2.4, 0.8]], {"door": {  # a wall holding a doorway
        "middle": [0.0, 0.0, 0.0], "inward": [1.0, 0.0, 0.0], "wide": 0.9, "sill": 0.0, "head": 2.0}})
    for entry_id, text in pieces.items():
        folder = root / "entries" / "kit" / entry_id / "1"
        folder.mkdir(parents=True)
        folder.joinpath("entry.json").write_text(json.dumps({
            "schema": "score-lib-entry/1", "address": f"kit/{entry_id}@1", "kind": "kit", "id": entry_id,
            "version": 1, "files": {"piece.usda": {"role": "usd"}, "piece.json": {"role": "record"}},
            "provenance": {}}))
        target = files / f"kit/{entry_id}@1"
        target.mkdir(parents=True)
        (target / "piece.usda").write_text(text)
        (target / "piece.json").write_text("{}")
    folder = root / "entries" / "surface" / "rope" / "1"  # a pipe run's look
    folder.mkdir(parents=True)
    folder.joinpath("entry.json").write_text(json.dumps({
        "schema": "score-lib-entry/1", "address": "surface/rope@1", "kind": "surface", "id": "rope", "version": 1,
        "files": {"surface.json": {"role": "record"}}, "provenance": {}}))
    (files / "surface/rope@1").mkdir(parents=True)
    (files / "surface/rope@1" / "surface.json").write_text(json.dumps({"settings": {"roughness": 0.7}}))


def scene(tmp_path, monkeypatch):
    """A place of a ground, a slab (its plan row table_row), a wall at x 3, a ceiling 3 m up over (-3, -3), a bin at
    (-3, 3), a recorded doorway at (0, 4) and a plan with the item crate_spot (row crate)."""
    root, files, folder = tmp_path / "lib", tmp_path / "files", tmp_path / "place"
    library(root, files)
    monkeypatch.setenv("SCORE_LIB_ROOT", str(root))
    monkeypatch.setenv("SCORE_LIB_FILES", str(files))
    Image.new("RGB", (8, 4)).save(tmp_path / "concept.png")
    place_build.start(folder, "yard", tmp_path / "concept.png")
    answers = place_build.batch(folder, [
        {"step": "put", "name": "ground", "address": "kit/ground", "at": [0, -0.1, 0], "ground": True},
        {"step": "put", "name": "slab", "address": "kit/slab", "at": [0, 0, 0]},
        {"step": "put", "name": "wall", "address": "kit/wall", "at": [3.1, 0, 0]},
        {"step": "put", "name": "ceiling", "address": "kit/ceiling", "at": [-3, 3, -3]},
        {"step": "put", "name": "bin", "address": "kit/bin", "at": [-3, 0, 3]}])
    assert not [answer for answer in answers if "refused" in answer], answers
    stage = Usd.Stage.Open(str(folder / "scene.usda"))
    stage.GetPrimAtPath("/yard/Objects/slab").CreateAttribute("score:plan_row", place_build.Sdf.ValueTypeNames.String) \
        .Set("table_row")
    stage.GetRootLayer().Save()
    record = place_build.record_of(folder)
    record["doorways"] = {"door1": {"middle": [0.0, 0.0, 4.0], "inward": [0.0, 0.0, -1.0], "wide": 0.9, "sill": 0.0,
                                    "head": 2.1}}
    place_build.write_record(folder, record)
    (folder / "plan.json").write_text(json.dumps({"floor": [[-5, -5], [5, 5]], "items": [
        {"name": "crate_spot", "box": [2.0, -3.0, 2.6, -2.4], "facing": "E", "kind": "item", "rows": ["crate"]}]}))
    return folder


def laid(folder, name):
    """The laid object's world box (low, high), its relation and plan row; None when it is not laid."""
    stage = Usd.Stage.Open(str(folder / "scene.usda"))
    prim = stage.GetPrimAtPath(f"/yard/Objects/{name}")
    if not prim:
        return None
    box = UsdGeom.BBoxCache(Usd.TimeCode.Default(), [UsdGeom.Tokens.default_]).ComputeWorldBound(prim) \
        .ComputeAlignedRange()
    attribute = {key: prim.GetAttribute(key).Get() if prim.HasAttribute(key) else None
                 for key in ("score:relation", "score:plan_row", "score:role")}
    return np.array(box.GetMin()), np.array(box.GetMax()), attribute


def place(name, address, relation, target, **options):
    return {"step": "place", "name": name, "address": f"kit/{address}", "relation": relation, "target": target,
            **options}


def near(value, wanted, within=0.03):
    return abs(float(value) - wanted) <= within


def on_top(folder, answers):
    low, high, marks = laid(folder, "cup")
    return near(low[1], 1.0) and near((low[0] + high[0]) / 2, 0.0) and marks["score:relation"] == "on slab"


def on_ground_floor(folder, answers):
    low, high, marks = laid(folder, "cup")
    return near(low[1], 1.0) and near((low[0] + high[0]) / 2, 3.0) and marks["score:relation"] == "on floor"


def on_far_slab(folder, answers):
    low, high, marks = laid(folder, "cup")
    return near(low[1], 1.0) and near((low[0] + high[0]) / 2, 40.0) and marks["score:relation"] == "on far_slab"


def on_row(folder, answers):
    low, _, marks = laid(folder, "cup")
    return near(low[1], 1.0) and marks["score:relation"] == "on table_row"


def in_bin(folder, answers):
    low, high, marks = laid(folder, "cup")
    return near(low[1], 0.05) and near((low[0] + high[0]) / 2, -3.0) and marks["score:relation"] == "in bin"


def against_wall(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(high[0], 3.0) and near((low[1] + high[1]) / 2, 1.5) and marks["score:role"] == "mount"


def rooted_in_slab(folder, answers):
    low, high, marks = laid(folder, "palm")
    return near(low[1], 0.95, 0.005) and marks["score:relation"] == "on slab" and marks["score:role"] is None


def over_the_plinth(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(high[0], 3.0) and near(low[1], 1.5) and marks["score:relation"] == "against backing"


def over_the_ledge(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(high[0], 3.0) and near(low[1], 2.2) and marks["score:relation"] == "against ledge_wall"


def east_of_wall(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(low[0], 3.2) and near((low[2] + high[2]) / 2, 0.0) and marks["score:relation"] == "against wall"


def over_the_band(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(high[0], 3.0) and near(low[1], 0.5) and marks["score:relation"] == "against wall"


def hung_by_its_hook(folder, answers):
    low, high, marks = laid(folder, "lamp")
    touch = 3.0 - 0.05 * np.tan(np.radians(20.0))  # the slope's underside over the knob's low edge (pivot x -3, y 3)
    return near(high[1], touch, 0.005) and near((low[0] + high[0]) / 2, -3.0) \
        and marks["score:relation"] == "hung slope"


def by_the_leaning_hull(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(low[1], 0.3) and near(high[0], 3.0) and marks["score:relation"] == "against panel_wall"


def label_against(folder, answers):
    marks = laid(folder, "label")[2]
    return marks["score:relation"] == "against wall" and marks["score:role"] == "mount"


def under_the_shelf(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(low[1], 0.5) and near(high[0], 3.0) and marks["score:relation"] == "against wall"


def under_the_overhang(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(low[1], 0.3) and near(high[0], 3.0) and marks["score:relation"] == "against bay_wall"


def over_the_tiles(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(low[1], 0.5) and near(high[0], 3.0) and marks["score:relation"] == "against seam_wall"


def turned_from_wall(folder, answers):
    stage = Usd.Stage.Open(str(folder / "scene.usda"))
    turn = place_build.pose_of(stage.GetPrimAtPath("/yard/Objects/lamp"))[1]
    return near(turn[1] % 360.0, 270.0, 0.5)  # its +z front turned to -x, away from the wall


def hung_under(folder, answers):
    low, high, marks = laid(folder, "lamp")
    return near(high[1], 3.0) and near((low[2] + high[2]) / 2, -3.0) and marks["score:relation"] == "hung ceiling"


def on_floor(folder, answers):
    low, high, marks = laid(folder, "crate")
    return near(low[1], 0.0) and near((low[0] + high[0]) / 2, 2.3) and near((low[2] + high[2]) / 2, -2.7) \
        and marks["score:plan_row"] == "crate"


def in_doorway(folder, answers):
    low, high, marks = laid(folder, "door")
    return near(low[1], 0.0) and near((low[2] + high[2]) / 2, 4.0) and near(high[0] - low[0], 0.9)


def along_slab(folder, answers):
    spots = sorted(round(float((laid(folder, f"cups_{number}")[0][0] + laid(folder, f"cups_{number}")[1][0]) / 2), 2)
                   for number in range(3))
    return spots == [-0.9, 0.0, 0.9] and all(near(laid(folder, f"cups_{number}")[0][1], 1.0) for number in range(3))


def on_step(folder, answers):
    low, _, _ = laid(folder, "box")
    return "refused" not in answers[-1] and near(low[1], 1.0)


def on_moved(folder, answers):
    low, high, marks = laid(folder, "cup")
    return "refused" not in answers[-1] and near(low[1], 1.2) and near((low[0] + high[0]) / 2, 0.5) \
        and marks["score:relation"] == "on box"


def on_let_go(folder, answers):
    low, high, _ = laid(folder, "cup")
    return "refused" not in answers[-1] and near(low[1], 1.2) and near((low[0] + high[0]) / 2, 0.5) \
        and max(KEPT_HELD) == 1


def put_marked(folder, answers):
    return laid(folder, "slab")[2]["score:relation"] == "put"


def cord(start, ends):
    """A sagging cord from `start` to the wall's west face at (3.0, 0.5, 0), its ends named."""
    return {"step": "pipe", "name": "cord", "spec": {"profile": "cord", "radius": 0.005, "sag": 0.1,
                                                     "path": [start, [2.995, 0.5, 0.0]]},
            "role": "mount", "support": "wall:wall", "looks": {"cable": {"address": "surface/rope", "colour": "#5f6066"}}, "ends": ends}


def doorway_where_it_stands(folder, answers):
    low, high, marks = laid(folder, "arm_end")
    door = place_build.record_of(folder)["doorways"]["arm_end_door"]
    return near(high[0], 3.0) and near(door["middle"][0], (low[0] + high[0]) / 2) and door["of"] == "arm_end"


def riser(x):
    """A straight pipe run up the wall's west face (x = 3.0), its centreline at `x`, 5 cm round."""
    return {"step": "pipe", "name": "riser", "spec": {"profile": "round", "radius": 0.05,
                                                      "path": [[x, 0.2, 0.0], [x, 1.0, 0.0]]},
            "role": "mount", "support": "wall:wall", "looks": {"pipe": {"address": "surface/rope", "colour": "#5f6066"}},
            "against": "wall"}


def inside_the_hollow(folder, answers):
    found = laid(folder, "lamp")
    return found is not None and near(found[1][0], 0.9) and near(found[0][1], 0.3) \
        and found[2]["score:relation"] == "against hollow"


def riser_against(folder, answers):
    marks = laid(folder, "riser")[2]
    return marks["score:relation"] == "against wall" and marks["score:role"] == "mount"


def between_slab_and_wall(folder, answers):
    low, high, marks = laid(folder, "cord")
    return near(low[0], 1.0) and near(high[0], 3.0) and marks["score:relation"] == "between slab wall"


def refused(name, words):
    def told(folder, answers):
        return laid(folder, name) is None and words in answers[-1].get("refused", "")
    return told


CASES = {
    "on": ([place("cup", "cup", "on", "slab")], on_top),
    "on off its top": ([place("cup", "cup", "on", "slab", spot=[1.05, 0.0])], refused("cup", "off slab")),
    "in": ([place("cup", "cup", "in", "bin")], in_bin),
    "against": ([place("lamp", "lamp", "against", "wall", side="W")], against_wall),
    "on, rooted": ([place("palm", "palm", "on", "slab")], rooted_in_slab),
    "against over a flush underside": ([
        {"step": "put", "name": "backing", "address": "kit/wall", "at": [3.1, 0, -4.0]},
        {"step": "put", "name": "plinth", "address": "kit/wall", "at": [2.9, 0.9, -4.0], "turn": [0, 0, 90]},
        {"step": "put", "name": "screen", "address": "kit/wall", "at": [2.2, 1.0, -4.0]},
        place("lamp", "lamp", "against", "backing", side="W", spot=[2.2, -4.0], height=0.5)], over_the_plinth),
    "against by a heading": ([place("lamp", "lamp", "against", "wall", side=270.0)], against_wall),
    "against by its spot": ([place("lamp", "lamp", "against", "wall", spot=[3.6, 0.0])], east_of_wall),
    "against facing": ([place("lamp", "lamp", "against", "wall", side="W")], turned_from_wall),
    "hung": ([place("lamp", "lamp", "hung", "ceiling")], hung_under),
    "floor": ([place("crate", "post", "floor", "crate")], on_floor),
    "floor off its item": ([place("crate", "post", "floor", "crate", spot=[0.0, 0.0])],
                           refused("crate", "outside plan item")),
    "doorway": ([place("door", "leaf", "doorway", "door1")], in_doorway),
    "doorway too wide": ([place("door", "wide_leaf", "doorway", "door1")], refused("door", "wider than")),
    "along": ([place("cups", "cup", "along", "slab", count=3)], along_slab),
    "collides": ([place("post", "post", "on", "slab"), place("cup", "cup", "on", "slab")], refused("cup", "collides")),
    "on as a batch step": ([{"step": "put", "name": "box", "address": "kit/cup", "at": [0.5, 2.0, 0.5]},
                            {"step": "on", "name": "box", "support": "slab"}], on_step),
    "on what moved": ([{"step": "put", "name": "box", "address": "kit/cup", "at": [0.5, 2.0, 0.5]},
                       place("post", "post", "on", "slab", spot=[-0.5, -0.5]),
                       {"step": "on", "name": "box", "support": "slab"},
                       place("cup", "cup", "on", "box")], on_moved),
    "on what was let go": ([{"step": "put", "name": "box", "address": "kit/cup", "at": [0.5, 1.0, 0.5]},
                            place("post", "post", "on", "slab", spot=[-0.5, -0.5]),
                            place("cup", "cup", "on", "box")], on_let_go),
    "put marked": ([], put_marked),
    "a plan row target": ([place("cup", "cup", "on", "table_row")], on_row),
    "on past the plan's reach": ([{"step": "put", "name": "far_slab", "address": "kit/slab", "at": [40.0, 0.0, 0.0]},
                                  place("cup", "cup", "on", "far_slab")], on_far_slab),
    "on a ground called floor": ([{"step": "put", "name": "floor", "address": "kit/slab", "at": [3.0, 0.0, -3.0],
                                   "ground": True},
                                  place("cup", "cup", "on", "floor", spot=[3.0, -3.0])], on_ground_floor),
    "against over a ledge": ([{"step": "put", "name": "ledge_wall", "address": "kit/ledge_wall", "at": [3.1, 0, -4.0]},
                              place("lamp", "bulkhead_lamp", "against", "ledge_wall", side="W", spot=[2.7, -4.0],
                                    height=2.2)], over_the_ledge),
    "against over a band": ([{"step": "put", "name": "band", "address": "kit/band_frame",
                              "at": [2.0, 1.0, 0.0], "role": "structure", "support": "wall:wall"},
                             place("lamp", "bulkhead_lamp", "against", "wall", side="W", spot=[2.8, 0.0],
                                   height=0.5)], over_the_band),
    "a pipe between its ends": ([cord([1.005, 0.5, 0.0], ["slab", "wall"])], between_slab_and_wall),
    "a pipe off its end": ([cord([1.3, 0.5, 0.0], ["slab", "wall"])], refused("cord", "off slab")),
    "a door wall against": ([place("arm_end", "end_panel", "against", "wall", side="W", spot=[2.5, 0.0], height=0.0,
                                  turn=[0.0, 0.0, 0.0])],
                            doorway_where_it_stands),
    "a pipe against its wall": ([riser(2.95)], riser_against),
    "a pipe off its wall": ([riser(2.85)], refused("riser", "not against it")),
    "hung under a slope": ([{"step": "put", "name": "slope", "address": "kit/ceiling", "at": [-3, 3, 3],
                             "turn": [0, 0, 20]},
                            place("lamp", "hook_lamp", "hung", "slope", spot=[-3.0, 3.0])], hung_by_its_hook),
    "against a leaning wall": ([{"step": "put", "name": "panel_wall", "address": "kit/wall", "at": [3.1, 0, -4.0]},
                                {"step": "put", "name": "hull_wall", "address": "kit/wall", "at": [3.3, 0, -4.0],
                                 "turn": [0, 0, 15.0]},  # leaning in over the panel, its face under the lamp's start
                                place("lamp", "lamp", "against", "panel_wall", side="W", spot=[2.85, -4.0],
                                      height=0.3)], by_the_leaning_hull),
    "against from its own origin": ([{"step": "put", "name": "shelf", "address": "kit/band_frame",
                                      "at": [2.0, 2.5, 1.5]},
                                     place("lamp", "raised_lamp", "against", "wall", side="W", spot=[2.0, 1.5],
                                           height=0.5)], under_the_shelf),
    "against under an overhang": ([{"step": "put", "name": "bay_wall", "address": "kit/wall", "at": [3.1, 0, 4.5]},
                                   {"step": "blocks", "name": "bay", "boxes": [[2.0, 1.0, 3.5, 3.0, 2.0, 5.5, "bay"]],
                                    "role": "structure"},  # a bay window standing out of the wall, 1 to 2 m up
                                   # the lamp starts at the wall's middle height, 1.5 m: inside the bay over it
                                   place("lamp", "lamp", "against", "bay_wall", side="W", spot=[2.6, 4.5],
                                         height=0.3)], under_the_overhang),
    "against over a tile seam": ([{"step": "put", "name": "seam_wall", "address": "kit/wall", "at": [3.1, 0, 4.5]},
                                  {"step": "blocks", "name": "tiles", "ground": True,  # two 0.2 m tiles, 5 mm apart
                                   "boxes": [[2.0, 0.0, 3.5, 2.5, 0.2, 5.5, "tile"],
                                             [2.505, 0.0, 3.5, 2.995, 0.2, 5.5, "tile"]]},
                                  place("lamp", "lamp", "against", "seam_wall", side="W", spot=[2.507, 4.5],
                                        height=0.3)], over_the_tiles),
    "against through an opening": ([{"step": "put", "name": "hollow", "address": "kit/hollow", "at": [0.0, 0.0, -3.5]},
                                    place("lamp", "lamp", "against", "hollow", side="E", height=1.35)],
                                   refused("lamp", "only through an opening")),
    "against inside a room": ([{"step": "put", "name": "hollow", "address": "kit/hollow", "at": [0.0, 0.0, -3.5]},
                               place("lamp", "lamp", "against", "hollow", side="W", spot=[-0.2, -3.5], height=0.3)],
                              inside_the_hollow),
    "blocks against": ([{"step": "blocks", "name": "label", "boxes": [[2.98, 1.0, -0.2, 3.0, 1.1, 0.2, "plate"]],
                         "role": "mount", "support": "wall:wall", "against": "wall"}], label_against),
    "blocks off their wall": ([{"step": "blocks", "name": "label", "boxes": [[2.93, 1.0, -0.2, 2.95, 1.1, 0.2, "plate"]],
                                "role": "mount", "support": "wall:wall", "against": "wall"}],
                              refused("label", "not against it")),
}


FLUSH = ("against over a flush underside",)  # rows cast as embree may: of faces met at one spot, the last kept


def last_of_flush(cast):
    """`cast` keeping, of a ray's hits at one spot (within 1 mm), only the one on the last triangle: the screen's foot
    over the plinth's top, as the caster may keep either."""
    def kept(triangles, origins, directions, multiple_hits=True):
        where, rays, faces = cast(triangles, origins, directions, multiple_hits)
        keep = [not np.any((rays == ray) & (faces > face) & (np.linalg.norm(where - spot, axis=1) < 1e-3))
                for spot, ray, face in zip(where, rays, faces)]
        return where[keep], rays[keep], faces[keep]
    return kept


ROOMS = {"on what was let go": 1}  # the ready.KEPT_ROOM a row runs with: one mesh kept at a time
KEPT_HELD = []  # how many meshes the row's Kept holds after each one it keeps


def counting(monkeypatch):
    """Kept.kept counting the meshes held after each it keeps (KEPT_HELD)."""
    kept = ready.Kept.kept

    def counted(self, name, mesh):
        kept(self, name, mesh)
        KEPT_HELD.append(len(self.meshes))
    monkeypatch.setattr(ready.Kept, "kept", counted)


@pytest.mark.parametrize("case", list(CASES))
def test_a_piece_placed_by_relation_lands_where_its_relation_says(case, tmp_path, monkeypatch):
    steps, holds = CASES[case]
    folder = scene(tmp_path, monkeypatch)
    if case in FLUSH:
        monkeypatch.setattr(ready, "cast", last_of_flush(ready.cast))
    if case in ROOMS:
        monkeypatch.setattr(ready, "KEPT_ROOM", ROOMS[case])
        counting(monkeypatch)
    try:
        answers = place_build.batch(folder, steps) if steps else []
    except place_build.Refused as why:  # a batch is all or nothing: its refusal stands for its last answer
        answers = [{"refused": str(why)}]
    assert holds(folder, answers), (case, answers)
