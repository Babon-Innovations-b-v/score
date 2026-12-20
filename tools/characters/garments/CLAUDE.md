# tools/characters/garments/

Sewn clothes on a person of the people line (PRD #223, first slice #225): GarmentCode patterns sized to the person's
SOMA body, sewn and worn over one clip on Newton's VBD, a time-sampled OpenUSD point cache, library finishes, Blender
pictures. `__init__.py`'s docstring has the steps; `python -m tools.characters.garments <outfit.json> --out <folder>`
runs them (an outfit file per look in `data/people/outfits/`).

- **Licences, outputs included.** GarmentCode / pygarment (MIT, maria-korosteleva/GarmentCode pinned at d449629 by
  `inside/garment_env.sh`): its pattern programs, design files and measurement files only. Its simulation runs on a
  fork of NVIDIA Warp under a non-commercial licence: never installed, never imported (`pattern.py` refuses `warp`).
  Its SMPL-based bodies (`*smpl*`) are never read; the unread measurements come from its own mean body's measurement
  file (GarmentMeasurements' model). Newton and Warp (Apache-2.0) drape; Blender (GPL, outputs free) renders.
  Finishes are score_lib surfaces under their own entries' licences.
- **Not people_cloth.** `score/stages/people_cloth` keeps a built garment and simulates only its loose points; this
  sews whole garments. The people_cloth overlay's "never sew" is that stage's rule.
- **Cloth values are the library recipe's row** of `data/physics/cloth.json` (`cloth_material`, the people cloth
  stage's own conversion), never typed here. Solver and contact numbers name their source in `DRAPE`.
- **Friction is measured, read off `data/physics/cloth.json`'s `friction`** (`garments.worn_friction`, #223): cloth on
  cloth the lowest fabric-to-fabric static value measured (JTATM 2015, ASTM D1894), cloth on skin by the record's
  `skin_fibre` (wool 0.75, Ramalho et al. 2013), a fibre with no measured row wearing cloth on cloth (the gap is named
  there). Newton's VBD averages the cloth's and the shape's friction at a body contact, so the shape gets 2 x skin -
  cloth (`laying.skin_shape_mu`). The record's 0.4 held only 22 degrees; outer tops rest on 27 to 51 degree slopes.
- **Damping is measured too, read off each `data/physics/cloth.json` row** (`garments.damping_time`, #223 12-19): a
  hanging strip's damping ratio and period (Kim 2011, J. Fashion Business 15(3): woven 0.213 at 0.54 s, knit 0.139 at
  0.726 s) as stiffness-proportional damping matched to that swing, set on every worn garment's bending by
  `route.newton_set`. Undamped, c's coat and scarf rims never came to rest while she stood still. Never on the
  membrane (tri_kd): the swing is a strip's bend, and over VBD's step at 80 substeps that damping is 43 times the membrane's
  mu, so the cloth crept under its own weight without end (a's jeans legs 3.5% in a second, her hems to the
  floor; 0.05% with the bending alone damped, #223 12-20).
- **GarmentCode's own steps, Newton's solver**: the box mesh's triangles rest at their flat panels (going over to them
  from as laid while the gravity-free fifth of sewing runs: rested flat at once, the seam triangles laid 15 to 50 times
  their panel overran Newton's float32 membrane), seams sewn by shared points, a waistband's box mesh laid with its top at the level its rise and band are cut for
  (`inside/pattern.py` `cut_top`: GarmentCode lays a band at the waist whatever the rise, and woman_stair's mid rise
  jeans were held 10 cm over their cut, the crotch seam dragged down between her legs, #225 round 9), over a floor at
  the skin's lowest point (`centre`), a waistband's top worn on the skin at its own level (`laying.worn_places`: carried
  to the skin nearest it, the box's flat panels 7 to 15 cm off her hips put the top 6 cm higher at the back's sides
  and held the side seams open), its whole ring held, the side seams' tops too, and spaced round her as it is cut
  (`laying.top_ring`: held at the flat panels' points alone, the side seams were left 16.5 cm unheld and the band's
  ends torn across them), a neckline's halves kept inside the planes either side of
  the neck (`holds`, GarmentCode's attachments: one-sided, a point inside its plane left), speeds capped only while
  sewing.
- **A waist half-space in place of the held ring** (a garment's `waist_plane` in the drape job, #223 garm46): its
  worn ring stays cloth, closed onto the skin by its own flat-panel rest (the band drafted 0 to 5% under the skin's
  girth at its level), kept over a plane a centimetre under where each ring point is laid that moves with the pelvis
  (the job's `pelvis` points), and let go after sewing (GarmentCodeData's attachment for trousers, released after a
  set number of frames): nothing carries the band on the skin through the walk.
- **Ready-made garments** (`inside/worn.py`, for `../generated/worn.py`, #223 step 2e): a generated person's own
  TRELLIS.2 garment models worn as cloth in one VBD world, nothing sewn or laid: each garment's sim mesh rests at its
  worn shape (triangles and hinges read off its points as added), nothing held, the pairs already crossing as worn left
  out of self contact; drape.py's kernels and `laying.crossing_filters`, `garments.DRAPE`'s solver and contact. It
  comes to rest on the still body first with its speeds capped at drape.SEW_SPEED and gravity off for half of it
  (`settling`): uncapped, self contact pushing apart the model's layers laid within its gap threw the jacket off his
  shoulders into a heap within a second (2026-11-30; with self contact off both garments stayed on). A run that blows
  up writes its frames up to there (`blown_at`), the turn's one in ten, rather than failing and being retried, with
  where it blew up (`blown_stage`: a settle's blow-up was written as -1, held, and the hoodie man's self-contact run
  passed as one) and its last two finite states and fastest points (`laying.fastest`: his turn's blow-up at frame 9
  left nothing to read it by).
  The cloth rests on a ground plane at the floor the planted foot stands on (`laying.floor_of`, the body's contact
  settings), and a shod body's drawn shoes are part of the collision (`laying.shoes_joined`, shoes.py's
  `shoe/frames`), each as its own closed hull (`laying.collision_shapes`: joined as drawn, their two-sided flaps left
  the body unclosed, Newton read contact sides off pseudo-normals, and the trousers' legs were pulled 10 to 20 cm
  down into the shoes, #223 fixcontact), each collider's box the one its points fill over the whole run (`laying.collision_boxes`: Newton culls contacts by the bind's box, and c's calf swung back past it went 48 mm through her trousers and coat, #223 fixcoat): the skin moved out under the shoe's top stood 3 to 6 cm inside the drawn boot, so a hem rested on
  nothing (#223 garment foundation). A sim carrying `standoff` (fabric thickness, loft, a hood's depth) sets every
  `Layer` room from both sides' standoffs, the gap kept at 4 to 6 mm (at 9 mm the projection fought the hold and blew
  up, step 2f); `sleeves_kept` keeps a garment's sleeves off its own trunk (`Layer.apart`). A room never puts a point
  past the reach it is looked for within (`laying.rooms_within`): his hood, laid out its drawn depth, asked up to
  19.6 mm at a 16 mm reach, so 179 hood points were put out of the look and fell back into it every substep.
- **Runs on this PC's card through the card queue** (`tools/cloud/backends/card_queue.py`), each step in its own
  Python: the score venv (body, measures, cache), GarmentCode's (`inside/pattern.py`), Newton's
  (`inside/drape.py`), Blender (`inside/render.py`, its missing libSM/libICE from `blender-mcp/libs`).
- **A garment that does not stay seated fails the run** (`seated.py`, owner 2026-11-24: "clothes falling off"):
  shoulder seams off centre when sewn, a shoulder seam off the shoulder's top or moved over the clip, the neckline
  fallen below its places on the skin, the body out through the cloth over it, a garment out through the one
  laid over it (`layered`); `measures.json` carries each garment's `seating` and its `faults`,
  and the run exits non-zero after its pictures. Limits are never loosened to pass.
- **Other builds** (`shaped.py`, several people): an outfit's `body` ({"shape": {SOMA direction: standard
  deviations}, "height_m"}) reshapes the look's SOMA body in SOMA's own shape space (`SOMA_neutral.npz`,
  nvidia/soma-x, Apache-2.0; `SOMA_NEUTRAL` overrides its path) and scales it to the height. Direction 0 is left
  out: it carries SizeUSA's scan poses, its shorter bodies' arms down into their sides. A wider build's arms are
  turned out until none past the armpit's fold sinks in the torso at the bind or walking (`arms_cleared`, up to 20
  degrees; a build that needs more is refused): cloth caught between a sunk arm and the chest blew the drape up.
- **A relaxed clip is stood at ease first** (`relaxed_clip`, `../posture`, owner 2026-11-25: "the posture head ...
  so weird"): standing and walking get their feet under the hips, their arms hung against the skin that plays them
  and their gaze levelled with the face's own look counted, before any build clears the arms; a posture that still
  faults stops the run.
- **Layers** (an outfit's `layer_m` per garment): sewn a layer at a time, innermost first (`sewn_in_layers`); an
  outer garment is sewn alone on the skin as the cloth under it wears it (`laying.worn_skin`: sewn on the bare skin,
  man_coat's sleeves crossed themselves at the armpits and no move out cleared his shirt; skin facing skin, an arm
  against the torso, lifted only half the room between them, so the two meet rather than stand in each other), its box mesh laid that much
  further off, then laid outside the cloth sewn under it (a point the lay takes through that cloth put back as sewn,
  `laying.kept_clear`: moved along the skin's normals, which point into each other in an armpit, man_coat's coat
  crossed his shirt at 176 more pairs than the 100 it was sewn with), so a shirt and the coat over it start apart and
  meet by contact as they are sewn. The laying refuses a crossing that self contact would hold, never one at cloth
  that crosses itself (`laying.held_crossings`): GarmentCode's box mesh lays the sleeve caps through the torso panels
  (man_coat's shirt at 257 points, his coat at 444), a sleeve sewn through its torso at the armpit takes the cloth
  over it through with it, and no move out undoes that (his coat's 267 points at 16 cm out, 260 within 5 cm of its own
  crossing, 2026-11-26); such a pair is left out of self contact like the garment's own. Laid all at once instead, a jacket's hem lay
  inside the trousers' waistband box and the two tangled as the waistband was carried in. A garment over another's neckline
  holds its own neckline two cloth thicknesses further out per neckline under it.
- **A box mesh starts outside the body** (`inside/laying.py`): GarmentCode lays its panels round its own mean body,
  and on ours some points stand inside (a tee's sleeve fronts up to 5.7 cm in the arms, jeans' front crotch curve
  above the crotch between thighs that cross each other). Each is put out through its nearest skin, else the
  shortest way out along an axis; one left inside refuses the garment in the drape, never sewn.
- **Crossed cloth is left out of self contact** (`laying.crossing_filters`): VBD's self contact holds a crossed pair
  together, and woman_stair_modern's tee, its sleeve caps laid through its torso by GarmentCode's box mesh, was held
  behind her as she walked until it blew up (2026-11-25). A box mesh closes with no self contact in the gravity-free
  fifth of sewing; self contact then starts with the pairs still crossed left out, looked for again before the turn.
- **Trouser legs are laid over her legs** (`laying.over_legs`): GarmentCode lays a leg's panels flat, the back one
  reaching far to the side, so the laid leg stood 12 cm outside hers, its inseam strip through her calf; sewn, the lower
  leg caught on the wrong side of the calf and hung as a flap (#225 rounds 6 and 8). Each leg is moved across over
  the body's leg before laying out, short of the crotch's middle. A torn edge is judged against its cut length, not
  its sewn one (a garment torn as it was sewn passed).
- **A slim leg is taken in at the knee** (an outfit garment's `knee_ease_cm`, `inside/pattern.py` `slim_legs`):
  GarmentCode's Pants run each leg straight from the thigh to the hem, so jeans cut to a slim hem stood 56 cm round a
  37 cm knee and gathered at the calf. Each leg seam gets a point at the knee's height as cut, moved in to the knee's
  girth (`measure.below_knee`) and the ease, and the stitches are matched again; a leg narrower than the calf is
  refused.
- **Cut as the photo shows it** (an outfit garment's `trousers_read` or `top_read`, `inside/pattern.py`, #223 garm48):
  lengths and widths read off the photo (cm, against the body's height) set GarmentCode's own lengths and widths by
  its own formulas (the cut top and hem, the thigh, knee and hem girths as round tubes, a top's back length, its
  sleeve's reach, armhole and cuff girths, a stand collar's height), a read outside GarmentCode's range refused; by
  hand, a's jeans ended at mid-shin and her puffer's sleeves hung as bells. A leg is cut to the lower of the front hem
  and a read `back_hem` (the front rests on the shoe, the back hangs lower: the break), and a waistband's top to the
  girth it is worn over, the skin's laid out its `layer_m` (cut 0.97 of the bare skin's over her tee, a's band was
  worn 7% stretched and rode up her waist, garm56). `open_front` drops the Shirt's one
  centre-front stitch (GarmentCode has no jacket opening), so a jacket's fronts and its stand collar hang open. The
  garments are cut innermost first (`layer_m`) and a read sleeve's top is never narrower than the sleeves under it
  laid their layers' gap out (cut to the read, a's puffer crossed her tee's sleeves at both armpits, garm48).
- **An outfit names its reads** (`photo.py`, #223 outfit58): the outfit's `photo` (picture, cut-out) and each
  garment's `read` (its masks, relative to the person's sources folder given at run time, never a machine path)
  are read into `trousers_read` / `top_read` by `python -m tools.characters.garments.photo`, the paths a read sets
  taken out of `set`. A part another garment hides, or one read outside GarmentCode's range, is `unread` (trousers)
  or left out (a top's `sleeves`, `collar`) and keeps its `set`; the outfit's `about` says which and why. A sleeve is
  read below the hem where it hangs alone, else where it stands apart outside the top's reach at its hem, else off a
  generated front view (`{"view": mask}`, scaled by the top's length): an arm hanging against the jacket is no read.
  Outfits: `a_stairwell_woman.json`, `b_hoodie_man.json`, `c_older_woman.json`.
- **A quilted garment is two cloths, experimental and out of the route** (a drape job garment's `quilt`,
  `inside/quilting.py`, #223 garm51; out since garm54: in a's full run it fell 1.15 m off her and dragged her tee and
  jeans with it, and sewn alone it still folds its fronts over; the route's puffer is one cloth). A panel's outside is
  read where its pattern places it, never off the box mesh as laid (her collar fronts' shells sat inside). Newton's
  VBD has no inner pressure for cloth and GarmentCode no quilting, and one cloth given curved rests is pulled flat by
  its own hanging weight. Each quilted panel's lining rests at its flat panel and carries the tension; its shell rests
  at the panel puffed out between its stitch lines (circular arcs, eased to the lining over the seams) with its bends
  read off that puffed rest, shares the lining's points on the lines and edges, and is held at its loft by the down,
  a spring per shell point (`quilting.DOWN_SAG`). The recipe is a row with `layers` (shell, lining, down:
  `quilt_materials`). A photo's scale is read from the nose's tip to the sole (`measure.nose_tip_height`,
  `cm_per_pixel`), never from the crown: a's hair stands some 3 cm over her skull.
- **Neckline holds keep a point from going further out, never pull it in** past where the pattern lays it (drawn in
  at once, a dress's and a jacket's neckline ends were gathered into lumps on the shoulders).
- **Bands** (`bands.py`, an outfit garment's `bands`: tape round the torso over the hem and round each sleeve over
  the cuff) are cut out of the cloth along their edges in the point cache and bound to their own library surface.
  The garments' own finishes (high-visibility yellow, retroreflective tape) are written by `finishes.py` for
  score_lib take-in. GarmentCode's box mesh
  crossing itself (its SimpleLapel collar, 2026-11-24) is refused in `inside/pattern.py`, never draped.
- **Fabrics and construction marks** (owner 2026-11-25: flat single-colour basic patterns "look from 1950"):
  `fabrics.py` draws denim (3/1 twill, ring-dyed indigo) and jersey (V loops, heather melange) tiles at their real
  thread counts, and decals (seam lines, topstitching, hems, a rib neck, pockets, a fly, belt loops, rivets) at their
  makers' measures, written as score's own score_lib surfaces (MIT) for take-in. `details.py` lays an outfit
  garment's `details` on its cloth as `/Outfit/Garments/<name>_details`: strips along seams and open edges (from the
  pattern's panels: a seam is an edge two panels share), patches at an anchor of a panel, each point carried by its
  flat triangle and lifted past the cloth's drawn thickness. GarmentCode's halved panels' centre seams a real
  garment has none of are listed `plain seams`.
- **Accessories** (shoes, a belt: `../accessories`, #228) are written into the same `outfit.usda`; their faults fail
  the run like a garment's. Library shoes are fitted before the drape and the cloth is draped on the body wearing them
  (`shod.npz`, `accessories.shod_frames`: the skin under each shoe moved out to its outside), so a jeans hem cut onto
  the shoe breaks over it; `body.npz` stays the bare skin every check reads, and the skin drawn is tucked into the
  shoes (`accessories.tucked_frames`). The belt is laid after the drape.
- **Darts are not seams** (`details.classified`): a panel's edge sewn to its own other edge is a `dart`, marked only
  when an outfit names a `dart` mark; jeans have none (GarmentCode shapes Pants with darts; marked as hems they read as
  stray stitch lines, #223 photoreal round 1), a back yoke mark takes their place. A patch's `middle` anchor lays it
  at the middle of the panel's width at its level (a knee's fading wherever the leg narrows); a neckline's rib runs
  NECK_OVERRUN_CM past its ends, so two halves meeting at an angle leave no wedge.
- Tests: `test_a_garment_is_sized_to_and_stays_on_the_body_that_wears_it.py` (a toy body of tubes measured, a toy tee
  on a toy torso worn each way; no GarmentCode, Newton or Blender).
