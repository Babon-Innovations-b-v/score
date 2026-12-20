# tools/characters/generated/

The generated person (CONTEXT.md; PRD #223): a TRELLIS.2 model made from a picture, mended where the generator fails.
Experimental. Every step keeps the model's own paint (data/checks/library-exceptions.json: a generated model keeps its
own paint) and brings in only what the generator cannot make, from the repo's own routes and score_lib.

- **Eyes** (`eyes.py`, drawn by `blender_eyes.py`, the sheet by `eyes_sheet.py`): TRELLIS.2 paints an eye on the floor
  of a sunken hole with thick painted lids and no eyeball. `eyes.py` finds each painted pupil on the model seen from
  the front (the darkest small blob a nose's height over the nose tip), the lid opening along rays out from it (the
  first steep forward rise, the margin), and sets the face module's own eyeball there (`../face/`: ICT-FaceKit's
  eyeball and its UV rings, `face.cornea`'s dome and tear film, the score_lib eye finishes), 24 mm scaled by the pupils'
  distance over 63 mm, its cornea just behind the margins and never in front of them, both eyes looking at one point
  straight ahead (the close-up photos look into the camera). The painted floor is pushed straight back (behind the
  ball, or beside it into the socket's shade) and removed where it lies inside the ball; the lids' skin and their
  inner rim stay, the rim under a clear tear film (the wet line). The iris is the library iris toned to the colour
  read off the close-up photo's iris (its fibres scaled as the record's are over its base).
  Run: `python -m tools.characters.generated.eyes <model.glb> <close-up photo> <out> --height <m>`, then
  `blender -b --python blender_eyes.py -- <model.glb> <out>/eyes.npz <library> <height> <samples> <renders>` (CPU,
  `CUDA_VISIBLE_DEVICES=`), then `python -m tools.characters.generated.eyes_sheet <name> <renders> <photo>
  <out>/stats.json <sheet.jpg>`.
- **Look at the eye close-up.** A found pupil and a ball behind its margins say the numbers are right; only the 9 cm
  frame says whether a lid still shows paint over the ball or the white stares.
- **Skin** (`skin.py`, drawn by `blender_skin.py`, the sheet by `skin_sheet.py`): TRELLIS.2's 2K paint is a blurred
  copy of the close-up photo with the face a small part of it, so the skin reads waxy. `skin.py` gives the face its own
  4K texture: the photo seen from the front over the face's box (a planar UV, `face`), registered to the model's front
  from the pupils (`eyes.pupils` onto `eyes.photo_iris`) and refined by matching the paint's detail to the photo's
  patch by patch on a 9 x 9 grid (an affine plus a smooth displacement; `check.png` shows paint and photo as a board),
  only on the photo's face (`face_mask`: its skin in one piece, holes filled; the paint's hair is not the photo's).
  The photo's light is flattened, not removed: the broad shading fitted first-order in the front's normal divided out
  (clipped to `SHADING_RANGE`, a crease's shade is the skin's own) and highlights over the matte skin pressed down and
  recoloured (`gloss_free`), the pixel's own pores scaled, never replaced. The close-up's own light left after that is
  taken off in brightness only (`delit`, #223 face, 2026-12-01: Nano Banana Pro side-lights its close-ups whatever
  the prompt asks, and the render shaded the baked shade again, the cheeks hollow, one half of the face dark): the
  9-term light (the smoothed normal to second order; only its terms across the face, odd in x, come off: the light
  from above and the forehead's roll-off stay, round 2) and the shadow its key casts (`cast`, the key read off the
  first-order fit, `rise_toward` the occlusion's own march), the two sides' broad brightness evened across the pupils'
  midplane (`sides_evened`, `eyes.midplane`/`reflected`, shared with body.py's mirror) and what is left darker than
  its 25 mm surround lifted to a floor of 0.75 (`broad_flattened`), the last two eased in from the photo's edge
  (`inner_weight`). TRELLIS.2's own paint is delit the same way before it is toned (`paint_delit`: the 9-term light on
  the head's normals and paint averaged in head space, so a UV seam gets one gain, over the head only, then the same
  floored lift). The texture's alpha is the photo's share
  (the photo's face but never its ears, `ears_clear`: seen edge-on they laid a hard-edged patch, round 2; how squarely the point faces the camera, clear of the eye's opening), and where it fades the
  photo is toned to the paint's broad colour, so there is no seam. `blender_skin.py` mixes it into the model's paint
  in score_lib's `face_skin_light` (its random-walk skin light, oil coat and scanned pore tiles on metric
  coordinates; the T-zone a little glossier by its `sheen` region's roughness): the finish is the library's, the
  colour the person's own (data/checks/library-exceptions.json: a generated model keeps its own paint).
  Run: `python -m tools.characters.generated.skin <model.glb> <photo> <eyes.npz> <out> --height <m>` (about a minute,
  under 2 GB), then `blender -b --python blender_skin.py -- <model.glb> <eyes.npz> <library> <height> <samples>
  <renders> <out>` (CPU; the eyes are laid as `blender_eyes.py` lays them), then `python -m
  tools.characters.generated.skin_sheet <name> <renders> <photo> <out>/stats.json <sheet.jpg>`.
- **Look at the close-up.** The detail correlation says the photo lies on the paint; only the 6 cm cheek and nose
  frame says whether the skin reads as a photograph or as wax, and the three quarters whether the edge shows.
- **Hair** (`labels.py` → `scalp.py` → `volume.py`, `flow.py`, `curl.py` → `strands.py`, `beard.py`, `fibre.py`,
  `cover.py`; run by `__main__.py`, drawn by `blender_sheet.py`, the sheet by `sheet.py`; the steps are in
  `__init__.py`'s docstring): the hair TRELLIS.2 paints on one solid shell with the head is split off (its
  triangles labelled by the model's own paint and place), a smooth scalp closes the hole, and the hair is regrown as
  strands in the shell's own shape and flow; a man's lumpy painted beard the same way, as short facial hair on the
  beard's skin smoothed. Run: `python -m tools.characters.generated <model.glb>
  <style.json> <out> --height <m> --closeup <photo>` (a bearded style also `--marks <marks.json> --raw <the TRELLIS.2
  model>`; some three minutes on the CPU, under 3 GB), then `blender -b
  --python blender_sheet.py -- <model.glb> <out> <score_lib folder> <lift m> <samples> <renders>` (CPU), then `python
  -m tools.characters.generated.sheet <renders> <out> <photo> <sheet.jpg>`.
- **The beard roots on the photo's own beard** (#223 beard53, 2026-12-05; read off the paint, the hoodie man's beard
  ended under his jaw on a ragged, blotchy edge with roots on his neck). `beard.photo_on_front` lays SAM 3's read
  (marks.json's `beard`) on the head from the front as the skin step lays the photo (`skin.registered` on the `--raw`
  model's paint from the head step's pupils); the beard is what the head shows within the jaw line, carried down the
  head's own jaw front while the read holds (`jaw_front`: the generated jaw is 1 to 1.7 cm bigger than the photo's),
  and the jaw's underside, facing down, within the read's depth under the jaw line (`neckline_depth`, some 1 cm on
  him; `under_jaw`), never the neck's front; its holes settled (`labels.settled`). The same band of the read is laid
  both ways: on b the carry takes 10.2 mm of it (median) down his jaw front, all but 0.1 mm. Tried, measured and
  reverted (#223 face, 2026-12-16): the underside given only what the carry leaves, the strands 23895 to 18426, the
  underside's roots 3013 to 588; the front close-up's beard edge did not move (it is the head's own chin, carried
  11.5 mm under the photo's jaw line at its middle; the strands are the style's, 5.3 mm at the median and lying
  0.5 mm off the skin), its ArcFace 0.283 to 0.265 (0.270 to 0.259 on the close-up),
  and under the chin TRELLIS.2's blotchy beard paint stood bare where the strands had covered it. A real beard's
  neckline lies under the jaw, so the underside stays the beard's. The paint's dark under the jaw past
  that neckline is the skin's to paint, not the beard's. Its strands' colour is the photo beard's dense hairs
  (`beard.hairs_colour`: the darkest HAIR_SHARE of its pixels that are no grey hair's; #223 beard55: the darker half
  mixed in the lit skin between the hairs, CIELAB (23.1, 10.2, 11.3) for the hairs' (12.4, 4.9, 6.0), fitted melanin
  0.68 and drawn ginger). Checked on a strand patch under the photo twin's studio light (light42's `twin.STUDIO`),
  exposed so its bare skin reads the photo's lit cheek: melanin 0.93 drew the dark share at (9.1, 5.3, 3.7), 0.68 at
  (15.2, 10.7, 11.9), twice the photo's chroma.
- **Tried and deleted (12-06): the photo's groom and its settle** (hair47). Guides grown from the roots and cut at the photo's lines, then a numpy XPBD settle; both lost to the shell groom at full size on c (a blunt fringe, flat sides; IoU 0.60 to 0.65 against 0.62). Open: where a bob's volume comes from in a settle (root stiffness or hair-on-hair contact).
- **Reuse `../whole/hair.py`, never copy it.** Density, baby hairs, the parting and whorl's comb, locks, the cut,
  wave, flyaways and frizz are its functions and constants; the hair here only adds what a generated model needs (the
  labels, the scalp, the volume the guides are grown through, the beard).
- **The hair's shape and flow are the model's.** Guides run along the shell's own grooves and paint streaks
  (`flow.py`), each in its layer from the scalp to the shell's outer surface, and end where they head out of the
  hair's volume, never at a length that overrides the shell (the style's `length_m` only caps it). Its curl, locks and
  frizz are read off the close-up (`curl.py`), never typed into the style. `stats.json`'s `coverage.outer` (the
  shell's outer surface within 3 mm of a strand) is 0.95 or more on a kept head. The hairline is the paint's edge
  (`labels.HAIR_SHARE`); behind the temples never under hair.py's HAIRLINE table (the paint there is hair hanging over
  the neck); never under the chin.
- **A generated model is a thin two-sided sheet** (its head hollow, open through the eyes or a bust's cut, triangles
  wound either way): the hair's volume is what its surface and the new scalp close off from the air, or what lies under
  the outermost hair seen from the head's middle (`volume.py`), never a normal's side or ray parity alone.
- **The strands' finish** is the library's strand finish (`../hair/finish.py`, `hair_strands_ash_brown`) with only
  melanin, redness and a grey head's white share fitted to the close-up's hair colour (`fibre.py`), read over the
  photo's whole hair (`labels.photo_hair`: off a backdrop found as smooth, not by colour, joined to the crown, down to
  under the pupils). The fit is drawn, not estimated: `data/people/hair/melanin_swatch.json` holds a strand swatch per
  melanin, redness and white share, every share at every redness (`blender_swatch.py`, drawn as the sheet draws a
  head, at the photos' scale; run through the card's queue, `blender -b -t 8 --python blender_swatch.py -- none none
  <library> 0 96 <out>`, 237 pictures, some 13 minutes on the card, then
  `python -m tools.characters.generated.fibre <out> data/people/hair/melanin_swatch.json`; redraw it when the library
  strand finish or the sheet's light changes). Melanin and redness (and a grey head's white share) are the swatch's
  whose CIELAB is nearest the photo's less `fibre.DRAWN_OFFSET` (a head on the sheet draws some 5 L darker than the
  swatch's ball); a grey head's spread counts too: mixed by lightness (round 2), an older woman's silver-white bob drew
  dark grey, and with redness fitted by one fibre's hue (round 3) a warm brown head drew neutral black. The sheet prints
  the photo's hair colour against the drawn one's (`sheet.colours`, <groom>/colour.json). The scalp and the skin
  under the beard wear the model's own skin colour.
- **The strands reach the shell's outer surface** (round 4, 2026-11-27: a long wavy head's outer surface 86.6%
  covered): a hugging guide climbs to its depth from its root (`strands.CLIMB`; from 1 cm on it lay 13 mm under a
  side parting's swoop), a guide ending within 2 cm of its root is grown again against the comb up the swoop's front
  (`guides_against`), a guide about to leave the volume follows the shell's own curl (`curled_on`), the hair's own
  surface is volume even beside the skin (`volume.shell_voxels`: lock ends curled on the neck's sides lay inside the
  body), and the forehead's floor holds only under a fringe. The neck's back meets the scalp's foot
  (`scalp.nape_of`): 5 cm inside an older woman's collar it showed under her bob as a dark strip.
- **The jaw's corner is closed with skin** (round 13, 2026-11-28, ray cast off the stairwell woman's three-quarter
  close-up: the hair painted over her jaw's corner taken off, the rays met the inside of the neck tube and the scalp).
  The scalp ended at NECK_LOWEST's cone 2 to 3 cm inside the jaw (a seam's skin standing past EAR_OUT was read as an
  ear, so never held) and the neck tube was its back half alone. Under EAR_LOWEST_M under the eyes a seam standing out
  up to JAW_OUT is held (never fitted into the skull), and `scalp.neck_closed` reads the neck all round from its axis:
  under the skin or scalp where it meets them, kept where it meets nothing (the jaw's corner) and on its back, held to
  the nape there (NAPE_COS). Measured on the a, b and c heads the tube runs under their skin and hair (the older
  woman's old back stood 1.5 cm behind her neck's skin 13 cm under the eyes). Open: the brown slab left in that
  corner is the body's own old hair round the neck (93 of 93 jacket rays there met `cloth.painted_over` faces), worn
  in the paint of its nearest jacket face, which is hair-brown there too.
- **Hair never passes through the skin, a beard never into the nose** (#223 hair fix, 2026-12-01, owner on the hoodie
  man: head hair through his ear, moustache hairs into his nostrils). `strands.off_skin` lays every head strand from
  its second point on over the bare skin it would cross (`over_cloth.laid_over` on the skin's triangles, CLEAR_M off,
  on the side it came from), so hair over an ear lies on it and hair behind it stays behind: 960 strands crossed his
  ears' tops, more the temples and the nape. `beard.nose_under` reads the nose under its tip down to its base
  (`nose_base`: where the face's middle stops receding, 13 mm under his tip); no beard root lies within
  `over_cloth.NOSTRIL_CLEAR_M` of it and a strand reaching it ends before it (`off_nose`, `over_cloth.ended_before`:
  205 of his moustache roots were on the nose's underside, the nostrils' dark paint labelled beard). groom.npz keeps
  the nose (`beard_nose`) and `blender_body.beard_rooted` keeps the strands off it again once moved onto the skin
  (moved up to 2 cm, a root under the nose landed in a nostril).
- **No beard on the ears, no beard root piled on a lobe or a nostril's rim** (#223 beard, 2026-12-01: that fix changed
  almost nothing at full size; stubble still piled on both nostril rims, a dark whisker clump at each earlobe, black
  blotches in the ears). Two causes, read off the saved groom.npz and body: the beard's room reached 1 cm behind the
  head's middle, so the ears' dark crease and lobes, joined to the beard at the jaw's corner, were beard (1672 roots);
  now it ends EARS_FRONT_M (2 cm) in front of it (`beard.beard_room`; `hair.is_ear` finds only the ears' tops here).
  And `blender_body.beard_rooted` moved each root to the body skin's closest place, the roots standing 7 mm (most 21)
  off it, so a root by the jaw's corner or under the nose took the ear or the nostril's rim standing beside it: the
  roots piled there in lines. Each root's way out of its skin goes to groom.npz (`beard_normals`; an older groom is
  refused: make the hair step again) and the root is cast along it onto the skin (`over_cloth.rooted_along`: in
  first, out where it is buried), dropped where it meets nothing within ROOT_REACH_M or skin edge-on (ROOT_FACING).
- **No dark paint in the ears** (#223 ears, 2026-12-01: after the beard fix, black specks on the hoodie man's ear rims
  and a flat dark-brown lobe; paint, not strands: the head model's ear paint is clean, the body's paint.png held 3883
  pure black texels in one ear). Two causes in the body's bake. `Surface.closest` with normals left a query none of
  its 8 nearest triangles agreed with on triangle 0 with no share of any corner (black, or the first face's paint):
  it now looks among WIDER (64), then takes the closest of any way. And the ears' folds TRELLIS.2 paints dark (the
  lobe's crease, the notch: 215 faces on him) were neither skin to the skin step nor hair taken off, so read as their
  own unlifted paint and as hair; SOMA's ear, never the head model's shape, reads them where the head hides them.
  `HeadPaint.ears_filled` makes them skin wearing the closest painted skin's colour, behind the beard's room
  (`beard.EARS_FRONT_M`), in front of EAR_BACK_M behind the head's middle, over EAR_UNDER_EYES_M under the eyes
  (needs the groom's `centre` and `eyes`). Read it off the body without a render: cast the saved body's ear points
  along their normals through `HeadPaint` (`paint_read`) and splat the colour from the side.
- **A hair-white bit is hair.** A fringe's white bits the clothes' colours claim (a cream scarf) are still strays
  above any collar (`labels.over_clothes`), and only paint darker than the skin is brows; the forehead never roots
  under hair.py's table less 2 cm under a fringe (`strands.FOREHEAD`): a painted fringe lies on skin (round 3, 2026-11-27: a white
  shell bit and a clump of forehead-rooted strands on an older woman's brow).
- **Styles**: `data/people/hair/gen_<look>.json`, read off the close-up: `length_m` (the strands' cap), `reach_m`
  (how far under the top hair is labelled), `parting` side/none/back, `parting_m`,
  `parting_side`, `fringe_side` none/left/right/down, `beard` and its `beard_length_m`, `beard_stubble_m`.
  Read the parting's side off the close-up's top, in her own left and right, and write the measure in the style
  (`parting_read`): the stairwell woman's was set on her right and her hair combed against her photo's (#223 head8,
  2026-12-04; the photo's parting 14.7 mm to her left). Without a fringe the front hairline over the face is combed
  up and back to the parting's sweep (`strands.combed_back`): hair.py's comb laid it forward and down over the
  forehead, a wig's edge.
- **Look at the sheet.** The labels picture says the split follows the paint; only the photographs say whether the
  hair reads as hair, the hairline as skin and the beard as a beard.
- **Head swap** (`head_swap.py`, inside Blender, CPU): the detailed head-and-shoulders model (made from a head
  close-up) put on the whole body. Its scale is scanned (a free-scale ICP slides along a long valley), at each scale a
  rigid two-way trimmed ICP of the head above the body's chin onto the body's head, hair and all; one level cut just
  under the chin and the jaw (a face and scalp cut, `CUT_UNDER_CHIN` under the lower of the placed head model's chin
  and the body's, read off the face's middle column: `chin_under_crown`, never above a person's `cut_depth`; at the
  back it runs under the hair; a cut that would take the chin is refused, `chin_whole`), the head's cut edge laid onto the body's (`seam_shifts`, below), its paint blended into the body's (read
  along each texel's normal) over a band of 2.5 cm, the shading normals averaged across. The body below the cut (its
  neck, collar, scarf) is never changed; a collar rising above the cut can be kept (the `<hood>` depth). Its JSON
  holds the head-to-body matrix in the glTF frame: strand hair and eyes made on the head model follow onto the body
  with it. Run: `blender -b --python head_swap.py -- <body.glb> <head.glb> <least depth> <out.glb> <out.json> [<hood>]`
  (about a minute, under 2 GB); look at the seam close up, front and back, before keeping a cut depth.
- **Lids, lashes and brows** (`lids.py`, after the eyes; the photo's landmarks by `marks.py`, drawn by
  `blender_lids.py`, the sheet by `lids_sheet.py`): each lid opening reshaped to the photo's (MediaPipe Face
  Landmarker's lid margins laid on the model by the iris, held inside the ball's silhouette: the photo's inner corner
  is the caruncle's, past a 12 mm ball), the lids' triangles refined (2.8 mm to 0.35 mm at the margin, closed with no
  crack) and moved: the lid's front 1.5 mm over the eye with a rounded margin, the rim's inner wall run into the ball
  (never ended under its clear film: it showed through as black), the socket's floor (anything more than 2 mm inside
  the old edge) only moved across and sunk behind the ball (laid on the margin, it folded the lid into black
  wedges). The eyeball stays `eyes.py`'s; where it sits deep (the generated corners stand 6 to 8 mm in front of it)
  the lid is pulled back over a longer fall (DEPTH_SLOPE), or the light never reaches the eye's sides. Lashes are the
  face module's (`../face/strands.py`'s lengths, curl, radius and `lash_line`) rooted on the new margins; the painted
  brows are painted over on the texture from the front view's light skin round them and regrown as hairs on the
  photo's brow band, as dense as the photo is dark there, turned as the face module's brows (`brow_angle`). The
  lashes' and brows' finish is `fibre.fibre_of` on the photo's darkest lash and brow pixels.
  Run: `uv run --no-project -p 3.12 --with mediapipe==1.2.3 --with pillow python -m
  tools.characters.generated.marks <photo> <marks.json>` (MediaPipe stays out of the repo's own environment; it
  needs libGLESv2 and libEGL, unpacked from Ubuntu's packages onto LD_LIBRARY_PATH on a box without them), then
  `python -m tools.characters.generated.lids <model.glb> <eyes out> <photo> <marks.json> <out> --height <m>` (half a
  minute, 1 GB), then `blender -b --python blender_lids.py -- <model.glb> <eyes.npz> <library> <height> <samples>
  <renders> <lids out>` (CPU; `blender_eyes.py` and `blender_sheet.py` import cleanly for it), then `python -m
  tools.characters.generated.lids_sheet <name> <eyes renders> <lids renders> <photo> <eyes stats.json> <lids
  stats.json> <sheet.jpg>`.
- **Look for black in the opening.** Black inside a lid opening is the head, never the eye: a fold (the floor laid on
  the margin), the wall under the clear film, or a slot too narrow for the light. Ray-cast the pixel in Blender
  (`scene.ray_cast`) before guessing.
- **The head in one run** (`head.py`, drawn by `blender_head.py`, the sheet by `skin_sheet.py`): colour → eyes → lids
  → skin → (hair later) → onto the body, each step on what the one before made. The eyes sit `eyes.EYE_FORWARD_M`
  forward of their rim rest and wear the photo's own iris (`eyes.iris_picture`: unrolled off the photo, its pupil at
  the photo's share, catchlights and the lid's shade filled from the turned iris, the limbal ring darkened; the
  pupil's triangles wear it too). The lids grow no brows and leave the painted ones (`lids.made(brows_grown=False)`):
  the skin runs on the lids' mended mesh with no clearance from the eye's floor, so the photo covers the brows and
  the lids up to their margins, and its triangles are skin wherever they wear the photo. Lashes come as many and as
  long as the photo's dark pixels over the upper margin say (`lids.lash_share`). Registered on the raw paint (the
  toning moves the face's clusters apart). Where the photo does not reach, the paint's dark baked shading is lifted
  and its light under the surface lowered (`skin.paint_shade`): TRELLIS.2's dark socket and nose paint goes orange
  under the random-walk skin. Round 2 (2026-11-26): the skin's paint is first given the photo skin's colour
  statistics in CIELAB (`skin.paint_toned`, written as skin/paint.png and worn by head.glb), the photo covers slopes
  down to a tenth facing forward (`skin.FACING`) and a steep point counts as the front (`skin.visible`), and a layer
  hidden under the lid is never pulled through it by the lid's move (`lids.layers_kept`: the hollow sheet's inner
  wall came through as black flecks at the outer corners). Lashes shorten by the photo's lash share itself.
  Round 3 (2026-11-27), the orange band round the eyes, measured on the 9 cm frame (CIELAB, the socket band and the
  cheek against the photo's): neither the light under the skin (weight 0: the band's chroma 31 to 30), the paint (the
  photo's share there is 1) nor the de-lighting (off: 29 to 28) made it. The view did: against plain sRGB, AgX's
  medium high contrast look took the lit cheek's chroma from 21 to 12 and raised the shadowed band's from 27 to 33
  (band over cheek 2.6; the photo's 1.2, sRGB's 1.3), so the face's close-ups are developed in plain sRGB
  (`blender_eyes.VIEW`; the whole route's own renders keep AgX). And the photo's socket shade was laid twice, once in
  the texture and again by the model's deeper socket: `skin.shading` now fits the model's own `occlusion` too, per
  channel, so the band's albedo rises from L 55 to 64. The photo is also kept off the model's painted fringe and bob
  (`model_hair_free`), its own fringe and lid openings are left out of its face (`hair`, `eye_openings`: a second
  iris under an older woman's lids), and its share rises over 6 mm from its outer edge (the paint's edge at the
  temples).
  The whole person's round 3 (2026-11-27), the band still L 44 against the photo's 52 (its cheek 74 against 80) in the
  park light: the gloss step's matte skin was read over the brows, lashes and lid openings too, so the socket's plain
  skin counted as a 31% highlight and was pressed 19% darker and recoloured; the matte is now read over plain skin
  (`plain_skin`, MATTE_DARK), and the shade the photo keeps in a hollow deeper than the one fitted line is divided out
  as far as the model's own occlusion shuts it (`hollows`): the texture's band over cheek 0.71 to 0.83.
  Round 4 (2026-11-28, owner: the older woman's face "a bit overlit", wrinkles deeper than the photo's): the light
  fit read the model's normal per 0.5 mm pixel while the photo is fitted smoothed over 4 mm, so the model's own
  creases were divided into face.png as a light and a dark line beside each fold (her nasolabial folds, chin and nose
  wings embossed) and the render shaded the same creases again; `shading` now smooths the normal as the photo.
  Run: `python -m tools.characters.generated.head <model.glb> <cut-out.png> <close-up> <marks.json> <out> --height
  <m>` (under 2 minutes, 1.6 GB), then `blender -b --python blender_head.py -- <model.glb>
  <out>/eyes/eyes.npz <library> <height> <samples> <renders> <out>` (CPU; before is the raw model), then `python -m
  tools.characters.generated.skin_sheet <name> <renders> <photo> <out>/skin/stats.json <sheet.jpg>`.
- **No proportion step.** A step narrowing the face to the photo's width (`proportion.py`, 12-01 to 12-13) was
  deleted: it drove the hoodie man's and the older woman's faces to its 0.8 floor (moved up to 9.7 and 21.9 mm, its
  match 0.24 to 0.36) and their ArcFace likeness to their photos fell from 0.48 (11-29, the head model's own face) to
  0.15 and 0.30 (#223 foundation review, 2026-12-13). The head model's own proportions stand.
- **Colour** (`colour.py`, before every other step; it reads and writes each glTF primitive's own picture through
  its own UVs, never through trimesh's `force="mesh"`, which packed a swapped head's and body's pictures into one atlas
  and wrote it over the body's: the whole paint scrambled, round 2 of the cloth, 2026-11-26): TRELLIS.2's paint drifts
  from its photo on glossy and dark garments (2026-11-26, sRGB photo against paint: a sage puffer (131, 137, 123) painted (65, 72, 68), brown boots
  (89, 51, 41) painted (14, 3, 0)); its metalness is 0 and Blender's import reads the maps rightly, so the paint is
  toned toward the cut-out photo garment by garment in CIELAB (clusters of paint and height matched to the photo's
  connected garments through the front view; one median and spread move per garment, its folds kept). Run: `python
  -m tools.characters.generated.colour <model.glb> <cut-out.png> <out.glb> <report.json>` (10 s, 0.5 GB); the
  report lists each cluster's paint and photo colour. Look at the front render beside the photo: the boxes laid by
  their bounds miss on the head, so a head cluster that lands mostly on specks keeps its paint. **Garments only**:
  skin, hair, beard, brows, lips and eyes are never toned (the skin step repaints the face, the hair is regrown); a
  cluster landing mostly on the photo's body (`colour.body_zone`: its skin pieces, the head down to its skin's lowest
  row, the hands) keeps its paint, and a garment whose paint clusters differ past a photo garment's limits is split
  (round 1, 2026-11-26: a bearded man's skin, hair and beard moved as one to his photo's skin, ears and neck cream).
  **A seen texel on a garment's place takes that garment's move** (`colour.seen_allowed`, 2026-11-28): the older
  woman's cream scarf, shaded by her neck and down its edges, fell in her grey hair's kept cluster by colour and height
  and kept its paint while the scarf round it was lifted to L 84 (grey-brown streaks; the raw scarf is even). A texel
  the front sees (its surface facing it) takes only the clusters of the garments landing on the photo place under it
  (a garment piece, split at the body zone's edge), unless its colour is like none of them (the boxes' misfit). A
  place the kept body lands on says nothing: a place only gives a move, never takes one away (taking it, the stairwell
  woman's puffer cuffs on the photo's hands and her collar top under the photo's hair kept their grey). An unseen
  texel is clustered as before (reached along the surface from the seen points, her collar's back under her hair took
  the hair's place). Open: the back of the older woman's scarf ring under her bob, unseen, still falls in her hair's
  cluster by height (over half its texels 12 L under the lifted scarf's median).
- **The clean foundation's body** (`body.py`, drawn by `blender_body.py`; #223, 2026-11-30, the design's layer 1):
  the naked body with the route's own head, the full-person TRELLIS.2 model only its reference. **The person's own
  body and skeleton** (`own_body.py`, #223 body41, 2026-12-05): SAM 3D Body reads the picture TRELLIS.2 was made from
  (`maker/body_picture.py --checkpoint`, Meta's PyTorch code on the processor; on this PC its env and checkpoint are
  the jl-spikes ones), the read is laid on SOMA-X as an MHR identity (its bones, part scales and shape: the person's),
  its posed mesh inverted onto SOMA's joints (SOMA-X's PoseInversion, 5 mm mean), stood with the Head over the ankles
  (the made pictures look down: the read pitched 7 to 13.5 degrees) and scaled to PEOPLE's `height_m`; the clips ride
  those bones (`rests_laid`, `strides_scaled`). It replaced a borrowed library body (a and c on one, 1.78 m for 1.68
  and 1.64, every bone SOMA's mean times one scale) and its patches (`arms_turned` here, `neck_on_head`,
  `rest_carried`, the female field). **It is refined against the person's own full-person model** (`own_refine.py`,
  #223 body43, 2026-12-05): a front picture cannot show how far the neck leans (the read's neck leant 26 to 31 degrees,
  the head 8 to 9 cm in front of the chest), the upright model can. By gradient through SOMA-X (PyTorch, processor, two
  minutes): the MHR shape (45 numbers, 6 bone lengths; its 68 part scales stay the read's), the trunk's, neck's, head's
  and arms' turns (the legs keep the read's: the clips play them), the model's size, turn and place. Skin and tight
  garments pull both ways, a tee and jeans one way (each body point to its nearest pulling surface, never only the
  nearest of all), a puffer, coat, overshirt, sleeves, collars, hood, scarf and hair only bound, and only where the body
  faces as they do; the face's nose tip, forehead and mouth hold the model's; the picture's keypoints hold where the
  body stands across the picture; a prior holds every number to the read, and every body point no skin or close
  garment pulls keeps the read's place about its joint (`own_refine.anchored`, #223 body44: under only an outer bound
  MHR's global shape shrank a to a 54 cm waist and 24 cm upper arms; held, 70 and 28, the read's 74 and 30). The model's normals face away from the
  skeleton and are smoothed over 1.5 cm (TRELLIS.2's surfaces are rough). `model_matrix` stands the model where the
  fit stood it (`body.model_placed`). Run: `<SAM 3D Body env> maker/body_picture.py <picture> <read.npz> --checkpoint
  <folder>`, then `~/kimodo-env/bin/python -m tools.characters.generated.own_body <height m> <read.npz> <model.glb>
  <labels.npz> <own.npz>`, and body.py takes <own.npz>. The trunk's posture reaches the clips by its world turn:
  Spine1 turns from the Hips as the standing clip stands them (`clips_on_rest`; from the bind's own Hips a's trunk
  leant 11.7 degrees back). Measured on a, man, c (#223 body43): see the issue. Open: a bust shows only where the
  model's close garment does (a's tee strip between her open puffer's fronts); the standing clip itself bends both
  knees 14 to 15 degrees. Body.py fits no shape of its own on top (its 24 SOMA shape numbers, `shape_fitted`, went
  with the refine); soft tissue along SOMA's normals from skin and tight garments only. **A loose sleeve says nothing
  of the arm**: pulled and bounded by the overshirt's sleeves the old fit grew a lump over each elbow, so sleeves only
  bound. **The bound is weighed, not a wall**: made harder each round it drove every shape number to its limit to
  pull in shins and shoulders that stand out of the trousers and overshirt by where the skeleton puts them. **The body is one skin** (2026-11-30; four rounds stitched the head model's own head onto SOMA at
  a cut and each failed at full size: two meshes, two paints and two materials met at a toothed line, flaps and a
  colour step however the edge was laid). **SOMA's head is registered, never pulled** (#223 head33, 2026-12-05; the
  closest-place pull under height bands folded the head and every later patch restated it, all deleted): the head
  model (head.glb, placed by head_swap's scale-scanned trimmed ICP, raised so its menton stands at SOMA's,
  `menton_lift`) gives its skin faces alone, Taubin-smoothed, as the target (`head_fit.head_target`); SOMA's head
  region over its jaw ring (data/people/head/soma.json, `soma_marks`) is laid on it by similarities on its landmarks,
  then landmark-guided non-rigid ICP (trimesh's `nricp_amberg`: the lid margins, the mouth rim, the nose's tip and
  the menton on the fitted face's, the jaw ring held, `head_fit.mid_laid`), the join to
  the neck ring laid by `neck.joined` (below), nothing under the neck ring moved; refined (`soma_head`,
  red-green, 4.7 mm to about 1.2 mm on the face) and laid once more (`fine_laid`), the eye bags laid on the balls and
  the mouth bag drawn in (left deep, the light under the skin came through them as a green glow). The paint's alpha
  and the beard are masks on SOMA's points (the head share across the band, `neck.share`; the beard zone). Measured
  on a (`head_fit.measures` in body.json): the lid rims up to 3.75 mm and the menton 3 mm off their marks, the chin's
  normals 10 degrees off the head's median. **The posed head is laid again from SOMA's mean** (`head_fit.unsheared`,
  #223 head34): the dressed skeleton's Head joint stands the head 4.6 cm further back over the neck than SOMA's mean,
  so the posing crushed the skin under the chin from 34 to 13 mm and turned 39 faces over, a fold the registration
  kept and the band drew across the throat as a line and a double chin (jaw ring bend 92 degrees); the band's move is
  filled off SOMA's mean laid on the neck, and turned faces are counted against the mean (7 against the posed rest
  hid 35): a now 0, the jaw ring's bend 34 and the neck ring's 31 (SOMA's mean 23 and 15). Open: SOMA's under-chin
  (36 mm) does not reach the head model's (about 60 mm, its turn into the throat 5 cm behind the menton), so the band
  still runs some 14 mm (median) outside that turn; looser or local registrations of the band and lower face pulled it
  on (1 mm) but kinked the rings and squashed faces. SOMA's weights stay its own. One set of texture places (SOMA's
  `st`, its first tile the head and neck, every other face on a clear texel) and one paint: each texel the head
  model's colour at its closest place as its render drew it (`HeadPaint`: the photo's face texture over its paint, the
  paint's lift capped at GAIN_MOST and the photo's highlights pressed to PHOTO_MOST: both glowed near white), its alpha
  the head share (`head_kept`: whole over the jaw ring, none under the neck ring, never a height line), none on hair
  over a beardless jaw and eased in from that edge on one side only over KEPT_FADE (faded both ways, the beard's rim
  showed at half its step). A scalp read is rooted where it is read (`paint_read`): asked at the body point, a's
  temple, registered 6 to 12 mm under her scalp, read as bald skin to a hard edge inside her hair (#223 head34). One material (`blender_body.one_skin`):
  score_lib's skin over the paint by its alpha over the tone, the photo's own neck read under the eyes
  (`photo_neck`), its mottle and spots moved as the tone is. Run: `python -m tools.characters.generated.body <name>
  <A-pose model.glb> <labels.npz> <head out> <close-up> <marks.json> <own.npz> <out>` (2 min, 10 GB), then `blender -b --python
  blender_body.py -- <repo> <out> <head out> <library> <renders> <samples> <size> <film samples> <film size> <film
  frames> <height m>` (the card or the cluster, `tools/cloud/people_cloud.py`; the stills undenoised). Look at the
  full-size close-ups of the neck from the front, side and back, standing and walking: the pull's measures (turned
  faces, its distance off the head) never pass it.
  Round 2 (2026-11-30, the coordinator's full-size judgment of round 1: the face a different, narrower man, ghosted
  brows and lids, a beard of black blots, the hair a plastic helmet). The head is the route's own close-up head again
  (the bare-neck head's only job was the neck, and SOMA's own neck is the neck), only its piece over the jaw and beard
  line (`head_piece`: its hood's and collar's faces off; the height line went with the pull).
  **The ghost was the photo read off the surface**: each texel took the head's paint at its closest place but the
  photo at the texel itself, so the two stood apart by the pull's miss; the paint is now baked along the texel's
  normal (`projected`, a cage of BAKE_CAGE) and the photo read at the hit. The hair keeps the head model's relief as a
  bump (finish.png: the hit's lie off the body, high-passed) in its own finish (no oil, no light under the skin,
  HAIR_ROUGHNESS: at the head's 0.5 over the bump it read wet), and a pale blot in the beard (TRELLIS.2's paint where
  the photo does not see) takes the beard's colour round it (`beard_darkened`); smoothing the paint's edge instead
  took the jaw's beard off with the blots. Under the beard's strands the paint is one even shade of the face's own
  skin tone (`under_beard`, BEARD_SKIN_SHADE): the speckled paint showed through as blotches (beard3, 2026-12-01).
  The strands are as dense as the style reads (2e6 a m2 on the hoodie man: at 0.35e6 the skin showed through as
  speckle), thin out to the cheek's edge (EDGE_FADE_M), and on the chin (`beard.chin_point`, found off the roots:
  CHIN's place under the nose missed a 1.3-times head's chin) grow to the style's chin length and grey share. A place the photo saw less well than its mirror image across the face's
  midplane (through the eyes' middle, square to the line between them) is read there, its colour, beard marks, relief
  and kept share, by how much better the image was seen (`sides_read`, `mirror_share`, MIRROR_GAP; `head_kept` the
  same); a place seen as well as its image keeps its own, so a beard uneven where the photo saw both cheeks stays
  uneven. (2026-11-30: skin.py's thin dark mark is read off the photo alone, so past its front the hoodie man's left
  cheek behind the beard line carried no mark and drew bald; spread from the seen beard round it, it stayed faint and
  pale, and the jaw there, unseen, was cut to the library's skin as neck paint.) The beard wears the head's relief and
  the beard's finish (flat, it read as a shadow).
  The women (2026-12-01, a and c): every full-person label must be in `KINDS` (an unknown one is refused: read as
  nothing, a puffer, tee and jeans pulled nothing and the fit came back as SOMA's mean); grey hair is never cut from
  the head's piece as a grey hood (`is_cloth` gives way where the full-person model is hair); the photo's neck is
  read on its skin only, the cheeks' under a roll-neck (`skin_like`). Long hair past the jaw is not layer 1: the
  skin keeps the hair as a cap to the jaw line. With no beard label, no hair paint is kept under the mouth in front
  of the ears (`bare_jaw`: hair hanging behind the jaw baked onto it as torn streaks), no beard marks are drawn,
  and hair facing down takes the hair's own colour shaded (`under_hair`: TRELLIS.2's paint of the hair's inside
  tore dark-brown under a bob's rim).
  Women round 2 (2026-12-01, the coordinator's full-size judgment: both women a man's build, the older woman looking
  at the sky as she walks, the stairwell woman staring). A woman's body is her own read (own_body.py), never SOMA's
  mean of both sexes under a field.
  The head model's front (+z, its close-up photo's camera axis) is laid level at the rest (`pitch_laid` at 0): the
  trimmed ICP on a round bob turned it 6.4 degrees up, so her face read 6 degrees up of the photo's and her chin stood
  15 mm over the full model's own (a longer neck; face round 2). **The clips play from the person's rest**
  (`clips_on_rest`, post38, 2026-12-05): every clip's Spine1 to Head keys are turns from the standing clip's first
  frame laid on the bind, so the standing frame stands in the bind and the walk keeps its own motion from it (chest
  some 5 degrees forward, head 3.2 up). **The walk looks ahead** (`gaze_levelled`, GAZE_LEVEL; #223 12-17, c's film gazing at the sky):
  Kimodo's library walk (12-07) carries the Head 16.6 degrees up of the standing frame at the median (13.4 to 18.8;
  the v1 walk 3.6), so each walk's mean Head pitch (about the Hips' left-right axis) is taken out of its Head keys,
  its 10.4 degree bob and the neck's 2 kept: on the saved bodies c 16.8 to 0.4 (p10 -2.6, p90 2.4), a 17.1 to 0.2,
  b 17.0 to 0.2. The bench, sitting and seated clips keep their own look (the bench's Head 36 down at its work). The clips' own standing frame leant the trunk 3.2 to 4.5 degrees back and
  lifted the Head 4.25, which `standing_lift` paid for by laying the head 4.25 down at the rest (the chin pressed 10 to
  20 mm into the throat against the person's own model, the standing head 2 to 3 cm behind the model's face).
  The lid margins are eye-bag points, never skin: they are landmarks of the registration (`head_fit.RIM_WEIGHT`).
  **The face is the head model's own** (#223 face68, 2026-12-06, owner on a28 against face45's head: "old face was
  better, also chin has weird little drop at the bottom"). From face45 to face68 an ICT-FaceKit face solved on the
  close-up's 478 MediaPipe points (face_fit.py, deleted) stood in the registration's target for the head model's face,
  gave SOMA's marks and the eyes, and its camera laid the photo. Its priors held the eyes wide (eyeWide 0.8 and 1.0)
  and the jaw open (jawOpen 0.56): MediaPipe's face height over the pupils' distance 2.71 against the photo's 2.57,
  the jaw 1.67 against 1.74, its narrow face a V reaching under the head model's U chin, and the person read younger
  and doll-like (ArcFace likeness to the photo 0.35 to 0.36 against a28's 0.46 to 0.51, `insightface` buffalo_l). So,
  as a28: the target is the head model's skin alone (`head_fit.head_target`), SOMA's marks its own lid openings'
  margins (`lid_openings`: where the eye shows before the head along the front), lip seam (`lip_seam`: the crease
  nearest SOMA's mouth, followed to the corners), nose tip and menton (`head_marks`), the eyes and lashes the head
  step's (eyes/eyes.npz, lids/lids.npz, iris.png), and the photo the skin step's face texture read at the head
  model's place each body point reads (`PhotoRead`: by the texture's alpha and whether the close-up saw that place,
  skin.npz's `front`, `HeadPaint.seen_on`) over the head model's own paint lifted by its paint_gain
  (`HeadPaint.lifted_on`), a28's face exactly; the person's own skin (`neck.SkinField`) only down the join under the jaw
  ring (`neck.photo_kept`) and on skin the head has no painted skin for. (Face45's reading kept on the head model's
  place, the alpha's holes filled, the person's own skin under the photo and a facing ramp, wore the photo's irises on
  a's lower lids as second pupils and cost her ArcFace likeness 0.2 on a28's own head, the coordinator's paint swap.)
  The registration runs to its loose end (FINE_STEPS) and the face is then pulled onto the head model's own skin,
  unsmoothed, as a28 did last (`head_fit.pulled_on`: the rims exactly on their pins, the share eased across the band,
  the lips held out of the untangling): stopped at the stiff step a's face stood 1.5 mm off the head model at the
  median and read 0.26 against a28's 0.46 (the coordinator's bisect, /tmp/diag223, 2026-12-06).
  SOMA's mouth rim is pinned across the lips' line the photo shows, corner to corner (`lips_spanned`, `seam_pins`): at
  its own offsets a's 70 mm rim ran past lips 46 mm wide as a thin pale slit out of each corner (face68 round 4).
  Judge a face against the photo by likeness on landmark-aligned crops (photo | a28 | new) and an identity measure,
  never by MediaPipe contour error alone: the ICT fit's lids and lips lay within 1.3 px of the photo's and the face
  was another person. Down the join, and on skin the head has no painted skin for, the skin wears the person's own
  skin continued from the photo (`neck.SkinField`, below), the library finish giving it its detail; TRELLIS.2's
  unlifted paint is read only on the scalp and, on a head the hair step never bared, its hair (`HeadPaint.skin_on`);
  on a bared bearded
  head nothing past SOMA's beard zone wears the hair's finish or relief (the hood's edge round his neck drew as torn
  hair-finished patches), and no leftover face counts as hair over a beardless jaw (`HeadPaint.hair_at`: c's chin
  and cheek lost the paint and showed the body's plain skin, grey beside the photo). The paint is read only through
  faces turned toward the camera (the depth buffer skips SOMA's mouth and eye bags). A beardless hairline is drawn
  where the hair share smoothed over HAIRLINE_ROUNDS crosses a half (`hairline_even`); the torn notches that remain
  are the head model's own hair shell rim. Open: the stairwell woman's mouth is bent and soft (its rim lies on her
  head model's surface within 0.1 mm, so the shape is the head's; pinning the rim to the photo's lip seam, the face
  texture's darkest row, opened a slit under the painted lips and lost their paint, reverted). **The mouth rim is
  pinned to a lips' seam** (face4, 2026-12-01: SOMA's rim, a mouth-bag point the pull never matches, left to the
  smooth move stood open as a slit across both women's mouths): since face45 the fitted face's seam (between its
  inner lips), both lips' rim points laid on it at their own place across (`seam_pins`).
  **The neck is SOMA's own under its neck ring** (#223 neck, 2026-12-01, owner: the stairwell woman's neck too long):
  nothing under the neck ring moves, so measure the neck's length as `head_fit.neck_ratio` (menton to jugular notch
  over the eyes to the menton) against the photo's.
  **The join is `neck.py`, one module** (#223 neck66, 2026-12-06, owner: "neck still a lil fucked up, like cant u
  just wipe the neck code and start fresh there"; his crop: a seam and shading band under the chin). The body is one
  mesh, so the join cannot open; its form and colour could, and did on a. Form: the band was filled by a
  uniform-weight bi-harmonic solve held at the jaw ring, so the ring kept the registration's own turn (a: 21.5 degrees
  across at the median, 32 at the throat; SOMA's posed rest 8.3 and 20.5) and drew a line under the chin.
  `neck.joined` lays the band and the head's skin within JOIN_M over the ring as one move off the band's reference,
  bi-harmonic with the cotangent Laplacian over the lumped mass (uniform weights drew the refined mesh's fans as
  streaks): a's ring 7.2 at the median, 25.3 at the throat. Colour: `SkinFill` (the seen skin's broad colour spread
  toward its median by distance) met the photo's lighter chin 25 sRGB levels off it as a pale V, and the camera sees
  the throat just under the chin's outline, so the photo's under-chin shade lay across her throat as a thin line.
  `neck.SkinField` continues the photo's own colour (smoothed over FIELD_M) where it did not see, to the body's tone
  wherever the paint is not drawn, one sparse solve; the photo is worn only where the head's share is over
  PHOTO_KEPT (`neck.photo_kept`, `PhotoRead`'s `kept`); the paint's alpha is `neck.share` (the cotangent harmonic
  fill across the band). body.json's `join_turns_deg_p50_p90` against `join_turns_rest_deg_p50_p90` measures the
  ring; look at the throat under the chin from the front at full size. The chin: the head model's skin under a's chin
  lies 30 mm under SOMA's jaw ring at the throat, and the ring held where the similarities started it kept the skin
  under the chin off it, so the menton's pull drew the chin to a point over a shelf (from the front a V with a spike, 14
  mm shallower than the model's U; the coordinator's sheet, 2026-12-06). `neck.jaw_places` holds each jaw ring point
  the model's skin faces down under (within JAW_DROP_M) on that skin: a's outline a U at 231 mm under the crown, the
  model's 238.
  **The field continues what the head wears** (#223, 12-16, owner on a's film: "her colour, broke here a bit", a
  line across her throat under the chin, the same on b and c). Under the chin the photo never sees, so the head wears
  its model's own paint lifted, and the field made from the photo alone met it where the kept share fades out (4 to
  11 mm high) 5 L lighter on a and up to 15 L off on c (p90); on b the beard's even shade stopped at SOMA's beard
  zone, 10 L under the skin beside it in one row. `body.worn_field` makes the field from what each point's bare skin
  wears (the photo where it saw, the lifted paint where it did not; never hair, scalp or beard) by its kept share, and
  the beard's paint eases in over BEARD_EDGE_M from the zone's edge (`body.eased_in`). Read the join's colour without
  a render: raster the body's paint.png on its neck from the front and three-quarters, unlit, its difference from the
  skin's median times five.
  **Under the mouth the person's own skin, on the smoothed head** (#223, 12-16, c's sheet: her chin's and jaw's
  underside torn and blotchy, a pale nub under her jaw on her left, a dark ragged patch on her neck under the ear).
  The close-up never sees the skin under the mouth it does not see (the chin's and jaw's undersides, the neck's sides
  under the ears), and there the head wore TRELLIS.2's own paint lifted: lit from over the head and pressed by its
  collar and scarf, c's ran L 58 to 81 (p10 to p90) against her own skin's 67 to 69, pale gloss and her scarf's green;
  the nub is that gloss (no point there lies 1 mm off its smoothed surface), the side patch TRELLIS.2's skin there
  edged in its hair's dark. The pull onto the head model's own skin laid her chin's underside on TRELLIS.2's folds
  where its turtleneck pressed it, and her menton was found in the crease where her chin meets that collar: pinned
  there, a pit 7.8 mm deep in her chin. Under the mouth (`body.under_mouth`, none over JAW_UNDER_EYES, eased in
  over MOUTH_EASE_M under it) skin the photo did not see wears the person's own skin (`PhotoRead.jaw_at` in
  `body.paint_read`); the jaw's underside (under the mouth and facing down, `head_fit.jaw_underside`) is pulled onto
  the smoothed skin, the registration's target (`pulled_on`'s `jaw` and `smooth`), and the menton's place is laid on
  that skin (`head_fit.menton_smoothed`). Withheld from the pull instead, the underside stood where the
  registration left it, 3 to 8 mm off the head model, and the pinned menton hung under it as a drip. Over the mouth the
  face keeps a28's reading (the head model's paint lifted under the photo): laid over the person's own skin there, a's
  likeness fell from 0.46 to 0.30 (face68). Read it without a render: raster paint.png unlit from 60 degrees under the
  chin, and each point's lie off its surface smoothed over 8 rounds.
  **The likeness through the body** (#223 face, 2026-12-15, b; measured with the diagnosis' chain: head10 baked onto the
  body's texture or the body's own paint under the head model's non-skin pieces, one front camera and light, ArcFace
  buffalo_l against the close-up: the head model's own skin in that camera 0.377, SOMA and the bake 0.243, SOMA and the
  body's paint 0.212). The head model's skin stood outside SOMA's by 5.2 mm (median, 8.1 at p90) over the chin band
  (1.58 to 1.62 m) and 2.0 mm from 1.62 to 1.66 m, and the registration was not the cause: at `fine_laid`'s end the chin
  lay 0.1 mm off it, the under-chin 0.2, the jaw's sides 0.0. `beard_inset` took it in: 150 rounds of neighbours' means
  keep under 0.6% of a 5 cm wave and shrank the chin and jaw with the beard's lumps (4.5 of the 5.2 mm). It lays the
  skin smooth by Taubin's filter now (`head_fit.smoothed`, the target's own): the chin band 0.9 mm, 1.62 to 1.66 m 0.3,
  the shelf under the chin gone. What is left is the set-in itself (BEARD_INSET_M where the skin faces away from the
  front: under the chin 2.5 mm, the jaw's sides 1.6), kept as the strands' room. The likeness did not move with the
  shape (SOMA and the bake 0.242). Open: the ears. SOMA's lie on the head model's skin (0.1 mm at the median) but are
  smaller, the head model's outer ears 1.5 cm past them (13.2 mm at p90). That is why the hair hides b's ears in
  blender_body's renders (2026-12-16, in the body's metres, from 3 cm under the eyes to 1 cm over them): the
  strands lie as on the head model (122 of 217106 within 6 mm of its ears), their widest 0.091 to 0.101 m off the
  middle, the head model's ears 0.102, SOMA's 0.087 to 0.089. On the head model itself the ears clear the hair by 1 to
  2 mm, where the photo's stand some 10% of their width past it. Tried, measured and reverted: the pull matched
  both ways (each skin point within PULL_REACH counting toward its nearest SOMA point, the pair's middle the target):
  the ears' p90 13.2 to 12.5 mm and the under-chin 0.2 to 0.0, but the join's turns rose from 13.2 and 30.1 degrees
  (median, p90) to 16.9 and 35.0, the likeness 0.241. SOMA's eyes there read wide, white under the iris, and the
  head model's skin kept within 2.7 cm of each eye lifted it to 0.279: the chain's own fault, not the body's (2026-12-16,
  Blender's rays per pixel): it laid the head's pieces and baked its colour at the bind (head_to_rig) on a body Blender
  had posed at the standing clip's first frame, its head 4.5 mm back and 4.8 mm down, so SOMA's lids sat under the eyes
  (front rays at the bind: the openings match, 118 and 123 mm2 against the head's 131 and 144). With the body at its rest
  as blender_body lays them (`pose_position` REST): SOMA and the bake 0.402, above the head model's own skin's 0.377; no
  likeness is lost through SOMA's shape. A diagnosis chain sets the armature to its rest before laying anything by
  head_to_rig. The
  lips keep their paint under a beard (`beard_painted`, `beard_unseen`): the beard's share smoothed over BEARD_ROUNDS
  reached across them and laid them in the even shade; the beard's paint is taken only where the photo's face texture
  is not worn (by the lips alone, `mouth_held`, the skin under the lower lip wore the texture's pale fill where the
  photo saw beard, a pale patch; and the photo's own beard lay in the even shade, below). SOMA and the body's paint 0.212 to 0.222, the join's turns
  unchanged (13.2 and 30.1 degrees, the rest's 5.5 and 23.4), turned faces 3006 as before. At the rest SOMA and the body's
  paint read 0.223: the chain draws no strands, so the paint's even shade under the beard stands bare (the open gap
  is the beard and its strands, judged in blender_body's renders, never the chain's). **The paint loses no likeness**
  (2026-12-16, each part of `painted_body` switched off alone on its captured arguments, rendered in the chain at the
  rest, ArcFace against the photo and the close-up, CIELAB on the face against the bake): c (no beard, her hair step
  run again) bake 0.413 and 0.467, the body's paint 0.419 and 0.449, under `one_skin` 0.454 and 0.481 (11-29's 0.484),
  median dE 1.5; the hairline, the mirror reads and the kept share move it under 0.01. On b the whole gap is the
  beard's: its paint off 0.223 to 0.334, and the photo by its alpha alone (not by skin.npz's front, as the head model's
  own skin material wears it) 0.388; the mirror reads 0.02. **The beard in blender_body's
  renders** (2026-12-16, b's face_front close-up from a body made at 4a2bd60f3, ArcFace against the photo and the
  close-up; the route's 12-15 close_head 0.146 and 0.137, 11-29's 0.484 and 0.440): with its strands 0.160 and 0.158,
  without 0.142 and 0.166. Two faults. The hair step rooted the beard over his mouth: `under_jaw` took every face
  facing down near the beard as the jaw's underside, half his lumpy lips' faces among them, and `labels.settled` closed
  the lips into the beard (96% of the faces the photo sees bare between them); the underside now lies under the jaw
  line (`beard.jaw_line`, JAW_LINE_M), 0.3% of them stay, the strands 34332 to 23895 (11-29's 22669): 0.210 and 0.236.
  And the paint laid the photo's own beard in the even shade (`under_beard`); worn as the photo (`beard_unseen`), the
  even shade only where the photo is not worn: 0.283 and 0.270, without strands 0.290 (on 4a2bd60f3's strands). Open:
  the strands draw the beard 5 b* yellower than the photo's (CIELAB on the photo's beard, median dE 19 under the park's
  light), and the eyes and upper face (11-29's head model skin) are the rest of the gap. c's 12-15 route close-up (0.392) carried the scalp patch in her nose
  below. c's flat brown patch on her nose
  tip (12-15) was the hair step's scalp: directions from the head's middle through openings in her model's lower face (2 to 8 cm under the eyes) met nothing
  and counted as the hair's hole, so the patch (and its seam) stood inside her nose, 1.5 mm under SOMA's skin there
  (itself 3 mm inside the model's nose), and the paint's bake along the normal read the scalp's colour first
  (`scalp.scalp_patch`: nothing in front, past BEHIND, is no hole, as for the roots; her patch 216 points in the face
  to 0; as many roots, the scalp under the hair moved up to 7 mm, 3.8 at p99, b's 1.5, its skull fit no longer reading
  the face). The hair step must be run again for a, b and c to take it.
  **A sewn garment on it** (`blender_garment.py`, blender_body.py's optional last argument; step 2b; several garments
  worn together from its folder's garments.json, each with its construction's relief as a bump, step 2c): the pattern's
  panels as one mesh laid every drawn frame at the Newton run's cloth (`blender_cloth.at`'s garments), in the panels'
  own atlas (the check woven in the grain from the garment's own picture: projected off the TRELLIS.2 model, worn
  over a hoodie with its own folds, the check bent into camouflage) under the library fabric's tile (its light and
  dark, normal, roughness) and a nap's sheen tinted by the cloth's own colour; the film is the run's own frames, with
  close-ups of the hem, armpits, cuffs and chest. The arms are turned out at the shoulders as the run turned them
  (`arms_out`, the run's `arms_out_deg`): hanging 2 mm off his thighs below the armpit, his hands crushed the jacket
  between them as the arms came down from the A-pose, and it tore at the armhole and slid off his shoulder.
- **The hair layer on the one skin** (#223 layer 3, 2026-12-01; the painted cap drew a helmet): body.py takes the
  hair step's groom from the folder beside the head's (`groom_of`: `<made>/hair` beside `<made>/head`), bares the
  head as the step left it (`bared_head`: the faces kept.glb lacks are hair, the step's moved points, its scalp and
  neck tube in the head's units) and registers SOMA's head on its skin faces alone (never the hair or the step's scalp
  patch: a bob's runs inside the jaw and drew the chin 1.3 cm in). The paint is still read off the head's own
  places, the scalp wearing the step's scalp colour (skin darkened toward the hair at full roots) in the hair's finish
  (no oil, no light under the skin: in the skin's, a white bob's crown showed red lines). A man's beard faces stay the
  head's (laid on the step's smoothed beard, the paint read there drew pale radial streaks): `blender_body.beard_rooted`
  moves each beard strand whole so its root lies on the skin along its way (half buried they drew as black blots). The strands are
  `blender_sheet.strand_pieces` riding the Head (score_lib's `hair_strands_ash_brown` fitted by `fibre.py`), and at
  every drawn frame the head hair is laid on and over the worn garments and the skin under its roots
  (`blender_body.hair_over`, `over_cloth`, the design's fallback). **The hair swings** in the walking film
  (`swing.py`, #223 hairswing, 2026-12-02): the numpy run below swings it as one shell (hair10, 2026-12-04, judged on renders_a21's film: one affine map of the
head explains a median 68% of the long guides' tip moves, tips move 0.3 cm about their mean pose over 40 frames, the
uniform hold spring pulls every point to the head-carried groom). **The Newton rod route** (`hair_swing.py`, run
locally on this PC's card or a newton-mj4 pod) is its replacement under test: each guide a `newton.Rod` (capsules
joined by ROD joints that resist stretch, bend and twist) on SolverVBD, its first segment kinematic on the head; a
joint's bending the lock's cited stiffness or the weight past it over HELD_RAD (`swing.held_bending`: a lock's own
EI sags a 30 cm lock flat), twist bending over 1 + Poisson; the rest made sag-free by a fixed point on Newton itself
with gravity raised over the rounds and no surface met (`sag_freed`); the skin (clustered to 6 mm: the dense skin
crashed the mesh mid phase) and the named garments its contact meshes, a lock the groom laid through a garment
(`swing.crossing`) meeting the skin alone; guides that turn back over HOOK_DEG simulated up to the turn
(`swing.unhooked`: 57% of guides end in a hairpin curled back into the volume, the groom's cut-shell outline, and a
rod there goes chaotic). Every mass, stiffness and drag is scaled by SCALED (milligram segments fell under the
solver's floors), contacts are looked for GAP_M out (Newton's 0.1 m default overflowed the mid phase and dropped
contacts) with CONTACTS_A_BODY room. Every 8th guide, 40 frames: shell share 0.16, tips 0.7 cm median and 3.1 cm p95
about their mean pose, stretch p99 0.2% (most 8.7%), sag-free drift 1.1 cm p95 without contacts and 3.8 cm with them
(locks the groom laid inside the puffer's 15 mm clearance pushed out; 31 of 406 guides over 5 cm, a few pop out as
straight strays). **Stray locks** (#223 hair26, 2026-12-05; the full run's lock standing off her temple, 17 cm off its
groom, 48.9 cm the worst): a lock combed up off the scalp is held as hard as one laid sideways (`held_bending` adds
the weight's rise over each joint: its moment alone is nothing when the weight acts along the lock, and it fell over
in the settle); the groom is laid on the skin and garments before the settle (`swing.laid_on`: locks in the puffer's
clearance or through it, and front locks groomed 2 to 13 mm into the cheek, were pushed out and turned whole; a laid
step never turns back past HOOK_DEG, `swing.turned_at_most`: c's locks groomed through her scarf were laid as
hairpins, 1401 of 3457 guides over 120 degrees, and the rods round them settled to NaN, #223 2026-12-12); a
lock settled to NaN keeps its rest that round (`sag_freed`); a short guide rides the head (`swing.head_carried`; held
at the first frame's place it drifted 6.3 cm off the walking head). Every 8th guide, 40 frames, two subsets: every
lock within 3 cm of its laid start at frame 0 and through the walk (6.4 cm p95 and 31 cm most before), shell share
0.24 and 0.31. Open until the whole groom's 96 frames are run and drawn: at full density the locks' contacts overflow
Newton's buffers (4.7M against 2.38M, 898 a capsule against CONTACTS_A_BODY's 512). **Its numpy run is the one drawn so far** (`python -m tools.characters.generated.swing <body> <groom>
  <led_in.npz> <run.npz> <out> puffer=0.015 tee=0.004`, a python pod; #223 head8, 2026-12-04): the guides swung by
  `swung` through the run's Head (`groom_frames`), kept off the skin and the named garments' sheets by `kept_off`
  (each point held only from the side it came within reach on; a push moves a point but never sets its speed), the
  offsets to swing.npz; a render follows them per drawn frame by
  `swing.strands_swung`. On the stairwell woman's 70 walk frames (every 4th guide): swing p95 1.9 cm, jitter p99
  6 mm, stretch p99 0.2%, 7 of 811 guides over 8 cm (the long locks on the puffer's shoulders), one 8 cm lock
  held against the collar stretched 160%. **A lock's hair moves together** (#223 hair, 2026-12-16, owner on a's film:
  "hair moves as individual strands", one lock bouncing alone): a render strand followed its three nearest guides by
  inverse distance, most of its weight on the guide by its root, so neighbouring strands of one lock followed different
  guides; and the rods meet each other only as capsules 7 mm apart, so a free tip at the hair's outside whipped alone
  (a's guide tips up to 5 cm in a frame against their six nearest's 1 cm; at those whips the tip lay farther from every
  other guide, 5.6 mm against 2.2, and from the puffer, 3% within 2 cm against 9% at random: no contact). Each strand
  now follows its lock's guides (`swing.weights_of`, `lock_weights`: LOCK_GUIDES nearest by root and way out, weighed
  by a Gaussian of hair.py's lock reach, LOCK_M) and each guide moves as its lock does (`swing.locked`, the same
  weights among the guides: the hair-on-hair friction the rods lack, Petrovic et al. 2005's smoothed hair velocity),
  at render time, so a kept swing.npz takes it with no new rods run. `swing.lock_jumps` measures it: a strand's tip's
  step a frame past the mean step of the strands rooted within LOCK_M of it. On 20000 strands of each kept swing.npz
  through the whole walk (p99, most, strands ever over 5 mm; before, then after): a 4.4 / 30.6 mm / 2159, then 2.2 /
  11.0 / 320; b 4.5 / 22.5 / 3273, then 1.8 / 9.9 / 245; c 4.7 / 24.4 / 4632, then 2.2 / 9.1 / 414; the strands
  following their lock without locking the guides kept two thirds more over 5 mm. It costs the render 7 s a frame on
  a's 246k strands. Only the film swings: the stills still ride
  the Head (they have no history). Judge the hair at 256 samples undenoised: denoised at 16
  the strands read as clay. Quick look: `blender_body.py ... <garment folder | none> preview` with
  PREVIEW_CLOSE=face_front,face_three_quarter,face_side,face_back (PREVIEW_DENOISE=0 for strands as drawn).
- **The hands** (`hands.py`, run by body.py, drawn by `blender_body.hand_detail`; #223, 2026-12-01: the hoodie man's
  hands read as a mannequin's, one straight-fingered slab, smooth and waxy). The clips rig has no finger joints, so
  the fingers are bent in the body's bind and ride the Hand joint through every clip: SOMA's own template rig
  (`SOMA_template_rig.usda`, its finger joints and skin weights on the same mid points) gives each joint, carried onto
  the fitted body by the similarity of the points round it (`joints_on`), and each knuckle is turned by what it lacks
  of its RELAXED bend toward the palm (`flexion`, read about the finger's own axis: SOMA's rest already bends the
  middle knuckles 15 to 30 degrees and the index's knuckle in the palm 1), each finger a little more than the one
  before, the index 26, 32 and 24 degrees; the thumb is turned at its base so its tip points beside the index's middle
  bone, THUMB_GAP of the index's length out and PALM_SHARE of that toward the palm (`thumb_rested`); one hand
  SIDE_SHARE as bent as the other (`relaxed`). Round 2 (2026-12-01, the coordinator's full-size judgment: "the index
  hangs straight down while the other fingers curl hard behind it"): the straight digit was SOMA's thumb, 4.6 cm off
  the index in front of the hand, bent 16 degrees, while CURL added on SOMA's own bend put the ring's and little
  finger's middle knuckles at 61 and 55. Look at the hand from the front, its back and behind, standing and walking. body.npz carries the hands' fields (`fields`: the place along the end bone, which way a point faces,
  its distance to the nearest knuckle; the knuckles' and tips' redness, finger and hand shares), matched onto the
  imported points by place (`hand_fields`), linear over a face so the shader's thresholds draw crisp edges: the nail
  (its own tint, a paler free edge, glossier, less light under it, a small rise), the cuticle, redder knuckles and
  tips, broken wrinkles over the knuckles' backs, flexion creases and faint palm lines, soft veins on the back. The
  numbers are the skin finish's `hands` (`../face/finishes.py`); until score_lib takes the finishes in again its
  record has none and blender_body reads them off finishes.py as data (`library_hands`). The face and paint are
  unchanged to the byte. Quick look without strands (they take over 10 GB): blender_body's preview with
  `hair_dressed` stubbed and the hand close-ups, 64 samples denoised, some 30 s.
- **Ready-made garments** (`worn.py`, simulated by `../garments/inside/worn.py`, drawn by `blender_worn.py` through
  blender_body.py's garment folder when it holds worn.json; #223 step 2e, 2026-11-30; owner of the GarmentCode
  jackets: "it needs to be scaled and fit properly, also be complete, i feel like it misses details"): each garment's
  own TRELLIS.2 model as placed on the full-person model is the garment, worn as cloth, no pattern. Carried into the
  body's frame by body.py's stand (step 2b's similarity); one layer of cloth that cannot have a slit (#223 step 2f,
  2026-11-30: taken off the two-walled shell straight, the jacket's sim mesh had 11 m of slit rims, its strips drifted
  apart and tore the placket): the shell closed first (`closed_shell`, marching cubes 7 mm off it on a 4 mm grid),
  its outer side kept (`outer_side`, the skin's normal against the bind or the sleeve-posed body, whichever opens it
  along the shorter rims; small patches of either side given to the other), so the jacket opens only at its front,
  hem, collar and cuffs; thinned, remeshed a piece at a time at 12 mm and laid back onto the model (`onto_model`); a
  sleeve held at another angle than the arm (the hoodie's own picture: 7.5 degrees lower) carried onto it by
  skinning (`unposed`: the arm pose that sets the arm inside the sleeve, the posed body's weights smoothed over the
  cloth, faces stretched past STRETCH_MOST cut); cleared 4 mm off the skin and the inner garment laid under the outer
  along the skin's normals, a hood out over the jacket's back kept over it (`hood_band`), every move a smooth sparse
  solve over the cloth and the cloth lying near it (`spread`: pushed neighbour to neighbour, the fused underarms and
  cuffs stretched up to 15 times; joined through the mesh alone, the jacket's flaps and collar were folded through
  it at 3112 points). The SOMA arm is 11 cm shorter than the full-person model's, so each sleeve is drawn in along it
  to end SLEEVE_PAST_M (2.5 cm) past the wrist (`sleeves_to_wrists`; at 1 cm the run settled the cuff's rim at the
  joint, its near side 2.5 cm short, and the walk showed a bare wrist; at 3.5 cm the hoodie tore at its armpit; an under-garment's inside the outer cuff), and
  given the photo's sleeve width (`fit ... jacket=<glb>=<matrix>=0.10`) set round the arm's middle and drawn in to it
  (`sleeves_slimmed`: the jacket's forearm hung 5 cm off the arm, 13.5 cm across at the elbow against the photo's
  some 10), never nearer the skin than 5 mm a layer. The run's rest is the fitted shape (Newton reads each triangle's
  and hinge's rest off its points), nothing held: rested at the cut before the fit's pushes, the settled cloth kept
  edges up to 9.5 times their rest where it had been pushed and blew up in the settle or the turn (round 1,
  2026-11-30). VBD's self contact is off: on, it pushed apart the model's own layers lying within its gap (a flap on
  its pocket, a collar's fold) and threw the jacket off his shoulders into a heap within a second, capped or not;
  the garments keep their order by a projection each substep instead (`../garments/inside/worn.py` `Layer`: the
  jacket RUN_GAP_M out from the hoodie's drawn model, the hood out from the jacket's). Each sim surface carries its
  model's drawn depth (`drawn_depth`, the deepest wall within 15 mm under it: the hoodie's inner wall 2.5 to 8 mm,
  the jacket's lining 4.5 to 13.6 mm; #223 step 2g) and the drawn model is moved that much further out
  (`drawn_out`, `<name>_drawn.glb`; moving the surface deform's binding in instead drew the cloth in spikes), so its
  inner wall lies on the sim surface and the fit's GAP_M is between drawn cloth: on the outer walls, the drawn
  jacket's inner wall took up the run's 4 mm and the hoodie showed through it in white patches. The run keeps that
  depth only under a lying hood (kept between the garments, its projection fought the hold: 1200 to 2100 crossings
  and a blow-up in 20 frames). The
  sleeves are slimmed to the photo's width less twice that depth. A hood lying out over the jacket meets its collar
  half way up (TRELLIS.2's hood folds out 2.5 cm over the neck joint, the collar stands 8 cm): the collar stands as
  its model stands it, never turned for the hood (b's photo: his collar stands round his hood's foot; turned, his
  jacket sank 2 cm in the lead-in), and only the hood's part over its own fold round the neck (`fold_line`) less
  2 cm lies out over the jacket (`over_collar`; laid out from the neck joint up all round, his carry pushed the
  hood's foot at his shoulders out through the collar and his hoodie's fit turned 435 faces over, 12-18): the rest
  comes up inside the jacket as the body does (laid out down to
  the drape's foot, 8 cm under the neck joint as TRELLIS.2 joins it, b's sheets crossed 393 times along it), and
  the jacket's sheet ends a shell grid step under its top edge there (`layered.over_top`: made over the hood rising
  out of its collar, it climbed over it to the line where the hood lies out and crossed it 312 times).
  A shortened outer sleeve's last CUFF_M moves whole
  (pressed with the sleeve, the drawn cuff crumpled). Small sim pieces (drawstrings, flaps,
  buttons) are dropped from the cloth (`main_cloth`: alone they hung on nothing and fell); their drawn detail rides
  the cloth with the model. Each garment is held as the cloth code holds one (`held`, cloth_tether's max
  distance: within 1.5 cm of its skinned place at the yoke to 3 cm on the jacket, 1.5 cm on the hoodie under it;
  nothing pinned): free, the jacket fell to the floor and its sleeves stretched into poles (r7). The hoodie under the
  jacket is held by the jacket's own weights where the jacket covers it (`under_hold`): each with its own, their
  skinned places crossed at 407 points in the walk before any cloth moved. Nothing is cut or left undrawn (round 3
  left two thirds of the hoodie's faces undrawn so it could not show through; hiding faces is not a fix). **The model
  is drawn by its own skinning, never by surface deform** (#223 step 2h; three rounds of Blender's surface deform drew
  spikes, shards, ruffled fronts or a pole off the shoulder, however it was bound): `drawing_of` reads each model
  point's place on the sim as carried, gives it the fit's move there (averaged over its welded neighbours, so a thin
  piece and the turned collar ride what they lie on) and the sim's skin weights; `blender_worn.followed` draws it each
  frame at its own skinning plus the run's cloth offset off its skinned place, smoothed over the sim mesh
  (FOLLOW_ROUNDS, some 5 cm): the swing and sag, never the small crumples. Each garment under another takes the outer
  one's offset where it lies within FOLLOW_OUTER_NEAR_M of it (`outer_followed`; smoothed apart, the hoodie came
  through the jacket's front in the walk) and its drawn points are laid under the outer sim at rest (`kept_under`: the
  hoodie's drawstring hung over the jacket's front). **The body's skin under the garments is left undrawn**
  (`skin_covered`, through worn.json's `hide_body`, as under the shoes; #223 step 2i): a ray out along its normal at
  the bind meets a drawn model within COVER_REACH_M and no bare skin lies within BARE_KEEP_M. Drawn, the body's
  skinning bulged it 0 to 5 mm through the drawn jacket and hoodie at the shoulder, under the arm and at the waist in
  the walk (measured by casting the film camera's rays through the Blender scene: the garment lay just behind the
  skin seen); beside the bare skin it stays, so a cuff or neckline riding up shows skin, never a hole. Read against
  the sim's rims instead, the hoodie's armpit cuts (`unposed`) kept the skin under the arm. The run turns the arms out so the hands never crush the cloth;
  the drawing turns them back in (`worn draw --arms-in`, `drawn_frames`' `skinning` against the run's
  `cloth_skinning`), so they hang as the clip holds them, the offset read against the run's own pose. Its paint's
  dark specks shorter than SPECK_M are lifted and its broad shading divided out first (`shading_flattened`:
  TRELLIS.2's flannel read blotchy and dirty; lowering the contrast instead lost the check). Its paint is toned onto the photo garment in CIELAB (`toned_paint`, one median move, its lightness spread
  widened toward the photo's at most twice: the jacket's plaid drew 22 to 30 L against the photo's 12 to 31; the
  photo's mask read 25 px in from its edge), the
  library fabric's normal laid on its atlas scaled to metres, the nap's sheen tinted by the paint.
  Run: `python -m tools.characters.generated.worn fit <body.npz> <fit> hoodie=<placed glb>=<target npz> jacket=...`
  (body.npz from step 2c's body_frames at the A-pose bind; 5 to 10 min, under 6 GB), `... worn job <body.npz> <fit>
  <job.json> hoodie=jersey jacket=flannel`, the job on the cluster (`tools/cloud/people_cloud.py`, engine newton,
  script `../garments/inside/worn.py`), `... worn draw <body.npz> <body.json> <fit> <run.npz> <folder> <name>=<photo>=
  <mask>=<fabric>=<sheen> ...`, then blender_body.py with that folder.
- **Drawing what the run solved** (#223 foundation step 3, 2026-12-01; the garment plan's decisive free test): `worn
  sheet <drawn folder> <body.npz> <body.json> <run.npz> <out> <name>=<thickness m> ...` makes blender_worn's folder
  draw each named garment as the run's own single-layer sheet (`sheet_folder`: the sim's keys alone, a flat colour off
  the photo's median, the body in the run's own arms-out pose, no `--arms-in`); `blender_worn.sheet_made` solidifies
  it about its middle (offset 0, rim on, even offset off) and then subdivides it once, the back on its own darker
  material. **Solidify first** (#223 wire59): subdivided first, an open edge's points (in 3 and 4 triangles in turn)
  took swinging normals and the rim offset along them drew a sawtooth one sim edge long down a's open puffer front
  and hem; a creased open edge drew the teeth again, so no edge is creased and the rim rounds over the thickness.
  Measured on the hoodie man, a and c (standing and walk frames 10/30/50, at a provisional 2 mm, the puffer and scarf
  3): the stack is the set thickness (p50 2.00 and 3.00 mm, 94 to 100% of rays within 0.3 mm; the model route's 9 to
  16 mm) and no surface is open (0 m; the puffer's model +17 m). The drawing adds crossings only where the sim folds
  sharper than the cloth's thickness allows (most at edges turning past 90 degrees: the jacket's 145 to 165 degrees
  median, its sim non-orientable at 46 edges) and at hems: the sim's own, for the run's fix. A 0.4 mm rim bevel at
  60 degrees caught those folds too, opened 0.7 to 1.9 m of surface and doubled the added crossings: no bevel.
- **The pattern route on the full-look body** (#223 wire58, 2026-12-06: its drape was drawn only in the plain-colour
  drape check, the body renders were bare): `worn pattern <body frames npz> <body.json> <drape.npz> <out>
  <name>=<pattern record>=<library fabric folder>=<sheen>=<thickness m>[=<r,g,b>] ... [--shoes ...]` writes
  blender_worn's folder (`pattern_folder`): each garment the run's own sheet (`pattern_sheet`: sewn at the bind, its
  faces checked against the record's), drawn per frame at the run's points (`sheet_made`), wearing the library fabric
  tile laid on its panels' flat places in metres (`fabric_flat_m`, `sheet_fabric_material`), a grey fabric tinted to
  the colour given; `--details <outfit.json>=<score_lib folder>` also lays each garment's construction marks its
  outfit entry names (`../garments/details.py`: seams, hems, pockets, fly, loops, rivets, wear fades; score_lib
  decals) on its panels (`pattern_marks`), drawn as `<name>_marks` (`blender_worn.marks_made`); then blender_body.py
  with that folder. **A person's denim is fitted through the route that draws it** (#223 wire59): a's record was
  carried through the bound route's render, which kept 40 to 62% of the tile's 0.5 to 4 mm contrast, so the fit raised
  it some 2 times; the pattern route draws the tile at its real size and keeps 77 to 90%, and the jeans drew as
  speckled felt (2 mm band 1.49 L on the shins, the photo's 1.10). Refitted on the pattern route's render. The drape must be the body's own: its frames npz is the
  one the drape ran on, made from the same body.glb. TWIN=<capture.json> lights blender_body in the photo twin
  (`../whole/twin.py`) instead of the park. **A puffer's loft and zips** (#223 wire60: the pattern route's single-cloth
  drape drew a's puffer a flat shirt jacket; the two-cloth quilted drape is out of the route): `--quilt
  <name>=<quilt json>=<score_lib folder>` draws that garment as a28's bound route did, on the drape's own surface
  (`quilted_written`): its stitch lines at the photo's shares (`sheet_bound quilt`'s json) laid straight on each quilted
  panel at the heights it was sewn at (`quilt_panels`), its sheet cut finer by Loop's rule (`subdivided`, `loop_rows`:
  cut at its edges' middles the loft lay on the drape's flat 15 mm triangles and its highlights broke into their
  facets, wire62) and its outer wall stood QUILT_RISE_SHARE of its channel out between the lines, a quarter round over
  QUILT_ROUND_SHARE of it (both read off her photo's sleeve silhouettes, `quilt_channel`) from each line and from its
  edges and seams to flat panels, its bound open edges the nylon's stack (`lofts_at`), its inner wall under, the two closed round its
  rims (`quilted_sheet`, drawn by `blender_worn.loft_made` without a solidify, subdivided once never to its limit
  surface: on its 276,624 triangles the limit surface took Blender to 33.4 GB, wire61); the library's zip teeth up each
  zipped panel's upright open edge and the pull at her left front's foot (`zip_lines`, `zip_pieces`, `pattern_zips`),
  dyed to the shell (marks' `dyed`). The drape, the physics, is untouched.
- **The women's clothes** (#223 wdress, 2026-12-01; a: a puffer, a tee, wide jeans, sneakers; c: a long coat, a cable
  scarf, a roll-neck, trousers, boots) go the same worn route, each garment its own TRELLIS.2 model. A garment the
  outer one hides but for a strip (the tee, the roll-neck) is placed on the body's own skin by its trunk and arms'
  weights, never on its few seen faces. A sleeve ending short of SHORT_SLEEVE_SHARE of the arm (the tee's) stays as
  it is (`sleeves_to_wrists` would draw it to the wrist). `worn fit ... --every` keeps each garment under every one
  worn over it, nearest first (`layer_pairs`; the run's `layers: every`, the drawing's `more_outer`): the roll-neck's
  sleeves lie under the coat's with the scarf between them only on the chest. Only a hood may lie out over the garment
  over it (`hooded`): a scarf at the back of the neck stays under the coat's collar. Paints are projected from the
  clean pictures and toned with `worn draw --contrast 1`. A fabric's surface.json may name `roughness_range` (the
  puffer's nylon and the shoes' leather are glossy) and `paint_bump` (the scarf's cables and the puffer's channels
  drawn as relief from the paint, PAINT_BUMP_M); their cloth rows are data/physics/cloth.json's `puffer_shell`,
  `melton`, `cable_knit` and `rib_knit` (Wang 2011's nearest measured, each gap named).
  Their full-person models stand wider and hold their arms otherwise than the women's bodies, so the fit takes opt-in
  flags the hoodie man does not use: `--sleeved` (a puffer's fat sleeves lie past ARM_COVER_M of 92% of the arm),
  `--hold-reach 0.05` (`under_hold` only within 5 cm: a tee's sides took a puffer sleeve's arm hold 11 cm out and
  tore), `--centre-legs` (`legs_centred`: each trouser leg moved onto the body's leg under the hip; the jeans stood 10
  cm out of her shins), `--as-placed` (the arm pose looked for within AS_PLACED_DEG: unbounded, the coat's wide side
  panels pulled it 25 degrees down) and `--weld` (`slits_welded`). The drawing takes `--arms-in` the body's
  `arms_out_deg`, as step 2i's did. A paint greyer than CHROMA_LEAST is toned by one shift. projected.py fits none
  of these garments (cameras 28 to 40 px off), so each keeps its TRELLIS.2 paint; the scarf's own model made its
  loop a flat ring, so the scarf is cut out of her full-person model by its labels (`worn piece`, `piece_of`), its
  faces painted unlike the piece (PIECE_COLOUR_OFF in CIELAB a, b: the coat's camel on 5600 of them) left out: they
  drew as orange flakes at the scarf's edge. **That piece is not worn as the scarf** (#223 scarf, 12-16): two strips
  stopping under her hair, no wrap, its sheet closed behind the neck as a flange over the coat's collar and 3.2 cm off
  it. `scarf.py` (the route's `wound_<name>` step, a record's `wound`: {under, collar}) makes it again as one closed
  rounded band along one line, up each end as the piece's ends lie, round the back of the neck with its top at the
  coat collar's, laid CLEAR_M on the roll-neck and skin and hung straight from the bust, the knit's build thick
  (FABRIC's cloth plus relief), its paint the piece's outermost wall read along its normal, at each row's own length
  on the line and between the piece's texels (`along_line`, `texels_read`: by nearest point and texel 86% of its rows
  were the row above's and the relief drew 5 mm steps), a texel off the band's median paint by PAINT_OFF taken from
  its row's own (`own_paint`: 1,347 texels of the roll-neck's navy drew black dashes along its edges). It is layered under the
  coat (her record's garment order), so the coat's sheet is made over it: sheet to model 6.4 / 10.3 mm (p50, p90).
  Round 2 (#223 wdress2): **trouser legs are centred before the sim mesh is read** (`--centre-legs` moves the placed
  model itself): read 10 cm off her shins, the shins stood through each leg's inner side, `outer_side` took it inside
  out there and the sim had a 17 to 23 cm slit up each inner hem; welding it closed the sim, but the drawn model,
  bound half to each lip, still opened. Each leg's inner side stays LEGS_APART_M off the middle (centred on legs
  20 cm apart her wide legs met, the closed shell joined them and the walk stretched them 22 times). The slit itself
  was TRELLIS.2's own geometry: its raw jeans fold each inner hem 2.5 to 3 cm in behind the front panel, drawn as a
  dark slit however the sim was closed, so a centred leg's folds under the knee deeper than LEG_FOLD_M inside its
  slice's outline are filled out to it (`legs_rounded`, both walls moved together). **A coat's arm pose is read off its sleeve alone** (`--by-sleeve`,
  `sleeve_alone`: the points reached over the cloth from the cuff within the arm's length; `arm_pose_by_sleeve`: the
  arm's bones down the sleeve's middle). Scored by the arm skin's distance to every coat point the side panels pulled
  it 25 degrees down; to the sleeve alone (or within AS_PLACED_DEG) the skin lay on the sleeve's wall at 0 and her
  forearm came out through it; down the middle it is -10 and -5 degrees. A roll-neck's own sleeves hanging at her sides
  are no sleeve to read this way (it hit -40): it keeps `arm_pose_of`. **A drawn face across a sleeve's cut is taken
  off** (`worn draw --separate puffer`, `across_cut`: its points' arm shares on the sim, read unaveraged, differ by
  over ARM_JUMP): `unposed` cut the puffer's sleeves off the webbing TRELLIS.2 fused under her arms, but the drawn
  webbing, bound half to the sleeve and half to the side, stretched between them and crumpled at her side and back in
  the walk. The webbing's drawn points lying over WEB_FAR_M off the cut sim (19000 of them, 3 to 8 cm under the arm)
  are laid on it (`webbing_laid`): bound to the side panel they still crumpled into a lump at her side and back.
  Opt-in: the hoodie man's jacket (no sim cut) has 942 such faces and his hoodie 411, where drawn points
  bind to the sleeve or the side by nearness alone. **A paint's chroma spread is never wider than the photo's**
  (`narrowing`): her chestnut boots were painted in brown and crimson patches and scaled as one the crimson came out
  at chroma 60 against the photo's 20 to 25; nor its hue spread, where it is over 1 / HUE_KEPT_LEAST times the
  photo's (drawn, the boots' hues still ran 14 to 46 degrees against the photo's 33 to 43; a plaid's own hues, the
  hoodie man's jacket's 0.9 of its photo's, are kept). **The hem is the model's** (#223 garment foundation step 7, `hem_target`, `fit --person
  <full-person glb>=<matrix>`): each leg's lowest point over the full-person model's sole on that side, scaled by the
  hip's height over the body's sole against over the model's, beside the drawn shoes' tops (`shoe_tops`, fit.json's
  `shoe_top_m`). The photo's hem read off the shoe mask (`photo_hem`, gone) took the hem for the boot's top wherever
  trousers cover the shoe, so hems worn over the boots came out ending at their top. The length comes out evenly from
  the hip to HEM_KEPT_OVER_KNEE_M over the knee and the leg under that moves up whole (`legs_lengthened`): drawn in
  under the knee, or its bottom 8 cm laid flat (`legs_hemmed`, gone), her trousers had no slack over the knee,
  stretched to 4 times rest as it bent, and rolled and tore at the ankle; the spare length breaks on the drawn shoe in
  the run (`shoes.in_body`, the ground plane). A hem run into the drawn shoe is laid onto it the shorter way, out a face
  that is not its sole or straight up through its top (`off_shoes`), and the trousers are never cleared down off the
  shod skin under the shoes' top (`cleared`'s and `layered`'s `up_under`): pushed out along the coarse shod skin's
  nearest normal, her hems went down through the soles to 1.3 cm under the floor. **A melton coat wears its tile's fibre heather** (fabrics.py's `melton_maps`, surface.json's
  `colour_mix`, `blender_worn.fibres_laid`): its smooth paint alone read as clay; its sheen is a wool's (0.8).
  A garment piece re-placed on the skin takes its span from the chain (`place_body`; the roll-neck to 9 cm under the
  hips, at 3 cm her waist showed). Previews render on the cluster (one L4 pod, about 8 minutes): this PC's 12 GB cap
  killed them after the first still. Open (round 2, judged at full size): a's puffer still crumples at her side and
  back as she walks and in the three-quarter view; laying its far webbing on the sim did not change it, so it is the
  side and back baffles crushed where the sleeve meets the side as the arm comes down; a thin crease (no opening) stays
  up each jeans inner hem; c's coat hem swings out behind her in the walk; her boots draw darker than the photo's
  cognac.
- **Garment pictures on the person's own mannequin** (`mannequin.py`; #223 garment foundation step 6, 2026-12-01):
  pictured in the person's A-pose ("the sleeves at the same angle as her arms", her A-pose crop as image 1) every
  sleeve came out on the side panel 13 to 32 cm under the armpit, TRELLIS.2 built that webbing and the fit cut it.
  The body's bind with each upper arm turned to 45 degrees from straight down (`posed_joints`), its head left off, is
  drawn orthographic front and back as a grey ghost (`draw`, numpy and PIL, under a minute, no card), framed on the
  part the garment covers at a ratio Nano Banana Pro draws; the request (`wording`) takes the mannequin as image 1 and
  the photo's garment as image 2 for colour and detail only, the front closed, no lining, trousers without shoes. The
  picture keeps the pose but not the framing (the jacket came back 0.8 times as large and to one side), so the cut-out
  (`cut`, vendor image-to-3dlab's BiRefNet-lite: `uv run --no-project -p 3.12 --with rembg==2.0.88 --with
  onnxruntime==1.32.0 --with pillow --with numpy --with scipy --with trimesh python -m ... cut`) is laid back on the
  mannequin by its overlap with it grown by the garment's EASE_M (trousers by their upper LOWER_SHARE: whole, wide
  jeans were laid 14 cm low); a top's resting outline and its sleeves' axes were tried and do not hold the scale.
  Free gates (`gate`): laid (overlap LAID_LEAST), colour in CIELAB a*b* only (the photos are shot darker: the old
  accepted pictures read 7 to 9 dE off by lightness alone, and the worn route tones lightness), the gap between
  sleeve and side opening within GAP_OPEN_M of the armpit of the mannequin grown by the garment's ease (cloth eased by
  e parts 2.6 e under the bare armpit: every clean picture parted 5.6 to 7.1 cm under it) and GAP_WIDE_M wide
  GAP_LOW_M under it, the sleeve within ANGLE_DEG of 45, hem and sleeve ends within FIT_M of the old on-person model
  measured from the same joints (`old_measures`; both the photo's own sleeves to the knuckles, drawn in by the fit).
  Then a look at full size beside the photo. `model` lays the TRELLIS.2 model on the cut-out's place and measures it
  the same way; `place` writes the matrix carrying it into the body's bind for `worn fit` (`laid_matrix`, its depth
  set on the mannequin's trunk, `depth_shift`: the picture holds none), and `worn fit --inputs-only` stops at
  fit_inputs.npz so the fit runs on a card pod. Run: `python -m tools.characters.generated.mannequin draw <body.npz>
  <item> <frame>`, `ask <frame>
  <item> front <photo masked png> <out png>` (paid, about EUR 0.12; `--front` for a back view), `cut`, `gate <frame>
  <item> <cut-out> <photo masked> <body.npz> <placed glb> <matrix npz>`, `model ... <model glb> ...`. Round 1 (judged
  at full size): the jacket passes; the hoodie and coat fail only on sleeve or hem length against the old models
  (6.5 and 8 cm), the puffer and roll-neck do not lie on the mannequin (a puffer's sleeves drawn at about 33 degrees),
  the tee comes back long; trousers are drawn to the floor without shoes (5 to 14 cm under the old breaks over the
  shoes), so they and the scarf keep their old models. Round 2 (r5): two gates misjudged. The armpit is now lowered
  to where the garment's own side meets its sleeve (`side_standoff`, `garment_armpit`; webbing counted past that
  side): the man's boxy jacket side hung 3 to 4 cm past the 2.5 cm ease and its clean TRELLIS.2 model read as fused
  3.7 cm under the armpit (now 0.6 and 1.3 cm, webbing 9.9 cm2). A long sleeve's length is judged from the fit's goal
  (wrist and SLEEVE_PAST_M, where `worn.sleeves_to_wrists` ends it anyway) to the old sleeve, a tee's against the old
  alone (`fit_off`): the hoodie's cuffs drawn at the wrist as asked failed as 6.5 cm short of the old knuckle-length
  sleeve, and the roll-neck's old sleeve hanging under the coat (0.50 m) asked for sleeves short of the wrist. The
  wording asks the hands wholly bare, the puffer's and roll-neck's cuffs at the wrist, the coat just below the knee
  (its old hem 8 cm under the knee joint) and the tee's short sleeves standing out on the top third of the arm.
  Round 3 (#223 mannequin3, 2026-12-02): **the mannequin is dressed and kept, then keyed off.** Asked to draw the
  garment on the grey mannequin and leave the mannequin out (a ghost picture), Nano Banana Pro drew a stock product
  shot whatever image 1 held, twice each: the puffer's, tee's and roll-neck's sleeves hanging by the side (the puffer
  laid entirely off), the scarf a flat strip with no loop. Image 1 is now the mannequin in flat KEY magenta
  (`keyed_mannequin`, its shading kept), the request edits it (`WORN`: dress THIS mannequin, keep its pose, place, size
  and framing, its uncovered neck, hands and legs magenta; a scarf wrapped round its neck, never laid flat); `ask`
  keeps the key's mask beside the picture (`key_mask`, `<stem>_key.png`: the magenta hue band, a patch under
  KEY_LEAST_SHARE a reflection) and `cut` takes the mannequin, its fringe and the matte's soft edge round it off the
  cut-out (`key_removed`). The cut-out is laid by the dressed figure (`gate`/`model`/`place --key`,
  `figure_misfit`: the keyed parts on the mannequin times the mannequin covered; one overlap with the grown mannequin
  let a figure drawn larger lie as well as the true one), so a scarf is laid as surely as a coat. The puffer's first
  picture this way passed every gate (laid 0.97, sleeves 44 and 42 degrees, hem 2.2 cm off the old, dE 1.3).
  Round 4 (#223 gate, t5): **the fit is gated only where the photo shows the part.** a's tee lies between her open
  puffer's fronts and is tucked into her jeans: no sleeve and no hem shows, so its old model's 14 cm sleeves and hem
  were guesses and the clean picture failed against them (15, 11.5, 9.5 cm). `gate --over <the masked photos of the
  garments worn over it>` reports a part whose photo edge lies against one of them along more than UNSEEN_SHARE as
  `unseen` and leaves it ungated (`unseen_parts`: the hem's lowest edge, each sleeve's outermost edge per row; c's
  roll-neck's sleeves under her coat, never its hem, hanging free over her trousers). The colour is read on each
  one's lit half (`lit_median`): the navy roll-neck's photo sits at L 4, where shade drains its chroma (9.2 dE over
  all its pixels, 3.8 lit). Seen and still failing at t5: the tee's right sleeve at 39 degrees, the roll-neck's hem
  8.6 cm over its old (that old hem came from `place_body`'s 9 cm under the hips, not the photo), the scarf's ends
  35 cm under its old (its ends hang free in the photo, seen).
- **Garment sheets clean as made** (`layered.py`; #223 clean step, 2026-12-02, owner: "dont starting layering
  patches on patches"): every solver needs garments that start clean, and the worn route's did not (gf/clean/causes.txt:
  the closed shell is clean on every garment; the outer side judged against a body whose arm is not in the sleeve slit
  the arms-out hoodie's sleeves lengthwise, the sleeve turn added some 400 crossings on every arms-out model, the
  slimming 288 to 3,945, and laid over the hoodie the jacket started some 4,300). So each sheet is made on the body in
  the pose its model was pictured on (`pictured_pose`, mannequin.POSE_DEG), its shell's outer side kept (no turn, no
  slimming, no shortening); an outer garment's sheet is the closed shell round its model and the sheets under it
  together, its outermost faces (`outermost`) with its own model under them (`over_model`: not past its hem, cuffs
  and neck, nor across its front opening), so it can only start outside them. A hood is its hoodie's own sheet
  (#223 layer, 12-16): the carry lays it out over the jacket's model and the rest of the hoodie a layer inside it
  (`surface_carry.layered_in`: one smooth field over the whole garment, the cotangent Laplacian over the lumped mass,
  its needs soft targets read on the garment's height off the skin smoothed over 3 cm, so a fold moves whole with its
  neighbours; the hood is its band's points lying over and the walls under them, never past the band (taken as
  every piece joined to it, b's hoodie was laid out over his jacket's shoulders, which his photo shows over it),
  `worn.lying_over`, and only those lying over the garment's own body (`worn.over_own`, two walls of its own model
  under them): b's back and shoulder tops stood past his jacket as carried, were read as his hood inside the band and
  laid out over the jacket, so the hoodie went through it round the band's edge and his sheets crossed 136 times
  there (12-16); the band reaches past the drape's foot (`worn.HOOD_UNDER_M`: cut at 2 cm under the shoulder joints,
  the drape crossed 30 times along the cut); a neck band the photo sees is never moved in; two fields, one in and one out, turned 1771 of b's
  faces over at his hood's line and crushed c's roll-neck's folds), and the hood's faces lying over the jacket's
  model (worn.hooded, worn.lying_over) are no layer under the jacket's sheet, nor is it closed behind the neck under them (`layered.body_under`,
  `under_hood`), held where it lies on the undressed sheet the under run runs without the jacket and on the dressed
sheet worn in (`layered.hoods_held`: held at its hem alone b's hood fell in the settle, was worn in 1.8 mm under the
jacket model's outer wall and the jacket's sheet was made over it; worn in free, it stood 13 cm over the jacket's
collar, nothing of the jacket under it, and sank down the jacket's back through the walk, its top part 3.8 cm, #223
12-20; its front crossing too, `layered.hood_front`: the sheet is open down the V under it, its drawn model one surface
across it, and held at its hem and hood's back alone b's hood's tip fell 17 cm in the under run and the bind tore
across the V, drawn stretch p99.9 8.4, held 1.4), and the jacket's model's collar is turned down under the hood's fold before its sheet is made
  (`over_sheet`, worn.collar_turned: standing up into the hood, its sheet held a 55.7 degree crease there, p99; 23.5
  turned); `layered.laid_inside`, which squashed the hood inside the jacket before its sheet, is deleted, and so is
  the jacket's `neck_held` tether. The walk's gate reads each hidden garment's hem over its outer's (`layered.hems`,
  `--hems`), and refuses one within `surface_carry.LAYER_ROOM_M` of it from where it settled through the clip (b's 12-15
  hoodie 5.8 cm under his jacket in the walk); never at the rest, which no film draws (b's 12-16 hoodie's rest 1 cm
  under his jacket's, 2.5 cm over it from where both settled). It reads the drawn hems: each sheet's hem moved by how
  far the model the bind lays on it hangs under it (`layered.drawn_hem_drop`, `--hems <inner>:<outer>`, `--drawn
  <name>=<model>`; a's tee's model hem stands 6.9 mm over its sheet's, her puffer's 8.8 mm under it, so her tee's sheet
  hem 4.5 mm over her puffer's is 20.2 mm over it as drawn, #223 12-16).
  **Dressed in order** (`layered dressed`, the route's `under` run, #223 12-16): the
  garments under the outermost run alone through the lead-in, are worn in as they stood at its end (the arms down to
  the bind, nothing else moved: from the clip's start, which stands the body for the clip, b's trousers and hoodie
  carried back crossed themselves 243 and 273 times), carried back onto the pictured pose by the body's skinning (`worn_in`, `carried_back`) as their start
  and rest, and the outermost's sheet is made over them (b's jacket was made over his hood's foot as drawn, 59 mm out
  behind his neck: the settle swelled it toward that rest, the lead-in collapsed it to 27 mm, and the jacket sank
  2.2 cm with it). One run more a person, not one a layer. Worn in, the under run's sink is the rest, so a hold
  never lets its band sink: its tether (its start's distance from its rest and BAND_SLACK_M) is room to come in, and
  each held point stands no more than the slack under its skinned place (`held_drop`, the sim's `drop`, inside/worn.py's
  `tethered`), a yoke's by its tether alone, its room to come down onto the garment under it (at the slack, b's
  jacket's yoke rest 10.5 mm over his hoodie, 10 to 20% of it hung there and rose with his shoulders' tops through the
  walk, his hidden hoodie's hem 1.1 mm under the jacket's, #223 12-20); as a sphere it sank a's jeans' waistband 1.7 cm under its rest in the under run (b's and c's
  trousers 1.0 and 0.8 cm), her waist 2.7 cm lower on her body at the clip's start and her hems on the floor (#223 12-20). The sheet is the run's `start`, its rest the start laid onto its own model, and the solver (self contact on, no
  `Layer` projection) brings it from the clean start to the model's size (given its cloth, `name=glb=matrix=<FABRIC cloth>`, the rest lies
  that cloth's drawn build under the model, `layered.under_model`: the drawn model is laid out over its sheet by that
  build, so on a rest laid onto the model a's puffer's forearm drew 15.7 cm across at rest on a 13.2 cm model, #223
  sleeve28); the run's body is led in from the pictured
  pose (`led_in`), so contact lowers the sleeves with the arms. A start crossing itself or one under it is refused and
  never run. A pair of trousers' shell is parted between the legs up to where the thighs touch (`legs_parted`):
  closed across the gap, the man's two legs were one tube from 16 cm under his crotch, a web his stride stretched to
  p99 1.15 (#223 rise); that parted shell's inner side is no layer over anything (`outermost`), every other
  shell's still is (read without it, the man's hoodie's cuff kept the sleeve under it and crossed itself, #223 legs). Every sheet's shell is closed at the cloth's scale (`worn.closed_field`, `layered.CLOSING_M`: grown then
  shrunk by a ball, so a gap or crease under twice it is filled): the remesh folded the hoodie's kept side at the
  necks its drawstring's gap and pocket corner left (5 to 11 self-crossings however it was thinned); a pass after the
  remesh is a patch. The gate's numbers over the walk come from `layered walk` (each frame's self-crossings, crossings
  with every garment under it, stretch over the rest). Run: `python -m tools.characters.generated.layered sheets|job|rest|walk ...` (its docstring), the sheets and
  rest steps as python pods, the job as a newton pod (`tools/cloud/people_cloud.py`).
- **The detailed model carried on its clean sheet** (`sheet_bound.py`; #223 garment foundation, 2026-12-03: the
  TRELLIS.2 garment keeps the look and tears moved alone, the clean sheet moves cleanly and keeps none; every earlier
  tie bound a point to whatever lay nearest, across the two legs). Both meshes are labelled by body region (each leg,
  pelvis, torso front and back, each shoulder, each sleeve: the dominant bone of the nearest skin point in the pictured pose); each model point is
  bound to its K nearest sheet triangles of its own region or one beside it (the legs never beside each other, nor
  the sleeves), facing as its nearest one, the barycentric place plus the offset in each triangle's own frame,
  weighted by a smooth fall off cut smoothly at K. A point farther than FAR_M off the sheet (the jeans' inside at the
  waist and crotch, which no sheet covers) takes the smoothest move of its own mesh between the bound points (a
  graph-Laplacian fill), never a far triangle's turn. **No point is carried under the sheet** (`laid_out`): a's jeans
  lay wholly under their sheet (99.96% of bound points, median 6 mm, to 13 mm) and in the walk 15% of them went inside
  the legs while the sheet stayed out (0.2%): the skin showed through in pale patches. Each point is lifted by one
  smooth field that sets its outer wall's top just outside the sheet (`outer_lift`), what lies under that eased onto
  CLEAR_M (`kept_out`), so the walls keep their order and the outer wall its relief. Smoothed sheet normals made the
  crotch's worst edge worse (11.7 to 13.6 and 18.2 times rest), so the sheet's own normals stay. **The cloth has
  its thickness** (owner on a's jeans, 2026-12-03: "way to thin", "not jean material"): laid onto one floor her walls
  lay 0.35 mm apart and drew as one sheet cut at the hem, so the outer wall is laid onto CLEAR_M + CLOTH_M and the
  inner wall CLOTH_M under it (`walls_apart`: the model's own rims close the edges; drawn p10/50/90 0.6, 1.1, 1.5 mm),
  and where it is folded and sewn it stands its layers thick (round 4, owner: "still way to thin"): the hem and the
  waistband STACK_M (3.5 mm), the seams SEAM_STACK_M (each leg's inseam and side seam, the rise; `stack_lift`). **A
  trousers' crotch drawn inside the body** (round 4, owner: "holes at the crotch"; rays from front, back and below,
  standing and mid-stride: the skin seen through 705 to 1947 crotch pixels, every ray through faces filled, not bound):
  TRELLIS.2 drew a's crotch inside her body (99.6% of its 9965 crotch points, 5 to 24 mm in), so `layered.over_model`
  met the body first and her sheet was open from fly to seat (a 1.9 m opening, there before the legs were parted), and
  those points, far off any sheet, were filled and stayed in the body. A pair of trousers' shell is now made round the
  skin its model lies inside too (`outer_kept`'s `covered`, kept `outside` it; not other garments: round a's puffer
  it closed a cuff and its front's top), and the way off the sheet is counted outside the body only (`far_of`); the
  paint
  keeps only its broad light and dark (`broad_shade`, `<name>_shade.png`) under the library denim at the person's
  fitted settings (`sheet_bound denim`, below), laid in metres on the bind. **Denim, not clay** (round 5, owner: "still feels more
  like clay then denim"): the model's few-cm bumps are mostly the sheet's own (laid on the model, then the run's:
  a's drawn rest |H| p50 at 1 cm 5.77 /m, its sheet 5.74, frame 0's sheet 7.41), so cut off the offset alone
  (`band_cut`) they barely moved (5.65); each sheet frame is band-stopped too (`sheet_banded`, SHEET_BAND_M: frame 0
  7.45 to 5.71 at 1 cm, 4 cm kept), the model's points are smoothed over 3 mm before binding (MODEL_SMOOTH_M: its
  surface folded over itself, 3759 face pairs past 90 degrees at her knees, drawn as dark specks; 903 after), and
  `worn_of` writes where a worn pair fades (folds' tops and rubbed places
  lighter, creases darker) for the render to tone in place of TRELLIS.2's paint shade. **Round 6** (owner's four
  faults at full size): the walls are told by what covers them along the sheet's outward way (`seen_out`, embree):
  by height the front panel by each inner leg, 4 to 8 mm under the side wall round it, was taken for the inner wall
  and laid a cloth under its neighbours (24278 inner points seen from outside, 360 now; the cloth's drawn thickness
  p10 0.41 to 0.99 mm), drawn as black nicks; a crease is a fold's narrow valley only (`worn_of` over 5 mm and 2 cm
  past its 90th centile: the darkening's pieces 44 and 89 mm wide, p50 and p90 by area, to 9 and 11); each seam's
  ridge is worn lighter and the npz's `seam` (signed way across, height) lays the library topstitch; the denim's
  floats each carry their own shade (fabrics.py `yarn_floats`) and the far tile's fine texture is fitted to the
  photo's at its own pixels a metre over what a render keeps (`far_written`, DRAWN_FINE_KEPT: 5.67 L the photo's).
  Round 7 (2026-12-04): one gain under 2 mm drew a round granite, so the far tile's spectrum is fitted to the photo's,
  frequency by frequency, up and across apart, finer than 6 mm only (`spectrum_matched`; a 10 cm tile raised at cm
  scale repeats as a cross-hatch), and each thigh's front carries a wash share (`washed_of`, the npz's third `worn`
  column) for the render to lighten. Wash31 (2026-12-05): that lightening lit the cloth (a28's thigh front chroma 23.9
  against her photo's 19.0, flat across the leg), so the wash is a library mark now (`fabrics.wash_mark`, the faded
  indigo laid over the thighs' fronts and knees, the seat, in warp-wise clouds, each seam's edge and roping), laid per
  panel by `wash_places` (front and back patches round from the inseam or rise to the side seam, by her own knee);
  drawn with it, the render's tone `wash` is 0. **A person's denim is one solve** (`denim_fit.py`, #223 denim35, owner:
  "a foundational method instead of a stack of patches"): the tone, `fine_gained`'s gain and a scratch rescale each
  undid the last's side effects. The library recipe's settings (`denim_fit.FITTED`: mean, weft grey and tint, float
  shade, weft show, slub run, heather and mottle and their sizes) are solved at once against the photo's jeans'
  statistics (median colour in CIELAB, spreads finer than 8 mm, L's 0.5 to 8 mm bands, the fine lines' coherence and
  across over up), the recipe's tile read flat at the photo's pixel and carried through what the last render did to
  the tile it drew, read on its shins (`render_carry`). The settings go to `data/people/fabrics/<person>.json`;
  `sheet_bound denim <that json> <out>` draws the tile from them and its far tile over the photo's pixel, nothing
  raised. Run: `python -m tools.characters.generated.denim_fit <photo> <jeans mask> <jeans length m> <render>
  <render's jeans mask> <the fabrics folder it drew> <person> <out json>` (a few minutes, 8 processes). The photo
  cannot show the twill's hand (its lines 1.3 mm apart, its pixel 0.86 mm): read, never fitted. **Tops** (#223 bind tops,
  2026-12-04: a's puffer and tee): the torso is parted front and back and each shoulder is its own region, a sleeve
  beside its shoulder only (hanging by her side it is never carried by the torso's side); each cloth draws its own
  build (`FABRIC`): a top's stacked edges are its hems (the body's lowest edge, each cuff read along its arm) and its
  neckline; jersey's walls, 1.2 mm apart and 1 to 6 mm under their local top, are told apart by the way they face
  (`facing_out`; by height half of them swapped, 0.21 mm drawn of 0.6), the puffer's (3 mm apart, its points 0.7 to
  9 mm under their top over 4 cm) too; the puffer's quilting is its own relief, so nothing of it is band-stopped and
  its lift reads its top over a channel's width (4 cm) and eases what lies under it over a channel's depth (6 mm).
  **The puffer as her photo's** (#223 bind puffer, round 11, judged on round 9's full person): her puffer hangs open
  (TRELLIS.2 and the sheet made it zipped), so its model is cut down its centre front as wide as the photo's gap row
  by row (`open`: 10 to 19 cm, collar widest) and `layered` makes its sheet on the cut model (it ends at the front
  opening: one 3.1 m rim round hem, fronts and neck); the 11-29 person's open puffer is no garment model (a labelled
  patch of one fused whole-person surface on another body, one wall). Its small lumps are band-stopped (QUILT_SMOOTH_M,
  QUILT_SHEET_M) while its channels are not: the gloss drew them as broken highlights. A glossy fabric is toned on the
  photo's diffuse pixels (`diffuse`) and, given the render that drew the last tone, through what that render did to
  it (`through_render`; in the park light round 9 drew diffuse L 49.1 C 8.0 hue 122 for the photo's 50.8, 8.3, 125;
  its quick look after, 50.7, 8.2, 125). The studio render's C 5.2 was that render's light, not the tone.
  **Edges, collar, quilting, tee** (#223 bind puffer edges, round 11 judged at full size): the cut's fronts drew torn,
  so its edge points sit on the cut's line (`cut_snapped`) and each open edge is turned as a hem is and finished with
  a turned edge round its rims and the zip's tape past it (`finished`; npz `trim` for the render's darker tape and
  teeth); the collar was cut as wide as the photo's flared collar tops (19 cm on a 19 cm collar) and lay folded, so
  over its base the cut keeps the base's gap (`cut_half`, 15.5 cm); her photo's body is three puffy tubes and the
  model's body has none (relief off itself under 1 mm up its front, paint flat; the 1.5 cm smoothing was not the
  cause, unsmoothed round 6 drew the same), so the stitch lines are read off the photo (`quilt`: 1.37, 1.18, 1.00 m)
  and the outer wall stands 10 mm out between them (`quilt_rise`; valleys at the two lines 8.6 and 7.3 mm at rest
  against 2.1 and 4.7), its lumps smoothed along its channels only (`across`); the tee's chest lay 5 cm inside her
  body and bound from there drew spikes and a torn hole, so a jersey is bound from its place raised to 4 mm under its
  sheet (`bound_raised`: its drawn rest's points over 1 cm off their neighbours 1098 to 75).
  **Fit, tee through the puffer, neckline** (#223 puffer fit, owner on round 13): two white lumps through the
  puffer's fronts at the bust were the tee's own points, 6 cm inside her and raised along their sheet's normal: beside
  the curving sheet they kept 2 to 3 cm off their triangles across, lay 21 mm inside it with a bound height of only
  8 mm under, and laid out onto that height drew 22 mm outside the tee's sheet, through the puffer (its sheets never
  cross). So a deep point is moved onto its sheet's place 4 mm under (`raised_deep`, never past its own depth, 10
  rounds: drawn 1.7 mm out, p50). The TRELLIS.2 tee is smaller than her body (its neckline's front 5.9 cm inside her
  throat) and its sheet, made outside the skin, carried the neckline out by its own uneven reach, so its neckline is
  made round (its height kept to two waves round the neck) and never inside the neck's skin before the sheets are
  made (`sheet_bound neck`). **What lies inside the neck is cut off** (`layered.neck_cut`, read by the sheet and the
  bind alike, every top on the route): TRELLIS.2 filled a's tee's neck opening (its back collar ran across the inside
  of her neck, 5,514 points 35 to 45 mm deep), and hung out onto the torso's hull it drew as a ribbon across her throat
  (#223 12-17 film); folded down inside her, the bind laid it on the sheet's neck rim as white shards, and on a sheet
  made after the fold as a crumpled wedge up her neck. The cut's edge is laid NECK_CUT_SEAT_M out of the skin and its
  open edge is a neckline (`sheet_bound.neck_loops`), turned and stacked as a hem, never finished as an open front's
  turned edge and zip. Cut on the 12-17 models: a's tee 13,435 of 388,543 glb points, c's roll-neck 2,420 (its inner
  wall inside her neck), none of the other tops. A top whose neckline lies open on the skin (its `neck` step) is then
  cut down to one line round the neck (`sheet_bound.neck_line_cut`): its shoulder met its collar's front in a step
  whose edge crumpled into a tuft, her sheet ran up her neck over it and the bind stood it up as a flap; cut to the
  line (14,645 points), the sheet's tongue is gone. A neckline is an open edge lying on the neck (`on_neck`). Left
  on #223: the shoulder box's inner wall at her right (TRELLIS.2's thick shoulder) and small flat holes by the neck.
  Where the photo's tubes are drawn the model's own channels (none at
  the photo's lines) are taken off (`relief_flattened` over QUILT_OWN_M). The puffer's flapping and its fronts' droop (its front hem 7.5 cm
  under its rest by frame 0, its front panels 5 mm a frame against her, p50) are the run's cloth, not the drawing (the
  drawn surface turns as its sheet does): the shell's measured bending without its lining and down.
  **Puffer 10** (#223, run 21): the run's puffer is data/physics/cloth.json's `puffer_down`, its shell, lining and
  down as one layered row (each layer sourced; the down's loft bending and the panel's damping unmeasured, named
  gaps); a raised point is drawn every frame no farther out of its sheet than its laid height (`drawn_held`: a's
  raised tee points stood 8 to 14 mm out of the tee's sheet under her left front's edge in the walk).
  **The man's and c's garments** (#223 bind man and c, 2026-12-04): a garment names its own region rules
  (`--rules`): a top's `skirt` (what hangs onto the legs is one region beside the pelvis alone; read as two legs, c's
  coat's sheet had 218 faces joining them), a scarf's ends (`scarf`: each its side's, never each other's) and a
  `hood` (measured no change on the man's hoodie). A lined jacket's and coat's walls are told by height (by facing
  their linings counted as the outside: 0.69 mm drawn of 2.5); their cloths are in `FABRIC`.
  Run: `python -m tools.characters.generated.sheet_bound draw <run.npz> <name> <glb> <led_in.npz> <out> [<cloth>
  [<matrix npz | -> [<quilt json>]]] [--rules <rule>,...]` (a python pod: some 3 minutes, under 3 GB each; the man's
  and c's 300 to 540k point models some 10 minutes here), `sheet_bound tone <photo> <mask>
  <out> <library fabric> <name> [<render> <its mask> <the tone it drew>]` for a top's fabric toned to the photo,
  `sheet_bound open <glb> <matrix> <led_in.npz> <photo mask> <photo's person cut-out> <out glb>` for a front hanging
  open (the photo's pixels a metre her height in the cut-out over the body's standing height, `photo_scale`: typed
  1325 from a gap read drew her opening 8% narrow; her height reads 1216),
  `sheet_bound quilt <glb> <matrix> <led_in.npz> <photo> <photo mask> <out json>` for a puffer's stitch lines,
  `sheet_bound neck <glb> <led_in.npz> <out glb>` for a top's neckline made round and seated,
  `sheet_bound seat <glb> <matrix npz> <led_in.npz> <out glb>` for an outer garment's model lifted onto its wearer's
  shoulders (`seat_lift`: the least lift leaving none of its shoulders past the neck inside her skin, eased out down
  its sleeves, `seat_moved`; a's puffer, placed on her earlier body, lay up to 26 mm inside her new body's higher,
  steeper shoulders and slid off them as each arm swung back), the open cut and quilt then taking the seated model.
  **Read on the shoulders' tops** (#223 sil26, a25 boxy and padded up at the shoulders): only points over skin facing
  up SEAT_UP or more count; lifted straight up, 25 points 1 to 2 cm inside her deltoid's side set 4.6 cm where the
  tops asked 3.0, the yoke stood 5 cm over her shoulders' tops at rest, dropped 3.5 cm onto them in the lead-in and
  dragged the fronts in and the sleeves 1.5 cm down her arms (the forearm drawn 17.1 cm across, a21's 16.2). An open
  front's cut leaves room for its finish (OPEN_FINISH_M, eased out under the collar's base): the turned edge and zip
  tape are drawn 1.5 to 1.7 cm past the cut's line, and the photo's gap is read between its tapes.
- **Nothing drawn inside the skin or the garment under** (#223 garm70, owner: cloth "slightly inside the skin" and
  crack lines on the tee's chest, fixed "fully at the foundation"). `drawn_inside.py` counts every drawn point inside
  the skin or the garment under past CONTACT_M, standing and at every walk frame, and the person route's `inside` step
  refuses the render on any (`route.inside_faults`; a28's own garments counted 45,153 over the walk). Causes, each
  measured: (1) a model point the sheet cannot carry (far under it: the jeans' waistband's inside, the tee's armpit
  under the sheet bridging it; or past its rim inside the body) kept TRELLIS.2's place, inside her: every inside
  point of the tee and jeans was a filled far point, every puffer one past its cuff rim. They are laid on their
  sheet, under the inner wall (`sheet_bound.uncarried_of`, `laid_on_sheet`): the jeans 84 to 0 standing and 135 to 0
  at frame 95. Only a far point under the sheet inside the skin or within the cloth's stack of it is laid (#223 12-17):
  the fold valleys of c's trousers' outer wall, 1.5 to 2.6 cm under a sheet wider round and 12 to 21 mm off her skin,
  were laid flat too (20,784 points) and drew as crushed fields (faces' longest edge p99 25.2 mm between 15 and 45 cm
  up, 9.5% past an aspect of 10); filled from their neighbours, 963 laid, 11.0 mm and 3.7% (the model's 10.6 mm, 1.3%). (2) a's puffer sleeves ended 3.8 and 4.4 cm past her wrists, into her hands, where her sheet ended:
  `sheet_bound seat` draws each sleeve's end in to CUFF_PAST_M past the wrist (`cuffs_drawn_in`). (3) The chest's
  crack lines were the hang (`layered.hung`): each point laid on the torso's hull by its own need, and only where
  its nearest skin was the torso's, so the moved front met the unmoved shoulders in a step (2,727 faces turned over,
  edges to 109 times, the walls crossed); its move is now one envelope over the model (HANG_SLOPE a metre between
  neighbours, the two walls together): 689 faces turned (none on the chest), edges to 25 times. `sheet_bound
  draw`'s report carries `front_folded` (front rays first meeting a face turned over from the model as made: the old
  tee's rest 538, its hang alone 303, the new hang 4) and `hang_turned_over`. (4) The puffer's 158 to 477 points
  "inside the tee" were misjudged: its sleeve or its trunk's side panel read from her arm's skin, the way out across the
  armpit to the tee's trunk beside it. `drawn_inside` now counts a garment under only on the point's own body part
  read over its own part's skin (`parts_of`, `limbs_of`, `same_part`; limbs and the trunk on the posed rest), and a
  garment beside where the point lies within its cloth (the way out leaves through the face met). (5) Where the sheet
  bends in, a point's bound triangles' frames turn together and its weighted place sinks under the sheet (the puffer
  2 to 5 mm under its sheet at her hips, 69 points in the jeans standing), and at a cuff or hem the sheet's rim curls
  in across her (24 cuff points 2 to 3.6 mm in her hand): every frame is now kept over its sheet as bound
  (`sheet_bound.kept_over_sheet`) and out of the drawn skin (`kept_out_of_skin`), each move carried to its
  neighbours (`moved_together`: moved alone, the tee's inner wall passed its outer wall 0.6 mm off, 314 faces turned
  on her chest). (6) The sim keeps the sheets a contact apart, not the under garment's drawn build: her sleeve hanging
  at her hip lay 0.6 to 2.4 mm over the jeans' sheet (32 points within the jeans' cloth standing) and the puffer's hem
  crossed 1.5 mm under it at walk frame 61 (71). Each garment's draw is given the garments under it (`under=<name>:
  <cloth>`, the route passes those listed before it) and every frame is kept their drawn build and stack off their
  sheets (`kept_off_under`, never past their rims). (7) garm72's last 26: the open edges' finish points, drawn on the
  sheet alone after the model, were never kept (the puffer's hem finish under the jeans' sheet, 22; `finish_kept`),
  and the skin was read only within 1 cm of a skin point (a jeans point 2.1 mm in her between her thighs lay 10.9 mm
  from the nearest; now within 1 cm and the skin's longest edge, and moved only when inside by ray parity). (8) A point
  carried out along its own line beside one moved out can meet the skin past it: `kept_out_of_skin` reads again,
  SKIN_ROUNDS (route80: 11 of a's jeans' hem points 1.6 mm behind her ankle carried 8 mm into her heel at walk frame
  68; 64 over 28 frames, 0 now). (9) A part of the garment under can lie over the point: b's hood lying out over his
  jacket's collar (#223 12-20). Read as inside the hoodie, the collar was pushed out through the hood by
  `kept_out_of_drawn` read after read (166 s a frame against 10 s for every other keep; the bind's 16 pods past 120
  minutes). The gate (`--run <run.npz>`, the route passes it) and the bind read the run's sheets alike: a point whose
  own sheet lies under the under garment's sheet where its way out met it is no fault (`drawn_inside.run_lays_under`), nor one with no own sheet within OWN_SHEET_REACH_M (its sheet cut
  away, `layered.in_hood`) whose way out meets the under garment's sheet or that lies under it at its closest place
  (`drawn_inside.hidden_under`, read by the
  gate, `kept_out_of_drawn` and `kept_off_under` alike). The hood is the one garment part allowed over the garment
  outside it: a point whose way out meets the garment under's hood (`drawn_inside.hood_of`: its region by its own
  draw's hood rule, `worn.hood_band`, and every point of a hooded garment over the neck joint within
  worn.HOOD_HALF_M of its axis, the hood's front at the throat too) is covered by it, neither counted by the gate nor
  pushed by `kept_out_of_drawn` (`drawn_unders_of` labels it; 408 to 479 of b's collar points read inside his hoodie
  at walk frames 0, 75 and 150, pushed through his hood, the drawn p99.9 1.8 to 3.5, 6.6 and 9.1).
- **A sewn pattern's sheet as the garment** (`patterned.py`; #223 pattern step, 2026-12-02: three rounds of one sheet
  made off a TRELLIS.2 model's two walls all ended crossed, sheet2's man at 3,360): the sheet's topology is a GarmentCode
  pattern sewn alone (`../garments/inside/drape.py`, clean by construction), its shape the model's (`fit_arrays` gives
  the fitting the sewn sheet as rest, its hood's panels `over`, each panel wound out, the wall `worn fit
  --inputs-only` carried, which now also writes `<name>_carried.npz`), its look baked from the model onto the
  panels' own atlas (`bake`: a cage BAKE_REACH_M out along the sheet's normal, the model's paint, its normal in the
  sheet's tangent frame and its height) and `sims` the walk's sim arrays for `worn job`. Run: `python -m
  tools.characters.generated.patterned arrays|bake|sims ...` (its docstring).
- **A garment's paint from its own pictures** (`projected.py`; #223 flannel, 2026-12-01): TRELLIS.2 paints the
  jacket's check faint and mottled with baked dirt (lifting specks and dividing out shading only partly helped), so
  the paint is made again from the clean front and back pictures the model was made from: each picture's camera
  fitted to its silhouette, each texel read from the pictures by how squarely it faces them (hidden texels and the
  outline's edge left out), the rest given one clean repeat of the back's check laid on the grain (trunk round an
  ellipse, each sleeve round its axis) in the phase its neighbouring seen texels show. The worn route then tones it as
  any paint (`look_written`, flattened, contrast at most 2: the pictures' check is softer than his photo's). Run:
  `python -m tools.characters.generated.projected <TRELLIS.2 glb> <front> <back> <out glb>` (half a minute), and give
  its paint to the placed model (same atlas). Open (2026-12-01, judged at full size): the pictures' own fold shade
  reads as dark smears on the sleeves' fronts and the lines' edges streak, doubled by the tone's contrast.
- **Trousers and shoes** (#223 step 3, 2026-11-30). The trousers are worn as the jacket and hoodie are (their own
  TRELLIS.2 model, drawn alone legs apart by Nano Banana Pro from SAM 3's masks, placed on the full-person model's
  `trousers` faces), innermost, the hoodie and jacket over them: a garment with no sleeves (`covers_arms`) is never
  arm-posed (its found arm pose turned the arms onto the thighs), its hem is laid where the full-person model wears it
  (`hem_target`, `legs_lengthened`, above), never lower than the leg moved down whole still goes round the drawn shoe
  (`hems_over_shoes`: the shoe's girth plus the cloth's room within the leg's cloth round it at every level; the older
  woman's 39 cm legs laid 1.5 cm over the floor round her boots, 69 cm round at the instep, wrapped the foot, stretched
  to 1.6 and rode up the shaft in the walk). The layered route does the same to the model its sheet is made from and
  the one the bind draws (`layered.legs_let_down`, after `hemmed_on_shoes`, the leg's round its cut's convex girth:
  the drawn model's two walls read by length went round any shoe): cut level at the boots' top, c's hems had no cloth
  over the shaft and the walk's knee bend carried them 6 to 7 cm up her shins, skin showing over the boots in 225 and
  190 of 299 frames; let down they stand at 12.0 and 12.4 cm, 5.6 and 5.7 cm more leg, put in over the 32 cm from the hip to 10 cm over the knee (18% longer there; #223 12-17). In the fit each leg's sim mesh ended over the holes the unlaid feet leave round the
  ankle (`legs_ended`; a band under them tore and showed the boot) (the old route laid it 10 cm over the floor and the run
  settled it 2 cm onto the shoe; at the placed model's own 6.7 cm, with only the hidden skin moved out as the shoe, it hung to the
  midsole and hid the shoe's upper), and it hangs from its waistband
  (`held`'s yoke: its top WAIST_BAND_M). Its cloth is data/physics/cloth.json's `twill`
  (Wang 2011's 11 oz denim, the database's cotton twill), its tile fabrics.py's `twill_cotton_grey`. **Shoes are no
  cloth** (`shoes.py`): the shoe's own TRELLIS.2 model (one left shoe, three-quarter, no logo or text) fitted to each
  of SOMA's feet by the library shoe's fit (`../accessories/shoe_model.py`), at most 1.08 of its own height and width
  over its length (the library's 1.3 made a boot), lifted onto the floor (TRELLIS.2's shoe is a closed solid, so its
  insole is its outsole's underside), carried by the foot and toe bones' weights so it bends at the ball; the body's
  skin under its top is left undrawn (`blender_worn.body_hidden`) and the cloth meets its outside (`shod.npz`,
  `shoe_model.shell`; the drawn shoe itself, cut to SHOE_BODY_FACES and skinned as drawn, rides in shod.npz as
  `shoe/frames` for the run's collision mesh, `shoes.in_body`; `--in-body <out>` adds it to shoes fitted before).
  Run: `python -m tools.characters.generated.shoes <body.npz> <shoe glb> <out>` (2 min, under 10 GB), the fit and job on `<out>/shod.npz`, `worn draw ... --shoes <out>=<photo>=<mask>=<fabric>=<sheen>`; the
  preview's close-ups by `PREVIEW_CLOSE` (`waist_front`, `knee`, `ankle`, `shoe_side`, `shoe_front`).
- **A people round is judged by `judge/`** (#223, the plateau report's rank 1): each round's renders beside the photo
  and the best earlier round at one framing, a DreamSim distance from the photo per region, red only past the
  region's measured noise. Run it on every round before calling it better.
- **A worn garment is judged by `worn_checks/`** (#223 garment foundation step 1): every gate the full-size frames
  called for, on plain arrays, the before figures on #223; a change to the worn route reports them before and after.
- Test: one file for the module (`test_a_generated_head_gets_real_eyes_and_regrown_hair.py`), a row per step
  (`marks.py` reads a real photo with MediaPipe and has no row, nor `beard_read.py`'s SAM 3 call; `lids.py` reads its JSON).
- **Cloth** (`cloth.py`, drawn by `blender_cloth.py`, the sheet and film by `cloth_sheet.py`; owner 2026-11-26 of the
  skinned walk: "moving creates a lot of warping"): still_rig's rigged person (rig it `--person` with a palette of no
  tokens: its own paint, ungraded) is split by its paint and place into head, skin, jacket, T-shirt, jeans and shoes
  (a vote over the faces' edges settles each cut onto the paint's edge); the jacket and the jeans move as **tethered
  cloth** (`cloth_tether.py`, game cloth's max distance, anim drive and backstop), everything else stays skinned. Each
  sim point is simulated but held within a tether of its skinned place: none at the riding points (the jacket's collar,
  shoulder yoke and cuffs, the jeans' waistband) and at a hem near the shoes, rising by a slope over the surface to 5
  cm on the jacket and 6 cm on the jeans; it feels only the gravity its limb's turn adds to its made hang, and the
  body draws it back toward its target, never sideways and never deeper than the skinning draws it. The drawn
  cloth is its own skinned place moved by as much as the sim mesh there stands off its target
  (`cloth_mesh.displaced`), shaded by its own normals as skinning turns them (round 4, 2026-11-27: carried in the sim
  triangle's frame, the puffer standing up to 10 cm off its sim mesh drew 17 mm rough, lumpy and dark beside the
  skinned person), so a cloth on its targets is drawn exactly as the skinned person is. A face hanging from a leg is
  never jacket, unless a long coat's: its hem is read down from the hips band by band as what is seen from outside
  (`jacket_hem`: the trousers inside it and its dark inner wall outnumber it). A scarf is its own garment where the
  open front shows two colours, one standing forward of the other (`scarf_split`); it rides round the neck. Each
  person's garment may get its own longest tether (`--tether jacket=0.10`: an open overshirt's fronts, a long coat's
  hem), and cloth.json records each garment's hem swing. The paint is read at the file's own row (`file_places`:
  read as stored, glTF's v running down, every face read its mirror row, and round 4's kinds came from places alone).
  The sheets and films are developed in plain sRGB (`blender_cloth.VIEW`, as `blender_eyes.VIEW`).
  The body under the clothes wears the person's own jacket and trousers (`under_colours`): where a sleeve fused to
  the trunk opens at the side, the gap shows the jacket's colour, not a fixed white (nor a turtleneck's black, which
  read as holes in a camel coat).
  Round 5 (2026-11-27): a garment reaching under the hip joints hangs as a skirt (`skirted`: its weights there across
  both thighs and the pelvis, the pelvis more lower down and toward the middle, never on its sleeves), so a coat's
  hem hangs as one piece instead of splitting with the thighs (the coat's middle between the legs grew 4.9 times its
  length skinned, `between_legs` in cloth.json). **A sleeve TRELLIS.2 fused to the side stays fused** (round 6,
  2026-11-27): round 5 cut it off the side where the faces turn from the arm's weights to the trunk's, eased each
  piece onto its own limb, closed the cut with flaps and covered the side; on the shell's two noisy walls that
  boundary is speckled, and the eased weights alone (no split drawn, no flaps, no cover) tore all three jackets into
  slats and flaps, standing too, while plain skinning drew them whole. The side's gap as the arm swings is open.
  The skirt eases in over 8 cm of the garment's surface from its points on an arm (`SKIRT_ARM_EASE_M`; round 6:
  eased point by point by each point's own arm weights, the coat by the older woman's hands tore into holes).
  The pelvis takes its share only toward the middle between the legs (0.3 to 0.6 there), the cloth over each thigh
  swings with it: a pelvis share over the thighs let the lifted thigh 11 to 12.7 cm through the coat's front, and
  pushing the targets out of the body point by point tore it (stretch 4.5). The hands' depth in
  the trunk and legs is recorded (`hands_in`); the arms are kept out of the coat in still_rig (`arms_kept_out`).
  Round 7 (2026-11-28, owner: "in the loops some parts that were quite clean got messy"): a garment's seam to a
  skinned kind never opens (`seam_eased`: its drawn points take none of the cloth's move where they meet another
  kind, all of it SEAM_EASE_M over the garment from there; moved in full, the jeans stood off the shoes and the
  puffer off its neck by 1.1 to 1.5 cm), and every cloth garment's weights are smoothed over its own surface, its
  seams held (`weights_smoothed`: still_rig's weights on the 300k-face shell mix the foot's share unevenly into
  neighbours a few mm apart, and the hem tore into dark fins at each stride). Open: the stairwell woman's collar top
  is her body model's own shoulder-length locks painted over as the collar (8160 points, up to 6.6 cm off it), a
  jagged frill; laid smooth (60 rounds) its layers folded into dark slits, laid onto the collar's tangent plane they
  drew as flat faceted shards, and taken off (round 6) the collar's hollow showed. And a fused sleeve rides its arm,
  so where a clip holds the arms out further than the shell's own (still_rig's `hands_cleared`), the back between
  them is pulled into a wide cape; reweighting the back panel to the trunk tore it (the hoodie man's skinned edges
  past twice their length 1.3% to 5.3%).
  **Free cloth is stopped** (coordinator, 2026-11-26): two free runs on Newton's VBD tore (the jeans stretched 90 cm
  down to and between the shoes, 19 cm inside the body; the jacket shredded). The tether makes the result at least as
  stable as plain skinning; cloth.json records every garment's numbers both ways (`garments` tethered, `skinned`).
  The collision body is the SOMA mean on the bind pushed under the shell (`body_under`). The person is sized to her own
  height (`--height`, the person's measured height, not the template body's). Run: `python -m
  tools.characters.generated.cloth <body.glb> <clips rig.npz> <out> --height <m>` (numpy on the processor, about 4
  minutes and 0.9 GB at nice 19, its seconds in cloth.json), then
  `blender -b --python blender_cloth.py -- <repo> <body.glb> <out>/cloth.npz <library> <renders> cloth|skinned
  <samples> <size> [<film samples> <film size>]` (CPU) for each of the two, then `python -m
  tools.characters.generated.cloth_sheet <cloth renders> <skinned renders> <out>/cloth.json <sheet.png> <title>
  [<film.mp4>]`.
- **The cloth runs on a sim mesh, never on the shell's triangles** (`cloth_mesh.py`; round 1, 2026-11-26: a 2.7e-11
  m^2 sliver's point went NaN in the hang before the first frame and the run wrote NaNs on). A garment's shell is two
  walls 3 to 4 mm apart with slivers, duplicates and three-face edges, and its outer wall alone fell apart into 28
  pieces, so the sim mesh is the collision body split to 1.2 cm and laid out along its normals onto the garment's
  first face whose joint is on the same limb (no armpit lands on the sleeve beside it, no hip on the hand by it; the
  head, hands and feet lay nothing), the reach smoothed a little (more pulls it inside a flare), cleaned to one
  manifold mesh and remeshed even (gpytoolbox's remesh_botsch in its own `uv run`, MIT; the rims resampled first, it
  keeps rim points fixed; a needle it leaves collapsed). The drawn surface (both walls, folds, paint) is bound to it
  by nearest triangle and barycentric place and moved off its own skinned place by the cloth's move there; skin
  weights and riding are blended over, and a piece with no riding point rides whole. The sleeves' inner sides, where
  TRELLIS.2 fused them to the trunk, lay nothing: the sleeve is open there and its drawn points ride the nearest cloth.
- **Look at the film.** The deepest loose point inside the body, the stretch and the drift say the run held; only the
  side-by-side film says whether the jeans swing and the jacket hangs as cloth or still read as a stretched skin.
- **The whole person** (`person.py`, drawn by `blender_person.py`; 2026-11-27): one entry point runs head → hair →
  swap → rig → pieces → cloth → render → sheet for a person by name (her measures in `person.PEOPLE`, her inputs in a
  sources folder laid out by name: head/glb, head/cutouts, head/closeups, head/marks, body/glb, body/cutouts). The
  swap takes the mended head alone (head.glb's `head`, no eyeballs) onto the colour-toned body; still_rig stands her
  at the dressed body's height and the cloth's `scale` brings her to her own (1.68 m: 0.942). The drawing is
  `blender_cloth.py`'s body (its functions run, its `main` not) with the swap's own head primitive in place of the
  rig's thinned one: the rig's faces above the cut it covers taken off, the head laid in the head model's own frame
  so `blender_head.py`'s face texture, library skin, eyes, iris and lashes and the hair step's scalp and strands lay
  on it as on head.glb, every piece reaching the rig through `pieces.npz`'s head_to_rig (the swap's matrix after the
  body-to-rig similarity `person.framed` finds, 2.5 mm rms). The head mesh copies the rig's nearest weights at the
  cut (read off the whole shell before its faces under the head go: read after, the neck took the jacket collar's and
  flew into it in shards) and rides the Head alone from its chin up (`head_swap.chin_over_cut`, the lowest slice of
  the face's middle column 2.5 cm forward of the throat; eased from 3 to 6 cm over the cut, the lips and chin rode
  half the neck and the lower lip tore off as she stood and walked, 2026-11-27); the eyes, lashes, scalp and strands
  ride the Head joint. The swap keeps the body's own collar round the neck from just under the chin down
  (`collar_depth`, head_swap's hood) and the rig's cut never takes a cloth garment's faces: the head model's collar,
  kept to the cut, stood in shards against the jacket's. still_rig closes every open loop with a fan from its middle
  (`still_rig.closed`), and the swap's head and body meet at the cut as two open loops: fans reached across the neck's
  hollow and out under the hair, drawn as dark grey wedges between the neck and the collar (round 3, 2026-11-27, ray
  cast off the close-ups: 957 rig faces). `person.neck_fans` finds them (near the cut, a point off every point of the
  swapped model; pieces.npz's `fan_centres`) and `blender_person.shell_cut` takes them off; the collision body is drawn
  only from UNDER_NECK under the cut down (`under_cut`: pushed under the rig's neck, it stood out of the swap's slimmer
  one as dark strips at the collar).
  Round 5 (2026-11-27), ray cast off the close-ups: the jacket's torn collar was the head model's own copy of it,
  kept by the swap's front exception and drawn over the rig's (cloth) copy; under the hood's depth the swap now
  keeps only the neck (within NECK_FALLBACK, front included) and the drawing takes off the head's faces whose rig copy
  is a cloth garment's (`blender_person.garment_cut`): one collar, the cloth's. The fins and dark flecks over the
  puffer and the jeans were still_rig's thinning folding the thin shell onto itself (100k faces, 85k of them the
  detailed head: 11.7% of edges folded past 150 degrees against 0.27% unthinned); the rig is thinned to RIG_FACES
  300k at still_rig.THIN_AGGRESSION 2 (1.3%). A trouser hem resting on the shoes turns with the foot
  (`cloth.hem_on_shoes`, HEM_SHOE_M): skinned to the shins alone it slid in and out of the shoes as each foot turned.
  Round 6 (2026-11-27), ray cast off the front close-up: of 15006 pixels of the rig's head kind in the collar's zone,
  some 6400 were the body's own sage collar top, 3885 its own old hair and 2693 fans; 19 the swap's head. The shared
  cause: still_rig's head part is a sphere (25 cm round the head's middle over the neck), so `cloth.kinds_of` made the
  collar's top and the old hair the swap's hood keeps round the neck the head: skinned beside the cloth's collar,
  torn where the sphere cut it, and drawn as dark shards. The pieces step now runs before the cloth: `person.neck_roles`
  gives the rig's faces from RELEASE_BAND under the cut up that are the swapped body's own (nearer its points than
  the head's), and those the cloth reads by paint as every other face (the skin's anywhere), keeping the head only
  where the paint is the hair's (read on the swap's head faces on the hair step's hair); round 6 took those off (round
  7 paints them over instead, below), and a fan is also any face over FAN_BAND under the cut whose middle lies FAN_MIDDLE_M off the
  swapped model. The neck's mark just over the cut was the swap's seam: the throat's ragged two-walled cut edge laid
  point by point onto the body's nearest facing edge, neighbours' shifts 1.8 cm apart within 7 mm, folded 4.7% of the
  band's edges (averaging the shifts left 1.1 to 1.9% or opened the seam). `head_swap.seam_shifts` (on welded
  vertices: glTF splits them at UV seams) lays each side's outer wall only (edges facing out from the axis, pieces
  joined end to end), each head path along its nearest body path in order (arc length between anchors held by an
  isotonic fit), moves the rest of the band by the harmonic shift of those points (inner wall, ragged bits and side
  walls follow, never a target of their own) and halves a laid point's shift where the move folds the band; measured
  on the stairwell and older women: new folds 0 (from 155 and 122 of the 1 cm band's edges), the older woman's outer
  edge 78% laid (gap max 1.6 mm). Open: the stairwell woman's body edge hooks back into her collar on her right of the
  throat 1.5 cm off the head's, so 23% is laid there and the head's edge stands up to 8 mm off the body's.
  Round 8 (2026-11-27): three rounds of collar fixes under a cut low on the neck (0.17, 0.18 under the crown) each
  fought the collar, the old hair resting on it and the seam at once (dark gaps in the collar, a dark line across the
  neck). The cut now lies just under the chin (read off the head model's side profile then, 0.145 and 0.14; read by
  the swap itself since round 9), so the body's own neck, collar and scarf stay as the body model made them and only the face,
  scalp, ears and hair come from the head; `collar_depth` only where a collar rises above that cut (the stairwell
  woman's puffer, to 0.13; a hoodie's hood open under the chin, `hood_open_front`, keeps the head's whole front
within FRONT_HALF_ANGLE down to the cut: the hoodie man's chin and beard stand past NECK_FALLBACK under his hood's
0.11, and given to the body his body model's own longer beard stood under his face as a dark lump; his cut 0.155 lies
under his beard's underside). There the two cut edges are one closed loop each: `laid_path` closes a body path whose
  ends lie within SEAM_BODY_LINK and opens it where the head's starts (read as an open path, the isotonic fit pooled
  the head's loop onto its ends: the older woman's edge 3.5% laid; closed, her outer wall all laid, no fold). The
  release band reaches past still_rig's head sphere (RELEASE_BAND 0.09) and the collision body stays 4.5 cm under the
  cut (UNDER_NECK). A released face outside still_rig's head part keeps its place's kinds (`cloth.kinds_of`): the
  skin's anywhere made the older woman's cream scarf over her shoulders skin (3173 faces), drawn in the skin's finish
  as brown blotches.
  Round 9 (2026-11-27): the stairwell woman's lower lip and chin were torn off in every view. Not the cut's depth
  (0.145 lay at her chin's bottom, 0.1425): her hood (collar_depth 0.125) gave everything between it and the cut to the
  neck's reach (NECK_FALLBACK, 4.8 cm), and her chin stands 6 cm out, so it was dropped from the head and the body
  alike. The hood now keeps the front from the chin's bottom up within CHIN_HELD of its front the head's, the cut's
  depth is read off the swapped result (a person's `cut_depth` only a least depth: the hoodie man's beard), and the
  swap refuses a cut that took the chin. The older woman's cloth stopped on her scarf: kept whole under the high cut
  it met the head and skin at 64 points, so no sim point rode, it rode whole and the measures had no loose point; a
  scarf now rides from where it meets anything over the chest (a turtleneck's collar, a coat's fronts), and
  `cloth.borders` reads each face pair both ways (trimesh gives each once: half of every border was missed).
  Round 10 (2026-11-28), ray cast off the close-ups: the hole under her lower lip was the groom's neck tube and the
  rig's inside seen through a chin both sides had dropped. Her face stands 0.02 (3.4 cm) to her left of her body's
  head axis, so the axis' middle column ran down the chin's side: its front read 0.064 (the chin's 0.072 to 0.076) and
  the hood's CHIN_HELD reach dropped 701 front faces between the chin's bottom and the hood, and `chin_whole`, reading
  the same side column, passed. The middle column now runs through the nose's tip (`head_swap.face_column`), the hood
  holds the chin within the column's reach from the chin's bottom to the hood (`face_reach`), and `chin_whole` refuses
  a cut that leaves the chin's front more than CHIN_HELD back. The older woman's face is centred: her cut is unchanged.
  Round 11 (2026-11-28), ray cast off the close-ups: the pleated fan of skin triangles from her chin to her collar was
  one still_rig fan (685 faces) closing the swapped body's open loop round the neck, 0.041 under the cut to 0.03 over
  it; its middle lay 2 mm off the body's hood layer kept over the cut, so `neck_fans` found only the faces reaching out
  past FAN_OFF_M and the rest lay folded along the neck. A fan is now taken whole: every face from FAN_BAND under the
  cut up round a point FAN_SHARED found faces share (`person.fans_completed`; the older woman's and the hoodie man's
  fans unchanged). With the fan gone the slit between the head's and the body's cut edges (her seam 43% laid) showed
  as a dark line to the collar's inside; the head's open edge at the cut now hangs a skirt 1.3 cm down and 5 mm in
  (`head_swap.skirt`, `blender_person.skirted`), each copy wearing its point's texture place. Open: as she walks, the
  rig's own front-neck faces at its base (0.015 to 0.04 under the cut, on the body's outer surface at the bind) fold
  over and are drawn from behind as flat pale shards (the fan had covered them); still_rig's outer surface also lacks
  half her front neck from 0.02 to 0.04 under the cut (hidden under the chin inside the puffer collar), unseen in the
  close-ups.
  Round 12 (2026-11-28), still_rig's weights read off the walk's shards: the faces were the body's front neck 0.025 to
  0.04 under the cut (under the Neck1 joint), hanging up to 0.42 from the Head beside points hanging none (the SOMA
  mean's jaw matched onto a neck standing forward of it; the Head's share on the front neck spread 0.13 to 0.37 a
  band), so the head's turn and bob folded them over. `person.rig_necked` (the rig step, after still_rig) moves the
  Head's share under the cut down the neck chain by height (`neck_chained`: Chest, Neck1, Neck2; eased out over
  from none at the cut to all of it NECK_UNDER under it: moved up to the cut, the rig's neck left the head's skirt
  and showed through it as a sawtooth band) and writes it over body.glb's own weights; the collar and the nape, hanging from no Head,
  keep theirs. Skinned through the walk, its worst frame's neck faces over 5 mm turned over at -0.03 went from 3 to 0 (the older
  woman's and the hoodie man's turned-over neck faces fewer or the same in every clip).
  Round 14 (2026-11-28), ray cast off the three-quarter close-up: the dark red flap at the stairwell woman's jaw's
  corner was the neck tube seen through a slit the swap's hood opened. Her hood (0.125) lay above her jaw's corner,
  whose skin (painted skin, 40 to 60 degrees off the front, 5 to 7.5 cm off the axis) reaches 0.132, so its faces
  under the hood's depth stood past NECK_FALLBACK and went to the body, whose own old hair hung there; the jaw's edge
  stood open over the tube 4 cm inside it. JAW_BAND under the hood's depth the head now keeps, all round, its faces
  within the face's reach (`face_reach`, as the chin; the head model's copy of her collar lies from 0.135 down, 9 cm
  and more out), and the body keeps its own there too (`shell_cut` takes off what the head covers, never the clothes).
  Under the jaw the hair step's neck tube was kept in front only where its model met nothing, so where the swap gives
  that side to the body its far side showed as a dark red line: from `scalp.JAW_KEPT_M` under the eyes down it is now
  kept all round, under whatever it meets, and the drawing's cut takes it off under the swap's. Close-ups: her jaw
  whole, no red (a faint grey smudge of the body's painted old hair is left beside the hair); the hoodie man and the
  older woman unchanged.
  Run: `python -m tools.characters.generated.person <name> <sources> <out> [--from <step> | --only <step>]` (head
  2 min, hair 5, swap 1.5, rig 3.5, cloth 5 to 10 at nice 19; the render some hours: 13 sheet frames and the 96-frame
  film with 240k strands, 5.7 GB).
- **The hair lies on and over the clothes** (`over_cloth.py`, laid by `blender_person.hair_over_cloth` at every
  drawn frame, `posed_at`; 2026-11-28, owner's close-ups: the stairwell woman's hair ran through her puffer's high
  collar standing and walking, and had since af909fbfd kept the body's own collar). The strands ride the Head
  rigidly and the cloth moves on its own, so each frame every strand near a garment is followed from its root, its
  rest steps carried along, and a step that meets the garments as they stand then is slid along the cloth CLEAR_M off
  it on the side the strand came from (a garment is two-sided and wound either way: never the normal's side), its
  length kept.
- **A man's beard comes through the whole route** (b_hoodie_man, 2026-11-27): `blender_person.groomed` lays the hair
  step's beard skin and beard strands as `blender_sheet.groomed` does (without them the painted beard was taken off
  and the head's hollow showed as a flat brown slab). **A hood is the garment under the jacket**: `cloth.allowed`
  lets the T-shirt kind show round the neck off the arms (ROUND_NECK_M under Neck2), so a hoodie's grey hood over an
  overshirt is skinned with the hoodie, not hung torn on the jacket's sim mesh, and the jacket's yoke rides where it
  meets it. **The jeans ride no arm** (`cloth.jeans_off_arms`): TRELLIS.2 fuses the hands to the thighs and
  still_rig skins those points onto the hands, so with the arms kept out the jeans ballooned out at the hips (only the
  laid hands' own points keep the hands'). **A face no kind's place allows takes the nearest paint's kind**
  (`kinds_of`): argmin over all-infinite distances gave KINDS' first, the head, and those faces were drawn skinned
  to the forearms as black wedges. The beard takes the mouth's piece under the lower lip down to the chin
  (`beard.holes_in`, LIP_UNDER_NOSE_M): a pale chin joined to the lips stayed skin.
  Round 2 (2026-11-28, the hoodie man, ray cast off the standing views and the close-ups): the brown straps from his
  hips to his hands were 459 rig faces before his thighs (the hand lumps' leftover paint, hanging from the forearms,
  under the jacket's hem): no kind's place allowed them, they took the jacket's paint and rode the forearm and the
  hem at once. An arm's face under the jacket's hem within LEG_FUSED_M of a leg's is the trousers
  (`cloth.fused_to_leg`) and wears the trousers' paint round it (`cloth.fused_trousers`, `painted_over`); the jacket
  keeps the arm at the points it shares with them (with the jeans' weights there, two slivers stretched hem to
  wrist). The chin's pale knobs were the beard skin itself, 1.5 to 2 cm across, passed by Taubin's pass band
  (0.11): beard.TAUBIN's is 0.01 now. The beard's density is read off the close-up into the style
  (`beard_density_m2`), and the neck under it wears a stubble shadow fading over NECK_STUBBLE_M (`neck_stubbled`).
  The hood's rim by the jaw lost faces to the cut (only the cloth's garments were kept; now every clothes kind,
  `clothes_of`) and an 858-face piece of its shaded inside, read as the plaid, hung on the jacket's sim mesh
  (`cloth.hood_inside`). **The old hair painted over keeps its own texture places and its texels are painted again**
  (`painted.py`, run by `blender_cloth.painted_over`; 2026-11-28): the hood's inside drew light and dark shards
  (22658 of its 51378 pixels in the front close-up were that hair, each face one donor face's flat paint). Each corner
  given its nearest donor's place streaked it across the atlas' seams, and one UV island per face read the charts'
  dark edges: the shell's atlas is 43698 islands over 342k faces. Now each texel a bilinear read of such a face
  reaches (`TEXEL_REACH`: its triangles are mostly finer than a texel) takes the paint at its nearest point on its
  kind's surface, reading only donors 1 cm clear of the old hair (`CLEAR_M`: the collar's own texels round the hair
  hold its dark) whose paint is like the kind's (`kind_like`); read without them, the stairwell woman's collar top
  took paint at a median 0.27 sRGB against the collar's 0.45. The shell's materials share one picture: kept per material, the last
  unpainted copy was written back over the paint. Left: the hood's geometry lumps, one dark shard at its lower rim,
  and the stairwell woman's jaw flap (old hair hanging 3 cm off the collar, now in its sage; a quarter of her
  painted collar faces hang as far, so taking such faces off is not a safe rule). (2) The dark jagged line under the
  beard (the separate beard skin's open rims): gone with that skin, below. (3) The body's own neck
  under the cut paler and pinker than the head's: toned, below. (4) Dark trouser lumps at the thighs where the
  hands' lumps were.
- **A man's beard is the photo's own** (b_hoodie_man, 2026-11-28; two rounds of strand tuning on a separate smoothed
  beard skin, its points painted, read as a flat brown mat with a hard edge and a dark line under it). The skin step
  of a man whose style says `beard` (`head.made(beard=True)`, `--beard`) lays the photo over his beard too: its share
  (`skin.hair_share`) is where the photo's lightness spreads over 0.7 mm and it is coloured (his beard 6 to 10, his
  neck's stubble 4.4, his lips, cheeks lit and shaded and the hood 3 to 4: read by darkness, his shaded cheek was
  beard), the photo's beard joined to the face (`photo_beard`: `face_mask` drops a beard's cheeks as head hair) is
  SAM 3's "beard" (SAM License) on the face's beard places within the jaw line (`beard_read.py`, written into
  marks.json as run-length rows: `uv run --no-project -p 3.12 --with torch==2.13.0 --with torchvision==0.28.0 --with
  transformers==5.24.1 --with pillow python -m tools.characters.generated.beard_read <close-up> <marks.json>`, this
  PC's card, under a minute; the hair step takes `--marks`; #223 beard50, 2026-12-05: read by colour and texture it
  lost his moustache, his chin's middle and his left cheek and took a blob on his neck), the model's
  painted beard no head hair (`model_hair_free`), the lumps' slope read smoothed (`beard_facing`: point by point the
  moustache wore the photo in specks). The photo's light is fitted off the skin round the beard (read on its hairs,
  the beard was taken for a hollow's shade: the texture's chin L 40 against the photo's 25), its gloss is never
  pressed (`beard_kept`: deep in the beard no plain skin gave a matte and a cheek went black), its paint is never
  toned (the hair step reads the beard off it), and it takes no light under the skin and no oil (`thin_dark`,
  `tzone`); the head's beard faces all wear the skin's material (`blender_person.beard_skinned`). The hair step
  smooths the head's own beard faces in place (`__main__.beard_laid`, through kept.glb and pieces.npz's `hair_laid`)
  instead of laying a separate skin; the strands root on them as before, and the neck's stubble shade wears the photo
  beard's flattened colour (`skin.beard_colour`; its lowest centimetre on the model's front is the photo's neck skin,
  L 65: the photo's jaw is smaller). Look at the 900 px close-up beside the photo: only it says whether the beard
  reads trimmed with the skin through it.
- **The body's own neck under the cut wears the head's skin** (`blender_person.neck_skinned`, the numbers in
  `head_swap`; 2026-11-28: the hoodie man's neck in his hood opening was the body model's flat pink paint in the
  glTF's material under his photo's skin). Its skin kind's faces from just over the cut to NECK_TONE_UNDER under it,
  painted as skin (`skin_like`: the kinds alone held the older woman's white scarf), take the library's skin as the
  head does (`blender_skin.library_finished`; its pores on their rest points in metres), their paint moved in Lab
  onto the photo's skin the head wears just over the cut (`photo_near_cut`, `neck_move`: medians matched, the spread
  never widened), whole under the cut and eased out down the neck (`neck_share`); the head's own paint over the cut,
  the body's at the cut, takes the same move eased over PAINT_BAND. Where it meets the head's lower edge its paint is
  eased onto the head's own colour there over SEAM_FADE_M (`seam_offsets`: one median move left a line at the photo's
  shade under the jaw), and a bearded man's neck stubble runs down it at the share the head's skin over the cut wears
  (`stubble_carried`: fading from the beard alone it stood bare). The stubble step now runs after the garments, on the
  neck's material too. Left: the neck's lowest rim at his hood keeps the paint's own darker pink band; the stairwell
  woman's neck shows a faint pale highlight where its faces turn up at her shirt's edge (the oil coat on the body
  model's ledge); the older woman's scarf rim keeps a few pink flecks labelled skin, joined to her neck under the head.
  Its target is the photo's skin over the lower face (`photo_on_face`, NECK_FACE_BAND), never the photo under the jaw:
  the skin step's light fit, facing down there, lifted it to L 76 against the face's 60 (his lit neck in the photo 57
  to 65) and the neck drew pale; the photo under the jaw is toned onto the same face skin, eased out over
  NECK_PHOTO_BAND (`jaw_toned`). **The seam is bridged, not hung** (2026-11-28): the body's own neck faces reaching
  over TRIM_UNDER under the cut by the head are cut level there (`shell_trimmed`: taken off face by face their top
  stood over the head's edge as a sawtooth), the skirt's copies land on the body's neck within LAND_REACH (`landed`:
  hung down and in, it stood as a pleated band in front of the older woman's slimmer neck and showed as a tab
  through the hoodie man's), and the skirt is painted the head's mean colour round its point (`skirt_painted`: worn
  as its points' texture places, each edge texel drew down it as a stripe; places over the edge lie in other atlas
  islands and read garbage). Left: the older woman's skirt still shades as vertical pleats (the edge's zigzag; smooth
  faces changed nothing), a faint step where the hoodie man's head edge meets his neck, and his neck's stubble.
  Look at the close-ups: a front and a three-quarter for the man, beside the photo.
- **head.glb's paint is the skin step's sRGB paint as written** (`head.paint_picture`): encoded again, it came out a
  washed copy (L 0.30 to 0.55), and the hair's labels and the swap's head wore it until 2026-11-27.
