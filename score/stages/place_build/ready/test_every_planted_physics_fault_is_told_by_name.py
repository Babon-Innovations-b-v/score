"""Invariant: the physics ready check tells the placing agent, by object, every planted fault that keeps a place from
being walked in and pushed (a crate floating 40 cm over the ground; a crate standing 3 degrees off it, one edge down; a slab of structure 22 cm over it; two crates 10 cm inside each other; a door standing
free of any wall; a door's far side walled off by a crate so no way 0.9 m wide reaches it, unless that door's leaf is joined to a
neighbour there (place.json `joins`), whose side the area's joins check walks, or it is marked as opening onto a seat
within reach there (a capsule's hatch over the pilot's seat), while the same door opening onto a seat 4 m off is told, and a doorway joined as laid with no leaf of it (a crew arm's end) opening onto that walled-off side is told; a switchback marked with its foot and levels (`score:ways`) climbed end
to end, and the same stair with a slab over its second flight told cut off; a tunnel whose far end
joins nothing; a tunnel too low to walk in; a box half off a desk that tips, and moves when let go in MuJoCo; an object
with no triangles; a door 40 cm narrower than its opening and one lying 20 cm over its wall; a person standing 30 cm
over the ground; a walker (time-sampled) 30 cm over it, told by its planted foot alone; a round hatch in a square doorway; a person with no head and no right hand; a person whose sleeve tears from its chest to its hand),
while what rests right passes (the walls, a walker stepping with its left foot 10 cm up, the door filling its opening, the desk, a monitor laid `on` the desk, a
panel mounted `on` a wall, a panel plate round the key seated in its cut-out (its middle in the key), a block over an adopted bench's gap held by the convex hull its MuJoCo physics
collides by, a crate on the ground, a rock sunk 30 cm into it, a footing sunk 0.4 m into it, a round hatch in the doorway its tunnel's end wall cut to its own
outline (`tube --cap_door`), a person laid at rest on the ground though its SkelRoot's box
reaches 40 cm under its feet); and `on` lays an object in contact with its support, `upright` standing a leaning one level first,
but never mounts a door leaf on a wall; a role a step gives a library entry holds only where the library lets it (a
crate laid fixed or structure is refused and judged a prop, a door leaf laid a mount or fixed is refused and judged a door,
while a crate, an outdoor unit, a door's knob or a wall socket laid a mount is one; a code-built model is what its own
file states, a stair a structure and a door wall a door, never what the scene writes on it);
and a walker's route goes round a crate in its way on that same floor and through every spot it is sent through, every point of it standing there, and is refused
where no floor is (the walkers' ground, `solids`, holds the wall and the shut door, a solid in its doorway); a knob
mounted on a hatch's leaf swings open with it, so the walkers' floor still joins through the hatch, while the same
knob mounted on the hatch's wall still blocks it. A field of 300 rocks bedded in
a second ground passes, while a rock 30 cm over it floats and a crate laid into a rock penetrates it, and a rock's
support is cast against only the faces under it (camp's 660 rocks on a terrain ran the check out of 14 GB); a sky dome
laid as an object (`score:kind` light) is no solid: never told, never stood on. Far scenery (two rocks laid into each
other and a ground disc, over 200 m past every walker's reach) is scenery, never told, while the same two rocks 12 m
past the reached objects still penetrate. A planned square's tower 1 km past its plan's floor is scenery, never
stretching its walkers' grid, while a frame 12 m past that floor still does. A closed room (walls, roof, its door shut in its doorway) sees nothing
outside from its walkers' floor (nor does one whose door's own frame stands 0.6 m out of its wall, its looks starting
from the floor with that door shut, nor a closed hall 48 m long, its looks reaching its far wall), and a look past a
face lying along it (which trimesh's embree drops) still meets the wall behind, while the same room with its front
wall left out (a cut-away built into the
building) is told open to the outside, and the room built without its roof, its floor under nothing so its looks judge
nothing, is told no roof (passed in an outside place, a walled yard); a seat-in cockpit (a seat filling its floor,
no room to stand under its roof, its door opening onto the seat) is looked at from its seated walker's eyes: closed
it passes, cut open in front it is told open, roofless it is told no roof; in an outside place (place.json `kind`) that open-fronted room is a covered
stretch of the outside (an arcade) and passes, while a shop's room, one structure with a glassless window gap, is told
open, and the same shop laid as a fixed model (a hull's hollow, a rocket's engine bay), marked an open frame (a
lattice tower) or marked a stair's walker ways (a switchback's landings), is no room and passes. The check's memory stays bounded: a surface's points are read a chunk at a
time (the very points trimesh's sample_surface draws), and what the per-object measures work out and keep (each
mesh's trimesh cache, its face boxes) is let go once it holds CACHE_ROOM past the solids, and kept within it, so a
floor of 6.6 million points holds under 64 MB, and every search of a surface's nearest point (a mount's gap to its
wall, a crossing's depth) weighs at most PAIRS point and face pairs at once; a post
300 m off, stretching the walkers' grid past the memory budget, is refused by name before the grid is read (that
budget is the memory cap the check's run is given less its runtime, 8 GB uncapped: a cap read wrong or ignored turns it
red); and the
settle runs as many models side by side as fit the budget, refusing when not even its largest fits. A room seated
in its area beside a neighbour holding its back wall (the doorway its door fills) and an alcove behind it is told,
alone, its door in no wall and open; seated among that neighbour (check's `neighbours`) it is told just what the
room built whole is (nothing; the alcove on the neighbour's floor left to the neighbour's own check), the
neighbour's post 150 m off, past the room's sight, never lent into it, its wall 300 m long within that sight lent but
never stretching the room's own sight or walkers' grid (both what the room alone reads), its opening door past the
room's grid standing as laid while the room's own opening door swings open, and the same room cut open in
front still open; its looks are cast a batch at a time (CAST_AT_ONCE), each batch meeting what
all of them at once meet, the first-hit looks (rooms, walled, own_spots) keep one hit a ray a batch at a time, each
ray's nearest of every hit, and a large cast's ray structures (embree's and its exact re-cast's) are freed when it
is done; a cast over more faces than
FACES_AT_ONCE is cast a part at a time, meeting what one cast over them all meets.

Breaks that turn this red (each applied once and seen red, then reverted):
- ready.support_faults: `gaps[nearest] > TOLERANCE` made `> 1.0` -> the floating crate passes
- ready.tilt_faults: `degrees <= TILT` made `degrees <= 90` -> the crate standing 3 degrees off the ground passes
- ready.placed_on: `upright`'s levelled turn left out -> the crate laid `on` the floor `upright` still stands tilted
- ready.support_faults: `bedded` taken as False -> the rock sunk 30 cm reads as standing on nothing; a structure left
  out of `bedded` -> the footing sunk 0.4 m reads as standing on nothing (2099 #161: the square's plaza read floating)
- ready.crossing_depths: `% 2 == 1` made `% 2 == 0` -> the overlapping crates pass
- ready.penetration_faults: a surface lying in another by less than PENETRATION (which the crossing itself lets
  pass) taken as lying in it for the middle rule -> the plate whose cut-out's rim lies 3 mm into its key is told its
  middle lies inside the key (2099's capsule: plate_2 round screen_flight, 2 mm)
- ready.penetration_faults: PENETRATION taken as TOLERANCE (3 cm) -> the hob sunk 2 cm into its counter passes
- ready.stands_level: a prop alone -> the crate laid fixed, 3 degrees off level, passes
- ready.crossing_depths: the piece's middle inside the other left out (`odd` alone) -> the stud whose middle lies in
  the key passes; and with its every-way test left out too, the panel plate round the key seated in its cut-out, its
  middle in the key, reads lying 14 cm inside it (2099 #246: the capsule's panel plates)
- ready.crossing_depths: HOLLOW left out (a piece's middle in a shell flips its parity) -> the lamp between the open
  shell's floor and ceiling reads lying 1.4 m inside it (2099's stairwell core read its cable brackets 9.4 cm inside)
- ready.doors_standing: a lent door's swing read whatever its window (in_own_grid not asked) -> the hall's opening
  door past the room's grid is swung open (2099's capsule among the pad: the tower's doors 17 m off read an empty
  grid round them and the suite raised); every door left shut -> the room's own opening door stands as laid
- ready.check: seated among neighbours, the joins left out (`unseated_joins` not asked) -> the room's leaf joined to the
  street, not seated, has its far side walked (2099's stairwell among the flat and the square: its street door's
  front read no floor)
- ready.crossing_depths: its every-way test left out -> the stud reads 3.5 cm inside the sheet, which has no inside
  (2099 #246: one ray along a switch's edges read a plate 7 cm inside it)
- ready.INSIDE_WAYS: its three upward ways (0, 1, 0), (0.37, 0.81, 0.45), (-0.52, 0.29, -0.8) -> the counter under
  the open-bottomed hob sunk 2 cm into it reads 28 cm inside the hob (#238)
- ready.middle_inside: ON_SURFACE left out -> the unit whose back plate's middle lies 0.5 mm into its wall reads its
  middle inside the wall (#238: 2099's street read 11 wall mounts flush on their wall inside it)
- ready.penetration_faults: middle_inside asked of every other (not only those its surface lies in) -> the plate's
  middle reads inside the key
- ready.mounted_pair: only the mount's own side asked (its wall) -> the window reads 2 cm inside the box mounted on it
  (#243: the street's windows read 1.3 cm inside their window units); either side taken for any pair -> the box 4 cm
  into its window passes
- ready.door_faults: the `open_sides` list left empty -> the free-standing door passes
- ready.room_for_walkway: ERODED made 0 -> the blocked door's far side reads reached
- ready.seat_faults: `gap > SEAT_REACH` made `gap > 10.0` -> the door opening onto crate_ok, 4 m off, passes
- ready.walkway_targets: the seat side kept -> the door opening onto the blocker in reach behind it is still told its
  walkway there (the capsule's hatch over the pilot's seat, 2099 #161)
- ready.walkway_targets: a joined leaf's far side kept -> the door joined to a neighbour past its blocked side is
  still sent there (the pad's walkway hatch, whose far side is the capsule's, 2099 #161); its join's `from` unread ->
  a doorway joined as laid (no leaf of it) drops the door's side too
- ready.walkway_targets: joined_spots left out -> a doorway joined as laid with no leaf of it (the pad's crew arm's
  end) is no target, so the one opening onto the walled-off side passes (pad@31's tower frame across its arm, 2099 #161)
- launch_kit.switchback: every flight laid in one lane (pad@30's stair) -> the flight over each turn stands within a
  head of its treads, and the stair's levels read joined to nothing (2099 #161)
- ready.walkway_targets: the marked ways unread (way_spots left out) -> the stair with a slab over its second flight
  passes, its top cut off from its foot
- ready.connector_faults: JOIN made 10 -> the tunnel's free end reads joined
- ready.walkers_floor: `clear` taken as all True -> the low tunnel reads walkable
- ready.walkers_floor: `carried` left empty -> the knob on the open hatch's leaf blocks its doorway; every mount
  carried -> the knob mounted on the hull's wall no longer blocks it
- ready.placed_on: the gap left unsubtracted -> the monitor floats over the desk
- ready.gaps_down: its own faces cast against -> the cup whose base is its block's top reads floating over the ground
- ready.check: the no-collision list left empty -> the decal passes
- settle_mujoco.settled: the steps left out -> the tipping box reads stable
- ready.held_by: the desk whose box holds the pad left out of the pad's statics -> the pad falls through it, unstable;
  its `smaller` test left out -> the bucket on its stand's shelf holds the stand (the flat's bucket fell through it)
- ready.held_by: holds_up left unread -> the strings the pole holds up stay in its statics; holds_up taken as always
  True -> the rail mounted on nothing leaves them too
- ready.Place: a ground cropped to no face kept a ground -> the far water 30 m off reads a ground with no triangles
- ready.library_role: ROOTED_WORDS left out -> the palm trees read props (2099's square: its palms let go to tip);
  "pole" left out of them -> the lantern poles read props (the square's, 7 m on a 0.6 m foot, fell 0.5 m let go);
  RAILING_WORDS left out -> the glass railing reads a prop (the flat's balcony rail, let go, turned 89 degrees off)
- ready.fit_faults: `gap > FIT` made `gap > 1.0` -> the small door passes; `past > FIT` the same -> the big one passes
- ready.fit_faults: the outline's holes left unfilled -> the lattice gate filling its opening reads as not fitting
- ready.person_faults: `abs(gap) > CONTACT` made `> 1.0` -> the floating person passes (and the floating walker)
- ready.walks: taken as always False -> the walker with its left foot stepping 10 cm up reads floating
- people.shape_faults: `missing` left empty -> the headless person passes; TORN made 1.0 -> the torn sleeve passes
- dome_shell.inside_outline: the count's `% 2` dropped -> the round hatch's doorway is not cut and it does not fit
- place_build.lowest_of: the posed skin left unread (the box's floor taken) -> the person at rest floats 40 cm
- ready.near_ground: `kept` taken as every face -> the far terrain is held whole; a face kept only by a corner near
  the place -> the 3 km slab over it is cropped to nothing (read as no collision geometry)
- ready.straightened: `in_sight` taken as always True -> the route runs straight through crate_ok
- ready.route: the legs straightened as one path -> the walk skips the spot it is sent through
- ready.solids: the doors left out (doors_standing unread) -> the shut door is no solid
- ready.nearest_to_surface: `+ longest` dropped -> a ring off a coarse box's face reads its corner's distance, not its own
- ready.nearest_to_surface: every pair of a chunk's points and the faces near them weighed at once (trimesh's
  closest_point, as before) -> the dense ball's search holds more pairs than `pairs` (the capsule's package past 12 GB)
- ready.mount_faults or ready.crossing_depths: trimesh's closest_point again (every point and face pair at once) ->
  the planted check weighs a search unbounded (2099's square: a mount beside its wall took the check past 37 GB);
  ready.surface_gaps: its pairs unchunked -> the dense ball's distances hold more pairs than `pairs`
- ready.ray_box: the box left open on every axis -> a rock's support query reaches every rock's faces
- ready.role_of: `light` read as a prop -> the sky dome is stood on in `solids` (and its box spans the walkers' grid)
- ready.role_of: a given `score:role` taken as it stands (`relabel_allowed` left out) -> the crate laid fixed reads
  fixed and the door leaf laid a mount a mount; ready.role_refused: `relabel_allowed` taken as True -> neither is
  refused; ready.mounted: its role_refused left out -> the door leaf is mounted on the wall (#242)
- ready.library_role: the stated role left unread -> the code-built stair laid a structure reads a prop and is refused,
  the door wall stating door laid a mount is let; ready.stated_role: the scene's own opinion counted -> the crate whose
  laid object states structure reads a structure
- ready.name_words: the name read whole (`door` in `outdoor`) -> the outdoor unit laid a mount is refused as a door;
  DOOR_PARTS left out -> the door's knob laid a mount is refused as a door; its hinge and latch left out, or
  name_words' plural `es` read as `e` -> the hatch's hinge arm or its dogs' latches laid a mount are refused as a door
- ready.support_faults on the field: `gaps[nearest] > TOLERANCE` made `> 1.0` -> the floating rock passes
- ready.out_of_reach: `far` left empty -> the far shore reads no collision geometry and the far rocks penetrate
- ready.open_faults: ROOFED made 0.0 -> the roofless room's looks judge nothing and it passes
- ready.open_faults: the seats' eyes left out (seat_eyes giving none) -> the seat-in cockpit, its walkers' floor only
  the ground outside, is told no roof though it has one, and its cut-open front is never seen from its seat (2099's
  capsule read no roof, its only walkers' floor its nose's top)
- ready.open_faults: a seat under a roof taken as roofed when its eye is not (`seated.any()` made `len(seated)`) ->
  the roofless cockpit passes
- ready.open_faults: INSIDE_SHARE made 1.01 -> no point of the cut room reads inside and it passes
- ready.open_faults: SEES made 1.0 -> the closed room's far looks read open and it is told
- ready.sight: SEES alone (the place's diagonal left out) -> the closed hall 48 m long reads open along its length
- ready.rooms: the level looks stopped by props (unmoved left out) -> the cluttered shop reads no room, so passes
- ready.through_joins: no look passes a joined doorway -> the cut room whose open front is joined reads open
- ready.walled: every covered point kept -> the porch outside the closed room's door reads open
- ready.crouched_through: never called -> the hatch marked crouch joins nothing, its sides two pieces
- ready.frame_of: its own y taken for up -> the hatch modelled lying down reads 2.5 cm tall
- ready.levels_under: one ray at the middle -> the stick whose middle stands past the desk reads no level
- ready.inward: the backdrop not left out (Place.backdrop unread) -> the door set at its room's edge swings into the
  neighbour's shaft laid round it as a backdrop (2099's flat@48: its front door swung across the stairwell's stair head)
- ready.inward: the door's half depth not counted (`depth` 0) -> the room ending 7 cm short of the door's middle holds
  no door, which then swings outward, off its own room
- ready.library_name: the whole address read -> the airlock's console reads as a door by its place's name
- ready.mounted: the floor under a mount read from the ground, shells and connectors alone -> the plaque on the wall
  over the dais stands 1.0 m over the ground, not over the dais
- ready.look_floor: walkers_floor(laid) with every door open -> the hooded door's frame holds look points that see
  out past it, and the closed room is told
- ready.cast: the rays embree gave up on left uncast -> the look past a face lying along it meets nothing, and the
  wall behind is never met
- ready.open_faults: `rooms` left out of an outside place -> the open-fronted arcade (the cut room under the sky) is told
- ready.rooms: the open frame's mark not asked (place_build.LATTICE) -> the shop marked a lattice reads a room and is
  told open
- ready.rooms: a stair's mark not asked (ready.WAYS) -> the shop marked a stair's ways reads a room and is told open
- ready.rooms: the cover's role not asked (BUILT) -> the fixed model's hollow reads a room and its window gap is told open
- ready.rooms: the cover's own object not asked (only doors close) -> the shop's room is no room and its open window
  passes
- ready.seated_among: the neighbour's seat taken alone (this place's own seat not undone) -> the hall's wall stands
  turned off the room, so the seated room's door is in no wall and it reads open
- ready.own_spots: every point kept -> the alcove on the hall's floor, walled and roofed by the hall, reads open from
  the seated room
- ready.seated_among: every neighbour object left out -> the seated room's door is in no wall and it reads open
- ready.Place.hits: CAST_AT_ONCE unread (every look cast at once) -> the closed room's 50 looks reach `cast` in one
  batch past the 7 at once (the square's looks, cast all at once against the plaza, held past 12 GB)
- ready.Place.nearest: every hit of a ray kept (`multiple_hits` left True) -> the closed room's looks hold two hits a
  ray where its walls' faces stand behind each other (2099's square: its rooms' level looks reach 194 m across it);
  CAST_AT_ONCE unread -> they reach `cast` past 7 at once
- ready.cast: FACES_AT_ONCE unread (every face in one ray structure) -> the walled look's 13 faces are built into one
  structure past the 5 at once (the pad's 19.8 million made faces built one past 20 GB)
- ready.Place.casters: a Caster made for each batch (a part's structure built again a batch) -> the closed room's
  met casts each of its 8 batches at a structure of its own (the square's looks, 2026-12-01: two hours)
- ready.Place.caster_of: unread (hits casting one object a part at a time) -> its three inside_every_way queries
  build three structures of it, not one (the square's objects, 15 minutes building them)
- ready.body_pieces: not kept in the mesh's cache -> the wall is split again each time it is read (the square's
  objects split twice, a fifth of its check)
- ready.cast_in_parts: the nearest per ray not kept -> the walled look's first hits keep the far wall's too
- ready.cast: its `gc.collect()` left out -> the ball's cast leaves its Trimesh (and its ray structure) alive until
  the collector runs (the square's looks held every batch's, past 12 GB); its exact re-cast's left out -> the look past the face
  lying along it leaves the exact intersector's Trimesh (and its face tree) alive (the square's covered looks)
- ready.walked: the lent objects kept (Place.lent unread) -> the seated room's sight and walkers' grid stretch along
  the hall's wall 300 m long (2099's stairwell among the square and street: sight 131 m, its looks past 22 GB)
- ready.box_meets: taken as always True -> the hall's post 150 m off, past the room's sight, is lent (the flat
  among the square's 848 objects ran its check past 12 GB)
- ready.out_of_reach: the reached box taken without GROUND_REACH round it -> the field's rocks and the near rocks read
  scenery and pass
- ready.out_of_reach: the plan's floor unread (walkable_of's floor left out, the reached objects' box taken) -> the
  skyline's tower 1 km off is reached and stretches the walkers' grid to 1 km (2099's square: 667 x 1144 m, 9.4 GB
  past its budget); the reach taken without the people's or GROUND_REACH round the floor -> the near frame 12 m past
  the floor reads scenery and the grid stops at the floor
- reach.surface_chunks: `lengths.bit_generator.advance(count)` left out -> the chunked points are not sample_surface's
- reach.surface_chunks: `chunk` taken as 10 ** 12 (the whole surface at once) -> the floor holds 419 MB
- reach.clipped: a wide face left whole -> the plate's faces are read over all 6,400 m² for the grid's 16 (2099's
  square: its harbour's 8.3 billion points a floor read, ten minutes each)
- ready.Place.forget: its caches never let go -> the place's caches past CACHE_ROOM are kept (2099's street held
  17.6 GB by its walkers' floor, its solids 4.7 GB); its CACHE_ROOM unread -> caches within it are let go
- ready.Place.parts_in: FACES_AT_ONCE unread (a query's faces all in one part) -> the rock's rays down cast against
  more than 40 faces at once (2099's square, a support's column of big objects, grew 2 GB in 10 s past its cap)
- ready.Place.faces_meeting: its boxes kept past CACHE_ROOM (`boxes_held` unread) -> the face boxes kept pass the
  room of 300 faces' boxes; an object whose boxes alone pass it kept -> the same
- ready.Place: its stage not held (`self.stage` left out) -> a Place made from place_build.opened alone reads its
  prims expired (2099's street: "Accessed invalid expired 'Xform' prim </street/Objects/bld_l1_bays>")
- ready.walkers_grid: its `within_memory` left uncalled -> the post's grid is read, not refused
- ready.settle_workers: `room` left out of the count -> three models run where two fit
- ready.settle_mass: its `engine_chosen(prim, "MuJoCo")` left out -> the adopted prop authoring its mass in its
  MuJoCo physics variant alone settles as a hull of DENSITY (NaN), not its 1.5496 kg times its scale cubed (#155)
- ready.settle_colliders: mujoco_chosen left out (the default variant read) -> the adopted bench collides by its
  triangles, so the block over its gap has nothing under it in its statics (#155)
- ready.collider_of: the `convexHull` approximation unread (every collider its triangles) -> the same
- ready.statics_near: the adopted objects' colliders unread (their drawn triangles taken) -> the same; every face
  in its box taken (near_hull left out) -> the post half a metre off the aslant stick's hull is in its statics (2099's
  square: palm_q2's box met two flags' 959,000 faces, a settle model of 15 GB)
- ready.check: the caches let go only past CACHE_ROOM before the settle (`forget(whole=True)` left out) -> the
  measures' caches are held into the settle (2099's square held 16 GB at its start)
- ready.solid_of: its walk without Usd.TraverseInstanceProxies() -> the adopted desk whose top stands under an
  instanceable prim (a SimReady model's) reads no solid, and `on` refuses "no support" (#155)
"""
import gc
import json
import pathlib
import tracemalloc

import numpy as np
import trimesh
from PIL import Image
from pxr import Gf, Sdf, Usd, UsdGeom, UsdPhysics, UsdSkel, Vt

from score.stages import place_build
from score.stages.place_build import launch_kit, ready


def box(stage, place, name, size, low, kind="model"):
    """An object of one cube `size` (x, y, z metres) whose lowest corner is `low`: a library model's, or with kind
    algorithm a piece built in code (place_build.blocks), whose role its `score:role` gives."""
    path = f"/{place}/Objects/{name}"
    holder = UsdGeom.Xform.Define(stage, path)
    holder.AddTranslateOp().Set(Gf.Vec3d(*(np.asarray(low) + np.asarray(size) / 2)))
    holder.AddRotateXYZOp().Set(Gf.Vec3f(0, 0, 0))
    holder.AddScaleOp().Set(Gf.Vec3f(1, 1, 1))
    cube = UsdGeom.Cube.Define(stage, f"{path}/geo")
    cube.CreateSizeAttr(1.0)
    cube.AddScaleOp().Set(Gf.Vec3f(*size))
    prim = holder.GetPrim()
    prim.CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set(kind)
    prim.CreateAttribute("score:library", Sdf.ValueTypeNames.String).Set(
        "algorithm/blocks" if kind == "algorithm" else f"model/{name}")
    return prim


def desk(stage, place):
    """A desk: a top 1.2 x 0.05 x 0.6 at 0.75 m on four legs, its corner at (-3, -3)."""
    prim = box(stage, place, "desk", (1.2, 0.05, 0.6), (-3.0, 0.70, -3.0))
    for number, (x, z) in enumerate(((-0.55, -0.25), (0.55, -0.25), (-0.55, 0.25), (0.55, 0.25))):
        leg = UsdGeom.Cube.Define(stage, f"{prim.GetPath()}/leg{number}")
        leg.CreateSizeAttr(1.0)
        leg.AddTranslateOp().Set(Gf.Vec3d(x, -0.375, z))
        leg.AddScaleOp().Set(Gf.Vec3f(0.05, 0.70, 0.05))


def hutch(stage, place):
    """A desk with a raised back: a top 1.0 x 0.05 x 0.6 at 0.75 m on two side panels, a back panel to 1.15 m, its
    corner at (0.2, 4.4); its box holds what lies on its top."""
    prim = box(stage, place, "hutch", (1.0, 0.05, 0.6), (0.2, 0.70, 4.4))
    for name, size, middle in (("left", (0.05, 0.70, 0.6), (-0.475, -0.375, 0.0)),
                               ("right", (0.05, 0.70, 0.6), (0.475, -0.375, 0.0)),
                               ("back", (1.0, 0.45, 0.05), (0.0, 0.2, 0.275))):
        panel = UsdGeom.Cube.Define(stage, f"{prim.GetPath()}/{name}")
        panel.CreateSizeAttr(1.0)
        panel.AddTranslateOp().Set(Gf.Vec3d(*middle))
        panel.AddScaleOp().Set(Gf.Vec3f(*size))


def wall(stage, place):
    """A wall 8 m long, 2.5 m high and 0.2 m thick along x at z 0, a doorway 1.2 m wide and 2.1 m high cut in its
    middle: one object of three blocks."""
    prim = box(stage, place, "wall", (3.4, 2.5, 0.2), (-4.0, 0.0, -0.1))
    for name, size, middle in (("right", (3.4, 2.5, 0.2), (4.6, 0.0, 0.0)), ("lintel", (1.2, 0.4, 0.2), (2.3, 1.05, 0.0))):
        block = UsdGeom.Cube.Define(stage, f"{prim.GetPath()}/{name}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(*middle))
        block.AddScaleOp().Set(Gf.Vec3f(*size))


def wall_along_z(stage, place, name, x, blocks):
    """A wall 0.2 m thick across x at `x`, one object of blocks (z low, z high, y low, y high)."""
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/{name}")
    holder.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    for number, (z_low, z_high, y_low, y_high) in enumerate(blocks):
        block = UsdGeom.Cube.Define(stage, f"{holder.GetPath()}/block{number}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(x, (y_low + y_high) / 2, (z_low + z_high) / 2))
        block.AddScaleOp().Set(Gf.Vec3f(0.2, y_high - y_low, z_high - z_low))


def lattice_gate(stage, place, name, x, z_low, z_high, high):
    """A folding gate across x at `x` from z_low to z_high and `high` tall, one object: its frame 6 cm wide and four
    bars 3 cm wide between, the gaps between them 17 cm (a stairwell's security gate)."""
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/{name}")
    holder.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    bars = [(z_low, z_low + 0.06, 0.0, high), (z_high - 0.06, z_high, 0.0, high), (z_low, z_high, 0.0, 0.06),
            (z_low, z_high, high - 0.06, high)]
    bars += [(middle - 0.015, middle + 0.015, 0.06, high - 0.06)
             for middle in np.linspace(z_low + 0.06, z_high - 0.06, 6)[1:-1]]
    for number, (bar_low, bar_high, y_low, y_high) in enumerate(bars):
        bar = UsdGeom.Cube.Define(stage, f"{holder.GetPath()}/bar{number}")
        bar.CreateSizeAttr(1.0)
        bar.AddTranslateOp().Set(Gf.Vec3d(x, (y_low + y_high) / 2, (bar_low + bar_high) / 2))
        bar.AddScaleOp().Set(Gf.Vec3f(0.05, y_high - y_low, bar_high - bar_low))


JOINTS = {"Root": (0, 0, 0), "Root/Hips": (0, 0.9, 0), "Root/Hips/Spine": (0, 1.3, 0),
          "Root/Hips/Spine/Head": (0, 1.5, 0), "Root/Hips/Spine/LeftHand": (0.3, 1.0, 0),
          "Root/Hips/Spine/RightHand": (-0.3, 1.0, 0), "Root/Hips/LeftLeg": (0.1, 0.9, 0),
          "Root/Hips/LeftLeg/LeftShin": (0.1, 0.5, 0), "Root/Hips/LeftLeg/LeftShin/LeftFoot": (0.1, 0.08, 0),
          "Root/Hips/RightLeg": (-0.1, 0.9, 0), "Root/Hips/RightLeg/RightShin": (-0.1, 0.5, 0),
          "Root/Hips/RightLeg/RightShin/RightFoot": (-0.1, 0.08, 0)}
PARTS = {"Root/Hips/Spine/Head": ((0, 1.6, 0), (0.2, 0.2, 0.2)), "Root/Hips/Spine": ((0, 1.2, 0), (0.35, 0.6, 0.2)),
         "Root/Hips/Spine/LeftHand": ((0.3, 1.0, 0), (0.08, 0.1, 0.08)),
         "Root/Hips/Spine/RightHand": ((-0.3, 1.0, 0), (0.08, 0.1, 0.08)),
         "Root/Hips/LeftLeg": ((0.1, 0.7, 0), (0.12, 0.4, 0.12)), "Root/Hips/RightLeg": ((-0.1, 0.7, 0), (0.12, 0.4, 0.12)),
         "Root/Hips/LeftLeg/LeftShin": ((0.1, 0.29, 0), (0.1, 0.42, 0.1)),
         "Root/Hips/RightLeg/RightShin": ((-0.1, 0.29, 0), (0.1, 0.42, 0.1)),
         "Root/Hips/LeftLeg/LeftShin/LeftFoot": ((0.1, 0.04, 0.05), (0.1, 0.08, 0.25)),
         "Root/Hips/RightLeg/RightShin/RightFoot": ((-0.1, 0.04, 0.05), (0.1, 0.08, 0.25))}


def skinned(stage, path, points, faces, joints):
    """A mesh under a skeleton, each point bound wholly to its joint's number."""
    mesh = UsdGeom.Mesh.Define(stage, path)
    mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(points, np.float32)))
    mesh.CreateFaceVertexCountsAttr([3] * len(faces))
    mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(faces, np.int32).reshape(-1)))
    binding = UsdSkel.BindingAPI.Apply(mesh.GetPrim())
    binding.CreateJointIndicesPrimvar(False, 1).Set(Vt.IntArray(list(map(int, joints))))
    binding.CreateJointWeightsPrimvar(False, 1).Set(Vt.FloatArray([1.0] * len(joints)))
    binding.CreateGeomBindTransformAttr(Gf.Matrix4d(1))


def person(stage, place, name, spot, without=(), torn=False, stepping=False):
    """A person 1.7 m tall of boxes bound to a skeleton (head, hands, legs, feet), standing at `spot`, held still;
    `without` its parts left off, `torn` a sleeve from its chest to its left hand pulled 12 cm out (more than double, under
    route_stretch.MOST_METRES), `stepping` its left foot lifted 10 cm and its spot time-sampled a step on (a walker). Its
    SkelRoot's
    box reaches 40 cm under its feet, as a real body's box holds every clip at once."""
    import trimesh
    root = UsdSkel.Root.Define(stage, f"/{place}/Objects/{name}")
    root.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("character")
    root.CreateExtentAttr([Gf.Vec3f(-0.5, -0.4, -0.5), Gf.Vec3f(0.5, 1.8, 0.5)])
    place_build.posed(root.GetPrim(), spot, (0, 0, 0), (1, 1, 1))
    if stepping:
        move = UsdGeom.Xformable(root.GetPrim()).GetOrderedXformOps()[0]
        move.Set(Gf.Vec3d(*spot), 0.0)
        move.Set(Gf.Vec3d(spot[0], spot[1], spot[2] + 0.7), 24.0)
    skeleton = UsdSkel.Skeleton.Define(stage, f"{root.GetPath()}/Skeleton")
    order = list(JOINTS)
    skeleton.CreateJointsAttr(order)
    skeleton.CreateBindTransformsAttr([Gf.Matrix4d(1).SetTranslate(Gf.Vec3d(*JOINTS[joint])) for joint in order])
    local = {joint: np.subtract(JOINTS[joint], JOINTS[joint.rsplit("/", 1)[0]] if "/" in joint else 0).astype(float)
             for joint in order}
    skeleton.CreateRestTransformsAttr([Gf.Matrix4d(1).SetTranslate(Gf.Vec3d(*map(float, local[joint]))) for joint in order])
    held = UsdSkel.Animation.Define(stage, f"{root.GetPath()}/Held")
    held.CreateJointsAttr(order)
    moved = {joint: local[joint] + ([0.12, 0, 0] if torn and joint.endswith("LeftHand") else 0)
             + ([0, 0.1, 0] if stepping and joint.endswith("LeftFoot") else 0) for joint in order}
    held.CreateTranslationsAttr([Gf.Vec3f(*map(float, moved[joint])) for joint in order])
    held.CreateRotationsAttr([Gf.Quatf(1)] * len(order))
    held.CreateScalesAttr([Gf.Vec3h(1, 1, 1)] * len(order))
    binding = UsdSkel.BindingAPI.Apply(skeleton.GetPrim())
    binding.CreateAnimationSourceRel().SetTargets([held.GetPath()])
    UsdSkel.BindingAPI.Apply(root.GetPrim()).CreateSkeletonRel().SetTargets([skeleton.GetPath()])
    for number, (joint, (middle, size)) in enumerate(PARTS.items()):
        if any(joint.endswith(part) for part in without):
            continue
        part = trimesh.creation.box(size)
        skinned(stage, f"{root.GetPath()}/part{number}", part.vertices + middle, part.faces,
                [order.index(joint)] * len(part.vertices))
    if torn:
        sleeve = [(0.2, 1.1, 0.1), (0.2, 1.15, 0.1), (0.26, 1.1, 0.1), (0.26, 1.15, 0.1)]
        joints = [order.index("Root/Hips/Spine")] * 2 + [order.index("Root/Hips/Spine/LeftHand")] * 2
        skinned(stage, f"{root.GetPath()}/sleeve", sleeve, [(0, 2, 1), (1, 2, 3)], joints)


def hatch(stage, place, name, tunnel_at, radius, length):
    """A round hatch 1 m across standing on a tunnel's deck in the plane of its end wall (the tunnel along +x)."""
    import trimesh
    from score.stages.place_build import dome_shell
    deck = tunnel_at[1] + dome_shell.FLOOR * radius
    disc = trimesh.creation.cylinder(radius=0.5, height=0.05, sections=48)
    disc.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 1, 0)))
    disc.apply_translation((tunnel_at[0] + length - dome_shell.CAP_THICK / 2, deck + 0.5, tunnel_at[2]))
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/{name}")
    holder.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    mesh = UsdGeom.Mesh.Define(stage, f"{holder.GetPath()}/geo")
    mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(disc.vertices, np.float32)))
    mesh.CreateFaceVertexCountsAttr([3] * len(disc.faces))
    mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(disc.faces, np.int32).reshape(-1)))


def rock(stage, place, name, middle, radius):
    """A rock: an icosphere of `radius` round `middle`, one mesh under its object."""
    shape = trimesh.creation.icosphere(subdivisions=1, radius=radius)
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/{name}")
    holder.AddTranslateOp().Set(Gf.Vec3d(*map(float, middle)))
    holder.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    mesh = UsdGeom.Mesh.Define(stage, f"{holder.GetPath()}/geo")
    mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(shape.vertices, np.float32)))
    mesh.CreateFaceVertexCountsAttr([3] * len(shape.faces))
    mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(shape.faces, np.int32).reshape(-1)))


def rock_field(folder):
    """A second ground at x 20 holding 300 rocks bedded a third of their size into it, a rock 30 cm over it, a crate
    laid 10 cm into a rock (rock_big), and a sky dome (a sphere 300 m round the place, `score:kind` light)."""
    place_build.ground(folder, "field", 6.0, (20.0, -0.02, 0.0))
    stage, place = place_build.opened(folder)
    floor = ready.levels_under(ready.Place(stage, place), "ground", (6.5, 0.0))[-1]  # the field is the same disc
    for number in range(300):  # 20 x 15 spots 0.35 m apart, none touching the next
        radius = 0.06 + 0.03 * (number % 4)
        x, z = 16.6 + 0.35 * (number % 20), -2.45 + 0.35 * (number // 20)
        rock(stage, place, f"rock{number}", (x, floor + radius / 3, z), radius)
    rock(stage, place, "rock_float", (20.0, floor + 0.3 + 0.2, 4.5), 0.2)
    rock(stage, place, "rock_big", (17.0, floor + 0.1, 4.6), 0.3)
    box(stage, place, "crate_in_rock", (0.4, 0.4, 0.4), (17.2, floor, 4.4))
    sky = UsdGeom.Xform.Define(stage, f"/{place}/Objects/sky")
    sky.GetPrim().CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("light")
    dome = trimesh.creation.icosphere(subdivisions=2, radius=300.0)
    mesh = UsdGeom.Mesh.Define(stage, f"{sky.GetPath()}/Dome")
    mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(dome.vertices, np.float32)))
    mesh.CreateFaceVertexCountsAttr([3] * len(dome.faces))
    mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(dome.faces, np.int32).reshape(-1)))
    for side, x in (("near", 18.0), ("far", 240.0)):  # 12 m and 234 m past the reached objects (wall2 at x 5.5)
        rock(stage, place, f"rock_{side}_a", (x, 3.0, -8.0), 1.0)
        rock(stage, place, f"rock_{side}_b", (x + 0.5, 3.0, -8.0), 1.0)
    stage.GetRootLayer().Save()
    place_build.ground(folder, "far_shore", 10.0, (320.0, -0.02, 0.0))


def skyline(folder):
    """A planned square (plan.json's floor 4 m across) on a ground disc: a wall on its floor, a frame 12 m past its
    edge (a near structure a walker reaches) and a tower 1 km off (a skyline's, only seen): its walkers' grid."""
    concept = folder / "concept.png"
    folder.mkdir()
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "square", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 6.0, (0.0, -0.02, 0.0))
    (folder / "plan.json").write_text(json.dumps({"place": "square", "floor": [[-2.0, -2.0], [2.0, 2.0]]}))
    stage, place = place_build.opened(folder)
    box(stage, place, "wall_left", (0.2, 2.5, 4.0), (-2.2, 0.0, -2.0))
    box(stage, place, "near_frame", (0.4, 3.0, 0.4), (14.0, 0.0, 0.0))
    box(stage, place, "far_tower_wall", (20.0, 200.0, 20.0), (1000.0, 0.0, 1000.0))
    stage.GetRootLayer().Save()
    laid = ready.Place(*place_build.opened(folder))
    return laid.roles["far_tower_wall"], ready.grid_rectangle(laid)


def room(folder, cut, hood=0.0, length=4.0, roof=True, porch=0.0):
    """A room 4 m wide and `length` deep inside, 2.5 m high, on a ground disc: four walls 0.2 m thick, a roof slab
    (unless not `roof`), a doorway 1.0 x 2.1 m in its back wall filled by its shut door; `cut` leaves its front wall out
    (the concept's section, built); `hood` metres of the door's own frame (two cheeks and a head) standing out of the
    wall; `porch` metres of roof standing out past the back wall over the ground (a porch outside the door)."""
    folder.mkdir()
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "room", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 6.0, (0.0, -0.02, 0.0))
    stage, place = place_build.opened(folder)
    box(stage, place, "wall_left", (0.2, 2.5, length + 0.4), (-2.2, 0.0, -2.2))
    box(stage, place, "wall_right", (0.2, 2.5, length + 0.4), (2.0, 0.0, -2.2))
    back = box(stage, place, "wall_back", (1.5, 2.5, 0.2), (-2.0, 0.0, -2.2))
    for name, size, middle in (("right", (1.5, 2.5, 0.2), (2.5, 0.0, 0.0)), ("lintel", (1.0, 0.4, 0.2), (1.25, 1.05, 0.0))):
        block = UsdGeom.Cube.Define(stage, f"{back.GetPath()}/{name}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(*middle))
        block.AddScaleOp().Set(Gf.Vec3f(*size))
    door = box(stage, place, "door", (0.98, 2.09, 0.05), (-0.49, 0.0, -2.125))
    for name, size, middle in (("cheek_left", (0.1, 2.2, hood), (-0.55, 0.0, -hood / 2 - 0.075)),
                               ("cheek_right", (0.1, 2.2, hood), (0.55, 0.0, -hood / 2 - 0.075)),
                               ("head", (1.2, 0.1, hood), (0.0, 1.1, -hood / 2 - 0.075))) if hood else ():
        block = UsdGeom.Cube.Define(stage, f"{door.GetPath()}/{name}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(*middle))
        block.AddScaleOp().Set(Gf.Vec3f(*size))
    if not cut:
        box(stage, place, "wall_front", (4.4, 2.5, 0.2), (-2.2, 0.0, length - 2.0))
    if roof:
        box(stage, place, "roof", (4.4, 0.2, length + 0.4 + porch), (-2.2, 2.5, -2.2 - porch))
    stage.GetRootLayer().Save()
    return folder


def cockpit(folder, cut=False, roof=True):
    """The room (its front left out when `cut`, its roof when not `roof`) with a seat 0.8 m high filling its floor
    (no room left to stand under its roof), its door marked opening onto that seat: a seat-in cabin, 2099's capsule."""
    folder = room(folder, cut, roof=roof)
    stage, place = place_build.opened(folder)
    box(stage, place, "crate_seat", (3.8, 0.8, 3.8), (-1.9, 0.0, -1.9))
    stage.GetRootLayer().Save()
    place_build.door(folder, "door", seat="crate_seat")
    return folder


def joined_room(folder):
    """The cut room (its front wall left out) with that open front a joined doorway (place.json `joins`): the place
    joined there closes it."""
    folder = room(folder, True)
    record = place_build.record_of(folder)
    record["joins"] = {"front": {"middle": [0.0, 0.0, 2.1], "inward": [0.0, 0.0, -1.0], "wide": 4.4, "sill": 0.0,
                                 "head": 2.5, "to": "street"}}
    place_build.write_record(folder, record)
    return folder


def shop(folder, crates=False, role="structure"):
    """A shop's room 4 x 4 m inside as one structure (walls, roof) on a ground disc, a window 1.2 m wide from 0.3 to
    2.0 m left open in its front wall, a glassless gap; in an outside place it is a room of a structure. `crates`:
    nine crates 2 m high standing through the room (its furniture, props); `role` the shop's (a fixed model's hollow)."""
    folder.mkdir()
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "shop", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 6.0, (0.0, -0.02, 0.0))
    stage, place = place_build.opened(folder)
    holder = UsdGeom.Xform.Define(stage, f"/{place}/Objects/shop").GetPrim()
    holder.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set(role)
    for name, size, low in (("left", (0.2, 2.5, 4.4), (-2.2, 0.0, -2.2)), ("right", (0.2, 2.5, 4.4), (2.0, 0.0, -2.2)),
                            ("back", (4.4, 2.5, 0.2), (-2.2, 0.0, -2.2)), ("roof", (4.4, 0.2, 4.4), (-2.2, 2.5, -2.2)),
                            ("front_left", (2.2, 2.5, 0.2), (-2.2, 0.0, 2.0)), ("front_right", (1.0, 2.5, 0.2), (1.2, 0.0, 2.0)),
                            ("sill", (1.2, 0.3, 0.2), (0.0, 0.0, 2.0)), ("lintel", (1.2, 0.5, 0.2), (0.0, 2.0, 2.0))):
        block = UsdGeom.Cube.Define(stage, f"{holder.GetPath()}/{name}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(*(np.asarray(low) + np.asarray(size) / 2)))
        block.AddScaleOp().Set(Gf.Vec3f(*size))
    stage.GetRootLayer().Save()
    if crates:
        stage, place = place_build.opened(folder)
        for number, (x, z) in enumerate((x, z) for x in (-1.6, -0.4, 0.8) for z in (-1.6, -0.4, 0.8)):
            box(stage, place, f"crate{number}", (0.5, 2.0, 0.5), (x, 0.0, z))
        stage.GetRootLayer().Save()
    return folder


def latticed(folder):
    """The shop marked an open frame (place_build.lattice: a lattice tower's frame)."""
    place = shop(folder)
    place_build.lattice(place, "shop")
    return place


def stairway(folder):
    """The shop marked a stair's walker ways (place_build.WAYS: a switchback's foot and landings)."""
    place = shop(folder)
    stage, name = place_build.opened(place)
    stage.GetPrimAtPath(f"/{name}/Objects/shop").CreateAttribute(place_build.WAYS, Sdf.ValueTypeNames.String).Set("{}")
    place_build.saved(stage)
    return place


def seated_rooms(folder, cut):
    """The room (its front wall left out when `cut`) without its back wall, and a neighbour place, `hall`, holding
    that wall with the doorway the room's door fills and, behind it, an alcove (a slab 0.1 m high, two side walls and a
    roof) standing on the room's ground, a post 150 m off, and a wall 300 m long 20 m behind the room (within its sight,
    reaching far past it); both seated in one area, turned a quarter and shifted alike. (room, hall)."""
    folder.mkdir()
    own = room(folder / "room", cut)
    place_build.remove(own, "wall_back")
    hall = room(folder / "hall", False)
    for name in ("wall_left", "wall_right", "wall_front", "roof", "door", "ground"):
        place_build.remove(hall, name)
    stage, place = place_build.opened(hall)
    for name, size, low in (("alcove_floor", (2.4, 0.1, 2.0), (-1.2, 0.0, -4.7)),  # past the door's FIT_DEPTH
                            ("alcove_left", (0.2, 2.5, 2.5), (-1.4, 0.0, -4.7)),
                            ("alcove_right", (0.2, 2.5, 2.5), (1.2, 0.0, -4.7)),
                            ("alcove_roof", (2.8, 0.2, 2.5), (-1.4, 2.5, -4.7)),
                            ("far_post", (0.5, 3.0, 0.5), (150.0, 0.0, 0.0)),  # past the room's sight
                            ("long_wall", (300.0, 3.0, 0.2), (-150.0, 0.0, -20.0))):  # lent, stretching past it
        box(stage, place, name, size, low, "algorithm").CreateAttribute(
            "score:role", Sdf.ValueTypeNames.String).Set("structure")
    stage.GetRootLayer().Save()
    seat = np.identity(4)
    seat[:3, :3], seat[:3, 3] = [[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]], [3.0, 0.0, 1.0]
    for folder in (own, hall):
        record = place_build.record_of(folder)
        record["seat"] = {"area": "block", "matrix": seat.T.reshape(-1).tolist(), "from": "the test's"}
        place_build.write_record(folder, record)
    return own, hall


def edge_door(folder):
    """A door's side its leaf swings to (+1 or -1 along its through axis, x): a room of walls 4 m deep ending at x 2.99,
    its door 0.2 m thick standing in its front doorway with its middle at x 3.06, past the room's box, and round the
    door a neighbour's shaft (x 3.0 to 6.4) laid as the place's backdrop (place.json `backdrop`)."""
    folder.mkdir()
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "edge", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 8.0, (0.0, -0.02, 0.0))
    stage, place = place_build.opened(folder)
    room_walls = box(stage, place, "room", (0.2, 2.5, 4.0), (-3.0, 0.0, -2.0), "algorithm")  # its back wall, then its sides and front
    for name, size, middle in (("left", (5.99, 2.5, 0.2), (2.895, 0.0, -1.9)), ("right", (5.99, 2.5, 0.2), (2.895, 0.0, 1.9)),
                               ("front_left", (0.2, 2.5, 1.4), (5.79, 0.0, -1.2)),
                               ("front_right", (0.2, 2.5, 1.4), (5.79, 0.0, 1.2))):
        block = UsdGeom.Cube.Define(stage, f"{room_walls.GetPath()}/{name}")
        block.CreateSizeAttr(1.0)
        block.AddTranslateOp().Set(Gf.Vec3d(*middle))
        block.AddScaleOp().Set(Gf.Vec3f(*size))
    room_walls.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("structure")
    box(stage, place, "landing_shaft", (3.4, 3.4, 6.0), (3.0, 0.0, -3.0), "algorithm").CreateAttribute(
        "score:role", Sdf.ValueTypeNames.String).Set("structure")
    box(stage, place, "door", (0.2, 2.0, 1.0), (2.96, 0.0, -0.5))
    stage.GetRootLayer().Save()
    record = place_build.record_of(folder)
    record["backdrop"] = ["landing_shaft"]  # read before the room, by name
    place_build.write_record(folder, record)
    laid = ready.Place(*place_build.opened(folder))
    middle, axes, _ = ready.frame_of(laid, "door")
    swing = ready.swing_of(laid, "door")
    opened = ready.turned(laid.meshes["door"], swing["hinge"], swing["degrees"])
    return float(np.sign((opened.centroid - middle) @ axes[2] * axes[2][0]))


def planted(folder):
    """The fixture place: a ground disc, a wall with a 1.2 m opening and its door, and every planted fault."""
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "fixture", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 7.0, (0.0, -0.02, 0.0))
    place_build.tube(folder, "tunnel", 1.4, 3.0, (-3.0, 0.0, 2.5))  # its far end, at z 5.5, joins nothing
    place_build.tube(folder, "crawl", 0.7, 2.0, (3.5, 0.0, -5.0), (0.0, 90.0, 0.0))
    stage, place = place_build.opened(folder)
    wall(stage, place)
    box(stage, place, "door", (1.18, 2.08, 0.05), (-0.59, 0.0, -0.025))  # 1 to 2 cm inside its opening
    wall_along_z(stage, place, "wall2", 5.5, [(-2.5, -1.6, 0, 2.5), (-0.4, 0.4, 0, 2.5), (1.6, 2.5, 0, 2.5),
                                              (-1.6, -0.4, 2.1, 2.5), (0.4, 1.6, 2.1, 2.5), (3.5, 4.0, 0, 2.5),
                                              (2.5, 3.5, 2.1, 2.5)])
    lattice_gate(stage, place, "door_lattice", 5.5, 2.5, 3.5, 2.1)  # fills its 1.0 x 2.1 m opening, bars and gaps
    box(stage, place, "door_small", (0.05, 2.1, 0.8), (5.475, 0.0, -1.4))
    box(stage, place, "door_big", (0.05, 2.4, 1.6), (5.375, 0.0, 0.2))
    box(stage, place, "blocker", (2.4, 1.0, 1.1), (-1.2, 0.0, -1.4))
    box(stage, place, "hatch_free", (1.0, 2.0, 0.05), (2.5, 0.0, 3.0))
    box(stage, place, "bulkhead", (3.0, 2.8, 0.2), (-4.5, 0.0, 2.3))
    box(stage, place, "crate_ok", (0.5, 0.5, 0.5), (4.0, 0.0, 1.0))
    box(stage, place, "rock_sunk", (0.6, 0.6, 0.6), (-2.0, -0.32, 5.6))  # bedded 30 cm in the ground
    box(stage, place, "crate_float", (0.5, 0.5, 0.5), (-1.0, 0.4, -4.5))
    leaning = box(stage, place, "crate_tilted", (1.0, 0.4, 0.6), (-2.9, 0.0, -4.6))  # one edge down, 3 degrees
    leaning.GetAttribute("xformOp:rotateXYZ").Set(Gf.Vec3f(0, 0, 3))
    leaning.GetAttribute("xformOp:translate").Set(Gf.Vec3d(-2.4, -0.02 + 0.5 * np.sin(np.radians(3)) + 0.2 * np.cos(
        np.radians(3)), -4.3))
    for name, size, low in (("footing", (1.0, 0.6, 1.0), (4.0, -0.42, -3.0)),  # a structure sunk 0.4 m in the ground
                            ("slab_float", (1.0, 0.2, 1.0), (-4.5, 0.2, -5.5))):  # one 22 cm over it
        box(stage, place, name, size, low, "algorithm").CreateAttribute(
            "score:role", Sdf.ValueTypeNames.String).Set("structure")
    box(stage, place, "crate_a", (0.5, 0.5, 0.5), (1.5, 0.0, -3.5))
    box(stage, place, "crate_b", (0.5, 0.5, 0.5), (1.9, 0.0, -3.5))
    desk(stage, place)
    box(stage, place, "monitor", (0.5, 0.35, 0.1), (-2.65, 1.5, -2.8))
    box(stage, place, "tipper", (0.4, 0.4, 0.4), (-3.3, 0.75, -2.9))
    box(stage, place, "panel", (0.6, 0.4, 0.05), (2.0, 0.5, 1.0))
    hutch(stage, place)
    box(stage, place, "pad", (0.3, 0.03, 0.2), (0.55, 0.75, 4.55))  # on the hutch's top, inside its box
    floor = ready.levels_under(ready.Place(stage, place), "ground", (-5.5, 0.0))[-1]
    person(stage, place, "person_ok", (-5.5, floor, 0.0))
    place_build.rested(stage, f"/{place}/Objects/person_ok", (-5.5, floor, 0.0), (0, 0, 0), (1, 1, 1))
    person(stage, place, "person_float", (-5.5, floor + 0.3, 1.5))
    person(stage, place, "person_broken", (-5.5, floor, -1.5), without=("Head", "RightHand"))
    person(stage, place, "person_torn", (-5.5, floor, -3.0), torn=True)
    person(stage, place, "walker", (-5.5, floor, 3.0), stepping=True)
    person(stage, place, "walker_float", (-5.5, floor + 0.3, 4.3), stepping=True)
    hatch(stage, place, "hatch_round", (-6.5, 0.0, -6.0), 1.0, 1.0)
    hatch(stage, place, "hatch_squared", (-6.5, 0.0, 6.0), 1.0, 1.0)
    decal = UsdGeom.Xform.Define(stage, f"/{place}/Objects/decal").GetPrim()
    decal.CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    stage.GetRootLayer().Save()
    place_build.tube(folder, "lock_round", 1.0, 1.0, (-6.5, 0.0, -6.0), (0.0, 90.0, 0.0), cap_door="hatch_round")
    place_build.tube(folder, "lock_squared", 1.0, 1.0, (-6.5, 0.0, 6.0), (0.0, 90.0, 0.0), cap=[1.0, 1.0])
    rock_field(folder)
    return folder


def hatched(folder):
    """A wall 14 m wide (past the ground's edge) with a hatch 1.1 m across in it (its sill 0.26 m up, its top 1.35 m), its leaf a door, on a
    ground disc: the walkers' floor either side joined through it (one piece) or not; (piece one side, the other)."""
    folder.mkdir()
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "hull", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 6.0, (0.0, -0.02, 0.0))
    stage, place = place_build.opened(folder)
    for name, size, low in (("hull_left", (6.45, 2.5, 0.2), (-7.0, 0.0, -0.1)), ("hull_right", (6.45, 2.5, 0.2),
                            (0.55, 0.0, -0.1)), ("hull_sill", (1.1, 0.26, 0.2), (-0.55, 0.0, -0.1)),
                            ("hull_head", (1.1, 1.15, 0.2), (-0.55, 1.35, -0.1))):
        box(stage, place, name, size, low, "algorithm").CreateAttribute(
            "score:role", Sdf.ValueTypeNames.String).Set("structure")
    box(stage, place, "hatch", (1.1, 1.09, 0.05), (-0.55, 0.26, -0.025))
    stage.GetRootLayer().Save()
    return folder


def joined_through(folder):
    """Whether the walkers' floor 1 m either side of the hatch is one piece, every door open (the walkway check's)."""
    stage, place = place_build.opened(folder)
    grid, cells, heights, standing, pieces = ready.walkers_floor(ready.Place(stage, place))
    sides = [ready.spans_near(grid, cells, heights, standing, np.array([0.0, 0.0, way])) for way in (-1.0, 1.0)]
    return all(len(side) for side in sides) and pieces[sides[0][0]] == pieces[sides[1][0]]


def climbed(folder, blocked):
    """A launch tower's switchback (launch_kit, two levels 4.2 and 8.4 m up) on a ground disc, its foot and levels
    marked as the kit step marks them (`score:ways`), and with `blocked` a slab 0.85 m over its second flight's
    treads: the stair's targets the walkway check tells."""
    folder.mkdir()
    concept = folder / "concept.png"
    Image.new("RGB", (8, 8)).save(concept)
    place_build.start(folder / "place", "tower", concept)
    folder = folder / "place"
    place_build.ground(folder, "ground", 6.0, (0.0, -0.02, 0.0))
    sizes = {"deep": 2.6, "landing": 1.3, "levels": [4.2, 8.4]}
    launch_kit.write(folder / "stair.usda", "switchback", sizes)
    stage, place = place_build.opened(folder)
    stair = UsdGeom.Xform.Define(stage, f"/{place}/Objects/stair").GetPrim()
    stair.GetReferences().AddReference("./stair.usda")
    stair.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("structure")
    stair.CreateAttribute(ready.WAYS, Sdf.ValueTypeNames.String).Set(json.dumps(launch_kit.ways("switchback", sizes)))
    if blocked:
        box(stage, place, "slab", (1.0, 0.1, 1.2), (-0.5, 4.0, 0.08), "algorithm").CreateAttribute(
            "score:role", Sdf.ValueTypeNames.String).Set("structure")
    stage.GetRootLayer().Save()
    walkways, _ = ready.walkway_faults(ready.Place(*place_build.opened(folder)))
    return sorted(fault["target"] for fault in walkways if fault["target"].startswith("stair ("))


def adopted_settle_mass():
    """An adopted prop (#155) settles with the mass its asset authors in its MuJoCo physics variant, times its laid
    scale cubed, the stage's own choice of variant put back after."""
    stage = Usd.Stage.CreateInMemory()
    prop = UsdGeom.Xform.Define(stage, "/p/Objects/prop_1")
    prop.AddScaleOp().Set(Gf.Vec3f(2.0, 2.0, 2.0))
    UsdGeom.Mesh.Define(stage, "/p/Objects/prop_1/geo")
    variants = prop.GetPrim().GetVariantSets().AddVariantSet("MuJoCo")
    for name in ("Disabled", "Enabled"):
        variants.AddVariant(name)
    variants.SetVariantSelection("Enabled")
    with variants.GetVariantEditContext():
        UsdPhysics.MassAPI.Apply(stage.OverridePrim("/p/Objects/prop_1/geo")).CreateMassAttr(1.5496)
    variants.SetVariantSelection("Disabled")
    laid = type("Laid", (), {"prims": {"prop_1": prop.GetPrim()}})()
    assert np.isclose(ready.settle_mass(laid, "prop_1"), 1.5496 * 8)
    assert laid.prims["prop_1"].GetVariantSets().GetVariantSelection("MuJoCo") == "Disabled"


def adopted_settle_colliders():
    """An adopted bench (#155), two blocks 0.3 m apart in one collision mesh, collides by its triangles in its default
    physics variant and by their convex hull in its MuJoCo one: a block laid over its gap is held in the settle by the
    hull's top under it, while the bench drawn, its variant put back, still shows the gap."""
    stage = Usd.Stage.CreateInMemory()
    blocks = trimesh.util.concatenate([trimesh.creation.box([0.5, 0.5, 0.5]).apply_translation([x, 0.25, 0.0])
                                       for x in (-0.4, 0.4)])
    bench = UsdGeom.Xform.Define(stage, "/p/Objects/bench").GetPrim()
    bench.CreateAttribute("score:library", Sdf.ValueTypeNames.String).Set("model/simready_bench_a01@1")
    mesh = UsdGeom.Mesh.Define(stage, "/p/Objects/bench/geo")
    mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(blocks.vertices, dtype=np.float32)))
    mesh.CreateFaceVertexCountsAttr([3] * len(blocks.faces))
    mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(blocks.faces, dtype=np.int32).reshape(-1)))
    UsdPhysics.CollisionAPI.Apply(mesh.GetPrim())
    UsdPhysics.MassAPI.Apply(mesh.GetPrim()).CreateMassAttr(30.0)
    UsdPhysics.MeshCollisionAPI.Apply(mesh.GetPrim())
    variants = bench.GetVariantSets().AddVariantSet("MuJoCo")
    for name, approximation in (("Enabled", UsdPhysics.Tokens.convexHull), ("Disabled", UsdPhysics.Tokens.none)):
        variants.AddVariant(name)
        variants.SetVariantSelection(name)
        with variants.GetVariantEditContext():
            UsdPhysics.MeshCollisionAPI(stage.OverridePrim("/p/Objects/bench/geo")).CreateApproximationAttr(
                approximation)
    box(stage, "p", "block", (0.1, 0.1, 0.1), (-0.05, 0.5, -0.05))
    laid = ready.Place(stage, "p")
    colliders = ready.settle_colliders(laid)
    statics = ready.statics_near(laid, "block", colliders, laid.meshes["block"].convex_hull.vertices)
    under = trimesh.Trimesh(statics.reshape(-1, 3), np.arange(len(statics) * 3).reshape(-1, 3), process=False)
    held = under.ray.intersects_any([[0.0, 0.55, 0.0]], [[0.0, -1.0, 0.0]])
    drawn = laid.meshes["bench"].ray.intersects_any([[0.0, 0.55, 0.0]], [[0.0, -1.0, 0.0]])
    assert list(colliders) == ["bench"] and held[0] and not drawn[0], (list(colliders), held, drawn)
    assert laid.prims["bench"].GetVariantSets().GetVariantSelection("MuJoCo") == "Disabled"


def settle_statics_near_body():
    """A stick laid aslant (1.4 m, turned 45 degrees) on a floor, a post standing in its box half a metre off its
    hull: the settle holds the floor under the stick still, never the post's faces, which its box alone would take
    (2099's square: palm_q2's box met two flags' 959,000 faces, a model of 15 GB)."""
    stage = Usd.Stage.CreateInMemory()
    stick = box(stage, "p", "stick", (1.4, 0.05, 0.05), (-0.2, 0.475, -0.025))
    UsdGeom.Xformable(stick).GetOrderedXformOps()[1].Set(Gf.Vec3f(0, 0, 45))
    for name, size, low in (("floor", (3.0, 0.1, 3.0), (-1.5, -0.1, -1.5)), ("post", (0.1, 0.1, 0.1),
                                                                              (0.8, 0.05, -0.05))):
        box(stage, "p", name, size, low, kind="algorithm").CreateAttribute(
            "score:role", Sdf.ValueTypeNames.String).Set("structure")
    laid = ready.Place(stage, "p")
    statics = ready.statics_near(laid, "stick", {}, laid.meshes["stick"].convex_hull.vertices)
    post, floor = laid.meshes["post"].bounds, laid.meshes["floor"].bounds
    inside = lambda bounds: np.all((statics.min(axis=1) >= bounds[0] - 1e-9)  # noqa: E731
                                   & (statics.max(axis=1) <= bounds[1] + 1e-9), axis=1)
    assert inside(floor).any() and not inside(post).any(), (inside(floor).sum(), inside(post).sum())


def held_up_and_far_ground(monkeypatch):
    """A pole (a prop 3 m tall) with a string's end mounted on its head (a run 2 m long, its middle past the pole's box,
    `score:support` wall:pole), a second string strung between a post and the pole (`score:relation` between) and a
    rail of the same size mounted on nothing: the settle holds the rail still against the pole, never the strings
    it holds up (2099's square: its lantern poles pushed off by their strings' ends); and a ground slab 30 m off the
    laid objects, within the plan's floor, is far scenery, never a ground with no triangles to collide by (its land_far)."""
    stage = Usd.Stage.CreateInMemory()
    box(stage, "p", "pole", (0.2, 3.0, 0.2), (-0.1, 0.0, -0.1))
    for name, low, marks in (("string", (0.0, 2.8, -0.05), {"score:role": "mount", "score:support": "wall:pole"}),
                             ("strung", (0.0, 2.6, -0.05), {"score:role": "mount", "score:relation": "between post pole"}),
                             ("rail", (0.0, 2.4, -0.05), {"score:role": "mount"})):
        piece = box(stage, "p", name, (2.0, 0.1, 0.1), low)
        for key, value in marks.items():
            piece.CreateAttribute(key, Sdf.ValueTypeNames.String).Set(value)
    box(stage, "p", "stand", (0.5, 0.75, 0.5), (5.0, 0.0, 5.0))  # a bucket on its shelf, the stand's middle in it
    box(stage, "p", "bucket", (0.32, 0.34, 0.32), (5.09, 0.22, 5.09))
    box(stage, "p", "far_water", (10.0, 0.1, 10.0), (30.0, -0.1, -5.0)).CreateAttribute(
        "score:ground", Sdf.ValueTypeNames.Bool).Set(True)
    walkable = ready.walkable_of
    monkeypatch.setattr(ready, "walkable_of", lambda stage: np.array([[-100.0, -100.0], [100.0, 100.0]]))
    laid = ready.Place(stage, "p")
    monkeypatch.setattr(ready, "walkable_of", walkable)
    assert sorted(ready.held_by(laid, "pole")) == ["string", "strung"], ready.held_by(laid, "pole")
    assert (ready.held_by(laid, "stand"), ready.held_by(laid, "bucket")) == (["bucket"], []), \
        (ready.held_by(laid, "stand"), ready.held_by(laid, "bucket"))
    assert laid.roles["far_water"] == "scenery" and "far_water" not in laid.names, laid.roles["far_water"]


def seated_key():
    """A panel plate (a ring 0.4 m across, 1 cm thick, its cut-out 12 cm across) round a key seated in its cut-out
    (a cylinder 11.8 cm across, 14 cm tall through it: the plate's middle lies inside the key), the same plate's
    cut-out 11.8 cm across round a key 12.4 cm across, 3 mm into the plate all round its rim (an interference fit), a stud 10 cm long
    over the plate, its middle in the key, and a sheet with no inside (one quad) across the stud 3.5 cm from its end,
    its middle off the stud; a hob (a box 1 x 0.1 x 1 with no bottom) sunk 2 cm into a solid counter (told); a unit mounted on a
    wall, its back plate 4 mm thick, the plate's middle 0.5 mm into the wall; a shell laid as an open mesh (a floor
    and a ceiling, one sheet each 20 m across, 3 m apart) round a lamp between them, the lamp's middle read inside it
    every way; a box mounted on a window (its support wall:<the window>) 2 cm into it, and another 4 cm into its own: each
    one's penetration faults."""
    moved = trimesh.transformations.translation_matrix
    hob = trimesh.creation.box((1.0, 0.1, 1.0), moved((10.0, 0.23, 0.0)))
    hob.update_faces(hob.face_normals[:, 1] > -0.5)  # its bottom left open
    stage = Usd.Stage.CreateInMemory()
    shapes = {"plate": trimesh.creation.annulus(0.06, 0.2, 0.01, sections=48),
              "key": trimesh.creation.cylinder(0.059, 0.14, sections=48),
              "tight_plate": trimesh.creation.annulus(0.059, 0.2, 0.01, sections=48, transform=moved((-3.0, 0.0, 0.0))),
              "tight_key": trimesh.creation.cylinder(0.062, 0.14, sections=48, transform=moved((-3.0, 0.0, 0.0))),
              "stud": trimesh.creation.box((0.1, 0.02, 0.02), trimesh.transformations.translation_matrix((0.05, 0.0, 0.03))),
              "sheet": trimesh.Trimesh([(0.065, -0.05, 0.015), (0.065, 0.15, 0.015), (0.065, 0.15, 0.045),
                                        (0.065, -0.05, 0.045)], [(0, 1, 2), (0, 2, 3)]),
              "counter": trimesh.creation.box((1.4, 0.2, 1.4), moved((10.0, 0.1, 0.0))),
              "hob": hob,
              "wall": trimesh.creation.box((0.5, 2.0, 2.0), moved((4.75, 1.0, 0.0))),
              "unit": trimesh.util.concatenate([
                  trimesh.creation.box((0.004, 0.3, 0.3), moved((5.0 - 0.0005, 1.0, 0.0))),
                  trimesh.creation.box((0.3, 0.2, 0.2), moved((5.0015 + 0.15, 1.0, 0.0)))]),
              "slabs": trimesh.Trimesh([(12.0, 0.0, -10.0), (32.0, 0.0, -10.0), (32.0, 0.0, 10.0), (12.0, 0.0, 10.0),
                                        (12.0, 3.0, -10.0), (32.0, 3.0, -10.0), (32.0, 3.0, 10.0), (12.0, 3.0, 10.0)],
                                       [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7)]),
              "lamp": trimesh.creation.box((0.2, 0.2, 0.2), moved((22.0, 1.5, 0.0)))}
    for sink, at in ((2, 40.0), (4, 44.0)):  # a box mounted on a window `sink` cm into it (its support says so)
        shapes[f"window_{sink}"] = trimesh.creation.box((0.2, 1.0, 1.0), moved((at, 1.0, 0.0)))
        shapes[f"box_{sink}"] = trimesh.creation.box((0.4, 0.4, 0.4), moved((at + 0.1 + 0.2 - sink / 100, 1.0, 0.0)))
    for name, shape in shapes.items():
        holder = UsdGeom.Xform.Define(stage, f"/p/Objects/{name}").GetPrim()
        holder.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("shell" if name == "slabs" else "mount")
        if name.startswith("box_"):
            holder.CreateAttribute("score:support", Sdf.ValueTypeNames.String).Set(f"wall:window_{name[4:]}")
        mesh = UsdGeom.Mesh.Define(stage, f"/p/Objects/{name}/geo")
        mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(shape.vertices, np.float32)))
        mesh.CreateFaceVertexCountsAttr([3] * len(shape.faces))
        mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(shape.faces, np.int32).reshape(-1)))
    laid = ready.Place(stage, "p")
    return {name: ready.penetration_faults(laid, name) for name in shapes}


def instanced_solid():
    """An adopted desk (#155) whose top, a cube 1.2 x 0.05 x 0.6, stands under an instanceable prim (as a SimReady
    model lays its shapes from its instances' payload) reads as that solid."""
    stage = Usd.Stage.CreateInMemory()
    cube = UsdGeom.Cube.Define(stage, "/Prototypes/top/geo")
    cube.CreateSizeAttr(1.0)
    cube.AddScaleOp().Set(Gf.Vec3f(1.2, 0.05, 0.6))
    UsdGeom.Xform.Define(stage, "/p/Objects/desk").AddTranslateOp().Set(Gf.Vec3d(0.0, 0.75, 0.0))
    shared = UsdGeom.Xform.Define(stage, "/p/Objects/desk/Geometry/top").GetPrim()
    shared.GetReferences().AddInternalReference("/Prototypes/top")
    shared.SetInstanceable(True)
    solid = ready.solid_of(stage.GetPrimAtPath("/p/Objects/desk"))
    assert solid is not None and np.allclose(solid.bounds, [[-0.6, 0.725, -0.3], [0.6, 0.775, 0.3]]), \
        None if solid is None else solid.bounds


def test_every_planted_physics_fault_is_told_by_name(tmp_path, monkeypatch):
    assert edge_door(tmp_path / "edge") == -1.0  # into its own room, never the backdrop's shaft
    assert climbed(tmp_path / "climbed", False) == []  # its foot, both levels and its top in one piece
    assert climbed(tmp_path / "blocked", True), "the slab over the second flight cut no level off"
    hull = hatched(tmp_path / "hatched")
    place_build.door(hull, "hatch")
    assert not joined_through(hull)  # a standing walker's head meets the hatch's top
    place_build.door(hull, "hatch", crouch=True)
    assert joined_through(hull)  # crouched through, over its sill
    for support, joined in (("wall:hatch", True), ("wall:hull_head", False)):  # a knob in the hatch's doorway
        stage, place = place_build.opened(hull)
        stage.RemovePrim(f"/{place}/Objects/knob")
        knob = box(stage, place, "knob", (0.1, 0.1, 0.06), (-0.05, 0.75, -0.03))
        knob.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set("mount")
        knob.CreateAttribute("score:support", Sdf.ValueTypeNames.String).Set(support)
        stage.GetRootLayer().Save()
        assert joined_through(hull) == joined, support  # on the leaf it swings open with it; on the wall it stays
    seen, roofless = "open to the outside", "no roof"
    for name, made, kind, told in (("closed", lambda folder: room(folder, False), "inside", None),
                                   ("cut", lambda folder: room(folder, True), "inside", seen),
                                   ("arcade", lambda folder: room(folder, True), "outside", None),
                                   ("shop", shop, "outside", seen),
                                   ("cluttered", lambda folder: shop(folder, crates=True), "outside", seen),
                                   ("hollow", lambda folder: shop(folder, role="fixed"), "outside", None),
                                   ("lattice", latticed, "outside", None),
                                   ("stairway", stairway, "outside", None),
                                   ("porch", lambda folder: room(folder, False, porch=2.0), "inside", None),
                                   ("joined", joined_room, "inside", None),
                                   ("hooded", lambda folder: room(folder, False, hood=0.6), "inside", None),
                                   ("hall", lambda folder: room(folder, False, length=48.0), "inside", None),
                                   ("hall_cut", lambda folder: room(folder, True, length=48.0), "inside", seen),
                                   ("roofless", lambda folder: room(folder, False, roof=False), "inside", roofless),
                                   ("yard", lambda folder: room(folder, False, roof=False), "outside", None),
                                   ("cockpit", cockpit, "inside", None),
                                   ("cockpit_cut", lambda folder: cockpit(folder, cut=True), "inside", seen),
                                   ("cockpit_roofless", lambda folder: cockpit(folder, roof=False), "inside",
                                    roofless)):
        folder = made(tmp_path / name)
        place_build.kind(folder, kind)
        stage, place = place_build.opened(folder)
        shell = ready.Place(stage, place)
        record = place_build.record_of(folder)
        gaps, seeing = ready.open_faults(shell, record["kind"] == "outside", record.get("joins"))
        assert (seeing > 0) == bool(told) and all(fault["fault"] == told for fault in gaps), (name, gaps)
    for cut in (False, True):
        own, hall = seated_rooms(tmp_path / f"seated_{cut}", cut)
        stage, place, lent = ready.seated_among(own, {"hall": hall})  # its own measures read its own objects alone
        seated, by_itself = ready.Place(stage, place, lent), ready.Place(*place_build.opened(own))
        assert "hall__wall_back" in lent and "hall__long_wall" in lent and "hall__far_post" not in lent, lent
        assert ready.sight(seated) == ready.sight(by_itself) and np.allclose(
            ready.grid_rectangle(seated), ready.grid_rectangle(by_itself)), (ready.sight(seated), ready.sight(by_itself))
        del seated, by_itself, stage
        alone, among = ready.check(own, settle=False), ready.check(own, settle=False, neighbours={"hall": hall})
        whole = ready.check(room(tmp_path / f"whole_{cut}", cut), settle=False)
        assert "door not in an opening" in alone["counts"] and alone["open"], alone
        assert among["counts"] == whole["counts"] and bool(among["open"]) == cut, (cut, among, whole)
    record = place_build.record_of(own)  # seated among the hall alone, a leaf joined to the street keeps its far side
    record["joins"] = {"door": {"inward": [0.0, 0.0, 1.0], "from": "the door leaf door", "to": "street"},  # the area's
                       "back": {"inward": [0.0, 0.0, 1.0], "from": "the door leaf back", "to": "hall"}}
    place_build.write_record(own, record)
    walked = []

    def walkways_asked(laid, joins=None):  # the joins the check walks by, the rest of its run left out
        walked.append(joins)
        raise StopIteration

    monkeypatch.setattr(ready, "walkway_faults", walkways_asked)
    try:
        ready.check(own, settle=False, neighbours={"hall": hall})
    except StopIteration:
        pass
    monkeypatch.undo()
    assert [sorted(joins or {}) for joins in walked] == [["door"]], walked
    stage, place = place_build.opened(hall)  # an opening door of the hall's 10 m past the room's grid, lent in
    box(stage, place, "far_door", (1.0, 2.0, 0.05), (10.0, 0.0, -19.8), "algorithm")
    stage.GetRootLayer().Save()
    place_build.door(hall, "far_door", opens=True)
    place_build.door(own, "door", opens=True)
    stage, place, lent = ready.seated_among(own, {"hall": hall})
    seated = ready.Place(stage, place, lent)
    standing = ready.doors_standing(seated)  # the far door stands as laid; the room's own door swings open
    assert "hall__far_door" in lent and np.allclose(standing["hall__far_door"].bounds,
                                                    seated.meshes["hall__far_door"].bounds), standing
    assert not np.allclose(standing["door"].bounds, seated.meshes["door"].bounds), standing["door"].bounds
    del seated, stage
    closed = ready.Place(*place_build.opened(tmp_path / "closed" / "place"))  # 50 looks cast 7 at a time
    origins = np.tile([0.3, 1.2, 0.4], (50, 1)) + np.linspace(0.0, 1.0, 50)[:, None] * [0.5, 0.0, 0.5]
    ways = np.array([[np.cos(turn), 0.3, np.sin(turn)] for turn in np.linspace(0.0, 6.0, 50)])
    whole_hits, whole_met = closed.hits(origins, ways), ready.met(closed, origins, ways, 40.0)
    widest, casting, built = [], ready.Caster.cast, []
    monkeypatch.setattr(ready, "CAST_AT_ONCE", 7)
    monkeypatch.setattr(ready.Caster, "cast", lambda caster, origins, *rest, **given: (
        widest.append(len(origins)), built.append(caster), casting(caster, origins, *rest, **given))[2])
    batched_hits, batched_met = closed.hits(origins, ways), ready.met(closed, origins, ways, 40.0)
    monkeypatch.undo()
    assert max(widest) <= 7 and np.array_equal(batched_met, whole_met) and whole_met.all() \
        and len({id(caster) for caster in built}) < len(built), (widest, batched_met)  # met's batches: one
    # structure a part
    first_hits = []  # the first-hit looks (rooms, walled, own_spots) hold one hit a ray, a batch at a time
    monkeypatch.setattr(ready, "CAST_AT_ONCE", 7)
    monkeypatch.setattr(ready.Caster, "cast", lambda caster, origins, *rest, **given: (lambda found: (
        first_hits.append((len(origins), len(found[1]), len(np.unique(found[1])))), found)[1])(
        casting(caster, origins, *rest, **given)))
    owners, along = closed.nearest(origins, ways, length=40.0)
    walled, _ = ready.walled(closed, origins), ready.rooms(closed, origins)
    monkeypatch.undo()
    nearest = np.full(len(origins), np.inf)
    np.minimum.at(nearest, whole_hits[1], whole_hits[3])
    assert first_hits and all(rays <= 7 and hits == distinct for rays, hits, distinct in first_hits) \
        and np.allclose(along, nearest) and (owners >= 0).all() and walled.all(), (first_hits, along, nearest, walled)
    assert all(np.allclose(np.sort(one, axis=0), np.sort(two, axis=0)) for one, two in zip(whole_hits, batched_hits)), \
        (whole_hits[1], batched_hits[1])
    made, making = [], ready.Caster.__init__  # one object's queries cast at its one kept structure, answering the same
    monkeypatch.setattr(ready.Caster, "__init__", lambda caster, triangles: (made.append(len(triangles)),
                                                                             making(caster, triangles))[1])
    wall = max(closed.names, key=lambda name: len(closed.meshes[name].faces))
    inside = [ready.inside_every_way(closed, origins, wall) for _ in range(3)]
    kept_hits = closed.hits(origins, ways, among=[wall])
    monkeypatch.undo()
    monkeypatch.setattr(closed, "caster_of", lambda number: None)  # cast a part at a time, its faces in the box
    parted_hits = closed.hits(origins, ways, among=[wall], length=1e9)
    monkeypatch.undo()
    pieces = ready.body_pieces(closed.meshes[wall])  # its pieces split once, kept with its mesh's caches
    assert ready.body_pieces(closed.meshes[wall]) is pieces and len(ready.bodies(closed.meshes[wall])) == len(pieces)
    assert len(made) == 1 and all(np.array_equal(one, inside[0]) for one in inside) \
        and np.array_equal(np.sort(kept_hits[3]), np.sort(parted_hits[3])), (made, len(kept_hits[3]))
    ball = trimesh.creation.icosphere(subdivisions=4)  # 5,120 faces: a large cast's ray structure freed at once
    monkeypatch.setattr(ready, "COLLECTED", 5_000)
    gc.collect()
    gc.disable()
    try:
        ready.cast(ball.triangles, np.zeros((4, 3)), np.eye(3)[[0, 1, 2, 0]])
        left = [kept for kept in gc.get_objects() if isinstance(kept, trimesh.Trimesh) and kept is not ball
                and len(kept.faces) == 5_120]
    finally:
        gc.enable()
        monkeypatch.undo()
    assert not left, left
    tilt = 4e-6  # a face lying along the look (embree meets it, its plane and the look meet nowhere), a wall past it
    lying = np.array([[[0.0, 0.5 - tilt, -1.0], [2.0, 0.5 + tilt, -1.0], [1.0, 0.5, 1.0]]])
    walled = np.concatenate([lying, trimesh.creation.box((0.2, 3.0, 4.0)).apply_translation((3.0, 1.5, 0.0)).triangles])
    looks = np.array([[0.0, 0.5, 0.0], [0.0, 0.5, 0.0]]), np.array([[1.0, 0.0, 0.0], [-1.0, 0.0, 0.0]])
    first, every = ready.cast(walled, *looks, multiple_hits=False), ready.cast(walled, *looks)
    assert first[1].tolist() == [0] and np.allclose(first[0], [[2.9, 0.5, 0.0]]) and sorted(every[1].tolist()) == [0, 0], \
        (first, every)
    monkeypatch.setattr(ready, "COLLECTED", len(walled))  # its exact re-cast's Trimesh (and face tree) freed at once
    gc.collect()
    gc.disable()
    try:
        ready.cast(walled, *looks)
        left = [kept for kept in gc.get_objects() if isinstance(kept, trimesh.Trimesh) and len(kept.faces) == len(walled)]
    finally:
        gc.enable()
        monkeypatch.undo()
    assert not left, left
    built, building = [], trimesh.Trimesh  # the same looks cast 5 faces at a time: what all at once meets, nearest first
    monkeypatch.setattr(ready, "FACES_AT_ONCE", 5)
    monkeypatch.setattr(ready.trimesh, "Trimesh", lambda *given, **named: (
        built.append(len(given[1]) if len(given) > 1 else 0), building(*given, **named))[1])
    parted_first, parted_every = ready.cast(walled, *looks, multiple_hits=False), ready.cast(walled, *looks)
    monkeypatch.undo()
    assert max(built) <= 5 and np.allclose(parted_first[0], first[0]) and parted_first[1].tolist() == [0] \
        and np.allclose(np.sort(parted_every[0], axis=0), np.sort(every[0], axis=0)) \
        and sorted(zip(parted_every[1].tolist(), parted_every[2].tolist())) == sorted(zip(every[1].tolist(),
                                                                                         every[2].tolist())), \
        (built, parted_first, parted_every)
    folder = planted(tmp_path)
    coarse = trimesh.creation.box(extents=(2.0, 2.0, 2.0))  # a face's middle half a metre off, a corner 0.6 off its own
    corner = np.array([1.0, 1.0, 1.0]) + 0.6 / np.sqrt(3.0)
    assert abs(ready.nearest_to_surface(coarse, np.array([[0.0, 1.5, 0.0], corner])) - 0.5) < 1e-6
    dense, weighed = trimesh.creation.icosphere(subdivisions=5), []  # 20,480 faces, every point 0.5 m off it
    off = trimesh.creation.icosphere(subdivisions=2).vertices * 1.5
    held_pairs, held_point = trimesh.triangles.closest_point, trimesh.proximity.closest_point
    for module, name in ((trimesh.triangles, "closest_point"), (trimesh.proximity, "_corresponding")):
        monkeypatch.setattr(module, name,
                            lambda triangles, points: weighed.append(len(points)) or held_pairs(triangles, points))
    assert abs(ready.nearest_to_surface(dense, off, pairs=2000) - 0.5) < 2e-3 and 0 < max(weighed) <= 2000, weighed
    exact = trimesh.proximity.closest_point(dense, off)[1]  # each point's own distance (a crossing's depth) weighed
    weighed.clear()  # as boundedly, and exactly trimesh's
    assert np.allclose(ready.surface_gaps(dense, off, pairs=2000), exact) and 0 < max(weighed) <= 2000, weighed
    for module, name in ((trimesh.triangles, "closest_point"), (trimesh.proximity, "_corresponding")):
        monkeypatch.setattr(module, name, held_pairs)
    ground = ready.solids(folder)
    assert "wall" in ground and "door" in ground and "sky" not in ground and ground["wall"].shape[1:] == (3, 3), \
        sorted(ground)
    cast_whole = ready.cast
    laid = ready.Place(*place_build.opened(folder))
    foot = ready.lowest_points(laid.meshes["rock0"]) + [0.0, ready.RAY_START, 0.0]
    reached, _ = laid.triangles_in(*ready.ray_box(foot, np.tile([0.0, -1.0, 0.0], (len(foot), 1))))
    every = sum(len(laid.meshes[name].faces) for name in laid.names)
    assert len(reached) < every / 20, (len(reached), every)
    gc.collect()  # the Place alone holds the stage place_build.opened made: its prims stay readable
    assert all(prim.IsValid() for prim in laid.prims.values()), "a Place's prims expired with its stage"
    whole = laid.hits(foot, np.tile([0.0, -1.0, 0.0], (len(foot), 1)))
    cast_sizes = []  # a query's faces a part at a time, its face boxes kept within CACHE_ROOM, the same hits
    monkeypatch.setattr(ready, "cast", lambda triangles, *given, **named: cast_sizes.append(len(triangles)) or
                        cast_whole(triangles, *given, **named))
    monkeypatch.setattr(ready, "FACES_AT_ONCE", 40)
    monkeypatch.setattr(ready, "CACHE_ROOM", 300 * ready.BOX_BYTES)
    laid.forget()
    laid.face_boxes, laid.boxes_held = {}, 0
    held = []
    for number in range(len(laid.names)):
        laid.faces_meeting(number, np.full(3, -1e9), np.full(3, 1e9))
        held.append(sum(len(low) for low, _ in laid.face_boxes.values()) * ready.BOX_BYTES)
    parted = laid.hits(foot, np.tile([0.0, -1.0, 0.0], (len(foot), 1)))
    monkeypatch.undo()
    assert cast_sizes and max(cast_sizes) <= 40, cast_sizes
    assert max(held) <= 300 * ready.BOX_BYTES, max(held)
    nearest = [{}, {}]  # each ray's nearest surface and how far, as gaps_down reads them
    for kept, (_, rays, owners, along) in zip(nearest, (whole, parted)):
        for ray, owner, far in sorted(zip(rays, owners, along), key=lambda hit: -hit[2]):
            kept[int(ray)] = (int(owner), round(float(far), 6))
    assert nearest[0] == nearest[1], set(nearest[0].items()) ^ set(nearest[1].items())
    monitor = ready.on(folder, "monitor", "desk")
    panel = ready.on(folder, "panel", "wall:wall", height=1.2)
    stage, place = place_build.opened(folder)  # a deck of blocks (a structure) 0.4 m high before the wall
    box(stage, place, "dais", (1.0, 0.4, 0.6), (-3.0, 0.0, 0.15), "algorithm").CreateAttribute(
        "score:role", Sdf.ValueTypeNames.String).Set("structure")
    box(stage, place, "plaque", (0.3, 0.2, 0.05), (-2.65, 0.6, 0.5))
    stage.GetRootLayer().Save()
    plaque = ready.on(folder, "plaque", "wall:wall", height=1.0)
    stage, place = place_build.opened(folder)  # a stick whose middle stands past the desk's edge, a quarter over it
    box(stage, place, "stick", (0.4, 0.2, 0.1), (-1.95, 1.5, -2.8))
    console = box(stage, place, "console", (0.3, 0.3, 0.3), (6.0, 0.0, 6.0))
    console.GetAttribute("score:library").Set("model/pilot_console_1.airlock@1")  # an airlock's console, no door
    stage.GetRootLayer().Save()
    stick = ready.on(folder, "stick", "desk")
    assert abs(stick["at"][1] - (0.75 + 0.1)) < 0.02, stick
    assert ready.role_of(place_build.opened(folder)[0].GetPrimAtPath(f"/{place}/Objects/console")) == "prop"
    try:  # a door leaf is never mounted out of its door's checks (#242: the pad's base door relabelled mount)
        refused = ready.on(folder, "door", "wall:wall")
    except place_build.Refused as why:
        refused = str(why)
    assert "reads model/door as a door" in str(refused), refused
    stage, place = place_build.opened(folder)  # a role a step gives a library entry counts only where the library lets it
    for row in (("model/crate@1", "fixed", "prop"), ("model/crate@1", "structure", "prop"),
                ("model/crate@1", "mount", "mount"), ("model/crate@1", None, "prop"),
                ("model/door_unmarked_1.walkway@1", "mount", "door"),
                ("model/door_unmarked_1.walkway@1", "fixed", "door"),
                ("model/hatch_cover@1", None, "door"), ("model/rock_big@1", "structure", "fixed"),
                ("model/palm_tree_1.square@1", None, "fixed"),  # a tree stands rooted, never a loose prop
                ("model/plaza_lantern_poles_trellis.square@1", None, "fixed"),  # a pole is set in its paving
                ("model/balcony_glass_railing_trellis.square@1", None, "fixed"),  # a railing fixed to its deck
                ("model/waterfront_palm_trellis.pad@1", "structure", "fixed"),
                ("model/split_ac_outdoor_unit.street@1", "mount", "mount"),  # no door in outdoor
                ("model/door_knob_trellis.flat@1", "mount", "mount"),  # a door's fitting
                ("model/hatch_hinge_arm_trellis.capsule@1", "mount", "mount"),  # the hatch's own
                ("model/hatch_dog_latches_trellis.capsule@1", "mount", "mount"),  # fittings
                ("model/wall_socket.flat@1", "mount", "mount"),
                ("algorithm/blocks", "fixed", "fixed"),
                # a code-built model states its role in its own file (hardware/code.py)
                ("model/tower_stair.pad@1", "structure", "structure", ("file", "structure")),
                ("model/arm_end.pad@1", "mount", "door", ("file", "door")),
                ("model/crate@1", "structure", "prop", ("scene", "structure"))):
        address, given, judged, stated = (*row, None)[:4]
        kind = address.split("/")[0]
        piece = box(stage, place, "relabelled", (0.3, 0.3, 0.3), (9.0, 0.0, -9.0), kind)
        piece.GetAttribute("score:library").Set(address)
        if given:
            piece.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set(given)
        if stated and stated[0] == "file":  # its own file, referenced
            made = Sdf.Layer.CreateAnonymous(".usda")
            spec = Sdf.CreatePrimInLayer(made, "/piece")
            made.defaultPrim = "piece"
            Sdf.AttributeSpec(spec, ready.MADE_ROLE, Sdf.ValueTypeNames.String).default = stated[1]
            piece.GetReferences().AddReference(made.identifier)
        elif stated:  # the scene's own opinion: never the library's
            piece.CreateAttribute(ready.MADE_ROLE, Sdf.ValueTypeNames.String).Set(stated[1])
        refused = ready.role_refused("relabelled", kind, address, given, ready.stated_role(piece))
        assert ready.role_of(piece) == judged and (refused is None) == (given in (None, judged)), (address, refused)
        stage.RemovePrim(piece.GetPath())
    stage, place = place_build.opened(folder)  # a hatch modelled lying down, stood up by its turn
    lying = box(stage, place, "hatch_lying", (1.0, 0.05, 2.0), (8.0, 0.0, 8.0))
    UsdGeom.Xformable(lying).GetOrderedXformOps()[1].Set(Gf.Vec3f(-90.0, 0.0, 0.0))
    stage.GetRootLayer().Save()
    stage, place = place_build.opened(folder)
    _, axes, half = ready.frame_of(ready.Place(stage, place), "hatch_lying")
    assert abs(half[1] - 1.0) < 1e-3 and axes[1][1] > 0.99, (axes, half)  # 2 m tall, standing
    assert abs(plaque["at"][1] - (0.4 + 1.0 + 0.1)) < 0.03, plaque  # over the deck, not the ground under it
    assert abs(monitor["at"][1] - (0.75 + 0.175)) < 0.01, monitor  # its bottom on the desk's top
    stage, place = place_build.opened(folder)  # a cup resting 1e-7 m over its block's top, far off the rest
    block = box(stage, place, "block", (2.0, 1.0, 2.0), (30.0, 0.0, 30.0))
    cup = box(stage, place, "cup", (0.25, 0.25, 0.25), (30.9, 1.0 + 1e-7, 30.9))
    assert ready.support_faults(ready.Place(stage, place), "cup") == []  # never read floating over the ground under it
    stage.RemovePrim(block.GetPath())
    stage.RemovePrim(cup.GetPath())
    assert abs(panel["at"][2] - (0.1 + 0.025)) < 0.01 and abs(panel["at"][1] - 1.4) < 0.03, panel
    walk, metres = ready.route(folder, [(4.25, 0.0, 0.7), (4.25, 0.0, 2.6)])
    walk = np.asarray(walk)
    along = np.linspace(0.0, 1.0, 20)[:, None]
    sampled = np.concatenate([start + (end - start) * along for start, end in zip(walk[:-1], walk[1:])])
    clear_of_crate = (sampled[:, 0] < 4.0 - 0.3) | (sampled[:, 0] > 4.5 + 0.3) | (sampled[:, 2] < 1.0 - 0.3) \
        | (sampled[:, 2] > 1.5 + 0.3)
    assert clear_of_crate.all() and metres > 1.9, (walk.tolist(), metres)
    by_way, _ = ready.route(folder, [(4.25, 0.0, 0.7), (3.0, 0.0, 2.2), (4.25, 0.0, 2.6)])
    assert min(np.hypot(x - 3.0, z - 2.2) for x, _, z in by_way) < 0.35, by_way  # the spot it is sent through
    try:
        ready.route(folder, [(4.25, 0.0, 0.7), (4.25, 2.0, 2.6)])
        raise AssertionError("a spot with no floor under it was routed to")
    except place_build.Refused:
        pass
    terrain = trimesh.creation.box([3000.0, 1.0, 3000.0])
    terrain = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(terrain.vertices, terrain.faces, 50.0), process=False)
    near = ready.near_ground(terrain, np.array([-5.0, 0.0, -5.0]), np.array([5.0, 2.0, 5.0]))
    assert len(near.faces) < len(terrain.faces) / 100 and np.abs(near.bounds[:, [0, 2]]).max() < 5 + 20 + 50
    slab = ready.near_ground(trimesh.creation.box([3000.0, 1.0, 3000.0]), np.array([-5.0, 0.0, -5.0]),
                             np.array([5.0, 2.0, 5.0]))  # one face pair over the place, every corner 1.5 km off
    assert len(slab.faces) and slab.bounds[1][1] == 0.5, slab.bounds
    unbounded = []  # no measure weighs points against a surface by trimesh's closest_point (every pair at once)
    monkeypatch.setattr(trimesh.proximity, "closest_point", lambda *given, **named: unbounded.append(1) or
                        held_point(*given, **named))
    settling = ready.settle_faults  # the settle starts with the measures' caches let go
    at_settle = []
    monkeypatch.setattr(ready, "settle_faults", lambda laid, *given: at_settle.append(
        bool(laid.face_boxes) or any(mesh._cache.cache for mesh in laid.meshes.values() if mesh is not None))
        or settling(laid, *given))
    summary = ready.check(folder)
    monkeypatch.setattr(ready, "settle_faults", settling)
    assert at_settle == [False], f"the measures' caches held into the settle: {at_settle}"
    monkeypatch.setattr(trimesh.proximity, "closest_point", held_point)
    assert not unbounded, f"{len(unbounded)} searches held every point and face pair at once"
    found = json.loads(pathlib.Path(summary["file"]).read_text())["objects"]
    told = {name: {fault["fault"] for fault in faults} for name, faults in found.items()}
    print(json.dumps(summary))
    kept = ready.Place(*place_build.opened(folder))  # the measures' caches are let go past CACHE_ROOM, nothing told
    kept.faces_meeting(kept.number["wall"], np.full(3, -1e9), np.full(3, 1e9))
    kept.meshes["wall"].triangles_tree
    kept.forget()
    assert kept.face_boxes and kept.meshes["wall"]._cache.cache, "caches let go within CACHE_ROOM"
    monkeypatch.setattr(ready, "CACHE_ROOM", -2 ** 40)
    kept.forget()
    assert not kept.face_boxes and not any(mesh._cache.cache for mesh in kept.meshes.values() if mesh is not None), \
        "caches past CACHE_ROOM kept"
    monkeypatch.undo()
    for name in ("wall", "desk", "monitor", "panel", "crate_ok", "rock_sunk", "bulkhead", "person_ok", "walker",
                 "ground", "field", "sky", "rock_far_a", "rock_far_b", "far_shore",
                 *(f"rock{number}" for number in range(300))):
        assert name not in told, (name, found.get(name))
    assert "floating" in told["rock_float"] and "penetration" in told["crate_in_rock"], \
        (found.get("rock_float"), found.get("crate_in_rock"))
    assert "penetration" in told["rock_near_a"] and "penetration" in told["rock_near_b"], found.get("rock_near_a")
    assert {name for name, role in laid.roles.items() if role == "scenery"} == {"rock_far_a", "rock_far_b", "far_shore"}
    assert told["door"] == {"walkway"}, found["door"]
    stage, place = place_build.opened(folder)
    laid = ready.Place(stage, place)
    for joined, kept in (({"door": {"inward": [0.0, 0.0, 1.0], "from": "the door leaf door"}}, 1),  # its far side the
                         ({"door": {"inward": [0.0, 0.0, 1.0], "from": "the doorway door as laid"}}, 2),  # neighbour's
                         (None, 2)):
        sides = {name: spot for name, spot in ready.walkway_targets(laid, joined)[0].items() if name.startswith("door (")}
        assert len(sides) == kept and (kept == 2 or all(spot[2] > 0.0 for spot in sides.values())), (joined, sides)
    assert {fault["target"] for fault in found["door"]} == {"door (back)"}, found["door"]
    spot, way = ready.door_sides(laid, "door")["back"]  # two doorways joined as laid, no leaf of either: the one
    middle = spot - way * (ready.WALKWAY / 2 + 0.2)  # opening onto the walled-off side is told, the other reached
    gates = {name: {"middle": middle.tolist(), "inward": (way * sign).tolist(), "sill": float(spot[1]),
                    "from": f"the doorway {name} as laid"} for name, sign in (("gate_in", 1.0), ("gate_out", -1.0))}
    walkways, _ = ready.walkway_faults(laid, gates)
    assert {fault["target"] for fault in walkways if fault["target"].startswith("gate")} == {"gate_in (joined)"}, \
        walkways
    for seat, told_doors in (("blocker", set()), ("crate_ok", {"door (seat)", "door (back)"})):  # in reach; 4 m off
        place_build.door(folder, "door", seat=seat)  # it opens onto that seat, climbed into through it
        stage, place = place_build.opened(folder)  # held: a Place's prims expire with their stage
        walkways, _ = ready.walkway_faults(ready.Place(stage, place))
        targets = {fault["target"] for fault in walkways if fault["target"].startswith("door (")}
        assert targets == told_doors, (seat, walkways)
    place_build.door(folder, "door")
    assert "floating" in told["crate_float"], found["crate_float"]
    assert "footing" not in told and "floating" in told["slab_float"], (found.get("footing"), found.get("slab_float"))
    assert told["crate_tilted"] == {"tilted"}, found["crate_tilted"]
    stage, place = place_build.opened(folder)  # the same crate laid fixed (an inventory row's fixed piece) still stands
    marked = stage.GetPrimAtPath(f"/{place}/Objects/crate_tilted")  # level: the library reads it a prop (#244: the
    marked.CreateAttribute("score:fixed", Sdf.ValueTypeNames.Bool).Set(True)  # stove counter laid fixed, at an angle)
    fixed = ready.Place(stage, place)
    assert fixed.roles["crate_tilted"] == "fixed" \
        and [fault["fault"] for fault in ready.support_faults(fixed, "crate_tilted")] == ["tilted"]
    marked.RemoveProperty("score:fixed")
    ready.on(folder, "crate_tilted", "floor", upright=True)  # stood level on its base, then laid at rest
    assert ready.support_faults(ready.Place(*place_build.opened(folder)), "crate_tilted") == []
    assert "penetration" in told["crate_a"] and "penetration" in told["crate_b"], (found.get("crate_a"))
    seated = seated_key()  # a plate round the key in its cut-out passes, a stud 5 cm into the key is told, a sheet not
    assert seated["plate"] == [] and seated["key"] == [] and seated["sheet"] == [] \
        and [(fault["other"], fault["depth"]) for fault in seated["stud"]] == [("key", 0.05)], seated
    assert all(seated[name] == [] for name in ("counter", "wall", "unit", "slabs", "lamp", "tight_plate",
                                               "tight_key")), seated  # a plate whose cut-out's rim lies 3 mm
    # into its key (2099's capsule: its screen seated in its panel plate's cut-out), a flush unit,
    # a lamp in an open shell; a hob sunk 2 cm into a solid counter lies past PENETRATION (1 cm, #246)
    assert [(fault["other"], fault["depth"]) for fault in seated["hob"]] == [("counter", 0.02)], seated["hob"]
    # a box mounted 2 cm into its window passes from both sides (TOLERANCE, the mount's), 4 cm is told from both
    assert seated["window_2"] == [] and seated["box_2"] == [], (seated["window_2"], seated["box_2"])
    assert [fault["other"] for fault in seated["window_4"]] == ["box_4"] \
        and [fault["other"] for fault in seated["box_4"]] == ["window_4"], (seated["window_4"],
                                                                                 seated["box_4"])
    assert "door not in an opening" in told["hatch_free"], found.get("hatch_free")
    assert any(fault.get("end") == "end" for fault in found["tunnel"]) \
        and not any(fault.get("end") == "start" for fault in found["tunnel"]), found["tunnel"]
    assert any("unwalkable" in fault for fault in found["crawl"]), found["crawl"]
    assert told["decal"] == {"no collision geometry"}, found["decal"]
    assert "tips" in told["tipper"], found["tipper"]
    assert any(fault.get("gap", 0) > 0.15 for fault in found["door_small"] if fault["fault"] == "door does not fit"), \
        found["door_small"]
    assert "door does not fit" not in told.get("door_lattice", ()), found.get("door_lattice")
    assert any(fault.get("over", 0) > 0.15 for fault in found["door_big"] if fault["fault"] == "door does not fit"), \
        found["door_big"]
    assert {fault.get("foot") for fault in found["person_float"] if fault["fault"] == "person floating"} \
        == {"left", "right"}, found["person_float"]
    assert {fault.get("foot") for fault in found["walker_float"] if fault["fault"] == "person floating"} \
        == {"right"}, found["walker_float"]  # its planted foot, the left one stepping 10 cm up
    assert any(set(fault.get("missing", ())) == {"head", "right hand"} for fault in found["person_broken"]), \
        found["person_broken"]
    assert any(fault.get("torn", 0) > 0.5 for fault in found["person_torn"]), found["person_torn"]
    assert "door does not fit" not in told.get("hatch_round", ()), found["hatch_round"]
    assert "door does not fit" in told["hatch_squared"], found.get("hatch_squared")
    reach = ready.reach  # the check's memory stays bounded: a surface read a chunk at a time, its points the same
    small = trimesh.creation.icosphere(2)
    count = int(np.ceil(small.area * reach.SAMPLES_PER_M2))
    chunked = np.vstack([points for points, _ in reach.surface_chunks(small, chunk=999)])[:count]
    assert np.array_equal(chunked, trimesh.sample.sample_surface(small, count, seed=0)[0])
    monkeypatch.setattr(reach, "CHUNK", 200_000)
    plate = trimesh.Trimesh([[-40.0, 0.0, -40.0], [40.0, 0.0, -40.0], [40.0, 0.0, 40.0], [-40.0, 0.0, 40.0]],
                            [[0, 2, 1], [0, 3, 2]])  # 6,400 m², 6.6 million points: 160 MB held whole
    grid = reach.Grid((-2.0, -2.0, 2.0, 2.0))
    tracemalloc.start()
    spans = reach.spans(*reach.floor_points(grid, [plate], lambda middles: np.full(len(middles), np.nan)))
    clear = reach.clear_overhead(grid, [plate], *spans)
    held = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert held < 64 * 2 ** 20 and len(spans[0]) == grid.shape[0] * grid.shape[1] and clear.all(), \
        (held, len(spans[0]), grid.shape)
    monkeypatch.setattr(reach, "WIDE_FACE", 1_000.0)  # the plate's two 3,200 m² faces cut to the grid, read the same
    cut = reach.over_grid(plate, (-2.0, -2.0, 2.0, 2.0))
    cut_spans = reach.spans(*reach.floor_points(grid, [cut], lambda middles: np.full(len(middles), np.nan)))
    assert cut.area <= (4.0 + 2 * reach.CLIP_MARGIN) ** 2 + 1e-6 and all(map(np.array_equal, cut_spans, spans)) \
        and reach.clear_overhead(grid, [cut], *cut_spans).all(), (cut.area, len(cut_spans[0]))
    role, (_, _, east, north) = skyline(tmp_path / "skyline")  # a tower 1 km off never stretches the grid
    assert role == "scenery" and 15.0 <= east < 20.0 and north < 20.0, (role, east, north)  # the near frame does
    far = ready.Place(*place_build.opened(folder))  # a post 300 m off stretches the walkers' grid past the budget
    far.meshes["far_post"] = trimesh.creation.box([0.3, 2.0, 0.3]).apply_translation([300.0, 1.0, 300.0])
    far.roles["far_post"], far.names = "structure", [*far.names, "far_post"]
    monkeypatch.setattr(ready, "MEMORY", ready.in_use() + 2 ** 29)
    try:
        ready.walkers_floor(far)
        raise AssertionError("a walkers' grid past the memory budget was read")
    except place_build.Refused as why:
        assert "walkers' grid" in str(why) and "far_post" in str(why), str(why)
    largest = 1000 * ready.PLATE_BYTES + ready.settle_arena()  # the settle runs as many models as fit, or refuses
    monkeypatch.setattr(ready, "MEMORY", ready.in_use() + int(2.5 * largest))
    assert ready.settle_workers({"big": 1000, "small": 10, "tiny": 5}, 0) == 2
    monkeypatch.setattr(ready, "MEMORY", ready.in_use() + largest // 2)
    try:
        ready.settle_workers({"big": 1000, "small": 10}, 0)
        raise AssertionError("a settle model past the memory budget was run")
    except place_build.Refused as why:
        assert "big" in str(why), str(why)
    cgroups, scope = tmp_path / "cgroup", tmp_path / "fs" / "user.slice" / "run-1.scope"  # the budget is the run's cap
    scope.mkdir(parents=True)
    cgroups.write_text("0::/user.slice/run-1.scope\n")
    for cap, budget in ((str(30 * 2 ** 30), 28 * 2 ** 30), (str(4 * 2 ** 30), ready.MEMORY_FLOOR),
                        ("max", ready.MEMORY_FLOOR)):
        (scope / "memory.max").write_text(cap + "\n")
        assert ready.memory_budget(cgroups, tmp_path / "fs") == budget, (cap, ready.memory_budget(cgroups, tmp_path / "fs"))
    assert ready.memory_budget(tmp_path / "none", tmp_path / "fs") == ready.MEMORY_FLOOR
    adopted_settle_mass()
    adopted_settle_colliders()
    settle_statics_near_body()
    held_up_and_far_ground(monkeypatch)
    instanced_solid()
    if summary["settle"].startswith("not run"):
        print("skipped: the MuJoCo settle (" + summary["settle"] + ")")
        return
    assert "unstable" in told["tipper"] and "unstable" not in told.get("crate_ok", ()) \
        and "unstable" not in told.get("pad", ()), (found["tipper"], found.get("pad"))
