"""Invariant: suite 1 passes a place only when every check ran on it and none failed, and take-in refuses a place
without that pass for the scene as it is. Each row lays a small place and reads one check's failures by (check,
object): a strip 0.45 m high across the walked floor is a ridge, one 0.30 m high (under the game player's 0.32 m step)
is not, nor is a barrier 1.1 m high on foot plates a step up (its height over the floor the player stands on, never
over the plates); a platform 1.5 m up with open edges is a drop edge, so is the same under a roof (the roof is no floor beside
it), and so is the same with posts 1.5 m apart on its edges and nothing between them (gaps wider than the player's
body); the same with solid rails round it, a handrail and knee rail of thin tubes (0.55 and 1.1 m: the player's body
passes neither), walls standing just off it (one with a slot 0.4 m wide, narrower than the body) or slats 3.5 cm apart is not; an opening door on the railed platform no
way in reaches fails `door through`, one on the floor a view's eye stands over does not, and a place with no join and
no view a player stands at fails it; floor walked past the
plan's floor is outside the plan, none inside a plan covering it; two door leaves side by side in one doorway are a
doubled door, one leaf is not; a frame held on one corner post stands on under FOOTPRINT of its foot, one on four
corner posts does not; a crate the plan's rows name traces, and so does a keg its score:plan_row ties to the crate
row, while a barrel none names and a lamp whose score:plan_row is none of the plan's do not; a crate set by hand fails
`relation`, a keg placed on it by relation and the plan's wall do not; a bucket the plan puts in its wash stand fails
`held` standing on the floor beside the stand, not in its frame, and a keg the plan puts on a crate fails it on the
floor under its top, not on it; of the area's faults (area.area's sentences)
the stairwell is told those naming it, on its object they name (its core crossing the square's tiers, its doorway's
join), and none of the square's and street's alone nor of a place whose name only starts with its own; a flat
joined to a stairwell joined to the street fails `area joins` judged among the stairwell alone, not among both; a backdrop
stand-in standing in a seated neighbour's wall fails `backdrop` (the game draws it), one clear of it does not, and one
judged among no neighbour fails; a plan doorway leading to the stairwell with no join recorded fails `area joins` on
it, joined it does not. The whole
suite on a place with no plan, no library and no settle runs every check, fails on each and never passes; take-in
makes one Place for the physics check and the player's floor and lets it go before the area's check; take-in
refuses no script, no suite, a failing suite and a suite of an older scene, and lets a passing suite of the scene as
it is through; a take-in writes the place's piece list (pieces/scene.json, `rests` from the suite's own ready.json)
before the library is asked, and refuses one with no check of the scene to give its rests.

Breaks that turn this red (each applied once, seen red, reverted):
- ready.PLAYER_STEP taken as 0.5 -> the 0.45 m ridge passes
- suite.ridges: the rise read from the walked span's own height, not stood_on's -> the barrier 1.1 m high reads a
  0.85 m ridge from its foot plates (2099's square, 12-01: its crowd barriers on the sidewalk)
- suite.drop_edges: `fall > DROP` made `fall > 2.0` -> the platform's 1.5 m open edge passes
- suite.drop_edges: the neighbour's highest surface taken as its lowest -> the railed platform is told; LANDING_OVER
  taken as 100 (the neighbour's highest surface, as before 2026-12-01) -> the platform under a roof passes (pad@34's
  tower: its cabin's deck hid 28 open edges); suite.stopped returning all True -> the open platform passes, all False
  -> the walled and tube-railed platforms are told; its band from PLAYER_STEP taken from 1.2 m (a body that only
  meets what stands over a knee rail) -> the tube-railed platform is told; suite.body_cells' sides taken as 0 (a
  body one cell wide) -> the platform walled with a slot is told
- suite.owners: its look half a cell round a spot left without reach.TOUCH -> the posted platform's edge on a cell's
  boundary is told on no object
- suite.door_through_failures: the reachable pieces taken as every piece -> the door on the platform passes (pad@34's
  tower base door); the way in's floor left unread (no ways) -> the reached door is told
- plan_fit.keep_out: PLAN_MARGIN taken as 100 -> the floor past the plan passes
- suite.doubled_doors: `edges <= DOUBLED` made `edges <= -1` -> the doubled leaves pass
- suite.footprint_faults: FOOTPRINT taken as 0 -> the frame held on one post passes
- suite.plan_row_failures: score:plan_row unread -> the keg, read by name, traces to no row
- suite.suite: the plan's absence not told -> the whole suite's `plan` failure is missing
- suite.settle_failures: returning [] -> the suite with no settle run has no `settle` failure
- suite.hand_laid_failures: score:relation unread -> the keg placed on the crate reads set by hand; the role
  exception left out -> the plan's wall reads set by hand
- suite.holds: `within` read as `top` -> the bucket in the stand's frame is told; the `top` foot test left out -> the
  keg on the floor is held; suite.held_failures counting every piece of the row as held -> the bucket beside passes
  (2099's flat, 12-01: the wash stand's bucket on the floor beside it)
- suite.area_told: the name test left out -> the square's and street's crossing is told the stairwell; the object
  read as the fault's first `'s` word -> the crossing is told on the square's tiers (an area fault read with
  `.get`, as before, raises on the sentence)
- suite.suite: the physics check given no Place (ready.check making its own) -> two Places made; the Place held
  into the area's check (`del laid` left out) -> one still held there (2099's stairwell among the flat, square and
  street: 97 million faces made twice and held while the area seated all four again, OOM at 22 GB)
- suite.backdrop_failures: the crossed volume's limit taken as 100 -> the stand-in in the neighbour's wall passes
  (the square's terraces, 12-01, drawn in the stairwell and the street's west row); the neighbours' seat left unread
  (identity) -> the stand-in clear of the wall, seated, is told in it; a backdrop with no neighbours returning [] ->
  the unjudged backdrop passes
- suite.unjoined_openings: a recorded join to the doorway's place not counted -> the joined opening is told; the
  doorway's `to` unread -> the unjoined opening passes (2099's street@25, joined to nothing at its stairwell opening);
  a `sealed` or `outside` lead taken for a place (LEADS) -> the neighbour's door leading to no place, or the
  balcony door, is told unjoined (2099's stairwell; the flat's balcony doors, 12-01)
- suite.unjudged_joins: only the place's own joins followed (not its neighbours') -> the flat judged among a
  stairwell whose street is not given passes (flat@51/@52, 2026-11-30: seated by a stairwell seated without its
  street, 7.6 m off the game's); a neighbour's join back to the place itself counted -> the whole chain is told
- suite.take_in_refused: the scene_sha compare left out -> the older suite lets take-in through
- suite.take_in: pieces_written left out -> the library is asked with no pieces/scene.json (flat@51, 2026-11-30: the
  game's "scene.json is missing"); its `rests != []` test made `rests` truthy -> a place with no ready.json (rests
  None) is taken in
"""
import json
import pathlib
import weakref

import numpy as np
import pytest
from PIL import Image
from pxr import Gf, Sdf, UsdGeom

from score.stages import place_build
from score.stages.place_build import ready, suite


def box(stage, place, name, size, low, role=None, row=None):
    """An object of one cube `size` (x, y, z) whose lowest corner is `low`: a library model named for itself, or with
    a role a code-made piece of that role; `row` its score:plan_row."""
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/{name}")
    holder.AddTranslateOp().Set(Gf.Vec3d(*(np.asarray(low) + np.asarray(size) / 2)))
    cube = UsdGeom.Cube.Define(stage, f"/{place}/Objects/{name}/geo")
    cube.CreateSizeAttr(1.0)
    cube.AddScaleOp().Set(Gf.Vec3f(*size))
    prim = holder.GetPrim()
    prim.CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("algorithm" if role else "model")
    prim.CreateAttribute("score:library", Sdf.ValueTypeNames.String).Set(
        "algorithm/blocks" if role else f"model/{name}")
    if role:
        prim.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set(role)
    if row:
        prim.CreateAttribute("score:plan_row", Sdf.ValueTypeNames.String).Set(row)


def laid_place(tmp_path, pieces):
    """A place on a ground disc 9 m across holding `pieces` ([(name, size, low, role, row)]); its folder."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    concept = tmp_path / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(tmp_path / "place", "yard", concept)
    folder = tmp_path / "place"
    place_build.ground(folder, "ground", 9.0)
    stage, place = place_build.opened(folder)
    for name, size, low, role, row in pieces:
        box(stage, place, name, size, low, role, row)
    stage.GetRootLayer().Save()
    return folder


def rails(height):
    """Rails 1 m high round a platform 3 x 3 m standing `height` up at x -6..-3, z -1.5..1.5."""
    return [(f"rail_{side}", size, low, "structure", None) for side, size, low in (
        ("w", (0.05, 1.0, 3.0), (-6.0, height, -1.5)), ("e", (0.05, 1.0, 3.0), (-3.05, height, -1.5)),
        ("s", (3.0, 1.0, 0.05), (-6.0, height, -1.5)), ("n", (3.0, 1.0, 0.05), (-6.0, height, 1.45)))]


def walls(height):
    """Walls `height` high standing on the ground just off the platform's four edges (glass round a stair's well)."""
    return [(f"wall_{side}", size, low, "structure", None) for side, size, low in (
        ("w", (0.05, height, 3.2), (-6.1, 0.0, -1.6)), ("e", (0.05, height, 3.2), (-2.95, 0.0, -1.6)),
        ("s", (3.2, height, 0.05), (-6.1, 0.0, -1.65)), ("n", (3.2, height, 0.05), (-6.1, 0.0, 1.6)))]


def tubes(height):
    """Two thin tubes (4 cm) along each edge of the platform `height` up, on it, at 0.55 and 1.1 m, posts at its
    corners: a pipe railing of the pad's kind (pad@35's tower levels and stair)."""
    found = []
    for rail in (0.53, 1.08):
        found += [(f"tube_{side}_{round(rail * 100)}", size, low, "structure", None) for side, size, low in (
            ("w", (0.04, 0.04, 3.0), (-6.0, height + rail, -1.5)),
            ("e", (0.04, 0.04, 3.0), (-3.04, height + rail, -1.5)),
            ("s", (3.0, 0.04, 0.04), (-6.0, height + rail, -1.5)), ("n", (3.0, 0.04, 0.04), (-6.0, height + rail, 1.46)))]
    return found + [(f"tube_post_{number}", (0.04, 1.12, 0.04), (x, height, z), "structure", None)
                    for number, (x, z) in enumerate((x, z) for x in (-6.0, -3.04) for z in (-1.5, 1.46))]


def slats(height):
    """Upright slats 6.5 cm wide, 3.5 cm apart, `height` high, standing on the ground just off the platform's four
    edges: a guard with slits far narrower than the player's body."""
    found = []
    for number, along in enumerate(np.arange(-1.6, 1.6, 0.1)):
        found += [(f"slat_w{number}", (0.05, height, 0.065), (-6.1, 0.0, along), "structure", None),
                  (f"slat_e{number}", (0.05, height, 0.065), (-2.95, 0.0, along), "structure", None)]
    for number, along in enumerate(np.arange(-6.1, -2.9, 0.1)):
        found += [(f"slat_s{number}", (0.065, height, 0.05), (along, 0.0, -1.65), "structure", None),
                  (f"slat_n{number}", (0.065, height, 0.05), (along, 0.0, 1.6), "structure", None)]
    return found


PLATFORM = [("platform", (3.0, 1.5, 3.0), (-6.0, 0.0, -1.5), "structure", None)]
POSTS = {"one": [(-1.0, 1.0)], "four": [(-1.0, 1.0), (0.8, 1.0), (-1.0, 2.8), (0.8, 2.8)]}
OPEN = {"floor": [[-9.0, -9.0], [9.0, 9.0]], "standing": [{"at": [-4.5, 0.0], "level": 1.5},
                                                         {"at": [2.0, 0.0], "level": 0.0}]}
SCENES = {
    "ridge": [("ridge", (0.5, 0.45, 4.0), (3.0, 0.0, -2.0), "structure", None)],
    "kerb": [("kerb", (0.5, 0.30, 4.0), (3.0, 0.0, -2.0), "structure", None)],
    "barrier": [("barrier_foot", (0.6, 0.25, 4.0), (1.7, 0.0, -2.0), "structure", None),
                ("barrier_rail", (0.1, 1.1, 4.0), (1.95, 0.0, -2.0), "structure", None)],
    "open platform": PLATFORM,
    "railed platform": PLATFORM + rails(1.5),
    "walled platform": PLATFORM + walls(2.5),
    "platform walled with a slot": PLATFORM + [piece for piece in walls(2.5) if piece[0] != "wall_e"] + [
        ("wall_e_south", (0.05, 2.5, 1.4), (-2.95, 0.0, -1.6), "structure", None),
        ("wall_e_north", (0.05, 2.5, 1.4), (-2.95, 0.0, 0.2), "structure", None)],
    "tube-railed platform": PLATFORM + tubes(1.5),
    "posted platform": PLATFORM + [(f"post_{number}", (0.04, 1.1, 0.04), (x, 1.5, z), "structure", None)
                                   for number, (x, z) in enumerate((x, z) for x in (-6.0, -4.52, -3.04)
                                                                   for z in (-1.5, -0.02, 1.46))],
    "slatted platform": PLATFORM + slats(2.5),
    "platform under a roof": PLATFORM + [("roof", (5.0, 0.2, 5.0), (-7.0, 4.0, -2.5), "shell", None)],
    "door unreached": PLATFORM + rails(1.5) + [("door_a", (1.0, 2.1, 0.05), (-5.0, 1.5, 0.0), None, None)],
    "door reached": [("door_a", (1.0, 2.1, 0.05), (0.0, 0.0, 3.0), None, None)],
    "no way in": [("kerb", (0.5, 0.30, 4.0), (3.0, 0.0, -2.0), "structure", None)],
    "doubled door": [("door_a", (1.0, 2.1, 0.05), (0.0, 0.0, 3.0), None, None),
                     ("door_b", (1.0, 2.1, 0.05), (1.05, 0.0, 3.0), None, None)],
    "one door": [("door_a", (1.0, 2.1, 0.05), (0.0, 0.0, 3.0), None, None)],
    **{f"frame on {count} posts": [("frame", (2.0, 0.2, 2.0), (-1.0, 1.0, 1.0), "structure", None)]
       + [(f"post_{number}", (0.2, 1.0, 0.2), (x, 0.0, z), "structure", None)
          for number, (x, z) in enumerate(posts)] for count, posts in POSTS.items()},
    "rows": [("crate_1", (0.5, 0.5, 0.5), (1.0, 0.0, 1.0), None, None),
             ("barrel", (0.5, 0.5, 0.5), (2.0, 0.0, 1.0), None, None),
             ("lamp", (0.3, 0.3, 0.3), (3.0, 0.0, 1.0), None, "lamp_row"),
             ("keg", (0.3, 0.3, 0.3), (4.0, 0.0, 1.0), None, "crate")],
    "area": [],
    "opening unjoined": [],
    "opening joined": [],
    "joins judged": [],
    "joins cut": [],
    **{f"backdrop {where}": [("stand_in", (2.0, 1.0, 2.0), (1.0, 0.1, 1.0), "structure", None)]
       for where in ("in a neighbour", "clear of it", "unjudged")},
    **{f"held {where}": [("wash_stand", (0.5, 0.75, 0.5), (1.0, 0.0, 1.0), None, "wash_stand"),
                         ("bucket", (0.3, 0.3, 0.3), low, None, "bucket"),
                         ("crate_1", (0.5, 0.5, 0.5), (3.0, 0.0, 1.0), None, "crate"),
                         ("keg", (0.3, 0.3, 0.3), keg, None, "keg")]
       for where, low, keg in (("in", (1.1, 0.0, 1.1), (3.1, 0.5, 1.1)), ("beside", (1.6, 0.0, 1.1), (3.1, 0.0, 1.1)))},
    "placed": [("crate_1", (0.5, 0.5, 0.5), (1.0, 0.0, 1.0), None, None),
               ("keg", (0.3, 0.3, 0.3), (1.1, 0.5, 1.1), None, None),
               ("wall", (0.2, 2.0, 4.0), (5.0, 0.0, -2.0), "structure", None)],
}
EYES = {"platform": (-2.5, 1.6, 0.0), "door unreached": (-2.5, 1.6, 0.0), "ridge": (2.5, 1.6, 0.0),
        "kerb": (2.5, 1.6, 0.0), "barrier": (3.0, 1.6, 0.0), "door": (0.5, 1.6, 2.4), "frame": (0.0, 1.6, 0.5)}  # each floor row's view's eye,
# on the ground beside its pieces (inside the walkers' grid round them); `no way in` has none
AREA_FAULTS = ["square's plaza_tiers_left and stairwell's core stand 47.5 m3 inside each other, seated",
               "square's plaza_tiers_left and street's bld_l3 stand 41.5 m3 inside each other, seated",
               "stairwell_b's hall and street's bld_l3 stand 2.0 m3 inside each other, seated",
               "flat's front_door to stairwell's core_door3: no walker's way through it"]
OPENINGS_PLAN = {"doorways": [{"name": "door-1", "to": None}, {"name": "opening-2", "to": "stairwell"},
                               {"name": "door-3", "to": "sealed"}, {"name": "door-4", "to": "outside"}]}
HELD_RELATIONS = [{"item": "BUCKET 1", "row": "bucket", "how": "within", "holder": "WASH STAND 1",
                   "holder row": "wash_stand", "under": True},
                  {"item": "KEG 1", "row": "keg", "how": "top", "holder": "CRATE 1", "holder row": "crate"}]
ROWS_PLAN = {"items": [{"name": "crates", "kind": "item", "rows": ["crate"], "box": [0.5, 0.5, 1.5, 1.5]}],
             "walls": []}


def seated(folder, offset):
    """`folder` seated in the area `yard`, moved `offset` (x, y, z) there."""
    record = place_build.record_of(folder)
    seat = np.eye(4)
    seat[:3, 3] = offset
    record["seat"] = {"area": "yard", "matrix": seat.T.reshape(-1).tolist(), "from": "the test's"}
    place_build.write_record(folder, record)


def backdrop_judged(folder, scene):
    """The `backdrop` failures of the place's stand-in (its backdrop, x 1..3) among a neighbour whose wall stands at
    x 2..2.2 of its own frame, seated 0 m (in the stand-in) or 5 m east (clear of it); among none when unjudged."""
    place_build.backdrop(folder, "stand_in")
    seated(folder, (0.0, 0.0, 0.0))
    other = laid_place(folder.parent / "neighbour", [("wall", (0.2, 2.0, 4.0), (2.0, 0.0, 0.0), "structure", None)])
    seated(other, (5.0 if scene == "backdrop clear of it" else 0.0, 0.0, 0.0))
    neighbours = {} if scene == "backdrop unjudged" else {"street": other}
    return suite.backdrop_failures(folder, place_build.record_of(folder), neighbours)


def joins_judged(folder, scene):
    """The flat's joins (its front door to the stairwell) judged among the stairwell, which is joined to the street,
    and the street, joined back to it, or (`joins cut`) among the stairwell alone."""
    records = {"stairwell": {"core_door3": {"to": "flat"}, "core_street": {"to": "street"}},
               "street": {"opening-2": {"to": "stairwell"}}}
    neighbours = {}
    for name, joins in records.items():
        neighbours[name] = folder.parent / name
        neighbours[name].mkdir()
        place_build.write_record(neighbours[name], {"place": name, "joins": joins})
    if scene == "joins cut":
        del neighbours["street"]
    return suite.unjudged_joins("flat", {"front_door": {"to": "stairwell"}}, neighbours)


def told(found, checks):
    return sorted({(item["check"], item["object"]) for item in found if item["check"] in checks}, key=str)


def judged(folder, scene, plan):
    """The failures a row's scene gives: its floor, doors, footprints and plan rows judged, the floor walked from a
    view's eye over the ground (none for `no way in`)."""
    if scene.startswith("door "):
        place_build.door(folder, "door_a", opens=True)
    eye = next((spot for words, spot in EYES.items() if words in scene), None)
    record = {"place": "yard", **({} if eye is None else {"views": {"eye": {"eye": list(eye)}}})}
    stage, place = place_build.opened(folder)
    laid = ready.Place(stage, place)
    if scene == "rows":
        return suite.plan_row_failures(stage, place, plan, set())
    if scene == "area":
        return suite.area_told("stairwell", AREA_FAULTS)
    if scene.startswith("opening"):  # the plan's opening to the stairwell, and a shop door leading nowhere
        joins = {"opening-2": {"to": "stairwell"}} if scene == "opening joined" else {}
        return suite.unjoined_openings(OPENINGS_PLAN, joins)
    if scene.startswith("joins"):
        return joins_judged(folder, scene)
    if scene.startswith("backdrop"):
        return backdrop_judged(folder, scene)
    if scene.startswith("held"):
        return suite.held_failures(stage, place, HELD_RELATIONS, set())
    if scene == "placed":  # the keg placed on the crate by relation, the crate set by hand, the wall the plan's
        stage.GetPrimAtPath(f"/{place}/Objects/keg").CreateAttribute("score:relation", Sdf.ValueTypeNames.String) \
            .Set("on crate_1")
        return suite.hand_laid_failures(stage, place, set())
    return suite.floor_failures(laid, plan, {}, set(), record) + suite.doubled_doors(laid) \
        + suite.footprint_faults(laid)


def whole_suite(tmp_path, monkeypatch):
    """The suite on a place with a crate, no plan, no library and no settle: (its record, suite.json, its folder, the
    Places it made, how many of them were still held when the area's check began)."""
    folder = laid_place(tmp_path / "whole", SCENES["rows"][:1])
    monkeypatch.delenv("SCORE_LIB_ROOT", raising=False)
    monkeypatch.setattr(ready, "SETTLE_ENV", tmp_path / "no-settle")
    made, held, making, area = [], [], ready.Place, suite.area_failures
    monkeypatch.setattr(ready, "Place", lambda *given: (lambda laid: (made.append(weakref.ref(laid)), laid)[1])(
        making(*given)))
    monkeypatch.setattr(suite, "area_failures", lambda *given: (
        held.append(sum(ref() is not None for ref in made)), area(*given))[1])
    record = suite.suite(folder)
    monkeypatch.setattr(ready, "Place", making)
    return record, json.loads((folder / suite.SUITE).read_text()), folder, len(made), held


def take_in_answers(folder):
    """take_in_refused through a version's states: no script, no suite, a failing suite, a suite of an older scene and
    a passing one of the scene as it is."""
    answers = []
    (folder / suite.SUITE).unlink()
    answers.append(suite.take_in_refused(folder))
    (folder / suite.SCRIPT).write_text(json.dumps({"place": "yard", "steps": []}))
    answers.append(suite.take_in_refused(folder))
    sha = suite.scene_sha(folder)
    for passed, scene_sha in ((False, sha), (True, "older"), (True, sha)):
        (folder / suite.SUITE).write_text(json.dumps({"pass": passed, "failures": [], "scene_sha": scene_sha}))
        answers.append(suite.take_in_refused(folder))
    return answers


def taken_in_with_pieces(tmp_path, monkeypatch):
    """take_in on a passing suite of a laid place before and after its ready.json, the library's take-in replaced by
    one telling whether the folder held its piece list then: [the first's refusal, the second's answer]."""
    folder = laid_place(tmp_path / "take", [("wall", (0.2, 2.0, 4.0), (5.0, 0.0, -2.0), "structure", None)])
    (folder / suite.SCRIPT).write_text(json.dumps({"place": "yard", "steps": []}))
    (folder / suite.SUITE).write_text(json.dumps({"pass": True, "failures": [], "scene_sha": suite.scene_sha(folder)}))
    monkeypatch.setattr(suite, "saved_in_library", lambda given: (pathlib.Path(given) / "pieces/scene.json").is_file())
    answers = []
    try:
        answers.append(suite.take_in(folder))
    except place_build.Refused as refused:
        answers.append(str(refused))
    ready.check(folder, False)
    answers.append(suite.take_in(folder))
    return answers


FLOOR_CHECKS = ("ridge", "drop edge", "outside the plan", "door through", "doubled door", "footprint")


@pytest.mark.parametrize("scene, plan, expected", [
    ("ridge", OPEN, [("ridge", "ridge")]),
    ("kerb", OPEN, []),
    ("barrier", OPEN, []),
    ("open platform", OPEN, [("drop edge", "platform")]),
    ("railed platform", OPEN, []),
    ("walled platform", OPEN, []),
    ("platform walled with a slot", OPEN, []),
    ("tube-railed platform", OPEN, []),
    ("posted platform", OPEN, [("drop edge", "platform")]),
    ("slatted platform", OPEN, []),
    ("platform under a roof", OPEN, [("drop edge", "platform")]),
    ("door unreached", OPEN, [("door through", "door_a")]),
    ("door reached", OPEN, []),
    ("no way in", OPEN, [("door through", "yard")]),
    ("ridge", {**OPEN, "floor": [[-1.0, -1.0], [9.0, 1.0]]}, [("outside the plan", "ground"), ("ridge", "ridge")]),
    ("doubled door", OPEN, [("doubled door", "door_b")]),
    ("one door", OPEN, []),
    ("frame on one posts", OPEN, [("footprint", "frame")]),
    ("frame on four posts", OPEN, []),
    ("rows", ROWS_PLAN, [("plan row", "barrel"), ("plan row", "lamp")]),
    ("placed", None, [("relation", "crate_1")]),
    ("held in", None, []),
    ("held beside", None, [("held", "bucket"), ("held", "keg")]),
    ("area", None, [("area joins", "core"), ("area joins", "core_door3")]),
    ("opening unjoined", None, [("area joins", "opening-2")]),
    ("opening joined", None, []),
    ("joins judged", None, []),
    ("joins cut", None, [("area joins", None)]),
    ("backdrop in a neighbour", None, [("backdrop", "stand_in")]),
    ("backdrop clear of it", None, []),
    ("backdrop unjudged", None, [("backdrop", None)]),
    ("whole", None, None),
    ("take in", None, None),
], ids=lambda value: value if isinstance(value, str) else None)
def test_a_place_passes_suite_one_only_with_every_check_run_and_clean(tmp_path, monkeypatch, scene, plan, expected):
    if scene == "whole":
        record, written, folder, made, held = whole_suite(tmp_path, monkeypatch)
        checks = {item["check"] for item in record["failures"]}
        assert made == 1 and held == [0], (made, held)  # one Place, shared by the physics check and the player's floor,
        # let go before the area's check (which seats every place again)
        assert written == record and record["ran"] == list(suite.CHECKS) and not record["pass"], record
        assert {"plan", "settle", "library", "drop edge", "ridge", "outside the plan", "plan row"} <= checks, checks
        assert record["scene_sha"] == suite.scene_sha(folder)
        answers = take_in_answers(folder)
        assert [bool(answer) for answer in answers] == [True, True, True, True, False], answers
        assert "no script.json" in answers[0] and "no suite.json" in answers[1] and "failed" in answers[2] \
            and "another scene" in answers[3], answers
        return
    if scene == "take in":
        refused, held = taken_in_with_pieces(tmp_path, monkeypatch)
        assert "no ready.json" in str(refused) and held is True, (refused, held)
        return
    folder = laid_place(tmp_path, SCENES[scene])
    assert told(judged(folder, scene, plan), FLOOR_CHECKS + ("plan row", "relation", "held", "area joins", "backdrop")) \
        == expected
