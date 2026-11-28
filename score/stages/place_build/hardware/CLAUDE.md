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
  word raised on the cap), `rotary` (a chicken-head pointer in a grey cup, ticks and words round its arc),
  `toggle_well` (an Apollo lever toggle in its well, "— ON —" words, `wickets`, `collar`, a hinged `cover` striped or
  red), `talkback` (a flag window, grey over barber pole), `panel_plate` (an odd plan, castellated foot, Dzus
  fasteners, its number), `main_console` (the crescent MDC shell, rails, brow; its bays' frames in the record),
  `velcro`, `checklist`, `strap`, `loom`, sized from the Apollo Block II console and the Block I panel. A kind may
  return (parts, notes): `notes.moves` names each moving part (lever, key, knob, cover, flag) with its pivot, axis and
  degrees or slide, moved with the centring (`built`, `shifted`), so the game animates the named part; the record
  carries `notes` and `finishes` (each part's library surface and colour, `cockpit.FINISHES`). Lettering is raised
  stencil ink set in Jost (`data/fonts/jost`, SIL OFL; never text_decals.FONTS, whose looks key the finish route's
  asks); `decals <out> <entry>=<words> ... --take-in` draws the same face as one-ink score_lib decals (family decal).
- Test: `test_a_built_product_fills_its_row_in_closed_named_parts.py` (no Blender, no library; CoACD on one row).
