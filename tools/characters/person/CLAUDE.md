# tools/characters/person/

A generated person's route as one runner (#223; a28's run28.sh, render_27.py and body_frames.py brought into the
repo). Experimental, like `../generated/` whose steps it runs.

- **The record is the person.** Her measures, her sources and her garments' own values (cuts, collar depth, hood, the
  jeans' construction and thread, the puffer's front, its Newton bending, the hair's clearances, the render's samples)
  are one file, `data/people/records/<name>.json` (`record.py` documents it). Code reads them there; a value typed
  again in a module is a fault. `generated.person.PEOPLE` is the table of records; `sheet_bound`'s jeans and puffer
  constants are read off a's record until its steps take the garment from the route.
- **`route.py` runs the steps in order** (its docstring lists them): `python -m tools.characters.person.route <name>
  --sources <folder> [--home <folder>] [--cluster] [--only <step> | --from <step>] [--shots ...] [--twin <capture
  key>]`. A step is skipped when its outputs are there, newer than its inputs, under the same stamp
  (`<home>/stamps/<step>.json`), and fails when it leaves one unwritten. Each step logs to `<home>/logs/<step>.log`; the
  run ends `ROUTE DONE` or `ROUTE FAILED <step>: <why>`. Run it detached: it takes hours from the body.
- **The gates are a28's, no looser.** The sheets: nothing refused, no crossings, one piece, no holes but a garment's own
  (`own_holes` in its record); the walk: not blown, no crossings at any frame, every garment on, a hidden garment's
  hem (its `photo_fit.under`) a layer's room over its outer's (`hem_over_m`); a denim bind carries
  its whiskers mark, an open garment's its trims; the render writes every picture `render_input.expected` names. The drawn
  garments (#223 garm70): no drawn point inside the skin or the garment under it past `drawn_inside.CONTACT_M`,
  standing or at any walk frame (`inside_faults`, the `inside` step before the render: the render is refused otherwise). The
  measures run28 printed beside them (support, drops, hair overflow) were reports, not gates, and are not run here.
- **The renderer takes one plain file.** `render_input.py` is what `blender_render.py` is handed (`blender -b --python
  blender_render.py -- <render_input.json>`). No Blender module here or in `../generated/` reads `sys.argv` at import or
  patches another module; its arguments are read in its `main()`. The test fails a module that does.
- **Garments are carried, then cut.** Each garment model was placed and fitted on a library body (the record's
  `library_body`, placed by its `placed_by`); the `carry_<name>` steps carry it onto her own shod body by the two
  bodies' surfaces (`../generated/surface_carry.py`, garm70), and every step after reads the carried model, placed by
  the record's `identity` (`route.CARRIED`). The test fails a step after the carry that reads a garment as placed on the
  library body. Every step from the carry on reads a model in the pictured pose (each upper arm at
  `mannequin.POSE_DEG`); a model whose sleeves hang otherwise (c's roll-neck, the worn fit's model) says
  `sleeves_laid` in its record, and the carry lays its sleeves on those arms first (`surface_carry.sleeves_laid`).
  The carry mends the model before it moves it (`surface_carry.mended`): a slit that lets the eye through to the skin
  is closed and a wall pushed out through the one over it laid back (a piece wound inside out is left as it is). A
  model's fault the library body's pose hid is turned toward the eye by her own body (a's jeans' inner-hem slit, 13
  degrees, #223 hems): judge a carried garment from several turns, never the front alone.
- **Garments are fitted to the photo after the carry** (#223 fit, `surface_carry.fitted`): each garment with a
  `photo_fit` is brought to the girths, sleeve ends, hem and neck-band gap her labelled whole model shows (a garment the
  photo hides kept a layer's room inside the one over it, then laid a layer inside it point by point, its hood out
  over it, `surface_carry.layered_in`; of its own measures only its neck band's gap and, when its record's `photo_fit`
  labels its `trunk` because the photo shows its hem past the one over it, that hem, never the hidden trunk's widths,
  `surface_carry.photo_targets`: c's roll-neck kept its picture's hem at 0.90 m against the photo's 0.83 and her skin
  showed over her trousers at the front, 12-17); only a point outside her skin has its way off it scaled
  (along the ways out and with the arms' share smoothed over the garment: read at each point's own closest
  place they jump, and turned b's jacket's collar and c's coat's side under her arm over), a point inside keeps its
  place (a TRELLIS.2 model's inner wall lies inside the skin: lifted out it squashed the walls through each other,
  2,500 to 5,300 faces turned over and the sheets in pieces), and the `fit` step's gate
  (`fit_faults`: girths within 3 cm, sleeve ends and hems 2 cm, neck gaps 1 cm, each layer 2.5 cm round the one under
  it, no more faces turned over by the fit than by the carry) stops the route before the cuts. The drawn garment is
  kept out of the skin by the bind and gated by the `inside` step.
- **With `--cluster` nothing that computes runs on this PC** (owner, garm74: "why u using my card"): every such step is a
  `people_cloud.py` spec, waiting for its pod however long; only the Newton job's settings, the fabrics' and tops'
  copies and the gates' reads run here. A pod is sent everything it reads: its module's imports and module-level paths
  (`route.CODE`: tools/props, data/people and data/library were garm74 to 76's misses), every path its arguments name,
  and derived folders such as a head's `../hair` (body.py's `groom_of`). The test follows each pod step's imports and
  fails one that misses a folder. Without `--cluster`, card work goes through the card queue, one Blender at a time
  (`../CLAUDE.md`).
- **A garment's own paint is toned, then drawn with its relief** (#223 12-17). A garment whose record names its photo
  `paint_mask` gets a `paint_<name>` step (run here, seconds): its drawn model's paint (the one the bind lays: c's wound
  scarf's) toned onto the photo's pixels of it (`worn.model_paint_toned`) into `paint/<name>_paint.png`; the render
  draws it through the model's UVs, and a fabric naming `paint_bump` turns its light and dark into relief over the
  weave's (`top_material`, blender_worn.PAINT_BUMP_M). Without it c's scarf drew as the plain knit tile: two flat
  cream bands, L 81 to 85 against the photo's 67 to 92.
- **The twin.** `--twin <capture key>` draws the stills in the photo twin's studio (`../whole/render.py`'s `studio`,
  `twin_framed`, `twin_exposed`), into `renders_twin/`; without it the park, into `renders/`.
- **The body step needs the person's own body** (`own_body.py`'s output, body.py's `<own.npz>` since a28): a record
  without an `own_body` source refuses the step and says so.
- **The peel** (BREATH, #254): `peel.py` makes the inner layers' inputs off her walk and her own SOMA body (her SOMA
  body on the walk's joints, MOTOR's job with the walk carried forward off its treadmill), `peel_motor.py` runs MOTOR
  and its prepare step on a newton pod, `blender_peel.py` draws her skin, SOMA body and MOTOR's MyoFullBody in the
  dressed film's own park, camera and frames. Their docstrings have the commands.
- Test: `test_a_person_runs_from_her_record_through_plain_inputs.py`.
