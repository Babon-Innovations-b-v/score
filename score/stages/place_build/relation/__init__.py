"""Placing by relation (#248, PRD #243; owner 2026-11-30: pieces placed by relations from the plan, never raw
coordinates): the batch step `place` lays a library entry by what it stands in relation to, works out its exact pose
from the target's laid geometry (or the taken-in plan), and refuses a relation it cannot meet, naming why.

    place(folder, name, address, relation, target, ...) -> {"name", "relation", "target", "at", ...}

The relations, each with what its target is and how the pose is found:

    on       a laid object: stood at rest on its top (or its `level`-th surface that looks up: a shelf) over `spot`
             (x, z; its box's middle by default), ready.placed_on; refused when the piece's middle is off its top
    in       a laid object (a room, a cabinet): stood on its lowest level under `spot`, else on the floor there, and
             refused when the piece sticks out of the target's box
    against  a laid object (a wall, a holder's side): turned with its front away from the target, `height` metres
             over the floor (its middle at holders.EYE_MOUNT by default) on its `side` (N, E, S or W, holders.FACES,
             or a heading in degrees, 0 toward +z and 90 toward +x, for a wall round a curve;
             by default the side toward the plan floor's middle, else toward the scene's middle: holders.side_toward)
             and slid straight on until its back touches (ready.mounted: role mount, support wall:<target>)
    hung     a laid object (a ceiling, a roof, a run): its top at the target's underside straight over `spot`
             (role mount, support the target); refused when the target is over no part of it
    along    a laid object or a plan item: copies `<name>_<k>` spaced along the target's long side, `count` of them
             or `every` metres apart (the piece's own length and holders.PIECE_GAP by default), each placed by `each`
             (on, by default; hung under a run, against its `side`, floor along a plan item)
    doorway  a recorded doorway (place.json `doorways`, a kit piece's or the stair core's; the taken-in plan's by
             name): the leaf or frame at its middle on its sill, its front turned inward; refused when it is wider or
             taller than the opening, or leaves more than FIT of it open across
    floor    a plan item or plan row (the taken-in plan.json): stood on the walked floor at the item's middle (or at
             `spot`, refused outside the item's box), turned to the item's facing

A relation's name may also be the plan side's (score/review/holders' relation kinds: top, within, face, wall, edge,
ceiling, ramp; HOLDERS_KINDS; its `in`, an opening, is laid as `doorway`), so a kept relation is laid as its plan
says. A target that names a plan row (score:plan_row) finds the object laid from it. Every placed piece carries `score:relation` ("<relation> <target>")
and, when it came from a plan or inventory row, `score:plan_row`; `put` marks what it lays `put` (a hand pose: the
first structure, the ground), so a check can tell the two apart. A piece the relation refuses, or one that then
lies in another object by more than ready.TOLERANCE (the target left out), is taken out again: a refused place
leaves nothing.
"""
import pathlib

import numpy as np
from pxr import Sdf

from score.stages import place_build

RELATIONS = ("on", "in", "against", "hung", "along", "doorway", "floor")
# The plan side's relation kinds (score/review/holders) as the relation the step lays them by; its `in` (a door or
# window in a plan opening) is this step's `doorway`, never its `in` (inside a target's volume), so it is named so.
HOLDERS_KINDS = {"top": "on", "within": "in", "face": "against", "wall": "against", "edge": "against",
                 "ceiling": "hung", "ramp": "floor"}
ALONG_EACH = ("on", "hung", "against", "floor")  # how each copy of an `along` is placed
RELATION = "score:relation"  # "<relation> <target>" on a piece placed by relation, "put" on one laid by hand
PLAN_ROW = "score:plan_row"  # the plan or inventory row a piece was placed for
START_OFF = 0.5  # metres a piece set against a target starts clear of its side, before it slides on to touch it
START_OVER = 0.02  # metres over its target's top a piece set `on` it starts, before it comes down to rest
FIT = 0.05  # metres a doorway's leaf may be wider or taller than its opening, or leave of it open across


def place(folder, name, address, relation, target, spot=None, side=None, height=None, level=None, every=None,
          count=None, each="on", turn=None, scale=(1.0, 1.0, 1.0), row=None, role=None):
    """The library entry `address` laid as Objects/<name> in its `relation` to `target` (see the module's docstring);
    its answer as `put`'s with the relation, the target and the spot it was laid at. Refused, nothing left laid, when
    the relation is unknown, its target missing, or the relation cannot be met."""
    relation = HOLDERS_KINDS.get(relation, relation)
    if relation not in RELATIONS:
        raise place_build.Refused(f"no relation {relation!r} (relations are {', '.join(RELATIONS)})")
    if relation == "along":
        return along(folder, name, address, target, side, height, level, every, count, each, turn, scale, row,
                     role)
    stage, place_name = place_build.opened(folder)
    found = target_of(folder, stage, place_name, relation, target)
    laid = place_build.put(folder, name, address, at=found["start"], turn=turn or (0.0, 0.0, 0.0), scale=scale,
                           role=role)
    stage, place_name = place_build.opened(folder)
    try:
        if turn is None:
            facing(stage, place_name, name, laid["address"], found, relation, side)
        at = POSES[relation](stage, place_name, name, found, spot, side, height, level)
        clear_of_others(stage, place_name, name, found.get("object"))
    except place_build.Refused:
        place_build.remove(folder, name)
        raise
    marked(stage.GetPrimAtPath(f"/{place_name}/Objects/{name}"), f"{relation} {target}", row or found.get("row"))
    place_build.saved(stage)
    held = place_build.file_doorways(pathlib.Path(folder) / laid["usd"])
    if held:  # its doorways where it now stands: `put` recorded them at the start pose it was moved from
        place_build.recorded_doorways(folder, name, place_build.laid_doorways(
            stage.GetPrimAtPath(f"/{place_name}/Objects/{name}"), held))
    return {**laid, "relation": relation, "target": target, "at": [round(float(value), 4) for value in at]}


# --- the target ---------------------------------------------------------------------------------------------------

def target_of(folder, stage, place_name, relation, target):
    """What `target` is to `relation`: {"object": a laid object's name} (the one laid for a plan row, when `target`
    names that row), {"doorway": a recorded doorway} or {"item": a plan item, "row": its row}, with `start`, the spot
    the piece is first laid at (the target's middle). Refused when the relation's kind of target is not found."""
    if relation == "doorway":
        doorway = doorway_of(folder, target)
        return {"doorway": doorway, "start": list(doorway["middle"]), "row": None}
    if relation == "floor":
        item, row = plan_item(folder, target)
        x0, z0, x1, z1 = item["box"]
        return {"item": item, "row": row, "start": [(x0 + x1) / 2.0, 0.0, (z0 + z1) / 2.0]}
    named = object_named(stage, place_name, target)
    if named is None:
        raise place_build.Refused(f"no laid object {target} (nor one laid for a plan row {target}) to place {relation}")
    low, high = world_box(stage, place_name, named)
    from score.stages.place_build import plan_fit
    plan = plan_fit.plan_of(folder)
    toward = plan_fit.middle_of(plan).tolist() if plan else [0.0, 0.0]
    return {"object": named, "row": None, "start": list((low + high) / 2.0), "toward": toward}


def object_named(stage, place_name, target):
    """The laid object called `target`, else the one laid for the plan row `target` (score:plan_row); None."""
    objects = stage.GetPrimAtPath(f"/{place_name}/Objects")
    if objects.GetChild(target):
        return target
    laid_for = [prim.GetName() for prim in objects.GetChildren()
                if prim.HasAttribute(PLAN_ROW) and prim.GetAttribute(PLAN_ROW).Get() == target]
    if len(laid_for) > 1:
        raise place_build.Refused(f"plan row {target} is laid as {', '.join(laid_for)}: name the one meant")
    return laid_for[0] if laid_for else None


def doorway_of(folder, target):
    """The recorded doorway `target`: place.json's (a kit piece's, the stair core's) or the taken-in plan's by name."""
    from score.stages.place_build import plan_fit
    recorded = place_build.record_of(folder).get("doorways") or {}
    if target in recorded:
        return recorded[target]
    planned = {doorway["name"]: doorway for doorway in (plan_fit.plan_of(folder) or {}).get("doorways", [])}
    if target in planned:
        return planned[target]
    raise place_build.Refused(f"no recorded doorway {target} (place.json doorways or the plan's)")


def plan_item(folder, target):
    """The taken-in plan's item named `target`, or the one making the row `target`; (item, row)."""
    from score.stages.place_build import plan_fit
    plan = plan_fit.plan_of(folder)
    if plan is None:
        raise place_build.Refused("no plan: take the place's plan in first (plan <folder> <plan.json>)")
    for item in plan.get("items", []):
        if item["name"] == target:
            return item, (item.get("rows") or [None])[0]
        if target in (item.get("rows") or []):
            return item, target
    raise place_build.Refused(f"the plan holds no item or row {target}")


def world_box(stage, place_name, name):
    """The laid object's world box (low, high), from its drawn shapes."""
    from pxr import Usd, UsdGeom
    box = UsdGeom.BBoxCache(Usd.TimeCode.Default(), [UsdGeom.Tokens.default_, UsdGeom.Tokens.render]) \
        .ComputeWorldBound(stage.GetPrimAtPath(f"/{place_name}/Objects/{name}")).ComputeAlignedRange()
    return np.array(box.GetMin(), dtype=float), np.array(box.GetMax(), dtype=float)


def plan_box(name, low, high):
    """A world box (low, high) as a plan-side item (holders: name, x, z, wide, deep)."""
    return [name, float(low[0]), float(low[2]), float(high[0] - low[0]), float(high[2] - low[2])]


# --- turning and moving -------------------------------------------------------------------------------------------

def facing(stage, place_name, name, address, found, relation, side):
    """The piece turned about up so its front (its record's usd.front, +z when it says none) looks where its relation
    says: away from what it stands against, into the place through a doorway, its plan item's facing on the floor;
    unturned otherwise."""
    from score.review import holders
    from score.stages.place_build import plan_fit
    way = None
    if relation == "against":
        way = side_way(stage, place_name, found, side)
    elif relation == "doorway":
        way = np.asarray(found["doorway"]["inward"], dtype=float)[[0, 2]]
    elif relation == "floor" and found["item"].get("facing") in holders.FACES:
        way = np.asarray(holders.FACES[found["item"]["facing"]])
    if way is None:
        return
    front = place_build.front_of(place_build.entry_of(address))
    front = (0.0, 1.0) if front is None else (float(front[0]), float(front[2]))
    prim = stage.GetPrimAtPath(f"/{place_name}/Objects/{name}")
    at, _, scale = place_build.pose_of(prim)
    place_build.posed(prim, at, [0.0, plan_fit.yaw_to(front, (float(way[0]), float(way[1]))), 0.0], scale)


def side_way(stage, place_name, found, side):
    """The way (x, z) from the target out to the side a piece stands against: `side` (holders.FACES, or a heading in
    degrees, 0 toward +z and 90 toward +x: a porthole on a round cabin's wall), else the target's side toward the plan
    floor's middle, else toward the scene's middle (holders.side_toward)."""
    from score.review import holders
    if isinstance(side, (int, float)) and not isinstance(side, bool):  # a heading: a wall round a curve
        return np.array([np.sin(np.radians(side)), np.cos(np.radians(side))])
    if side is not None:
        if side not in holders.FACES:
            raise place_build.Refused(f"a side is {', '.join(holders.FACES)}, not {side}")
        return np.asarray(holders.FACES[side])
    low, high = world_box(stage, place_name, found["object"])
    toward = found.get("toward", (0.0, 0.0))
    chosen = holders.side_toward(["toward", toward[0], toward[1], 0.0, 0.0], plan_box(found["object"], low, high))
    if chosen is None:
        raise place_build.Refused(f"{found['object']}'s middle gives no side to stand against: name its side")
    return np.asarray(holders.FACES[chosen])


def moved_to(stage, place_name, name, spot):
    """The piece moved so its box's middle stands over `spot` (x, z); its new pose."""
    prim = stage.GetPrimAtPath(f"/{place_name}/Objects/{name}")
    at, turn, scale = place_build.pose_of(prim)
    low, high = world_box(stage, place_name, name)
    middle = (low + high) / 2.0
    at = [at[0] + spot[0] - middle[0], at[1], at[2] + spot[1] - middle[2]]
    place_build.posed(prim, at, turn, scale)
    return at, turn, scale


def target_spot(stage, place_name, target, spot):
    """`spot` (x, z), else the middle of the laid target's box."""
    if spot is not None:
        return [float(spot[0]), float(spot[1])]
    low, high = world_box(stage, place_name, target)
    return [float(low[0] + high[0]) / 2.0, float(low[2] + high[2]) / 2.0]


# --- the poses ----------------------------------------------------------------------------------------------------

def on_pose(stage, place_name, name, found, spot, side, height, level):
    """At rest on the target's top (or its `level`-th level) over `spot`; refused off its top."""
    from score.review import holders
    from score.stages.place_build import ready
    target = found["object"]
    at, turn, scale = moved_to(stage, place_name, name, target_spot(stage, place_name, target, spot))
    # started over the target's top, so it comes down onto it, never from inside it (a ground called `floor` is read
    # as any floor under the piece, with no level to lift it to: the capsule's console sank to its deck's joists)
    low, _ = world_box(stage, place_name, name)
    lift = float(world_box(stage, place_name, target)[1][1]) + START_OVER - float(low[1])
    place_build.posed(stage.GetPrimAtPath(f"/{place_name}/Objects/{name}"), [at[0], at[1] + lift, at[2]], turn, scale)
    answer = ready.placed_on(stage, place_name, name, target, level)
    low, high = world_box(stage, place_name, name)
    under_low, under_high = world_box(stage, place_name, target)
    if not holders.inside(plan_box(name, low, high), plan_box(target, under_low, under_high)):
        raise place_build.Refused(f"{name}'s middle stands off {target}'s top: it would not rest on it")
    return answer["at"]


def in_pose(stage, place_name, name, found, spot, side, height, level):
    """On the target's lowest level under `spot`, else on the floor there; refused sticking out of the target."""
    from score.stages.place_build import ready
    target = found["object"]
    moved_to(stage, place_name, name, target_spot(stage, place_name, target, spot))
    try:
        answer = ready.placed_on(stage, place_name, name, target, 0 if level is None else level)
    except place_build.Refused:
        answer = ready.placed_on(stage, place_name, name, "floor")
    low, high = world_box(stage, place_name, name)
    outer_low, outer_high = world_box(stage, place_name, target)
    out = max(float(np.max(outer_low - low)), float(np.max(high - outer_high)))
    if out > ready.TOLERANCE:
        raise place_build.Refused(f"{name} sticks {out * 100:.0f} cm out of {target}: it does not fit in it")
    return answer["at"]


def level_with(stage, place_name, name, target):
    """The piece raised or lowered so its box's middle stands at the target's middle height: where it reads the floor
    under it from, whatever its own origin (a code-built model keeps its kit step's frame, its origin metres off it:
    the capsule's porthole, started 1.3 m over its wall's middle, read the hull's hole sill there as its floor)."""
    prim = stage.GetPrimAtPath(f"/{place_name}/Objects/{name}")
    at, turn, scale = place_build.pose_of(prim)
    low, high = world_box(stage, place_name, name)
    target_low, target_high = world_box(stage, place_name, target)
    rise = float(target_low[1] + target_high[1]) / 2.0 - float(low[1] + high[1]) / 2.0
    place_build.posed(prim, [at[0], at[1] + rise, at[2]], turn, scale)


def against_pose(stage, place_name, name, found, spot, side, height, level):
    """`height` over the floor (its middle at holders.EYE_MOUNT when none), started START_OFF clear of the target's
    side (or at `spot`) and slid straight on until it touches (ready.mounted)."""
    from score.review import holders
    from score.stages.place_build import ready
    target = found["object"]
    way = side_way(stage, place_name, found, side)
    if spot is None:
        low, high = world_box(stage, place_name, target)
        own_low, own_high = world_box(stage, place_name, name)
        reach = float(np.abs(way) @ ((high - low)[[0, 2]] + (own_high - own_low)[[0, 2]])) / 2.0 + START_OFF
        spot = ((low + high) / 2.0)[[0, 2]] + way * reach
    level_with(stage, place_name, name, target)
    pose = moved_to(stage, place_name, name, spot)
    if height is None:
        low, high = world_box(stage, place_name, name)
        height = max(0.0, holders.EYE_MOUNT - float(high[1] - low[1]) / 2.0)
    laid = ready.Place(stage, place_name, laying=True)
    # the side's way when it is known (named, or the start set out along it); a spot with no side named is the
    # piece's own place by the target, so it goes to the target's nearest face at its height (a round silo's side)
    toward = -way if side is not None or spot is None else None
    return ready.mounted(laid, name, target, height, pose, toward=toward)["at"]


def hung_pose(stage, place_name, name, found, spot, side, height, level):
    """Raised straight over `spot` until its surface touches the target's underside (its nearest point under it: a
    lantern's hook under a sloping string, not its top at the string's lowest point over its whole width); refused
    where the target is over none of it."""
    from score.stages.place_build import ready
    target = found["object"]
    at, turn, scale = moved_to(stage, place_name, name, target_spot(stage, place_name, target, spot))
    laid = ready.Place(stage, place_name, laying=True)
    if target not in laid.meshes or laid.meshes[target] is None:
        raise place_build.Refused(f"{target} has no shape to hang {name} from")
    points = ready.surface_samples(laid.meshes[name], 300)
    starts = points.copy()
    starts[:, 1] = laid.meshes[target].bounds[0][1] - 1.0
    where, rays, owners, _ = laid.hits(starts, np.tile([0.0, 1.0, 0.0], (len(starts), 1)), among=[target])
    hit = owners == laid.number[target]
    if not hit.any():
        raise place_build.Refused(f"{target} is over no part of {name}: nothing to hang it from")
    underside = np.full(len(points), np.inf)
    np.minimum.at(underside, rays[hit], where[hit, 1])  # the target's lowest face straight over each point
    spot = [at[0], at[1] + float(np.min(underside - points[:, 1])), at[2]]
    prim = laid.prims[name]
    place_build.posed(prim, spot, turn, scale)
    prim.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("mount")
    prim.CreateAttribute("score:support", Sdf.ValueTypeNames.String).Set(target)
    return spot


def doorway_pose(stage, place_name, name, found, spot, side, height, level):
    """At the doorway's middle, its lowest point on the sill; refused wider or taller than the opening, or leaving
    more than FIT of it open across."""
    doorway = found["doorway"]
    middle = np.asarray(doorway["middle"], dtype=float)
    at, turn, scale = moved_to(stage, place_name, name, middle[[0, 2]])
    low, high = world_box(stage, place_name, name)
    inward = np.abs(np.asarray(doorway["inward"], dtype=float)[[0, 2]])
    across = float(inward[1] * (high - low)[0] + inward[0] * (high - low)[2])
    wide = float(doorway["wide"])
    if across > wide + FIT:
        raise place_build.Refused(f"{name} is {across:.2f} m across, wider than its {wide:.2f} m doorway")
    if across < wide - FIT:
        raise place_build.Refused(f"{name} is {across:.2f} m across and leaves its {wide:.2f} m doorway open")
    sill = float(doorway.get("sill", middle[1]))
    head = doorway.get("head")
    if head is not None and float(high[1] - low[1]) > float(head) - sill + FIT:
        raise place_build.Refused(f"{name} is {high[1] - low[1]:.2f} m tall, taller than its doorway")
    spot = [at[0], at[1] + sill - float(low[1]), at[2]]
    place_build.posed(stage.GetPrimAtPath(f"/{place_name}/Objects/{name}"), spot, turn, scale)
    return spot


def floor_pose(stage, place_name, name, found, spot, side, height, level):
    """At rest on the walked floor at the plan item's middle, or at `spot` inside its box."""
    from score.stages.place_build import ready
    x0, z0, x1, z1 = found["item"]["box"]
    if spot is None:
        spot = [(x0 + x1) / 2.0, (z0 + z1) / 2.0]
    elif not (x0 <= spot[0] <= x1 and z0 <= spot[1] <= z1):
        raise place_build.Refused(f"{spot} lies outside plan item {found['item']['name']}'s box")
    moved_to(stage, place_name, name, spot)
    return ready.placed_on(stage, place_name, name, "floor")["at"]


POSES = {"on": on_pose, "in": in_pose, "against": against_pose, "hung": hung_pose, "doorway": doorway_pose,
         "floor": floor_pose}


# --- what it may not cross ----------------------------------------------------------------------------------------

def clear_of_others(stage, place_name, name, target):
    """Refused when the placed piece lies in another laid object by more than ready.TOLERANCE (its target, and the
    ground or floor it rests on, judged as the check judges them: ready.penetration_faults)."""
    from score.stages.place_build import ready
    laid = ready.Place(stage, place_name, laying=True)
    crossed = [fault for fault in ready.penetration_faults(laid, name) if fault["other"] != target]
    if crossed:
        raise place_build.Refused(f"{name} collides: " + "; ".join(fault["why"] for fault in crossed))


def marked(prim, relation, row):
    """The piece marked with its relation (score:relation) and the plan row it was placed for (score:plan_row)."""
    prim.CreateAttribute(RELATION, Sdf.ValueTypeNames.String).Set(relation)
    if row:
        prim.CreateAttribute(PLAN_ROW, Sdf.ValueTypeNames.String).Set(str(row))


# --- along --------------------------------------------------------------------------------------------------------

def along(folder, name, address, target, side, height, level, every, count, each, turn, scale, row, role):
    """Copies `<name>_<k>` spaced along the target's long side (a laid object's box, or a plan item's for `each`
    floor), `count` of them or `every` metres apart, each placed by `each`; their answers."""
    from score.review import holders
    from score.stages.place_build import plan_fit
    if each not in ALONG_EACH:
        raise place_build.Refused(f"along places each copy {', '.join(ALONG_EACH)}, not {each}")
    named = target
    if each == "floor":
        item, _ = plan_item(folder, target)
        x0, z0, x1, z1 = item["box"]
        low, high = np.array([x0, 0.0, z0]), np.array([x1, 0.0, z1])
    else:
        stage, place_name = place_build.opened(folder)
        named = object_named(stage, place_name, target)
        if named is None:
            raise place_build.Refused(f"no laid object {target} to place copies along")
        low, high = world_box(stage, place_name, named)
    axis = 0 if high[0] - low[0] >= high[2] - low[2] else 2
    options = {"side": side, "height": height, "level": level, "turn": turn, "scale": scale, "row": row, "role": role}
    first = f"{name}_0"
    along_copy(folder, first, address, each, target, named, ((low + high) / 2.0)[[0, 2]], axis, options)
    stage, place_name = place_build.opened(folder)
    own_low, own_high = world_box(stage, place_name, first)
    piece = float(own_high[axis] - own_low[axis])
    span = (float(low[axis]), float(high[axis]))
    if count:
        spots = list(np.linspace(span[0] + piece / 2.0, span[1] - piece / 2.0, int(count))) if count > 1 \
            else [sum(span) / 2.0]
    else:
        spots = plan_fit.runs(span, piece, every or piece + holders.PIECE_GAP)
    place_build.remove(folder, first)
    if not spots:
        raise place_build.Refused(f"no copy of {address} fits along {target}")
    answers = []
    for number, middle in enumerate(spots):
        at = ((low + high) / 2.0)[[0, 2]]
        at[axis // 2] = middle
        answers.append(along_copy(folder, f"{name}_{number}", address, each, target, named, at, axis, options))
    return {"name": name, "relation": "along", "target": target, "each": each, "copies": answers}


def along_copy(folder, name, address, each, target, named, at, axis, options):
    """One copy along a target at `at` (x, z) on its long side, placed by `each`; one placed against it starts
    START_OFF out from its `side` and slides on to touch it."""
    from score.review import holders
    if each != "against":
        return place(folder, name, address, each, target, spot=[float(value) for value in at], **options)
    side = options["side"]
    if side not in holders.FACES:
        raise place_build.Refused(f"copies along {target} against it name its side ({', '.join(holders.FACES)})")
    stage, place_name = place_build.opened(folder)
    low, high = world_box(stage, place_name, named)
    start = np.array(at, dtype=float)
    across = 2 - axis  # the box's other ground axis (x 0, z 2); its index in (x, z) is across // 2
    start[across // 2] = float(((low + high) / 2.0)[across]) + holders.FACES[side][across // 2] * (
        float((high - low)[across]) / 2.0 + START_OFF)
    return place(folder, name, address, "against", target, spot=start.tolist(), **options)
