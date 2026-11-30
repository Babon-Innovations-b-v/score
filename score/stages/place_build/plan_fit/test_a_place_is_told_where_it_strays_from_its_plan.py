"""Invariant: a laid place is told every way it strays from its plan, and only those: a room bigger than its plan's
floor, a plan item nothing stands in, one where only made blocks stand, a library thing far bigger or smaller than its
item, a dressing row of the plan's walls with nothing dressed as it; a place laid as planned is told nothing. The plan
taken in gives an eye-height view from each person spot and doorway, rendered at 1920 wide when no view is asked; a
wall's dressing runs edge to edge along its wall, backs on its face, turned into the room and clear of its doorway.
Where no one may go (keep_out, written into place.json for the game's suite 2) is past the floor and its margin, but
by a planned or joined doorway.

Breaks (each applied once, seen red, reverted), in plan_fit unless named:
- room_faults: `ratio.max() > ROOM` made `> 2 * ROOM` -> the room 1.8 times its plan passes
- item_faults: `is_library_thing` read as any address -> the console of made blocks passes
- standing_in: NEAR dropped from the box -> the lamp standing 0.2 m off its item reads missing
- crowd_in: CROWD unread (one person a crowd) -> a lone person stands in for the missing lamp
- item_faults: the crowd left out of the things -> the place laid as planned is told its crowd of twelve
- standing_in: a structure over the room read as standing in -> the roof stands in for the missing lamp
- scale_faults: the long side read as the short side -> the 3 m engine on a 1.2 m item passes
- item_faults: row_of_things unread (a line read by one of its pieces) -> the place laid as planned is told its
  barrier line too small; row_of_things' covered length read as the pieces' union box -> two short barriers at the
  line's two ends pass
- covering: the rows' names unread -> the lamp on its desk reads as the desk, too big
- named_by: score:plan_row unread -> the lamp_table, named for the lamp row by its words, reads as the lamp, too big
- laid_objects: `left_out` unread -> the backdrop's far block makes the room oversized
- dress_faults: `score:dress` unread -> the dressed wall panels still read undressed
- views: the doorway's INWARD step dropped -> its view's eye stands in the doorway, not inside it
- wall_spots: doorways unread -> a panel is laid across the door
- yaw_to: the front left out -> a +x front on the north wall faces along the wall, not into the room
- render.render: plan_views unread -> a render with no views asked draws one camera
- render.WIDTH: 768 -> the preview is too small to judge
- own_pieces: unread (an item judged by whatever stands in its box) -> the dial laid for DIAL 1 reads as the console
  under it, too big; the pipe run laid for PIPE 1 reads as a block standing in. row_key: the name's spelling unread
  -> the console, laid for CONSOLE 1 by its name, reads as the knob of KNOB 1
- together: pieces each laid for its own row measured by the length they cover -> the three bollards spread along
  BOLLARD 1 are too small
- rightly_made: a pipe run not its row's thing -> PIPE 1 is stood in for by blocks; KITS unread -> the kit-made
  structure laid for KIT LAMP passes (2099 ADR-0008)
- item_faults: another item's own piece let stand in -> the console, laid for CONSOLE 1, reads as the knob of KNOB 1,
  too big, never missing
- named_by: rows split on `_` only -> launch_lamp is named for no row LAUNCH GO LAMP (suite 1's `plan row`: the
  capsule's hull_172 for HULL 172)
- keep_out: the doorways left uncarved -> the spot 0.8 m past door-1 is kept out; the joins unread -> the joined
  doorway's reach is kept out; take not writing it -> place.json carries no keep_out
"""
import json

import numpy as np
import pytest
from pxr import Gf, Sdf, Usd, UsdGeom

from score.review.environment_plan import WALLS_ITEM
from score.stages import place_build
from score.stages.place_build import plan_fit, render

PLAN = {"place": "room", "walls": {"wide": 10.0, "deep": 8.0}, "doors": [], "floor": [[-5.0, -4.0], [5.0, 4.0]],
        "floor_height": 0.0,
        "items": [{"name": WALLS_ITEM, "box": [-5.0, -4.0, 5.0, 4.0], "kind": "item",
                   "rows": ["wall_panel", "floor_grating", "window"]},
                  {"name": "ENGINE 1", "box": [-3.0, -1.0, -1.8, 0.0], "kind": "item", "rows": ["engine"]},
                  {"name": "CONSOLE 1", "box": [1.0, -3.0, 2.0, -2.5], "kind": "item", "rows": ["console"]},
                  {"name": "LAMP 1", "box": [3.0, 2.0, 3.3, 2.3], "kind": "item", "rows": ["lamp"]},
                  {"name": "CROWD 1", "box": [-4.0, 1.5, -1.5, 3.5], "kind": "item", "rows": ["crowd"]},
                  {"name": "BARRIER 1", "box": [0.5, 0.5, 5.0, 0.8], "kind": "item", "rows": ["barrier"]},
                  {"name": "KEEP CLEAR", "box": [-1.0, 1.0, 1.0, 3.0], "kind": "zone", "rows": []}],
        "standing": [{"at": [0.0, -2.0], "level": 0.0, "looks_at": None}],
        "doorways": [{"name": "door-1", "middle": [0.0, 0.0, -4.0], "inward": [0.0, 0.0, 1.0], "wide": 1.2,
                      "sill": 0.0, "head": 2.2, "to": None}]}

# (name, x0, z0, x1, z1, address, role, dress): each laid object's footprint (1 m tall) in the planned room.
PLANNED = [("wall_north", -5.3, -4.3, 5.3, -4.0, None, "structure", None),
           ("wall_south", -5.3, 4.0, 5.3, 4.3, None, "structure", None),
           ("engine", -3.0, -1.0, -1.7, 0.0, "model/engine@1", None, None),
           ("console", 1.0, -3.0, 2.0, -2.5, "model/console@1", None, None),
           ("lamp", 3.4, 2.4, 3.6, 2.6, "model/lamp@1", None, None),
           ("panel_N0", -2.0, -4.0, -1.0, -3.9, "kit/panel@1", "mount", "wall_panel"),
           ("grate_floor0", -1.0, -1.0, 0.0, 0.0, "kit/grate@1", None, "floor_grating")]
PLANNED += [(f"barrier{k}", 0.5 + 1.5 * k, 0.5, 2.0 + 1.5 * k, 0.8, "model/barrier@1", None, None)
            for k in range(3)]  # a line of three on BARRIER 1, edge to edge
PLANNED += [(f"person{k}", -3.9 + 0.6 * (k % 4), 1.6 + 0.6 * (k // 4), -3.6 + 0.6 * (k % 4), 1.9 + 0.6 * (k // 4),
             "character/crowd@1", "character", None) for k in range(12)]  # the crowd on CROWD 1


def stage_of(objects, rows=None):
    """A scene of the objects, each a box over its footprint, its address and marks as place_build lays them; `rows`
    {name: its score:plan_row} as the relation step writes it."""
    stage = Usd.Stage.CreateInMemory()
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    UsdGeom.Scope.Define(stage, "/room/Objects")
    for name, x0, z0, x1, z1, address, role, dressed in objects:
        prim = UsdGeom.Xform.Define(stage, f"/room/Objects/{name}")
        prim.AddTranslateOp().Set(Gf.Vec3d((x0 + x1) / 2, 0.5, (z0 + z1) / 2))
        prim.AddScaleOp().Set(Gf.Vec3f((x1 - x0) / 2, 0.5, (z1 - z0) / 2))
        UsdGeom.Cube.Define(stage, f"/room/Objects/{name}/geo")
        for key, value in (("score:library", address), ("score:role", role), ("score:dress", dressed)):
            if value:
                prim.GetPrim().CreateAttribute(key, Sdf.ValueTypeNames.String).Set(value)
        if name in (rows or {}):
            prim.GetPrim().CreateAttribute("score:plan_row", Sdf.ValueTypeNames.String).Set(rows[name])
    return stage


def role_of(prim):
    return prim.GetAttribute("score:role").Get() if prim.GetAttribute("score:role") else "prop"


def told(objects, left_out=(), rows=None, items=()):
    """The faults of the objects against PLAN (and its further `items`), as (fault, what) pairs; `left_out` the
    place's backdrop."""
    plan = {**PLAN, "items": PLAN["items"] + list(items)}
    found = plan_fit.faults(stage_of(objects, rows), "room", plan, role_of, left_out=left_out)
    return sorted((fault["fault"], fault.get("item") or fault.get("row") or "") for fault in found)


def changed(name, **given):
    """PLANNED with one object's footprint or address replaced."""
    fields = ("name", "x0", "z0", "x1", "z1", "address", "role", "dress")
    return [tuple({**dict(zip(fields, each)), **given}.values()) if each[0] == name else each for each in PLANNED]


def taken(tmp_path):
    """A place folder with PLAN taken in; its record."""
    (tmp_path / "place.json").write_text(json.dumps({"place": "room", "size": [1600, 900], "camera":
                                                     place_build.CAMERA, "views": {"mine": place_build.CAMERA}}))
    (tmp_path / "source.json").write_text(json.dumps(PLAN))
    plan_fit.take(tmp_path, tmp_path / "source.json")
    return place_build.record_of(tmp_path)


def stretched():
    """PLANNED with both walls 1.8 times as long: the room far wider than its plan."""
    return [each if not each[0].startswith("wall") else (each[0], -9.5, each[2], 9.5, *each[4:]) for each in PLANNED]


CASES = [
    ("a place laid as planned is told nothing", lambda tmp: told(PLANNED), []),
    ("a room 1.9 times its plan is oversized", lambda tmp: told(stretched()), [("room oversized", "")]),
    ("a console of made blocks stands in", lambda tmp: told(changed("console", address=None)),
     [("block stands in", "CONSOLE 1")]),
    ("an algorithm's block stands in too", lambda tmp: told(changed("console", address="algorithm/dome_shell@1")),
     [("block stands in", "CONSOLE 1")]),
    ("a 3 m engine on a 1.2 m item is too big", lambda tmp: told(changed("engine", x0=-4.0, x1=-1.0)),
     [("too big", "ENGINE 1")]),
    ("a 0.4 m engine is too small", lambda tmp: told(changed("engine", x0=-2.6, x1=-2.2, z0=-0.6, z1=-0.4)),
     [("too small", "ENGINE 1")]),
    ("two short barriers at a line's two ends cover too little of its item",
     lambda tmp: told([each for each in PLANNED if not each[0].startswith("barrier")]
                      + [("barrier0", 0.5, 0.5, 1.0, 0.8, "model/barrier@1", None, None),
                         ("barrier2", 4.5, 0.5, 5.0, 0.8, "model/barrier@1", None, None)]),
     [("too small", "BARRIER 1")]),
    ("a roof whose middle stands over the missing lamp stands in for nothing",
     lambda tmp: told([each for each in PLANNED if each[0] != "lamp"]
                      + [("roof", 1.3, 0.3, 5.0, 4.0, None, "structure", None)]),
     [("missing", "LAMP 1")]),
    ("a lamp on a desk reads as the lamp, never the desk under it",
     lambda tmp: told(PLANNED + [("desk", 2.6, 1.6, 4.0, 2.7, "model/desk@1", None, None)]), []),
    ("a lamp its plan row ties to the lamp reads as it, never a lamp_table its own row ties elsewhere",
     lambda tmp: told([("light_7", *each[1:]) if each[0] == "lamp" else each for each in PLANNED]
                      + [("lamp_table", 2.6, 1.6, 4.0, 2.7, "model/lamp_table@1", None, None)],
                      rows={"light_7": "lamp", "lamp_table": "desk"}),
     []),
    ("the backdrop's far block is none of the room",
     lambda tmp: told(PLANNED + [("far_block", 20.0, -4.0, 30.0, 4.0, None, "structure", None)], {"far_block"}), []),
    ("a lone person stands in for no lamp",
     lambda tmp: told([each for each in PLANNED if each[0] != "lamp"]
                      + [("walker", 3.0, 2.0, 3.3, 2.3, "character/crowd@1", "character", None)]),
     [("missing", "LAMP 1")]),
    ("a crowd thinned to three is missing",
     lambda tmp: told([each for each in PLANNED if not each[0].startswith("person") or int(each[0][6:]) < 3]),
     [("missing", "CROWD 1")]),
    ("an item nothing stands in is missing", lambda tmp: told([each for each in PLANNED if each[0] != "lamp"]),
     [("missing", "LAMP 1")]),
    ("a dial laid for its row is judged by itself, never by the console it sits on",
     lambda tmp: told(PLANNED + [("dial_1", 1.45, -2.8, 1.55, -2.7, "model/dial@1", "mount", None)],
                      items=[{"name": "DIAL 1", "box": [1.4, -2.8, 1.6, -2.7], "kind": "item", "rows": ["DIAL 1"]}]),
     []),
    ("bollards each laid for its own row stand for the item drawn round them, by their spread",
     lambda tmp: told(PLANNED + [(f"post{k}", x, -3.6, x + 0.4, -3.2, "model/bollard@1", None, None)
                                 for k, x in enumerate((-4.0, -0.2, 3.6))],
                      rows={f"post{k}": f"bollard{k}" for k in range(3)},
                      items=[{"name": "BOLLARD 1", "box": [-4.0, -3.6, 4.0, -3.2], "kind": "item",
                              "rows": ["bollard0", "bollard1", "bollard2"]}]), []),
    ("a pipe run laid for its row is its thing, never a block standing in",
     lambda tmp: told(PLANNED + [("riser", -4.5, 2.0, -4.4, 3.8, "algorithm/pipe_run", "mount", None)],
                      rows={"riser": "riser_pipe"},
                      items=[{"name": "PIPE 1", "box": [-4.6, 2.0, -4.3, 3.8], "kind": "item",
                              "rows": ["riser_pipe"]}]), []),
    ("a kit-made structure laid for a row stands in for its library thing",
     lambda tmp: told(PLANNED + [("kit_lamp", 4.5, -3.0, 4.6, -2.9, "algorithm/place_build", "structure", None)],
                      items=[{"name": "KIT LAMP", "box": [4.5, -3.0, 4.6, -2.9], "kind": "item",
                              "rows": ["kit_lamp"]}]), [("block stands in", "KIT LAMP")]),
    ("a knob nothing is laid for is missing, never read as the console laid for CONSOLE 1",
     lambda tmp: told(PLANNED, items=[{"name": "KNOB 1", "box": [1.45, -2.8, 1.55, -2.7], "kind": "item",
                                       "rows": ["knob"]}]), [("missing", "KNOB 1")]),
    ("a piece sharing a word with a spaced row is named for it",
     lambda tmp: plan_fit.named_by({"name": "LAUNCH GO LAMP", "rows": ["LAUNCH GO LAMP"]},
                                   {"name": "launch_lamp", "address": "algorithm/place_build", "row": None}), True),
    ("bare walls are undressed", lambda tmp: told([each for each in PLANNED if not each[7]]),
     [("undressed", "floor_grating"), ("undressed", "wall_panel")]),
    ("a view from the person spot and from inside the doorway", lambda tmp: plan_fit.views(PLAN),
     {"plan-stand-1": {"eye": [0.0, 1.6, -2.0], "aim": [0.0, 1.2, 0.0], "fov": 70.0},
      "plan-door-1": {"eye": [0.0, 1.6, -3.4], "aim": [0.0, 1.2, 0.0], "fov": 70.0}}),
    ("the plan's views are rendered when none is asked, at 1920",
     lambda tmp: (sorted(taken(tmp)["views"]), render.plan_views(tmp),
                  render.views(place_build.record_of(tmp), render.WIDTH, render.plan_views(tmp))["size"]),
     (["mine", "plan-door-1", "plan-stand-1"], ["plan-door-1", "plan-stand-1"], [1920, 1080])),
    ("panels along the north wall, edge to edge, backs on its face, the doorway clear",
     lambda tmp: plan_fit.wall_spots(PLAN, "N", (1.0, 0.1), None, -4.0),
     [[x, -3.95] for x in (-4.5, -3.5, -2.5, -1.5, 1.5, 2.5, 3.5, 4.5)]),
    ("keep-out: the floor, its margin and its doorway's reach are open; past them, or a join not given, kept out",
     lambda tmp: plan_fit.kept_out([(0.0, 0.0, 0.0), (5.3, 1.0, 0.0), (8.0, 0.0, 0.0), (0.0, 0.0, -4.8),
                                    (0.0, 0.0, -6.0), (3.0, 0.0, -4.8), (5.8, 0.0, 0.0)],
                                   plan_fit.keep_out(PLAN)).tolist(), [False, False, True, False, True, True, True]),
    ("keep-out: a joined doorway's reach is open",
     lambda tmp: plan_fit.kept_out([(5.8, 0.0, 0.0)], plan_fit.keep_out(PLAN, {"j": {"middle": [5.0, 0.0, 0.0]}}))
     .tolist(), [False]),
    ("the plan taken in writes its keep-out into place.json",
     lambda tmp: taken(tmp)["keep_out"] == plan_fit.keep_out(PLAN), True),
    ("grates tiled over the floor", lambda tmp: len(plan_fit.floor_spots(PLAN, (2.0, 2.0), None)), 20),
    ("a +z front on the north wall faces into the room", lambda tmp: plan_fit.yaw_to((0.0, 1.0), (0.0, 1.0)), 0.0),
    ("a +x front on the north wall turns a quarter", lambda tmp: plan_fit.yaw_to((1.0, 0.0), (0.0, 1.0)), 270.0),
]


@pytest.mark.parametrize("case, measured, expected", CASES, ids=[case[0] for case in CASES])
def test_a_place_is_told_where_it_strays_from_its_plan(case, measured, expected, tmp_path):
    found = measured(tmp_path)
    if isinstance(expected, list) and expected and isinstance(expected[0], list):
        assert np.allclose(found, expected, atol=1e-6), case
    else:
        assert found == expected, case
