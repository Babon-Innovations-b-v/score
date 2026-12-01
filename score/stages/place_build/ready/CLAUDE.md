# score/stages/place_build/ready/

Physics ready (#128, owner 2026-11-16: "this is alll very much not physics ready env's"): the placing agent's check of
a place_build scene for the walkers (sim body) and pushed objects, and its `on` helper. The CLI is place_build's
(`check`, `on`); this module tells, it never moves anything but what `on` is asked to lay.

- **A library entry's role is the library's** (#242, `library_role`: its kind and its address's words, never the
  agent's name or mark); a step may lay it only as that or a prop, mount or door (`role_refused`), never fixed or
  structure the library does not read, and a door entry is always a door. A role that reads wrong is fixed at the source.
- **Reuse, no new physics**: resting.py's tolerances, weight and footprint; reach.py's Recast-style walker floor with
  the walkway's own erosion; MuJoCo (settle_mujoco.py, in the physics trial's own Python,
  score/stages/physics/inside/newton_env.sh) for the settle, free on this PC's CPU.
- **An adopted asset settles by its own MuJoCo physics** (#155): its mass and colliders read with its MuJoCo physics
  variant chosen (`mujoco_chosen`), each collider by its authored approximation (`collider_of`), never its drawn shape.
- **The walkers' floor and routes**: `solids` is what a walker stands on and runs into (every door as it stands for
  the walkers: shut, or swung open when marked `score:opens`, `swing_of`; no characters), the ground sim body and
  scene clips read for a place_build scene (INPUT). `route` / `route_on` walk only over the check's own walkers' floor,
  so a walk path never leaves the floor the check judged.
- **A joined leaf's far side is the area's** (2099 #161): a door leaf a join was recorded from (place.json `joins`)
  leads into its neighbour, so its far side is left to area/'s joins check, never failed alone; seated among its
  neighbours both sides are judged.
- **The ground is read near the place** (`near_ground`, GROUND_REACH), so a terrain to the horizon fits the check.
- **A query reaches only what lies near it** (`Place.triangles_in`, `ray_box`): never one ray structure of the whole
  scene; only props are free bodies in the settle, each held against only the faces within NEAR of its hull
  (`near_hull`), never every face its box meets (2099's square: a palm's box met two flags' 959,000 faces, a 15 GB
  model; its hull 25,569). A sky dome laid as an object (`score:kind` light) is no solid.
- **Every ray goes through `cast`**: embree drops a ray whose first face lies along it, so `cast` casts again with
  trimesh's exact ray_triangle past its last kept hit; ray_triangle alone is the fallback, never the pass (too slow).
- **Far scenery is no physics prop**: a solid wholly past GROUND_REACH of every walker's reach (the place's plan's
  floor and its people; with no plan, everything a walker meets, so then only a ground or fixed piece) is `scenery`
  (`out_of_reach`), left out of every measure, read from where it lies, never from a mark the agent sets: a skyline
  tower a kilometre off never stretches the walkers' grid.
- **A closed inside** (owner 2026-11-19: a concept's cut is the camera's, never the building's): `open_faults` looks
  from the walkers' floor (doors as laid for them, `look_floor`) and tells a look that meets nothing within SEES (or
  the place's diagonal, `sight`) as `open to the outside`. The fix is a wall built and, for a cut-away, a camera cut
  (place.json `cut`), never a wider tolerance. An outside place (place.json `kind` outside) is judged only in its
  structures' rooms (`rooms`); an inside place with less than ROOFED of its floor roofed is told `no roof`, never
  passed with nothing judged. A seat-in cabin (a door marked `score:seat`, no standing room inside: 2099's capsule) is
  looked at from its seated walker's eyes too (`seat_eyes`, SEATED_EYE over the floor under the seat).
- **A seated place is checked among its neighbours** (`check <folder> --among <place>=<folder>`, `seated_among`): its
  backdrop left out, the neighbours' objects within sight (`within_sight`) but their props, people and backdrop laid
  in, seated, never judged here. Only the place's own objects are told, its looks only from its own floor under its own
  roof (`own_spots`). A door set in a neighbour's wall is judged in that wall. Its own measures (its sight, its walkers' grid: `walked`) read
  its own objects alone (`Place.lent`), never a lent neighbour's, so lending in never stretches its looks or its grid.
- **Memory is bounded** (a check once took 33 GB and froze the owner's PC): surfaces read CHUNK at a time, the
  walkers' floor and the settle refused past MEMORY (`within_memory`, naming what stretches it), nearest-surface
  measures at most PAIRS point and face pairs at once (`nearest_to_surface`, `surface_gaps`; never trimesh's
  closest_point over a whole set), rays CAST_AT_ONCE a batch against the faces its box meets, ray structures over
  COLLECTED faces freed at once, first-hit looks through `Place.nearest`; the measures' caches let go and the freed
  heap handed back (`forget`, `trimmed`) through the people and wholly before the settle, so `in_use` reads what is held.
  A crowd's copy holds only its prototype and its move (`people.Copy`): its skin is moved when read and its shape
  judged once a prototype, never 1,752 skins and caches held (2099's square, 10 GB). A query of many ray batches casts
  them all at each part's one structure (`Place.casters`), and one object's queries at its one kept Caster
  (`caster_of`, within CACHE_ROOM); a face kilometres wide is cut to the walkers' grid before its points are drawn
  (reach.clipped). The check prints one progress line a stage to stderr (`told`). A new phase that grows with the
  scene gets its estimate there; never loosen a measure to fit.
- **A batch keeps its solids** (`Kept`, 2099's street 2026-11-30: a `place` step spent 7-11 s making every object's
  solid again): while place_build.HELD holds the stage, each Place takes every object's role and mesh from the one
  Kept, which lets an object go on USD's ObjectsChanged notice for anything under it (added, moved, re-laid, removed,
  its file reloaded) and every object on an ancestor's transform, visibility or purpose; the batch lets it go at its
  end. A step's result is the same as from solids made anew; never key a kept solid on anything but that notice.
  Only each object's role and box are kept whole; its meshes at most KEPT_ROOM, the least lately read let go and made
  again from the stage when a step reads it (`Meshes`: the street's 355 models kept whole took the build past 20 GB,
  2026-11-30). A Place's own reads go through its boxes; never read every mesh of a kept Place in one step.
- **Standing at a wrong angle** (`tilted`, owner 2026-11-26: objects "stand at wrong angles in every place"): a prop's
  base (`base_of`) turned past TILT off level; an object with no flat base is not judged. The fix is `on ... --upright`,
  never a wider TILT.
- **The game's player sets the walkers' limits** (#246): the walkers' floor climbs PLAYER_STEP (0.32 m, 2099's
  Walker.cs StepHeight) and needs PLAYER_HEIGHT (its capsule); a surface may lie PENETRATION (1 cm) inside another,
  a mount into its own wall TOLERANCE; a library prop laid fixed still stands level (`stands_level`).
- **A planted fault per measure** is in the test fixture; a new measure gets its fault there, seen caught.
- Test: `test_every_planted_physics_fault_is_told_by_name.py` (its MuJoCo part prints skipped in a sandbox home with
  no newton_env; link `$PROPS_HOME/envs/newton_env` to run it whole).
