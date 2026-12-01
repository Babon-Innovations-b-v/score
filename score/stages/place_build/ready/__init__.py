"""Physics ready: everything about a place_build scene that keeps the walkers (sim body, MuJoCo) from walking in it and
pushing its objects, told per object for the placing agent, and the `on` helper that lays an object at rest on a
named support.

    check(folder, settle=True, neighbours=None) -> {counts..., "file": <folder>/ready.json}
    on(folder, name, support, level=None, height=None)
    solids(folder) -> {object: triangles}       what a walker stands on and runs into (sim body's, scene clips' ground)
    route(folder, through) -> (points, length)  a walker's way through spots on the walkers' floor WALKWAY wide
    swing_of(laid, door) -> {hinge, degrees}    how a door marked `score:opens` swings open for the walkers
    slide_of(laid, door) -> {by}                how a door marked `score:move` slide slides open for them

Each object of /<place>/Objects has a role, from its `score:role` where the library lets it (`relabel_allowed`: a
library entry's own role, `library_role`: the role a code-built model states in its file, else read from its name; or
a prop, mount or door for anything but a door), else from what it is: `ground` (a
laid ground or terrain), `shell` and `connector` (the dome shell algorithm's domes and tubes), `door` (a door, hatch or
airlock), `structure` (a wall, bulkhead, frame), `fixed` (a rock bedded in the ground, or `score:fixed`), `mount` (on a
wall: `on ... wall:<object>`), `character` (a person, posed as the renderer poses it: people.py), `light` (a sky dome
laid as an object, `score:kind` light: light the renderer draws, never a solid, so left out of every measure), `prop`
(everything else: it can be pushed) or `scenery` (a solid lying wholly more than GROUND_REACH past every walker's
reach, the box of the people and of the place's plan's floor, with no plan that of everything a walker meets: a far
shore, the horizon's mesas, a skyline's towers; only seen, so left out of every measure, `out_of_reach`). The faults, each with its measure:

- `no collision geometry`: an object with no triangles to collide by.
- `floating`: a prop, fixed piece, structure or door whose lowest points clear what is under them by over TOLERANCE
  (the gap and the support named); `no support`: nothing at all under it; `tips`: its weight (the middle of its
  surface) falls over BALANCE outside what it touches (resting.py's measures); `tilted`: a prop (or a piece the
  library reads as one laid fixed, `stands_level`) whose base (the largest
  flat face of its convex hull looking down, holding its lowest point: a crate's bottom, the face its legs' ends span)
  turns more than TILT degrees off level.
- `penetration`: a sample of an object's surface lies inside another (a ray from the middle of its piece to the
  point crosses the other's surface an odd number of times, an even one when that middle lies inside the other, never
  a HOLLOW shell or connector, whose open walls read a middle inside by noise, and rays from the point every way of
  INSIDE_WAYS cross it an odd number of times; the depth is how far past its last crossing, told past PENETRATION,
  a mount into its own wall past TOLERANCE), or its middle lies
  inside another closed object some of its surface lies inside too, more than ON_SURFACE past its surface (a plate's
  middle in the key seated in its cut-out is no fault; a wall mount's back plate whose middle lies on its wall's face
  touches it); joined structure and a rock bedded in the ground are not faults.
- `door not in an opening`: a door with no wall or shell round its sides and top within FRAME, or a wall straight
  behind it (no opening cut).
- `door does not fit`: seen straight through the door's plane on a FIT_CELL grid, the opening round it (what no wall,
  shell or connector closes within FIT_DEPTH of it, from its threshold up) shows a gap wider than FIT between the
  door's outline and the wall, or the door lies over the wall further than FIT past the opening's edge (a hinge or a
  latch, shorter than HINGE, lies on its jamb): a leaf that is not the opening's shape and size (a rectangular
  door in a round opening, a hatch too small for it). The outline is the door's whole shape, its holes filled: a
  lattice gate's gaps between its bars are the gate's, never the opening's.
- `person floating` / `person sinks`: a person's feet (each foot's lowest skin; a walker's planted, lower foot alone,
  `walks`), or, seated, the seat, more than
  CONTACT over or into what is under them; a person's skin inside another object is `penetration` as above. A crowd
  (a PointInstancer of laid people) is judged copy by copy, each named as the package names it (`<crowd>_<n>`).
- `broken body`: a person's skin torn by its skinning, a missing head, hand or foot, or a height or proportions no
  person has (people.shape_faults).
- `walkway`: the walkers' floor (reach.py's Recast-style spans of every surface, doors open, eroded by half of WALKWAY,
  climbed by the game player's step and needing its height: PLAYER_STEP, PLAYER_HEIGHT)
  does not join both sides of every door, and every shell and connector, in one walkable piece WALKWAY wide. A door
  marked as opening onto a seat (SEAT, place_build.door --seat: a crew capsule's hatch, climbed through into the pilot's
  seat, no corridor behind it) needs that seat within SEAT_REACH of its side nearer the seat, not floor there; its
  other side is a walkway target as any door's. Every spot an object marks `score:ways` (a switchback's foot and each
  level's landing, place_build.kit) is one too, so a stair that cannot be climbed end to end is told.
- `connector`: a tube whose end ring stays over JOIN from every other shell or structure, or that has no walkable floor
  along its length.
- `unstable`: let go in MuJoCo (settle_mujoco.py, in the physics trial's Python), it moves over SETTLE_MOVE or turns
  over SETTLE_TURN.

The check holds no more than MEMORY: before the walkers' floor and the settle it works out what they need (the walkers'
grid a cell at a time, its spans, the settle's models side by side) and, when that and what it holds already would pass
MEMORY, refuses with what needs it, never freezing the machine (the Hong Kong square, 2026-11-19: a walkers' grid
1.6 km across ran the check to 33 GB). The settle runs as many models side by side as fit.

Beside the physics, ready.json's `finishes` holds every object whose shown finish is not the library's (finished/:
no material, its model's own paint no library surface made, a look naming no library surface, one surface over a
model's painted parts); and `shapes` every made object whose shape reads wrong (shapes/: a pipe that swells along
its run, a hard thing with too few flat faces), each for a remake; and `plan` every way the place strays from its
plan (plan_fit/: a room bigger than its plan, a plan item missing, stood in for by blocks or at the wrong scale, a wall
dressing the plan names left bare; null when no plan was taken in). The place is ready only with none of them.
"""
import ast
import collections.abc
import contextlib
import ctypes
import ctypes.util
import gc
import json
import os
import pathlib
import re
import subprocess
import sys
import time

import numpy as np
import trimesh
from scipy import ndimage
from scipy.spatial import ConvexHull, QhullError
from pxr import Gf, Sdf, Tf, Usd, UsdGeom, UsdPhysics

from score.stages import place_build

from score.stages.place_build import finished, plan_fit, shapes
from score.stages.place_build.ready import people

REPO = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "tools/usd"))
import physics as usd_physics  # noqa: E402  (tools/usd/physics.py: an adopted asset's own physics, #155)
import reach  # noqa: E402
import resting  # noqa: E402

TOLERANCE = resting.TOLERANCE  # metres off a support that still rests
PENETRATION = 0.01  # metres one object's surface may lie inside another's (#244: 3 cm was more than a switch is deep,
# so toggles sunk in their labels passed); a mount into its own wall (`score:support` wall:<it>) keeps TOLERANCE
PLAYER_STEP = 0.32  # metres the game's player climbs (2099 game/player/Walker.cs StepHeight): the walkers' knee (#246)
PLAYER_HEIGHT = 1.8  # metres of room the game's player needs over its floor (2099 game/player/walker.tscn capsule)
PLAYER_RADIUS = 0.3  # metres: the game's player capsule's radius (walker.tscn)
BALANCE = resting.BALANCE
RAY_START = 0.1  # rays down start this far over each point, so a point bedded a little still finds its support's top
SEAM_REACH = 0.05  # metres round a middle a floor is read at when none is under it: two blocks' chamfers
# (dome_shell.BEVEL, 2 cm each) and the gap between them
FOOT = 300  # how many of an object's lowest points look down for its support
BASE_ANGLE = 30.0  # degrees off straight down a face of an object's hull may look and still be its base (`base_of`)
BASE_SHARE = 0.3  # of its foot's box an object's base covers at least, else it has none (a round bottom)
BASE_SLICE = 0.1  # of its height over its lowest point an object's foot reaches (`base_of`)
TILT = 2.0  # degrees a prop's base may turn off level before it stands at a wrong angle (`tilt_faults`)
SAMPLES = 500  # how many points of an object's surface are tested for lying inside another
MOUNT_SAMPLES = 1000  # points of a mount's surface whose nearest to its wall is its gap (200 read a street lantern
# touching its string, 7 mm off, as hanging 3.1 cm off it: 2099 #161)
PIECE = 0.01  # a connected part with less of an object's surface is no piece of its own (its middle unused)
INSIDE_WAYS = ((0.37, 0.81, 0.45), (-0.52, 0.29, -0.8), (0.61, -0.55, -0.57), (-0.48, -0.66, 0.58))  # odd ways,
# off any axis and in no one half-space (every plane has one leaving it by 15 degrees or more), so a shell open on one
# side (a counter's open bottom) has a way out of it: three upward ways read a counter under its hob inside it (#238)
ON_SURFACE = 0.001  # metres from another's surface a piece's middle lies on it, not inside (a ray from a point on a
# face counts that face or not; 2099's street read 11 wall mounts flush on their wall inside it, #238)
MAX_SPLIT = 200_000  # an object with more faces is taken whole, not split into its pieces
FRAME = 0.3  # how far past a door's edge its wall must be (metres)
GROUND_REACH = 20.0  # metres of ground kept round the laid objects (a walker's stroll past the place's edge)
WALKWAY = 0.9  # the narrowest way the walkers need (owner's brief, 2026-11-16: at least 0.9 m)
ERODED = int((WALKWAY / reach.CELL - 1) // 2)  # cells taken off each side of a way, so one WALKWAY wide keeps one
INPUT = "place-build"  # the input a sim body or scene clips run takes a place_build scene's folder by
ROUND = 0.6  # metres before and after a route's corner its turn starts and ends (at most a third of either leg)
TURN_POINTS = 7  # points along a corner's turn
JOIN = 0.3  # how near a connector's end ring must come to the structure it joins (metres)
CONNECTOR_STEP = 0.25  # a connector's floor is looked for this often along it (metres)
FIT = 0.05  # metres a door's outline may stand off its opening's edge, or lie over the wall past it
FIT_CELL = 0.02  # metres between the rays read through a door's plane
FIT_DEPTH = 0.5  # metres before and behind a door's plane where a wall closes its opening
HINGE = 0.25  # metres: what juts from a door's edge on a shorter stretch (a hinge, a latch) may lie on its jamb
OPENS = "score:opens"  # a door's mark: it swings open for the walkers; a door without it stays shut, a solid
MOVE = "score:move"  # how a door opens (place_build.MOVES): on a hinge at an edge (none given), or slid aside
SWING = 90.0  # degrees an opening door's leaf turns about its hinge
ROOM = 1.0  # metres of room round an open leaf past which more room is no better a swing
CONTACT = 0.01  # metres a person's foot or seat may stand off, or sink into, what is under it
SETTLE_MOVE = 0.05  # metres
SEES = 40.0  # metres a ray from the walkers' floor goes meeting nothing before it is taken to see the outside (at
# least; across a bigger building, its box's diagonal: `sight`)
COVER = 12.0  # metres over a floor point a roof, slab or flight must stand for the point to be inside
ROOFED = 0.05  # an inside place with less of its walkers' floor under a roof, slab or flight has none (#128,
# 2026-11-20: roofless engineroom@1 0.01; built closed: hangar 0.15, shiplock 0.17, stairwell 0.29, engineroom 0.33,
# their plazas and roof tops counted)
BUILT = ("structure", "shell", "connector")  # what an outside place's rooms are rooms of: never a model's own hollow
INSIDE_SHARE = 0.6  # a covered point whose rays meet something at least this often is inside (under an awning, less)
DOOR_REACH = 4.0  # metres round a door's leaf and its width where its swing or slide is judged (door_window)
LOOK_HEIGHTS = (0.5, 1.6)  # metres over the walkers' floor the looks start (a child's, a grown walker's eyes)
LOOK_STRIDE = 0.5  # metres between the floor points looked from
LOOK_AZIMUTHS = 16  # ways round a point
LOOK_ELEVATIONS = (0.0, 20.0, 45.0, 70.0)  # degrees up of each ring of ways
SHOWN_OPEN = 12  # at most this many of a place's open looks are listed (the rest counted)
SETTLE_TURN = 8.0  # degrees
CAST_AT_ONCE = 2 ** 15  # rays a query casts at once, each batch against the faces its own box meets (2099's square,
# 2026-11-22: its looks, cast all at once against the whole plaza's faces, held past 12 GB)
COLLECTED = 200_000  # faces of a cast past which its ray structure is collected at once (`cast`)
CACHE_ROOM = 2 * 2 ** 30  # bytes the measures' caches (each mesh's trimesh cache: its triangles, trees; the face
# boxes) may hold past the place's own solids before they are let go (Place.forget): 2099's street, 79 million made
# faces, held 17.6 GB of them by its walkers' floor, though its solids were 4.7 GB (2026-11-28)
KEPT_ROOM = 2 * 2 ** 30  # bytes of meshes a batch keeps from step to step (Kept), the least lately read let go past
# it: 2099's street, 355 models of about 20 MB each kept, held past 20 GB (2026-11-30)
CASTER_BYTES = 700  # bytes a kept Caster holds a face: 396 measured with embree's structure, 686 with the exact one's
FACES_AT_ONCE = 2_000_000  # faces one ray structure is built over at most, a larger cast taken a part at a time
# (2099 pad, 2026-11-28: its made poles and legs, ~500k faces each, 19.8 million in all, met by one far look, built
# one structure past 20 GB)
RAYS = 32  # rays the exact intersector casts at once (each holds every face its box meets: 30 000 in the hangar)
PAST = 1e-3  # metres past a ray's last kept hit embree is asked again whether it meets anything more
NEAR = 0.15  # how far past a loose object's hull its statics reach in the settle (metres)
HULL_CHUNK = 100_000  # triangles weighed against a hull's planes at once (about 40 MB with 16 planes)
ROLES = ("ground", "shell", "connector", "door", "structure", "fixed", "mount", "character", "light", "prop",
         "scenery")
UNSOLID = ("character", "light")  # roles that are no solid of their own (a person is posed apart: people.py)
REACHED = ("shell", "connector", "door", "structure", "mount", "prop")  # what a walker meets, besides the people
SCENERY = ("ground", "fixed")  # what never moves, so beyond every walker's reach it is only seen (far scenery)
DOOR_WORDS = ("door", "hatch", "airlock")
INWARD_LEAST = 0.5  # metres a structure's middle stands off a door's plane for the door to be set in it
LEVEL_RAYS = 5
CROUCH = "score:crouch"  # a door's mark: a hatch the walkers cross crouching (place_build.door --crouch)
CROUCH_HEAD = 1.0  # metres of room over a crouching walker's floor
CROUCH_KNEE = 0.45  # metres a crouching walker steps up over a hatch's sill
SEAT = "score:seat"  # a door's mark: the seat it opens onto, climbed into through it (place_build.door --seat)
WAYS = "score:ways"  # an object's mark: the spots a walker must get to on it, in its own frame (place_build.kit: a
# switchback's foot and its levels' landings, launch_kit.ways), each a walkway target
SEATED_EYE = 1.15  # metres over the floor under a seat a seated walker's eyes stand (a seated adult's)
SEAT_REACH = 0.6  # metres from a seat-entry door's seat-side spot (a body's depth through it) to its seat's surface
HATCH_REACH = 0.6  # metres either side of a hatch's plane the crouch lasts  # rays a side over an object's footprint that find the levels of the support under it
STRUCTURE_WORDS = ("wall", "bulkhead", "partition", "frame", "fence")
CONNECTOR_WORDS = ("tube", "tunnel", "corridor", "connector")
BEDDED_WORDS = ("rock", "boulder", "stone")
RAILING_WORDS = ("railing", "balustrade", "handrail")  # a railing is fixed to the deck it guards, never a loose prop
# let go to tip (2099's flat r13, 2026-12-01: its balcony's glass railing, settled as a prop, moved 72 cm and turned 89
# degrees off the balcony's edge)
ROOTED_WORDS = ("tree", "palm", "pole")  # a tree stands rooted in the ground and a pole is set in its paving, fixed as
# a rock lies bedded: never a loose prop let go to tip (2099's square, 2026-12-01: its palms, settled as props, leaned 3
# degrees on their trunks' feet; its lantern poles, 7 m tall on a 0.6 m foot with the strings' lanterns on their arms,
# fell 0.5 m), and set `on` its support its foot's whole relief down in it (`placed_on`)
SUPPORTED = ("prop", "fixed", "structure", "door")
JUDGED_INSIDE = ("prop", "fixed", "structure", "door", "mount")
HOLLOW = ("shell", "connector")  # walls round a room, laid as open meshes: no piece's middle is told inside them
SETTLE_ENV = pathlib.Path(os.environ.get("PROPS_HOME", pathlib.Path.home() / ".farm-factory-props")) / "envs/newton_env"
SETTLE_SCRIPT = pathlib.Path(__file__).resolve().parent / "settle_mujoco.py"
MEMORY_FLOOR = 8 * 2 ** 30  # bytes the check may hold with no cap of its own, the settle's models included
MEMORY_RUNTIME = 2 * 2 ** 30  # bytes of a capped process kept for its own runtime past the check's measures


def memory_budget(cgroups=pathlib.Path("/proc/self/cgroup"), root=pathlib.Path("/sys/fs/cgroup")):
    """Bytes the check may hold: the memory cap its process runs under (a systemd scope's memory.max) less
    MEMORY_RUNTIME, never under MEMORY_FLOOR; MEMORY_FLOOR when it runs uncapped (2099's square, 2026-11-28: its
    walkers' grid needed 8.1 GB in a run capped at 30 GB and was refused at the old fixed 8 GB)."""
    try:
        own = next(line[3:] for line in cgroups.read_text().splitlines() if line.startswith("0::"))
        cap = (root / own.lstrip("/") / "memory.max").read_text().strip()
    except (OSError, StopIteration):
        return MEMORY_FLOOR
    return MEMORY_FLOOR if cap == "max" else max(MEMORY_FLOOR, int(cap) - MEMORY_RUNTIME)


MEMORY = memory_budget()  # bytes the check may hold, the settle's models included
SPAN_BYTES = 200  # bytes the walkers' floor holds a span (or a cell of its grid): 160 measured on a flat 120 m floor
FLOOR_BYTES = 24  # bytes a floor height kept while the walkers' floor is read (sorted with what it joins)
CHUNK_BYTES = 150 * reach.CHUNK  # what one chunk of a surface's points holds while it is read
BOX_BYTES = 48  # bytes a face's box holds (its low and high corners, float64), kept per object by faces_meeting
PAIRS = 2 ** 20  # point and face pairs nearest_to_surface weighs at once (about 400 MB with its arrays)
PLATE_BYTES = 16 * 1024  # bytes a static triangle's plate holds in a settle model (15 KB measured at 2,000 and 20,000)
SETTLE_POOL = 8  # settle models side by side at most
TOLD_EVERY = 60.0  # seconds between the check's progress lines in a stage over many objects (`told`)


# --- the memory budget ------------------------------------------------------------------------------------------

def in_use():
    """Bytes this process holds now (its resident set)."""
    return int(pathlib.Path("/proc/self/statm").read_text().split()[1]) * os.sysconf("SC_PAGE_SIZE")


def told(stage, done=None, total=None):
    """One progress line on stderr: the check's stage, the objects it has done of `total`, the memory it holds and the
    time, so a long check is never silent and its stages' times read from its log (2099's square, 2026-11-29: two hours with no word of where it stood)."""
    count = "" if done is None else f" {done}/{total} objects" if total is not None else f" {done} objects"
    print(f"check: {stage}{count}, rss {in_use() / 2 ** 30:.1f} GB, {time.strftime('%H:%M:%S')}", file=sys.stderr,
          flush=True)


LIBC = ctypes.CDLL(ctypes.util.find_library("c"))


def trimmed():
    """The heap's freed pages handed back to the system (glibc's malloc_trim; none where the C library lacks it), so
    the resident set `in_use` reads is what is held, not what was freed (2099's square, 2026-11-30: 16 GB read at the
    settle after the people's and looks' caches were let go)."""
    if hasattr(LIBC, "malloc_trim"):
        LIBC.malloc_trim(0)


def within_memory(needed, what):
    """Refuses (place_build.Refused) when `needed` more bytes for `what` would take the check past MEMORY."""
    held = in_use()
    if held + needed > MEMORY:
        raise place_build.Refused(f"the physics check would pass its memory budget of {MEMORY / 2 ** 30:.1f} GB: "
                                  f"{what} needs about {needed / 2 ** 30:.1f} GB more, and it holds "
                                  f"{held / 2 ** 30:.1f} GB")


# --- the scene as solids ----------------------------------------------------------------------------------------

def fans(counts, indices):
    """A mesh's faces (`counts` corners each, `indices` in a row) as triangles fanned from each face's first corner,
    in face order (worked out in arrays: a corner at a time took 12 of a 21 s Place over the street's 102 objects)."""
    counts = np.asarray(counts, dtype=np.int64)
    indices = np.asarray(indices, dtype=np.int64)
    fanned = np.maximum(counts - 2, 0)  # triangles each face fans into
    face = np.repeat(np.arange(len(counts)), fanned)
    first = (np.cumsum(counts) - counts)[face]  # each triangle's face's first corner, in `indices`
    corner = np.arange(int(fanned.sum())) - np.repeat(np.cumsum(fanned) - fanned, fanned) + 1
    return np.stack([indices[first], indices[first + corner], indices[first + corner + 1]], axis=1).reshape(-1, 3)


def gprim_triangles(prim):
    """A drawn Mesh or Cube's points in its own frame and its triangles; None for any other prim."""
    if prim.IsA(UsdGeom.Mesh):
        mesh = UsdGeom.Mesh(prim)
        points = mesh.GetPointsAttr().Get()
        if not points:
            return None
        return np.asarray(points, dtype=np.float64), fans(mesh.GetFaceVertexCountsAttr().Get(),
                                                           mesh.GetFaceVertexIndicesAttr().Get())
    if prim.IsA(UsdGeom.Cube):
        box = trimesh.creation.box([UsdGeom.Cube(prim).GetSizeAttr().Get()] * 3)
        return np.asarray(box.vertices), np.asarray(box.faces)
    return None


def solid_of(prim):
    """Every drawn mesh and cube under an object, inside its instances too (an adopted SimReady model lays its shapes
    under an instanceable prim, #155), in the scene's frame, as one mesh; None when it has none."""
    pieces = []
    for inside in Usd.PrimRange(prim, Usd.TraverseInstanceProxies()):
        imageable = UsdGeom.Imageable(inside)
        if not imageable or imageable.ComputeVisibility() == UsdGeom.Tokens.invisible \
                or imageable.ComputePurpose() not in (UsdGeom.Tokens.default_, UsdGeom.Tokens.render):
            continue
        found = gprim_triangles(inside)
        if found is None or not len(found[1]):
            continue
        matrix = np.asarray(UsdGeom.Xformable(inside).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
        pieces.append(trimesh.Trimesh(found[0] @ matrix[:3, :3] + matrix[3, :3], found[1], process=False))
    return trimesh.util.concatenate(pieces) if pieces else None


def text_of(prim, name):
    attribute = prim.GetAttribute(name)
    return attribute.Get() if attribute and attribute.HasValue() else None


def library_name(address):
    """A library address's own name, without its kind, its place (`<name>.<place>`) and its version: the words a
    role is read from (#154: model/pilot_console_1.airlock@1 read as a door by its place's name)."""
    entry = str(address or "").split("/", 1)[-1].split("@", 1)[0]
    return entry.split(".", 1)[0]


RELABELS = ("prop", "mount", "door")  # what a step may call an entry the library reads as anything but a door: each is
# judged by its own measure (a prop tipping and tilting, a mount touching its wall, a door in its wall) and none may
# sink or skip the penetration check; never fixed or structure unless the library reads it so, as those may sink any
# depth and are spared tipping (#242: props laid fixed, the pad's base door relabelled mount)
DOOR_PARTS = ("knob", "handle", "lever", "peephole", "mat", "canopy", "frame", "ramp", "strip", "lamp", "light",
              "window", "grille", "sign", "intercom", "bell", "plate", "hinge", "latch")  # a door's fitting, never its
# leaf (a hatch's hinge arm and its dogs' latches stand on the hatch's frame, #250)


def name_words(address):
    """A library address's own name (`library_name`) as its words: split at every mark, a plural read as its
    singular (latches a latch, hinges a hinge), numbers and its maker (trellis) left out, so an outdoor unit holds no
    door and a framed menu no frame."""
    words = [word for word in re.split(r"[^a-z]+", library_name(address).lower()) if word and word != "trellis"]
    return {word[:-2] if word.endswith(("ches", "shes", "xes")) else word[:-1] if word.endswith("s") and len(word) > 3
            else word for word in words}


MADE_ROLE = "score:made_role"  # the role a code-built library model states on its own file's default prim
MADE_ROLES = ("structure", "door", "fixed", "mount", "prop")  # (hardware/code.py: a kit piece, a dome, blocks)


def stated_role(prim):
    """The role a code-built library model states in its own file (MADE_ROLE on its default prim, written by
    hardware/code.py), None when it states none; an opinion the scene's own layers write on the laid object never
    counts (a step cannot state a role for the library)."""
    attribute = prim.GetAttribute(MADE_ROLE)
    if not attribute:
        return None
    scene = prim.GetStage().GetLayerStack()
    own = [spec for spec in attribute.GetPropertyStack(Usd.TimeCode.Default()) if spec.layer not in scene]
    value = own[0].default if own else None
    return value if value in MADE_ROLES else None


def file_role(path):
    """The role the USD file at `path` states for itself (MADE_ROLE on its default prim), None when it states none."""
    layer = Sdf.Layer.FindOrOpen(str(path))
    spec = layer.GetPrimAtPath(f"/{layer.defaultPrim}") if layer and layer.defaultPrim else None
    held = spec.attributes.get(MADE_ROLE) if spec else None
    value = held.default if held else None
    return value if value in MADE_ROLES else None


def library_role(kind, address, stated=None):
    """The role the library gives an entry laid from it (#242): the role a code-built model states in its own file
    (`stated`, MADE_ROLES), else from its kind and its address's own name's words (`name_words`; a door's fitting,
    DOOR_PARTS, no door), never from the name or mark the laying agent gives it; None for no library entry or a piece
    made in code (kind algorithm, an effect, a place), whose role its step's own list gives (place_build.BLOCK_ROLES,
    PIPE_ROLES, a dome's)."""
    if not address or kind in (None, "algorithm", "effect", "place"):
        return None
    if kind == "model" and stated in MADE_ROLES:
        return stated
    if kind in ("character", "light"):
        return kind
    words = name_words(address)
    if words & set(DOOR_WORDS) and not words & set(DOOR_PARTS):
        return "door"
    if words & set(STRUCTURE_WORDS):
        return "structure"
    return "fixed" if words & set(BEDDED_WORDS + ROOTED_WORDS + RAILING_WORDS) else "prop"


def relabel_allowed(own, given):
    """Whether a step may call an entry the library reads as `own` a `given`: the library's own role, or one of
    RELABELS for anything but a door; anything for a piece the library gives no role."""
    return own is None or given == own or (own != "door" and given in RELABELS)


def role_refused(name, kind, address, given, stated=None):
    """Why a step may not call the laid entry `name` (of `kind`, from `address`, its file stating `stated`) a `given`;
    None when it may."""
    own = library_role(kind, address, stated)
    if not given or relabel_allowed(own, given):
        return None
    other = "" if own == "door" else f" or as a {', '.join(RELABELS)}"
    return f"{name}: the library reads {address} as a {own}, the step calls it a {given}; lay it with no role{other}"


def role_of(prim):
    """An object's role (ROLES): its `score:role` where the library allows it (`relabel_allowed`), else read from its
    marks and kind, for a library entry from its address alone (`library_role`), for anything else from its name."""
    kind = text_of(prim, "score:kind")
    own = library_role(kind, text_of(prim, "score:library"), stated_role(prim))
    given = text_of(prim, "score:role")
    if given and relabel_allowed(own, given):
        return given
    if text_of(prim, "score:ground"):
        return "ground"
    words = f"{prim.GetName()} {library_name(text_of(prim, 'score:library'))}".lower()
    if kind in ("character", "light"):
        return kind
    if kind == "algorithm":
        tube = "tube_" in str(prim.GetMetadata("references")) or any(word in words for word in CONNECTOR_WORDS)
        return "connector" if tube else "shell"
    if own is not None:  # an inventory row's fixed piece (tools/usd/export.py) stays fixed
        return "fixed" if own == "prop" and text_of(prim, "score:fixed") else own
    if any(word in words for word in DOOR_WORDS):
        return "door"
    if any(word in words for word in STRUCTURE_WORDS):
        return "structure"
    if text_of(prim, "score:fixed") or any(word in words for word in BEDDED_WORDS):
        return "fixed"
    return "prop"


def out_of_reach(roles, bounds, bodies, walkable=None):
    """The solids lying wholly more than GROUND_REACH past every walker's reach on the plan: far scenery (a far shore,
    the horizon's mesas, a skyline's towers a kilometre off), only seen, so no physics measure reads it; none when
    nothing is reached. The reach is the box of the place's walkable ground (`walkable`, its plan's floor: walkable_of)
    and of the people; with no plan, that of every object a walker meets (REACHED) and of the people, so then only a
    ground or fixed piece can lie past it. A tower standing past its plan's floor never sets its own reach (2099's
    square, 2026-11-30: its skyline_towers, skyline_spire and island_buildings, structures a kilometre off, stretched
    the walkers' grid to 667 x 1144 m, 9.4 GB past its budget). `bounds`: each object's mesh's, None for none."""
    boxes = [body.mesh.bounds[:, [0, 2]] for body in bodies.values() if body is not None]
    if walkable is not None:
        boxes.append(np.asarray(walkable, float))
    else:
        boxes += [box[:, [0, 2]] for name, box in bounds.items() if roles[name] in REACHED and box is not None]
    if not boxes:
        return []
    low = np.min([box[0] for box in boxes], axis=0) - GROUND_REACH
    high = np.max([box[1] for box in boxes], axis=0) + GROUND_REACH
    far = []
    for name, box in bounds.items():
        if box is None:
            continue
        plan = box[:, [0, 2]]
        if np.any(plan[0] > high) or np.any(plan[1] < low):
            far.append(name)
    return far


def walkable_of(stage):
    """The place's walkable ground on the plan ([[x, z] low, [x, z] high], the place's frame): its plan's floor
    (plan.json beside its scene file, plan_fit.plan_of), past which its walkers may not go (plan_fit.keep_out); None
    for a scene with no plan beside it."""
    if not stage.GetRootLayer().realPath:
        return None
    plan = plan_fit.plan_of(pathlib.Path(stage.GetRootLayer().realPath).parent)
    return None if plan is None or plan.get("floor") is None else np.asarray(plan["floor"], float)


def near_ground(mesh, low, high, reach=None):
    """The ground's faces whose box on the plan meets `reach` (GROUND_REACH) round the laid objects' box (`low`,
    `high`): a terrain reaching to the horizon (a HiRISE relief, 800 000 faces, 2.8 km across) held whole ran the check
    out of 8 GB, though nothing judged lies past its few metres round the place; a face reaching over the place from
    corners all past it (one water slab 1 km wide: the square's land_far, 2026-11-30) is kept, never read as none."""
    reach = GROUND_REACH if reach is None else reach
    corners = mesh.vertices[:, [0, 2]][mesh.faces]
    kept = ((corners.min(axis=1) <= high[[0, 2]] + reach) & (corners.max(axis=1) >= low[[0, 2]] - reach)).all(axis=1)
    if kept.all():
        return mesh
    return trimesh.Trimesh(mesh.vertices, mesh.faces[kept], process=False)


def ray_box(origins, directions, length=np.inf):
    """The box every point of the rays lies in: their origins to `length` along them, open to infinity on an axis a
    ray of unbounded length runs along."""
    origins, directions = np.asarray(origins, float), np.asarray(directions, float)
    if np.isfinite(length):
        ends = origins + directions * length
        return np.minimum(origins, ends).min(axis=0), np.maximum(origins, ends).max(axis=0)
    low, high = origins.min(axis=0), origins.max(axis=0)
    low = np.where((directions < 0).any(axis=0), -np.inf, low)
    high = np.where((directions > 0).any(axis=0), np.inf, high)
    return low, high


def cast_in_parts(triangles, origins, directions, multiple_hits):
    """`cast` over FACES_AT_ONCE triangles at a time, the parts' hits joined (their faces numbered as in `triangles`);
    without `multiple_hits` each ray keeps only the nearest of its parts' first hits."""
    parts = [cast(triangles[start:start + FACES_AT_ONCE], origins, directions, multiple_hits)
             for start in range(0, len(triangles), FACES_AT_ONCE)]
    where = np.concatenate([part[0].reshape(-1, 3) for part in parts])
    rays = np.concatenate([part[1] for part in parts]).astype(int)
    faces = np.concatenate([part[2] + start for part, start in zip(parts, range(0, len(triangles), FACES_AT_ONCE))])
    if multiple_hits or not len(rays):
        return where, rays, faces
    along = np.einsum("ij,ij->i", where - origins[rays], trimesh.util.unitize(directions)[rays])
    order = np.lexsort((along, rays))
    nearest = order[np.r_[True, rays[order][1:] != rays[order][:-1]]]
    return where[nearest], rays[nearest], faces[nearest]


def cast(triangles, origins, directions, multiple_hits=True):
    """Where rays meet triangles (n, 3, 3): (where, which ray, which triangle), cast by a Caster made for them and let
    go after (FACES_AT_ONCE at a time past that many)."""
    if len(triangles) > FACES_AT_ONCE:
        return cast_in_parts(triangles, origins, directions, multiple_hits)
    caster = Caster(triangles)
    try:
        return caster.cast(origins, directions, multiple_hits)
    finally:
        caster.close()


class Caster:
    """Rays cast at one set of triangles (n, 3, 3, at most FACES_AT_ONCE), its ray structures (embree's, and trimesh's
    exact one when a ray is doubtful) made once and kept for every batch cast at it until `close`: a query of many
    batches builds each part's structures once, never once a batch (2099's square, 2026-12-01: its looks built every
    part of its 132 million faces again for each batch of rays, two hours).

    Embree (trimesh's mesh.ray) casts the rays, and every ray it gave up on is cast again by trimesh's exact
    ray_triangle, RAYS at a time: trimesh drops a ray whose hit face lies along it (its plane and the ray meet
    nowhere), and every later hit with it, so a look grazing a bevel read open (#128, 2026-11-20: engineroom's look
    from (-1.988, 0.76, -1.388) towards (0.707, 0, 0.707) first meets core_frame's 45-degree face edge on and kept none
    of the 13 faces it crosses). A ray was given up on when embree still meets a face past the last hit kept of it
    (from its origin when none was kept)."""

    def __init__(self, triangles):
        self.triangles = triangles
        self.local = trimesh.Trimesh(triangles.reshape(-1, 3), np.arange(3 * len(triangles)).reshape(-1, 3),
                                     process=False)
        self.exact = None  # made when a ray is first doubtful
        self.held = contextlib.ExitStack()  # its mesh never changes: its caches (and its ray caster's) are held
        self.held.enter_context(self.local._cache)  # unchecked, never its arrays hashed again at each read (a
        self.held.enter_context(self.local.ray._cache)  # fifth of the stairwell's looks, 2026-12-01)

    def cast(self, origins, directions, multiple_hits=True):
        """Where the rays meet the triangles: (where, which ray, which triangle)."""
        origins, directions = np.asarray(origins, float), np.asarray(directions, float)
        where, rays, faces = self.local.ray.intersects_location(origins, directions, multiple_hits=multiple_hits)
        ways = trimesh.util.unitize(directions)
        farthest = np.full(len(origins), -np.inf)
        np.maximum.at(farthest, rays, np.einsum("ij,ij->i", where - origins[rays], ways[rays]))
        kept = np.isfinite(farthest)
        past = origins + ways * np.where(kept, farthest + PAST, 0.0)[:, None]
        doubtful = self.local.ray.intersects_first(past, ways) >= 0
        doubtful = np.flatnonzero(doubtful & ~kept if not multiple_hits else doubtful)
        if not len(doubtful):
            return where, rays, faces
        if self.exact is None:
            self.exact = trimesh.ray.ray_triangle.RayMeshIntersector(trimesh.Trimesh(
                self.triangles.reshape(-1, 3), np.arange(3 * len(self.triangles)).reshape(-1, 3), process=False))
        unsure = np.isin(rays, doubtful)
        found = [(where[~unsure], rays[~unsure], faces[~unsure])]
        for start in range(0, len(doubtful), RAYS):
            batch = doubtful[start:start + RAYS]
            at, which, face = self.exact.intersects_location(origins[batch], directions[batch],
                                                             multiple_hits=multiple_hits)
            found.append((at.reshape(-1, 3), batch[which], face))
        return tuple(np.concatenate(parts) for parts in zip(*found))

    def close(self):
        """Its ray structures let go: a Trimesh holds itself round (its cache, its ray caster), so only the collector
        frees embree's structure and the exact one's face tree (about 200 bytes a face, measured at a million); the
        square's looks kept every batch's, past 12 GB (2099 #161, 2026-11-22)."""
        large = len(self.triangles) >= COLLECTED
        self.local = self.exact = self.triangles = self.held = None
        if large:
            gc.collect()


def backdrop_of(stage):
    """The place's backdrop (place.json `backdrop` beside its scene file: what a neighbour place stands for, drawn by
    the place's own renders, left out of its package and seated checks), as a set of names; empty for a scene with no
    place.json beside it."""
    folder = pathlib.Path(stage.GetRootLayer().realPath or "").parent
    if not stage.GetRootLayer().realPath or not (folder / "place.json").exists():
        return set()
    return set(place_build.record_of(folder).get("backdrop") or [])


TRANSFORMING = ("xformOpOrder", "visibility", "purpose")  # with every xformOp:*, what an object's ancestor changes to
# move, hide or show every solid under it


class Kept:
    """The solids of the stage a batch holds open (place_build.HELD), each object's role and box kept from one step's
    Place to the next until a change to the stage touches that object (its own prim or anything under it, heard as
    USD's ObjectsChanged notice: added, moved, re-laid, removed, its file reloaded), so a step costs what it changed,
    never every object's solid again (2099's street, 2026-11-30: 7-11 s a `place` step, an hour a build). A change to
    an ancestor's transform, visibility or purpose, or to any instance's prototype, lets every object go. The meshes
    are kept at most KEPT_ROOM, the least lately read let go first and made again from the stage when read (the
    street's 355 models, about 20 MB each kept, took the build past 20 GB, 2026-11-30); `bytes` is what the kept
    meshes hold, so a Place's caches are let go at CACHE_ROOM past them, as when made anew."""

    def __init__(self, stage, place):
        self.stage, self.place = stage, place
        self.objects = Sdf.Path(f"/{place}/Objects")
        self.solids = {}  # {name: (role, its mesh's bounds or None)}
        self.meshes = {}  # {name: mesh}, the least lately read first, at most KEPT_ROOM (`bytes`)
        self.base = in_use()  # what the process held before the kept solids (moved down when caches are let go)
        self.bytes = 0
        self.listener = Tf.Notice.Register(Usd.Notice.ObjectsChanged, self.changed, stage)

    def changed(self, notice, sender):
        for path in notice.GetResyncedPaths():
            self.touched(path, None)
        for path in notice.GetChangedInfoOnlyPaths():
            self.touched(path.GetPrimPath(), path if path.IsPropertyPath() else None)

    def touched(self, prim_path, property_path):
        """Lets go of the object a change at `prim_path` (its property `property_path`, None for the prim) touches."""
        if prim_path.HasPrefix(self.objects) and prim_path != self.objects:
            self.dropped(prim_path.GetPrefixes()[self.objects.pathElementCount].name)
        elif self.objects.HasPrefix(prim_path) or prim_path.pathString.startswith("/__Prototype"):
            name = property_path.name if property_path is not None else ""
            if property_path is None or name.startswith("xformOp") or name in TRANSFORMING:
                self.cleared()

    def dropped(self, name):
        self.solids.pop(name, None)
        self.unkept(name)

    def unkept(self, name):
        mesh = self.meshes.pop(name, None)
        if mesh is not None:
            self.bytes -= mesh_bytes(mesh)

    def cleared(self):
        self.solids, self.meshes, self.bytes = {}, {}, 0

    def solid(self, name, prim):
        """The object's (role, its mesh's bounds: None for an unsolid role or no mesh), kept, else made and kept."""
        if name not in self.solids:
            role = role_of(prim)
            mesh = None if role in UNSOLID else solid_of(prim)
            self.solids[name] = (role, None if mesh is None else np.array(mesh.bounds))
            if mesh is not None:
                self.kept(name, mesh)
        return self.solids[name]

    def mesh(self, name, prim):
        """The object's mesh (None when it has none): the kept one, else made again from the stage and kept."""
        if name in self.meshes:
            self.meshes[name] = self.meshes.pop(name)  # read last: let go last
            return self.meshes[name]
        role, bounds = self.solid(name, prim)
        if bounds is None:
            return None
        if name not in self.meshes:
            self.kept(name, solid_of(prim))
        return self.meshes[name]

    def kept(self, name, mesh):
        """`mesh` kept as the object's, the least lately read ones let go while all pass KEPT_ROOM (never it)."""
        self.meshes[name] = mesh
        self.bytes += mesh_bytes(mesh)
        while self.bytes > KEPT_ROOM and len(self.meshes) > 1:
            self.unkept(next(iter(self.meshes)))


class Meshes(collections.abc.MutableMapping):
    """A kept Place's meshes by name: each read from its Kept (made again when let go), never all held at once; a
    mesh the Place sets itself (its ground near the place) is its own."""

    def __init__(self, kept, prims, names):
        self.kept, self.prims, self.own = kept, prims, {}
        self.names = dict.fromkeys(names)  # in order

    def __getitem__(self, name):
        if name in self.own:
            return self.own[name]
        if name not in self.names:
            raise KeyError(name)
        return self.kept.mesh(name, self.prims[name])

    def __contains__(self, name):
        return name in self.names

    def __setitem__(self, name, mesh):
        self.names[name] = None
        self.own[name] = mesh

    def __delitem__(self, name):
        del self.names[name]
        self.own.pop(name, None)

    def __iter__(self):
        return iter(list(self.names))

    def __len__(self):
        return len(self.names)

    def held(self):
        """The meshes held now (the kept ones and its own), to let their caches go."""
        return [*self.kept.meshes.values(), *self.own.values()]


KEPT = {}  # {scene path: its Kept} while a batch holds the scene open


def mesh_bytes(mesh):
    return 0 if mesh is None else int(np.asarray(mesh.vertices).nbytes + np.asarray(mesh.faces).nbytes)


def kept_for(stage, place):
    """The Kept solids of `stage` when a batch holds it open (place_build.HELD), else None; a Kept of a stage no
    longer held is let go."""
    path = stage.GetRootLayer().realPath
    for held in [held for held, kept in KEPT.items() if place_build.HELD.get(held) != kept.stage]:
        KEPT.pop(held).listener.Revoke()
    if not path or place_build.HELD.get(path) != stage:
        return None
    if path not in KEPT or KEPT[path].place != place:
        KEPT[path] = Kept(stage, place)
    return KEPT[path]


def let_go(path):
    """The Kept solids of the scene at `path` let go (a batch's end)."""
    kept = KEPT.pop(path, None)
    if kept is not None:
        kept.listener.Revoke()


class Place:
    """A place's objects as solids for rays: each one's role and mesh, and the faces a query reaches, gathered per
    query from the objects whose box meets it (never every face of the scene in one ray structure: 660 rocks on a
    terrain are 7 million faces, which ran the check out of 14 GB). Inside a batch the solids are the Kept ones.
    `lent`: the names of a neighbour's objects seated in (seated_among), met by the looks and walkers but never the
    place's own: its own measures (walked) read past them. `laying`: a Place a piece is laid by (placed_on, a relation,
    a mount, a pipe's ends), whose reach is never the plan's floor (out_of_reach reads what a walker meets), so a piece
    laid past the plan's floor is measured (2099's street, 2026-11-30: its far flags on the square's backdrop, laid
    `on` it by relation, read as scenery and refused as no object with a shape)."""

    def __init__(self, stage, place, lent=frozenset(), laying=False):
        self.lent = frozenset(lent)
        self.stage = stage  # held, so its prims never expire while the Place reads them (2099's street, 2026-11-29: a
        # Place made from place_build.opened's stage alone read bld_l1_bays as an expired prim once the stage went)
        self.prims = {prim.GetName(): prim for prim in stage.GetPrimAtPath(f"/{place}/Objects").GetChildren()}
        self.kept = kept_for(stage, place)
        if self.kept is None:
            self.roles = {name: role_of(prim) for name, prim in self.prims.items()}
            self.meshes = {name: solid_of(prim) for name, prim in self.prims.items()
                           if self.roles[name] not in UNSOLID}
            bounds = {name: None if mesh is None else mesh.bounds for name, mesh in self.meshes.items()}
        else:
            solids = {name: self.kept.solid(name, prim) for name, prim in self.prims.items()}
            self.roles = {name: role for name, (role, _) in solids.items()}
            bounds = {name: box for name, (role, box) in solids.items() if role not in UNSOLID}
            self.meshes = Meshes(self.kept, self.prims, bounds)
        self.people, self.walking = {}, set()  # a crowd's copies by the package's names; those that walk (crowd.py)
        for name, prim in self.prims.items():
            if self.roles[name] != "character":
                continue
            if not prim.IsA(UsdGeom.PointInstancer):
                self.people[name] = people.posed_body(prim)
                continue
            copies = people.copies_posed(prim)
            self.people.update(copies)
            if prim.HasAttribute("score:walks_to"):
                self.walking.update(copies)
        for name in out_of_reach(self.roles, bounds, self.people, None if laying else walkable_of(stage)):
            self.roles[name] = "scenery"
            del self.meshes[name], bounds[name]
        laid = [box for name, box in bounds.items() if box is not None and self.roles[name] != "ground"]
        if laid:
            low, high = np.min([box[0] for box in laid], axis=0), np.max([box[1] for box in laid], axis=0)
            for name in [name for name, box in bounds.items() if box is not None and self.roles[name] == "ground"]:
                self.meshes[name] = near_ground(self.meshes[name], low, high)
                bounds[name] = self.meshes[name].bounds if len(self.meshes[name].faces) else None
                if bounds[name] is None:  # a ground lying wholly past GROUND_REACH of the laid objects is far
                    self.roles[name] = "scenery"  # scenery, never one with no triangles to collide by (2099's
                    del self.meshes[name]  # square, 2026-12-01: its land_far, harbour water 65 m off, told so)
        self.names = sorted(name for name, box in bounds.items() if box is not None)
        if not self.names:
            raise place_build.Refused("the scene holds no object with triangles to check")
        self.number = {name: index for index, name in enumerate(self.names)}
        self.boxes = np.array([bounds[name] for name in self.names])
        self.backdrop = backdrop_of(stage)
        self.face_boxes, self.boxes_held = {}, 0
        self.whole, self.whole_held = {}, 0  # {object's number: its whole mesh's Caster} (caster_of)
        self.held = in_use() if self.kept is None else self.kept.base + self.kept.bytes  # what the solids hold:
        # the measures' caches past it are let go at CACHE_ROOM (kept ones' caches too, grown over earlier steps)

    def forget(self, whole=False):
        """Lets go of what the measures worked out and kept (each mesh's trimesh cache, the face boxes), all worked
        out again when asked, once they hold CACHE_ROOM past the solids (`whole`: whatever they hold, before a phase
        that needs the room, the settle), the freed heap handed back (`trimmed`)."""
        if not whole and in_use() <= self.held + CACHE_ROOM:
            return
        for mesh in self.meshes.values() if self.kept is None else self.meshes.held():
            if mesh is not None:
                mesh._cache.clear()
        for body in self.people.values():  # a person's own skin (a crowd's copies hold none: people.Copy)
            if body is not None and not isinstance(body, people.Copy):
                body.mesh._cache.clear()
        self.face_boxes, self.boxes_held = {}, 0
        self.let_casters_go()
        gc.collect()
        trimmed()
        self.held = min(self.held, in_use()) if self.kept is None else in_use()  # kept: every cache just let go
        if self.kept is not None:
            self.kept.base = self.held - self.kept.bytes

    def caster_of(self, number):
        """One object's whole mesh's Caster (at most FACES_AT_ONCE faces), kept while all kept hold CASTER_BYTES a face
        within CACHE_ROOM (the others let go first when it would not), so the many queries of one object an object's
        measures ask (inside_every_way's rays at each object it meets) build its ray structures once: built per query,
        2099's square's check spent its objects' 15 minutes building them (2026-12-01). None for a larger object."""
        if number not in self.whole:
            mesh = self.meshes[self.names[number]]
            size = CASTER_BYTES * len(mesh.faces)
            if len(mesh.faces) > FACES_AT_ONCE or size > CACHE_ROOM:
                return None
            if self.whole_held + size > CACHE_ROOM:
                self.let_casters_go()
            self.whole[number] = Caster(np.asarray(mesh.vertices)[np.asarray(mesh.faces)])
            self.whole_held += size
        return self.whole[number]

    def let_casters_go(self):
        for caster in self.whole.values():
            caster.close()
        self.whole, self.whole_held = {}, 0

    def face_box_parts(self, number):
        """One object's face boxes FACES_AT_ONCE faces at a time: (its first face, lows, highs). Its triangles are
        gathered a part at a time, never all at once (72 B a face: 2099's square, a column of its big objects at once
        grew the check 2 GB in 10 s, 2026-11-29)."""
        mesh = self.meshes[self.names[number]]
        vertices, faces = np.asarray(mesh.vertices), np.asarray(mesh.faces)  # not mesh.triangles: trimesh keeps it
        for start in range(0, len(faces), FACES_AT_ONCE):
            triangles = vertices[faces[start:start + FACES_AT_ONCE]]
            yield start, triangles.min(axis=1), triangles.max(axis=1)

    def faces_meeting(self, number, low, high):
        """The faces of one object whose box meets [low, high]. Its face boxes are kept while all kept fit in
        CACHE_ROOM (the others let go first when they would not); an object whose boxes alone pass it is read a part
        at a time each query, never kept."""
        if number not in self.face_boxes:
            size = BOX_BYTES * len(self.meshes[self.names[number]].faces)
            if size > CACHE_ROOM:
                return np.concatenate([start + np.flatnonzero(np.all(face_high >= low, axis=1)
                                                              & np.all(face_low <= high, axis=1))
                                       for start, face_low, face_high in self.face_box_parts(number)] or
                                      [np.zeros(0, int)])
            if self.boxes_held + size > CACHE_ROOM:
                self.face_boxes, self.boxes_held = {}, 0
            parts = list(self.face_box_parts(number))
            self.face_boxes[number] = (np.concatenate([part[1] for part in parts]),
                                       np.concatenate([part[2] for part in parts]))
            self.boxes_held += size
        face_low, face_high = self.face_boxes[number]
        return np.flatnonzero(np.all(face_high >= low, axis=1) & np.all(face_low <= high, axis=1))

    def parts_in(self, low, high, among=None, without=()):
        """The triangles (n, 3, 3) of the objects `among` (their numbers; every object when None), `without` those,
        whose box meets [low, high], with each one's owner's number, at most FACES_AT_ONCE at a time: a query's
        faces are never all held at once (2099's square, 2026-11-29: a support's rays down met its plaza's)."""
        numbers = range(len(self.names)) if among is None else among
        triangles, owners, count = [], [], 0
        for number in numbers:
            box = self.boxes[number]
            if number in without or np.any(box[0] > high) or np.any(box[1] < low):
                continue
            faces = self.faces_meeting(number, low, high)
            mesh = self.meshes[self.names[number]]
            vertices, corners = np.asarray(mesh.vertices), np.asarray(mesh.faces)
            for start in range(0, len(faces), FACES_AT_ONCE):
                picked = faces[start:start + FACES_AT_ONCE]
                if triangles and count + len(picked) > FACES_AT_ONCE:
                    yield np.concatenate(triangles), np.concatenate(owners)
                    triangles, owners, count = [], [], 0
                triangles.append(vertices[corners[picked]])
                owners.append(np.full(len(picked), number))
                count += len(picked)
        if triangles:
            yield np.concatenate(triangles), np.concatenate(owners)

    def triangles_in(self, low, high, among=None, without=()):
        """The triangles (n, 3, 3) of the objects `among` (their numbers; every object when None), `without` those,
        whose box meets [low, high], and each one's owner's number, all at once (`parts_in` a part at a time)."""
        parts = list(self.parts_in(low, high, among, without))
        if not parts:
            return np.zeros((0, 3, 3)), np.zeros(0, int)
        return np.concatenate([part[0] for part in parts]), np.concatenate([part[1] for part in parts])

    def hits(self, origins, directions, among=None, length=np.inf):
        """Every surface the rays meet (of the objects `among`, their names; every object when None), no further than
        `length` along them: (where, which ray, whose face, how far along). Only the faces in the rays' box are cast
        against, so a query costs what lies near it, not the scene."""
        empty = np.zeros((0, 3)), np.zeros(0, int), np.zeros(0, int), np.zeros(0)
        if not len(origins):
            return empty
        origins, directions = np.asarray(origins, float), np.asarray(directions, float)
        if len(origins) > CAST_AT_ONCE:
            parts = [self.hits(origins[start:start + CAST_AT_ONCE], directions[start:start + CAST_AT_ONCE], among,
                               length) for start in range(0, len(origins), CAST_AT_ONCE)]
            return tuple(np.concatenate([part[index] + (start if index == 1 else 0) for part, start in
                                         zip(parts, range(0, len(origins), CAST_AT_ONCE))]) for index in range(4))
        numbers = None if among is None else [self.number[name] for name in among]
        found = [empty]
        caster = self.caster_of(numbers[0]) if numbers is not None and len(numbers) == 1 else None
        if caster is not None:  # one object: its whole mesh's kept structure (a face past the rays' box lies past
            where, rays, _ = caster.cast(origins, directions, multiple_hits=True)  # `length` along every ray)
            along = np.linalg.norm(where - origins[rays], axis=1)
            kept = along <= length
            return where[kept], rays[kept], np.full(int(kept.sum()), numbers[0]), along[kept]
        for triangles, owners in self.parts_in(*ray_box(origins, directions, length), among=numbers):
            where, rays, faces = cast(triangles, origins, directions, multiple_hits=True)
            along = np.linalg.norm(where - origins[rays], axis=1)
            kept = along <= length
            found.append((where[kept], rays[kept], owners[faces[kept]], along[kept]))
        return tuple(np.concatenate(parts) for parts in zip(*found))

    def nearest(self, origins, directions, among=None, length=np.inf):
        """The first surface each ray meets (of the objects `among`, their names; every object when None) no further
        than `length` along it: (its owner's number, -1 for none; how far along, inf for none). Each batch of
        CAST_AT_ONCE rays keeps only each part's first hits, so what is held is one batch's, never every hit of every
        ray (2099's square, 2026-11-29: an outside place's level looks each reach its sight across the square, 194 m,
        and every face they cross was kept, to be sorted for the first)."""
        origins, directions = np.asarray(origins, float), np.asarray(directions, float)
        owner, along = np.full(len(origins), -1), np.full(len(origins), np.inf)
        numbers = None if among is None else [self.number[name] for name in among]
        for caster, owners in self.casters(origins, directions, length, numbers):
            for start in range(0, len(origins), CAST_AT_ONCE):
                batch, ways = origins[start:start + CAST_AT_ONCE], directions[start:start + CAST_AT_ONCE]
                where, rays, faces = caster.cast(batch, ways, multiple_hits=False)
                far, rays = np.linalg.norm(where - batch[rays], axis=1), rays + start
                nearer = (far <= length) & (far < along[rays])
                along[rays[nearer]], owner[rays[nearer]] = far[nearer], owners[faces[nearer]]
        return owner, along

    def casters(self, origins, directions, length, numbers=None):
        """A Caster over each part (parts_in) of the faces of the objects `numbers` (every object when None) in the
        box of all the rays (ray_box), with each face's owner's number, let go when the next is made: every batch of
        the rays is cast at a part's one structure. A face outside a batch's own box lies past `length` along each of
        its rays, so only a first hit within `length` is read from it."""
        if not len(origins):
            return
        for triangles, owners in self.parts_in(*ray_box(origins, directions, length), among=numbers):
            caster = Caster(triangles)
            try:
                yield caster, owners
            finally:
                caster.close()

    def with_role(self, *roles):
        return [name for name in self.names if self.roles[name] in roles]

    def overlapping(self, name, margin=0.0):
        """The other objects whose box meets this one's, grown by `margin`."""
        low, high = self.meshes[name].bounds
        meets = np.all(self.boxes[:, 0] <= high + margin, axis=1) & np.all(self.boxes[:, 1] >= low - margin, axis=1)
        return [other for other, meeting in zip(self.names, meets) if meeting and other != name]  # the boxes kept
        # at the start: each mesh's bounds, worked out again after forget, took the square's check minutes a call


# --- resting on a support -----------------------------------------------------------------------------------------

def lowest_points(mesh, count=FOOT):
    """The object's lowest points: of its corners and a seeded sample of its surface, the `count` lowest, or, when
    more than `count` lie within TOLERANCE of the lowest (a flat foot: a mat, a crate's base), `count` of those drawn
    evenly, so the foot is read across its whole area and not where it dips a millimetre."""
    points = np.vstack([np.asarray(mesh.vertices), mesh.sample(count * 4, seed=0)])
    foot = points[points[:, 1] <= points[:, 1].min() + TOLERANCE]
    if len(foot) > count:
        return foot[np.random.default_rng(0).choice(len(foot), count, replace=False)]
    return points[np.argsort(points[:, 1])[:count]]


def gaps_down(laid, name, points, only=None, start=RAY_START):
    """How far each point stands over the surface straight under it, not its own (inf where none is), and whose
    surface that is (-1 where none); `only`, a list of objects, limits what counts; the rays start `start` over the
    points. Its own faces are never cast against: embree's every-hit cast steps past a hit before it looks again, so
    the support's top under its own base, at the same height, was lost (a cup laid on a box read floating over the
    ground under the box)."""
    origins = points + [0.0, start, 0.0]
    among = [other for other in laid.names if other != name] if only is None else only
    _, rays, owners, along = laid.hits(origins, np.tile([0.0, -1.0, 0.0], (len(origins), 1)), among=among)
    allowed = np.isin(owners, [laid.number[other] for other in among])
    gaps, under = np.full(len(points), np.inf), np.full(len(points), -1)
    order = np.argsort(along[allowed])[::-1]  # the nearest last, so it is the one kept
    picked_rays = rays[allowed][order]
    gaps[picked_rays] = along[allowed][order] - start
    under[picked_rays] = owners[allowed][order]
    return gaps, under


def support_faults(laid, name):
    """A standing object's floating, missing support and tipping, each with its measure."""
    mesh = laid.meshes[name]
    lowest = lowest_points(mesh)
    bedded = laid.roles[name] in ("fixed", "structure")  # a rock or a footing may lie sunk to any depth: its rays
    # start at its own top (2099 #161: the square's plaza, sunk 0.4 m into its promenade, read floating 3.4 cm over it)
    gaps, under = gaps_down(laid, name, lowest, start=float(np.ptp(mesh.bounds[:, 1])) if bedded else RAY_START)
    if not np.isfinite(gaps).any():
        return [{"fault": "no support", "why": "nothing lies under it to stand on"}]
    nearest = int(np.argmin(gaps))
    support = laid.names[under[nearest]]
    if gaps[nearest] > TOLERANCE:
        return [{"fault": "floating", "gap": round(float(gaps[nearest]), 3), "support": support,
                 "why": f"floats {gaps[nearest] * 100:.1f} cm over {support}"}]
    resting_on = lowest[gaps <= TOLERANCE][:, [0, 2]]
    outside = resting.outside_by(resting.weight_at(mesh), resting_on)
    if outside > BALANCE and laid.roles[name] == "prop":
        return [{"fault": "tips", "outside": round(float(outside), 3), "support": support,
                 "why": f"its weight falls {outside * 100:.0f} cm outside what it stands on ({support})"}]
    return tilt_faults(laid, name, support) if stands_level(laid, name) else []


def stands_level(laid, name):
    """Whether an object must stand level (tilt_faults): a prop, or a piece the library reads as a prop laid fixed
    (#244: flat@43's stove counter, laid fixed, stood at an angle unjudged)."""
    prim = laid.prims[name]
    own = library_role(text_of(prim, "score:kind"), text_of(prim, "score:library"), stated_role(prim))
    return laid.roles[name] == "prop" or (laid.roles[name] == "fixed" and own == "prop")


def base_of(mesh):
    """An object's base: the largest flat face of its convex hull that looks down within BASE_ANGLE of straight down
    and holds its lowest point (coplanar hull triangles merged), as (its normal, its area); None for an object with no
    flat base of at least BASE_SHARE of its foot's box (its hull's corners in its lowest BASE_SLICE of its height: a lamp's
    base, not its shade), so a bowl's round bottom or a ball has none."""
    hull = mesh.convex_hull
    groups = [list(facet) for facet in hull.facets]
    grouped = {int(face) for facet in hull.facets for face in facet}
    groups += [[face] for face in range(len(hull.faces)) if face not in grouped]
    lowest = float(hull.vertices[:, 1].min())
    low = hull.vertices[hull.vertices[:, 1] <= lowest + max(TOLERANCE, BASE_SLICE * float(np.ptp(hull.vertices[:, 1])))]
    footprint = float(np.prod(np.ptp(low[:, [0, 2]], axis=0)))
    best = None
    for faces in groups:
        area = float(hull.area_faces[faces].sum())
        normal = (hull.face_normals[faces] * hull.area_faces[faces][:, None]).sum(axis=0)
        normal = normal / (np.linalg.norm(normal) or 1.0)
        touches = float(hull.vertices[hull.faces[faces].ravel(), 1].min()) <= lowest + TOLERANCE
        if -normal[1] >= np.cos(np.radians(BASE_ANGLE)) and touches and (best is None or area > best[1]):
            best = (normal, area)
    return best if best is not None and best[1] >= BASE_SHARE * footprint else None


def tilt_faults(laid, name, support):
    """A prop standing at a wrong angle: its base (base_of, the flat underside it stands on: a crate's bottom, the
    face its legs' ends span) turned more than TILT degrees off level."""
    base = base_of(laid.meshes[name])
    if base is None:
        return []
    degrees = float(np.degrees(np.arccos(min(1.0, -float(base[0][1])))))
    if degrees <= TILT:
        return []
    return [{"fault": "tilted", "degrees": round(degrees, 1), "support": support,
             "why": f"stands {degrees:.1f} degrees off level on {support}"}]


# --- one solid inside another -------------------------------------------------------------------------------------

def surface_samples(mesh, count=SAMPLES):
    corners = np.asarray(mesh.vertices)
    corners = corners[np.random.default_rng(0).permutation(len(corners))[:count]]
    return np.vstack([corners, mesh.sample(count, seed=0)])


def judged_others(laid, name):
    """The objects whose surface this one may not cross: every other whose box meets its own, but structure joined to
    structure, and the ground under a bedded rock or a wall."""
    role = laid.roles[name]
    others = laid.overlapping(name)
    if role in ("fixed", "structure"):
        others = [other for other in others if laid.roles[other] != "ground"]
    if role == "structure":
        others = [other for other in others if laid.roles[other] not in ("structure", "shell", "connector")]
    return others


def bodies(mesh):
    """An object's pieces (its connected parts holding at least PIECE of its surface; the whole when none does), so a
    wall with a doorway is three blocks, each with a middle inside itself, never one middle in its doorway."""
    return [piece for piece, _ in body_pieces(mesh)]


def body_pieces(mesh):
    """bodies' pieces, each with its corners' indices in `mesh` (None for the whole mesh): [(piece, indices)], kept in
    the mesh's own cache (let go with it, Place.forget): an object's crossing and its middles read them both, and
    split twice they were a fifth of 2099's square's check (2026-12-01)."""
    if "score_pieces" not in mesh._cache:
        mesh._cache["score_pieces"] = split_pieces(mesh)
    return mesh._cache["score_pieces"]


def split_pieces(mesh):
    """body_pieces worked out."""
    if len(mesh.faces) <= MAX_SPLIT:
        groups = trimesh.graph.connected_components(edges=mesh.face_adjacency, nodes=np.arange(len(mesh.faces)),
                                                    min_len=1)
        pieces = [(piece, np.unique(np.asarray(mesh.faces)[group]))
                  for piece, group in zip(mesh.submesh(groups, only_watertight=False, repair=True), groups)]  # as
        # mesh.split makes them (trimesh.graph.split: its holes filled from its own corners)
    else:
        pieces = [(mesh, None)]
    kept = [(piece, corners) for piece, corners in pieces if piece.area >= PIECE * mesh.area]
    return kept or [(mesh, None)]  # the whole: its middle is its referenced corners' box's (Trimesh.bounds)


def body_samples(mesh):
    """Points of an object's surface and, for each, the middle of the piece it lies on: (points, middles)."""
    return pieces_sampled(bodies(mesh))[:2]


def pieces_sampled(pieces):
    """Points of the pieces' surfaces (bodies'), each one's piece's middle and its piece's number: (points, middles,
    numbers)."""
    points, middles, numbers = [], [], []
    total = sum(piece.area for piece in pieces)
    for number, piece in enumerate(pieces):
        found = surface_samples(piece, max(20, int(SAMPLES * piece.area / total)))
        points.append(found)
        middles.append(np.tile(piece.bounds.mean(axis=0), (len(found), 1)))
        numbers.append(np.full(len(found), number))
    return np.vstack(points), np.vstack(middles), np.concatenate(numbers)


def crossing_depths(laid, name, others, mesh=None, samples=None):
    """How deep this object's surface (or `mesh`, a person's skin) lies inside each other object it lies in at all:
    {other: the furthest such point's distance to the other's surface}. A point is a candidate where a ray from the
    middle of its piece to it crosses the other an odd number of times (an even one when that middle lies inside the
    other: a plate's middle in the key seated in its cut-out, 2099 #246; never in a HOLLOW one, whose open walls read
    a middle inside by noise: 2099's stairwell core read its cable brackets 9.4 cm inside it), and counted inside
    where rays from it every way of INSIDE_WAYS cross the other an odd number of times too (a ray along an edge counts
    a face twice or not at all). `samples`: body_samples' (points, middles) when worked out already (a person's)."""
    points, middles = body_samples(laid.meshes[name] if mesh is None else mesh) if samples is None else samples
    lengths = np.linalg.norm(points - middles, axis=1)
    keep = lengths > 1e-6
    points, middles, lengths = points[keep], middles[keep], lengths[keep]
    _, rays, owners, along = laid.hits(middles, (points - middles) / lengths[:, None], among=others,
                                       length=float(lengths.max(initial=0.0)))
    before = along < lengths[rays] - 1e-6
    rays, owners = rays[before], owners[before]
    pieces, piece_of = np.unique(middles, axis=0, return_inverse=True)
    depths = {}
    for other in others:
        odd = np.bincount(rays[owners == laid.number[other]], minlength=len(points)) % 2 == 1
        flipped = inside_every_way(laid, pieces, other)[piece_of.reshape(-1)] if laid.roles[other] not in HOLLOW \
            else np.zeros(len(points), dtype=bool)
        found = np.flatnonzero(odd ^ flipped)
        found = found[inside_every_way(laid, points[found], other)]
        if len(found):
            depths[other] = float(surface_gaps(laid.meshes[other], points[found]).max())
    return depths


def inside_every_way(laid, points, other):
    """Which of the points lie inside the object `other`: rays from each, every way of INSIDE_WAYS, all cross it an odd
    number of times (one ray along an edge counts a face twice or not at all)."""
    if not len(points):
        return np.zeros(0, dtype=bool)
    ways = np.asarray(INSIDE_WAYS) / np.linalg.norm(INSIDE_WAYS, axis=1)[:, None]
    _, rays, _, _ = laid.hits(np.repeat(points, len(ways), axis=0), np.tile(ways, (len(points), 1)), among=[other])
    return (np.bincount(rays, minlength=len(points) * len(ways)).reshape(len(points), len(ways)) % 2 == 1).all(axis=1)


def middle_inside(laid, name, others):
    """The closed objects (props, fixed pieces, doors, structure) the middle of one of this object's pieces lies
    inside (`inside_every_way`), more than ON_SURFACE past their surface."""
    middles = np.array([piece.bounds.mean(axis=0) for piece in bodies(laid.meshes[name])])
    return sorted(other for other in others
                  if laid.roles[other] in JUDGED_INSIDE and middle_past_surface(laid, middles, other))


def middle_past_surface(laid, middles, other):
    """Whether one of the middles lies inside `other` more than ON_SURFACE past its surface."""
    inside = middles[inside_every_way(laid, middles, other)]
    return bool(len(inside)) and bool((surface_gaps(laid.meshes[other], inside) > ON_SURFACE).any())


def mounted_pair(laid, name, other):
    """Whether one of the two is a mount on the other (its `score:support` wall:<the other>): their crossing is judged
    by TOLERANCE from either side, so a window unit slid on to its window reads the same from the window as from
    the unit (#243: the street's windows read 1.3 cm inside the units mounted on them, the units within it)."""
    return any(laid.roles[mount] == "mount" and text_of(laid.prims[mount], "score:support") == f"wall:{wall}"
               for mount, wall in ((name, other), (other, name)))


def penetration_faults(laid, name):
    others = judged_others(laid, name)
    if not others:
        return []
    depths = crossing_depths(laid, name, others)
    faults = [{"fault": "penetration", "other": other, "depth": round(depth, 3),
               "why": f"lies {depth * 100:.1f} cm inside {other}"}
              for other, depth in sorted(depths.items())
              if depth > (TOLERANCE if mounted_pair(laid, name, other) else PENETRATION)]
    named = {fault["other"] for fault in faults}
    # its surface in another past what the crossing itself lets pass (PENETRATION), so a key seated in a plate's
    # cut-out with a few mm of interference at its rim (2099's capsule: screen_flight in plate_2) is no fault
    crossed = sorted(other for other, depth in depths.items() if depth > PENETRATION)
    faults += [{"fault": "penetration", "other": other, "depth": None, "why": f"its middle lies inside {other}"}
               for other in middle_inside(laid, name, crossed) if other not in named]
    return faults


# --- doors --------------------------------------------------------------------------------------------------------

def frame_of(laid, name):
    """A door's middle, its axes in the scene (across, up, through: up is whichever of its own axes stands most
    upright in the scene, a model laid lying down included (#154: the capsule's hatch); through is the thinner of the
    other two) and its half sizes along them."""
    matrix = np.asarray(UsdGeom.Xformable(laid.prims[name]).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
    axes = matrix[:3, :3] / np.linalg.norm(matrix[:3, :3], axis=1)[:, None]
    points = np.asarray(laid.meshes[name].vertices)
    own = points @ axes.T
    low, high = own.min(axis=0), own.max(axis=0)
    middle = ((low + high) / 2) @ axes
    half = (high - low) / 2
    up = int(np.argmax(np.abs(axes[:, 1])))
    first, second = [axis for axis in range(3) if axis != up]
    across, through = (first, second) if half[first] >= half[second] else (second, first)
    upright = axes[up] * (1.0 if axes[up][1] >= 0 else -1.0)
    return middle, np.array([axes[across], upright, axes[through]]), half[[across, up, through]]


def door_faults(laid, name):
    """A door set in no opening: no wall or shell round its sides and top, or one straight behind it."""
    wall_names = laid.with_role("structure", "shell", "connector")
    walls = [laid.number[other] for other in wall_names]
    middle, axes, half = frame_of(laid, name)
    ways = {"left": -axes[0], "right": axes[0], "top": axes[1], "front": axes[2], "back": -axes[2]}
    reach_of = {"left": half[0], "right": half[0], "top": half[1], "front": half[2], "back": half[2]}
    _, rays, owners, along = laid.hits(np.tile(middle, (len(ways), 1)), np.array(list(ways.values())),
                                       among=wall_names)
    nearest = {}
    for ray, owner, distance in zip(rays, owners, along):
        if owner in walls:
            way = list(ways)[ray]
            nearest[way] = min(nearest.get(way, np.inf), distance)
    open_sides = [way for way in ("left", "right", "top") if nearest.get(way, np.inf) > reach_of[way] + FRAME]
    behind = [way for way in ("front", "back") if nearest.get(way, np.inf) <= reach_of[way] + FRAME]
    faults = []
    if open_sides:
        faults.append({"fault": "door not in an opening", "open": open_sides,
                       "why": f"no wall or shell round its {', '.join(open_sides)} within {FRAME} m: it stands free "
                              "of any wall"})
    if behind:
        faults.append({"fault": "door not in an opening", "blocked": behind,
                       "why": f"a wall lies straight {' and '.join(behind)} of it: no opening is cut where it stands"})
    return faults


def door_outline(laid, name):
    """What the door's plane shows, seen straight through it on a FIT_CELL grid from its threshold to FRAME over its
    top and FRAME past each side: (the door's cells, the cells a wall closes within FIT_DEPTH of it). Only the
    triangles of the door and its walls within that slab are cast against, so a big terrain or shell costs nothing."""
    walls = [laid.number[other] for other in laid.with_role("structure", "shell", "connector")]
    middle, axes, half = frame_of(laid, name)
    across = np.arange(-half[0] - FRAME, half[0] + FRAME + 1e-9, FIT_CELL)
    up = np.arange(-half[1] + FIT_CELL / 2, half[1] + FRAME + 1e-9, FIT_CELL)
    grid_u, grid_v = np.meshgrid(across, up, indexing="ij")
    depth = half[2] + FIT_DEPTH
    origins = middle + grid_u.reshape(-1, 1) * axes[0] + grid_v.reshape(-1, 1) * axes[1] + depth * axes[2]
    ends = np.vstack([origins, origins - 2 * depth * axes[2]])
    triangles, close_owners = laid.triangles_in(ends.min(axis=0), ends.max(axis=0), among=walls + [laid.number[name]])
    if not len(triangles):
        shape = grid_u.shape
        return np.zeros(shape, dtype=bool), np.zeros(shape, dtype=bool)
    where, rays, faces = cast(triangles, origins, np.tile(-axes[2], (len(origins), 1)), multiple_hits=True)
    owners, along = close_owners[faces], np.linalg.norm(where - origins[rays], axis=1)
    near = along <= 2 * depth
    door = np.zeros(len(origins), dtype=bool)
    door[rays[near & (owners == laid.number[name])]] = True
    wall = np.zeros(len(origins), dtype=bool)
    wall[rays[near & np.isin(owners, walls)]] = True
    return door.reshape(grid_u.shape), wall.reshape(grid_u.shape)


def fit_faults(laid, name):
    """A door that does not fill its opening: the widest gap between its outline and the wall round it (the free
    cells joined to the door's own), and how far it lies over the wall past the opening's edge."""
    door, wall = door_outline(laid, name)
    if not door.any():
        return []
    door = ndimage.binary_fill_holes(door)  # its outline: a lattice gate's gaps between its bars are its own
    labels, _ = ndimage.label(door | ~wall)
    opening = np.isin(labels, np.unique(labels[door])) & ~door
    gap = float(ndimage.distance_transform_edt(~door)[opening].max()) * FIT_CELL if opening.any() else 0.0
    leaf = ndimage.binary_opening(door, structure=np.ones((1, int(round(HINGE / FIT_CELL)) + 1), dtype=bool))
    over = leaf & wall
    past = float(ndimage.distance_transform_edt(wall)[over].max()) * FIT_CELL if over.any() else 0.0
    faults = []
    if gap > FIT:
        leaks = opening[0].any() or opening[-1].any() or opening[:, -1].any()
        faults.append({"fault": "door does not fit", "gap": round(gap, 3),
                       "why": f"its opening stands {'over ' if leaks else ''}{gap * 100:.0f} cm clear of its outline "
                              f"(at most {FIT * 100:.0f}): the door is not the opening's shape and size"})
    if past > FIT:
        faults.append({"fault": "door does not fit", "over": round(past, 3),
                       "why": f"it lies over the wall {past * 100:.0f} cm past its opening's edge (at most "
                              f"{FIT * 100:.0f})"})
    return faults


# --- people -------------------------------------------------------------------------------------------------------

def under_gap(laid, points):
    """How far the lowest of `points` stands over the nearest surface straight under them (negative: sunk into it),
    and whose surface that is; (inf, None) when nothing lies under them."""
    origins = points + [0.0, RAY_START, 0.0]
    _, rays, owners, along = laid.hits(origins, np.tile([0.0, -1.0, 0.0], (len(origins), 1)))
    if not len(rays):
        return np.inf, None
    gaps = np.full(len(points), np.inf)
    whose = np.full(len(points), -1)
    order = np.argsort(along)[::-1]
    gaps[rays[order]] = along[order] - RAY_START
    whose[rays[order]] = owners[order]
    lowest = int(np.argmin(gaps))
    return float(gaps[lowest]), (laid.names[whose[lowest]] if np.isfinite(gaps[lowest]) else None)


def contact_of(laid, points):
    """A part's contact: its lowest skin's gap to what is under it, and that support."""
    if not len(points):
        return np.inf, None
    return under_gap(laid, points[np.argsort(points[:, 1])[:FOOT // 10]])


def walks(prim):
    """Whether a person moves through the stage's time (a walker laid with its route as time samples), not held still."""
    return any(op.GetAttr().GetNumTimeSamples() > 1 for op in UsdGeom.Xformable(prim).GetOrderedXformOps())


def person_faults(laid, name):
    """A person not standing on both feet (or sitting on its seat) within CONTACT of a support, or inside another
    object, or with a broken body."""
    body = laid.people[name]
    if body is None:
        return [{"fault": "no collision geometry", "why": "it has no skinned mesh to collide by"}]
    feet = {side[0]: contact_of(laid, body.points_of(*people.PARTS["feet"], side=side))
            for side in (people.LEFT, people.RIGHT)}
    if name in laid.walking or (name in laid.prims and walks(laid.prims[name])):  # a walker always has a foot in the air: its planted (lower) foot is held to CONTACT
        planted = min(feet, key=lambda side: abs(feet[side][0]) if np.isfinite(feet[side][0]) else np.inf)
        feet = {planted: feet[planted]}
    seat = contact_of(laid, body.points_on(body.seat_joints()))
    standing = all(abs(gap) <= CONTACT for gap, _ in feet.values())
    faults = []
    if not standing and not abs(seat[0]) <= CONTACT:
        for side, (gap, support) in feet.items():
            if not np.isfinite(gap):
                faults.append({"fault": "person floating", "foot": side, "gap": None,
                               "why": f"nothing lies under its {side} foot"})
            elif abs(gap) > CONTACT:
                kind = "person floating" if gap > 0 else "person sinks"
                faults.append({"fault": kind, "foot": side, "gap": round(gap, 3), "support": support,
                               "why": f"its {side} foot stands {abs(gap) * 100:.1f} cm "
                                      f"{'over' if gap > 0 else 'into'} {support} (at most {CONTACT * 100:.0f})"})
    mesh = body.mesh  # a crowd's copy's made once here, let go with its caches when its measures are done
    others = [other for other in laid.names if laid.roles[other] != "ground"
              and np.all(laid.boxes[laid.number[other]][0] <= mesh.bounds[1])
              and np.all(laid.boxes[laid.number[other]][1] >= mesh.bounds[0])]
    if others:
        faults += [{"fault": "penetration", "other": other, "depth": round(depth, 3),
                    "why": f"its skin lies {depth * 100:.1f} cm inside {other}"}
                   for other, depth in sorted(crossing_depths(laid, name, others, mesh, body.samples()).items())
                   if depth > TOLERANCE]
    return faults + people.shape_faults_of(body)


# --- walkways -----------------------------------------------------------------------------------------------------

def walked(laid):
    """The objects a place's own measures (its walkers' grid, its sight) are read from: its own walkers' objects
    (REACHED), else its own objects, else every object; never a neighbour's lent in (Place.lent: 2099's stairwell
    among the flat, square and street, 2026-11-30, took the square's blocks' boxes for its own, its sight 131 m and its
    grid 91 x 94 m where its own reach is 40, and its looks gathered the whole lent scene past 22 GB)."""
    own = [name for name in laid.names if name not in laid.lent]
    return [name for name in own if laid.roles[name] in REACHED] or own or laid.names


def grid_rectangle(laid):
    """The walkers' grid: every own shell, connector, door, structure, prop and mount (walked) with a metre round it
    (x, z low, high)."""
    boxes = np.array([laid.meshes[name].bounds for name in walked(laid)])
    low, high = boxes[:, 0].min(axis=0) - 1.0, boxes[:, 1].max(axis=0) + 1.0
    return low[0], low[2], high[0], high[2]


def door_window(laid, name):
    """The walkers' grid round a door, or round several (`name` a list: an airlock chamber's, scene_package.air_of)
    (x, z low, high): its leaf's box, its width and DOOR_REACH round it, within the
    whole grid (grid_rectangle). A swing or a slide changes the floor only where its leaf moves, so the floor a way
    keeps joined is judged there (the Moon base's 19 doors took 76 floors of the whole place, 47 s each)."""
    names = [name] if isinstance(name, str) else list(name)
    low = np.min([laid.meshes[one].bounds[0] for one in names], axis=0)
    high = np.max([laid.meshes[one].bounds[1] for one in names], axis=0)
    reach_out = max(float(np.max(laid.meshes[one].bounds[1] - laid.meshes[one].bounds[0])) for one in names) + DOOR_REACH
    whole = grid_rectangle(laid)
    return (max(whole[0], low[0] - reach_out), max(whole[1], low[2] - reach_out),
            min(whole[2], high[0] + reach_out), min(whole[3], high[2] + reach_out))


def walkers_grid(laid, near=None):
    """The walkers' grid's rectangle and grid, refused (within_memory) when its floor would not fit in MEMORY; `near`
    (a door's name) keeps only DOOR_REACH round that door's leaf (door_window)."""
    bounds = grid_rectangle(laid) if near is None else door_window(laid, near)
    grid = reach.Grid(bounds)
    cells = grid.shape[0] * grid.shape[1]
    within_memory(cells * SPAN_BYTES + CHUNK_BYTES, f"the walkers' grid ({bounds[2] - bounds[0]:.0f} x "
                  f"{bounds[3] - bounds[1]:.0f} m, {cells:,} cells of {reach.CELL} m, its edges set by "
                  f"{', '.join(widest(laid))})")
    return bounds, grid


def widest(laid):
    """The objects whose boxes set the walkers' grid's edges (grid_rectangle's): west, south, east and north."""
    names = walked(laid)
    boxes = np.array([laid.meshes[name].bounds for name in names])
    return list(dict.fromkeys(names[index] for index in (np.argmin(boxes[:, 0, 0]), np.argmin(boxes[:, 0, 2]),
                                                          np.argmax(boxes[:, 1, 0]), np.argmax(boxes[:, 1, 2]))))


def room_for_walkway(span_count, steps, clear):
    """reach.room_for_body for a way WALKWAY wide: the clear spans left once ERODED cells are taken off every border
    (a span missing a climbable step to a clear span on one of its four sides is a border), so a way of
    2 * ERODED + 1 cells is the narrowest kept: 7 cells of reach.CELL, 0.875 m, the nearest under WALKWAY."""
    starts, ends, axes = steps
    joined = clear[starts] & clear[ends]
    starts, ends, axes = starts[joined], ends[joined], axes[joined]
    ways = np.zeros((span_count, 4), dtype=bool)
    ways[starts, axes] = True
    ways[ends, axes + 2] = True
    near = clear & ~ways.all(axis=1)
    for _ in range(ERODED - 1):
        grown = near.copy()
        grown[ends[near[starts]]] = True
        grown[starts[near[ends]]] = True
        near = grown
    return clear & ~near


def door_fittings(laid):
    """{fitting: its door}: the objects mounted on a door's leaf (`score:support` wall:<door>: a peephole, a knob),
    which swing with it."""
    doors = set(laid.with_role("door"))
    supports = {name: (text_of(laid.prims[name], "score:support") or "").removeprefix("wall:") for name in laid.names}
    return {name: door for name, door in supports.items() if door in doors}


def leaf_fitted(laid, name, fittings=None):
    """A door's leaf and the fittings mounted on it (door_fittings, or `fittings` when read already) as one mesh, as
    laid: what moves when it opens."""
    fittings = door_fittings(laid) if fittings is None else fittings
    carried = [laid.meshes[fitting] for fitting, door in fittings.items() if door == name]
    return trimesh.util.concatenate([laid.meshes[name], *carried]) if carried else laid.meshes[name]


def floor_spans(laid, doors=None, near=None):
    """The walkers' grid, the meshes its floor is read from and every span of it (each span's cell and height):
    every object but a door's fittings, and each door's mesh as `doors` holds it (walkers_floor's); `near` a door's
    name, the floor only round it (door_window)."""
    bounds, grid = walkers_grid(laid, near)
    carried = set(door_fittings(laid))
    solid = [laid.meshes[name] for name in laid.names if laid.roles[name] != "door" and name not in carried] \
        + list((doors or {}).values())
    meshes = [mesh for mesh in (reach.over_grid(mesh, bounds) for mesh in solid) if mesh is not None]
    no_ground = lambda middles: np.full(len(middles), np.nan)  # noqa: E731 (every floor is a laid surface)
    room = lambda count: within_memory(count * FLOOR_BYTES + CHUNK_BYTES,  # noqa: E731
                                       f"{count:,} floor heights on the walkers' grid")
    span_cells, span_heights = reach.spans(*reach.floor_points(grid, meshes, no_ground, room))
    within_memory(len(span_cells) * SPAN_BYTES, f"the walkers' floor's {len(span_cells):,} spans")
    return grid, meshes, span_cells, span_heights


def walkers_floor(laid, doors=None, near=None):
    """Where a walker WALKWAY wide stands: the grid, each span's cell and height, which spans it stands on, and each
    span's piece (spans joined by steps no higher than a knee). `doors`: each door's mesh as it stands for the walkers
    (doors_standing, its fittings in it: leaf_fitted); None, every door open (the walkway check's: is every doorway a
    way). A door's fittings stand only as its mesh in `doors` holds them, so a door left out goes with them
    (door_fittings: a peephole on its leaf stood alone in the doorway, 2099 #161: the flat's front door) and an opened
    one carries them (flat@47's balcony glass stood in its doorway with the leaf slid away).
    `near`: a door's name, the floor only round it (door_window). A walker climbs the game player's step and needs
    its height (PLAYER_STEP, PLAYER_HEIGHT: the game's limits are the ones that count, #246)."""
    grid, meshes, span_cells, span_heights = floor_spans(laid, doors, near)
    clear = reach.clear_overhead(grid, meshes, span_cells, span_heights, PLAYER_HEIGHT)
    steps = reach.steps_between(grid, span_cells, span_heights, PLAYER_STEP)
    crouched = in_hatches(laid, grid, span_cells, span_heights)
    if crouched.any():  # through a hatch the walker crouches and steps over its sill (crouched_through)
        clear, steps = crouched_through(grid, meshes, span_cells, span_heights, crouched, clear, steps)
    standing = room_for_walkway(len(span_cells), steps, clear)
    return grid, span_cells, span_heights, standing, reach.components(len(span_cells), steps, standing)


def in_hatches(laid, grid, span_cells, span_heights):
    """Which spans stand in a hatch's way (a door marked CROUCH, place_build.door --crouch): within its leaf's width,
    HATCH_REACH either side of its plane, from a knee under its sill to its top."""
    inside = np.zeros(len(span_cells), dtype=bool)
    hatches = [name for name in laid.with_role("door") if text_of(laid.prims[name], CROUCH)]
    if not hatches or not len(span_cells):
        return inside
    middles = grid.middles()[span_cells]
    spots = np.column_stack([middles[:, 0], span_heights, middles[:, 1]])
    for name in hatches:
        middle, axes, half = frame_of(laid, name)
        sill = float(laid.meshes[name].bounds[0][1])
        off = spots - middle
        inside |= ((np.abs(off @ axes[0]) <= half[0]) & (np.abs(off @ axes[2]) <= half[2] + HATCH_REACH)
                   & (spots[:, 1] >= sill - CROUCH_KNEE) & (spots[:, 1] <= middle[1] + half[1]))
    return inside


def crouched_through(grid, meshes, span_cells, span_heights, crouched, clear, steps):
    """The clear spans and steps once a hatch's `crouched` spans are judged for a crouching walker: clear under
    CROUCH_HEAD, and steps up to CROUCH_KNEE between two of them (2099's capsule: a side hatch 1.1 m across, its sill
    0.26 m up, crossed crouching as crew do; #154)."""
    picked = np.flatnonzero(crouched)
    clear = clear.copy()
    clear[picked] |= reach.clear_overhead(grid, meshes, span_cells[picked], span_heights[picked], CROUCH_HEAD)
    low = reach.steps_between(grid, span_cells, span_heights, CROUCH_KNEE)
    both = crouched[low[0]] & crouched[low[1]]
    joined = np.concatenate([np.column_stack(steps), np.column_stack([part[both] for part in low])])
    joined = np.unique(joined, axis=0)
    return clear, (joined[:, 0], joined[:, 1], joined[:, 2])


def spans_near(grid, span_cells, span_heights, standing, spot, across=0.4):
    """The standing spans within `across` metres of a spot (x, z) and a knee of its height."""
    middles = grid.middles()[span_cells]
    near = np.hypot(middles[:, 0] - spot[0], middles[:, 1] - spot[2]) <= across
    return np.flatnonzero(standing & near & (np.abs(span_heights - spot[1]) <= reach.KNEE))


def door_sides(laid, name):
    """A door's two sides: {"front": spot, "back": spot}, each a body's depth out of its plane (WALKWAY/2 and 0.2 m past
    its leaf), at its foot."""
    middle, axes, half = frame_of(laid, name)
    foot = laid.meshes[name].bounds[0][1]
    sides = {}
    for side, sign in (("front", 1), ("back", -1)):
        spot = middle + axes[2] * sign * (half[2] + WALKWAY / 2 + 0.2)
        sides[side] = (np.array([spot[0], foot, spot[2]]), axes[2] * sign)
    return sides


def seat_side(laid, name):
    """A seat-entry door's (marked SEAT) side onto its seat, (side, its seat's distance from that side's spot), the
    side nearer the seat's surface; None for a door not marked, or (None, seat name) when the scene holds no such
    seat."""
    seat = text_of(laid.prims[name], SEAT)
    if not seat:
        return None
    if seat not in laid.meshes:
        return None, seat
    gaps = {side: nearest_to_surface(laid.meshes[seat], [spot]) for side, (spot, _) in door_sides(laid, name).items()}
    side = min(gaps, key=gaps.get)
    return side, gaps[side]


def walkway_targets(laid, joins=None):
    """Where the walkers must get to: each door's two sides (a body's depth out, at its foot) and the floor of each
    shell and connector (its box): {target name: spot (x, y, z)} and {target name: (low, high)}. A door leaf in a joined
    doorway (place.json `joins`, recorded from that leaf) leads into its neighbour on its far side: that side is the
    area's to judge (area/'s joins check walks a way through it, seated), never this place's alone (the pad's walkway
    hatch, whose far side is the capsule's, 2099 #161). A seat-entry door's side onto its seat (seat_side) is climbed
    into the seat, never walked (the capsule's hatch over the pilot's seat, 2099 #161): seat_faults judges it. A joined
    doorway with no leaf of it laid (`joins`, recorded from the doorway as laid: the pad's crew arm's end, onto the
    capsule) is a target on its own side, a body's depth in along its `inward` at its sill (joined_spots): pad@31's
    tower frame stood across the arm with nothing sent along it, 2099 #161. Every spot an object marks WAYS
    (way_spots: a switchback's foot and levels) is a target too."""
    spots, zones = {}, {}
    for name in laid.with_role("door"):
        joined = (joins or {}).get(name)
        inward = np.asarray(joined["inward"], float) if joined and joined.get("from") == f"the door leaf {name}" \
            else None
        onto_seat = (seat_side(laid, name) or (None,))[0]
        for side, (spot, outward) in door_sides(laid, name).items():
            if inward is not None and float(np.dot(outward, inward)) < 0.0:
                continue
            if side == onto_seat:
                continue
            spots[f"{name} ({side})"] = spot
    spots.update(joined_spots(laid, joins))
    spots.update(way_spots(laid))
    for name in laid.with_role("shell", "connector"):
        zones[name] = laid.meshes[name].bounds
    return spots, zones


def joined_spots(laid, joins):
    """Each joined doorway's own side where no door leaf of it is laid (its leaf's sides are door_sides'): {"<doorway>
    (joined)": its sill middle a body's depth (WALKWAY/2 and 0.2 m) in along its `inward`, at its sill}."""
    leaves = set(laid.with_role("door"))
    found = {}
    for name, joined in (joins or {}).items():
        if name in leaves:
            continue
        inward = np.asarray(joined["inward"], float)
        spot = np.asarray(joined["middle"], float) + inward / np.linalg.norm(inward) * (WALKWAY / 2 + 0.2)
        spot[1] = float(joined.get("sill", joined["middle"][1]))
        found[f"{name} (joined)"] = spot
    return found


def way_spots(laid):
    """The spots marked WAYS on the laid objects, in the scene's frame: {"<object> (<label>)": (x, y, z)} (a
    switchback's foot and each level it climbs to, so a climb broken anywhere leaves a level out of the walkers' one
    piece: 2099 #161, pad@30's stair, every flight stacked in one lane, passed the check with no way up it)."""
    found = {}
    for name in laid.names:
        marked = text_of(laid.prims[name], WAYS)
        if not marked:
            continue
        matrix = np.asarray(UsdGeom.Xformable(laid.prims[name]).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
        for label, spot in json.loads(marked).items():
            found[f"{name} ({label})"] = np.asarray(spot, float) @ matrix[:3, :3] + matrix[3, :3]
    return found


def seat_faults(laid):
    """Seat-entry doors (marked SEAT) whose seat is not in the scene or stands past SEAT_REACH of the door's side onto
    it: [{fault "walkway", target "<door> (seat)", why}]."""
    faults = []
    for name in laid.with_role("door"):
        found = seat_side(laid, name)
        if found is None:
            continue
        side, gap = found
        if side is None:
            faults.append({"fault": "walkway", "target": f"{name} (seat)",
                           "why": f"it opens onto the seat {gap}, which the scene does not hold"})
        elif gap > SEAT_REACH:
            faults.append({"fault": "walkway", "target": f"{name} (seat)", "gap": round(float(gap), 3),
                           "why": f"its seat stands {gap:.2f} m from its {side} side (at most {SEAT_REACH}): "
                                  f"no seat to climb into through it"})
    return faults


def walkway_faults(laid, joins=None):
    """Door sides and zones the walkers cannot reach from the rest on a way WALKWAY wide, and seat-entry doors with no
    seat in reach (seat_faults): [{target, why}] (a joined leaf's far side left to the area, walkway_targets)."""
    grid, span_cells, span_heights, standing, pieces = walkers_floor(laid)
    spots, zones = walkway_targets(laid, joins)
    reached = {name: set(pieces[spans_near(grid, span_cells, span_heights, standing, spot)])
               for name, spot in spots.items()}
    middles = grid.middles()[span_cells]
    for name, (low, high) in zones.items():
        inside = standing & (middles[:, 0] >= low[0]) & (middles[:, 0] <= high[0]) & (middles[:, 1] >= low[2]) \
            & (middles[:, 1] <= high[2]) & (span_heights >= low[1] - reach.KNEE) & (span_heights <= high[1])
        reached[name] = set(pieces[inside])
    counted = np.bincount([piece for found in reached.values() for piece in found], minlength=1)
    main = int(np.argmax(counted)) if counted.any() else None
    return [{"fault": "walkway", "target": name,
             "why": (f"no floor {WALKWAY} m wide to stand on there" if not found else
                     f"no way {WALKWAY} m wide joins it to the rest")}
            for name, found in sorted(reached.items()) if main not in found] + seat_faults(laid), \
        (grid, span_cells, span_heights, standing)


# --- a closed inside (owner 2026-11-19: a concept's cut is the camera's, never the building's) --------------------

def look_ways():
    """The ways a floor point looks: LOOK_AZIMUTHS round each ring of LOOK_ELEVATIONS, and straight up (n, 3)."""
    turns = np.radians(np.arange(LOOK_AZIMUTHS) * 360.0 / LOOK_AZIMUTHS)
    ways = [(np.cos(np.radians(up)) * np.cos(turn), np.sin(np.radians(up)), np.cos(np.radians(up)) * np.sin(turn))
            for up in LOOK_ELEVATIONS for turn in turns]
    return np.array(ways + [(0.0, 1.0, 0.0)])


def met(laid, origins, directions, length):
    """Whether each ray meets any solid of the place (a door as laid, shut in its opening; glass; a window) within
    `length`."""
    origins, directions = np.asarray(origins, float), np.asarray(directions, float)
    reached = np.zeros(len(origins), bool)
    for caster, _ in laid.casters(origins, directions, length):  # a part's nearest hit within `length`: met by it
        for start in range(0, len(origins), CAST_AT_ONCE):
            batch, ways = origins[start:start + CAST_AT_ONCE], directions[start:start + CAST_AT_ONCE]
            where, rays, _ = caster.cast(batch, ways, multiple_hits=False)
            reached[rays[np.linalg.norm(where - batch[rays], axis=1) <= length] + start] = True
    return reached


def look_points(floor):
    """Points LOOK_HEIGHTS over the walkers' floor (its standing spans, every LOOK_STRIDE on the plan): (n, 3)."""
    grid, span_cells, span_heights, standing = floor
    every = max(1, int(round(LOOK_STRIDE / reach.CELL)))
    columns, rows = np.unravel_index(span_cells, grid.shape)
    kept = standing & (columns % every == 0) & (rows % every == 0)
    middles = grid.middles()[span_cells[kept]]
    return np.concatenate([np.column_stack([middles[:, 0], span_heights[kept] + height, middles[:, 1]])
                           for height in LOOK_HEIGHTS]) if kept.any() else np.zeros((0, 3))


def sight(laid):
    """How far a look from the walkers' floor goes meeting nothing before it sees the outside: SEES, or across a
    bigger place the diagonal of its walkers' objects' box (grid_rectangle's), so a look from one wall always reaches the
    far one (#128, 2026-11-20: the hangar, 40 x 48 m and built closed, read 1156 points open, its looks running out 40 m
    along, short of its far walls). Seated, the box is its own objects' (walked), never a neighbour's lent in."""
    boxes = np.array([laid.meshes[name].bounds for name in walked(laid)])
    return max(SEES, float(np.linalg.norm(boxes[:, 1].max(axis=0) - boxes[:, 0].min(axis=0))))


def nearest_owners(laid, origins, directions, length, among=None):
    """The name of the first solid (of `among`, names; every one when None) each ray meets within `length`, or
    None."""
    named, _ = laid.nearest(origins, directions, among=among, length=length)
    return [laid.names[owner] if owner >= 0 else None for owner in named]


def rooms(laid, points):
    """Which covered points of an outside place stand in a room of a structure: the object over the point (its first
    solid straight up) closes it round on the level, its looks along the floor meeting that object, a door, or
    something mounted on it (`score:support` wall:<it>, a window or its glass) at least INSIDE_SHARE of the time. Under
    an awning, an arcade or a building's overhang the looks run out along the street or meet the building across it,
    so a covered stretch of the outside is no room (#128, 2026-11-20: the street's pavement under its buildings read
    711 points open). The looks pass through props (unmoved): a small room's furniture is not its walls (#154: a
    cluttered room read 0 of 76 covered points a room, so it passed empty). The cover must be built (BUILT): the
    hollow inside a fixed model, its own ledges read as floor, is no room (2099 #161: the pad's rocket read its engine
    bay and nose ledge open to the outside). Nor is an open frame's (score:lattice, place_build.lattice): a lattice
    tower's members stop most level looks yet it stands in the open air (2099 #161: the pad's tower frame read its
    decks and its foot as rooms open to the outside). Nor is a stair's (an object marking WAYS, launch_kit.switchback):
    its upper flight over each landing and its railings round it are no room's roof and walls (2099 #161, 2026-11-29:
    the pad's switchback read its landings, 88 points, open to the outside)."""
    covers = nearest_owners(laid, points, np.tile([0.0, 1.0, 0.0], (len(points), 1)), COVER)
    level = look_ways()[:LOOK_AZIMUTHS]
    seen = np.array(nearest_owners(laid, np.repeat(points, len(level), axis=0), np.tile(level, (len(points), 1)),
                                   sight(laid), unmoved(laid)), dtype=object).reshape(len(points), len(level))
    mounted_on = {name: (text_of(laid.prims[name], "score:support") or "").removeprefix("wall:")
                  for name in laid.names}
    closing = np.array([[owner is not None and (owner == cover or laid.roles[owner] == "door"
                                                or mounted_on[owner] == cover) for owner in row]
                        for cover, row in zip(covers, seen)], dtype=bool).reshape(len(points), len(level))
    built = np.array([cover is not None and laid.roles[cover] in BUILT and not laid.prims[cover].HasAttribute(
        place_build.LATTICE) and not laid.prims[cover].HasAttribute(WAYS) for cover in covers], dtype=bool)
    return built & (closing.mean(axis=1) >= INSIDE_SHARE)


def unmoved(laid):
    """Every object a level look may be stopped by: all but props (a room's furniture, a stall's goods)."""
    return [name for name in laid.names if laid.roles[name] != "prop"]


def walled(laid, points):
    """Which covered points of an inside place stand among walls: their level looks (props passed through, unmoved)
    meet a solid within `sight` at least INSIDE_SHARE of the time. A porch, stoop or landing under a roof outside the
    walls looks out along its open sides, so it is no inside (#154: the airlock's landing under its porch roof read 6
    points open)."""
    level = look_ways()[:LOOK_AZIMUTHS]
    owners, _ = laid.nearest(np.repeat(points, len(level), axis=0), np.tile(level, (len(points), 1)),
                             among=unmoved(laid), length=sight(laid))
    reached = owners >= 0
    return reached.reshape(len(points), len(level)).mean(axis=1) >= INSIDE_SHARE


def look_floor(laid):
    """The walkers' floor the looks start from: every door shut in its doorway as laid, never swung open, since the
    looks meet each door shut (a gap no door, as laid, shut, closes); an open leaf lets the floor run through its
    doorway and its frame's points look out past it (#128, 2026-11-20: storage's two open points stood in
    door_1.storage's frame; #154: an airlock's outer door marked to open always read open)."""
    fittings = door_fittings(laid)
    return walkers_floor(laid, {name: leaf_fitted(laid, name, fittings) for name in laid.with_role("door")})[:4]


def seat_eyes(laid):
    """Where a walker climbed into a seat through its door (a door marked SEAT) looks from: SEATED_EYE over the floor
    under the seat's middle (its box's foot), (n, 3). A seat-in cabin has no standing room (2099's capsule: its pilot's
    seat fills the floor under its 2 m ceiling), so its walkers' floor is only its roof outside, and its inside is
    looked at from the seat."""
    eyes = []
    for name in laid.with_role("door"):
        seat = text_of(laid.prims[name], SEAT)
        if seat in laid.meshes:
            low, high = laid.meshes[seat].bounds
            eyes.append([(low[0] + high[0]) / 2.0, low[1] + SEATED_EYE, (low[2] + high[2]) / 2.0])
    return np.asarray(eyes, float).reshape(-1, 3)


def roofless(looked, covered):
    """An inside place whose walkers' floor is less than ROOFED under a roof, slab or flight within COVER (or has no
    floor to look from): no roof or ceiling, so its looks would judge nothing and pass empty (#128, 2026-11-20: the
    stored engineroom@1, its roof left out, read open 0). [{fault, why}] and how many floor points stand uncovered."""
    if not looked:
        return [{"fault": "no roof", "why": "no walkers' floor to look from: the closed-inside check judges nothing"}], 1
    share = 1.0 - covered / looked
    return [{"fault": "no roof", "why": f"{share:.0%} of the walkers' floor ({looked - covered} of {looked} look points) "
                                        f"has no roof, slab or flight within {COVER:.0f} m over it: an inside place "
                                        f"without its roof or ceiling (build it; an outside place is place.json `kind` "
                                        f"outside)"}], looked - covered


def through_joins(origins, directions, joins):
    """Whether each ray passes through a joined doorway (place.json `joins`: its sill middle, inward way, width, sill
    and head in the scene's frame): the place joined there closes it, whichever of the two lays its leaf (#154: the
    stairwell's joined storey read open to the void until a leaf was laid)."""
    passed = np.zeros(len(origins), bool)
    for spot in (joins or {}).values():
        middle, inward = np.asarray(spot["middle"], float), np.asarray(spot["inward"], float)
        across = np.cross([0.0, 1.0, 0.0], inward)
        facing = directions @ inward
        along = np.where(np.abs(facing) > 1e-9, (middle - origins) @ inward / np.where(facing == 0, 1, facing), -1.0)
        where = origins + directions * along[:, None]
        passed |= (along > 0) & (np.abs((where - middle) @ across) <= spot["wide"] / 2) \
            & (where[:, 1] >= spot["sill"]) & (where[:, 1] <= spot["head"])
    return passed


def open_faults(laid, outside=False, joins=None, lent=()):
    """An inside place with less than ROOFED of its walkers' floor covered, and no seat-entry door's seat under a roof
    (seat_eyes), is told `roofless`, never passed empty. Every look from the walkers' floor (look_floor) or a seated
    walker's eyes inside the place (a point under a roof, slab or flight within
    COVER among walls, `walled`, whose looks meet a solid INSIDE_SHARE of the time or more; in an `outside` place, place.json `kind`, only a
    point in a structure's room, `rooms`) that meets nothing within its `sight`: the inside sees the sky or the outside
    through a gap no door, window or glass closes (a cut-away built into the walls); a joined doorway (`joins`,
    place.json) is closed by its neighbour (through_joins). [{fault, at, towards, why}] (at
    most SHOWN_OPEN, each from another point) and how many inside points see out. Seated among neighbours (`lent`,
    their objects' names: check), only a point of the place's own floor and roof is looked from (own_spots)."""
    floor, seats, ways = look_points(look_floor(laid)), seat_eyes(laid), look_ways()
    if lent:
        floor = floor[own_spots(laid, floor, lent)]
        seats = seats[own_spots(laid, seats, lent)] if len(seats) else seats
    points = np.concatenate([floor, seats])
    covered = met(laid, points, np.tile([0.0, 1.0, 0.0], (len(points), 1)), COVER)
    on_floor, seated = covered[:len(floor)], covered[len(floor):]
    if not outside and not seated.any() and (not len(floor) or on_floor.mean() < ROOFED):
        return roofless(len(floor), int(on_floor.sum()))
    points = points[covered]
    if len(points):
        points = points[rooms(laid, points) if outside else walled(laid, points)]
    if not len(points):
        return [], 0
    origins, directions = np.repeat(points, len(ways), axis=0), np.tile(ways, (len(points), 1))
    seeing_far = sight(laid)
    reached = (met(laid, origins, directions, seeing_far)
               | through_joins(origins, directions, joins)).reshape(len(points), len(ways))
    inside = reached.mean(axis=1) >= INSIDE_SHARE
    seeing = np.flatnonzero(inside & ~reached.all(axis=1))
    faults = []
    for number in seeing[:SHOWN_OPEN]:
        towards = ways[np.flatnonzero(~reached[number])[0]]
        at = np.round(points[number], 2).tolist()
        faults.append({"fault": "open to the outside", "at": at, "towards": np.round(towards, 2).tolist(),
                       "why": f"from the walkers' floor at {at} the look towards {np.round(towards, 2).tolist()} "
                              f"meets nothing within {seeing_far:.0f} m: a gap no door, window or glass closes (build the "
                              f"inside closed; a cut-away is the camera's, place.json `cut`)"})
    return faults, len(seeing)


# --- the walkers' ground and routes (sim body, scene clips) -------------------------------------------------------

def opens(laid, name):
    """Whether a door swings open for the walkers: its OPENS mark (owner 2026-11-18: the stairwell's woman "does just
    walk through the door"); a door without it stays shut."""
    return bool(text_of(laid.prims[name], OPENS))


def turned(mesh, hinge, degrees):
    """A mesh turned about the scene's up axis through `hinge` (x, y, z) by `degrees` (right-handed, as USD's
    rotateY)."""
    return mesh.copy().apply_transform(trimesh.transformations.rotation_matrix(np.radians(degrees), (0, 1, 0), hinge))


def inward(laid, middle, through, depth=0.0):
    """The side of a door's plane (+1, -1 along `through`) the shell or connector it is set in lies on (the one whose
    box holds the door's middle), else a structure's (blocks-built walls, #154: the capsule's hatch) whose box's
    middle stands INWARD_LEAST or more off the door's plane; None when it is set in none. A box holds the middle
    when it lies within `depth` (the door's half depth) of it along `through`: a door set at its room's edge (2099's
    flat@48, 2026-11-30: its front door's middle 7 cm past its room's wall face). The place's own objects only, never
    its backdrop (Place.backdrop: flat@48's front door read the stairwell's shaft, laid there as a backdrop, as its
    inside and swung across the stair head)."""
    reach_through = np.abs(through) * depth
    for roles, least in ((("shell", "connector"), 0.0), (("structure",), INWARD_LEAST)):
        for name in laid.with_role(*roles):
            if name in laid.backdrop:
                continue
            low, high = laid.meshes[name].bounds
            off = ((low + high) / 2 - middle) @ through
            if np.all(middle >= low - reach_through) and np.all(middle <= high + reach_through) and abs(off) >= least:
                return 1.0 if off >= 0 else -1.0
    return None


def moves_by(laid, name):
    """How a door opens (MOVE): "slide" when marked so, else "hinge"."""
    return "slide" if text_of(laid.prims[name], MOVE) == "slide" else "hinge"


def floor_kept(standing, pieces):
    """The walkers' floor's standing pieces' sizes in cells, largest first, compared in turn: a door's open leaf that
    keeps the largest piece whole but cuts another in two ranks below one that cuts nothing (stairwell@32's entrance
    door hinged at its jamb by the stair's foot: the street's side the largest piece either way, its open leaf cut
    the core's floor from the foot of its flight and walled the walkers in at it, 2099 #161)."""
    sizes = np.bincount(pieces[standing]) if standing.any() else np.zeros(0, dtype=int)
    return tuple(sorted((int(size) for size in sizes if size), reverse=True))


def swing_of(laid, name, toward=None):
    """An opening door's swing: its hinge (an edge of its leaf, on its middle's plane) and its turn (SWING), the leaf
    swinging to the side `toward` (+1 or -1 along its through axis: a pressure door's high-pressure side,
    scene_package.locks_of), else into the shell it is set in (an entrance opens inward; either way when in none), on
    the hinge whose open leaf keeps the walkers' floor most whole (floor_kept: an open leaf never cuts a way off),
    then whose free half, above a knee, stands farthest (up to ROOM) from every other solid but the ground:
    {"hinge": [x, y, z], "degrees": d}."""
    middle, axes, half = frame_of(laid, name)
    leaf, others = laid.meshes[name], [laid.number[other] for other in laid.names
                                       if other != name and laid.roles[other] != "ground"]
    side = toward if toward is not None else inward(laid, middle, axes[2], half[2])
    best = None
    for edge in (1.0, -1.0):
        hinge = middle + axes[0] * half[0] * edge
        for degrees in (SWING, -SWING):
            opened = turned(leaf, hinge, degrees)
            if side is not None and (opened.centroid - middle) @ axes[2] * side < 0:
                continue
            *_, standing, pieces = walkers_floor(laid, {name: opened}, near=name)
            joined = floor_kept(standing, pieces)
            points = np.asarray(opened.vertices)
            free = points[(np.hypot(*(points - hinge)[:, [0, 2]].T) > half[0])
                          & (points[:, 1] > leaf.bounds[0][1] + reach.KNEE)]
            low, high = opened.bounds
            near, _ = laid.triangles_in(low - ROOM, high + ROOM, among=others)
            room = ROOM if not len(near) or not len(free) else min(ROOM, nearest_to_surface(
                trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(near.reshape(-1, 3), np.arange(3 * len(near)).reshape(
                    -1, 3), ROOM / 2), process=False), np.unique(free, axis=0)))  # edges cut to half ROOM, so the
            # nearest search keeps only the points near the least (the garage door beside a 17 m wall face: 434 s)
            if best is None or (joined, round(room, 3)) > best[0]:
                best = ((joined, round(room, 3)), {"hinge": np.round(hinge, 4).tolist(), "degrees": degrees})
    return best[1]


def overlap(low, high, boxes):
    """The volume a box (low, high) shares with each of the boxes (n x 2 x 3), summed."""
    sides = np.clip(np.minimum(high, boxes[:, 1]) - np.maximum(low, boxes[:, 0]), 0.0, None)
    return float(sides.prod(axis=1).sum())


def slide_of(laid, name):
    """An opening sliding door's slide: its leaf moved its own width along its face (frame_of's across axis), the way
    whose open leaf keeps the walkers' floor most whole (floor_kept), then whose box crosses the least of every other
    solid's but the ground's (it slides alongside its fixed pane or into its wall's pocket, not across a wall
    standing out of the face): {"by": [x, y, z]}."""
    middle, axes, half = frame_of(laid, name)
    leaf = laid.meshes[name]
    boxes = np.array([laid.boxes[laid.number[other]] for other in laid.names
                      if other != name and laid.roles[other] != "ground"]).reshape(-1, 2, 3)
    best = None
    for way in (1.0, -1.0):
        by = axes[0] * 2 * half[0] * way
        opened = leaf.copy().apply_translation(by)
        *_, standing, pieces = walkers_floor(laid, {name: opened}, near=name)
        joined = floor_kept(standing, pieces)
        crossed = overlap(*opened.bounds, boxes)
        if best is None or (joined, -round(crossed, 6)) > best[0]:
            best = ((joined, -round(crossed, 6)), {"by": np.round(by, 4).tolist()})
    return best[1]


def pressure_sides(laid):
    """{door: +1 or -1 along its through axis} for every pressure door of an airlock chamber: the side it opens to
    (scene_package.locks_of: the chamber for its outer door, away from it for its inner)."""
    from score.stages.place_build import scene_package
    return {name: door["toward"] for name, door in scene_package.locks_of(laid)[0].items() if "toward" in door}


def opening(laid, name, toward=None):
    """How an opening door opens for the walkers: slid aside, {"by"} (slide_of), when it slides (MOVE), else swung,
    {"hinge", "degrees"} (swing_of, to the side `toward` when given: a pressure door's, pressure_sides)."""
    return slide_of(laid, name) if moves_by(laid, name) == "slide" else swing_of(laid, name, toward)


def opened_leaf(laid, name, how, leaf=None):
    """A door's leaf (or `leaf`, its mesh with its fittings: leaf_fitted) as it stands opened `how` (opening): moved
    by its slide, or turned about its hinge."""
    leaf = laid.meshes[name] if leaf is None else leaf
    if "by" in how:
        return leaf.copy().apply_translation(how["by"])
    return turned(leaf, how["hinge"], how["degrees"])


def doors_standing(laid):
    """{door: its mesh as it stands for the walkers}: a shut door its own leaf (a solid in its doorway), one marked
    OPENS its leaf opened (opening: slid aside, or swung, a pressure door to its high-pressure side), so its doorway
    is a way and the open leaf is walked round; each with the fittings on its leaf (leaf_fitted), moved with it. A
    neighbour's door lent in whose swing meets none of the place's own walkers' grid (in_own_grid) stands as laid: its
    swing is its own place's, and it changes no floor here (2099's capsule among the pad: the tower's doors, 17 m off,
    read an empty grid round them)."""
    fittings = door_fittings(laid)
    standing = {name: leaf_fitted(laid, name, fittings) for name in laid.with_role("door")}
    opened = [name for name in standing if opens(laid, name) and (name not in laid.lent or in_own_grid(laid, name))]
    toward = pressure_sides(laid) if opened else {}
    for name in opened:
        standing[name] = opened_leaf(laid, name, opening(laid, name, toward.get(name)), standing[name])
    return standing


def in_own_grid(laid, name):
    """Whether a door's window (door_window: its leaf and the reach round it) meets the place's own walkers' grid."""
    low_x, low_z, high_x, high_z = door_window(laid, name)
    return low_x < high_x and low_z < high_z


def solids(folder):
    """{object: its triangles in the scene's frame (n x 3 x 3)} of every object a walker may stand on or run into:
    each one the check reads, every door as it stands for the walkers (doors_standing: shut, or swung open), characters
    never."""
    return dict(each_solid(folder))


def each_solid(folder):
    """solids' (object, triangles) one object at a time, none kept here or in its mesh's cache (the square's 118
    million faces as one dict of triangles, 72 bytes a face, beside the meshes' cached copies, ran the area's seating
    out of 22 GB, 2099 #161 2026-11-30)."""
    stage, place = place_build.opened(folder)
    laid = Place(stage, place)
    carried = door_fittings(laid)  # each stands in its door's mesh, moved with its leaf (doors_standing)
    for name in laid.names:
        if laid.roles[name] != "door" and name not in carried:
            yield name, triangles_of(laid.meshes[name])
    for name, mesh in doors_standing(laid).items():
        yield name, triangles_of(mesh)


def triangles_of(mesh):
    """A mesh's triangles (n x 3 x 3), made from its vertices and faces, never left in its cache as trimesh's own
    `triangles` is."""
    return np.asarray(mesh.vertices)[np.asarray(mesh.faces)]


def span_at(grid, span_cells, span_heights, standing, spot):
    """The standing span nearest a spot (x, y, z) within a knee of its height; Refused when none is."""
    middles = grid.middles()[span_cells]
    near = standing & (np.abs(span_heights - spot[1]) <= reach.KNEE)
    if not near.any():
        raise place_build.Refused(f"no floor a walker stands on within a knee of {np.round(spot, 2).tolist()}")
    candidates = np.flatnonzero(near)
    return int(candidates[np.argmin(np.hypot(middles[candidates, 0] - spot[0], middles[candidates, 1] - spot[2]))])


def in_sight(points, standing_at):
    """Whether a straight line between two route points keeps to the walkers' floor: every sample along it, a fifth of
    a cell apart, over a standing span within half a knee of the line's height there."""
    start, end = points
    count = max(2, int(np.linalg.norm(end[[0, 2]] - start[[0, 2]]) / (reach.CELL / 5)) + 1)
    return all(standing_at(start + (end - start) * share) for share in np.linspace(0.0, 1.0, count))


def straightened(path, standing_at):
    """The grid path's corners alone: from each kept point, the farthest later point in sight of it."""
    kept, at = [path[0]], 0
    while at < len(path) - 1:
        reach_to = at + 1
        for later in range(len(path) - 1, at + 1, -1):
            if in_sight((path[at], path[later]), standing_at):
                reach_to = later
                break
        kept.append(path[reach_to])
        at = reach_to
    return np.array(kept)


def rounded(corners, radius=ROUND):
    """The corners' route with each inner corner turned through a quadratic curve from `radius` before it to `radius`
    after it (at most a third of either leg), so a walker's heading turns over a few steps, not in one frame."""
    if len(corners) < 3:
        return corners
    points = [corners[0]]
    for before, corner, after in zip(corners[:-2], corners[1:-1], corners[2:]):
        into = min(radius, np.linalg.norm((corner - before)[[0, 2]]) / 3)
        out = min(radius, np.linalg.norm((after - corner)[[0, 2]]) / 3)
        first = corner + (before - corner) / np.linalg.norm((before - corner)[[0, 2]]) * into
        last = corner + (after - corner) / np.linalg.norm((after - corner)[[0, 2]]) * out
        for share in np.linspace(0.0, 1.0, TURN_POINTS):
            points.append((1 - share) ** 2 * first + 2 * (1 - share) * share * corner + share ** 2 * last)
    points.append(corners[-1])
    return np.array(points)


def route(folder, through):
    """A walker's route through the given spots (x, y, z) on the walkers' floor WALKWAY wide (the check's own, every
    door as it stands for the walkers: a shut one a solid, one marked OPENS swung open): the shortest way over standing spans between each spot and the next, its corners kept and rounded.
    [[x, y, z], ...] and its length along the ground; Refused when a spot has no floor or no way joins two."""
    stage, place = place_build.opened(folder)
    return route_on(Place(stage, place), through)


def route_on(laid, through, doors=None):
    """`route` over a Place already read (area/: the objects of two joined places round their doorway, seated), each
    door as `doors` stands it ({}: every doorway open, the walkway check's); every door as it stands for the walkers
    when None."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    grid, span_cells, span_heights, standing, pieces = walkers_floor(laid, doors_standing(laid) if doors is None
                                                                     else doors)
    starts, ends, _ = reach.steps_between(grid, span_cells, span_heights)
    both = standing[starts] & standing[ends]
    graph = coo_matrix((np.full(both.sum(), reach.CELL), (starts[both], ends[both])), shape=(len(span_cells),) * 2)
    graph = graph.tocsr()
    middles = grid.middles()[span_cells]
    spans = [span_at(grid, span_cells, span_heights, standing, np.asarray(spot, float)) for spot in through]
    legs = [] if len(spans) > 1 else [[spans[0]]]
    for start, end in zip(spans[:-1], spans[1:]):
        distances, before = dijkstra(graph, directed=False, indices=start, return_predecessors=True)
        if not np.isfinite(distances[end]):
            raise place_build.Refused(f"no way {WALKWAY} m wide joins {np.round(middles[start], 2).tolist()} to "
                             f"{np.round(middles[end], 2).tolist()}")
        leg, at = [], end
        while at != start:
            leg.append(at)
            at = before[at]
        legs.append([start, *leg[::-1]])
    cell_of = {}
    for span in np.flatnonzero(standing):
        cell_of.setdefault(int(span_cells[span]), []).append(float(span_heights[span]))

    def standing_at(point):
        column = int(np.floor((point[0] - (grid.xs[0] - reach.CELL / 2)) / reach.CELL))
        row = int(np.floor((point[2] - (grid.zs[0] - reach.CELL / 2)) / reach.CELL))
        if not (0 <= column < grid.shape[0] and 0 <= row < grid.shape[1]):
            return False
        heights = cell_of.get(int(np.ravel_multi_index((column, row), grid.shape)), [])
        return any(abs(height - point[1]) <= reach.KNEE / 2 for height in heights)

    corners = [straightened(np.column_stack([middles[leg, 0], span_heights[leg], middles[leg, 1]]), standing_at)
               for leg in legs]  # each leg on its own, so every given spot stays a corner of the route
    walked = rounded(np.concatenate([corners[0], *[leg[1:] for leg in corners[1:]]]))
    length = float(np.linalg.norm(np.diff(walked[:, [0, 2]], axis=0), axis=1).sum())
    return np.round(walked, 4).tolist(), round(length, 3)


# --- connectors ---------------------------------------------------------------------------------------------------

def connector_axis(mesh):
    """A tube's two ends (its axis' ends, at its middle height) and its half width. The axis is the level way its
    skin's faces turn least towards (a tube's skin faces out across its axis, weighed by area), so neither a tube as
    wide as it is long nor a finely cut end wall turns it across the tube."""
    normals = np.asarray(mesh.face_normals)[:, [0, 2]] * np.sqrt(np.asarray(mesh.area_faces))[:, None]
    _, vectors = np.linalg.eigh(normals.T @ normals)
    axis = vectors[:, 0]
    points = np.asarray(mesh.vertices)
    flat = points[:, [0, 2]] - points[:, [0, 2]].mean(axis=0)
    along = flat @ axis
    middle = points.mean(axis=0)
    direction = np.array([axis[0], 0.0, axis[1]])
    ends = [middle + direction * along.min(), middle + direction * along.max()]
    return ends, direction, float(np.abs(flat @ np.array([-axis[1], axis[0]])).max())


def ring_distance(mesh, ring):
    """How far an end ring comes to a mesh: its nearest point's distance, or, when the mesh's box lies further than
    JOIN from the ring's, that box gap (a lower bound, so a far shell is never searched point by point)."""
    low, high = mesh.bounds
    box_gap = float(np.linalg.norm(np.maximum(0.0, np.maximum(low - ring.max(axis=0), ring.min(axis=0) - high))))
    if box_gap > JOIN:
        return box_gap
    return nearest_to_surface(mesh, ring)


def nearest_to_surface(mesh, points, chunk=8, pairs=PAIRS):
    """The least distance from any of `points` to the mesh's surface, exact: only the points whose nearest vertex lies
    within the mesh's longest edge of the least such vertex distance can be nearest (any point of a face lies within
    its longest edge of one of its corners), searched nearest first, `chunk` points at a time, each against only the
    faces whose box comes within the least distance found so far (or its own nearest vertex's, when that is less), at
    most `pairs` point and face pairs held at once; so a dense made model (half a million faces, TRELLIS.2's) and a
    ring standing a hand off it cost no more memory than a small one (they took 8 GB at once; the capsule's hatch,
    beside 1.2 million faces of its frame and portholes, took a package past 12 GB through trimesh's closest_point,
    which holds every pair of a chunk's points and the faces in their boxes at once)."""
    from scipy.spatial import cKDTree
    points = np.asarray(points, dtype=np.float64)
    vertex_gaps = cKDTree(np.asarray(mesh.vertices)).query(points)[0]
    longest = float(mesh.edges_unique_length.max()) if len(mesh.edges_unique) else 0.0
    order = np.argsort(vertex_gaps)
    order = order[vertex_gaps[order] <= vertex_gaps.min() + longest]
    tree, triangles, least = mesh.triangles_tree, mesh.triangles, float(vertex_gaps.min())
    for start in range(0, len(order), chunk):
        chosen = points[order[start:start + chunk]]
        reach_out = np.minimum(vertex_gaps[order[start:start + chunk]], least)[:, None] + trimesh.tol.merge
        faces, counts = tree.intersection_v(chosen - reach_out, chosen + reach_out)
        faces = np.asarray(faces, dtype=np.int64)
        owners = np.repeat(np.arange(len(chosen)), np.asarray(counts, dtype=np.int64))
        for at in range(0, len(faces), pairs):
            gaps = trimesh.triangles.closest_point(triangles[faces[at:at + pairs]], chosen[owners[at:at + pairs]])
            least = min(least, float(np.linalg.norm(gaps - chosen[owners[at:at + pairs]], axis=1).min()))
    return least


def surface_gaps(mesh, points, chunk=8, pairs=PAIRS):
    """Each of `points`' distance to the mesh's surface, exact, at most `pairs` point and face pairs held at once:
    each point weighed against only the faces whose box comes within its nearest vertex's distance (its nearest face
    lies no further), `chunk` points at a time. trimesh's closest_point holds every pair of all its points at once
    (2099's square, 2026-11-29: a mount's MOUNT_SAMPLES points beside its wall took the check past 37 GB)."""
    from scipy.spatial import cKDTree
    points = np.asarray(points, dtype=np.float64)
    gaps = cKDTree(np.asarray(mesh.vertices)).query(points)[0]
    tree, triangles = mesh.triangles_tree, mesh.triangles
    for start in range(0, len(points), chunk):
        chosen, held = points[start:start + chunk], gaps[start:start + chunk]
        reach_out = held[:, None] + trimesh.tol.merge
        faces, counts = tree.intersection_v(chosen - reach_out, chosen + reach_out)
        faces = np.asarray(faces, dtype=np.int64)
        owners = np.repeat(np.arange(len(chosen)), np.asarray(counts, dtype=np.int64))
        for at in range(0, len(faces), pairs):
            near = trimesh.triangles.closest_point(triangles[faces[at:at + pairs]], chosen[owners[at:at + pairs]])
            np.minimum.at(held, owners[at:at + pairs], np.linalg.norm(near - chosen[owners[at:at + pairs]], axis=1))
    return gaps


def connector_faults(laid, name, floor):
    """A connector with an end joined to nothing (a shell, wall, another connector, or a door closing it: an
    airlock's outer end), or no walkable floor along it."""
    mesh = laid.meshes[name]
    ends, direction, _ = connector_axis(mesh)
    points = np.asarray(mesh.vertices)
    structure = [other for other in laid.with_role("shell", "structure", "connector", "door") if other != name]
    faults = []
    for label, end in zip(("start", "end"), ends):
        ring = points[np.abs((points - end) @ direction) <= 0.15]
        nearest = min((ring_distance(laid.meshes[other], ring) for other in structure), default=np.inf)
        if nearest > JOIN:
            faults.append({"fault": "connector", "end": label, "gap": round(nearest, 3) if np.isfinite(nearest) else None,
                           "why": f"its {label} joins nothing: the nearest shell or wall is "
                                  f"{nearest:.2f} m from its end ring"})
    grid, span_cells, span_heights, standing = floor
    floor_y = mesh.bounds[0][1]
    length = float(np.linalg.norm(ends[1] - ends[0]))
    stations = [ends[0] + direction * along for along in np.arange(CONNECTOR_STEP, length - CONNECTOR_STEP / 2,
                                                                       CONNECTOR_STEP)]
    missing = [station for station in stations
               if not len(spans_near(grid, span_cells, span_heights, standing,
                                     np.array([station[0], floor_y, station[2]]), across=0.3))
               and not len(spans_near(grid, span_cells, span_heights, standing,
                                      np.array([station[0], floor_y + 0.3, station[2]]), across=0.3))]
    if missing:
        faults.append({"fault": "connector", "unwalkable": round(len(missing) * CONNECTOR_STEP, 2),
                       "why": f"no walkable floor {WALKWAY} m wide over {len(missing) * CONNECTOR_STEP:.2f} m of its "
                              f"{length:.2f} m"})
    return faults


# --- settle in MuJoCo ---------------------------------------------------------------------------------------------

def held_by(laid, name):
    """The objects this one holds (their box middle inside its box), and the mounts it holds up (`score:support`
    wall:<it>, or a run strung `between` it and another): left out of its statics, since its one convex hull would
    close over what a cabinet stores, and a string tied to a pole's head lies in the pole's hull, which would push the
    pole off as it settles (2099's square, 2026-12-01: its lantern poles, each holding its string's end, read moving
    48 to 73 cm). What holds it stays in: a laptop on a desk with a raised back lies inside the desk's box and rests on
    its top's triangles, and so does a holder whose middle lies in what it holds, being the larger (2099's flat r13,
    2026-12-01: the wash stand's middle inside its bucket's box, so the stand was left out of the bucket's statics and
    the bucket fell 4.9 m through its shelf)."""
    low, high = laid.meshes[name].bounds
    held = []
    for other in laid.overlapping(name):
        other_low, other_high = laid.meshes[other].bounds
        middle = (other_low + other_high) / 2
        smaller = np.prod(other_high - other_low) < np.prod(high - low)
        if laid.roles[other] in ("prop", "mount") and smaller and np.all((middle >= low) & (middle <= high)):
            held.append(other)
        elif laid.roles[other] == "mount" and holds_up(laid.prims[other], name):
            held.append(other)
    return held


def holds_up(prim, name):
    """Whether the mount `prim` is held up by the object `name`: mounted on it (`score:support` wall:<name>) or a run
    strung between it and another (`score:relation` between <first> <last>)."""
    relation = (text_of(prim, "score:relation") or "").split()
    return text_of(prim, "score:support") == f"wall:{name}" or (relation[:1] == ["between"] and name in relation[1:])


def statics_near(laid, name, colliders, hull):
    """The triangles near a loose object that its settle model holds still: every other object's within NEAR of its
    `hull` (the points MuJoCo collides it by, `near_hull`), an adopted object's (`colliders`, #155) as its own MuJoCo
    physics collides, the object and what it holds left out. Only faces near the body: a face in its box but past
    NEAR of its hull is none it rests on or meets as it settles (2099's square, 2026-11-30: palm_q2's box met two
    flags' 959,000 faces, its hull 25,569, a model of 15 GB)."""
    low, high = colliders.get(name, laid.meshes[name]).bounds
    low, high = low - NEAR, high + NEAR
    left_out = {laid.number[other] for other in [name, *held_by(laid, name)]}
    found = [near_hull(triangles, hull) for triangles, _ in
             laid.parts_in(low, high, without=left_out | {laid.number[other] for other in colliders})]
    for other, collider in colliders.items():
        if laid.number[other] in left_out:
            continue
        triangles = collider.triangles
        meets = np.all(triangles.max(axis=1) >= low, axis=1) & np.all(triangles.min(axis=1) <= high, axis=1)
        found.append(near_hull(triangles[meets], hull))
    return np.concatenate(found) if found else np.zeros((0, 3, 3))


def near_hull(triangles, hull):
    """The triangles (n, 3, 3) not wholly past NEAR of the convex hull of the points `hull` along one of its faces'
    normals (each plane at the hull's own farthest point along it, so a flat hull's turned normals hold too): every
    face within NEAR of the hull is kept, HULL_CHUNK at a time."""
    normals = trimesh.convex.convex_hull(hull).face_normals
    limits = (hull @ normals.T).max(axis=0) + NEAR
    kept = []
    for start in range(0, len(triangles), HULL_CHUNK):
        part = triangles[start:start + HULL_CHUNK]
        past = np.zeros(len(part), bool)
        for first in range(0, len(normals), 16):
            along = np.einsum("tcj,fj->tcf", part, normals[first:first + 16])
            past |= np.any(np.all(along > limits[first:first + 16], axis=1), axis=1)
        kept.append(part[~past])
    return np.concatenate(kept) if kept else np.zeros((0, 3, 3))


@contextlib.contextmanager
def mujoco_chosen(laid, name):
    """An object's prim with its asset's MuJoCo physics variant chosen (usd_physics.engine_chosen: the variant set
    named for the engine, as a SimReady asset authors it) in the stage's session layer, the stage's own choice put
    back after, so what the scene shows never changes."""
    prim = laid.prims[name]
    stage, path = prim.GetStage(), prim.GetPath()
    with Usd.EditContext(stage, stage.GetSessionLayer()):
        chosen = usd_physics.engine_chosen(prim, "MuJoCo")
        try:
            yield stage.GetPrimAtPath(path)
        finally:
            for engine in chosen:
                stage.GetPrimAtPath(path).GetVariantSet(engine).ClearVariantSelection()
            laid.prims[name] = stage.GetPrimAtPath(path)  # a new variant recomposes the prim: its old handle is gone


def settle_mass(laid, name):
    """The mass an adopted prop authors for itself (#155) as MuJoCo reads it, its MuJoCo physics variant chosen
    (mujoco_chosen), times its laid scale cubed less its asset's unit scale (place_build.units_of: only the scale the
    agent chose weighs it) (kg); NaN when it authors none."""
    with mujoco_chosen(laid, name) as prim:
        mass = usd_physics.authored_mass(prim)
    if mass is None:
        return float("nan")
    linear = np.asarray(UsdGeom.Xformable(laid.prims[name]).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
    return mass * abs(float(np.linalg.det(linear[:3, :3]))) / place_build.units_of(laid.prims[name]) ** 3


def collider_of(prim):
    """An object's colliders as its asset authors them (UsdPhysics' CollisionAPI on a mesh or cube, inside its
    instances too, the objects laid on it left out, a collider switched off skipped), in the scene's frame, as one
    mesh: each a convex hull where its MeshCollisionAPI approximation says `convexHull`, else its own triangles;
    None when it authors none."""
    pieces = []
    walk = iter(Usd.PrimRange(prim, Usd.TraverseInstanceProxies()))
    for part in walk:
        if part != prim and part.HasAttribute("score:library"):
            walk.PruneChildren()
            continue
        if not part.HasAPI(UsdPhysics.CollisionAPI) or UsdPhysics.CollisionAPI(part).GetCollisionEnabledAttr().Get() \
                is False:
            continue
        found = gprim_triangles(part)
        if found is None or not len(found[1]):
            continue
        matrix = np.asarray(UsdGeom.Xformable(part).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
        piece = trimesh.Trimesh(found[0] @ matrix[:3, :3] + matrix[3, :3], found[1], process=False)
        approximation = UsdPhysics.MeshCollisionAPI(part).GetApproximationAttr().Get() \
            if part.HasAPI(UsdPhysics.MeshCollisionAPI) else None
        pieces.append(piece.convex_hull if approximation == UsdPhysics.Tokens.convexHull else piece)
    return trimesh.util.concatenate(pieces) if pieces else None


def settle_colliders(laid):
    """Each adopted object's (one authoring its own mass, #155) colliders as its MuJoCo physics variant has them
    (mujoco_chosen, collider_of): {name: mesh}. The desk SimReady lays collides by an `sdf` of its triangles in its
    default (PhysX) variant and by its convex hull in MuJoCo's; the settle holds it as MuJoCo does."""
    found = {}
    for name in laid.names:
        with mujoco_chosen(laid, name) as prim:
            collider = collider_of(prim) if usd_physics.authored_mass(prim) is not None else None
        if collider is not None:
            found[name] = collider
    return found


def settle_faults(laid, folder):
    """Each prop let go in MuJoCo (settle_mujoco.py in the physics trial's Python): {name: [fault]}, and how it ran."""
    loose = laid.with_role("prop")
    python = SETTLE_ENV / "bin/python"
    if not loose:
        return {}, "nothing loose"
    if not python.exists():
        return {}, f"not run: no physics trial Python at {SETTLE_ENV} (score/stages/physics/inside/newton_env.sh)"
    job, out = pathlib.Path(folder) / "ready-settle.npz", pathlib.Path(folder) / "ready-settle.json"
    arrays, colliders = {"names": np.array(loose)}, settle_colliders(laid)
    for name in loose:
        vertices = np.asarray(colliders.get(name, laid.meshes[name]).convex_hull.vertices)
        arrays[f"hull_{name}"], arrays[f"statics_{name}"] = vertices, statics_near(laid, name, colliders, vertices)
        arrays[f"mass_{name}"] = np.array(settle_mass(laid, name))
    workers = settle_workers({name: len(arrays[f"statics_{name}"]) for name in loose},
                             sum(array.nbytes for array in arrays.values()))
    np.savez(job, **arrays)
    done = subprocess.run([str(python), str(SETTLE_SCRIPT), str(job), str(out), str(workers)], capture_output=True,
                          text=True)
    if done.returncode:
        raise RuntimeError(f"the MuJoCo settle failed: {done.stderr.strip()[-600:]}")
    found = json.loads(out.read_text())
    faults = {}
    for name, measure in found["objects"].items():
        if measure["moved"] > SETTLE_MOVE or measure["turned"] > SETTLE_TURN:
            faults[name] = [{"fault": "unstable", "moved": round(measure["moved"], 3),
                             "turned": round(measure["turned"], 1),
                             "why": f"let go, it moves {measure['moved'] * 100:.0f} cm and turns "
                                    f"{measure['turned']:.0f} degrees"}]
    return faults, found["engine"]


def settle_workers(plates, job_bytes):
    """How many settle models run side by side (SETTLE_POOL at most): as many of the largest (`plates`, each loose
    object's static triangles) as fit in MEMORY beside the job (`job_bytes`, held here and read whole by the settle);
    refused (within_memory) when not even one fits."""
    largest = max(plates.values()) * PLATE_BYTES + settle_arena()
    biggest = max(plates, key=plates.get)
    within_memory(2 * job_bytes + largest, f"the settle's job and its largest model ({biggest}, "
                                           f"{plates[biggest]:,} static triangles)")
    room = (MEMORY - in_use() - 2 * job_bytes) // largest
    return int(max(1, min(SETTLE_POOL, len(plates), room)))


def settle_arena():
    """Each settle model's arena (settle_mujoco.ARENA), read from its source: it imports MuJoCo, which only the
    physics trial's Python has."""
    for node in ast.parse(SETTLE_SCRIPT.read_text()).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "ARENA":
            return int(ast.literal_eval(node.value))
    raise RuntimeError(f"no ARENA in {SETTLE_SCRIPT}")


# --- the check ----------------------------------------------------------------------------------------------------

def object_faults(laid, name):
    """One object's own faults: support, penetration, door."""
    role = laid.roles[name]
    faults = []
    if role in SUPPORTED:
        faults += support_faults(laid, name)
    if role in JUDGED_INSIDE:
        faults += penetration_faults(laid, name)
    if role == "door":
        faults += door_faults(laid, name) + fit_faults(laid, name)
    if role == "mount":
        faults += mount_faults(laid, name)
    return faults


def mount_faults(laid, name):
    """A wall-mounted object that does not touch the wall it is mounted on."""
    support = (text_of(laid.prims[name], "score:support") or "").removeprefix("wall:")
    if support not in laid.meshes or laid.meshes[support] is None:
        return [{"fault": "no support", "why": f"mounted on {support or 'no wall'}, which the scene does not hold"}]
    distance = nearest_to_surface(laid.meshes[support], surface_samples(laid.meshes[name], MOUNT_SAMPLES))
    if distance > TOLERANCE:
        return [{"fault": "floating", "gap": round(distance, 3), "support": support,
                 "why": f"hangs {distance * 100:.1f} cm off {support}, the wall it is mounted on"}]
    return []


SEPARATOR = "__"  # a seated neighbour's object in the check: <neighbour>__<its name> (area.SEPARATOR's form)
LENT = ("prop", "character")  # a neighbour's objects its own check judges that close no inside: left out of this one


def seat_of(folder):
    """The place's seat in its area (place.json `seat`, written by `area --seat`) as a 4 x 4 column matrix, and its
    area; Refused for a place the area has not seated."""
    seat = place_build.record_of(folder).get("seat")
    if not seat:
        raise place_build.Refused(f"{folder} holds no seat (place.json `seat`): seat it with `area --seat` first")
    return np.asarray(seat["matrix"], float).reshape(4, 4).T, seat["area"]


def within_sight(stage, place):
    """The level box (x, z low, high) a seated place's checks reach: its walkers' objects' box (REACHED, as `sight`
    reads it) grown by its sight (SEES, or that box's diagonal), so no look, walkway or support of its own meets
    anything past it."""
    boxes = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default", "render"])
    found = []
    for prim in stage.GetPrimAtPath(f"/{place}/Objects").GetChildren():
        if prim.IsActive() and role_of(prim) in REACHED:
            box = boxes.ComputeWorldBound(prim).ComputeAlignedRange()
            if not box.IsEmpty():
                found.append((np.asarray(box.GetMin())[[0, 2]], np.asarray(box.GetMax())[[0, 2]]))
    if not found:
        return np.full(2, -np.inf), np.full(2, np.inf)
    low, high = np.min([box[0] for box in found], axis=0), np.max([box[1] for box in found], axis=0)
    reach = max(SEES, float(np.linalg.norm(high - low)))
    return low - reach, high + reach


def box_meets(boxes, prim, into, low, high):
    """Whether a neighbour's object, its box put by `into` (its seat in this place's frame), meets the level box
    [low, high] (within_sight's); an object with no box never does."""
    box = boxes.ComputeWorldBound(prim).ComputeAlignedRange()
    if box.IsEmpty():
        return False
    least, most = np.asarray(box.GetMin()), np.asarray(box.GetMax())
    corners = np.array([[x, y, z] for x in (least[0], most[0]) for y in (least[1], most[1])
                        for z in (least[2], most[2])])
    level = (corners @ into[:3, :3].T + into[:3, 3])[:, [0, 2]]
    return bool(np.all(level.max(axis=0) >= low) and np.all(level.min(axis=0) <= high))


def seated_among(folder, neighbours):
    """The place's stage as its area seats it among `neighbours` ({place: folder}, all seated in its area by `area
    --seat`), on a session layer of its own (the scene file never moves): its backdrop (place.json `backdrop`, what a
    neighbour stands for) left out, as its seated package leaves it, and every object of each neighbour but its props,
    people and backdrop laid in when it stands within the place's sight (within_sight: 2099's prologue, 2026-11-22,
    the flat checked among the square's 848 objects ran past 12 GB casting its looks at all of them), seated into this
    place's frame, named <neighbour>__<object> and keeping its role, so
    a door set in the neighbour's wall and a room the neighbour closes are read as they stand in the game (2099's
    prologue, 2026-11-22: the street's block hollowed round the stairwell left the street's stair_door in no wall).
    The stage, its place and the neighbours' object names."""
    own, area = seat_of(folder)
    stage = Usd.Stage.Open(Sdf.Layer.FindOrOpen(str(place_build.scene_path(folder).resolve())),
                           Sdf.Layer.CreateAnonymous())
    place = stage.GetDefaultPrim().GetName()
    stage.SetEditTarget(stage.GetSessionLayer())
    for name in place_build.record_of(folder).get("backdrop") or []:
        prim = stage.GetPrimAtPath(f"/{place}/Objects/{name}")
        if prim:
            prim.SetActive(False)
    lent = set()
    low, high = within_sight(stage, place)
    for neighbour, other in sorted(neighbours.items()):
        seat, seated_in = seat_of(other)
        if seated_in != area:
            raise place_build.Refused(f"{neighbour} is seated in the area {seated_in}, {folder} in {area}")
        into = np.linalg.inv(own) @ seat
        source, source_place = place_build.opened(other)
        path = str(place_build.scene_path(other).resolve())
        left_out = set(place_build.record_of(other).get("backdrop") or [])
        boxes = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default", "render"])
        for prim in source.GetPrimAtPath(f"/{source_place}/Objects").GetChildren():
            role = role_of(prim)
            if prim.GetName() in left_out or role in LENT or not box_meets(boxes, prim, into, low, high):
                continue
            name = f"{neighbour}{SEPARATOR}{prim.GetName()}"
            laid = stage.DefinePrim(f"/{place}/Objects/{name}")
            laid.GetReferences().AddReference(Sdf.Reference(path, prim.GetPath()))
            laid.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set(role)
            xform = UsdGeom.Xformable(laid)
            ops = xform.GetOrderedXformOps()
            outer = xform.AddTransformOp(opSuffix="seat")
            outer.Set(Gf.Matrix4d(into.T.tolist()))
            xform.SetXformOpOrder([outer, *ops], xform.GetResetXformStack())
            lent.add(name)
    return stage, place, lent


def lent_first(laid, points, way, length, lent):
    """Whether the first surface each point meets along `way` within `length` is a neighbour's (`lent`, their names),
    or one of the place's own no nearer than CONTACT before it (a floor laid flush on a neighbour's, the street's lot
    under the stairwell's slab, is the neighbour's). The two are cast apart, so a face flush with another is met."""
    ways = np.tile(way, (len(points), 1))
    nearest = []
    for among in ([name for name in laid.names if name not in lent], [name for name in laid.names if name in lent]):
        nearest.append(laid.nearest(points, ways, among=among, length=length)[1])
    own, theirs = nearest
    return np.isfinite(theirs) & (theirs <= own + CONTACT)


def own_spots(laid, points, lent):
    """Which look points are the place's own to judge, seated among neighbours: the first surface straight under each
    (within the highest of LOOK_HEIGHTS and CONTACT) and straight over it (within COVER) are none of a neighbour's
    `lent` objects. A point on a neighbour's floor or under its roof is the neighbour's, judged in its own check
    (2099's prologue, 2026-11-22: the street read the seated stairwell's hall as its own open room, the stairwell its
    forecourt slab under the street's arcade as its own inside)."""
    under = lent_first(laid, points, [0.0, -1.0, 0.0], max(LOOK_HEIGHTS) + CONTACT, lent)
    over = lent_first(laid, points, [0.0, 1.0, 0.0], COVER, lent)
    return ~under & ~over


def unseated_joins(joins, neighbours):
    """The joins (place.json `joins`) whose far side the walkers leave to the area: those into a place not seated
    among `neighbours` ({place: folder}). A seated neighbour's floor stands past a joined leaf, so it is walked; one
    not seated is not there to walk (2099's stairwell checked among the flat and the square: its street door's front,
    joined to the street, read no floor)."""
    return {name: joined for name, joined in (joins or {}).items() if joined.get("to") not in (neighbours or {})}


def check(folder, settle=True, neighbours=None, laid=None):
    """Every reason the place is not physics ready, per object, written to <folder>/ready.json; the counts. With
    `neighbours` ({place: folder}) the place is read as its area seats it among them (seated_among): only its own
    objects are judged, and its looks start only on its own floor under its own roof (own_spots). `laid`: the place's
    Place made already (seated among `neighbours`, Place.lent their objects' names), so suite 1 makes one and its own
    measures read it after, never a second Place of the scene held beside the first."""
    stage, place = place_build.opened(folder)
    unfinished = finished.faults(stage, place)
    misread = shapes.faults(stage, place)
    plan = plan_fit.plan_of(folder)
    record = place_build.record_of(folder)
    strays = None if plan is None else plan_fit.faults(stage, place, plan, role_of, record.get("kind") == "outside",
                                                       set(record.get("backdrop") or []))
    if laid is None:
        lent = set()
        if neighbours:
            stage, place, lent = seated_among(folder, neighbours)
        told("opened")
        laid = Place(stage, place, lent)
    lent = laid.lent
    walkers_grid(laid)  # refused here, before the per-object measures, when the walkers' floor would not fit
    found = {name: [{"fault": "no collision geometry", "why": "it has no triangles to collide by"}]
             for name in laid.prims if laid.roles[name] not in UNSOLID + ("scenery",) and name not in laid.names
             and name not in lent}
    told("solids", len(laid.names))
    last = time.monotonic()
    for done, name in enumerate(laid.names, 1):
        faults = object_faults(laid, name) if name not in lent else []
        laid.forget()
        if faults:
            found.setdefault(name, []).extend(faults)
        if time.monotonic() - last > TOLD_EVERY:
            told("objects", done, len(laid.names))
            last = time.monotonic()
    told("objects", len(laid.names), len(laid.names))
    for name in laid.people:
        faults = person_faults(laid, name)
        laid.forget()  # 2099's square's 1,764 people grew the caches 5.4 GB past the solids, never let go
        if faults:
            found.setdefault(name, []).extend(faults)
    told("people", len(laid.people))
    record = place_build.record_of(folder)
    laid.forget()  # the walkers' floor is read with what the per-object measures kept let go
    # Seated among its neighbours their floor stands past a joined leaf (and the joins are in the place's own frame).
    walkways, floor = walkway_faults(laid, unseated_joins(record.get("joins"), neighbours))
    told("walkways")
    for fault in walkways:
        if fault["target"].split(" (")[0] not in lent:
            found.setdefault(fault["target"].split(" (")[0], []).append(fault)
    for name in laid.with_role("connector"):
        for fault in (connector_faults(laid, name, floor) if name not in lent else []):
            found.setdefault(name, []).append(fault)
    told("connectors", len(laid.with_role("connector")))
    del floor  # the looks start from a floor of their own, the doors shut (look_floor): one floor held at a time
    laid.forget()
    gaps, seeing = open_faults(laid, record.get("kind") == "outside", record.get("joins"), lent)
    told("looks")
    laid.forget(whole=True)  # the settle's models get the room the measures' caches held
    settled, engine = settle_faults(laid, folder) if settle else ({}, "not asked")
    told("settle", len(settled))
    for name, faults in settled.items():
        found.setdefault(name, []).extend(faults)
    counts = {}
    for faults in found.values():
        for fault in faults:
            counts[fault["fault"]] = counts.get(fault["fault"], 0) + 1
    if seeing:
        counts[gaps[0]["fault"]] = seeing
    path = pathlib.Path(folder) / "ready.json"
    path.write_text(json.dumps({"place": place, "roles": {name: role for name, role in laid.roles.items()
                                                          if name not in lent},
                                "objects": found, "open": gaps, "finishes": unfinished, "shapes": misread, "plan": strays,
                                "settle": engine, "among": sorted(neighbours or {})}, indent=1))
    return {"ready": not found and not unfinished and not misread and not seeing and not strays,
            "objects": len(laid.prims) - len(lent), "with_faults": len(found), "counts": counts, "open": seeing,
            "unfinished": len(unfinished), "misread": len(misread),
            "plan": "no plan taken in" if strays is None else len(strays), "settle": engine,
            "among": sorted(neighbours or {}), "file": str(path)}


# --- the `on` helper ----------------------------------------------------------------------------------------------

def levels_under(laid, support, spot, across=(0.0, 0.0)):
    """The heights of the support's surfaces that look up, straight under a spot (x, z) and a LEVEL_RAYS grid over the
    footprint `across` (x, z metres) round it, lowest first, those within 2 cm of each other one level (#154: a stick
    whose middle stood over the console's slot read no level on the console's top)."""
    xs = spot[0] + np.linspace(-0.5, 0.5, LEVEL_RAYS) * across[0]
    zs = spot[1] + np.linspace(-0.5, 0.5, LEVEL_RAYS) * across[1]
    top = laid.meshes[support].bounds[1][1] + 1.0
    origin = np.array([[x, top, z] for x in xs for z in zs])
    where, _, owners, _ = laid.hits(origin, np.tile([0.0, -1.0, 0.0], (len(origin), 1)), among=[support])
    heights = np.sort(where[owners == laid.number[support], 1])
    levels = []
    for height in heights:
        if not levels or height - levels[-1] > 0.02:
            levels.append(float(height))
        else:
            levels[-1] = float(height)
    return levels


def levelled(turn, mesh):
    """The laid turn (rotateXYZ degrees) that stands the object's base (base_of) level, turned about its own spot, so
    its base looks straight down; the turn as it was for an object with no base."""
    from scipy.spatial.transform import Rotation
    base = base_of(mesh)
    if base is None:
        return list(turn)
    down = np.array([0.0, -1.0, 0.0])
    axis = np.cross(base[0], down)
    if np.linalg.norm(axis) < 1e-9:
        return list(turn)
    angle = float(np.arccos(np.clip(base[0] @ down, -1.0, 1.0)))
    fix = Rotation.from_rotvec(axis / np.linalg.norm(axis) * angle)
    # USD's rotateXYZ turns about x, then y, then z: scipy's extrinsic "xyz"
    return [float(value) for value in (fix * Rotation.from_euler("xyz", turn, degrees=True)).as_euler("xyz", degrees=True)]


def placed_on(stage, place, name, support, level=None, height=None, upright=False):
    """The object moved to rest in contact on its support (see `on`), first stood level on its base when `upright`
    (levelled); its new spot and what it rests on."""
    laid = Place(stage, place, laying=True)
    if name not in laid.meshes or laid.meshes[name] is None:
        raise place_build.Refused(f"the scene holds no object {name} with a shape")
    prim = laid.prims[name]
    at, turn, scale = place_build.pose_of(prim)
    if upright:
        turn = levelled(turn, laid.meshes[name])
        place_build.posed(prim, at, turn, scale)
        laid = Place(stage, place, laying=True)
        prim = laid.prims[name]
    mesh = laid.meshes[name]
    if support.startswith("wall:"):
        return mounted(laid, name, support.removeprefix("wall:"), height, (at, turn, scale))
    if support == "floor":
        only = laid.with_role("ground", "shell", "connector", "structure")
    elif support in laid.meshes and laid.meshes[support] is not None:
        only = [support]
    else:
        raise place_build.Refused(f"no support {support} (floor, wall:<object> or an object of the scene)")
    shift = 0.0
    if support != "floor":
        levels = levels_under(laid, support, mesh.bounds.mean(axis=0)[[0, 2]], np.ptp(mesh.bounds, axis=0)[[0, 2]])
        level = -1 if level is None else level
        if not -len(levels) <= level < len(levels):
            raise place_build.Refused(f"{support} has {len(levels)} levels under {name}, no level {level}")
        shift = levels[level] + 0.02 - mesh.bounds[0][1]
    gaps, _ = gaps_down(laid, name, lowest_points(mesh) + [0.0, shift, 0.0], only=only)
    if not np.isfinite(gaps).any():
        raise place_build.Refused(f"{support} lies under no part of {name}")
    spot = [at[0], at[1] + shift - float(gaps[np.isfinite(gaps)].min()) - rooted_depth(prim, mesh), at[2]]
    place_build.posed(prim, spot, turn, scale)
    prim.CreateAttribute("score:support", Sdf.ValueTypeNames.String).Set(support)
    return {"name": name, "on": support, "at": spot}


ROOTED_HELD = 0.9  # of its foot's outline a rooted piece is set down into its support until it covers


def outline_area(points):
    """The area of the outline (convex hull) of plan points (x, z); a line of points has none."""
    if len(points) < 3:
        return 0.0
    try:
        return float(ConvexHull(points).volume)
    except QhullError:
        return 0.0


def rooted_depth(prim, mesh):
    """How far a rooted piece (ROOTED_WORDS: a tree, a pole) is set down into what it stands on past resting on its
    lowest point: the least depth over its lowest point within which its foot's points (lowest_points) cover
    ROOTED_HELD of its foot's outline, so its foot is in its support as a trunk's root flare is in the soil, never on
    the tips of its roots (2099's square, 12-01: its palms at 1.5 to 1.7 times their size stood on 18% of their foot,
    the rest up to 5 cm over the promenade); 0 for anything else."""
    if not name_words(text_of(prim, "score:library")) & set(ROOTED_WORDS):
        return 0.0
    points = lowest_points(mesh)
    heights = points[:, 1] - points[:, 1].min()
    whole = outline_area(points[:, [0, 2]])
    for depth in np.unique(np.round(heights, 3)):
        if outline_area(points[heights <= depth + 1e-3][:, [0, 2]]) >= ROOTED_HELD * whole:
            return float(depth)
    return float(heights.max())


def floor_under(laid, name, wall):
    """The height of the floor under the object's middle (the ground, a shell's, a connector's or a structure's deck,
    the wall it is mounted on and what is mounted on that wall left out: a cornice band or a sill ledge is no floor),
    else 0: the highest face straight under it that looks up (leaning less than reach.MAX_SLOPE, as the walkers' floor
    is read), so a wall's leaning face under a piece laid at its target's middle is no floor (#250: the capsule's hull,
    leaning in over the fire extinguisher's start, read as its floor at 1.1 m). A middle over a seam between two blocks
    (on their chamfers, no face there looks up) reads the highest level top within SEAM_REACH round it (#243: the
    street's shutters started 2 mm onto a pavement tile's chamfer read the road's 0 under the 0.2 m pavement)."""
    mesh = laid.meshes[name]
    middle = mesh.bounds.mean(axis=0)
    ring = [(0.0, 0.0)] + [(SEAM_REACH * np.cos(angle), SEAM_REACH * np.sin(angle))
                           for angle in np.radians(np.arange(0.0, 360.0, 45.0))]
    origin = np.array([[middle[0] + along_x, mesh.bounds[0][1] + RAY_START, middle[2] + along_z]
                       for along_x, along_z in ring])
    down = np.tile([0.0, -1.0, 0.0], (len(origin), 1))
    among = [laid.number[other] for other in laid.with_role("ground", "shell", "connector", "structure")
             if other not in (wall, name) and text_of(laid.prims[other], "score:support") != f"wall:{wall}"]
    # a blocks-built deck is a structure (#154: airlock@2's 0.42 m); never the piece's own faces (a lamp the library
    # calls a structure read its own top as floor)
    level_tops, ring_tops, steep_tops = [], [], []
    for triangles, _ in laid.parts_in(*ray_box(origin, down), among=among):
        # only faces looking up are cast: a face looking down laid flush on a floor (a wall's foot on its promenade) is
        # met at the same spot, and the caster keeps one of the two, so the floor under it was read or not by chance
        # (2099's square, 12-01: red flags over the platform wall's foot read the coast 3.4 m down, one in three)
        upward = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 1] > 0.0
        triangles = triangles[upward]
        if not len(triangles):
            continue
        where, rays, faces = cast(triangles, origin, down)
        normals = np.cross(triangles[faces, 1] - triangles[faces, 0], triangles[faces, 2] - triangles[faces, 0])
        # looks up: a face that looks down (an overhang's or a bay's underside over a piece started inside it) is no
        # floor (#243: the street's shutters, started inside bld_l1_bays, read its underside at 4.2 m as their floor)
        level = normals[:, 1] >= np.linalg.norm(normals, axis=1) * np.cos(np.radians(reach.MAX_SLOPE))
        level_tops += where[level & (rays == 0), 1].tolist()
        ring_tops += where[level & (rays > 0), 1].tolist()
        steep_tops += where[~level & (normals[:, 1] > 0.0) & (rays == 0), 1].tolist()
    top = max(level_tops, default=None)
    steep = max(steep_tops, default=None)
    if steep is not None and (top is None or steep > top):
        # the highest face under the middle looks up but is no floor (a block's chamfer, a leaning hull): the floor is
        # the highest level top round it reaching no more than SEAM_REACH over that face (a chamfer's top edge)
        top = max([found for found in level_tops + ring_tops if found <= steep + SEAM_REACH], default=top)
    return top if top is not None else 0.0


def mount_height(laid, name, wall):
    """How high the mount stands over its floor (`floor_under`): the height `mounted` lays it at again."""
    return float(laid.meshes[name].bounds[0][1] - floor_under(laid, name, wall))


def past_middle(laid, name, wall, middle, towards, move):
    """Refuse a mount whose slide would carry its middle from the wall's near side past the wall's middle: every
    straight line from it went through an opening in the wall (a hatch's cut, a window) and met only the wall's far
    side, so it would hang inside the wall on its far face, not on the face it was set against (2099's pad, 2026-12-01:
    the rocket's crew hatch slid through the capsule's cavity onto the rocket's far inside wall, 8 m from its plan box).
    The wall's middle is its cut's at the piece's middle height, so a ledge standing out low on it moves no middle. A
    piece that starts inside the cut's footprint came through no opening from outside: it is set against an inside
    face of a wall that stands round it (2099's stairwell, 2026-12-01: its lamp in the shaft, against the stair core's
    left wall, read past the middle of the core's whole cut, its lobby block beside the shaft)."""
    cut = laid.meshes[wall].section(plane_origin=middle, plane_normal=[0.0, 1.0, 0.0])
    if cut is None:
        return
    low, high = cut.bounds[0][[0, 2]], cut.bounds[1][[0, 2]]
    if np.all(middle[[0, 2]] >= low) and np.all(middle[[0, 2]] <= high):
        return
    across = middle[[0, 2]] - cut.bounds.mean(axis=0)[[0, 2]]
    start = float(across @ towards[[0, 2]])
    if start < 0.0 <= start + move:
        raise place_build.Refused(f"{name} meets {wall} only through an opening in it: slid {move:.2f} m it would "
                                  f"hang past {wall}'s middle on its far side; set it where {wall} has a face")


def mounted(laid, name, wall, height, pose, toward=None):
    """The object at `height` over the floor under it (the ground, a shell's, a connector's or a structure's deck, the
    wall itself left out), moved straight to the wall's nearest face at that height until it touches, or the way
    `toward` (x, z) when given (a side named: a slab or flight just over or under the piece is no wall face)."""
    if wall not in laid.meshes or laid.meshes[wall] is None:
        raise place_build.Refused(f"no wall {wall} in the scene")
    refused = role_refused(name, text_of(laid.prims[name], "score:kind"), text_of(laid.prims[name], "score:library"),
                           "mount", stated_role(laid.prims[name]))
    if refused:
        raise place_build.Refused(refused)
    at, turn, scale = pose
    mesh = laid.meshes[name]
    middle = mesh.bounds.mean(axis=0)
    lift = (floor_under(laid, name, wall) + float(height or 0.0)) - mesh.bounds[0][1]
    middle = middle + [0.0, lift, 0.0]  # the wall's nearest face where the piece will hang, not where it was laid
    if toward is None:
        nearest, _, _ = trimesh.proximity.closest_point(laid.meshes[wall], middle[None])
        towards = nearest[0] - middle
    else:
        towards = np.array([float(toward[0]), 0.0, float(toward[1])])
    towards[1] = 0.0
    towards /= max(np.linalg.norm(towards), 1e-9)
    points = surface_samples(mesh, 300) + [0.0, lift, 0.0]
    _, rays, owners, along = laid.hits(points, np.tile(towards, (len(points), 1)), among=[wall])
    hit = owners == laid.number[wall]
    if not hit.any():
        raise place_build.Refused(f"{wall} lies in no straight line from {name}")
    move = float(along[hit].min())
    past_middle(laid, name, wall, middle, towards, move)
    spot = [at[0] + towards[0] * move, at[1] + lift, at[2] + towards[2] * move]
    prim = laid.prims[name]
    place_build.posed(prim, spot, turn, scale)
    prim.CreateAttribute("score:support", Sdf.ValueTypeNames.String).Set(f"wall:{wall}")
    prim.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("mount")
    return {"name": name, "on": f"wall:{wall}", "at": spot}


def on(folder, name, support, level=None, height=None, upright=False):
    """Lay an object at rest, in contact, on a named support: `floor` (the ground, a deck or a floor under it),
    an object (its top under the object, or with `level` its n-th surface that looks up, from 0 at the bottom, -1 the
    top: a shelf level), or `wall:<object>` (mounted `height` metres over the floor, moved straight to the wall until it
    touches). Only its height (or, mounted, its height and its way to the wall) changes, and with `upright` its turn,
    so its base stands level (a model made leaning, told `tilted`); the scene is saved."""
    stage, place = place_build.opened(folder)
    answer = placed_on(stage, place, name, support, level, height, upright)
    place_build.saved(stage)
    return answer
