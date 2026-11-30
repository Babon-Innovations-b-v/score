# score/stages/place_build/hardware/

Small hardware and boxes built in code as products (2099's prologue, 2026-11-28: TRELLIS.2 from a picture kept
failing on thin parts and small hardware, its new-seed remakes failing again; the owner on the locker: "its mainly just
the lock and the holes ... make them library parts"). A wall switch, socket, door knob, lever, pull handle, picture
nail, junction box, meter box, split or window air conditioner, intercom or kerb grate is built from one vocabulary of
parts (`__init__.py`: a bevelled plate, a turned piece, a bent bar, a screw head, a cable gland, louvres, bars, a fan
guard and blades, a key), at its row's size and its approved close-up's proportions, and taken into score_lib as a
draft `model/<row>.<place>` (never `_trellis`), tagged `maker: score_hardware`.

- `python -m score.stages.place_build.hardware build <kind> <entry> --size W,D,T --out <folder> --words W
  --material <class> [--option key=json ...] [--take-in]`: the GLB `<entry>-final.glb`, CoACD hulls
  `<entry>-hulls.glb` and `<entry>.json` (the maker's record shape: `physics.mass_kg`, a real-world mass a part by
  maker/sim.py's Claude ask, EUR 0), then `score-lib take-in --save` under the maker's take-in lock.
- **Laid as a made model is**: y up, front +z, stood on y = 0, centred on x and z (fit.size_matrix's frame), so it
  lays where the row's TRELLIS.2 model lay; `grate` lies with its top up.
- **Every part is a closed solid under its own name** (a GLB material a part), so the place lays each its own library
  surface with `surface --part` (the lay plan's finishes name them); the GLB's colours are stand-in tints for a
  preview only and never a finish. Sharp edges keep their own vertices (`edged`), so the glTF reader keeps them hard.
- **Kept only when it reads as its object**: render each build beside its close-up and judge it before take-in; a
  row whose shape is not one of the kinds has no route here.
- **A real cockpit's panel hardware and clutter** (`cockpit.py`, 2099 #246, the capsule's real-reference rebuild,
  2026-11-28; the owner on capsule@31: "mad ugly ... real cockpit, triple a feel"): `lit_key` (a square lit key, its
  word raised on the cap; its parts `housing`, `knob` the cap and `lamp_legend` its lit window, the names the 2099
  game presses and lights a button by), `rotary` (a chicken-head pointer in a grey cup, ticks and words round its arc),
  `toggle_well` (an Apollo lever toggle in its well, "— ON —" words, `wickets`, `collar`, a hinged `cover` striped or
  red), `talkback` (a flag window, grey over barber pole), `panel_plate` (an odd plan, castellated foot, Dzus
  fasteners, its number), `main_console` (the crescent MDC shell, rails, brow; its bays' frames in the record),
  `velcro`, `checklist`, `strap`, `loom`, sized from the Apollo Block II console and the Block I panel. A kind may
  return (parts, notes): `notes.moves` names each moving part (lever, key, knob, cover, flag) with its pivot, axis and
  degrees or slide, moved with the centring (`built`, `shifted`), so the game animates the named part; the record
  carries `notes` and `finishes` (each part's library surface and colour, `cockpit.FINISHES`). Lettering is raised
  stencil ink set in Jost (`data/fonts/jost`, SIL OFL; never text_decals.FONTS, whose looks key the finish route's
  asks); `decals <out> <entry>=<words> ... --take-in` draws the same face as one-ink score_lib decals (family decal).
- **A launch pad's and a street's structures** (`structures.py`, 2099's prologue, 2026-11-28: each failed TRELLIS.2
  twice): `hook_clamp` (a hold-down clamp: base, clevis lugs, pin, a flat hook curling to the front, its jaw),
  `vent_hood` (an arched hood on a curb, louvred end walls and crown strip, arch bands), `flush_lamp` (a deck lamp
  lying top up: housing, bezel, lamp, lens, screws), `access_arm` (a glazed crew arm along x, open at both ends: deck,
  posts and chords, X braces behind the panes, a curved roof on ribs), `display` (a screen in its case on a `pedestal`
  or a skirted base between `truss` uprights), and the capsule's `hex_bolt` (washer, hex head, stud end),
  `shock_strut` (a couch's strut: screwed foot, clevis, cylinder, piston, eye), `ecs_outlet` (an air outlet:
  screwed flange, collar, nozzle behind vanes, hose stub) and the pad's `box_beam` (a riveted box girder along x:
  flanges, webs and end plates, a stiffener about every metre, splice plates at its `sections`' joints, rivet rows); and (2026-11-29, the pad's TRELLIS.2 lattice read melted and
  its base door a dark blob in the game) `lattice_tower` (box corner columns, an I-section girt on every face with its
  top at each of `girts`, the heights the tower's levels are laid at, upright struts parting `panels`, straight X
  bracing back to back, gusset plates at crossings and brace ends, base plates, and a `doorways` panel a portal:
  the bottom bay's (no bottom girt, a header girt over its `head`, 2026-11-29: pad@29's bottom girt barred its base
  door) or, `[face, panel, sill]`, the bay over the girt at `sill` (its girt kept under the level's floor, a header
  over `head`, no strut between two portals of one bay; pad@31's strut, brace feet and gussets stood across its crew
  arm at 41.75 m, 2099 #161); built at the row's size, so a frame's
  outer box and the mounts on its faces hold) and `steel_door` (frame and stops, a stile-and-rail leaf round two
  recessed panels, a small wired-glass window in its bead, lever handles both sides, barrel hinges, a kick plate). And
  (2026-11-29, the flat's square stage's back edge broke in two makes) `stage` (a solid deck, two panel joints on its
  top, a flight of treads centred on its front, each tread its own band so no faces overlap). Each is drawn at its close-up's proportions and stretched to the row's
  box (`filled`).
- **A flat's furnishings** (`rooms.py`, 2099's prologue, 2026-11-29: each failed TRELLIS.2 twice, the can and the
  phone because their close-ups lean): `counter` (an enamel cabinet: set-back plinth, body, a door proud of its
  front, an overhanging worktop the hob is laid on), `folded_quilt` (puffed layers stacked, each layer's folded front
  edge a roll, the top quilted into puffed squares; one part `cloth` for the palette's quilted recipe), `oil_can` (a
  milk-churn tin turned up y, open mouth, lugs and a wire bail; built upright whatever its close-up's lean) and
  `phone` (a slab body, its `screen` part for a glowing finish, earpiece, side keys).
- **Code-built structure as library models** (`code.py`, 2099 ADR-0008 and suite 1: a kit, blocks or dome piece
  filling a plan row is kit-made content; the pad's tower frame, `model/tower_lattice_frame_portal.pad`, the
  precedent): `python -m score.stages.place_build.hardware code <rows.json> <work> [--take-in] [--jobs N]`, each row
  {source (cockpit_kit, launch_kit, cabin_shell, blocks, dome), piece, entry, sizes, role, words, material, title}.
  The piece is written once as its step writes it, **in its step's own frame** (never re-centred: a hull sector or a
  stair is `put` at the pose its kit step took, and `place` works by its box), as `<entry>.usda` (one mesh, a
  GeomSubset a part on placeholders, so `surface --part` dresses it as it dressed the kit piece; the listing's `usd`
  root, so `put` lays this file) beside `<entry>-final.glb`, CoACD hulls and the maker's record (`physics.mass_kg`
  by Claude's ask). Its file's default prim states `score:made_role` (the role the library reads, ready.stated_role:
  a stair or ring a structure, a hatch's leaf a door; the scene's own opinion never counts), `score:doorways` (a door
  wall's, recorded in place.json when laid) and `score:ways` (a switchback's foot and levels). Tagged `maker:
  score_code`, its `role` and `code_key` (the hash of source, piece, sizes and role): the same parameters given again
  are the library's entry (`kept`), never a second make, so its version stays; other sizes are another entry.
- Test: `test_a_built_product_fills_its_row_in_closed_named_parts.py` (no Blender, no library; CoACD on one row).
