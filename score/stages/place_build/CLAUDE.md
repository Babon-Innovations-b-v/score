# score/stages/place_build/

The placing agent's tool (#128, owner 2026-11-16): a place laid by hand from score_lib entries, step by step, until
its render reads as its locked concept (same room, layout, main objects, mood). The agent (a vision model) drives it
one command at a time and reads `compare.png` and the measures to choose the next correction; nothing here judges.

- **A place is done only through the full route** (2099 ADR-0008, owner 2026-11-26: "u fill them with quick made
  garbage and throw out the entire openusd scene, concept, the full score framework"). Before laying, read the concept
  into a full scene inventory, down to the small things. Then per row: a library entry on a strict fit, else a
  TRELLIS.2 model from its close-up (`make`); a library surface on every finish, never one flat paint. Then lay by the
  plan and run the checks. A place short of that is reported as not done, with what it lacks, and is never pinned.
  The kits below (`cockpit_kit`, `launch_kit`) are not a place's content: a row they cover is remade by the route.
  No stand-ins in a taken-in version. Where a place's people stand, face and walk is part of the scene, not the game's.
- **A concept's cut is the camera's, never the building's** (owner and the 2099 session, 2026-11-19). Every inside
  place is built closed: walls, roof, floor, and a door shut in each doorway (glass and windows in their openings).
  A concept drawn as a cut-away or section (a front wall missing, a roof lifted off) is a camera's look: build the
  wall, then list it with `cut <folder> <object>` (place.json `cut`), and the preview and the film leave it out of
  the camera's rays alone (blender_views.camera_cut; it still shades), the film's camera path passes it. The walkers,
  the physics check and every game engine (the scene package) get the building whole. The check (ready/) fails an
  inside that sees the sky or the outside through a gap no door, window or glass closes. A cut object is found at render by its prim's path (Blender 5's
  reader names a single-mesh Xform for its mesh), and `remove` drops it from the cut. An outside place is marked
  `kind <folder> outside` (place.json `kind`): the check then judges only its structures' rooms.
- **Everything laid comes from the library.** A withdrawn entry is refused (the owner retired every old model,
  kit, character and surface on 2026-10-21), and the finish check fails one already laid. A withdrawn entry that
  names its replacement (`replaced_by`, #155) is laid as the end of that chain (`resolved_address`), refused only when
  that end is withdrawn too. The replacement of a model or kit piece is laid in the old one's footprint
  (`in_footprint`): turned by quarters so its front is where the old front was (both records' `usd.front`) or its long
  side along the old one's, centred on it and on its floor, moved the least that clears every other object but the
  ground and what rested on the old one (set back on it after; a mount, `wall:<it>`, mounted again on its face at its
  height), refused naming what it would cut when no spot within a metre is clear. The old one is measured by its
  USD files alone; when they are out of reach the replacement is laid at the asked pose, its answer saying so. A model's record's `usd` root is the file laid (an adopted set's root, never a payload
  beside it), and its layers are only `<root>_<layer>` files in the root's own folder; its `usd.meters_per_unit`
  is laid as its own unit scale op (`xformOp:scale:units`, after the agent's scale), its `usd.up_axis` against the
  scene's (y) as its own turn after that (`xformOp:rotateX:upAxis`, `uprighted`: a Z-up SimReady model stands up, so
  the agent's turn, rest and support work on the upright asset), and a mass is weighed only by the agent's scale
  (`units_of`), never the unit conversion. A SimReady model's shapes and materials stand under instanceable prims:
  every read of what an object draws, wears or weighs walks with `Usd.TraverseInstanceProxies()` (a plain PrimRange
  stops at the instance), and nothing writes onto an instance proxy (its asset's own values stay). `put` lays only an entry
  with a USD file (kit pieces, models, the
  sky domes), copied whole under the place's `assets/`; `surface` binds a library surface over everything inside the
  object (a variant's own material, or a recipe in a palette colour), so a model's baked colour never shows; `light`
  lays the library's lamp. No geometry, colour or light is made here outside a library entry.
- **The scene is a plain USD** (y up, metres, `/<place>/Objects|Looks|Lights`) that tools/usd (snap.py, resting.py)
  and sim body read as they read a place: keep that layout, never a Blender file.
- **Render through the card queue only** (`render.py`: usd_views.py, Cycles review samples, a memory-capped scope,
  more than 12 GB free), from render/still.usda: the scene without its walkers' layer (render.still_stage; the films
  draw the people); a long one is started with tools/cloud/detached.py, never waited on in the foreground. The
  X/GL libraries a box's Blender lacks come from `bash tools/blender/setup.sh` (into `blender-mcp/libs`, the default;
  `SCORE_BLENDER_LIBS` overrides it), and an exit 127 names that fix.
- **`start --split` runs SAM 3 free on this PC's card** (score/review/concept_objects.py under SCORE_CLOUD=local and
  SCORE_FREE_ONLY=1, tools/cloud/backends/local.py's segment claim); never a rented card. `--nouns` names what SAM 3 is
  asked; `split <folder> --nouns` asks a laid place's concept for more, appended to objects.json (earlier numbers kept).
- **Every shown part wears a library finish** (finished/, its own overlay): `surface` is refused over the whole of a
  model whose own paint has parts, `refinish` lays it per part from the palette, `put` does so for a model in a paint
  no library surface made, and the check (`check`, ready.json's `finishes`) tells every object that does not.
- **A made shape that reads wrong is remade** (shapes/, its own overlay): a pipe whose section swells along its run
  (a sausage) or a hard made thing with too few flat faces (a lump) is told in ready.json's `shapes`, never kept.
- **Parts.** A kit piece's or model's colour regions are GeomSubsets; `surface --part` binds a surface on one, and the
  object's whole look then goes on every shape and every other part, so no baked colour shows anywhere.
- **glTF-only entries** (our picture-made models and takes) are converted once at `put` (gltf.py): a part a material,
  each wearing its own bake and paint (base colour, metal-roughness and normal maps), a take's `-final` model first;
  converted again when its glTF or the converter's own code changed (a fix to the converter reaches every place);
  `surface` puts a library surface over a part or the whole when a bake is wrong. Its role is its take-in record's
  (tags `role` with its reason `role_why`: the pad's rocket, held down by its launch clamps, fixed), stated on the
  converted USD (`entry_role`) and read by ready as the library's; never a role set in the scene.
- **Characters** are laid as their own SkelRoot (never an Xform over it), dressed in one body group (WORN) and held
  still in a clip with tools/characters/cast.py's own steps.
- **A held prop** (`hold`, #152): a character entry's `pose.json` (tools/props/smoke_beat/hold/) sets a laid,
  held-still character's joints and marks its Held pose `score:pose`; `--prop` lays that object at the pose's hold
  frame of the posed joint (the cigarette in the hand). An `effect` entry (the cigarette's wisp) is `put` under
  Effects, role effect, its record's `usd` root laid, never the clip it plays.
- **The dome shell** (dome_shell.py, `dome`) is code-made: its shell, ribs and deck are parts for their surfaces;
  `ground` lays the same flat disc alone as the place's ground.
  In a batch, a dome's `base` [high, wide] deepens its plinth ring, `oculus` crowns it with a ring where the meridians end, `strips`
  hangs thin lamp bands inside the glass at those heights (part `strip`, for a glowing palette variant).
- **A real ground** (relief.py, `terrain`): a terrain entry is a heightfield model read from a public-domain DTM
  (HiRISE's of Mars, LROC NAC's of the Moon: range requests, never the whole file), its own posts near the centre and
  wider out to the horizon, bent with the planet (the label's radius); its heights also as a picture a game samples
  (`height_picture_file`, 16 bits in red and green); `terrain --pad x,z,r` levels a building's site to the laid height and eases it into the ground.
- **A tinted image surface**: `surface --colour` over an image surface multiplies its colour map (the texture's
  scale; Blender's reader brings it in as a multiply), so a scanned ground takes Mars' tint and keeps its grain; the
  preview displaces a laid ground by its surface's height map when surface.json names `displacement_metres`.
- **The sky and its sun** (`sky`): a light entry's sky dome laid as the place's own `/<place>/Environment` (the
  renderer's ambient light and exposure) and a distant sun from an elevation and heading, the dome turned (`--turn`)
  so its picture's glow stands where the sun is; never a far sphere lamp.
- **The tunnel** (`tube`): the dome shell algorithm's ribbed glass tube between two domes (parts shell, ribs, deck);
  an end wall's rim is drawn in to the tube's circle, never stepped. A tube's file is cached under the place's
  `assets/algorithm/` by its sizes: delete it there after changing dome_shell.py, or the old one is laid.
- **Placing by relation** (relation/, its own overlay; #248): the batch step `place` lays a piece on, in, against,
  hung from, along, in a doorway of or on the floor at its target (a laid object, a recorded doorway, a plan row),
  its pose worked out and refused when it cannot be met; `on` is a batch step too. A `put` with a hand `at` is for
  what has no target (the first structure, the ground) and is marked `score:relation` `put`.
- **A glass door or window made with open panes** (`glaze`, batch only; TRELLIS.2 makes no clear glass): one pane
  across the object's middle as its child `glazing` (a blocks box), part `glass` for a library glass surface; it
  moves with a door and closes its panes for the closed-inside check.
- **Standing on things**: `put --rest` lays a piece's lowest point at the given height (a floor, a table top);
  `--on-ground` reads that height over the laid ground there (a rock on a terrain's relief).
- **Doors are marked, never guessed** (`door`, #148): `--opens` the walkers open it, `--slide` it slides aside along
  its face (score:move; a sliding balcony door, a lock's plug door) instead of swinging, `--lock <chamber> --side
  inner|outer` it is a pressure door of an airlock chamber, any laid object closing the chamber's air (a blocks-built
  airlock's shell too: its walls are no dome shell, so no chamber is found without the marks). A pressure door opens
  to its high-pressure side (scene_package.locks_of: the outer one into the chamber, the inner one out of it to the
  base); ready.opening is the one answer to how a door opens, read alike by the walkers' floor, walker_route's door
  times, the film and the scene package's `door` block.
- **The plan** (plan_fit/, its own overlay): `plan` takes the place-plan in; `check` tells a room bigger than its
  plan, a plan item missing, stood in for by blocks or at the wrong scale, and a wall dressing left bare (ready.json
  `plan`); `dress` lays a library piece along a plan wall or over the floor. The render previews at 1920 wide with the
  plan's views when none is asked; `compare` gives the concept's and the render's lightness (mean L*), since a place
  lit far brighter than its concept reads its dark palette as white.
- **Named views** (`view`, `render --views a,b`): inside and low views beside the concept's, their look only. A
  named view sees the building closed; `view --cut` makes it see through place.json `cut` as the concept's does
  (render.views gives each view its own `cut`, blender_views.view_cut applies it per view).
- **Image surfaces** (`surface/ambientcg_*`, CC0 PBR sets taken in with their source in each entry's provenance and
  surface.json) tile at their own `tile_metres` in the preview, box-projected in the object's own frame
  (blender_views.py); a model's bake keeps its own texture coordinates.
- **The preview's Blender script is blender_views.py**, usd_views.py with a laid ground as the ground and see-through
  looks as thin glass, patched in there so the films' and physics' renders (which key usd_views.py) never move.
- **One palette a place** (owner, 2026-11-16: "if u take a bunch of random scans, everything will look very
  inconsistent"): `palette` takes in the place's scene surface library (its surface-library output: ProcFunc recipe
  variants in its palette tokens, the ones its props were baked from) with its wear and dirt; `surface ... palette/<v>`
  lays a variant (its recipe's score_lib entry, the spec on the look) and the preview draws it as its recipe
  (tools/props/library/recipes.py: edge wear, dirt, relief) on the mesh set upright, so shells, floors and repainted
  parts share the props' finishes. The recipes need pandas beside Blender (`$PROPS_HOME/blender-mcp/pf-site`).
- **Physics-ready structure**: `dome --opening around,radius,centre` cuts glass, ribs and plinth where a tube joins
  (a collar rib round it); `tube --cap w,h` closes its far end with a wall holding a doorway (an airlock's door sits
  in it; `--cap-door <door>` cuts that doorway to the laid door's own outline, so a round hatch gets a round one, its
  hinges and latch left on the jamb; lay the door first), `trims` end its skin on the domes' glass, and its skin is solid to WALL_HIGH over its deck (part `wall`).
- **A model's own layers** (`<file>_glow.usdc`, a monitor's screen) are laid with it as children, each a part a
  surface can take (`surface --part glow palette/screen_glow`).
- **`render --final`** renders at the films' samples at 1920x1080; the views take AgX's medium high contrast look.
- **The stair core** (stair_core.py, `stairs`, owner 2026-11-16: "real walkable stairs with landings"): a switchback
  stairwell of real size, every piece a closed solid of real thickness, its faces turned out (the walkers' floor reads
  a top by its normal), the ground slab laid in pieces, railings on every open edge. Every doorway is recorded in
  place.json `doorways` (`<name>_door<k>`). Its options (`--one-block`, `--curtain`, `--cut`, `--joined <k>`,
  `--street-door`) are stair_core's and `stairs`' docstrings; `--cut` lays the front as its own object listed in
  place.json `cut`, so the shaft stays closed and only the camera sees through it.
- **A neighbour's part of the concept** (`backdrop <folder> <name>`, place.json `backdrop`; 2099's prologue,
  2026-11-22: the flat carried its own square, crowd, stage and far blocks through the street's walls): an object or
  lamp of the concept's surroundings that another place of the area is (place/square). The place's own renders draw
  it; its package leaves it out once the area seats it, and the area's shells check reads it as none of the place's.
- **A block giving way** (`hollow <folder> <name> --region x0,y0,z0,x1,y1,z1`): a blocks object re-laid without what
  stands in each region (where the area seats a neighbour), with what stands wholly in a region and fittings left
  with no wall within FITTING_REACH; a door leaf never, nor a neighbouring block. A ground stays the ground.
- **Suite 1 before take-in** (suite/, its own overlay; #246): `suite <folder>` runs every check, always (plan, the
  physics check with the settle, doors, footprints, the player's floor, plan rows, area joins, library, USD) into
  suite.json; `take-in <folder>` takes a place into score_lib only with a passing suite of the scene as it is and
  its script.json.
- **Places of one area** (area/, its own overlay): `join` marks the doorway leading to a neighbour place, `area` seats
  the places at the plans' storey heights with their joined doors meeting and checks every join (seats.json).
- **A physical sky from where and when** (`sky-at`, #154; every library sky dome is withdrawn): an airless or dusty
  body's sky from a kept scene's sky (`--scene`) or a given site and time, written by the light stage's own
  `light/sky.py write` on overhead.py's answer, never a second sky model (`sky_at`'s docstring); each body wears its
  library face, one the library lacks laid named missing; a body with air data/physics/dust.json lacks is refused.
  The light stage's gate (`sky.faults`) holds it in the test.
- **`sky --background`** sets the sky the camera sees (a palette token's night blue where the entry's is black).
- **Blocks** (`blocks`, batch only; the street, owner 2026-11-16: "no paper-thin walls, bevels on edges"): a
  straight-sided structure is solid chamfered boxes from the shell algorithm (dome_shell.blocks_file), one object of
  parts: a road and kerbed pavements of slabs laid as ground, a building's walls with its window openings, reveals and
  a shop's room as a structure (`score:role`). A window, sign or air conditioner flush on a wall is `put` with
  `role` "mount" and `support` "wall:<building>", so the check (ready/) judges it against that wall.
- **Code-built pieces** (`kit`, batch only): cockpit_kit.py (laid as `algorithm/place_build`: the capsule's hull,
  nose (Apollo's) or headlight (Soyuz-like, 2099 #265), lip, sleeves, panels and their hardware, consoles, mounts, cables), cabin_shell.py (`algorithm/cabin_shell`:
  the cabin's flat-panelled wall, deck, ceiling and instrument plates, 2099 #246: a real Apollo/Soyuz-like cabin, no
  quilted padding), launch_kit.py (`algorithm/place_build`: the launch ring, railing, flood head, water, coast, door
  wall, switchback stair) and ground_field.py (`algorithm/ground_field`: a shaped outside ground by height and slope).
  Each module's docstring says what each piece is. A kit piece is not a place's content where an inventory row covers
  it (ADR-0008): that row is remade by the route, or the piece is made once and taken into score_lib as a model
  (`hardware code`, hardware/'s overlay) and laid with `put`/`place` like any library model, the role its file states.
  - Every part takes its look from `looks`; a part with none is refused, so no part is left in its placeholder grey.
  - Every piece is closed, nothing in it shares a face with another and no face is collapsed (a reader drops it and
    every later part's face numbers slip); a hole is cut only within THROUGH of its wall.
  - A piece's file is cached under `assets/algorithm/<algorithm>/` by its kind, sizes and the code of its maker and
    every place_build module it imports, so a changed kit writes its pieces again.
  - `kit --ground` lays a piece as the walked ground (a ground field, so `put --on-ground` stands things on it).
  - A cabin laid for play (owner 2026-11-24: "chair in middle, joystick with trottle in front"): the seat in the
    middle, the controls before it, the screens straight ahead at seated eye height, the panels on pods in an arc
    within seated reach, nothing the pilot needs behind him.
  - A door wall's doorway is recorded in place.json `doorways` (`<name>_door`, `of` the piece), so a neighbour place
    joins it there; `remove` takes a removed object's doorways and joins out of place.json.
  - A switchback's foot and levels are marked `score:ways`, which the check's walkway measure must join in one piece.
- **Pipe runs** (`pipe`, batch only; pipe_run.py, `algorithm/pipe_run`, 2099 ADR-0008): a place's long thin parts
  (pipes, cables, hoses, straps, rails, trays, railings, bunting) from the library, never a picture's model of a pipe;
  one section all along (never a sausage), every piece closed, each part its look from `looks` (refused when one has
  none). Its spec is pipe_run's docstring; its answer gives the run's `hang` spots, where a string's lanterns are
  `put`. `ends` [first, last] places it between two laid objects (#243): each end of its centreline on its object's
  surface, else refused; marked `score:relation` "between <first> <last>", so suite 1 reads it as placed by relation. Cached by spec and code under `assets/algorithm/pipe_run/`.
- **A night** (`night`, batch only): no sky picture; the night's physics (score/stages/light/night.py worked out for
  the place: the moonlit and city-lit air, the moon) passed in as the Environment's light, background and exposure
  and a moon light; its `sky` names what of the night is drawn, each a library surface (refused for another kind or
  a withdrawn one): `stars` (surface/stars_hyg8, surface/milky_way_eso), `cover` the share under cloud as the concept
  shows it (an overcast night, cover 1, shows no stars) and `moon_face` (surface/moon_face) only where the concept shows
  the Moon, carried into the package's `night` for the game's sky to draw; `haze` a body of haze (tools/usd/scene.py's haze body) the renderer fills, a box or, with
  `shape`, an ellipsoid or a cylinder (a steam plume's puffs round, never a box's stair-stepped edges); `shaft` a
  lamp's cone of lit air (scene.py's write_shafts under Haze/<name>: a floodlight's beam, never a box of haze, whose
  straight edge cut the pad's near water off from the rest).
- **`batch`** runs many steps in one process on one open stage: a full relayout in seconds, never one call a step.
  All or nothing (#242): a refused step stops it, named by its number, and the folder is left as it was (scene
  unsaved, top records restored, every file and folder it made removed).
- **One script a version** (script.py, `build <script.json> <out>`, #250; owner after the 11-30 playtest): a place
  version is its one script (place, concept, plan, steps as `batch` takes them), built from an empty folder: start
  from the concept, the plan taken in, every step in order as one batch, script.json copied in; a refused step stops
  the build by its number and removes the folder. A new version is made by editing the script and building it again
  from empty, never by fix rounds, chains of batches or hand steps on an old folder; take-in keeps script.json with
  the version. Paths in a script are read from its own folder; the same script builds the same scene. The kept script
  names the version's own concept.png and plan.json (the library entry keeps both), so a version builds from itself;
  `refine` writes each change it keeps into the script. A square's crowd is a step of it too (`crowd`, crowd.py's
  facing, packing and walkers' lanes, last, after its people are laid), and so is its rain (`rain`), and each join to a
  neighbour (`join`, area.join).
- **`review`** (review.py, review_views.py; owner 2026-11-16: "were missing a tool that allow for quick ways to review
  a scene"): a region (the scene, `--box x0,z0,x1,z1` or `--prefix`) as one contact sheet from one Blender call on the
  card at 8 samples denoised, the ground's displacement as bump (a review never ships): a plan cut 2.4 m over the floor
  with a 1 m grid and names, four corners, eye height from each door and the middle, a close-up per compartment
  (place.json `compartments`, else each dome shell structure), the concept in the corner, review.json listing the
  views; a physics check's faults (`check.json` {"faults": [{"object", "kind"}]}) boxed in red. A crowd of one entry
  (the stones) never frames the region. `viewer` writes the scene as one Draco GLB (viewer_glb.py, no card), its
  textures halved until it fits 15 MB, for the owner to orbit.
- **A square's crowd** (`crowd <folder> --toward <object>`, crowd.py; owner 2026-11-26: "people walking through walls
  and the stage"): where every person of a crowd stands, faces and walks is the scene's, never the game's. A spot or
  lane step is kept only where its body's column is clear and on the crowd's floor and it is not inside a solid
  (crowd.py's docstring); a laid person who is not clear is taken out; every person then stands by its feet as the
  check reads them (`stood`). The check reads a crowd copy by copy under the package's names (`<crowd>_<n>`). A game
  only draws them.
- **`make`** (maker/, its own overlay): a prop's model made with TRELLIS.2 on this PC's card from its picture (a take's
  close-up, a concept crop by its SAM 3 mask), set over the model it replaces, graded to the palette, CoACD hulls and
  mass, taken into score_lib as a draft entry that `put` lays like any made model.
- **`refine`** (refine/, its own overlay; #249): a bounded loop bringing one object (`--preset key` for the game's key
  models, `prop` for one round of the checks) or the place's most faulted objects (`--place --preset place`) closer to
  the concept; a round's change (a refinish, a remake at a new seed) is kept only when its score rises, every round in
  `<folder>/refine.json`, stopped at a round limit or a plateau, never a paid step.
- The camera `start` writes is a starting guess (`CAMERA`); the agent sets the concept's with `camera`.
- **The film** (film.py, `film`, `film-render`; owner 2026-11-16: "get me my demo"): a camera path that holds on the
  concept's view, glides down clear of everything and moves through the place's stops (named views with their aims,
  `x,z` at eye height over the floor walked by tools/usd/camera_paths.py's legs, or `x,y,z` in free air; `>x,y,z`
  aims one), against the physics check's own solids (ready.Place, its lights left out, each door as it stands for
  the walkers: one marked `score:opens` swung open). Its speed and look are eased,
  never jump; a frame carries the stage's time code, so walkers laid as time samples move with it. A glazed or closed
  place is filmed from free air outside its glass, never through a closed door.
- Test: `test_a_laid_scene_holds_its_library_entries_where_the_agent_put_them.py` (no Blender, no library fetch;
  blender_views.py is checked by a render of the fixture scene, never in the test).
- **The scene package** (scene_package.py, `package <folder> <out>`): the laid place for a game engine (2099's Unity,
  glTFast) in tools/props/library/package.py's one format (score.scene v1, checked by its own check, never forked);
  scene_package's docstring says how each object, look and map is written.
  - Every object converted from the laid USD (a door a walker swings laid as it rests, with its `door` block; any
    other moving object left out), laid at place.json `seat` when the area gave one; colliders from ready.json's roles.
  - A palette recipe is baked as the preview draws it (bake_looks.py, through the card queue), each map at most 4096
    and every side a multiple of BLOCK_TEXELS (an engine compresses it in 4 x 4 blocks), no bigger than the game
    decodes (HELD_TEXELS); a map under 512 refused (#146, #151). A picture-made model's parts are shaded as the bench
    draws its look (shade_of, #209; finish_of, #213).
  - Bakes run in Blender runs of a few maps of one object each (BATCH), SIDE_BY_SIDE on measured card shares, each
    finished map marked so `package` again resumes and rebakes only a changed object's maps; every step runs under
    its time (STEP_SECONDS), each named in <out>/bake/steps.log first.
  - scene.json's `environment` carries the sky picture, sun, exposure, the ground's baked albedo and the AgX grade as
    a lattice picture from Blender's own OpenColorIO (grade_lut.py), so the engine grades exactly.
  - **`package --draft`** (2099 #161) is a preview that never ships (scene.json `draft`, no bake); score-lib take-in
    --place refuses a folder carrying it.
  - **`package --pieces`** (pieces.py, 2099 #245): the piece list, score.scene version 2, no Blender and no bake. Its
    `rests` is how its copies rest by the place's check (pieces.RESTING), and a list with any is refused (owner
    2026-11-26: objects floating and standing at wrong angles in every place); 2099 fetches a pinned place only with
    `rests` [], so run `check` after the last lay and before the package.
  - **Characters go in it skinned** (skinned.py): every SkelRoot laid and every crowd copy a skinned glTF converted
    from the laid USD; its check skins the glTF at the played animation's first, middle and last keys against
    UsdSkel's own skin (within 1e-4 m) and fails the package otherwise. The people's correctives key negative
    weights: an engine must not clamp them. Prims under a SkelRoot must be typed (a Scope, an Xform): UsdSkel skips a
    skinned mesh under a typeless prim.
