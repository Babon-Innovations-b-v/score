"""A generated head gets real eyes behind its lids and its painted hair regrown (#223). Each break named below turns
its row red: each painted pupil
is found on the face (eyes.pupils, a pupil missed or found on a lid or brow turns it red), the eyeball sits behind
its lid margins with its cornea behind their rim (eyes.eye_depth: a ball bulging past the lids, or one sunk far
behind them, turns it red), the painted floor inside the ball is removed and nothing outside the lid opening is
(eyes.buried), the floor beside the ball is pushed straight back and no lid point moves (eyes.pushed: a lid pushed in
or a floor left standing turns it red), the wet line lies on the lids' inner rims round both eyes (eyes.wet_strip),
both eyes gaze at one point straight ahead (eyes.made's gaze, eyes.placed: a crossed or wall-eyed pair turns it red),
the iris's colour is read off the photo's iris (eyes.photo_iris: a colour read off the eye's white or the skin round
it turns it red), a lid margin is read where the lid stands, steep or gentle, never on a bump or a curve of the
painted floor (eyes.margin_along: a margin taken on the floor lets the floor beyond it cover the iris and turns it
red), and an eye with no lid margin over or under it is refused (eyes.eye_depth).

Shapes made here: a face as a height field (a curved front, a nose, two sunken lid openings with steep walls and a
flat painted floor, an iris and a pupil painted on each floor), its paint a small picture; a sphere with rings of UV
standing in for ICT-FaceKit's eyeball; a small photo of two irises on skin with a pupil and a highlight.

The hair, on a toy painted head (a ball, its top half pushed out as a hair shell and painted dark, a nose, a body
under it in a coat's colour): the labels cover the painted top and nothing else; the scalp leaves no hole over the
hair, stays under its shell and meets the skin at its edge; the strands root on the scalp, stay out of the head and
reach into the shell; a darker colour gets more melanin and a grey head white strands. Breaks that turn its rows red
(each applied once, seen red, reverted, 2026-11-26): every triangle hair whatever its neighbours
(`labels.HAIR_SHARE` 0: extra 119%); the scalp let out through the shell (`scalp.CLEAR_M` -0.03: 165 directions
through); the scalp tucked 6 mm under the skin (`scalp.TUCK_M` 0.006: a 5.7 mm step at its edge); the head's inside
let into the hair's volume (`volume.inside_of` and `volume.seen_from` saying nothing is inside the head: 32% of the
strands into it).

Round 3 of the hair (2026-11-27), each break applied once, seen red, reverted: the grey fit ignoring the spread
(`fibre.grey_fit` given none: white share 0.84 and melanin 0.96 for 0.7 and 0.6 on a made-up swatch table); the photo's
backdrop read by colour alone (`labels.CLOSEUP["smooth"]` unbounded: none of a silver bob as light as the backdrop
held); a hair-white bit the clothes' colours claim never a stray (`labels.over_clothes` saying nothing is over the
clothes: the forehead island 0% hair) or brows taken whatever their paint (`labels.BROWS_DARKER` -inf, round 2's
rule: 0%), or never (+inf: the dark brows 100% hair); the forehead rooted wherever the paint says
(`strands.FOREHEAD["deg"]` 0: roots 3 cm over the eyes).

Round 4 of the hair (2026-11-27), each break applied once, seen red, reverted: the redness left out of the fit
(`fibre.coloured_fit` giving redness 0: the warm dark head none); the neck's back not reaching the scalp's foot
(`scalp.nape_of` ignored: the tube's back at z -0.029, not -0.079); the forehead's floor under every style
(`strands.grows_here` always fringed: no roots 3 cm over the eyes with no fringe).
The scalp in front of the face (#223 face, 2026-12-16): a direction meeting nothing in front (an open mouth or
nostril of the head model) is no hole, so no scalp stands in the face to be read for the skin's paint (c's nose tip
read it as a flat brown patch). Break seen red, reverted: `scalp.scalp_patch`'s hole taking nothing in front too
(414 points in front of the face under the eyes).

Round 13 of the hair (2026-11-28), the jaw's corner: the neck closed round a hole the hair step left in a neck's side
40 to 80 degrees from its front, and the scalp held to a jaw's corner standing 20% out under the ear, never to an ear
as far out over it. Breaks that turn these rows red (each applied once, seen red, reverted): the neck kept on its
back half alone (`scalp.neck_reach`: 0.0 of the hole's rays meet it); its back not held to the nape where nothing is
met (`scalp.NAPE_COS` 2: the back at z -0.0866, past the scalp's foot); the jaw never held (`scalp.EAR_LOWEST_M` 1 m,
or `scalp.JAW_OUT` 0: the jaw's directions left out of the scalp); the ear held as the jaw (`scalp.EAR_LOWEST_M`
-1 m: 51 directions held to the ear's skin).

Ready-made garments (worn.py, #223 step 2e, 2026-11-30), each break applied once, seen red, reverted: the moves
spread with no evenness (`worn.spread` stiffness ~0: neighbours 1 cm apart); no one-sided faces found
(`worn.unoriented` empty); the paint
left untoned (`worn.toned_paint` passing it through: its median 72 L off the photo's); the arm turned the wrong way
(`worn.arm_posed` with the turn's sign flipped: -10 degrees); the film read from the first walk on
(`worn.drawn_frames` with every walk counted after the first: passing at frame 3, four film frames); a sleeve left
its length (`worn.sleeves_to_wrists` ending 10 cm past the wrist: 0.85 m); the forearm never read (no weights on it:
the face past the cuff kept) or nothing covered (`worn.first_hits` meeting nothing: the face through the jacket
kept).
The women's clothes (#223 wdress, 2026-12-01), each break applied once, seen red, reverted: a short sleeve drawn to the
wrist (`worn.sleeves_to_wrists` with no short-sleeve rule: the tee's sleeve moved); every pair left out (`worn.layer_pairs`
with `every` ignored: the roll-neck never under the coat); the hold's reach ignored (`under_hold` reading every
hit within LAYER_REACH_M: the far point held by the outer cloth); a trouser leg moved whole from the hip
(`worn.legs_centred` with no ease: 10 cm at 9 cm under the hip); a grey paint scaled and turned (`toned_paint` with
no CHROMA_LEAST: the speck's chroma 80); slits left open (`slits_welded` merging nothing).
The women's clothes round 2 (#223 wdress2, 2026-12-01), each break applied once, seen red, reverted: the sleeve read as
every point (`worn.sleeve_alone` all true: the side panel pulled the pose to -15); no drawn face across a cut
(`across_cut`'s jump never met); a paint's chroma spread kept whole (`worn.narrowing` 1: the crimson's chroma stayed
far over the photo's); a piece's faces kept whatever their paint
(`piece_of` with no colour limit: the coat's camel kept); wide legs centred with nothing kept apart (`legs_centred`
`apart` 0: their inner sides met at the middle); a hue spread kept whole (`toned_paint` with HUE_KEPT_LEAST 0: the
crimson patch stayed 30 degrees off); a leg's folds left (`legs_rounded` with LEG_FOLD_M 1 m: the fold stayed 3 cm
in).
Step 2g (2026-12-01), each break applied once, seen red, reverted: the drawn depth read as none (`worn.drawn_depth`
zeros: 0 mm for 3 and 8); the cuff pressed with the sleeve (`sleeves_to_wrists` with no cuff band: its spacing under
1 cm); the collar left standing under the hood (`worn.collar_turned` a no-op: 6 cm over the fold); the model left where it lies
(`worn.drawn_out` returning it: moved 0 mm). The collar turned alone (#223, 2026-12-16), each break applied once,
seen red, reverted: the hood's fold read off its drape under the neck joint too (`worn.fold_line` unfiltered: the back
under the joint turned down); the shoulders turned with the collar (`worn.collar_of` its band alone: the flat shoulders
moved). The hood out over the turned collar's top alone (#223, 2026-12-16), each break applied once, seen red, reverted:
`worn.over_collar` keeping every lying point (the drape out over the jacket down to its foot: -0.1); the jacket's sheet
ended 5 cm over its top edge (`layered.over_top`: the near shell's faces over it from 0.067, not 0.017).
Step 2h (2026-12-01), each break applied once, seen red, reverted: the fit's move left off the drawn model
(`worn.averaged` zeroing moves: 0 mm for 1 cm); the outer cloth's offset taken however far (`outer_followed` reaching 1 m: 0.94 at 8 cm);
the specks left (`worn.specks_lifted` passing the luminance through: the blotch 0.1); the arms drawn as the run turned
them (`worn.arms_turned` a no-op: the hand not moved in).
Step 2i (2026-12-01), each break applied once, seen red, reverted: the skin beside the bare skin hidden too
(`worn.skin_covered` without its keep: the skin 2 cm inside the sleeve's end left undrawn); the garment met however
far (`first_hits` reaching 1 m: the middle hidden with the sleeve out of reach).

Round 2 of the hair (2026-11-26): the skin at the hole's edge is laid onto the scalp (`scalp.laid`, over the toy with
its hair's foot raised 3 mm more into a lip, standing up to 11 mm); the layer runs from the scalp's side to the outer
surface of a 2 cm spherical shell (`volume.layered`); the grooves of a corrugated plane and the streaks painted 30
degrees off a plane's u axis are read as its flow (`flow.grooves`, `flow.streaks`); a picture of straight strands
reads straight and of strands waving 5 mm every 4 cm their wave (`curl.curl_of`); the roots fade into the skin over
4 mm, none on the chin, and a beard thins out to its edge under the chin (`strands.hairline_fade`, `grows_here`,
`beard.neck_kept`). Breaks that turn these rows red (each applied once, seen red, reverted): `scalp.laid` returning
the points unchanged (a 7.7 mm lip); the layer turned round (`volume.layered` giving 1 less it); the normals' tensor's
axes read largest first (`flow.tensor_axes`: the groove read across the grooves); the strands' way read across them
(`curl.strand_ways` less a quarter turn: neither picture right); `strands.FADE_M` 2 mm (full at 2 mm);
`strands.LOWEST_UNDER_EYES_M` 1 m (roots on the chin); `beard.NECK_UNDER_NOSE_M` 1 m (the beard's edge kept whole).

The head swap (`head_swap.py`), on a toy head (a squashed sphere with a nose, an ear and a bun) moved by a known
similarity (scale 0.3, a turn, a shift): it is found again from its points, exactly by the least-squares similarity
(which fits a turn, never a mirror, even onto the toy's mirror image) and to a millimetre (under the points' own
spacing) by the two-way trimmed ICP from a start 15% off in scale and 8 mm off in place, upright as the real starts
are, with a sixth of its points stray; the scan's best scale is read between its steps (the vertex of the parabola
through the least miss); the seam's weight is all body at the cut and none at the band's top; a UV triangle's texels
are those inside it; and the head-to-body matrix written for the glTF files moves a glTF point where the Blender
matrix moves it. Breaks that turn its rows red (each applied once, seen red, reverted, 2026-11-26): the rotation's
reflection guard dropped (`sign` left the identity: the mirror image fitted by a reflection); the scale read over the
target's spread, not the source's (`target_centred.var`); the ICP fitting every pair, not the kept share (`kept`
1.0: the strays pull the fit off); `lowest` returning the scanned step (0.26, not 0.257); `head_swap.eased` rising,
not falling, with height; `gltf_matrix`'s frame change applied on one side only (`blender_matrix @ to_blender`).
The seam: a head path that doubles back is laid along the body's path keeping its order, every target on the body
path, where each point's nearest body point does not (`head_swap.laid_path`); a ragged two-walled head band laid onto a
body cut edge 2 to 5 mm in front lays its outer wall's edge on the body's exactly and folds none of its faces
(`head_swap.seam_shifts`). Breaks that turn their rows red (each applied once, seen red, reverted, 2026-11-27): the
isotonic hold dropped (`isotonic` returning its values: the targets run back on the doubled leg); the outer wall not
chosen (`outer_paths` taking every edge: both walls joined into one path, the outer edge laid off the body's). A
cut just under the jaw meets the neck as one loop each side: the head's loop is laid all round the body's, once round
(`laid_path`'s `closing`). Break (applied once, seen red, reverted, 2026-11-27): the loop read as an open path
(`closing` 0: the isotonic fit pooled the head's loop onto the body path's ends, an older woman's edge 3.5% laid).

The skin, on a flat front painted with soft blobs and a photo of it under a known map: the photo is found from a start
4 px and 2% off to within a pixel (`skin.registered`); a shading that follows the normal is divided out, a highlight's
excess mostly pressed off and recoloured to the skin's, plain skin kept (`skin.shading`, `skin.gloss_free`); a point
wears the photo only facing forward, on the front, inside the photo's face and clear of the eye's floor, and the T-zone
holds the nose, not the cheek (`skin.grid_share`, `skin.point_shares`, `skin.tzone`). Breaks that turn its rows red
(each applied once, seen red, reverted, 2026-11-26): one search of half a millimetre (`skin.ROUNDS` (0.0005,): 8.7 px
off); no shading taken off (`skin.SHADING_RANGE` (1, 1)); no gloss pressed (`skin.GLOSS` left 1); every slope facing
(`skin.FACING` (-1, -0.5): the turned side wears the photo); every point on the front (`skin.VISIBLE_M` 1: the hidden
point wears it); no fade at the eye (`skin.EYE_CLEAR_M` below 0: the eye's floor wears it).

The lids (`lids.py`), on two spheres behind a flat face 4 mm in front of them, each opening an ellipse 13 mm tall over
a deep floor, the photo's 9 mm: the refined mesh keeps its area, leaves no crack and carries its UVs; the photo's
opening is read round each eye at its own scale and held inside the ball; after the reshape the opening's top and
bottom lie on the photo's, the lid's front LID_M over the eye just outside them and no lid point inside the eye; upper
lashes root just outside the margin and rise, lower ones fall, all leaving forward; a brow's hairs grow where its photo
is dark and lie on the skin; a painted brow is painted over with the skin round it. Breaks that turn their rows red
(each applied once, seen red, reverted, 2026-11-26): only the chosen triangles split, their neighbours not closed
(`lids.refined`); the corner hold dropped (`lids.photo_outline`); the lid's front 3 mm over the eye
(`lids.lid_profile`); the points not moved across (`lids.moved_across`); the lid let 3 mm into the eye
(`lids.reshaped`); the lashes' curl turned round (`lids.lid_lashes`); every brow place kept whatever the photo's
darkness (`lids.brow_hairs`); the brow left painted (`lids.unpainted`).

The whole head's run (`head.py`; 2026-11-26, round 1): a photo's iris (MediaPipe's circle 15% wide, a catchlight on
it) is unrolled onto the eyeball's UV with its pupil at the photo's share, no reflection left in the iris and the
white outside it (`eyes.iris_picture`); a photo with dense lashes gets the full lashes and one with a few fewer
(`lids.lash_share`); the paint's dark baked band is lifted to the skin round it, plain skin and dark hair left
(`skin.paint_shade`); a painted brow wearing the photo is skin (`skin.skin_triangles`). Breaks that turn their rows
red (each applied once, seen red, reverted): MediaPipe's iris circle taken as it is (`eyes.iris_found`: the pupil
read at 0.26); no reflection taken off and no detail clipped (`eyes.IRIS_PICTURE` catchlight 100, detail (0, 10):
the reflection ten times the iris); every photo full of lashes (`lids.LASH_PHOTO` full 0.01); no lift
(`skin.PAINT_SHADE` gain 1); the photo's share ignored (`skin.skin_triangles` with no shares: the brow left).
Round 2 (2026-11-26): a point on a steep side is on the front (`skin.visible`); the paint on the skin is given the
photo skin's mean and spread, the hair left (`skin.paint_toned`); a hidden layer stays behind the face the lid's
move pulls forward (`lids.layers_kept`). Breaks that turn their rows red (each applied once, seen red, reverted):
no slope allowance (`skin.VISIBLE_SLOPE` 0: the steep point is paint); no broad scale (`paint_toned`'s
`broad_scale` 1: the rust patch and shade band keep their spread); the mask ignored (every texel toned: the hair
too); nothing hidden (`lids.LAYERS` hidden_m 1: the hidden layer pulled onto the face).
Round 3 (2026-11-27): a hollow the model's front shuts reads shut and the photo's darker, warmer light in it is
divided out per channel (`skin.occlusion`, `skin.shading`); the photo's fringe (strands with skin between, from the
top edge) and lid openings are left out of its face, its brows and a moustache under the pupils kept
(`skin.face_mask`, `skin.eye_openings`); the model's painted fringe wears no photo, its beard's middle may
(`skin.model_hair_free`); the share rises over EDGE_FEATHER_M from its outer edge (`skin.grid_share`). Breaks that
turn their rows red (each applied once, seen red, reverted): the old clip (`skin.SHADING_RANGE` (0.8, 1.25): the
hollow kept its shade); no occlusion term (`occlusion` all 0); every place hair (`skin.hair_zone` always true: the
moustache left out); no hair taken out (`hair` none: the fringe kept); no lid openings (`EYE_GROW_M` and the polygon
dropped); no feather (`EDGE_FEATHER_M` 1e-9: the edge at full share).
A bearded man wears the photo's own beard (b_hoodie_man, 2026-11-28): where its lightness spreads (hairs against the
skin between them) and it is coloured, under the pupils (`skin.hair_share`), and his model's painted cheeks are no
head hair (`skin.model_hair_free` with `beard`). Breaks that turn its row red (each applied once, seen red, reverted):
no chroma bar (`skin.BEARD` chroma 0: the hood's grey folds joined); no texture bar (`texture` (0, 1e-6): the shaded
cheek is beard); the beard's rows still head hair (`hair_zone`'s `beard_under` ignored).
His photo's beard is SAM 3's (`beard_read.py`, 2026-12-05: read by colour and texture it lost his moustache, his
chin's middle and his left cheek and took a blob on his neck): the instances holding a beard place of the face's
marks, kept as run-length rows in marks.json, within the jaw line (`skin.photo_beard`); a photo with no beard read is
refused. Breaks that turn its row red: no jaw line (the neck under the chin kept); an instance kept that holds no
beard place (`beard_read.holding` keeping every mask); runs one column short (`runs_of`'s end); no refusal.

The cloth (`cloth.py`), on toys: a grid painted jacket over jeans with a fleck of T-shirt and stray jeans faces in the
jacket comes out clean after the vote and the islands; a tube's distance over its surface from its top loop is its
height under it, so the jeans ride a waistband's width; a walk whose last frame repeats its first is a cycle a frame
shorter and its travel carries on cycle after cycle; the body under the clothes is pushed in to the margin under a
close shell and not at all under a far one. Breaks that turn its rows red (each applied once, seen red, reverted,
2026-11-26): no islands joined (`cloth.ISLAND_FACES` 0: 2 stray faces); the distance counted in edges, not metres
(`over_surface` lengths all 1); no closed cycle seen (`cloth.CLOSED_DEGREES` 0: 5 frames a cycle); the push read
the wrong way (`margin + over` in `cloth.pushes`).
The sim mesh (`cloth_mesh.py`), on toys: a body column inside a two-walled open garment tube with a sliver and a speck
is laid onto the inner wall as one manifold piece whose only rims are the tube's two ends; a needle left in a grid is
collapsed and two triangles meeting at a point are made two fans; points bound over and under a bent sheet come back
exactly at rest and are carried rigidly when it turns and moves, and a piece of mesh with no riding point rides
whole. Breaks that turn their rows red (each applied once, seen red, reverted, 2026-11-26): the last hit taken for
the first (`laid_over`'s `first`: the outer wall); no collapse rounds (`slivers_collapsed` rounds 0); no extra fan
(`fans_split`'s `extra` empty); a point that kept one collapse free to take another in the same round
(`slivers_collapsed` marking only the merged-away end used: [1], #223 hoodie sheet, seen red 2026-12-04); an inner
edge collapsed whatever its ends share (`link_holds` all true: [[8, 4], False], #223 coat hole, seen red 2026-12-10); an
edge collapsed to its middle whatever it turns over (`stays_upright` always true: [3], #223 c's rollneck, seen red
2026-12-11); a remeshed face left turned over (`unfolded` returning its points unmoved: [6, 6, True, 0], #223 c's
scarf, 2 crossings, seen red 2026-12-11); a capped pair left unflipped (`caps_flipped` returning its faces:
[1.7, False, True, 3], #223 c's trouser hem, seen red 2026-12-11); a rim cap's change taken whatever it leaves
(`change_holds` always true: the crowded corners lifted, [1, 0, 5, 6, 0.0, 3.75, True], #223 c's coat start, seen
red 2026-12-18); no lift (`rim_caps_cleared` trying `cap_laid` first: the cuff's face dropped, seen red 2026-12-18);
a merged point taken out of the rest alone (`merges_applied` leaving the start unrenumbered, seen red 2026-12-18); no
opening (`cap_opened` out of the ways: the crowded cap merged away, its row's corner gone), no merge (`cap_merged`
out: the inner point kept, 8 points), each seen red 2026-12-18; the offset
added unturned (`carried` without its frame); `anchored` returning `riding` alone.
Round 4 (2026-11-27), each applied once, seen red, reverted: the normals unturned (`skinned_normals`
returning its normals: the cloth shaded as it stood); the drawn surface not moved off its skinned place (`displaced`
returning zeros); the jacket allowed on a leg (`allowed` without `LEGS`: the shards
at the hem). Round 5 (2026-11-27), each applied once, seen red, reverted: a long coat's hem read off every face of a
band (`outer_share` the plain share: the hem stays at its start, 0.9 m); the scarf needing to stand 1 m forward
(`SCARF_FORWARD_M` 1.0: no scarf found); the paint read at the file's places as stored (`file_places` returning its
places: the top's red read as the bottom's blue); the under body's sRGB left unlinearised (`under_colours`: the
jacket's grey 0.5, not 0.214). Cloth round 5 (2026-11-27), each applied once, seen red, reverted: no skirt (`skirted`'s
share 0: the coat's middle on one thigh); `SHORT_LEAST` 0 (the 1 mm edge kept). Round 5's sleeve cut and its cover
went in cloth round 6 (they tore the drawn jackets), and their row with them. Cloth round 6, applied once, seen
red, reverted: `SKIRT_ARM_EASE_M` 1e-6 (the point 2 cm from a resting hand skirted whole, 0.54).

The colour (`colour.py`), on a toy front (a jacket painted dark grey-green with darker fold stripes over trousers
painted black, boots at the bottom painted as black as the trousers with a trace of red) and its photo (a sage
jacket with no stripes, navy trousers, brown boots): after toning, the jacket, trousers and boots each read within a
few Lab units of the photo's, and the jacket's painted folds keep most of their depth. Breaks that turn its rows red
(each applied once, seen red, reverted, 2026-11-26): no height in the clusters (`colour.HEIGHT_LAB` 0: the boots
fall in with the trousers and miss their brown); each cluster its own move (`colour.merged` and `garments` giving every
cluster its own garment: the fold stripes flattened to the photo's plain jacket); no spread kept
(`colour.SPREAD_RANGE` (0, 0): the folds gone). On a toy bust (dark hair on top, a face painted skin in its left
half and dark in its right, the hollow head's back seen through it, over a jacket painted dark grey-green; its photo
dark hair, a light skin face and a sage jacket), the hair and both face halves keep their paint within 2 Lab units and
the jacket still moves to within 6 of the photo's. Break that turns its row red (applied once, seen red, reverted,
2026-11-26): no body kept (`colour.bodily` all False: the face's two halves joined into one garment and moved to the
photo's skin, the dark half cream, as on b_hoodie_man's head). A swapped model (its head and body two primitives, each
on its own picture) is toned through the file: each picture keeps its size and each half's jacket reaches the photo's
sage. Break that turns its row red (applied once, seen red, reverted, 2026-11-26): the model read through trimesh's
`force="mesh"` (the old `model_of`: one 512 x 256 atlas written over the first picture, both jackets off the sage).
By place (2026-11-28): a shaded scarf texel seen on the scarf's place is lifted with the scarf though its colour and
height lie nearer the grey hair's kept cluster, the hair seen on its own place keeps its paint, a neck seen on a
turtleneck's place, like none of its clusters, keeps its paint; a point behind the front one, or seen edge on, is on
no place. Breaks
that turn its row red (each applied once, seen red, reverted, 2026-11-28): no place (`toned_lab` without `allowed`:
the shade kept grey); no fit (`alike` passed over: the neck took the turtleneck's move); no depth (`SEEN_DEPTH`
unbounded: the point behind on the place); no facing (`SEEN_FACING` 0: the point seen edge on on the place); the kept
body taking a place too (`place_clusters` without its `-1 not in worn`: the hair's place takes both clusters, and a
puffer's cuffs on the photo's hands kept their dark grey).

The tethered cloth (`cloth_tether.py`), on a curtain swung toward and away from a ball behind it, its top row riding,
feeling g toward the ball: the riding row stays on its targets, every point within its tether, none deeper toward the
ball than its target or the clearance, the loose cloth hangs over a centimetre off its targets and no edge stretches
past 5%; the gravity felt beyond the rest hang is none unturned, g times the square root of two turned a quarter and
twice g turned over; round a box body a point is inside only where all its nearest body points' planes say so. Breaks
that turn their rows red (each applied once, seen red, reverted, 2026-11-27): no retraction (`retracted` returning its
positions: the curtain into the ball past its target); one plane asked (`NEIGHBOURS` 1: 48 outside points pushed); the
whole of g felt (`turned_gravity` returning GRAVITY).

The whole person (`person.py`): the hair step's removed triangles are read back from kept.glb's faces, and a body
thinned to a third and moved by a known similarity is framed again from a start 5% and 3 cm off. Breaks that turn
their rows red (each applied once, seen red, reverted, 2026-11-27): the kept faces' keys read in another order
(`removed_faces` keying kept by its corners reversed: every face removed); the fit's scale held (`framed` with
`free_scale` False: the scale stays 5% off). And head.glb wears the skin step's paint as written (`head.paint_picture`;
break: encoded again by `head.picture`, 0.5 written as 188, the washed paint the whole person's first render showed).
The chin over the cut (`head_swap.chin_over_cut`, from which up the whole face rides the Head rigidly) is the lowest
slice of the face's middle column standing 2.5 cm forward of the throat; a column with no chin is refused. Breaks
(each applied once, seen red, reverted, 2026-11-27): the column's width left out (the shoulder read as the chin, 0.005);
the throat read as the column's highest slice (no chin found, the row's refusal raised).
The cut's level is read off the swapped head (`head_swap.chin_under_crown`: the first slice of the face's middle
column 2.5 cm behind the nose's front), the hood keeps the chin the head's (`kept_region`'s `chin`) and a cut that
took the chin is refused (`chin_whole`). Breaks (each applied once, seen red, reverted, 2026-11-27): the chin read as
the first 1.5 cm drop from one slice to the next (the nose's underside read as the chin); the hood's chin clause left out
(the chin under the hood's depth given to the neck's reach and dropped: the stairwell woman's torn lower lip). The
face's middle column runs through the nose's tip (`head_swap.face_column`), never the body's axis, and the hood keeps
the chin within the column's reach from the chin's bottom to the hood (`face_reach`). Break (applied once, seen red,
reverted, 2026-11-28): the column on the body's axis (a face 3.4 cm off it read on the chin's side, its front 0.045,
the chin dropped: the stairwell woman's torn chin under her lower lip).
A scarf rides from where it meets anything over the chest (`cloth.riding_of`, `cloth.borders` reading each face pair
both ways). Breaks (each applied once, seen red, reverted, 2026-11-27): the scarf's border read off the head and
skin alone, and `borders` reading each pair one way (the turtleneck's collar met at no point: the scarf rode whole).
Round 14 (2026-11-28): JAW_BAND under the hood's depth the head keeps its faces within the face's reach all round
(`head_swap.kept_region`; the stairwell woman's hood at 0.125 cut her jaw's corner, whose skin reaches 0.132, and
its open edge showed the neck tube as a dark red flap), and the neck tube runs all round under the skin from
`scalp.JAW_KEPT_M` under the eyes down (kept in front only where nothing was met, its far side showed under her jaw
as a dark red line). Breaks (each applied once, seen red, reverted): JAW_BAND 0; JAW_KEPT_M 1 m.
Under the hood's depth the head model keeps only its neck (`head_swap.kept_region`): its throat in front kept, a chin's
underside turned down kept, its own collar standing 10 cm out in front and at the side given to the body, a face
inside a neck ring turned in refused. Break (applied once, seen red, reverted, 2026-11-27): the front kept whole
again (the head's front collar kept: the stairwell woman's torn collar shards). Under a hood open in front (a
hoodie's, `open_front`) the whole front is the head's down to the cut, its side still the body's. Break: `open_front`
ignored (the hoodie man's chin and beard given to the body, whose own longer beard stood under his face as a dark
lump).
The T-shirt, the garment under the jacket, may show round the neck off the arms (`cloth.allowed`, ROUND_NECK_M: a
hoodie's hood). Break: `round_neck` left out (the hoodie man's grey hood read as the jacket, torn on its sim mesh).
The jeans' own points ride no arm (`cloth.jeans_off_arms`). Break: the call left out of `made` and the row's
zeroing skipped (the hoodie man's jeans fused to his hands ballooned out at the hips as his arms were kept out).
A face no kind's place allows takes the nearest paint's kind (`cloth.kinds_of`). Break: the `nowhere` fill left
out (argmin over no allowed kind gave the head: the hoodie man's trousers fused to his forearms drawn as wedges).
An arm's face under the jacket's hem within LEG_FUSED_M of a thigh's is the trousers (`cloth.fused_to_leg`). Break
(applied once, seen red, reverted, 2026-11-28): LEG_FUSED_M 0.2 (the hand held out beside the thigh taken too).
A jacket piece wholly round the neck and bordered by the T-shirt kind is the hood's (`cloth.hood_inside`). Break
(applied once, seen red, reverted, 2026-11-28): the `outside` term left out (the collar reaching down taken too).
A beard is as dense as its style's `beard_density_m2` (`beard.beard_strands`). Break (applied once, seen red,
reverted, 2026-11-28): the style's density unread (beard.DENSITY alone: ratio 1.0).
A dense beard (beard3, 2026-12-01): its roots thin out to the cheek's edge over EDGE_FADE_M, its chin's hairs longer
and greyer by the style's chin length and grey share (`beard.chin_weight`, `beard_lengths`, `beard_white`), the
moustache turned out to its side (`grown_way`), and the skin under it one even shade of the face's own tone
(`body.under_beard`). Breaks (each applied once, seen red, reverted): the old `neck_kept` (the cheek's edge kept whole:
first False); `chin_weight` none (the chin 7 mm and 5% grey); `chin_point` the lowest root (the throat: the chin 5% grey); MOUSTACHE_OUT 0 (the moustache straight down);
`under_beard` passing the paint through (spread 0.55).
A trimmed beard (beard5, 2026-12-01): the skin under it laid smooth and set in, never within MOUTH_HELD_M of the
mouth's rim (`body.mouth_held`, `beard_inset`), its chin's grey share to GREY_FULL_M and out by GREY_REACH_M
(`beard.grey_weight`), its grey strands WHITE_THICKER and its moustache's MOUSTACHE_THINNER. Breaks (each applied
once, seen red, reverted): `beard_inset`'s `held` ignored (the lips moved); `grey_weight` back to `chin_weight` (under
the mouth's corner 0.1 grey); MOUSTACHE_THINNER 1 (the moustache's strands as thick as the cheek's).
A beard's colour is its dense hairs' (#223 beard55, 2026-12-05: the photo beard's darker half mixed in the lit skin
between the hairs and the hoodie man's beard drew ginger): the darkest HAIR_SHARE of its pixels that are no grey
hair's (`beard.hairs_colour`); its hairs are full FULL_FROM_EDGE_M in from its edge. Breaks (each applied once, seen
red, reverted): HAIR_SHARE 50 (the read L 62.7, the skin, for the hairs' 6.5); FULL_FROM_EDGE_M 0.012 (the roots 5 mm in 4 mm long).
A jeans hem resting on a shoe turns with the foot (`cloth.hem_on_shoes`). Break (applied once, seen red, reverted,
2026-11-27): HEM_SHOE_M 0 (the hem left on the shin, sliding in and out of the shoe).
A garment's seam to a skinned kind takes none of the cloth's move (`cloth.seam_eased`). Break (applied once, seen
red, reverted, 2026-11-28): SEAM_EASE_M 1e-9 (the seam moved in full: the jeans stood off the shoes and the puffer
off its own neck by up to 1.5 cm, ragged hems and a torn collar top).
A cloth garment's weights are smoothed over its own surface (`cloth.weights_smoothed`). Break (applied once, seen
red, reverted, 2026-11-28): WEIGHT_SMOOTH_ROUNDS 0 (the foot's speckled share tore the hems into fins at each stride).
still_rig's fan across the cut's loop (`person.neck_fans`) is found, the neck tube and a fan far under the cut kept.
Breaks (each applied once, seen red, reverted, 2026-11-27): `FAN_BAND` 1 (the armpit's fan taken too); `FAN_OFF_M` 1
with `FAN_MIDDLE_M` 1 (no cut fan found); `FAN_MIDDLE_M` 1 (the wedge reaching out over the band kept); 2026-11-28:
`FAN_SHARED` 10**9 (8 of the collar fan's 26 faces, those along the tube,
kept: the stairwell woman's pleated neck). The head's open edge at the cut is hung with a skirt (`head_swap.skirt`).
Break (applied once, seen red, reverted, 2026-11-28): the skirt's triangles turned as the edge (first, second,
copy), not as its neighbour (half the skirt facing in, drawn from inside as dark wedges).
The Head's share on the body's neck under the cut is moved down the neck chain by height (`person.neck_chained`).
Breaks (each applied once, seen red, reverted, 2026-11-28): the Head's share kept (`moved` 0: the stairwell woman's
front neck hung 0.42 from the Head under the Neck1 joint and folded into pale shards as she walked); NECK_UNDER
1e-9 (the share taken off all at once at the cut: the rig's neck left the head's skirt and showed through it).
The rig's faces round the neck by
where they came from (`person.neck_roles`): the body's own collar over the cut released, the head's neck and the body
far under the cut not; the head's faces on its hair read as the hair, those on its skin not. Breaks (each applied
once, seen red, reverted, 2026-11-27): `RELEASE_BAND` 1 (the body far under the cut released); `HAIR_ON_M` 0 (the face
on the hair not read). Faces round the neck released from still_rig's head part take their kind by paint
(`cloth.kinds_of`): one painted as the jacket the jacket, one as the skin the skin (skin's place or not), one as the
hair the head, one never released the head. Breaks (each applied once, seen red, reverted, 2026-11-27): `released`
left out of the head's mask (all four the head); the skin's place kept (the released skin face the jacket); no hair
read (the old hair the jacket); the skin's anywhere for every released face (the shoulder's scarf the skin, whole
person round 7: brown blotches on the older woman's scarf). That old hair is painted over as the kind it lies on (`cloth.painted_over`: taken
off, it opened the collar's top over its black hollow), its own points weighted as that kind's nearest point. Breaks
(each applied once, seen red, reverted, 2026-11-27): the head kept as a target (the second old hair the head); the
weights left as they were. Drawn, the old hair's own texels are painted again with the garment's paint at their
nearest points on it (`painted.repainted`), every texel a bilinear read of a triangle reaches, and only paint like the
garment's (`painted.kind_like`). Breaks (each applied once, seen red, reverted, 2026-11-28): the donor triangle's
first corner read for the whole triangle (a flat paint); TEXEL_REACH 0 (the tiny triangle given none); LIKE_SPREADS
100 (the dark read). The skin's matte is read over plain skin (`skin.plain_skin`) and a socket's shade deeper than the
fitted line is taken off (`skin.hollows`), a stain on open skin kept. Breaks (each applied once, seen red, reverted,
2026-11-27): `skin.MATTE_DARK` 0 (the skin between a brow and the lashes pressed as a highlight); `skin.HOLLOW`'s
`shut` (5, 6) (the socket left 18% dark); `shut` (-2, -1) with `MATTE_DARK` 0 (the stain lifted).
The body's own neck under the cut takes the head's skin (`head_swap.neck_move`, `neck_share`, `skin_like`,
`stubble_carried`, `seam_offsets`; the hoodie man's neck a flat pink slab under his photo's skin, 2026-11-28): its
pink paint moved in Lab onto the photo's skin median, its spread never widened; the move whole under the cut, eased out
down the neck and over the head's paint band; a neck's paint is skin, a white scarf's or a black collar's not; the
head's stubble share carried down the neck; the seam's colour whole on the head's skin, none past its fade. Breaks
(each applied once, seen red, reverted, 2026-11-28): NECK_SPREAD (0.67, 1.5) (the paint's blotches widened);
`neck_share` 0 under the cut (the neck left pink); SKIN_CHROMA 0 (the white scarf read as skin).
The neck is toned to the photo's skin over the lower face, not under the jaw (`head_swap.photo_on_face`; the light fit
lifted the hoodie man's under-jaw to L 76 against his face's 60, 2026-11-28), the skirt's copies land on the body's
neck within reach (`landed`), and the body's neck is cut level under the head (`level_plane`). Breaks (each applied
once, seen red, reverted, 2026-11-28): NECK_FACE_BAND (0, 0.02) (the under-jaw read); `landed` with no reach (the far
copy dragged 3 cm); `level_plane`'s normal negated (the plane's up turned down).

The strands laid on and over the cloth (`over_cloth.laid_over`; the stairwell woman's hair through her puffer collar,
2026-11-28): strands hanging down through a sloped plate wound face down (a two-sided garment's normal points either
way) lie on its top CLEAR_M off it with their steps' lengths kept, slide off its low edge, and a strand beside it is
not moved. Breaks that turn the row red (each applied once, seen red, reverted, 2026-11-28): the side read off the
face's normal alone (`slid`'s side 1: the hair pushed through to the plate's underside); the voxel reach without the
step (`voxel_size` of the edges alone: the crossing steps never looked at); the length not kept (`slid`'s
keep_length dropped: steps shortened on the plate).

Hair never passes through the skin and a beard never into the nose (#223 hair fix, 2026-12-01: the hoodie man's hair
through his ears, his moustache into his nostrils): a strand hanging through a skin plate lies over it from its second
point, one rooted just under it and one beside it unmoved (`strands.off_skin`); the nose's base is read where the
face's middle stops receding (`beard.nose_base`), and a beard strand rooted at the nose is dropped and one growing into
it ends before it (`beard.off_nose`, `over_cloth.ended_before`). Breaks (each applied once, seen red, reverted,
2026-12-01): `off_skin` returning its strands unlaid; SKIN_HELD_POINTS 1 (the strand rooted under the skin slid off its
root); `nose_base`'s column not kept in front of the head's middle (the back of the head read as the nose's front: the
base 2 mm under the tip); `ended_before` keeping every strand.

No beard on the ears and no beard root piled on an earlobe or a nostril's rim (#223 beard, 2026-12-01: the hoodie man's
stubble on both nostril rims, a dark whisker clump at each earlobe, black blotches in his ears). The beard's room ends
EARS_FRONT_M in front of the head's middle (`beard.beard_room`), and a strand is moved onto the body's skin along its
root's own way out of the skin (`over_cloth.rooted_along`), dropped where it meets no skin or skin edge-on. Breaks
(each applied once, seen red, reverted, 2026-12-01): EARS_FRONT_M -0.01 (the old reach, 1 cm behind the middle: the
earlobe kept); the skin's closest place in place of the cast (the root laid on the flap); no cast out along the way (the
buried root dropped); ROOT_FACING 0 (the edge-on root kept).

The beard roots on the photo's own beard (#223 beard53, 2026-12-05: read off the paint, the hoodie man's beard ended
under his jaw on a ragged, blotchy edge with roots on his neck). SAM 3's read under the jaw line is the neckline's
depth (`beard.neckline_depth`); the beard is carried down the head's own jaw front while the read holds and the head
stays within JAW_RECEDE_M of the line's depth (`beard.jaw_front`: the generated jaw is bigger than the photo's); the
jaw's underside, facing down, is a beard's within that depth of it and the neck's front, facing up, never
(`beard.under_jaw`). Breaks (each applied once, seen red, reverted, 2026-12-05): the depth read off the clipped beard
(0 mm); the carry's recede test left out (the neck taken); UNDER_FACING 1 (no underside); the facing test left out
(the neck's front taken).

The photo's light is fitted to the model's normal smoothed as the photo is (`skin.shading`; the older woman's face
washed out with deep wrinkles, 2026-11-28: the 0.5 mm grid's own creases were divided into the face texture as light
and dark lines beside each fold). Break (applied once, seen red, reverted, 2026-11-28): the normal read per pixel
(main's `shading`: the 2 mm crease ripple left in the flattened photo).

The close-up's own light comes off the face in brightness only (`skin.delit`, #223 face, 2026-12-01), a mole,
freckles and a red cheek kept, and TRELLIS.2's paint lit from one side comes back even, its hair untouched
(`skin.paint_delit`). Breaks (each applied once, seen red, reverted, 2026-12-01): `delit`'s gain all ones (main's:
cheeks 1.18, spread and the low patch red); the sides not evened and nothing lifted (`sides_evened` ones,
`DELIT["floor"]` 1: spread and low patch red); no 9-term fit (`light_fitted` ones: spread red); the lift read at
1 mm, floored at 0, over every pixel (mole and freckles red); each channel's broad colour taken as light (`shading`
per channel: the red cheek red); the paint over its mean light (`PAINT_DELIT["lit_percentile"]` 50: the far side
0.61 of the near); the paint's gain laid on every texel (`triangle_texels` with no empty texel: the hair changed).
Round 2 (#223 face2, 2026-12-01: the hoodie man's forehead flat and pale, an edge on his ear, the older woman's head
refused over a hole by her outer corner). Breaks (each applied once, seen red, reverted, 2026-12-01): every term in
`ACROSS_TERMS` (the light from above red); `ears_clear` all ones (both ears red); the sides not evened and nothing
lifted again (side-to-side spread and low patch red); `lids.nearest_depth` all nan (the lid over a hole refused).

The whole person's stills are drawn undenoised at 1024 samples and its walking film denoised at 64 (`person.render_step`'s
arguments, the order `blender_person.main` sets `use_denoising` in; the denoiser smeared the hair into plastic and the
skin into wax at every sample count, 2026-11-29). Breaks (each applied once, seen red, reverted, 2026-11-29): SAMPLES
64 (main's); the stills' `use_denoising` True (main's: denoised throughout).

The person's own body refined against their own model (`own_refine.py`, #223 body43, 2026-12-05; it replaced body.py's
second shape fit, `shape_fitted`, and its row): a body point pulls to the nearest surface that pulls (a tee showing
between a puffer's fronts), never only to the nearest of all (`own_refine.pulls`: a's bust, 5 cm behind her tee,
lay nearer the fronts' turned-in edges and nothing pulled it); a garment bounds only body points facing as it does
(`own_refine.bounding`: an ankle beside a sneaker's opening is not under it); the model's normals face away from the
skeleton and are the mean of their neighbours' (`own_refine.outward`, `smoothed`: read off one rough face's normal 3 cm
away, a's head stood 1 to 3 cm "outside" her bob); the model's face is read by its nose's tip and its forehead's and
mouth's depth (`own_refine.model_face`, `profile_points`); a hand's fingers and a foot's toes are the hand's and the
foot's (`own_refine.of_joints`: bounded by a sleeve's cuff, the fingers turned the arm); a keypoint rides its nearest
joint (`own_refine.keypoint_attached`); the model stands where the refine placed it (`body.model_placed`, own.npz's
`model_matrix`). Breaks (each applied once, seen red, reverted, 2026-12-05): the pull read off the nearest model point
of all; no normal agreement in the bound; the normals unsmoothed; the nose read as the head's highest skin point;
joints matched by whole name; the keypoint's place read in the world's axes; the matrix's shift dropped.
The body is one skin (2026-11-30, after four rounds of a head model stitched onto SOMA at a cut): SOMA's head refined
by red-green splitting stays closed and keeps its surface (`refined`, on a ball with its top marked); the closest
place on a triangle is found in each of its regions (`closest_on_triangles`, against trimesh's); a lid margin is
matched point by point by its turn round its opening (`margin_targets`, a circle onto a wider, shifted ring); the eye
bag hugs the ball and the mouth bag is drawn in behind its rim (`bags_in_balls`, `mouth_drawn_in`); the photo's neck is read under the eyes (`photo_neck`) on its skin alone, the cheeks'
under a roll-neck (reading the white tee or the knit with it turns its row red); a label the fit does not name is
refused (read as nothing, red); grey hair stays in the head's piece (cut as a grey hood, red); no hair paint under
a beardless mouth in front of the ears (`bare_jaw`: kept, red) and a beardless hair's underside shaded
(`under_hair`: its torn paint kept, red; seen red 2026-12-01); and the paint's texels are
found in their faces on the texture places (`texels_on`). Breaks that
turn their rows red (each applied once, seen red, reverted, 2026-11-30): a face with one split edge left whole (the
surface cracked open at every T); the edge regions' shares dropped (the closest place inside the triangle's plane,
off it); the turn read off the unscaled loop (a wide opening's corners met by the circle's sides); a bag point
behind the ball's middle left (the socket under the nose's bridge); the
neck read at the eyes' height (the face's colour); a texel taken in its nearest face's plane, not inside it (texels
across the islands' gaps).
Round 2 (2026-11-30, the route's own close-up head again; the bare-neck head's face was a narrower man's): a texel's
colour is read
where its normal meets the head, never its closest place (`along_normals`) (the photo is read through the fitted
camera since face52, below); the relief's low pass counts only the head's own points (`masked_smooth`). Breaks
(each applied once, seen red, reverted): the nearest place by distance (the off-axis sliver read); the mask dropped from the smooth (the neck's zeros pulled the head's mean). A pale
blot in the beard's rim takes the beard's colour round it, never a darker hair lightened (`beard_darkened`), the
beard read in SOMA's beard zone alone (`beard_of`, #223 head33); breaks: the beard's colour laid over every point
(the dark hair lightened); the zone ignored (the point over the eyes and the nape's a beard).
A cheek the photo did not see wears its mirror image's beard across the face's midplane between the eyes, a seen bare
cheek and a seen beard keep their own (`sides_read`, `mirror_share`); break (applied once, seen red, reverted,
2026-11-30): the place's own reading alone (the hoodie man's left cheek drew bald in the three-quarter).
Trousers and shoes (#223 foundation step 3): a garment has sleeves only where the arms are in it
(`worn.covers_arms`); trousers are held at their waistband (`worn.held`); a shoe model is laid toe ahead, heel back,
at its length (`shoes.oriented`); a drawn shoe point is skinned to its heaviest joints (`shoes.strongest`); a shoe
fitted under the floor is raised onto it (`shoes.lifted`). Breaks (each applied once, seen red, reverted,
2026-11-30): the arm's skin share asked of one arm only
(a one-sleeved cloth counted); the waistband read from the bottom (held at the hem); the heel taken as the lower end
(the shoe laid backwards); the shares left as cut (a shoe point short of its foot's whole weight); the lift's floor
not kept at nought (a shoe over the floor pushed down).
The trouser hem (#223 garment foundation step 7): a leg's hem is laid where the full-person model wears it over its
sole, scaled by the legs' lengths (`worn.hem_target`), beside the drawn shoes' tops (`worn.shoe_tops`), and its length
comes out between the hip and HEM_KEPT_OVER_KNEE_M over the knee, the leg under that moved up whole
(`worn.legs_lengthened`); a hem run into a drawn shoe is laid onto it the shorter way, never down through its sole
(`worn.off_shoes`). Breaks
(each applied once, seen red, reverted, 2026-12-01): the hem read over the body's floor, not the model's sole (7.5 cm
became 35); no leg-length scale (5 cm for 7.5); the length taken out down to the knee (the knee's slack squeezed); the
lower leg left where it was (the hem stayed 5 cm under the floor); the other side's shoe top; the sole allowed as the
way out (the toe patch went under the shoe); always out through the top (the side patch climbed); inside read as
outside (nothing moved).
The fit at rest (#223 garment foundation step 8): the push passes went (cleared, layered, kept_under, webbing_laid);
each sheet's standoff is half its fabric's cloth.json thickness, a puffer shell's loft over it (`worn.standoff_of`);
an inner sheet's wall is not trusted where the sheet lies out through, or within RUN_GAP_M under, the sheet worn over
it, unless it lies `over` it (`worn.wall_trusted`); the fit's body is the skin and the drawn shoes as one surface and
each sheet carries its trusted points (`worn.fit_inputs`). Breaks (each applied once, seen red, reverted,
2026-12-01): the loft left off (the puffer's 0.000015 m); the standoff the whole thickness (twill 0.0007); the height
read inward (`wall_trusted`'s sign: the point 1 cm under it untrusted); the hood's `over` ignored (the hood
point untrusted); the reach ignored (the far point untrusted); the shoes left out of the fit's body (its points the
skin's alone); the trust left out of the inputs (no `_data` key); a given start left out (no `tee_start`). Sheets born apart for the fit (`worn.born_apart`), breaks seen
red once (2026-12-01): the layers' base never raised (the tilted sheet's lowest start 0.0095 m, under the inner's
0.0145); the sheet's own height kept whole (`kept` read as 1: 0.0245 and 0.0295 m); the `over` point left in its layer
(under the outer sheet); each point laid from its nearest skin point
(a sheet set between the skin's points snapped onto them).
A leg's sim mesh holed round its ankle ends over the holes (`worn.legs_ended`), and a hem is raised to where the leg
moved down whole still goes round the drawn shoe (`worn.hems_over_shoes`). Breaks (2026-12-01, each seen red and
reverted): the cut at the hem's top, not the holes' (the band stayed); the shoe's girth read at the leg's levels unmoved
(the hem went to the shoe's top); the lower of the two heights taken (a wide leg went under its target).
The drawn shoe is part of the worn run's body (`shoes.in_body`, #223 garment foundation): cut to its faces, each
point moved by its joint's move from the bind, the right shoe's faces after the left's points. Breaks (each applied
once, seen red, reverted, 2026-12-01): the joint's world taken for its move (the bind's place added again); the right
shoe's faces not moved past the left's points.
A garment's paint from its own pictures (`projected.py`, #223 flannel): a picture's camera is fitted to the model's
silhouette (`camera_fitted`), and the clean check laid on unseen texels takes the phase the seen texels show
(`phase_fitted`). Breaks (each applied once, seen red, reverted, 2026-12-01): the fit's miss read one way only (the
silhouette's outline left out: the camera shrank into the garment); the phase scored by the lowest correlation (the
check laid half a repeat off). A paint laid from the pictures is toned at contrast 1, any other widened toward the
photo's spread up to 2 (`worn.contrast_most`, step2i: at 2 the pictures' fold shade read as dark smears on the
sleeves). Break (applied once, seen red, reverted, 2026-12-01): the painted model's material left unnamed (toned at 2).
The women round 2 (2026-12-01): the head model's face is laid at the asked pitch, its way across and its middle kept
(`body.pitch_laid`), level at the rest (`body.head_laid`); a beardless
hairline is drawn where the smoothed hair share crosses a half, a notch of
skin in the hair and a stray of hair in the skin taking their side's colour (`body.hairline_even`); on a bared head
the hairline is the scalp's alone and a texel's read across it wears its side's colour, the relief on the hair's side
only (`body.hairline_drawn`; face10, 2026-12-04, breaks applied once, seen red, reverted: the leftover unlabelled
faces counted as hair, 7 texels on the skin's side hair; the scalp's read kept on the skin's side, its red share
1.0; the relief left on the skin's side, 0.003). Face68 (2026-12-06, replacing face45's ICT-FaceKit face fitted to the photo): SOMA's marks are the head
model's own, a lid margin per eye and the lips' seam across (`head_fit.face_marks`, `body.seam_pins`; break: one
margin for both eyes, red); its lid openings are the cells round each eyeball where the eye shows before the head
(`body.lid_openings`; break: the head's hit taken where the eye is nearer, the margin empty, red); its lip seam is the
crease nearest SOMA's mouth down the nose's column, followed to the corners, both lips to one line (`body.lip_seam`;
break: the lowest crease taken, the chin's fold, red). Face26 (2026-12-05): a body point reading the scalp with no strand's root within 3 mm reads skin (`HeadPaint.rootless`;
break: the test turned round, red), and unseen skin near the scalp wears the seen skin's colour by how near
(`unseen_toned`; breaks: the seen share ignored, the seen texel toned, red; the scalp's reach ignored, the far one
toned, red). Each applied once, seen red, reverted. Breaks (each
applied once, seen red, reverted, 2026-12-01): the field left unscaled (half the bump); the joint's shift left in (the
shifted joint's points moved 1 cm); the head's weight ignored (the head moved); the turn's sign flipped (the face 14
degrees up); the hair share read unsmoothed (the notch stayed skin).
Face round 2 (2026-12-01): the turn to the asked pitch's sign flipped (21.55, -13.05 and 7.71 for -4.25 each); the
lift read without its bind (4.33 for 5): each applied once, seen red, reverted.
The neck's length (#223 neck, 2026-12-04; owner on a21: "the neck is still very long", "she has like no neck"):
`body.menton` read the lowest point a hand's breadth behind the face's most forward one, which is the nose's or the
lips' wherever they stand over the chin (the stairwell woman's head 3.7 cm over its chin). Break (applied once, seen
red, reverted): the old menton (-0.075, the lower lip, for -0.11).
The shoulders (#223 shoulders, 2026-12-04; her puffer slid off as her arms came down): SOMA's weights gave the skin 3
to 5 cm over the arm joint 0.3 to 0.6 to the arm, so that cap rolled down with the lowering arm; `body.girdle_held`
moves the arm's weight on a shoulder's top over the arm's axis near its joint to the clavicle and the spine, the arm's
own skin past GIRDLE_ALONG left. Break (applied once, seen red, reverted): `girdle_held` returning the weights as they
were ([0.5, 0.0, 0.5, 1.0] for [0.0, 0.25, 0.75, 1.0]).
The person's own skeleton (#223 body41, 2026-12-05): every person stood on a borrowed library body (SOMA's mean bones
times one scale, its neck centred in slices through hair and hoods). The bind is now the person's own (own_body.py),
and the clips are carried onto it: each joint's rest place is its bind's in its parent's frame (`body.rests_laid`, so
played at the bind's own turns every joint stands on its bind) and the hips' travel is scaled to the person's hips
(`body.strides_scaled`, other keys kept, an accessor two clips share scaled once). Breaks (each applied once, seen
red, reverted): the rest place read in the world's frame, not the parent's (the hips turned 30 degrees: the arm 125 mm
off); the travel scaled twice. The person read in a camera looking down is stood head over feet front to back as
prop_rig stands one across (`own_body.stood`, `pitch_levelled`). Break (applied once, seen red, reverted): no pitch
levelling (the toy's head top leant 9.1 degrees over its feet). The bind's bone turns are rotations (`body.own_bind`): SOMA-X's
posed frames are scaled up to 1.1%, and Blender's importer moved the hands' points off body.npz's hand places to its
rigid bind (blender_body's hand fields found none, 2026-12-05). Break (applied once, seen red, reverted): the posed
frames taken as they are.
The posture from the rest (#223 post38, 2026-12-05): the clips' standing frame leant the trunk 3.2 to 4.5 degrees
back and turned the head 4.3 up from the bind, so the head was laid 4.25 down at the rest to stand level (its chin 10
to 20 mm into the throat against the person's own model) and stood 2 to 3 cm behind the model's face. Every clip's
Spine1 to Head keys play as turns from the standing clip's first frame laid on the bind (`body.clips_on_rest`: the
standing frame stands in the bind, the walk keeps its own motion from it, an accessor two clips share turned once), and
the head model is laid level at the rest (`body.head_laid`). Breaks (each applied once, seen red, reverted): the rest
turn read off the node's rotation, not the bind; the head laid at the trimmed ICP's pitch. The trunk stands in the
world as at the bind whatever the clip's hips do (#223 body43: from the bind's own Hips, the refined a's pelvis 11.7
degrees forward of the clip's leant her standing trunk 11.7 degrees back, her arms behind her): Spine1 turns from the
Hips as the standing clip's first frame turns them. Break (applied once, seen red, reverted): Spine1's rest read
from the bind's Hips.
The hair layer (#223 layer 3, 2026-12-01): the head is bared as the hair step left it (`body.bared_head`: the faces
kept.glb lacks are hair, its points and the scalp and neck tube in the head's units, the tube in the skin's colour; a
groom from another head refused), and a strand's cast is the tree's (`over_cloth.caster`). Breaks (each applied
once, seen red, reverted, 2026-12-01): the hair mask inverted (faces 0, 2, 3 for 1); the cast never hitting.
The hands (#223, 2026-12-01): on a toy hand hanging down, its palm forward, the back of the hand is found away from
the thumb's tip (`hands.back_of`), each finger bends toward the palm and up, the ring and little finger further than
the index, its base in the palm unmoved (`hands.bends`, `hands.curled`); the end bone's points read their place along
it in its lengths (the nail's field) and which way they face (`hands.fields`). Breaks (each applied once, seen red,
reverted, 2026-12-01): the back's sign flipped (the fingers bent backwards); the bend's axis crossed the other way
(the same); the nail read from the end joint (along -0.5). The relaxed pose (#223 hands2, 2026-12-01: SOMA's thumb
stood straight in front of the hand and its index knuckle 1 degree bent, read as pointing): each knuckle is turned
by what it lacks of its RELAXED bend (`hands.flexion`, `hands.bends`) and the thumb turned at its base to rest by
the index's middle bone (`hands.thumb_rested`). Breaks (each applied once, seen red, reverted, 2026-12-01): the
rest bend not taken off (the index 12 degrees short); the thumb not rested (its tip 4.6 cm off); the flexion's sign
flipped (the fingers bent back).

Draw what the run solved (#223 foundation step 3, 2026-12-01), each break applied once, seen red, reverted: the sheet
folder's frames turned arms-in as the model route's (`worn.sheet_folder` passing the body's arms_out_deg as arms_in:
the drawn skinning no longer the run's, arms out 0); the flat colour left in sRGB (`worn.sheet_colour` without the
linear step: 0.466 for 0.184); the model's own drawing kept whole in the sheet npz (every key kept: its points too).
A pattern route's run drawn by the full-look body (#223 wire58), each break applied once, seen red, reverted: the
flat places left in GarmentCode's centimetres (`pattern_sheet` without GARMENTCODE_UNIT_M: [20.0, 30.0]); each corner
read at its box point, not its copy (`flat[faces]`: a panel's seam corners on the other panel's place); a tint left in
sRGB (no `twin.to_linear`: 0.941); a run sewn from another pattern drawn on (the faces' check dropped: not refused);
the stride's points read on the run's last walk only (`drawn_frames` with `cycle == cycle.max()`: a run cut short in
its last walk has no passing, 0 frames).
b's thighs turned out at the hips for his walk (#223 12-18, person/frames.legs_cleared): the drawing keeps the run's
legs' turn, its arms' turned back in or not. Break (applied once, seen red, reverted, 2026-12-18): `drawn_frames`
leaving `legs_out_deg` out (KeyError) or taking the arms' turn back off it too ([..., 0.0, -9.0]). The legs turned
frame by frame (12-18): `drawn_frames` reading each key's turn off the run's frame, not the body's (`start` left off:
[..., [1.0], [4.0, 5.0], False]).
Its construction marks (#223 wire59: a's jeans drew no seam), each break applied once, seen red, reverted: the marks
laid a whole cloth's thickness out (`pattern_marks` passing `thickness`, not half: 2.6 mm over the sheet's middle,
not 1.6); the bind's sewn frame left among the drawn ones (each key's marks a frame off its sheet's); the marks'
library folders not copied in.
A quilted puffer's loft and zips on the pattern route (#223 wire60: a's puffer drew a flat shirt jacket), each break
applied once, seen red, reverted: the inner wall laid out with the outer (`lofted_frames`: the stitch line's loft
-3.0 mm); the seams to a panel the quilt leaves flat not eased (`quilt_panels`: 10.0 mm 1.25 cm from the seam, not
7.26); the rim between the walls left off (`quilted_sheet`: 448 open edges); every open edge zipped
(`zip_lines` without its up test: the hem's and top's too); the teeth strip turned (`zip_pieces`: its teeth inside
the panel, the tape at the edge). Its loft's cut is bounded (#223 wire61: a's 276,624 lofted triangles under a limit
surface subdivision took Blender to 33.4 GB): cut once more (`worn.LOFT_LEVELS` 3) its wall points a m2 run 4 times
LOFT_DENSEST. Its loft drawn smooth and to the photo's measure, the shell even (#223 wire62: a's puffer's
highlights broke into the drape's triangles, its shell read woven), each break applied once, seen red, reverted: the
sheet cut at its edges' middles, not by Loop's rule (`worn.loop_rows` linear: a 40 degree crease kept whole, its
points 0.0 mm off it); the puffer's taffeta drawn with denim's maps (its columns' spread 0.096, rows' 0.022,
roughness 0.053); the tubes' rise a28's fixed 10 mm, not QUILT_RISE_SHARE of the channel (10.0 for 16.2).

The garment pictures on the person's own mannequin (#223 garment foundation step 6, `mannequin.py`): each upper arm
turned to 45 degrees from straight down whatever its bind (`mannequin.posed_joints`: an arm left at its bind turns
it red); a picture whose sleeve stands apart from the side opens within 3 cm of the armpit (the mannequin's grown by
the garment's ease) and is 3 cm wide 6 cm under it, and one whose sleeve is webbed to the side some 15 cm down fails
both (`mannequin.measures`, `picture_gates`: the armpit read on the bare mannequin turns it red: eased cloth parts
2.6 times its ease under it), one whose side hangs 5 cm off the trunk parts at its own side line and passes
(`side_standoff`, `garment_armpit`: the grown armpit alone turns it red, as the man's jacket model was read fused
3.7 cm under it); a long sleeve's length is judged from the fit's goal past the wrist to the photo's sleeve, a
short one's at the photo's (`fit_off`: every sleeve judged against the old one alone turns it red); the sleeve's angle and length are read off its silhouette (`sleeve_angle`,
`sleeve_length`: the middle of the arc's runs from the first to the last instead of the outermost run's reads the
trunk and turns it red); a picture drawn smaller and to one side is laid back on its mannequin (`registered`: left
as drawn turns it red); the wording copies no A-pose or arm angle off the person (`wording`: the old GHOST's "same
angle as her arms" turns it red); a model laid by its matrix lands where `laid_model` lays it and its trunk's depth
is moved onto the mannequin's (`laid_matrix`, `depth_shift`: the shift left out turns it red, 0.338 for 0.05). Breaks (each applied once, seen red, reverted, 2026-12-01): the arm turned by 45
not 45 less its bind; the armpit read on the bare mannequin; the middle of the arc's runs from the first to the last
instead of the outermost run's; the registration skipped; the old A-pose line put back.
Round 3 (#223 mannequin3, 2026-12-02): the picture dresses the KEY magenta mannequin and keeps it (`wording`: the
ghost's "NOT shown" put back turns it red); the key covers the mannequin and leaves a glint on the garment
(`key_mask`: KEY_HUE_DEG moved off magenta, or KEY_LEAST_SHARE 0, turns it red), the cut-out keeps the garment and
none of the mannequin (`key_removed`); a scarf drawn 0.8 times as large and to one side is laid back by the dressed
figure (`registered` with the figure, `figure_misfit`: scored as one overlap with the grown mannequin it was laid 12%
too large, overlap 0.76, and turns it red). Each break applied once, seen red, reverted, 2026-12-02.
Round 4 (#223 gate, 2026-12-02): a hem or sleeve the photo hides under a garment worn over it is reported unseen
and not gated, a seen hem off by 8.6 cm still fails (`unseen_parts`, `picture_gates`: the unseen list ignored turns it
red; OVER_REACH 0 turns it red; every part called unseen when one is turns it red); a dark garment's colour is read
on its lit pixels (`lit_median`: LIT_SHARE 1, every pixel, turns it red). Each break applied once, seen red, reverted.
Round 5 (#223 t6, 2026-12-02): a top's seen hem is gated against the photo's own, read in her body's metres from her
cut-out laid on the photo (`person_in_photo`, `photo_hem_m`): c's roll-neck's old model was placed to a span set by
eye, 14 cm under its photo's hem. Break (applied once, seen red, reverted): the cut-out read where it lies in its own
crop, not laid on the photo (both rows red).
The face's proportions step (proportion.py, #223 face, 2026-12-01 to 12-13) was deleted: it narrowed the hoodie man's
and the older woman's faces to its 0.8 floor and their ArcFace likeness to their photos fell from 0.48 (11-29, no
such step) to 0.15 and 0.30 (#223 foundation review, 2026-12-13).
The ears (#223 ears, 2026-12-01: black specks and a flat dark-brown lobe in the hoodie man's ears, read off his body's
paint): a query none of its nearest triangles agrees with reads the agreeing one among more, or the closest of any
way, never the first triangle with no share of its corners (`body.Surface.closest`); the ears' folds the skin step
missed are skin (wearing the skin's paint) and no hair, a fold in the beard's room keeps its own
(`HeadPaint.ears_filled`). Breaks (each applied once, seen red, reverted): the wider and any-way looks dropped (the
first triangle, infinitely far, with no share); the fill skipped (the fold's own dark paint, read as hair).
A sewn pattern's sheet worn as the garment (#223 pattern step, `patterned`): its hood's panels are its `over` and
nothing else, its flat places in metres, a drape whose faces are not its record's refused (`sewn_sheet`); a panel
wound into the skin is wound out (`wound_out`); the panels lie in one atlas at one scale, none meeting another
(`atlas`); the model's paint, height and normal are baked along the sheet's normal from a cage, a model past its
reach seen nowhere (`baked`). Breaks (each applied once, seen red, reverted, 2026-12-02): no panel taken for the hood
(the hood not `over`); the winding never turned (the inward panel kept); the panels laid at their own corners (two
boxes meeting); the height read as the ray's travel from the cage (0.02 for 0.01); the cage's reach unbounded (the
model 7 cm in seen everywhere). A garment is dressed outside the one under it and
that one's hood outside it (`dressed`, `laid_outside`), breaks seen red once (2026-12-02): the hood's faces kept
under the outer garment, or its points read as under it (the outer one lifted over the hood); the hoods never laid
(the hood under the outer one); no gap kept (the outer one at the trunk's own height).

The clean sheets (`layered.py`, #223 clean step): an outer garment's shell is made round its model and the sheet under
it together, kept only where its model is (`outer_kept`), and the run's body is led in from the pose the garments were
pictured on (`led_in`). Breaks (each applied once, seen red, reverted, 2026-12-02): the shell made round the outer model
alone (it lay inside the sheet under it, 1271 crossings); the outermost faces not asked for (the outer model's own
face kept under the bulge of the sheet under it); the outer model under the face not asked for (the sheet kept
3 cm past its hems and across its slit), or asked without the body before it (the slit's faces kept by the model's
far side); the lead-in run backwards (its first frame at the bind,
20 degrees, not 45); the innermost sheet's outermost faces not asked for (a lining wall 4 cm inside the garment's own
kept as a second piece, [2, False]); the innermost shell made round its model alone, not the skin it lies under
(`layered.covered_skin` ignored: a waistband drawn 15 mm inside the skin started inside it, the man's trousers fell
through his pelvis to the floor); the skin read in its own coarse faces (`layered.skin_near` not splitting them:
the top rim toothed by a face, 0.72 m against 0.67; the man's waist rim 1.29 m round a 0.93 m waist); the rest laid
on the model wherever it is (`layered.rest_of` without its lift: rested 3 cm inside the skin, the man's trousers
squeezed his body and slid to the floor with gravity off, #223 fixrest), or lifted by snapping each point to its
nearest skin point (8369 of the trousers' triangles with no area, Newton refused them; on the coarse tube 3040
rest triangles had none, #223 fixrest2); the waist's hold read off the lowest opening (`layered.top_opening` taking
the lowest: the hem held, the trousers' waist free, #223 fixband); the rest laid with the shell's own spread
(`layered.REST_STIFFNESS` 1: the toy's folds left edges twice shorter than its start's, #223 fixcloth2); the kept
faces not opened (`layered.kept_opened` returning them as given: a 5 mm strip of a plane's kept faces stayed, as c's
coat's 3 to 6 mm strip in the crease of its lapped fronts stayed and the remesh folded it, #223 r9); the shell not
parted between the legs (`layered.legs_parted` returning None: two trouser legs 2.7 cm apart closed into one tube,
as the man's were from 16 cm under his crotch, #223 rise); a shell without legs read against its outer side alone
(`layered.outermost` given `outer` for a sleeve: the inner side of its turned-back cuff no layer, the sleeve under the
cuff kept as a second wall, as the man's hoodie's cuff was and its sheet crossed itself, #223 legs).
A sheet's rest keeps its own surfaces the run's self contact apart (`layered.rest_apart`, #223 asplit2: a's puffer's
rims lay 0.5 to 3 mm off its own faces, contact parted them every step and the rest pulled them back, and the puffer
slid 46.7 cm down her). Break (applied once, seen red, reverted, 2026-12-15): `layered.APART_ROUNDS` 0 (the rest
returned as it was: 882 near points left, [882, 882, False, 0, 0]).
A garment round the neck is closed behind it (`layered.behind_neck`, #223 scarf: TRELLIS.2 left c's scarf open behind
her neck, its sheet hung from the collar's top and slid off her whole in every walk) and the walk's gate reads whether
each garment stays on (`layered.drops`, against the skin's own bob). Breaks (each applied once, seen red, reverted,
2026-12-03): the gap never read (`behind_neck` returning none: the scarf's back open, [False, False, ...]); the
garment's own faces behind the neck never asked for (`behind_neck` without its gap: the coat, whole there, given 3253
faces); the drops read on heights alone (the bob counted as a slide, the top's drops [0.0, 0.02, 0.05]).
The walk's gate reads each top's sink from where it settled, through the turn's kept frames, to the clip's start
(`layered.lead_drops`, #223: a's puffer slid in the turn, unseen by drops from the clip's start), and reads no crossing
when a garment fails (34 to 60 minutes of crossings on a run that had slid). Breaks (each applied once, seen red,
reverted, 2026-12-15): the turn's frames left out (the slid lead [0.0, 0.0] read as on); the lead read on heights
alone (the bobbing skin's lead [0.0, 0.05, 0.0] failed); the crossings read whatever the drops (the slid run's self
[0, 0]); a run with no turn frames refused (the older run's row raising). The walk's gate reads how far a hidden
garment's hem stands over the hem of the one over it, from where it settled through the clip (`layered.hems`, #223
layer: b's hoodie hung 5.8 cm under his jacket in the walk). Breaks (each applied once, seen red, reverted,
2026-12-16): the clip's frames alone (settled left out: three values a row); the trunks not read (the outer's lowest
ring counted: [..., {"outer": [0.05, ...]}]); the rest read again (b's hoodie's rest 1 cm under his jacket's, both
settled 2.5 cm over it, failed the walk, #223 12-16: every row a value longer, the low rest's first -0.03). A garment
under the outermost is worn in as it settled (`layered.worn_in`, dressed in order, #223 12-16); breaks: each joint's
move read from frame 0 to the lead-in's end rather than back (the arm's point carried a half turn round), the clip's
first frame worn in rather than the lead-in's end (b's trousers 243 and hoodie 273 crossings carried back from it; here
the points 1 m off), the turn's first kept frame (the trunk's turn read), or a run that slid before it worn in
(refused False); its drawn model bound on its worn-in rest rather than the rest it was made on (`layered.made_rest`,
#223 12-17: a's jeans' model lay 51 mm off that rest, her shins drew crumpled and her hems split; here the made rest
read as the worn points, 1.01 for 1.03). The walk's hem gate reads the drawn hems (`layered.drawn_hem_drop`, #223 12-16: a's tee's sheet
hem 4.5 mm over her puffer's at 2 of 310 frames failed the walk while her tee's model hem stood 6.9 mm over its sheet's
and her puffer's 8.8 mm under it); breaks: the drops left out ([0.0045, False] both: the hidden tee fails), or added
the wrong way round (the hidden tee -0.0025 fails, the showing inner 0.0175 passes). A rest's near pair is parted
from both sides
(`layered.rest_apart`; break: the point moved alone, its two ways off the triangles over and under it cancel: (3, 3);
c's seated coat's cuff kept one point 2.95 mm off two triangles after 24 rounds, #223 12-16); the two plates 1 mm
apart part with each side moved 1 mm at most (3 mm when the point moved alone). A sheet's top records how it is held up
(`layered.support`, a measure, no gate): a point near it counted from above as well as below (the sheet hanging
under the skin held up), or its median gap read off every point rather than its top's.
A sheet's rest is never laid through the body (`worn.onto_model` given the skin, #223 rest223: c's trouser hems laid
onto their model up to 6 cm inside her feet, lifted out along normals turning half round between neighbours, crossed
themselves 9 times at rest). Breaks (each applied once, seen red, reverted, 2026-12-03): `rest_of` laying onto the
model everywhere (no skin given: [False, False]); only the model point read, not the way to it (the model on the
foot's far side: [True, False]). A rest point still short is topped up straight away from its closest skin point
(`layered.topped_up`, #223 rest223: along the nearest skin vertex's normal, c's hems read 3 cm inside the creases of
her feet where they lay outside and jumped as far, her trousers started their walk stretched; along the closest face's
normal, the man's ankle points met, an edge 33 times shorter). Breaks (each applied once, seen red, reverted,
2026-12-03): the nearest skin vertex's normal (`worn.signed_off`: [False, False, False]); the closest face's normal
([True, True, False]). A closed skin says inside or out itself (`trimesh.Trimesh.contains`; #223 r25: a's jeans' hem
point 24 mm off a fold of her inner ankle's skin, every face round its closest place facing away, read inside and
thrown through the ankle). Break (applied once, seen red, reverted, 2026-12-04): inside read off the normal on a
closed skin too ([15.7, True]).
A top's model hangs over the torso's hull before its sheet is made (`layered.hung`, #223 tee29: a's tee, drawn 5 to
12 cm inside her bust, was cut open over it and clung under it). Breaks (each applied once, seen red, reverted,
2026-12-05): lifted point by point onto the skin ([False, False, True, True]); moved out along the hull's face each
point lies nearest under, not level from the spine ([True, True, True, False]).
A top's detail is bound from the same hung model its sheet was made from (`sheet_bound.model_rest`, #223 tee30: bound
from the model as drawn, a's tee lay 5 to 8 cm inside her bust under its hung sheet and drew torn open there). Break
(applied once, seen red, reverted, 2026-12-05): the model bound unhung ([False, False, True]).
A top's model is cut where it lies inside the neck (`layered.neck_cut`, #223 a's 12-17 film: TRELLIS.2's fill across
her tee's neck opening, 5,514 points 3.5 cm inside her neck, hung out onto the torso's hull drew as a ribbon across her
throat; folded down inside her, as shards and a crumpled wedge up her neck), its cut's edge laid its seat out of the
skin, and the cut's open edge is a neckline, turned as a hem (`sheet_bound.neck_loops`), never an open front's zip.
Breaks (each applied once, seen red, reverted, 2026-12-17): nothing read inside the neck, so nothing cut ([0, False,
[False]]: no cut edge, no neckline); the edge left where it was cut ([2, False, [False, True]]); every open edge read
as a front ([0, True, [False, False]]).
A top whose neckline lies open on the skin (`neck`) is cut down to one line round the neck (`sheet_bound.neck_line_cut`,
#223 12-17: a's tee's shoulder met its collar's front in a step whose edge crumpled into a tuft, her sheet ran up her
neck over it and the bind stood it up as a flap seen at every walk frame). Breaks (each applied once, seen red,
reverted, 2026-12-17): nothing cut over the line ([0, 20.0, 5.1, True]: the step left standing); the line not kept
to its waves, so it follows the step ([0, 17.4, 17.4, True]); a neckline's points read on the neck only within 0.5 mm
of it ([0, 4.1, 5.1, False]: its loop finished as an open front).
A garment's detailed model is carried on its clean sheet (`sheet_bound.py`, #223 garment foundation, 2026-12-03:
every earlier tie bound a point to whatever lay nearest, across the two legs). Breaks (each applied once, seen red,
reverted, 2026-12-03): the regions ignored (`bound` given every triangle: the left leg's point between the legs moved
with the right leg's sheet, [True, False, 1, 1]); the offset kept in the world, not the triangle's frame (`drawn`
adding it unturned: a turned sheet left the points behind, [True, False]); the label read off the skin point's first
bone, not its dominant one (every point the pelvis's); a far point left bound (`fill_of` given no far points: the
axis point bound 6.5 cm off the tube, [True, []]); the bound points left under the sheet (`laid_out` returning the
binding unchanged: [False, True]). Far points turn with the bound ring round them (`filled`, #223: moved alone, a's
jeans' hem past its sheet's rim creased at the rim and her puffer's cuffs tore in the walk). Break (applied once,
seen red, reverted, 2026-12-10): `filled` moving the far points alone ([63.38, False]).
The cloth has its thickness (#223 bind, owner on a's jeans: "way to thin"; laid onto one floor her jeans' walls lay
0.35 mm apart). Breaks (each applied once, seen red, reverted, 2026-12-03): the inner wall not laid under the outer
(`laid_out` without `walls_apart`: [True, 0.95, ...]); the hem's fold not rounded (`hem_turn` without its quarter
round: [..., [1.0, 1.0, 0.0], ...]); the hem's lowest edge read per turn, unsmoothed and stepped (`hem_places`: a
slanted edge read up to 2 mm over it, [..., False]). The parting (`layered.legs_parted` returning None: the legs one
tube, [1, 1, True, True, True]) seen red again on this branch, 2026-12-03.
A trousers' crotch drawn inside the body gets its sheet (#223 bind round 4: a's crotch drawn 5 to 24 mm in her body,
her sheet open from fly to seat, the skin seen through). Breaks (each applied once, seen red, reverted, 2026-12-03):
`over_model` not given the covered skin ([0, False]); the shell made without it ([1, True]); `far_of` counting the
way inside the flesh ([True, True]). The folded and sewn places stand their layers thick (owner: "still way to
thin"). Breaks (each applied once, seen red, reverted, 2026-12-03): the seams left out of `stack_lift` ([nan, nan,
0.0, 0.0]); the hem one cloth out ([1.0, 1.0, 2.0, 0.0]); the seam lines turned to the leg's front and back ([94.2,
94.2, 0.0]).
Denim, not clay (#223 bind round 5, owner on round 4: "still feels more like clay then denim"). Breaks (each applied
once, seen red, reverted, 2026-12-03): `band_cut` returning the heights ([False, True, ...]); `sheet_banded` without
its shrink's return (the tube 2 mm in, [..., -2.0, ...]); `sheet_banded` returning the frames ([..., 1.0]);
`mean_curvature` without its minus (the sphere -1.0, the fold's top sunk: [-1.0, False, ...]); `worn_of`'s rub
running the wrong way ([..., [0.0, 1.0]]).
Tops (#223 bind tops, a's puffer and tee). Breaks (each applied once, seen red, reverted, 2026-12-04): the torso not
parted front and back (FORWARD zero: [..., "torso_front", ...]); a sleeve beside the torso (`BESIDE`: the sleeve's
point moved with the torso's side, [False, ...]); a sleeve's cuff read along +y (`sleeve_up`: [70.7, ...]); the walls
told by facing without the winding's turn (`facing_out`: [True, False]); nylon's top read within WALL_REACH_M and its
relief eased over RELIEF_M (the channels pressed flat: [2.1, ...], [1.0, ...]).
The puffer as her photo's (#223 bind puffer, round 11). Breaks (each applied once, seen red, reverted, 2026-12-04): the
photo's middle column read as its columns' median (`photo_gap`: inside a front, [71, 0.0, 0.0, 702, ...]); the cut
not held to the body's front (`opened_front`: [..., 780, 0]); the highlights kept (`diffuse` returning every pixel:
[900, 500, ...]); the render's chroma loss not carried (`through_render`: [..., 8.6]); nylon not band-stopped
(FABRIC's band None: [2.6, 0.61, 2.6, 0.61]).
Jeans round 6 (#223 bind round 6, a's jeans against her photo at full size: too smooth up close, dark knee stains,
black nicks, no side seam). Breaks (each applied once, seen red, reverted, 2026-12-04): `seen_out` telling the walls by
height ([0.5, 0.5, ...]); denim built with its walls by height ([..., "height"]); `worn_of` back to round 5's curvature
over 3 and 12 cm through tanh (the whisker 0.91, the broad hollow darkened); the seams' worn ridge left out (the seam's
line 0.0); `yarn_floats` drawing no float's own shade ([False, ...]); `speckle_gained` ignoring its gain ([..., 2.4,
...]); its median luminance not kept ([..., False]); `seam_places` ignoring `signed` ([[15.7, 15.7], ...]).
Jeans round 7 (#223 bind round 7, no wash fade down the thighs). Break (applied once, seen red, reverted,
2026-12-04): `washed_of` reading the facing off +x ([[0.01, 1.0, 0.0, 0.01], ...]).
Jeans9 (#223, owner on a19's waist beside her photo: the speck "coarse and even, like glitter", no wash, no belt
loops, no zip line under the fly). Breaks (each applied once, seen red, reverted, 2026-12-04): the far tile blurred
over 0.4 mm again ([False, True, True, True]); the float shades drawn float by float (`fabrics.slub_run` returning
its draw: [True, False, True, True]); `fine_gained` keeping the median luminance, not the mean colour ([True, True,
False, False]); no whiskers laid (`construction_places` without them: KeyError); the loops at a's model's 80 mm
([-1.0, -1.0, 0.52, 0.52]); round 8's fly shadow, 1.5 mm about 1 mm off the centre at 0.45 ([0.09, 0.41, 0.0, [nan,
nan, nan]]).
Denim29 (#223, a28's waist beside her photo: the denim's grain too coarse and salt and pepper, no soft heather).
Breaks (each applied once, seen red, reverted, 2026-12-05): `far_written` averaging over FAR_BOX_M when fitted to a
photo ([0.59, 0.5]); FINE_LONGEST_M 6 mm again, the gain over the cloth's mottle too ([1.0, 1.0]).
Denim30 (#223, a's jeans after denim29 still streaky and grainy beside her photo: thin streaks up the warp, a sharp
speck). Breaks (each applied once, seen red, reverted, 2026-12-05): the library denim unwashed (`heather` and
`mottle` 0: [False, False, True, True]); jeans9's shades back (each end's depth over the tile, each float's at sd 0.5
run over 6 floats, each weft crossing's at 0.5, no wash: [False, False, True, True]); its mean not kept ([True, True,
True, False]); FINE_LONGEST_M 6 mm again ([1.0, 1.0], the far fit's mottle share now 0.2: the washed tile holds its
own mottle, so the gain raises it less); the wash's blur over `wash_longest_mm` left on (the garments test's fabrics
row: 0.066 over a centimetre).
Denim34 (#223, a's a29 waist coarser, a salt and pepper beside a28: its 2 mm band 1.75 L at the photo's pixels, the
photo's 1.26). Break (applied once, seen red, reverted, 2026-12-05): `fine_gained` without each pixel's luminance blur
kept ([1.0, 0.2, 0.6]).
Wash31 (#223, a's jeans evenly coloured beside her photo's wash: thighs' fronts and knees lighter, seams' edges faded;
the tone's wash raised the chroma with the lightness, a28's front 19.3 to 23.9 against the photo's flat 18.6 to 19.0).
Break (applied once, seen red, reverted, 2026-12-05): `wash_places` taking the turn from the side seam ([[0.5,
0.45], [1.0, 0.45], ...]).
Denim35 (#223, owner on a's jeans: colour, seams, zip and stitching wrong, "a foundational method instead of a stack of
patches"; the tone, `fine_gained` and a scratch rescale replaced by one solve of the library recipe's settings,
denim_fit.py). Breaks (each applied once, seen red, reverted, 2026-12-05): `lines_read` reading the direction off +y
([-20, 2.0, True, True]); the solve's residuals read flat, the render's carry left out ([False, False, True]).
Jeans round 8 (#223 jeans8, owner on round 13: "It needs the zipper. It needs like the different stitching at the
buckle"; no fly, waistband stitching, loops, pockets or rivets). Breaks (each applied once, seen red, reverted,
2026-12-04): `front_arcs` taking the way round as turn times radius (4 loops, [..., 4, ...]); the fly laid both sides
of the centre ([..., 0.44, 0.44, ...]); the scoop at the library's own size ([..., [0.95, 0.95, -1.0], ...]); the
fly's patch not taken off the rise's topstitch ([..., [5.0, 8.0, 0.0]]); the loops' lift left out ([3.0, 0.0, 1.0]).
Jeans round 8's judged quick look (coordinator: an orange squiggle on her front, the stitches orange, a crease down the
fly). Breaks (each applied once, seen red, reverted, 2026-12-04): the library's own gold thread kept (`thread_marks`:
[[0.43, 0.19, 0.03], ...]); `seam_places` reading a slice's middle as its points' median (79.3); the fly only on the
J-stitch's side (`fly_zone`: [..., [5.0, 8.0, 1.0, -0.0]]). Round 8b (coordinator: the fly gone, no placket edge
once the rise's stitch was off it). Break (applied once, seen red, reverted, 2026-12-04): the fly's folded edge not
rolled (`construction_lift` without FLY_ROLL_M: [..., [3.0, 2.0, 1.0, 1.0, 0.0], ...]).
Puffer fit (#223, owner on round 13: the tee through the puffer at the bust, the neck hole uneven, the seams weird).
Breaks (each applied once, seen red, reverted, 2026-12-04): `raised_deep` raising along the normal ([False, 6.2]);
its raise not held to its own depth ([False, 7.5]); RAISE_ROUNDS 4 ([True, 10.6]); `relief_flattened` cutting
nothing ([3.5, 3.5, ...]); `neck_rounded`'s radius not held off the neck ([..., [37.6, 38.6], ...]) and its height not
low-passed ([[[7.1, 8.3], [7.1, 8.3]], ...]); its shift eased over the whole top ([..., False]); `sheet_bound_deep_raised`'s smoothness moved 0.6 to 0.5 mm.
The puffer's zip (#223 zip9, a's round 19: her photo's open fronts carry taped teeth and a pull at the hem on her
left, ours plain strips). Breaks (each applied once, seen red, reverted, 2026-12-04): the code before it (no pull, no
library zip: `edge_finish` refused `pull`); the pull hung up (`pull_plate` given +y: [..., [-20.0, 30.0],
...]).
Run 21 (#223, jeans9's waist beside her photo: the puffer's hem hides the belt loops, its opening 105 mm drawn
against the photo's 141; the whiskers too strong; the loops flat grey strips). Breaks (each applied once, seen red,
reverted, 2026-12-04): no drape allowance (`cut_half` with OPEN_DRAPE's 0: [7.0, 7.0, 7.0]); the whiskers' soft fade
back at 0.18 ([0.108, 0.56]); the loop's pale sheen laid along its edges again ([0.22, ...]).
Puffer 10 (#223, run 21's puffer: the hem dropped, the sleeves slid, the panels swam, the tee stood through its left
front's edge). Breaks (each applied once, seen red, reverted, 2026-12-04): the puffer's row its bare shell (no
`puffer_down`: KeyError; its density the shell's alone: [False, ..., 0.128]); the photo's scale typed (`photo_scale`
returning the open cut's 1325: 1325.0); a raised point drawn free (`drawn_held` returning `drawn`: [7.0, 7.0, True]).
Run 22 (#223, a's puffer on her new body slid off her shoulders in the lead-in: its model drawn up to 25 mm inside
her raised shoulders under the tee, its sheet cut across both shoulders). Break (applied once, seen red, reverted,
2026-12-04): `outer_kept` giving `over_model` the covered skin only for trousers ([0, False]).
Run 25 (#223, a's jeans' hems drawn into her shoes' openings, 64 start points up to 33 mm inside the hulls the run
collides with: the first settle tore one edge through its neighbour). Breaks (each applied once, seen red, reverted,
2026-12-04): `out_of_shoes` returning the points as given ([30, False, True, 1.0, 0, ...]); pushed out through each
point's nearest hull face (the hem's sides went out sideways and stretched: [30, True, False, 1.63, 0, ...]).
c's trousers (#223 route, 2026-12-10: worn over boots, the hems drawn up the hulls' upright sides 6 to 18 cm, 180
crossings). Breaks (each applied once, seen red, reverted): the shorter way taken for every garment ([30, True, False,
1.64, ...]); never ([..., [33.0, 33.0], ...]); `clear_of_shoes` keeping every face ([..., [392, 392]]).
c's trouser hems on the floor (#223 hem, 2026-12-11: cut round her boots' hulls, the rims lay 5 to 9 mm over the floor
and the walk held their front edges there under the rolling boot, stretched twice their length, 29 frames crossed).
Break (applied once, seen red, reverted): `clear_of_floor` keeping every face ([[5.0, 40.0], 152, 722]).
c's boots through her trouser hems (#223 hem, 2026-12-14: under 8 cm the trousers' model steps forward into a tube
round her forefoot, wholly inside the boot; cut only from the sheet, the leg's front lost a notch 4 to 16 cm and its
sides hung beside the boot to 4 cm): a lower garment's model is hemmed level on its shoes before its sheet is made and
drawn (`layered.hemmed_on_shoes`), its covered skin none inside a hull. Breaks (each applied once, seen red, reverted):
`under_hems` cutting nothing ([..., 0.0, ...]: the leg behind the heel kept to the floor); `covered_skin` ignoring
`shoes` ([..., [612, 612]]).
Run 25's puffer (#223, a's puffer placed on her earlier body slid off her new body's higher, steeper shoulders in
the walk, its top 39 mm down). Breaks (each applied once, seen red, reverted, 2026-12-04): `seat_lift` returning 0
([0.0, 0.0, 0.0, ...]); read on every shoulder point, the collar front drawn into the throat too (SEAT_PAST_M 0:
[9.0, 5.0, 9.0, ...]); the sleeves lifted whole (`seat_moved` without the ease: [..., [3.0, 3.0, 3.0]]: run 25's
first seat put a's cuffs 4.6 cm up into her forearms, 10 self-crossings as her arms came down).
Garm69 (#223, a28's garments carried onto her own body by the two bodies' surfaces, and the drawn garments' points
inside the skin or the garment under counted). Breaks (each applied once, seen red, reverted, 2026-12-06): the blended
turn left out of `surface_carry.carried` ([[0.0, 11.0, 0.0], ...]: the offset carried unturned); the other leg
carrying (no `apart`: -0.98); `registered` with no pull (the ball's skin left 5 mm off); `drawn_inside.inside_body`
reading the feet's hidden faces (642 inside); no contact (CONTACT_M 0: 7 under the inner garment); the open cut's middle read
with the head (`headless` keeping all: 4.0, the chin's).
The neck carried at its joints' height (#223 walk gate, 12-14: a's neck slid 4.1 cm down the library's in the
registration and her puffer's collar stood 16.9 cm over her Neck1). Breaks (each applied once, seen red, reverted,
2026-12-14): `joint_laid` returning the registration's laid skin ([[1.0, -4.0, 0.0], [2.0, -3.0, 0.0], ...]: the
slide kept); the neck laid back wholly, never by height alone ([[0.0, 0.0, 0.0], ...]: its place across the neck lost).
Hems (#223, 2026-12-10: two see-through holes 4 to 5 cm over a's jeans' hems, a slit TRELLIS.2's inner-hem fold left
and a pit where worn.legs_rounded pushed the fold's walls through each other, mended before the carry). Breaks (each
applied once, seen red, reverted, 2026-12-10): `open_through` never open ([[31, 31], ...]: the slit left); always open
([..., [3.52, ...], ...]: a crease's valley closed); `crossed_faces` finding none ([..., [121, 121]]: the pit left);
the skin met first counted as open ([..., [0.0, 3.97, 0.0], ...]: a crease whose floor lies inside the skin
closed, a's tee's chest crease laid over itself, 2026-12-11); no `inside_out` ([..., [0.0, 0.0, 1.48], ...]: an
inside-out piece's outside taken for crossed walls, c's roll-neck's 51,741 faces moved, 2026-12-11).
Fit (#223 fit, the carried garment fitted to the photo's girths, sleeve ends, hem and neck band). Breaks (each applied
once, seen red, reverted, 2026-12-13): `scaled_off` lifting a point inside the skin out onto 1 mm off it by the old
softplus (the inside point moved 11 mm, the two-walled sheet's inner wall 11: b's hoodie's walls squashed through
each other, 2994 faces turned over); `scaled_off` scaling an inside point's way too (moved 5 and 6 mm);
`ways_smoothed` handing back each point's own way (the strip's halves crossed where its closest limb changes: 40
faces turned over, b's jacket's 4,929 at its collar); `ways_smoothed` handing back each point's own arm share (50:
c's coat's side under her arm, 348);
`hidden_targets` laying a hidden garment out to the one over it whatever its own (c's roll-neck
laid out to her coat's girth and hem); `level_scales` without the lone neck band's fade (c's roll-neck laid out whole
by its collar's scale: [..., [1.5, 1.5, 1.5]]); a sleeve stretched from the shoulder rather than the elbow (its upper
arm moved); a hem's stretch moving the arms' points too (the hanging cuff moved). People 12-14 (c's coat's upper
sleeves carried 0.49 to 0.51 round against her photo's 0.35, the fit's girths only the trunk's): `scales_fitted`
keeping the arms' points' way (`+ on_arm`, as before) leaves the toy sleeve at its own girths, 50.3 round both.
`trunk_scales` taking one scale a level for every way (the across share held at a half): the toy trunk's width and
depth are scaled alike, one of them missed (c's coat 5 cm too wide at the waist on her photo's girth). A lone depth
dropping its level's girth scale (b's hoodie 13 cm in at the chest): the lone-depth girth stays the tube's.
`hidden_targets` leaving a level's other span free (b's hoodie 7.7 cm deeper than his jacket): no width target.
`hidden_kinds` holding a hidden garment by the photo's seen measures alone (b's hoodie 5.6 cm round outside his
jacket at the chest, 12-15): no girths or depths.
The layer (#223 layer, 12-16: b's hoodie past his jacket's inner wall over 92% of his shoulders' tops and 63% of his
trunk, its hood squashed inside it by `layered.laid_inside`, now deleted). Breaks (each applied once, seen red,
reverted, 2026-12-16): `layered_in` with no move in (the body left past the jacket: [True, False, 0, ...]); the hood
read as the body (`worn.lying_over` finding none lying: [False, True, 0, ...]); `hidden_targets` with no
shoulder bound ([..., {}]). One field (#223 layer, 12-16: b's hoodie 1771 faces turned over at his hood's line, c's
roll-neck's folds crushed, 49, and its collar pushed under her coat's against her photo; reverted after each, seen red
2026-12-16): the move met point by point (no `relief_smoothed`, no `layer_field`: the folds flattened); `seen` moved
in with the rest (-5.1). Its hood alone (#223 sheets, 12-16: b's hoodie's back under the drape, standing past his
jacket as carried, read as the hood and laid out over it, his sheets crossed 136 times round the band's edge; seen red
2026-12-16, reverted): `layered_in` with the band's points not read over its own body (no worn.over_own: the rise
under the drape laid out, [True, False, ...]).
A girth round the trunk (#223, 12-16: c's scarf's ends, hanging inside her open coat's front, read 0.36 m round and
failed the fit gate as no layer over the coat's 1.096). Break (applied once, seen red, reverted, 2026-12-16):
`round_levels` keeping every covered level (the strips' girths: [..., [chest, hip, waist]]).
The layer's field on a needle face (#223, 12-17: a's tee's fit, solved on a cloud pod, moved one point 23.7 mm in
alone and turned 26 faces over, the carry's 7; the system's least eigenvalue -0.27). Break (applied once, seen red,
reverted, 2026-12-17): `layer_field` on the cotangent weights as clipped, its needle faces kept (no
`needle_faces`: 1.45).
A thinned wall (#223, 12-16: c's coat's sheet failed the sheets gate on a 3 cm hole the thinning's cleaning opened
on an edge three faces shared). Break (applied once, seen red, reverted, 2026-12-16): `worn.thinned` without
`holes_closed` ([1, [1.6]]).
A cuff round a wrist (#223 12-19: c's roll-neck's, held inside her seated coat's to end at her 16 cm wrist, ran 19.4 cm
round and failed the sheets gate as a hole). Breaks (each applied once, seen red, reverted, 2026-12-19): `round_bone`
saying no rim goes round a bone ([2, 1]); `bone_segments` without the end joint's own, the cuff past the forearm's end
([2, 1]).
`folded` counting needle faces (a's puffer's fit failed its gate on 7 faces under 0.25 mm high): 2.
`unturned` leaving a turned face's corners on their own moves (a's puffer's fit failed its gate on 3 faces 0.6 to
1.3 mm high, the carry's 1): the small fan stays folded. `unturned` without its `most` (a real fold hidden): the
large fan's turned face moved, 0 folded.
People 12-14 (a's puffer, 843 faces turned over and her upper sleeves 0.53 and 0.50 round against 0.40; b's jacket's
girths 5.2 cm over at the hip and 3.3 under at the waist with both spans met). Breaks (each applied once, seen red,
reverted, 2026-12-14): `trunk_scales` without the round scale's corner share (the toy's girth 127.0, not 129.9);
`scales_fitted` laying a sleeve's points along their smoothed way off the skin, as before (the inner side, nearer the
trunk, moved toward it: the toy's upper girth 40.2, not 37.7).
People 12-15 (c's coat fitted into a tent: its photo model's guessed depth and girths met by a chest round scale of
1.83, her upper sleeves at 0.20 and 0.47 of their way off the arm, a lone chest width at 4.0). A photo's targets are
only what a front picture shows, a sleeve's measure its width across the arm. Breaks (each applied once, seen red,
reverted, 2026-12-15): `photo_measures` reading the trunk's girths again (girth keys among the targets);
`photo_measures` reading the chest's width (`width_m.chest` among them); "skirt" out of SHOWN_LEVELS (c's coat's
flare 3.4 to 5.0 cm over her photo, #223 12-19: `width_m.skirt` missing); `photo_measures` reading the upper sleeve
(`sleeve_width_m.<side>.upper` among them); `scales_fitted` giving a lone width no scale (the toy's width 40.0, not
36.0); `sleeves_moved` laying a sleeve's points along their smoothed way off the skin (the toy's upper width 14.3,
not 12.0).
People 12-17 (c's roll-neck under her coat kept its picture's hem at 0.90 m against the photo's 0.83, her skin showing
over her trousers at the front). Break (applied once, seen red, reverted, 2026-12-17): `photo_targets` reading only a
hidden garment's neck band, as before ([{"gap_m": 0.02}, ...]: no `hem_m`).
People 12-18 (b's hoodie hem read off his labelled model at 0.9425 m, 9.6 cm over his jacket's, where his photo shows
its band at 0.886 m): a photo fit's own `hem_m` is its hem target. Break (applied once, seen red, reverted, 2026-12-18):
`photo_targets` ignoring `hem_m` (the third fit's `hem_m` missing).
b's hoodie over the walk (#223, it crept 1.0 to 1.8 cm down his trunk in the lead-in turn, hung from its neck alone): a
banded top is held at its hem's rib alone, near its rest. Breaks (each applied once, seen red, reverted, 2026-12-18):
`hem_opening` keeping a sleeve's cuff among the openings (the cuff held when the arm reads as trunk); `hem_opening`
taking the highest opening, not the lowest (the neck held, not the hem).
b's jacket over the walk (#223 12-18, its top sank 3.6 to 3.8 cm from where it settled to the clip's start, hung from
nothing under his hood): the outermost top is held at its shoulders' tops, near its rest. Breaks (each applied once,
seen red, reverted, 2026-12-18): `yoke_of` without its up test (the neck's side held too: [[True, True, False], ...]);
`shoulder_held` holding no point ([[False, False, False], inf, True]).
b's w1 walk (#223 12-18, his hoodie hem 3.3 cm under his jacket's at clip frame 111: the held hem's thigh weights
dropped it behind a flexed thigh, the jacket's yoke rose with his shoulder bones): every hold's held points ride the
trunk (`trunk_held`). Breaks (each applied once, seen red, reverted, 2026-12-18): the held rows left as they were
([37.3, 37.3, 0.28, 1.0]); every row folded, the sleeve's too ([37.3, 0.0, 1.0, 0.0]).
b's walks (#223 12-19, his shoulder joints dropped 3.5 to 3.9 cm against the Chest from the bind to the standing clip,
and his yoke, carried by the Chest alone, held his jacket 4.5 cm high on its tethers): a yoke keeps its skin's own
weights to sink by (`yoke_sinks`). Breaks (each applied once, seen red, reverted, 2026-12-19): every row given its
weights ([True, False]); the held rows given none ([False, True]).
a's 12-19 run (#223 12-20: her jeans' waistband, its tether 1.6 to 2.7 cm, sank 1.7 cm under its rest in the under
run, the worn-in rest kept it and her hems reached the floor): every hold's held points may stand no more than the
band's slack under their skinned place, its free points endlessly (`held_drop`). Breaks (each applied once, seen red,
reverted, 2026-12-20): the tether given as the drop ([[15.0, 5.0, inf], True]); no point held ([[inf, inf, inf], True]).
A yoke's point is held by its tether alone, never at the slack (#223 12-20: held at the slack, b's jacket's yoke hung
10 to 20% on it 10.5 mm (median) over his hoodie and rose with his shoulders' tops through the walk, his hidden
hoodie's hem 1.1 mm under the jacket's). Break (applied once, seen red, reverted, 2026-12-20): `held_drop` reading no
`sinks` ([[5.0, 5.0, inf, 5.0], True]).
Garm71 (#223, the drawn garments kept over their sheets and out of the skin at every frame, and a garment beside on
another body part counted only where a point lies within its cloth). Breaks (each applied once, seen red, reverted,
2026-12-06): no `through` ([5, 0, 0, 0]: the sleeve within the jeans' cloth at her hip not counted); the met face's part left out ([5, 2, 2, 5]:
the sleeve beside the tee's trunk across the armpit counted); the skin read's part left out ([5, 2, 5, 2]: the
puffer's side panel read from her arm's inner side counted); `kept_over_sheet` moving nothing ([[-1.0, 8.0, -3.0],
...]); `kept_over_sheet` moving a point past its sheet's rim
([[2.0, 8.0, 0.0], ...]: #223's torn jeans hem); `kept_within_build` pulling a point past its sheet's rim onto it ([..., [2.0, 6.0, 6.0], ...]) and
`far_split` laying a far point past the rim on the sheet ([..., [False, True]]: a's jeans' hem pulled up onto the rim's
curled edge, ragged; each seen red 2026-12-10); `kept_out_of_skin` reading the hidden faces ([..., [0.0, 0.0, 3.0], ...]); each point moved alone
(`moved_together` without the envelope: [..., 0.0], the walls laid on each other); `moved_together` reading only its
first chunk of needing points ([False, ...]: b's hoodie's balls read all at once held 31 GB and took a node down); `kept_off_under` past the
under sheet's rim ([[4.0, 4.0, 20.0, 4.0, 4.0], ...]); `kept_off_under` leaving every point over a rim triangle (garm80:
[[..., 1.0, 1.0], ...], the jeans' waistband through the tee's hem); `unders_of` giving the run's sheets unbanded
(garm81: [..., 3.0], the jeans kept off a sheet the tee is not drawn on, inside the tee at 13 walk frames);
`kept_within_build` moving nothing (garm82: [..., [2.0, 10.0]], a's jeans 15 mm over their sheet at her hip, the
puffer drawn inside them); `unders_of` giving each garment under its own room alone ([..., [4.1, 6.0], ...]: a's
puffer kept 4.1 mm off the tee's sheet where the jeans lay pushed over it, inside the jeans, garm83); `kept_out_of_skin` moving by the height over the normals ([..., [3.0, -2.0], ...]: a's
jeans 11 mm in her ankle at walk frame 62, their height over the blended normal outward); its neighbours carried
along the blended normals ([..., [3.0, 0.0, -0.23], ...]: garm83, two of the jeans' hem points carried into her
ankle at frame 63). Garm84: `joined` keeping the parts' order ([..., [0.0, 2.0, 1.0, 3.0], ...]: the shared
frames drawn out of run order). Garm85: `kept_out_of_drawn` moving by its room alone, not past the way out's meeting
([[3, 0], [-1.5, -1.5, -1.5], ...]: points left in the garment under, a's puffer in her jeans at her hip). People 12-13:
`kept_out_of_drawn` reading its points in float64 ([..., False]: c's coat's point by her collarbone passed its read and,
saved as float32, lay 2.1 mm in her roll-neck at walk frame 287). 12-18 night: `kept_out_of_drawn` solving its move
once from the frame as given, each read adding to what a point asks (b's jacket's 16 reads stacked moves of up to 3
cm, its edges' p99.9 3.42 to 6.51); breaks (each applied once, seen red, reverted): each read's move on top of the last
([0, 4.42]), a point asking a move carried along the blended way alone ([..., [-1.62, -0.88, -10.9]]: a point under
forty walls left under nine of them).
Route80 (#223, her puffer's sleeve beside the tee's side by her armpit counted inside it: the tee's face there on her
LeftShoulder, the arm's parent). Break (applied once, seen red, reverted, 2026-12-07): no outer wall rule in
`drawn_inside.under_garment` ([3, [5, 2, 2, 2]]: a way out entering the tee's outer wall from outside counted).
The drawn garments are counted inside the worn shoes (#223 cbulk, 12-18: c's trouser hems drawn up to 22.5 mm into her
boots' shafts at 94 of 100 walk frames read, the skin under the shoes never read). Breaks (each applied once, seen
red, reverted): `inside_shoes` reading the sign the other way (the hem's 4 outside points counted: 4); `shoes_posed`
leaving the shoes at the bind (the moved foot's shoe still round the hem: 3).
A point outside the shoes' hulls is never in them (#223 n19, 12-19: c's remake counted 794 trouser and 247 coat
points 32 to 50 mm off her boots and outside their hulls, read along a far shoe point's normal). Break (applied once,
seen red, reverted): `drawn_inside.hulls_off` reading every point inside a hull ([1, 1]: the point over the box's top counted).
The bind's drawn stretch is measured on the frames it saved (#223 cbulk, 12-18: c's coat's sheet p99.9 1.04 and its
drawn coat 5.37 against frame 0, no gate reading it; read off the bind's record, written before its keep-off-drawn
step, b's jacket gave 3.42 where its saved frame read 6.51; `drawn_inside.drawn_stretch`, the inside step's
`stretched`); breaks (each applied once, seen red, reverted): the inside step counting every frame's edges, its
p99.9 unread ([..., [0, 2, 2]]); EDGE_TORN 4 ([..., [0, 0, 2], ...]: the pulled frame's 2.2 and 3.5 uncounted).
A top's hang keeps its girth within its model's or the torso skin's and a layer's room past the hang's slope from
the bust (`layered.girth_capped`, #223 12-19); break (applied once, seen red, reverted): the cap left out (the hang
row's girth False).
A hidden garment's seen neck band lies over the neck's skin alone (#223 12-19: half of c's roll-neck's points over the
band's floor lay over her shoulders and were never laid inside her coat; `surface_carry.neck_band`); break (applied
once, seen red, reverted): the band every point over its floor ([48, 48, 48]). A hooded garment's band is every point over
its floor (#223 12-19: b's photo reads its neck measure off the hood's foot); break (applied once, seen red, reverted):
the hooded band the neck's skin alone ([48, 0, 0]).
The fit bounds what no picture shows by the body's own and the photo's room (#223 cbulk, 12-18: c's coat 0.33 to
0.36 m deep on 0.21 to 0.26 m of her, never fitted; `surface_carry.body_bounds`); a trunk's depth by the depth hanging
from the body above it and a layer's room for each worn under it, an upper sleeve by the arm and the forearm's room
(#223 12-19: c's coat 31.3 cm deep at the waist on 21.6 of her, her upper sleeves 4.0 cm off her arm); breaks (each
applied once, seen red, reverted): the room left out, the body's span alone ({..., "leg_width_m.Left.thigh": 0.12});
the layers under left out ({"depth_m.hip": 0.23, ...}); the forearm's room left out of the upper sleeve's
({..., "sleeve_width_m.Left.upper": 0.08}).
A depth a body bound carries to a level with no bound of its own is held over the body's own there and a layer's room
for each worn under it (#223 12-19: b's jacket's waist bound carried its chest from 0.2814 to 0.2532 on 0.2496 of him,
his hoodie's hidden chest target fell under his chest and it turned 456 faces over; `surface_carry.depths_held`);
break (applied once, seen red, reverted): the hold left out ([{}, {}, {}]).
A model is bound on its made sheet taken at the run's settled shape where the run strained it (`sheet_bound.made_as_settled`,
#223 cbulk 12-18: a's tee's sheet settled into her armpits up to 6.9 times its made length and her drawn tee stood 4.74
times its drawn rest at walk frame 93); break (applied once, seen red, reverted): bound on the made sheet ([3.6, 0.0]).
So too where the run opened a fold of the made sheet unstretched (`sheet_bound.folds_opened`, #223 12-19: b's hoodie's
hood lip lay folded at his throat 5 mm over the band under it, 9 to 17 cm away along the sheet, hung up to 20 cm lower
worn in, and his drawn throat stood 8.1 times its drawn rest at frame 0); break (applied once, seen red, reverted):
no fold found ([5.44, 0.0]).
Kept out of them by the draw (`sheet_bound.kept_out_of_shoes`; break, applied once,
seen red, reverted: SHOE_ROUNDS 0, the hem left in: [3, -10.0, 0.0]; read again until a ring lifted into the shoe
over it is out, b's trousers left 1 to 8 points 5 to 14 mm in his shoes after 8 reads at walk frames 54 to 117: break
SHOE_ROUNDS 8, seen red, reverted: three thin rings' 48 left in, [48, 1.14]), a leg's cloth moved out as one ring round its
shin, eased off up the leg (#223 cbulk, 12-18: moved point by point along the shoe's normals, c's trousers round her
boot's shaft tore to an edge p99.9 of 8.1 times their rest at walk frame 294; `sheet_bound.ring_moves`); breaks (each
applied once, seen red, reverted): the ring's slope 10, each point's move near alone ([0, 2.8, 0.0]), the ways tilted
off the shin line ([0, 1.25, 2.0]), no read ([1740, 1.0, 0.0]), the ring not eased off past its radius (the box's
point 18 cm out moved: [0, 2.0, 12.0]). The ring is lifted up the shin line by each point's way out up it
(`sheet_bound.shoe_lifts`), the hem gathered over the shoe's top, never widened round it (12-18 night: moved out of
the shin line, the hem was widened 7 to 15 cm at a 5 to 8 cm radius and tore, a's jeans at walk frame 105 to an edge
p99.9 of 12.8, c's trousers at frame 57 to 8.7, b's at frame 120 to 6.3), the lift gone under the knee
(SHOE_KNEE_CLEAR_M) and falling off no faster than SHOE_SLOPE_MOST; breaks (each applied once, seen red, reverted):
moved out of the shin line as before ([0, 1.28, 0.0]), the far point eased off at the ring's own slope ([0, 4.0,
30.2]), SHOE_SLOPE_MOST 10 (the leg folded over on itself: [[0, 0.0, 900], [0, 0.0, 876]]), SHOE_SLOPE_MOST 0.1
(never steepened: [[0, 125.5, 0], [0, 131.5, 0]] and the ring's top 123.5 mm). A point's leg is read at the bind
(`sheet_bound.draw`; 12-18 night: read at the frame, where the legs pass, a's jeans' calf points were lifted with the
other leg's ring, edges 3.7 to 40 mm at walk frame 138); break (applied once, seen red, reverted): the legs given
ignored, each point's nearer shin line now ([0, 15.57]).
A point set out of a shoe by SHOE_PUSH_MOST_M along its normal, or carried into it by the lift, is pushed out along
that normal once its whole lift up the shin, read again, passes SHOE_PUSH_LIFT_M, never lifted on (#223 n19, 12-19: a's
jeans' hem 0.2 to 0.8 mm under her shoes at walk frame 216, lifted, carried its neighbours further in at each read, the
ring rose 188 mm into her calf and the skin's keep-out tore the leg, 5,350 edges past twice their drawn rest, its p99.9
8.78, its sheet's 1.72; with the push the frame's p99.9 2.88 and 23 mm the most move; `sheet_bound.kept_out_of_shoes`,
`pushed_out_of_shoes`); with it the boot's shaft's top ring moves 0.4 mm (1.1), the knee's points 10.0 and 40.0 mm
(12.2, 42.2), the shaft crossing the leg's line stretches its edges to 1.7 (1.04) and the three rings to 1.84 (1.01),
the crossing points and the rings' dragged ones pushed beside their lifted neighbours, under twice their rest; breaks
(each applied once, seen red, reverted): SHOE_PUSH_MOST_M 0 and SHOE_PUSH_LIFT_M 1 m, each lifting every point past the
shoe's top ([0, 1.12, 227.5]).
A keep-out's move carries its neighbours along the needing points' blended way, over the whole garment (#223 cbulk,
12-18: carried along their own ways, and only among the points read, the drawn coat, jacket and jeans tore at the
keep-outs; `sheet_bound.moved_together`, `whole_need`); breaks (each applied once, seen red, reverted): each point
along its own way ([14.5, 10.0, [40.0, 60.0]]), `kept_off_under` moving only the points it read ([1.12, 10.0, [40.0,
60.0]]).
People 12-14 (#223, the inside count shared over pods; owner: "why u not doing that parralel then"): `drawn_inside.joined`
taking the parts' counts in file order ([[0, 4, 7], ...]; seen red, reverted).
Garm71's run crashed in all three binds: `draw`'s parameter `under` was shadowed by its own under-sheet mask (a bool
array unpacked as pairs); the parameter is `worn_under` and its reading `worn_under_of` and `unders_of` (the words
read as one: [..., 11, [], []]).
Garm72's last 26 (#223): the skin read only within SKIN_READ_M of a skin point (no longest edge: [..., -2.0, 3.0]);
no ray parity on the points read under the skin ([..., 0.0, 0.0]); the open edges' finish points left as `finished`
drew them (`finish_kept` returning its frames: [..., [-1.0, 1.0, 20.0]]: garm72's puffer's hem finish, 22 points under
the jeans' sheet).
Route80's ankle (#223, a's jeans' hem inside her heel at 28 walk frames, 11 points at frame 68): break (applied
once, seen red, reverted, 2026-12-11): `kept_out_of_skin` read once (SKIN_ROUNDS 1: [[0.0, 6.7], 1]: a point beside one
moved out of the skin carried out along its own line into the skin past it).
The inside parts joined over the drawn frames (#223 12-20, b's join refused the film's frames alone): break (applied
once, seen red, reverted, 2026-12-20): `joined` expecting every frame ([..., ["refused", "refused"]]).
The inside gate's frames (#223 12-20, b's jacket refused at settle frame 8, never drawn): break (applied once, seen
red, reverted, 2026-12-20): `drawn_numbers` keeping every frame ([[0..11], [1, 4, 7, 10]]: the settle judged).
C's trousers' hem point on her shin by her boot top (#223 cinside, 12-20, 1 point at walk frames 95, 196 and 230):
break (applied once, seen red, reverted, 2026-12-20): `kept_out_of_skin` moving a point onto its closest place
(SKIN_ROOM_M 0: [[1, 0], 0.0]: laid on the skin, ray parity read it inside; on a long triangle the inside gate's
closest read missed, saved in float32 it read 2.8 to 6.1 mm deep, and the rounds ran out with 122 such points read in).
B's jacket's collar under his hood (#223 12-20, its edges torn at the back of his neck, the drawn p99.9 4.30): break
(applied once, seen red, reverted, 2026-12-20): `kept_off_under` leaving out its `own` sheet ([40.0, 40.0]: the
collar point 5 mm under the hood's sheet pushed out through it to the hood's room).
B's jacket's collar under his hood lying out (#223 12-20, the jacket's bind past its pods' 120 minutes, 166 s of
reads a frame keeping it out of the hoodie): breaks (each applied once, seen red, reverted, 2026-12-20):
`under_garment` leaving out its `sheets` ([9, 9, 4, 5]: the 4 points under the flap counted and pushed out through
it); `run_lays_under` reading the under sheet at the point's own closest place, not the place met ([9, 9, 4, 5]:
the garment's body under the point read, the flap over it never).
B's jacket's collar where its sheet was cut away under his worn-in hood (#223 12-20, ~4,000 collar points a
frame pushed out through the hood, the drawn p99.9 24 to 57): breaks (each applied once, seen red, reverted,
2026-12-20): `hidden_under` finding no point alone ([6, 6, [3, 3], [3, 3]]: the 3 under the cut counted and pushed
out by both keeps); OWN_SHEET_REACH_M 0 ([6, 0, [0, 0], [0, 0]]: the 3 with their own sheet 1 cm over them left
inside too).
B's jacket's collar under his hood lying out over it (#223 12-20, 408 to 479 collar points read inside his hoodie and
pushed out through the hood, the drawn p99.9 1.8 to 3.5, 6.6 and 9.1 at walk frames 0, 75 and 150): breaks (each
applied once, seen red, reverted, 2026-12-20): `under_garment` leaving out its `hood` ([..., 6, 6, 3, 3]: the 3 under
the hood counted and pushed out through it); `hood_of` its band alone ([[True, False, False], ...]: the hood's front at
the throat over the neck joint read as the hoodie's body).
C's coat torn at her armpits (#223 12-20, the inside gate's stretch: 2,299 edges past twice their rest standing,
2,684 at walk frame 103, her roll-neck's hem 9 cm lower): break (applied once, seen red, reverted, 2026-12-20):
`rooms_over` keeping every garment worn between ([22.0, 22.0, 22.0]: the scarf's 17.5 mm kept over the roll-neck 1 m
from it, the coat point pushed 17 mm out).
B's trousers in his shoes after the shoes were kept (#223 12-20, 7 film frames, 2.3 to 3.9 mm): break (applied once,
seen red, reverted, 2026-12-20): SHOD_ROUNDS 1 ([1, 46.1, 80.0]: moved out of the shin's skin into the shaft's wall, left there).
The fit's torn seams (#223 fit, b's hoodie's 824 open edges, 271,142 finish points, its bind past its pods' 60
minutes): break `seam_welded` running the fit on the split model ([7.45, 7.45]: a seam's copies smoothed over their own
side's neighbours, the seam opened).
B's torn hood (#223, b's hoodie bind: frame 0 46,461 edges over 3 times their rest, its hood moved up to 18 cm): break
`kept_over_sheet` or `kept_within_build` moving a far point ([[5.0, 5.0], ...] or [..., [6.0, 6.0]]: the hood lying
out over the back moved onto the sheet, its neighbours torn with it). Its walk (#223 b26, frames 36 to 270 torn, 162's
p99 14.1): `facing_now` keeping the bound weights ([[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]; seen red, reverted: a triangle folded
over weighed as one facing, its point moved 11 to 14 cm by `kept_over_sheet`).
C's scarf in her throat (#223, c's inside gate: 47 scarf points at walk frames 243 to 245 and 261, 7 mm deep): break
`finish_kept` (or `drawn_kept`) keeping off the garments under after the skin ([-1.0]: kept off the roll-neck's collar,
the point is pushed back into the throat).
A's jeans' bind on the cluster (#223 12-21: a region's chunk with no finish points, every job of it failed with "zero-size
array to reduction operation maximum"): break (applied once, seen red, reverted): `kept_off_under` reading no points
(its guard gone: the test errors in `finish_kept`).
C's trousers' hem in her shoe (#223 12-22, her inside gate: 2 finish points in her shoe at walk frame 250): break
(applied once, seen red, reverted): `finish_kept` keeping the finish points out of the skin alone ([3]).
The roll-neck's unscaled collar (#223 fit, c's fit gate: gap -3 mm against the photo's 20.5, its scale left at 1): break
`worn_measures` reading the neck band's gap over every point ([-3.0]: the inner wall inside the skin, which the fit keeps
where it is, outvotes the outer wall).
The fitted coat's level loop (#223 fit, c's coat bind stopped on numpy's gradient of a one-point line): break
`running_up` keeping every loop ([2, 1]: a level ring finished as a front, its tangent unreadable).
`running_up` without its taller-than-wide test (c's trousers' hem rings, cut level on her shoes, finished as fronts and
her bind failed, 12-14): the tilted rings run up, [0, 1, 2].
C's inside gate (#223, c's scarf, coat and trousers 395 drawn points over the walk). Breaks (each applied once, seen
red, reverted, 2026-12-12): `finished_edges` finishing a scarf's ends as an open front ([2, 2, 2]: her scarf's turned
edge, zip tape and pull drawn through its ends, 158 points in her coat at walk frame 262); DRAWN_ROUNDS 3 ([[3, 3],
[-5.5, -5.5, -5.5]]: each read passes one wall, her coat's underlap left in her trousers' leg at walk frame 231);
`wholly_hidden` its triangle's hidden alone ([True, True, True, False]: her trousers' hem points on the edge between her
foot inside the boot and her drawn ankle, left by the keep-out and counted by the gate).
B's inside gate (#223 12-14, his jacket 117 points in his hoodie's sleeve at walk frame 230, 4 to 8 at four more):
break (applied once, seen red, reverted) DRAWN_ROUNDS 32 ([[3, 3], [-23.5, -23.5, -23.5]]: the reads ran out with the
point still under eight of forty walls; his frames cleared in 35 to 45 reads).
Run 25's silhouette (#223 sil26, a25's puffer boxy and padded up at the shoulders, wide sleeves, the chest opening
fallen in). Breaks (each applied once, seen red, reverted, 2026-12-05): `seat_lift` read on every shoulder point past
the neck, the arm's steep side too (no SEAT_UP: [4.0, 4.0]: a25's lift 4.6 cm set by 25 points on her deltoid's
side); no finish in the open cut (OPEN_FINISH_M 0: [[5.0, 5.0, 5.0], 3.3]: the tape stood 1.7 cm into the photo's
gap); the finish not eased under the collar's base ([[6.7, 6.7, 6.7], 5.0]).
A's seated puffer (#223 seat, 2026-12-15: lifted 10 mm by a few points 4.8 mm inside the steep outer slope of each
shoulder, skin there 0.53 to 0.59 up, where her tops asked 4 mm; it stood 16 and 18 mm over her shoulders' tops and
slid off them on the walk). Break (applied once, seen red, reverted): SEAT_UP 0.5 ([1.0, 1.0]).
C's open coat (#223 12-16: her photo's coat hangs open, her record cut none and the render drew it closed). Breaks
(each applied once, seen red, reverted, 2026-12-16): `photo_gap` reading the mask whole, the lining seen through the
gap at the knee held the middle column (`fronts_of` returning the mask: [71, 0.0, ...], the gap read closed there);
`edge_finish` drawing the zip's tape and pull on a bare front ([..., [502, 66], ...]: a tape strip down a coat's
faced edge).

A lock's hair moves together (#223 hair, 2026-12-16, owner on a's film: "hair moves as individual strands", one lock
bouncing alone). Breaks (each applied once, seen red, reverted): `swing.locked` returning the guides' own moves (the
whipping guide's tip kept its 5 cm: [0.05, ...]); `swing.weights_of` following a strand's nearest guide alone (three
within 2 mm: the two strands' tips 2 mm apart, 0.4 mm as a lock).
The swinging hair (`swing.py`, #223 hairswing, 2026-12-02), each break applied once, seen red, reverted: the rest not
sag-free (`swing.sag_free_rest` returning the groom's own second differences: the lock falls, 5.5e-4 N left on its
first free point); a guide across a parting followed (`swing.PARTING_M` 0: the strand took the guide standing out
sideways); a guide's move read at the strand's point index (`swing.offsets_on` by index: the long strand's middle
took the guide's tip); a garment's faces left as wound (`swing.oriented` flipping nothing: two faces wound against
each other); the style's hold dropped (`swing.HOLD_HZ` 0: a 2.5 cm head bob swung the 20 cm tip
10 cm, the walk's 20 to 35 cm drift on the pod) or left undamped (`HOLD_DAMPING` 0: 12 cm); the links never projected
(`swing.swung` with no passes: stretched 31%); a hook kept (`swing.hook_cut` cutting nothing: the hairpin kept 7.4 cm,
turning back over 120 degrees, where Newton's rod goes chaotic; #223 hair10). The rods' stray locks (#223 hair26,
2026-12-05; each break applied once, seen red, reverted): a standing lock's rise left out of `swing.held_bending`
(held by its own stiffness, 0.064 of a sideways lock's: a's locks combed up at the temple fell over, 17 to 27 cm);
`swing.laid_on` setting nothing out (the lock 100 mm under the sheet: the settle pushed a's puffer locks out and
turned them 12 cm); a step straight into the surface folded to nothing (links not kept); `swing.laid_on` laying a
step without `swing.turned_at_most` (a lock groomed through a sheet whose way along it turns round past it laid as a
hairpin, 180 degrees: c's rods round such hairpins settled to NaN and her hair blew up at frame 0, #223 hair
2026-12-12; applied once, seen red, reverted); `swing.head_carried` held at
the first frame (the short guides stayed behind the walking head, 6.3 cm). The rods' contact room (#223 hairfit29,
2026-12-05; each break applied once, seen red, reverted): `swing.contact_room` counting a contact under its first
shape's body alone ((21, 24, 6): a capsule's contacts as the second shape were left out of its list's room).
The head's foundation (#223 head33, 2026-12-05; `soma_marks`, `head_fit`): SOMA's jaw ring (the rim of a plane rising
to the nape) and neck ring are closed loops of its edges, the jaw ring over the neck ring; soma.json's marks are SOMA
mid points in disjoint regions; the head model's skin target is its outer wall wound out and smoothed, never its hair;
an ellipsoid's front registered onto one 1.3 times deeper and faceted turns no face, keeps every face's area within
0.85 to 1.6, lands its marks within 1 mm, lies 0.2 to 1 mm off the facets and holds its rim; a band whose head moves
3 cm is filled C1 to an unmoved neck, its rings round. Breaks that turn these rows red (each applied once, seen red,
reverted): `soma_marks.NECK_UNDER_JAW` -0.04 (the neck ring over the jaw ring); `region_over` giving every second
rim point (no closed loop); soma.json written with the band not cut off the head (`masks`: 4791 points shared);
`head_fit.TAUBIN_ROUNDS` 0 (the facets kept: over 3 degrees); `WALL_NEAR` 0 (the inner wall kept: 3688 faces);
`outward` turning no piece (wound inward); `skin_piece` keeping every face (650 on the hair); STEPS' stiffness 1e-5
(closest-place matching: areas off 0.85 to 1.6 and the facets copied).
The neck (#223 neck66, 2026-12-06, owner: "wipe the neck code and start fresh"): a tube whose head is registered 3 cm
forward with its own 6 mm turn just over the jaw ring is joined to its unmoved neck with no gap (no edge stretched past
1.25 of its rest), no normal break (no line down the tube turning 15 degrees or more) and no colour step (the drawn
colour, the photo where it saw, the skin field where it did not, laid by the head's share over the tone, changes from
ring to ring no more than 1.5 times the photo's own change; the field is the tone where the paint is not drawn); the
head's share is 1 over the jaw ring, none under the neck ring and a half at the band's middle; the photo is worn only
where that share is over 0.8 (`neck.joined`, `share`, `SkinField`, `photo_kept`). Breaks (each applied once, seen red,
reverted, 2026-12-06): `joined` over the band alone (reach 0: the registration's turn kept, 50 degrees); the band left
as laid (stretched 7.3 times, 82 degrees); the field asked to hold no tone (0.14 off it under the neck ring); the field
smoothed over a metre (`FIELD_M`, SkinFill's broad colour: a step 4.2 times the photo's own). A jaw ring point is laid
down onto the head model's skin facing down under it within JAW_DROP_M, never onto skin facing up or out of reach
(`neck.jaw_places`: a's chin drawn to a point over a shelf while her ring was held 30 mm over the model's skin under
it). Breaks: no facing asked (laid 20 mm onto the plate facing up); a reach of 10 cm (laid 60 mm).
The join's colour (#223, 12-16, owner on a's film: "her colour, broke here a bit", a line across her throat under
the chin): the skin field down the join was made from the photo alone, and under the chin, where the photo never saw,
the head wears its model's own paint, 5 L darker on a and up to 15 L off on c (p90) across a kept fade 4 to 11 mm
high; on b the beard's even shade stopped at SOMA's beard zone, 10 L under the skin beside it in one row. The field
continues what each point's bare skin wears by its kept share (`body.worn_field`), and the beard's paint eases in
over BEARD_EDGE_M from its zone's edge (`body.eased_in`). On a tube whose head wears the photo over the head model's
paint 15% darker, the drawn colour's largest ring-to-ring step is 2.0 sRGB levels (5.9 from the photo alone). Breaks
(each applied once, seen red, reverted, 2026-12-16): `worn_field` from the photo alone (5.9); `eased_in` the zone
itself ([1.0, 1.0, 1.0, 0.0]).
The jaw (#223, 12-16, c's sheet: her chin's and jaw's underside torn and blotchy, a pale nub under her jaw on her left,
a dark ragged patch on her neck under the ear): under the mouth the close-up never saw the skin it did not see, and
there the head wore TRELLIS.2's own paint lifted (c's L 58 to 81 at p10 to p90 against her own skin's 67 to 69, its
pale gloss and her scarf's green; the nub is that gloss, no shape: no point there lies 1 mm off its smoothed surface)
and the pull laid the skin on TRELLIS.2's own skin pressed by its collar (40% of c's chin's underside 0.5 mm off its
smoothed surface, a's 9%, b's 4%), her menton pinned in the crease where her chin meets the collar (a pit 7.8 mm deep).
Under the mouth (`body.under_mouth`) skin the photo did not see wears the person's own skin (`PhotoRead.jaw_at` in
`body.paint_read`); the jaw's underside (`head_fit.jaw_underside`) is pulled onto the smoothed skin, the registration's
target (`head_fit.pulled_on`'s `jaw` and `smooth`, `head_fit.either_surface`), and the menton's place laid on it
(`head_fit.menton_smoothed`). Left where the registration laid it, the underside stood 3 to 8 mm off the head model
and the pinned menton hung 6.9 mm under it. Breaks (each applied once, seen red, reverted, 2026-12-16): the jaw's
share not read (worn [0.5, 0.5]); the jaw pulled onto the head model's own skin (ripple [0.39, 0.39]); no facing
asked (shares [1.0, 1.0, 0.0]); the menton left off the smoothed skin ([20.0, 50.0, -4.0]).
The chin and temple (#223 head34, 2026-12-05): SOMA's posed head stands 4.6 cm behind its neck against its mean (the
dressed skeleton's Head joint), which crushed the skin under the chin and turned its faces over; the head is laid
again from the mean and the band's move filled off the mean laid on the neck (`head_fit.unsheared`, `neck.joined`), a
folded band coming out unfolded; a surface asked nothing answers nothing (`body.Surface.among`: the bearded man's build died on it); a scalp
is rooted where it is read, not at the body point under it (`body.paint_read`: a's temple, 6 to 12 mm under her
scalp, read bald). Breaks (each applied once, seen red, reverted): `unsheared` returning the posed rest (the fold
kept); the band's move filled off the posed rest (the fold kept); `among` starting from empty lists (ValueError); `paint_read`
asking the roots at the body point (the rooted scalp read as skin).
SOMA's mouth rim is pinned across the lips' line the photo shows, corner to corner (`body.lips_spanned`,
`body.seam_pins`: at its own offsets a's 70 mm rim ran past lips 46 mm wide, a thin pale slit out of each corner, still
there in face68's round 4 with the rims exactly on their pins). Breaks (each applied once, seen red, reverted): the
whole seam kept (corners at 40 mm); the pins at the rim's own offsets (17.5 mm).
The registration runs to its loose end and the face is then pulled onto the head model's own skin as a28's last step
(`head_fit.pulled_on`: a smooth move to each skin point's closest place, the rims exactly on their pins, the head's
share eased across the band, the neck held, the turned faces relaxed with the lips held, `head_fit.untangled`; #223
face68, a's ArcFace likeness 0.26 stopped at the stiff step). Breaks (each applied once, seen red, reverted): the
share's easing dropped (the band point 0.5); the rims left where the pull put them; the lips not held (False); the
untangling's move dropped (3 faces turned); the pull dropped (the face off the skin).
The last pull holds the nose's tip and the menton on their places with the rims, never the jaw ring
(`head_fit.pull_pins`), and the body step fails a nose tip or menton over NOSE_MENTON_MISS_MM off its place
(`head_fit.nose_menton_checked`; #223: left to the skin's pull c's nose tip slid onto the nose's sides, a flat cap
12.5 mm off). Breaks (each applied once, seen red, reverted): `pull_pins` keeping the rims alone (RIM_WEIGHT only);
NOSE_MENTON_MISS_MM raised to 4 mm (a 3.5 mm miss passed).
The fine registration lays SOMA's two nostrils (`head_fit.soma_nostrils`: its points inside a nostril, the two largest
pieces) moved whole onto the head model's (`head_fit.model_nostrils`: its skin faces inside one, each side's middle)
and moves the skin round the nose's tip whole with it onto its mark (`head_fit.tip_marks`; #223 cnose: c's model's
nostrils lay 12 to 14 mm under SOMA's laid ones, so SOMA's nose stayed small inside hers and the pull, its tip pinned,
stretched SOMA's nose's underside across her nose's front as a dark heart; the tip alone on its mark, held harder,
stood as a needle 10 mm out of her nose and its front read her model's unseen paint, copper). Breaks (each applied
once, seen red, reverted): `nostril_marks` giving no marks (0 and NaN); the marks moved by nothing (11.18 mm off);
`tip_marks` giving the tip alone (TIP_REACH 0); its marks left where they lie; the tip among its own marks.
The photo is the face texture read at the head model's place the body point reads (`body.PhotoRead`, #223 face68:
a28's face), by the texture's alpha and how far the photo saw that place (`HeadPaint.seen_on`, skin.npz's front: a
fold's hidden side wore the photo of the place in front of it), over the head model's own paint lifted
(`HeadPaint.lifted_on`), all of it by the face's kept share over the person's own skin (`neck.SkinField`: down the
join, and on skin the head has no painted skin for); painted skin and, on a bared head, every face but its scalp wear
the skin's paint (`HeadPaint.skin_on`: the man's sideburn and collar drew torn hair and hood paint). Face45's reading
(the alpha's holes, the eyes' openings, filled; the person's own skin under the photo; a facing ramp) wore the photo's
irises on a's lower lids and cost her ArcFace likeness 0.2 on a28's own head. Breaks (each applied once, seen red,
reverted): the bared head's leftovers kept as hair (the second list's middle False); the person's own skin under the
photo (the unseen painted place 0.0); the lifted paint on unpainted skin (0.5); the kept share dropped (the band's
point wears the photo, 1.0); the seen share dropped (the unseen place wears the photo).
Wired into the body (#223 head33, steps 5 and 6): the head's paint is its share over SOMA's band (`neck.share`), never kept on hair over bare skin and
eased in from the hair's edge (`body.head_kept`); a bag's rim is registered with the head and its inside laid after
(`head_fit.rim_points`, `region_of`); SOMA's head refined over its head and band carries its marks, a point between
the head and the band the band's (`body.soma_head`); soma.json's marks become masks, the lid and mouth rims weigh
RIM_WEIGHT, the neck's ratio is the menton over the jugular notch against the eyes over the menton
(`head_fit.masks_of`, `landmark_weights`, `neck_ratio`) and a landmark outside the head region is refused
(`region_laid`). Breaks (each applied once, seen red, reverted): the band's share left unsolved (none across it); a
bag's every point its rim; a mark carried where either end holds it (a head-to-band point the head's); the band
counted as held; the refusal dropped; the share left off the paint (the band whole); hair over bare skin never
blocked.
The man's and c's garments (#223 bind man and c): a hood, a skirt and a scarf's ends read as their own regions.
Breaks (each applied once, seen red, reverted, 2026-12-04): the hood's rule off ([["torso_back", ...], ...]); the hood
taking a sleeve's points in its band ([["hood", "hood"], ...]); the skirt's rule off (the thigh's point "left_leg", the
skirt's legs still joined, its middle point bound to the left half only: [..., {"left_leg + right_leg": 76}, False,
False]); the scarf's two ends one region, or beside each other (the left end moved with the right: [False, False,
...]); a top's hem read without its skirt (inf).
c's roll-neck (#223 rollneck): a model fitted with its sleeves hanging has them laid onto the pictured pose's arms
before the carry. Breaks (each applied once, seen red, reverted, 2026-12-10): the pose left at the bind
(`sleeves_held` reading nothing: [[0.0, 0.0], ..., 18.5, 0]); the model moved to the pose it holds, not the pictured
one (`worn.pose_carried` to `posed`: [..., 25.0, 0]).
The hood as its hoodie's own sheet (#223 layer, 12-16): a hood lying out over the model worn over it is no layer
under that one's sheet, and a garment is not closed behind the neck under it. Breaks (each applied once, seen red,
reverted, 2026-12-16): `body_under` handing back the sheets as given, the hood kept (the jacket's shell grown over
it: [True, False, True, 0]); `under_hood` marking nothing (the scarf closed under the hood: [True, True, True, 3244]).
An outer garment's collar is turned down under a hood lying out over it before its sheet is made (`over_sheet`,
worn.collar_turned; b's jacket's sheet stood its collar 12 cm up into the hood, a crease of 55.7 degrees p99 there,
23.5 turned). Break (applied once, seen red, reverted, 2026-12-16): `over_sheet` without the turn (the collar left
standing to 35 cm: [False, False, False, ...]).
The collar is never turned for a hood (#223 12-18; `worn.collar_turned` went: on 42 of b's worn-in hood's points at
his neck joint it turned his dressed jacket's whole collar down, 6515 points, and the jacket sank 2 cm in the
lead-in): a hood lies out over the garment over it from its own fold less 2 cm, the collar as its model stands it.
Breaks (each applied once, seen red, reverted, 2026-12-18): `worn.over_collar` keeping every lying point ([-0.1,
0.02, -1.0]); keeping them from the neck joint up all round (its foot at b's shoulders laid out through his jacket's
standing collar, his hoodie's fit turned 435 faces over, the carry's 106: [0.0, 0.02, -0.01]); `over_sheet` lowering
the model's cloth from 2 cm under the hood's lowest point by 5 cm while a hood lies over it ([True, False, 0.3, True,
0.35]).
The outer garment's sheet ends under the hood's foot (#223 12-18, `layered.in_hood`: ended at its standing collar's
top, b's jacket's sheet crossed his hood 462 times round the hood's foot). Break (applied once, seen red, reverted,
2026-12-18): `outer_kept` without `in_hood` (the sheet's top at the collar's 35 cm under the hood: [True, True, 0.35,
True, 0.35]).
The hood's room reaches every corner of the faces left out with it (#223 12-18 b7, `layered.body_under`: read from its
lying points alone, b's jacket's sheet crossed the faces joining his hood to his hoodie's back 3 times under its
foot). Break (applied once, seen red, reverted, 2026-12-18): `body_under` returning the lying points alone ([0.13,
0.26]).
A hood lying out over the garment made next is held where it lies while it runs without that garment (#223 12-20,
`layered.hoods_held`: held at its hem alone in the under run, b's hood fell in the settle, was worn in 1.8 mm under his
jacket model's outer wall and his jacket's sheet was made over it). Break (applied once, seen red, reverted,
2026-12-20): `hoods_held` handing back every sheet's hold as it was ([7.0, None, None, None] for the tethers).
Worn in too (#223 12-20: b's hood worn in free stood 13 cm over his jacket's collar and sank down the jacket's back
through the walk, its top part 3.8 cm, the run's slid stop). Break (applied once, seen red, reverted, 2026-12-20):
`hoods_held` leaving a sheet whose rest is its start (worn in) unheld (None for the worn-in tethers).
A hood's front crossing is held where it lies (#223 12-20, `layered.hood_front`: held at its hem and its hood's back
alone, b's hoodie's tip fell 147 mm in the under run and the drawing bound across the V tore, stretch p99.9 5.1 to
5.4). Break (applied once, seen red, reverted, 2026-12-20): `hood_front` holding nothing ([False, False, False,
False]).
A worn-in garment is carried back by its skin's weights averaged over its own cloth (#223 12-18,
`layered.carried_back`: by each point's nearest skin point's weights alone, b's hoodie crossed itself twice on his
left shoulder and his jacket's sheet crossed it 16 times under his left arm). Break (applied once, seen red,
reverted, 2026-12-18): CARRY_ROUNDS 0 (the strip's longest edge 7.8 times its worn length for 1.3).
The man's trousers over the walk (#223 legs): a pair of trousers' slot under the crotch is closed by a strip between
its lips, and no other rim is. Breaks (each applied once, seen red, reverted, 2026-12-11): `crotch_closed` reading
no middle, every rim closed ([2, 0, False, False, False]); `zipped` winding its faces with the rim's own ([2, 1, True,
False, True]).
a's puffer cuffs (#223 cuffs): a seated garment whose record says `cuffs_gathered` has its cuffs gathered round the
wrists. Breaks (each applied once, seen red, reverted, 2026-12-11): `cuffs_gathered` drawing nothing in (its share 1:
[7.0, 7.0, 3.2, 0.0, 0.0]); its band ignored, the whole sleeve drawn in ([7.0, 4.2, 3.1, 2.8, 0.0]); every point's way
across shortened, not only its way beyond the skin (the inner wall drawn under the skin: [7.0, 2.1, 1.0, 0.0, 0.0]; on
a's puffer 584 and 1,185 more points inside her wrists).
c's scarf over the walk (#223 scarf): a wrapped garment is held at its wrap round the neck, its hanging ends free.
Breaks (each applied once, seen red, reverted, 2026-12-11): `wrap_of` without its height test, the ends under the
neck's foot held too ([16, 2, True, True]); `neck_held` holding no point ([0, 0, True, True]). Its ends tied to the
body again (12-14 to 12-18, while the cloth ran undamped; tied, c's ends rode her chest, 'stuck to her'), freed once
every fabric is damped by its own measured swing (12-19); break (applied once, seen red, reverted): the ends held
within 4 cm of their rest places ([16, [42.0, 42.0], True, True]).
c's scarf made again round her neck (#223 scarf, 12-16, `scarf.py`): a band's inner face is laid CLEAR_M on the
surface under it by its most standing point, and a hanging end falls straight from its most forward point. Breaks
(each applied once, seen red, reverted): `laid` moving a section by its least standing point (the band's edges on a
ball, its middle 11.2 mm inside it: [-11.2, True]); `hung` taking no hold (the end drawn back in under the bust:
[4.0, False]).
Its paint is read smoothly and in its own colour (#223 12-17: 86% of c's rows were the row above's, drawn as 5 mm
steps by the relief, and 1,347 rim texels the roll-neck's navy). Breaks (each applied once, seen red, reverted):
`along_line` reading the line's nearest point ([0.17, 0, 3]); `texels_read` by nearest texel ([0.78, 0, 2]);
`own_paint` keeping every met texel ([0.0, 512, 4]); a rim texel taken from its row's nearest own texel
(`mirror_filled` as the row fill it replaced: that texel copied across the rim, c's inner edges drawn as fine streaks
along the rows, #223 12-17: [0.0, 0, 7]).
The trousers' legs are fitted to the photo, and every width target is the photo's silhouette, not the whole model's
(#223 cbulk, 12-18: TRELLIS.2 drew c 4 to 8 cm wider than her photo at her coat and 1.5 to 2.5 cm a leg, her
unfitted trouser legs drawn 0.15 m across against her photo's 0.11). Breaks (each applied once, seen red, reverted):
`legs_moved` moving nothing (the toy's trouser leg kept at 18.0 and 18.0); `photo_narrowed` leaving the targets as read
(0.40 and 0.14); `leg_shown` reading the leg's own cut alone (the thigh under the coat shown: [True, True]);
`photo_ratios` reading a row whatever its runs (the waist's trunk and arm as one: a ratio of 1.55 read there);
`photo_ratios` reading only rows parted into as many runs as the cut (#223 12-19, c's coat's skirt unread under her
hands, its target the model's own 46.9 cm against her photo's 44.0: no skirt ratio); `run_alone` passing every run (a
hand apart in the photo but within the model's trunk run read as no part of it: a ratio of 0.57 read at 1.31 m).
The walk looks ahead (#223 12-17, `body.gaze_levelled`: the library walk carried the Head 16.6 degrees up). Breaks
(each applied once, seen red, reverted): the mean pitch left in (the walk's face [-10.0, -20.0, -30.0]); every clip
levelled, the bench's work in front too (its Head keys not kept: [[10.0, 0.0, -10.0], True, False]).
A hoodie's hood is parted from its own back and its shoulders' cloth laid under it (#223 12-18, `layered.hood_parted`,
`hood_mantle`: TRELLIS.2 fuses the hood's foot onto b's back and shoulders, his hoodie's sheet held no cloth nearer his
neck's axis than 11.4 cm and his jacket slid 3.1 to 3.4 cm in the walk). Breaks (each applied once, seen red,
reverted, 2026-12-18): the mantle laid on the trunk's skin, not the yoke's ([..., False, 17]); the parting carried
over the neckline's top ([..., [True, False, True], ...]); a parting made for a model with no hood ([False, ...]); the
mantle laid on the skin, not the body's room off it ([..., 0]); the parting over the mantle laid by the skin's height
alone, not `start` off the garment's own cloth (b's hoodie's own shoulder top cut, a 12 cm hole and 6 crossings, #223
12-18: [..., [True, False, False, True], ...]).
A garment's closed shell is laid on a grid fixed in the body's frame (#223 12-21, `worn.closed_shell`: b's trousers'
hem 2.5 mm lower on the new walk's shoes shifted his hoodie's grid by it, and its sheet crossed itself 9 times behind
his right shoulder). Break (applied once, seen red, reverted, 2026-12-21): the grid's corner at the lowest sample less
the margin, not snapped to the voxel (False).
A hidden garment's hem inside a garment worn between it and the one over it is tucked (#223 12-21, `layered.tucked`: a's tee
9 cm under her jeans' top was refused 3 mm over her puffer's hem). Break (applied once, seen red, reverted, 2026-12-21):
the garment between's top not read ([True, False, True]).
"""
import ast
import concurrent.futures
import functools
import json
import multiprocessing
import os
import pathlib
import types

import numpy as np
import pytest
import trimesh
from scipy.spatial import cKDTree

from tools.characters.generated import (__main__, beard, beard_read, body, cloth, cloth_mesh, cloth_tether, colour, curl, denim_fit, eyes,
                                        fibre, flow, hands, head, head_fit, head_swap, labels, layered, lids, mannequin, neck, over_cloth, painted, person, scalp,
                                        own_body, own_refine, patterned, projected, sheet_bound, shoes, skin, strands,
                                        soma_marks, surface_carry, drawn_inside, swing, volume, worn)
from tools.characters.accessories import shoe_model
from tools.characters.garments import fabrics
from tools.characters.garments import measure as garment_measure
from tools.characters.whole import hair

NOSE_Y = 0.06
EYES_OVER_NOSE = 0.037
EYES_APART = 0.064
LOFT_DENSEST = 100000.0  # a lofted wall's points a m2 of its sewn sheet at most (#223 wire61: a's 86,456)
OPENING_M = (0.013, 0.006)  # half width and half height of each lid opening
SOCKET_DEPTH_M = 0.006
WALL_SHARE = 0.8  # the opening's wall rises from this share of its size to its edge
SKIN = (0.8, 0.6, 0.5)
PAINTED_IRIS = (0.3, 0.2, 0.1)


def spaced(low, high, fine_low, fine_high, fine, coarse):
    """Grid lines from low to high, `fine` apart between fine_low and fine_high and `coarse` apart elsewhere."""
    return np.unique(np.concatenate([np.arange(low, high + 1e-9, coarse), np.arange(fine_low, fine_high, fine)]))


def opening_share(x, y):
    """Each point's place in the nearer lid opening: 0 at its middle, 1 on its edge."""
    shares = [np.hypot((x - side * EYES_APART / 2) / OPENING_M[0], (y - NOSE_Y - EYES_OVER_NOSE) / OPENING_M[1])
              for side in (-1, 1)]
    return np.min(shares, axis=0)


def front_of(x, y):
    """The face's depth without its sockets: a curved front and a nose."""
    return 0.10 - 3.0 * x ** 2 + 0.025 * np.exp(-0.5 * ((x / 0.008) ** 2 + ((y - NOSE_Y) / 0.008) ** 2))


def surface(x, y):
    """The face's depth: its front with two sockets sunk SOCKET_DEPTH_M inside steep walls."""
    front = front_of(x, y)
    sunk = np.clip((1.0 - opening_share(x, y)) / (1.0 - WALL_SHARE), 0.0, 1.0)
    return front - SOCKET_DEPTH_M * sunk


@functools.lru_cache(maxsize=None)
def face():
    """The height-field face: (points, triangles, uv, texture), y up, looking along +z, its top at 0.24 m."""
    eye_y = NOSE_Y + EYES_OVER_NOSE
    xs = spaced(-0.075, 0.075, -0.05, 0.05, 0.0004, 0.002)
    ys = spaced(0.0, 0.24, eye_y - 0.012, eye_y + 0.012, 0.0004, 0.002)
    grid_x, grid_y = np.meshgrid(xs, ys)
    points = np.column_stack([grid_x.ravel(), grid_y.ravel(), surface(grid_x, grid_y).ravel()])
    width = len(xs)
    corner = (np.arange(len(ys) - 1)[:, None] * width + np.arange(width - 1)[None, :]).ravel()
    triangles = np.vstack([np.column_stack([corner, corner + 1, corner + width + 1]),
                           np.column_stack([corner, corner + width + 1, corner + width])])
    uv = np.column_stack([(points[:, 0] + 0.075) / 0.15, points[:, 1] / 0.24])
    rows, cols = np.mgrid[:600, :600]
    paint_x, paint_y = cols / 599 * 0.15 - 0.075, (599 - rows) / 599 * 0.24
    texture = np.ones((600, 600, 3)) * SKIN
    for side in (-1, 1):
        out = np.hypot(paint_x - side * EYES_APART / 2, paint_y - eye_y)
        texture[out < 0.00585] = PAINTED_IRIS
        texture[out < 0.002] = 0.02
    return points, triangles, uv, texture


def photo(iris):
    """A 400 px photo of two irises of sRGB colour `iris` on skin, each with its white, pupil and highlight."""
    picture = np.ones((400, 400, 3)) * (0.78, 0.66, 0.6)
    rows, cols = np.mgrid[:400, :400]
    for col in (170, 230):
        white = np.hypot((cols - col) / 2.2, rows - 160) < 6.5
        out = np.hypot(cols - col, rows - 160)
        picture[white] = (0.85, 0.82, 0.8)
        picture[out < 5.6] = iris
        picture[out < 2.0] = 0.02
        picture[np.hypot(cols - col - 2, rows - 158) < 1.0] = 1.0
    return picture


def face_module_iris_uv():
    """The face module's iris ring on the eyeball's UV."""
    return eyes.face_modules()[0].IRIS_UV


def sphere_eye():
    """A stand-in for ICT-FaceKit's eyeball (cm): a sphere looking along +z, its UV in rings out from its front."""
    ball = trimesh.creation.icosphere(subdivisions=4, radius=1.2)
    points = np.asarray(ball.vertices)
    theta = np.arccos(np.clip(points[:, 2] / 1.2, -1, 1))
    phi = np.arctan2(points[:, 1], points[:, 0])
    out = face_module_iris_uv() * theta / np.radians(28.0)  # the iris's edge 28 degrees off the front, as on ICT's eye
    point_uv = 0.5 + out[:, None] * np.column_stack([np.cos(phi), np.sin(phi)])
    triangles = np.asarray(ball.faces)
    eye = {"points": points, "triangles": triangles, "uv": point_uv[triangles]}
    face_module, _ = eyes.face_modules()
    return {**eye, "finish": face_module.eye_finish(eye["uv"]), "centre": np.zeros(3), "axis": np.array([0, 0, 1.0]),
            "radius": 1.2}


@functools.lru_cache(maxsize=None)
def made():
    """The eyes made on the height-field face with brown irises in its photo."""
    points, triangles, uv, texture = face()
    return eyes.made(points, triangles, uv, texture, photo((0.36, 0.2, 0.12)),
                     {"right": sphere_eye(), "left": sphere_eye()})


def pupils_found():
    """Each found pupil within half a millimetre of its painted one."""
    found = np.array(made()["stats"]["pupils_m"])
    painted = np.array([[-EYES_APART / 2, NOSE_Y + EYES_OVER_NOSE], [EYES_APART / 2, NOSE_Y + EYES_OVER_NOSE]])
    return (np.linalg.norm(found - painted, axis=1) < 0.0005).tolist()


def behind_lids():
    """Whether the ball, where it rests before EYE_FORWARD_M moves it forward, is behind every lid margin over and
    under the pupil (by at least RIM_GAP_M less a tenth of a millimetre) and its cornea's apex behind the opening's rim
    but within 2 mm of it."""
    result = made()
    centres = np.array(result["stats"]["eye_centres_m"])
    radius = result["stats"]["eye_diameter_mm"] / 2000.0
    gaps, apexes = [], []
    for centre in centres:
        angles = np.radians(np.r_[np.arange(45, 140, 10), np.arange(225, 320, 10)])
        edge = 1.0 / np.sqrt(np.cos(angles) ** 2 / OPENING_M[0] ** 2 + np.sin(angles) ** 2 / OPENING_M[1] ** 2)
        x, y = centre[0] + edge * np.cos(angles), centre[1] + edge * np.sin(angles)
        margin = surface(x, y)
        resting = centre[2] - eyes.EYE_FORWARD_M
        gaps.append(margin - (resting + np.sqrt(radius ** 2 - edge ** 2)))
        apexes.append(margin.mean() - (resting + radius * (1 + eyes.CORNEA_RISE)))
    return [bool(np.min(gaps) > eyes.RIM_GAP_M - 0.0001), bool(0.0 < np.min(apexes) < 0.002)]


def floor_removed():
    """Whether every removed triangle lies inside the opening and the floor under each pupil is removed."""
    removed = made()["removed"]
    if not len(removed):
        return [True, False]
    inside = opening_share(removed[:, 0], removed[:, 1]) < 1.0
    under = [np.min(np.hypot(removed[:, 0] - side * EYES_APART / 2, removed[:, 1] - NOSE_Y - EYES_OVER_NOSE)) < 0.001
             for side in (-1, 1)]
    return [bool(inside.all()), all(under)]


def floor_pushed_lids_kept():
    """Whether every pushed point lay inside an opening at least LID_EDGE_M (less 0.2 mm, the margin found a little
    under the front's top) behind the face's front, so no lid moved, and went straight back (never forward or
    sideways), the floor beside the ball now as deep as the ball's middle (within the stats' rounding)."""
    result = made()
    start, end = result["moved_from"], result["moved_to"]
    centres = np.array(result["stats"]["eye_centres_m"])
    radius = result["stats"]["eye_diameter_mm"] / 2000.0
    on_floor = ((opening_share(start[:, 0], start[:, 1]) < 1.0)
                & (front_of(start[:, 0], start[:, 1]) - start[:, 2] > eyes.LID_EDGE_M - 0.0002))
    straight_back = np.allclose(start[:, :2], end[:, :2]) and bool((end[:, 2] <= start[:, 2]).all())
    across = np.min([np.hypot(end[:, 0] - centre[0], end[:, 1] - centre[1]) for centre in centres], axis=0)
    beside = across >= radius
    shaded = bool((end[beside, 2] <= centres[:, 2].max() + 1e-5).all())
    return [bool(on_floor.all()), straight_back, shaded, bool(len(start) > 0)]


def wet_line_on_rims():
    """Whether the wet line lies on the lids' inner rims (each triangle's centre inside or by an opening's edge and no
    deeper than a millimetre past LID_EDGE_M behind the face's front there) and runs round both eyes."""
    strip = made()["wet"]
    wet = strip["points"][strip["triangles"]].mean(axis=1)
    near_edge = opening_share(wet[:, 0], wet[:, 1]) <= 1.1
    below_front = front_of(wet[:, 0], wet[:, 1]) - wet[:, 2]
    on_rim = (below_front > -0.0002) & (below_front < eyes.LID_EDGE_M + 0.001)
    sides = {int(np.sign(x)) for x in wet[:, 0]}
    return [bool(near_edge.all()), bool(on_rim.all()), sides == {-1, 1}]


def gaze_agrees():
    """Whether both eyes' pupils (the eyeball's pupil finish) look at one point, straight ahead within a degree."""
    result = made()
    eye_points, centres = result["eyes"], np.array(result["stats"]["eye_centres_m"])
    pupil_triangles = eye_points["triangles"][eye_points["finish"] == 2]
    pupil_points = eye_points["points"][pupil_triangles].mean(axis=1)
    looks = []
    for centre in centres:
        own = pupil_points[np.linalg.norm(pupil_points - centre, axis=1) < 0.02]
        way = own.mean(axis=0) - centre
        looks.append(way / np.linalg.norm(way))
    target = np.array([centres[:, 0].mean(), centres[:, 1].mean(), centres[:, 2].max() + eyes.GAZE_M])
    aimed = [np.degrees(np.arccos(np.clip(look @ ((target - centre) / np.linalg.norm(target - centre)), -1, 1)))
             for look, centre in zip(looks, centres)]
    return bool(max(aimed) < 1.0)


def iris_read(srgb):
    """Whether the photo's iris colour is read within a tenth of its own (linear), the pupil and highlight left out."""
    colour, _, _ = eyes.photo_iris(photo(srgb))
    wanted = eyes.srgb_to_linear(srgb)
    return bool(np.all(np.abs(colour - wanted) <= 0.1 * wanted + 0.002))


def margins_read():
    """Where margin_along puts the lid on three rays out from a pupil (millimetres out, the ray sampled every
    STEP_M): a steep lid at 6 mm, a gentle one (rising 2 mm over 3.5 mm) ending at 9 mm, and a steep lid at 8 mm
    behind a 1.2 mm bump on the floor at 4 mm; and nothing along a floor that only curves up slowly."""
    out = np.arange(0.0, 0.014, eyes.STEP_M)
    steep = np.clip((out - 0.005) / 0.001, 0.0, 1.0) * 0.005
    gentle = np.clip((out - 0.0055) / 0.0035, 0.0, 1.0) * 0.002
    bumped = 0.0012 * np.exp(-0.5 * ((out - 0.004) / 0.0004) ** 2) + np.clip((out - 0.007) / 0.001, 0, 1) * 0.005
    curved = 0.19 * out
    found = [eyes.margin_along(depth, 1.0, 0.0) for depth in (steep, gentle, bumped, curved)]
    return [None if index is None else round(out[index] * 1000) for index in found]


def lidless_refused():
    """An eye with lid margins only beside it (none over or under) is refused."""
    margins = np.array([[0.012, 0.0, 0.1, 0.0], [-0.012, 0.0, 0.1, 180.0]])
    try:
        eyes.eye_depth(np.zeros(2), margins, 0.012)
    except ValueError:
        return "refused"
    return "placed"


HEAD = np.array([0.0, 1.6, 0.0])
RADIUS = 0.09
SHELL_M = 0.015
COLOURS = {"hair": (8.0, 2.0, 3.0), "skin": (70.0, 15.0, 24.0), "coat": (40.0, -5.0, 0.0)}


@functools.lru_cache(maxsize=1)
def toy():
    """(points, faces, Lab colour per face, hair truth per face, frame)."""
    ball = trimesh.creation.icosphere(subdivisions=4, radius=RADIUS)
    points = np.asarray(ball.vertices).copy()
    up = points[:, 1] / RADIUS
    front = points[:, 2] / RADIUS
    cap = np.clip((up - 0.05) / 0.15, 0.0, 1.0) * (front < 0.75)
    points += points / RADIUS * (SHELL_M * cap)[:, None]
    nose = np.exp(-((points[:, 0] / 0.015) ** 2 + ((points[:, 1] + 0.035) / 0.02) ** 2)) * (front > 0.0)
    points[:, 2] += 0.02 * nose
    points += HEAD
    body = trimesh.creation.cylinder(radius=0.16, height=0.45)
    body.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1, 0, 0]))
    body.apply_translation([0.0, 1.6 - RADIUS - 0.04 - 0.225, 0.0])
    body = body.subdivide().subdivide()
    faces = np.vstack([np.asarray(ball.faces), np.asarray(body.faces) + len(points)])
    points = np.vstack([points, np.asarray(body.vertices)])
    truth = np.zeros(len(faces), dtype=bool)
    truth[:len(ball.faces)] = cap[np.asarray(ball.faces)].mean(axis=1) > 0.5
    colours = np.tile(COLOURS["skin"], (len(faces), 1))
    colours[truth] = COLOURS["hair"]
    colours[len(ball.faces):] = COLOURS["coat"]
    colours += np.random.default_rng(1).normal(0.0, 1.0, colours.shape)
    return points, faces, colours, truth, labels.head_frame(points, faces, colours)


def labelled():
    points, faces, colours, _, frame = toy()
    return labels.hair_labels(points, faces, colours, frame, False, 0.3)[0]


def labels_hold():
    found, truth = labelled(), toy()[3]
    missed = (truth & ~found).sum() / truth.sum()
    extra = (found & ~truth).sum() / truth.sum()
    return missed < 0.05 and extra < 0.05, f"missed {missed:.3f}, extra {extra:.3f}"


def scalp_closes():
    points, faces, _, _, frame = toy()
    hair_faces = labelled()
    patch = scalp.scalp_patch(points, faces, hair_faces, frame)
    start = scalp.origin(frame)
    directions = trimesh.creation.icosphere(subdivisions=3).vertices
    over_hair = directions[(directions[:, 1] > 0.35) & (directions[:, 2] < 0.5)]
    shell = scalp.first_hit(points, faces[hair_faces], start, over_hair)
    under = scalp.first_hit(patch["points"], patch["triangles"], start, over_hair)
    holes = int((~np.isfinite(under)).sum())
    through = int((under > shell - 0.001).sum())
    skin = trimesh.Trimesh(points, faces[~hair_faces], process=False)
    seam = patch["points"][~patch["hole"]]
    step = float(np.percentile(skin.nearest.on_surface(seam)[1], 95))
    return holes == 0 and through == 0 and step < 0.002, f"holes {holes}, through {through}, step {step * 1000:.2f} mm"


def scalp_off_face_openings():
    """The scalp patch's points in front of the toy face, under and between its eyes, with a mouth cut open through the head (an
    open lip seam or nostril of a TRELLIS.2 head: the directions through it meet nothing)."""
    points, faces, _, _, frame = toy()
    hair_faces = labelled()
    middles = points[faces].mean(axis=1) - HEAD
    mouth = (np.abs(middles[:, 0]) < 0.02) & (np.abs(middles[:, 1] + 0.055) < 0.012) & (middles[:, 2] > 0.0)
    patch = scalp.scalp_patch(points, faces[~mouth], hair_faces[~mouth], frame)
    eyes, places = frame["eyes_middle"], patch["points"]
    return int(((places[:, 2] > HEAD[2]) & (places[:, 1] < eyes[1]) & (np.abs(places[:, 0] - eyes[0]) < 0.03)).sum())


def strands_fill():
    """The strands, at a fortieth of a head's density from 1500 guides (the toy's size, not the route's)."""
    saved = hair.DENSITY, strands.GUIDES, strands.CANDIDATES
    hair.DENSITY = {key: value / 40.0 for key, value in saved[0].items()}
    strands.GUIDES, strands.CANDIDATES = 1500, 40000
    try:
        return strands_measured()
    finally:
        hair.DENSITY, strands.GUIDES, strands.CANDIDATES = saved


def strands_measured():
    points, faces, colours, _, frame = toy()
    hair_faces = labelled()
    patch = scalp.scalp_patch(points, faces, hair_faces, frame)
    body = __main__.body_of(points, faces, hair_faces, patch, None, frame)
    model, model_labels = __main__.model_near_hair(points, faces, hair_faces)
    space = volume.hair_volume(model, model_labels, body, np.random.default_rng(2), scalp.origin(frame))
    style = {"length_m": 0.3, "wave_m": 0.001, "wave_period_m": 0.05, "parting": "none", "fringe_side": "none"}
    skin_like = labels.skin_like(colours)
    hairline = __main__.hairline_of(points, faces, hair_faces, skin_like, frame)
    field = flow.flow_field(points, faces, np.zeros((len(points), 2)), np.zeros((4, 4, 3), np.uint8), hair_faces,
                            space)
    counts, strand_points, _ = strands.regrown(space, field, patch, (points, faces[~hair_faces & skin_like]),
                                               hairline, frame, style)
    each = strand_points.reshape(len(counts), -1, 3)
    roots_off = trimesh.Trimesh(patch["points"], patch["triangles"]).nearest.on_surface(each[:, 0])[1]
    into = np.linalg.norm(each - HEAD, axis=2).min(axis=1) < RADIUS - 0.004
    reach = np.linalg.norm(each[:, -1] - each[:, 0], axis=1)
    return (np.percentile(roots_off, 99) < 0.002 and into.mean() < 0.01 and np.median(reach) > 0.02,
            f"roots off {np.percentile(roots_off, 99) * 1000:.2f} mm, into {into.mean():.3f}, "
            f"reach {np.median(reach) * 1000:.1f} mm")


def neck_toy(window):
    """A 10 cm neck of skin 15 cm under the eyes with no back (the hair hung there over a neck the model never had)
    and, when `window`, the hair step's hole in its jaw's corner (40 to 80 degrees round from the front on one side,
    12 to 15 cm under the eyes); its scalp's foot lies at z -0.08: (points, faces, frame, patch)."""
    neck = trimesh.creation.cylinder(radius=0.05, height=0.1, sections=64)
    neck.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1, 0, 0]))
    neck.apply_translation([0.0, -0.15, 0.0])
    neck = neck.subdivide().subdivide()
    points, faces = np.asarray(neck.vertices), np.asarray(neck.faces)
    middles = points[faces].mean(axis=1)
    round_from_front = np.degrees(np.arctan2(middles[:, 0], middles[:, 2]))
    gone = middles[:, 2] < 0.0
    if window:
        gone |= (round_from_front > 40) & (round_from_front < 80) & (middles[:, 1] < -0.12) & (middles[:, 1] > -0.15)
    frame = {"eyes_middle": np.zeros(3), "middle_x": 0.0, "centre": np.array([0.0, 0.0, -0.02])}
    heights = np.linspace(-0.03, 0.05, 9)
    foot = np.stack([np.zeros(9), heights, -0.08 - 0.2 * (heights + 0.03)], axis=1)
    patch = {"points": np.vstack([foot, [[0.0, 0.05, 0.09]]]), "hole": np.ones(10, dtype=bool),
             "directions": np.vstack([np.tile([0.0, 0.0, -1.0], (9, 1)), [[0.0, 0.0, 1.0]]]),
             "triangles": np.zeros((0, 3), np.int64)}
    return points, faces[~gone], frame, patch


def neck_closes_jaw():
    """The neck closed over the toy's jaw-corner hole: the share of rays out from the neck's middle through the hole
    that meet the tube within 3 mm inside the skin's 5 cm."""
    points, faces, frame, patch = neck_toy(True)
    tube, triangles = scalp.neck_closed(points, faces, np.zeros(len(faces), dtype=bool),
                                        np.ones(len(faces), dtype=bool), frame, patch)
    angle, height = np.meshgrid(np.radians(np.linspace(45, 75, 7)), np.linspace(-0.145, -0.125, 5))
    ways = np.stack([np.sin(angle.ravel()), np.zeros(angle.size), np.cos(angle.ravel())], axis=1)
    starts = np.stack([np.zeros(angle.size), height.ravel(), np.zeros(angle.size)], axis=1)
    met = scalp.met_along(tube, triangles, starts, ways)
    return round(float(np.mean(np.abs(met - 0.05) < 0.003)), 2)


def moved_in_chunks():
    """[whether `moved_together` read a chunk of needing points at a time moves the points it moves read all at once,
    the largest move]: 600 points in a 10 cm box, a third needing up to 4 mm, read 7 at a time against all 600."""
    rng = np.random.default_rng(5)
    placed = rng.uniform(0.0, 0.1, (600, 3))
    need = np.where(rng.random(600) < 1 / 3, rng.uniform(0.0, 0.004, 600), 0.0)
    ways = np.tile([0.0, 0.0, 1.0], (600, 1))
    kept = sheet_bound.BALL_CHUNK
    try:
        sheet_bound.BALL_CHUNK = 600
        whole = sheet_bound.moved_together(placed, need, ways)
        sheet_bound.BALL_CHUNK = 7
        chunked = sheet_bound.moved_together(placed, need, ways)
    finally:
        sheet_bound.BALL_CHUNK = kept
    return [bool(np.array_equal(whole, chunked)), round(float((chunked - placed)[:, 2].max()), 4)]


def neck_under_jaw():
    """The neck closed all round under the jaw (`scalp.JAW_KEPT_M`) over the toy whose skin is whole in front: the share
    of rays out from its middle 20 to 70 degrees off the front, 12.5 to 14.5 cm under the eyes, that meet the tube
    within 3 mm inside the skin's 5 cm."""
    points, faces, frame, patch = neck_toy(False)
    tube, triangles = scalp.neck_closed(points, faces, np.zeros(len(faces), dtype=bool),
                                        np.ones(len(faces), dtype=bool), frame, patch)
    angle, height = np.meshgrid(np.radians(np.linspace(20, 70, 6)), np.linspace(-0.145, -0.125, 5))
    ways = np.stack([np.sin(angle.ravel()), np.zeros(angle.size), np.cos(angle.ravel())], axis=1)
    starts = np.stack([np.zeros(angle.size), height.ravel(), np.zeros(angle.size)], axis=1)
    met = scalp.met_along(tube, triangles, starts, ways)
    return round(float(np.mean(np.abs(met - 0.05) < 0.003)), 2)


def neck_meets_nape():
    """The neck's back closed under a bob over a neck the model never had: its deepest point behind (z, m), over the
    toy whose scalp's foot lies at z -0.08, 8 cm behind its middle."""
    points, faces, frame, patch = neck_toy(False)
    tube, _ = scalp.neck_closed(points, faces, np.zeros(len(faces), dtype=bool), np.ones(len(faces), dtype=bool),
                                frame, patch)
    return round(float(tube[:, 2].min()), 4)


def scalp_holds_jaw():
    """The scalp over a ball's back hair with a jaw's corner standing 18% out at the seam 8 cm under the eyes and an
    ear as far out 2 cm over them: (the scalp meets the jaw's skin within 1 mm, fewer than 10 of its directions
    held to the ear's)."""
    ball = trimesh.creation.icosphere(subdivisions=5, radius=0.09)
    points, faces = np.asarray(ball.vertices).copy(), np.asarray(ball.faces)
    for middle in ([0.05, -0.075, 0.004], [-0.09, 0.0, 0.0]):
        middle = np.asarray(middle) / np.linalg.norm(middle) * 0.09
        points *= (1.0 + 0.2 * np.exp(-(np.sum((points - middle) ** 2, axis=1) / 0.015 ** 2) ** 2))[:, None]
    middles = points[faces].mean(axis=1)
    hair = (middles[:, 2] < -0.002) & (middles[:, 1] > -0.085)
    frame = {"eyes_middle": np.array([0.0, -0.02, 0.09]), "middle_x": 0.0, "centre": np.zeros(3)}
    patch = scalp.scalp_patch(points, faces, hair, frame)
    skin = scalp.first_hit(points, faces[~hair], scalp.origin(frame), patch["directions"])
    out = ~patch["hole"] & (skin > 1.12 * 0.09)
    jaw, ear = out & (patch["directions"][:, 0] > 0.3), out & (patch["directions"][:, 0] < -0.5)
    return bool(jaw.sum() > 10 and np.abs(patch["distance"] - skin)[jaw].max() < 0.001), bool(ear.sum() < 10)


def shell_layers():
    """The layer read across a 2 cm thick spherical shell of hair round a head's middle: at its inner 2 mm and at its
    outer 2 mm (0 is the scalp's side, 1 the outer surface)."""
    low = np.full(3, -0.12)
    shape = (121, 121, 121)
    middles = low + np.argwhere(np.ones(shape, dtype=bool)) * volume.VOXEL_M
    distance = np.linalg.norm(middles, axis=1).reshape(shape)
    filled = (distance > 0.09) & (distance < 0.11)
    layer, _ = volume.layered(filled, low, np.zeros(3))
    return (float(layer[filled & (distance < 0.092)].mean()) < 0.2, float(layer[filled & (distance > 0.108)].mean())
            > 0.8)


def skin_laid():
    """The model's skin at the hole's edge after `scalp.laid`: its largest distance off the scalp (m), over the toy
    with its hair's foot standing 3 mm more as a lip round the hole (the toy's edge already stands up to 8 mm)."""
    points, faces, _, _, frame = toy()
    hair_faces = labelled()
    patch = scalp.scalp_patch(points, faces, hair_faces, frame)
    start = scalp.origin(frame)
    edge = np.unique(faces[hair_faces])
    lip = np.unique(faces[~hair_faces])
    lip = lip[np.isin(lip, edge)]
    lifted = points.copy()
    lifted[lip] += scalp_way(lifted[lip], start) * 0.003
    laid = scalp.laid(lifted, faces, hair_faces, patch, frame)
    return float(trimesh.Trimesh(patch["points"], patch["triangles"]).nearest.on_surface(laid[lip])[1].max())


def scalp_way(places, start):
    """Unit ways from `start` to the places."""
    away = places - start
    return away / np.linalg.norm(away, axis=1, keepdims=True)


def groove_and_streak():
    """The cosines of the read groove way and paint streak way with the true ones, on a corrugated plane (grooves
    along y, 3 mm apart) and on a flat plane painted with streaks running 30 degrees off its u axis."""
    xs, ys = np.meshgrid(np.linspace(0.0, 0.03, 61), np.linspace(0.0, 0.03, 61))
    flat = np.column_stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)])
    corner = (np.arange(60)[:, None] * 61 + np.arange(60)[None, :]).ravel()
    faces = np.vstack([np.column_stack([corner, corner + 1, corner + 62]),
                       np.column_stack([corner, corner + 62, corner + 61])])
    wavy = flat + np.column_stack([np.zeros((xs.size, 2)), 0.0005 * np.sin(2.0 * np.pi * xs.ravel() / 0.003)])
    middle = np.abs(flat[faces].mean(axis=1)[:, :2] - 0.015).max(axis=1) < 0.01
    groove, _ = flow.grooves(wavy, faces, middle)
    rows, columns = np.mgrid[:512, :512]
    along = np.radians(30.0)
    texture = (127 + 100 * np.sin(2.0 * np.pi * (-columns * np.sin(along) - rows * np.cos(along)) / 8.0))
    texture = np.repeat(texture[..., None], 3, axis=2).astype(np.uint8)
    uv = flat[:, :2] / 0.03
    streak, _ = flow.streaks(flat, faces, uv, texture, middle)
    truth = np.array([np.cos(along), np.sin(along), 0.0])
    return (round(float(np.median(np.abs(groove[:, 1]))), 2) > 0.95,
            round(float(np.median(np.abs(streak @ truth))), 2) > 0.95)


def photo_waves():
    """The curl read off pictures of strands 1.2 mm apart: straight ones and ones waving 5 mm every 4 cm."""
    metre = 0.0004
    rows, columns = np.mgrid[:curl.SIZE, :curl.SIZE] * metre
    found = []
    for amplitude in (0.0, 0.005):
        phase = (columns - amplitude * np.sin(2.0 * np.pi * rows / 0.04)) / 0.0012
        lab = np.stack([50.0 + 20.0 * np.sin(2.0 * np.pi * phase), np.zeros_like(phase), np.zeros_like(phase)], -1)
        angle, _, _ = curl.strand_ways(lab, metre)
        usable = np.zeros(angle.shape, dtype=bool)
        usable[50:-50, 50:-50] = True
        found.append(curl.curl_of(curl.lines_of(angle, usable, metre)))
    straight, waving = found
    return (straight["wave_m"] == 0.0 and straight["curly"] == 0.0,
            0.0035 < waving["wave_m"] < 0.0065 and 0.03 < waving["period_m"] < 0.05 and waving["curly"] > 0.5)


def roots_and_beard_fade():
    """The roots' density share at the paint's hairline, 2 and 4 mm over it; whether the chin in front grows
    scalp hair; the share of beard roots kept at the beard's edge under the chin and NECK_FADE_M in."""
    fade = strands.hairline_fade(np.array([0.0, 0.002, 0.004]))
    frame = {"centre": np.zeros(3), "eyes": np.array([[-0.03, 0.0, 0.08], [0.03, 0.0, 0.08]]),
             "eyes_middle": np.array([0.0, 0.0, 0.08]), "nose": np.array([0.0, -0.035, 0.1])}
    chin = strands.grows_here(np.array([[0.0, -0.1, 0.06]]), frame, False)[0]
    smooth = np.array([[0.0, -0.14, 0.05], [0.0, -0.14 + beard.NECK_FADE_M, 0.05], [1.0, 1.0, 1.0]])
    places = np.repeat(smooth[:2], 2000, axis=0)
    faces = np.array([[0, 0, 2], [0, 1, 1]])
    kept = beard.neck_kept(places, smooth, faces, np.array([False, True]), frame, np.random.default_rng(3))
    return (round(float(fade[0]), 2) == hair.BABY_DENSITY[1] and 0.6 < fade[1] < 0.8 and fade[2] == 1.0,
            chin == 0.0, kept[:2000].mean() < 0.05 and kept[2000:].mean() > 0.95)


def swatch_rows():
    """A strand swatch table as `fibre.swatch_table` writes one, from a made-up smooth law: a pure head's lightness
    falling with its melanin (lighter for more redness) and its a* rising with its redness and melanin, a grey head's
    the white strands' and the pigmented ones' mixed, its spread rising as they differ."""
    rows, whitest = [], 80.0 * (1.0 - fibre.SWATCH["melanin"][0]) ** 0.7 + 6.0
    for case in fibre.swatch_cases():
        pigmented = 80.0 * (1.0 - case["melanin"]) ** 0.7 + 6.0 + 4.0 * case["redness"]
        white = case["white_share"]
        lightness = white * whitest + (1.0 - white) * pigmented
        spread = 4.0 + 0.4 * white * (1.0 - white) * (whitest - pigmented)
        rows.append({**{key: case[key] for key in ("melanin", "redness", "white_share")},
                     "lab": [lightness, 1.0 + 6.0 * case["redness"] * case["melanin"] * (1.0 - white), 3.0],
                     "spread": spread})
    return rows


def fibre_fitted():
    """A darker head gets more melanin; a warm head darker than the darkest swatch its hue's redness (1 here); a grey
    head the white share, melanin and redness whose swatch shows its colour and spread (0.7, 0.6 and 0.5). Each photo
    colour is the swatch's plus `fibre.DRAWN_OFFSET` (the sheet's head draws darker than the swatch's ball)."""
    rows = swatch_rows()
    offset = fibre.DRAWN_OFFSET
    dark = fibre.fibre_of(np.array([0.1, 0.07, 0.05]), np.array([12.0, 2.0, 3.0]) + offset, 6.0, rows)
    light = fibre.fibre_of(np.array([0.5, 0.4, 0.3]), np.array([45.0, 4.0, 12.0]) + offset, 6.0, rows)
    warm = fibre.fibre_of(np.array([0.08, 0.06, 0.05]), np.array([12.0, 7.0, 3.0]) + offset, 6.0, rows)
    pigmented, whitest = 80.0 * 0.4 ** 0.7 + 6.0 + 2.0, 80.0 * (1.0 - fibre.SWATCH["melanin"][0]) ** 0.7 + 6.0
    grey = fibre.fibre_of(np.array([0.65, 0.65, 0.64]),
                          np.array([0.7 * whitest + 0.3 * pigmented, 1.0 + 6.0 * 0.5 * 0.6 * 0.3, 3.0]) + offset,
                          4.0 + 0.4 * 0.7 * 0.3 * (whitest - pigmented), rows)
    return (dark["melanin"] > light["melanin"] and light["white_share"] == 0.0
            and warm["redness"] > 0.95 and warm["melanin"] > 0.95
            and abs(grey["white_share"] - 0.7) < 0.03 and abs(grey["melanin"] - 0.6) < 0.03
            and abs(grey["redness"] - 0.5) < 0.06,
            f"dark {dark['melanin']}, light {light['melanin']}, warm m {warm['melanin']} r {warm['redness']}, grey "
            f"white {grey['white_share']} m {grey['melanin']} r {grey['redness']}")


def silver_photo():
    """A 512-pixel close-up on a plain light grey backdrop (L 81): a silver bob as light as the backdrop (L 78, its
    strands' lightness spread 5), a skin face with two dark pupils under it: (sRGB picture, the hair's truth)."""
    size = 512
    rows, columns = np.mgrid[:size, :size]
    lab = np.zeros((size, size, 3))
    lab[...] = (81.0, 0.8, 1.9)
    head = ((columns - 256) / 150.0) ** 2 + ((rows - 230) / 190.0) ** 2 < 1.0
    hair = head & (rows < 330)
    strands = np.random.default_rng(5).normal(0.0, 5.0, size)[columns]
    lab[hair] = np.stack([78.0 + strands, np.full(size, 3.0)[columns], np.full(size, 4.0)[columns]], -1)[hair]
    face = ((columns - 256) / 95.0) ** 2 + ((rows - 250) / 130.0) ** 2 < 1.0
    face &= rows > 120
    lab[face] = (70.0, 15.0, 22.0)
    for column in (215, 297):
        lab[np.hypot(columns - column, rows - 200) < 5] = (10.0, 0.0, 0.0)
    from skimage.color import lab2rgb
    return np.clip(lab2rgb(lab), 0.0, 1.0), hair & ~face & (rows < 200 + labels.CLOSEUP["chin"] * 82)


def silver_hair_read():
    """The share of a silver bob's pixels the photo's hair holds, and the share of what it holds that is not hair."""
    picture, truth = silver_photo()
    found = labels.photo_hair(picture)
    return round(float((found & truth).sum() / truth.sum()), 2), round(float((found & ~truth).sum() / found.sum()), 2)


def white_bits_kept_as_hair():
    """The share of a white island on the toy's forehead labelled hair, the toy's hair silver and its coat a scarf's
    cream (the island nearer the cream, as an older woman's fringe bits were), and of brows painted in the dark toy
    hair's own colour there."""
    points, faces, colours, truth, frame = toy()
    middles = points[faces].mean(axis=1)
    over = middles[:, 1] - frame["eyes_middle"][1]
    forehead = (over > labels.FACE_BOX["over_eyes_m"]) & (over < 0.03) & (middles[:, 2] > 0.0) & ~truth
    forehead &= cKDTree(middles[truth]).query(middles, workers=-1)[0] < labels.STRAY_M / 2.0
    silver = colours.copy()
    silver[truth] = (82.0, 1.0, 2.0)
    silver[len(trimesh.creation.icosphere(subdivisions=4).faces):] = (90.0, 3.0, 9.0)
    silver[forehead] = (89.0, 3.0, 8.0)
    browed = colours.copy()
    browed[forehead] = COLOURS["hair"]
    found = [labels.hair_labels(points, faces, painted, frame, False, 0.3)[0][forehead] for painted in (silver, browed)]
    return int(forehead.sum() > 5), round(float(found[0].mean()), 2), round(float(found[1].mean()), 2)


def forehead_roots():
    """Whether hair roots 3 cm over the eyes in front of the forehead, beside it 40 degrees round, and 6 cm over
    them in front: under a fringe, then with none (the paint's hairline holds)."""
    frame = {"centre": np.zeros(3), "eyes": np.array([[-0.03, 0.0, 0.08], [0.03, 0.0, 0.08]]),
             "eyes_middle": np.array([0.0, 0.0, 0.08])}
    turned = np.radians(40.0)
    places = np.array([[0.0, 0.03, 0.09], [0.09 * np.sin(turned), 0.03, 0.09 * np.cos(turned)], [0.0, 0.06, 0.08]])
    return tuple(tuple(strands.grows_here(places, frame, fringed).tolist()) for fringed in (True, False))


def toy_head(count=4000, seed=0):
    """Points on a squashed sphere (radius about 0.1 m) with three bumps: a nose on its front (-y), an ear and a bun,
    so no turn maps it onto itself."""
    rng = np.random.default_rng(seed)
    way = rng.normal(size=(count, 3))
    way /= np.linalg.norm(way, axis=1, keepdims=True)
    points = way * np.array([0.08, 0.1, 0.12])
    for centre, rise in (([0, -1, 0], 0.03), ([1, 0, 0.3], 0.02), ([-0.5, 0.5, 0.7], 0.025)):
        centre = np.array(centre, float) / np.linalg.norm(centre)
        points += (rise * np.exp(-((way - centre) ** 2).sum(1) / 0.08))[:, None] * way
    return points


def turned(degrees, axis):
    """The rotation of `degrees` about the unit `axis`."""
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    angle = np.radians(degrees)
    cross = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(angle) * cross + (1 - np.cos(angle)) * cross @ cross


TRUTH = (0.3, turned(20, [0.2, 0.1, 1.0]), np.array([0.05, -0.2, 1.5]))


def nearest_among(points):
    """A nearest-index answer over `points` (a KD tree)."""
    tree = cKDTree(points)

    def answer(queries):
        return tree.query(queries)[1]
    return answer


def similarity_found():
    """The exact fit's largest point error (m), and its turn's determinant fitted onto the toy's mirror image (a
    turn, +1, never a reflection)."""
    source = toy_head()
    found = head_swap.similarity(source, head_swap.moved(source, *TRUTH))
    mirrored = head_swap.similarity(source, source * np.array([-1.0, 1.0, 1.0]))
    return (float(np.abs(head_swap.moved(source, *found) - head_swap.moved(source, *TRUTH)).max()),
            round(float(np.linalg.det(mirrored[1])), 6))


def icp_found():
    """The trimmed ICP's largest point error (m) on the clean points, from a start off in scale and turn, a fifth of
    its source points stray."""
    source = toy_head(1500, seed=1)
    target = head_swap.moved(toy_head(6000, seed=2), *TRUTH)
    strays = np.random.default_rng(3).uniform(-0.15, 0.15, size=(300, 3))
    start = (TRUTH[0] * 1.15, TRUTH[1], TRUTH[2] + np.array([0.004, -0.003, 0.005]))
    found = head_swap.trimmed_icp(np.vstack([source, strays]), target, start, nearest_among)
    clean = toy_head(500, seed=4)
    return float(np.abs(head_swap.moved(clean, *found[:3]) - head_swap.moved(clean, *TRUTH)).max())


def scale_scanned():
    """The scale `lowest` reads from misses scanned on a parabola whose least lies at 0.257."""
    scales = np.arange(0.16, 0.38, 0.02)
    return round(head_swap.lowest(scales, (scales - 0.257) ** 2 + 0.003), 6)


def seam_weights():
    """The seam's weight at the cut, halfway and at the band's top."""
    return [round(float(weight), 6) for weight in head_swap.eased([0.0, 0.5, 1.0], 1.0)]


def texel_share():
    """The texels of the lower-left half of a 64-texel square texture, over all its texels."""
    columns, _, weights = head_swap.texels_of([[0, 0], [1, 0], [0, 1]], 64)
    return len(columns) / 64 ** 2, bool((weights.sum(1) > 0.999).all())


def frames_agree():
    """The largest gap between a glTF point moved by the glTF matrix and the same point moved in Blender's frame."""
    matrix = np.eye(4)
    matrix[:3, :3] = TRUTH[0] * TRUTH[1]
    matrix[:3, 3] = TRUTH[2]
    point_gltf = np.array([0.1, 0.2, 0.3, 1.0])
    point_blender = np.array([point_gltf[0], -point_gltf[2], point_gltf[1], 1.0])
    moved_blender = matrix @ point_blender
    moved_gltf = head_swap.gltf_matrix(matrix) @ point_gltf
    return float(np.abs(moved_gltf - np.array([moved_blender[0], moved_blender[2], -moved_blender[1], 1.0])).max())
def skin_flat_grid(colour, size_m=0.1):
    """A flat front grid for the skin's step: `colour(x, y)` painted, every pixel seen and facing forward."""
    xs = (np.arange(int(size_m / skin.STEP_M)) + 0.5) * skin.STEP_M - size_m / 2
    grid_x, grid_y = np.meshgrid(xs, xs)
    ones = np.ones_like(grid_x)
    return {"xs": xs, "ys": xs, "depth": ones * 0.1, "seen": ones > 0, "facing": ones, "normal_x": 0 * ones,
            "normal_y": 0 * ones, "colour": colour(grid_x, grid_y)}


def skin_blobs(x, y):
    """A seeded paint of soft blobs a few millimetres across (the face's detail), sRGB."""
    rng = np.random.default_rng(3)
    total = np.zeros(np.shape(x))
    for centre_x, centre_y, radius in zip(rng.uniform(-0.05, 0.05, 160), rng.uniform(-0.05, 0.05, 160),
                                          rng.uniform(0.002, 0.005, 160)):
        total += np.exp(-0.5 * ((x - centre_x) ** 2 + (y - centre_y) ** 2) / radius ** 2)
    return np.stack([0.75 - 0.2 * np.tanh(total), 0.55 - 0.15 * np.tanh(total), 0.45 - 0.1 * np.tanh(total)], -1)


def skin_registered():
    """The photo found from a start 4 px and 2% off: its true place under half a pixel off over the face."""
    truth = skin.similarity(np.array([[-0.03, 0.0], [0.03, 0.0]]), np.array([[136.0, 210.0], [376.0, 200.0]]))
    rows, cols = np.mgrid[:420, :512]
    inverse = np.linalg.inv(np.vstack([truth, [0, 0, 1]]))
    model_x = inverse[0, 0] * cols + inverse[0, 1] * rows + inverse[0, 2]
    model_y = inverse[1, 0] * cols + inverse[1, 1] * rows + inverse[1, 2]
    photo = skin_blobs(model_x, model_y)
    grid = skin_flat_grid(skin_blobs, 0.08)
    start = truth * np.array([[1.02], [1.02]]) + np.array([[0, 0, 4.0], [0, 0, -3.0]])
    warp, _ = skin.registered(grid, photo, start)
    inner = slice(40, -40)
    found = np.stack(skin.mapped(warp, grid["xs"][inner], grid["ys"][inner]), -1)
    true = np.stack(skin.mapped({**warp, "matrix": truth, "displacement": 0 * warp["displacement"]},
                                grid["xs"][inner], grid["ys"][inner]), -1)
    return bool(np.abs(found - true).max() < 1.0), round(float(np.abs(found - true).max()), 3)


def skin_light_off():
    """The photo's light taken off: a shading that follows the normal flattened, a nose's gloss taken out, plain
    skin kept; the model's own fine creases (a 2 mm ripple in its normal the photo's broad light does not show) leave
    no lines in it (`skin.shading` reads the normal smoothed as the photo is)."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    tilt = np.sin(grid["xs"] * 20.0)[None, :] * np.ones((len(grid["ys"]), 1))
    crease = 0.3 * np.sin(grid["xs"] * 2.0 * np.pi / 0.002)[None, :] * np.ones((len(grid["ys"]), 1))
    grid["normal_x"] = np.clip(tilt + crease, -0.95, 0.95)
    grid["facing"] = np.sqrt(1 - grid["normal_x"] ** 2)
    albedo = np.array([0.5, 0.3, 0.22])
    lit = albedo * (0.9 + 0.1 * tilt)[..., None]
    light, _ = skin.shading(grid, lit, np.ones(tilt.shape))
    flat = eyes.luminance(lit / light)[:, 20:-20]
    glossy = albedo + 0.12
    cleaned, excess = skin.gloss_free(np.array([glossy, albedo]), np.full(2, eyes.luminance(albedo)),
                                      np.tile(albedo / albedo[0], (2, 1)))
    left = eyes.luminance(cleaned[0]) / eyes.luminance(albedo) - 1.0
    return [bool(flat.std() / flat.mean() < 0.02),
            bool(left < excess[0] / 2.0 and np.allclose(cleaned[0] / cleaned[0, 0], albedo / albedo[0], atol=0.01)),
            bool(np.abs(cleaned[1] - albedo).max() < 0.005)]


def skin_hollow_light_off():
    """A hollow the model's own front shuts reads shut, and the photo's darker, warmer light in it is divided out to
    the skin's colour round it (the render makes the hollow's shade again)."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    rows, cols = np.indices(grid["depth"].shape)
    pit = np.hypot(rows - 100, cols - 100) < 30
    grid["depth"] = np.where(pit, 0.1 - 0.015, 0.1)
    shut = skin.occlusion(grid)
    albedo = np.array([0.5, 0.3, 0.22])
    lit = albedo * (1.0 - shut[..., None] * np.array([0.6, 0.8, 0.9]))
    light, _ = skin.shading(grid, lit, np.ones(shut.shape))
    flat = lit / light
    inner = np.hypot(rows - 100, cols - 100) < 10
    return [bool(shut[inner].mean() > shut[~pit].mean() + 0.3),
            bool(np.abs(flat[inner].mean(axis=0) / flat[~pit].mean(axis=0) - 1.0).max() < 0.08)]


def skin_matte_beside_brows():
    """Plain skin between a dark brow and a dark lid opening is no highlight (`skin.matte_skin` reads its matte over
    plain skin, `skin.plain_skin`): pressed by under 1%, while a real highlight on the cheek is still pressed."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    rows, cols = np.indices(grid["seen"].shape)
    albedo = np.array([0.5, 0.3, 0.22])
    flat = np.ones(rows.shape + (3,)) * albedo
    flat[(rows > 60) & (rows < 72)] *= 0.12  # a brow
    flat[(rows > 80) & (rows < 88)] *= 0.05  # the lashes and the lid opening
    flat[(np.abs(rows - 150) < 3) & (np.abs(cols - 100) < 3)] *= 1.4  # a highlight on the cheek
    matte, chroma = skin.matte_skin(flat, np.ones(rows.shape))
    cleaned, _ = skin.gloss_free(flat, matte, chroma)
    between = (rows > 73) & (rows < 79)
    left = eyes.luminance(cleaned[between]) / eyes.luminance(albedo)
    spot = eyes.luminance(cleaned[150, 100]) / eyes.luminance(albedo)
    return [bool(np.abs(left - 1.0).max() < 0.01), bool(spot < 1.25)]


def skin_socket_shade_off():
    """A socket the model's own front shuts, the photo's shade in it deeper than one line fitted over the whole face
    takes off (`skin.hollows`): within 10% of the open skin after (18% under before), and a stain on open skin keeps
    its own dark."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    rows, cols = np.indices(grid["depth"].shape)
    pit = np.hypot(rows - 60, cols - 100) < 22
    grid["depth"] = np.where(pit, 0.1 - 0.015, 0.1)
    shut = skin.occlusion(grid)
    albedo = np.array([0.5, 0.3, 0.22])
    stain = np.hypot(rows - 150, cols - 100) < 10
    lit = albedo * (1.0 - shut[..., None] * [0.6, 0.8, 0.9])
    lit[stain] *= 0.6
    skin_weight = np.ones(rows.shape)
    light, _ = skin.shading(grid, lit, skin_weight)
    light = light * skin.hollows(grid, lit / light, skin_weight)[..., None]
    flat = eyes.luminance(lit / light)
    level = flat[~(pit | stain) & (np.hypot(rows - 100, cols - 100) < 90)].mean()
    return [bool(abs(flat[np.hypot(rows - 60, cols - 100) < 8].mean() / level - 1.0) < 0.1),
            bool(flat[np.hypot(rows - 150, cols - 100) < 5].mean() / level < 0.7)]


def skin_photo_kept_off():
    """The photo's face leaves out its fringe (strands with skin between, from the top edge) and its lid openings but
    keeps its brows and a moustache under the pupils; the model's painted fringe wears no photo, its beard's middle
    may; the share rises over EDGE_FEATHER_M from its outer edge."""
    rows, cols = np.indices((200, 200))
    photo = np.ones((200, 200, 3)) * [0.85, 0.65, 0.55]
    strands = (rows < 70) & ((rows < 40) | (cols % 10 < 6))
    photo[strands] = 0.7
    photo[(np.abs(rows - 80) < 3) & (np.abs(cols - 60) < 20)] = [0.2, 0.15, 0.1]
    photo[(np.abs(rows - 150) < 5) & (np.abs(cols - 100) < 30)] = [0.2, 0.15, 0.1]  # a moustache, by a hair's
    photo[(rows > 150) & (np.abs(cols - 100) < 4)] = [0.2, 0.15, 0.1]  # line to the picture's edge
    pupils = np.array([[60.0, 100.0], [140.0, 100.0]])
    face = skin.face_mask(photo, 2000.0, pupils)
    marks = {"eyes": [{"upper": [[50, 100], [60, 95], [70, 100]], "lower": [[50, 100], [60, 105], [70, 100]]}]}
    opening = skin.eye_openings(face.shape, marks, 2000.0)
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * [0.85, 0.65, 0.55])
    grid["colour"][(grid["ys"] > 0.03)[:, None] & np.ones((1, len(grid["xs"])), bool)] = 0.7
    grid["colour"][(grid["ys"] < -0.03)[:, None] & (np.abs(grid["xs"]) < 0.02)[None, :]] = [0.2, 0.15, 0.1]
    free = skin.model_hair_free(grid, np.array([[-0.03, 0.0], [0.03, 0.0]]))
    flat = np.zeros(grid["depth"].shape)
    flat[20:180, 20:180] = 1.0
    share = skin.grid_share(grid, flat, np.full(flat.shape, np.inf))
    return [bool(face[55, 103] < 0.2), bool(face[80, 60] > 0.8), bool(face[150, 100] > 0.8),
            bool(opening[100, 60] and not opening[120, 60]),
            bool(free[190, 100] == 0 and free[100, 100] == 1 and free[20, 100] == 1),
            bool(share[100, 22] < 0.3 and share[100, 40] > 0.95)]


def skin_photo_beard_worn():
    """A bearded man's photo beard share (his hairs against the skin between them) is beard, the hood's grey folds
    under it and a shaded cheek as dark never; his model's beard painted on the cheeks is head hair to a shaven man's
    step, never to his."""
    rows, cols = np.indices((200, 200))
    photo = np.ones((200, 200, 3)) * 0.85
    photo[(np.abs(cols - 100) < 60) & (rows > 30) & (rows < 135)] = [0.85, 0.65, 0.55]
    beard = (np.abs(cols - 100) < 60) & (rows >= 135) & (rows < 175)
    photo[beard] = [0.25, 0.17, 0.12]
    photo[beard & (rows % 4 == 0) & (cols % 4 == 0)] = [0.85, 0.65, 0.55]  # the skin between the hairs
    photo[beard & (cols >= 135)] = [0.45, 0.32, 0.26]  # a cheek in shade, its pores faint
    photo[beard & (cols >= 135) & ((rows + cols) % 2 == 0)] = [0.47, 0.34, 0.28]
    photo[(np.abs(cols - 100) < 80) & (rows >= 175)] = np.where((cols[rows >= 175] % 3 == 0)[:, None], 0.3, 0.45)[
        np.abs(cols[rows >= 175] - 100) < 80]  # the hood's folds
    pupils = np.array([[70.0, 100.0], [130.0, 100.0]])
    share = skin.hair_share(photo, 1000.0, pupils)
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * [0.85, 0.65, 0.55])
    grid["colour"][(grid["ys"] < -0.035)[:, None] & (np.abs(grid["xs"]) > 0.042)[None, :]] = [0.2, 0.15, 0.1]
    model_pupils = np.array([[-0.03, 0.0], [0.03, 0.0]])
    shaven, bearded = (skin.model_hair_free(grid, model_pupils, beard) for beard in (False, True))
    return [bool(share[155, 100] > 0.9), bool(share[155, 150] < 0.1), bool(share[185, 100] < 0.1),
            bool(shaven[10, 192] == 0 and bearded[10, 192] == 1)]


def skin_photo_beard_read():
    """SAM 3's beard instances holding one of the face's beard places are kept (an instance off them never), written
    as run-length rows and read back exactly, within the jaw line (the neck under it never); no beard read, refused."""
    points = np.zeros((478, 2))
    places = {164: (100, 120), 0: (100, 130), 165: (90, 125), 391: (110, 125), 199: (100, 160), 200: (100, 155),
              138: (65, 140), 367: (135, 140), 214: (75, 150), 434: (125, 150)}
    for index, place in places.items():
        points[index] = place
    rows, cols = np.indices((200, 200))
    beard = (np.abs(cols - 100) < 45) & (rows >= 115) & (rows < 185)  # down past the jaw onto the neck
    stray = (rows > 20) & (rows < 40) & (cols > 20) & (cols < 40)  # a beard found on nothing of the face
    found = beard_read.holding(np.stack([beard, stray]), beard_read.places_of(points))
    runs = beard_read.runs_of(found)
    turn = np.linspace(0.0, 2.0 * np.pi, 36, endpoint=False)
    oval = np.column_stack([100 + 60 * np.sin(turn), 100 - 70 * np.cos(turn)])  # its chin at row 170
    marks = {"size": [200, 200], "face_oval": oval.tolist(), "beard": {"runs": runs}}
    kept = skin.photo_beard(marks, (200, 200))
    read_back = skin.photo_beard(dict(marks, face_oval=[[0, 0], [199, 0], [199, 199], [0, 199]]), (200, 200))
    try:
        skin.photo_beard({"size": [200, 200], "face_oval": oval.tolist()}, (200, 200))
        refused = False
    except ValueError:
        refused = True
    return [bool(not found[30, 30]), bool(np.array_equal(read_back[:199, :199], found[:199, :199])),
            bool(kept[150, 100] and kept[125, 60] and kept[125, 140]), bool(not kept[180, 100]), refused]


def skin_shares():
    """A point wears the photo only facing forward, on the front, inside the photo's face and clear of the eye."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    grid["facing"][:, :40] = 0.05  # the left side turned away
    mask = np.ones(grid["depth"].shape)
    mask[:40, :] = 0.0  # the bottom outside the photo's face
    turn = np.linspace(0, 2 * np.pi, 200)
    floor = np.column_stack([0.02 + np.outer(np.linspace(0, 0.005, 10), np.cos(turn)).ravel(),
                             np.outer(np.linspace(0, 0.005, 10), np.sin(turn)).ravel(), np.full(2000, 0.1)])
    coarse = {"share": skin.grid_share(grid, mask, skin.eye_floor_distance(grid, floor))}
    points = np.array([[0.0, 0.02, 0.1], [-0.04, 0.02, 0.1], [0.0, -0.04, 0.1], [0.02, 0.0, 0.1], [0.0, 0.02, 0.05]])
    shares = skin.point_shares(grid, coarse, points)
    zone = skin.tzone(np.array([[0.0, 0.0, 0.1], [0.045, 0.01, 0.1]]), np.zeros(3))
    return [bool(shares[0] > 0.95), *(bool(value < 0.05) for value in shares[1:]), bool(zone[0] > 0.9),
            bool(zone[1] < 0.1)]
def iris_unrolled():
    """A photo's iris (radius 30 px, its pupil 9 px, a catchlight on its pupil's edge, MediaPipe's circle 15% wide):
    its pupil read at its share, the catchlight gone from the iris picture, the white outside it."""
    picture = np.ones((300, 400, 3)) * (0.85, 0.82, 0.8)
    rows, cols = np.mgrid[:300, :400]
    marks = lid_marks(60.0, 40.0)
    for eye in marks["eyes"]:
        col, row = eye["iris_centre"][0], 150.0
        eye["iris_centre"], eye["iris_radius"] = [col + 2.0, row - 1.0], 30.0 / eyes.IRIS_PICTURE["radius"]
        eye["upper"] = (np.asarray(eye["upper"]) + [0.0, 50.0]).tolist()
        eye["lower"] = (np.asarray(eye["lower"]) + [0.0, 50.0]).tolist()
        out = np.hypot(cols - col, rows - row)
        picture[out < 30.0] = (0.3, 0.18, 0.1) * (1.0 + 0.15 * np.sin(np.arctan2(rows - row, cols - col) * 12))[
            out < 30.0, None]
        picture[out < 9.0] = 0.02
        picture[np.hypot(cols - col - 13, rows - row + 12) < 4.0] = 1.0
    sclera = (0.68, 0.58, 0.5)
    texture, stats = eyes.iris_picture(picture, marks, sclera, 0.125)
    size = len(texture)
    across = (np.arange(size) + 0.5) / size - 0.5
    out = np.hypot(*np.meshgrid(across, across)) / 0.125
    ring = (out > 0.4) & (out < 0.8)
    light = eyes.luminance(texture)
    return [bool(abs(stats["pupil_share"] - 0.3) < 0.025), bool(light[ring].max() < 1.5 * np.median(light[ring])),
            bool(np.allclose(texture[out > 1.1], sclera))]


def lashes_by_photo():
    """A photo with dense dark lashes over its upper lids gets the full lashes; one with a few gets fewer, never under
    the least."""
    shares = []
    for every in (2, 9):
        picture = np.ones((200, 400, 3)) * 0.75
        marks = lid_marks(30.0, 12.0)
        for eye in marks["eyes"]:
            for col, row in np.asarray(eye["upper"])[2:-2]:
                for step in range(-12, 13, every):
                    picture[int(row) - 14:int(row) - 1, int(col) + step] = 0.1
        shares.append(lids.lash_share(picture, marks))
    return [shares[0] == 1.0, lids.LASH_PHOTO["least"] <= shares[1] < 0.8]


def paint_lifted():
    """The paint's dark baked band (a socket's shade) lifted to the skin round it, plain skin left, a dark-haired
    piece (not skin's colour) left alone."""
    def paint(x, y):
        colour = np.ones(x.shape + (3,)) * np.array([0.8, 0.62, 0.52])
        colour[np.abs(y) < 0.003] *= 0.75
        colour[x > 0.03] = (0.1, 0.08, 0.07)
        return colour
    grid = skin_flat_grid(paint, 0.1)
    gain, dark = skin.paint_shade(grid)
    middle = len(grid["ys"]) // 2
    lifted = skin.linear(grid["colour"][middle, 50]) * gain[middle, 50]
    plain = skin.linear(grid["colour"][middle + 40, 50])
    return [bool(np.abs(lifted / plain - 1.0).max() < 0.15), bool(np.allclose(gain[middle + 40, 50], 1.0)),
            bool(dark[middle, 190] == 0.0)]


def steep_point_seen():
    """A point on a steep side (facing 0.3, its depth read 2 mm off by the front's pixels) is on the front; one 5 mm
    behind it is not."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5)
    grid["facing"][:] = 0.3
    points = np.array([[0.0, 0.0, 0.102], [0.0, 0.0, 0.095]])
    return skin.visible(grid, points).tolist()


def paint_toned():
    """The model's warm, dark skin paint (its broad tone a shade band and a rust patch) given the photo skin's colour
    statistics: its mean within a Lab unit of the photo's, its broad spread no wider than the photo's, its hair (not
    skin) untouched."""
    rows, cols = np.mgrid[:200, :200]
    texture = np.ones((200, 200, 3)) * np.array([0.55, 0.33, 0.22])
    texture[60:80] *= 0.6  # a baked shade band
    texture[120:160, 20:80] = (0.62, 0.3, 0.12)  # a rust patch
    texture[:, 180:] = (0.1, 0.08, 0.07)  # hair
    mask = cols < 170
    photo = np.ones((150, 150, 3)) * np.array([0.82, 0.62, 0.54])
    photo *= (1.0 + 0.03 * np.sin(np.arange(150) / 7.0))[:, None, None]
    photo_lab = skin.rgb2lab(photo)
    held = np.ones((150, 150), bool)
    toned, _ = skin.paint_toned(texture, mask, 2000.0, photo_lab, held)
    lab = skin.rgb2lab(toned)
    inner = (cols < 160) & (cols > 10)
    broad = skin.smoothed_over(lab, inner.astype(float), skin.PAINT_TONE["broad_m"] * 2000.0)
    photo_broad = skin.smoothed_over(photo_lab, held.astype(float), skin.PAINT_TONE["broad_m"] / skin.STEP_M)
    return [bool(np.abs(lab[inner].mean(axis=0) - photo_lab.mean(axis=(0, 1))).max() < 1.5),
            bool((broad[inner].std(axis=0) <= photo_broad.std(axis=(0, 1)) + 0.5).all()),
            bool(np.array_equal(toned[:, 180:], texture[:, 180:]))]


def layers_kept():
    """A hidden layer 3 mm behind the face, both pulled 5 mm forward onto one depth by the lid's move: the hidden layer
    stays at least LAYERS' `hidden_m` behind the face, the face moves as it was moved, a layer not free is left."""
    grid_x, grid_y = np.meshgrid(np.linspace(-0.005, 0.005, 21), np.linspace(-0.005, 0.005, 21))
    face = np.column_stack([grid_x.ravel(), grid_y.ravel(), np.zeros(grid_x.size)])
    hidden = face - [0.0, 0.0, 0.003]
    was = np.vstack([face, hidden])
    moved = was.copy()
    moved[:, 2] = 0.005
    free = np.ones(len(was), bool)
    kept = lids.layers_kept(was, moved, free)
    free[len(face):] = False
    left = lids.layers_kept(was, moved, free)
    count = len(face)
    return [bool((kept[:count] - kept[count:]).min() >= lids.LAYERS["hidden_m"] - 1e-9),
            bool(np.allclose(kept[:count], 0.005)), bool(np.allclose(left[count:], 0.005))]


def skin_wears_photo():
    """A dark painted patch (a painted brow) on skin is skin where it wears the photo and stays the model's own where
    it does not (all but its edge, which its neighbours settle)."""
    points, triangles = grid_mesh(np.linspace(0, 0.12, 61), np.linspace(0, 0.04, 21), lambda x, y: 0.0 * x)
    middles = points[triangles].mean(axis=1)
    brow = (np.abs(middles[:, 1] - 0.02) < 0.008) & ((np.abs(middles[:, 0] - 0.03) < 0.02)
                                                     | (np.abs(middles[:, 0] - 0.09) < 0.02))
    likeness = (~brow).astype(np.float64)
    shares = (points[:, 0] < 0.06).astype(np.float64)
    found = skin.skin_triangles(points, triangles, likeness, shares)
    left = brow & (middles[:, 0] < 0.06)
    right = brow & (middles[:, 0] > 0.06)
    return [bool(found[left].all()), bool(found[right].mean() < 0.2)]


LID_EYES = np.array([[-0.032, 0.0, 0.0], [0.032, 0.0, 0.0]])
LID_BALL = 0.012


def grid_mesh(xs, ys, depth):
    """A height-field mesh over the grid lines `xs`, `ys` with depth `depth(x, y)`: (points, triangles)."""
    grid_x, grid_y = np.meshgrid(xs, ys)
    points = np.column_stack([grid_x.ravel(), grid_y.ravel(), depth(grid_x, grid_y).ravel()])
    width = len(xs)
    corner = (np.arange(len(ys) - 1)[:, None] * width + np.arange(width - 1)[None, :]).ravel()
    return points, np.vstack([np.column_stack([corner, corner + 1, corner + width + 1]),
                              np.column_stack([corner, corner + width + 1, corner + width])])


def split_closed():
    """Whether half a grid's triangles split in four keep its area, leave no crack (a side inside the square used by
    one triangle only) and carry the UVs along (each new point's UV its place)."""
    points, triangles = grid_mesh(np.linspace(0, 1, 7), np.linspace(0, 1, 7), lambda x, y: 0.0 * x)
    chosen = points[triangles].mean(axis=1)[:, 0] < 0.5
    fine, carried, made = lids.refined(points, points[:, :2], triangles, chosen)
    corners = fine[made]
    area = 0.5 * np.abs(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])[:, 2]).sum()
    sides = np.sort(np.vstack([made[:, [0, 1]], made[:, [1, 2]], made[:, [2, 0]]]), axis=1)
    found, counts = np.unique(sides, axis=0, return_counts=True)
    middle = fine[found].mean(axis=1)
    inside = (middle[:, :2] > 1e-9).all(axis=1) & (middle[:, :2] < 1 - 1e-9).all(axis=1)
    return [bool(abs(area - 1.0) < 1e-9), bool((counts[inside] == 2).all()), bool(np.allclose(carried, fine[:, :2]))]


def lid_marks(half_width, half_height):
    """A photo's marks: two irises (10 px across) 200 px apart, each eye's lids an ellipse round its iris."""
    eyes_marks = []
    for col in (100.0, 300.0):
        turn = np.linspace(0.0, np.pi, 9)
        inner = 1.0 if col < 200 else -1.0  # the inner corner is towards the picture's middle
        upper = np.column_stack([col + inner * half_width * np.cos(turn), 100.0 - half_height * np.sin(turn)])
        lower = np.column_stack([col + inner * half_width * np.cos(turn), 100.0 + half_height * np.sin(turn)])
        eyes_marks.append({"upper": upper.tolist(), "lower": lower.tolist(), "iris_centre": [col, 100.0],
                           "iris_radius": 10.0})
    brows = [{"upper": [[60.0 + 80 * (col > 200) + 80 * k, 40.0] for k in (1, 0)],
              "lower": [[60.0 + 80 * (col > 200) + 80 * k, 60.0] for k in (1, 0)]} for col in (100.0, 300.0)]
    return {"eyes": eyes_marks, "brows": brows}


def photo_opening():
    """The photo's opening read round each eye (mm at 90 degrees, its half height laid by the frame's scale) and held
    inside the ball's silhouette at its corners."""
    laid = lids.photo_frame(lid_marks(30.0, 12.0), LID_EYES, 0.006)
    edges = lids.photo_outline(lid_marks(30.0, 12.0), laid, LID_EYES, LID_BALL)
    tall = [lids.edge_at(edge, 90.0) / (12.0 * laid.scale) for edge in edges]
    wide = [lids.edge_at(edge, 0.0) <= lids.CORNER_SHARE * LID_BALL + 1e-9 for edge in edges]
    return [bool(abs(value - 1.0) < 0.03) for value in tall] + [bool(value) for value in wide]


@functools.lru_cache(maxsize=1)
def lid_scene():
    """Two eyes (spheres) behind a face standing 4 mm in front of them, each opening an ellipse 13 mm tall with a deep
    floor inside; the photo's openings 9 mm tall: (points, triangles, eye views, old outlines, new edges)."""
    def depth(x, y):
        shares = [np.hypot((x - centre[0]) / 0.0115, y / 0.0065) for centre in LID_EYES]
        return np.where(np.min(shares, axis=0) < 1.0, -0.004, LID_BALL + 0.004)

    points, triangles = grid_mesh(np.arange(-0.06, 0.0601, 0.0007), np.arange(-0.027, 0.0271, 0.0007), depth)
    ball = trimesh.creation.icosphere(subdivisions=4, radius=LID_BALL)
    views = []
    for centre in LID_EYES:
        view = lids.front_view(np.asarray(ball.vertices) + centre, np.asarray(ball.faces), lids.eye_box(centre),
                               -np.inf)
        view["ball"] = view
        views.append(view)
    heads = [lids.front_view(points, triangles, lids.eye_box(centre), -1.0) for centre in LID_EYES]
    was = [lids.model_outline(head, view, centre) for head, view, centre in zip(heads, views, LID_EYES)]
    wanted = [1.0 / np.sqrt(np.cos(np.radians(lids.DEGREES)) ** 2 / 0.011 ** 2
                            + np.sin(np.radians(lids.DEGREES)) ** 2 / 0.0045 ** 2)] * 2
    return points, triangles, views, was, wanted


def lids_reshaped():
    """After the reshape: the opening's top and bottom on the photo's (within 0.4 mm), the lid's front just over the
    top and bottom margins LID_M over the eye (within 0.3 mm), and no lid point outside the opening inside the eye."""
    points, triangles, views, was, wanted = lid_scene()
    moved = lids.reshaped(points, np.zeros(len(points), bool), LID_EYES, LID_BALL,
                          [(old[0], old[1], new) for old, new in zip(was, wanted)], views)
    edge_ok, thin_ok, outside_ok = [], [], []
    for centre, view, new in zip(LID_EYES, views, wanted):
        head = lids.front_view(moved, triangles, lids.eye_box(centre), -1.0)
        found, _ = lids.model_outline(head, view, centre)
        edge_ok.append(all(abs(lids.edge_at(found, angle) - lids.edge_at(new, angle)) < 0.0004 for angle in (90, 270)))
        for angle in (90.0, 270.0):
            out = lids.edge_at(new, angle) + 0.001
            x, y = centre[0], out * np.sin(np.radians(angle))
            over = eyes.depth_at(head, [x], [y])[0] - eyes.depth_at(view, [x], [y])[0]
            thin_ok.append(abs(over - lids.LID_M) < 0.0003)
        degrees, reach = lids.polar(moved, centre)
        outside = (reach > lids.edge_at(new, degrees) + 0.0003) & (np.abs(moved[:, 0] - centre[0]) < 0.03)
        surface = eyes.depth_at(view, moved[outside, 0], moved[outside, 1])
        held = np.isfinite(surface)
        outside_ok.append(bool((moved[outside][held, 2] >= surface[held] + lids.GAP_M - 1e-6).all()))
    return [all(edge_ok), all(thin_ok), all(outside_ok)]


def lashes_grown():
    """Upper lashes root just outside the margin and rise to their tips, lower ones fall, all leaving forward."""
    points, triangles = grid_mesh(np.linspace(-0.03, 0.03, 31), np.linspace(-0.03, 0.03, 31),
                                  lambda x, y: 0.0 * x + 0.014)
    centre = np.zeros(3)
    head = lids.front_view(points, triangles, lids.eye_box(centre), -1.0)
    edge = np.full(len(lids.DEGREES), 0.008)
    found = []
    for upper in (True, False):
        made, _ = lids.lid_lashes(head, centre, edge, lids.lid_span(0.0, 180.0, upper), upper, 40,
                                  np.random.default_rng(1))
        out = np.hypot(made[:, 0, 0], made[:, 0, 1]) - 0.008
        rise = (made[:, -1, 1] - made[:, 0, 1]) * (1 if upper else -1)
        found += [bool(((out >= lids.LASH_ROOT_M[0] - 1e-9) & (out <= lids.LASH_ROOT_M[1] + 1e-9)).all()),
                  bool((rise > 0).all()), bool((made[:, -1, 2] > made[:, 0, 2]).all())]
    return found


def lashes_over_hole():
    """A lid whose outer corner lies over a hole in the head's front view (the older woman's narrowed face, #223 face2
    r2c) roots every lash on the skin beside it (`lids.nearest_depth`), and a lid with no head near it is refused."""
    points, triangles = grid_mesh(np.linspace(-0.03, 0.03, 31), np.linspace(-0.03, 0.03, 31),
                                  lambda x, y: 0.0 * x + 0.014)
    centre = np.zeros(3)
    head = lids.front_view(points, triangles, lids.eye_box(centre), -1.0)
    grid_x, grid_y = np.meshgrid(head["xs"], head["ys"])
    holed = {**head, "depth": np.where((grid_x < -0.0075) & (grid_x > -0.0105) & (np.abs(grid_y) < 0.004), np.nan,
                                       head["depth"])}
    edge = np.full(len(lids.DEGREES), 0.008)
    made, _ = lids.lid_lashes(holed, centre, edge, lids.lid_span(0.0, 180.0, True), True, 40,
                              np.random.default_rng(1))
    bare = {**head, "depth": np.where(np.hypot(grid_x, grid_y) < 0.015, np.nan, head["depth"])}
    try:
        lids.lid_lashes(bare, centre, edge, lids.lid_span(0.0, 180.0, True), True, 40, np.random.default_rng(1))
        refused = False
    except ValueError:
        refused = True
    return [bool(np.isfinite(made).all() and np.abs(made[:, 0, 2] - 0.014).max() < 1e-6), refused]


def brows_follow_photo():
    """A brow whose photo is dark on its outer half only grows its hairs there (90 percent or more), each lying on
    the skin."""
    marks = lid_marks(30.0, 12.0)
    photo = np.full((200, 400, 3), 0.8)
    photo[35:66, 60:100] = 0.3  # the left brow's outer half (its inner end by the picture's middle, at 140 px)
    laid = lids.photo_frame(marks, LID_EYES, 0.006)
    points, triangles = grid_mesh(np.linspace(-0.07, 0.07, 71), np.linspace(-0.01, 0.05, 31),
                                  lambda x, y: 0.0 * x + 0.02)
    head = lids.front_view(points, triangles, lids.brow_box(marks["brows"][0], 0, laid), -1.0)
    hairs, _ = lids.brow_hairs(marks["brows"][0], 0, laid, lids.photo_lightness(photo), head,
                               np.random.default_rng(2))
    outer = laid(np.array([[100.0, 50.0]]), 0)[0, 0]
    share = float((hairs[:, 0, 0] < outer).mean()) if len(hairs) else 0.0
    lying = bool((np.abs(hairs[..., 2] - 0.02) < 0.001).all())
    return [bool(len(hairs) > 20 and share >= 0.9), lying]


def brow_painted_over():
    """The painted brow over an eye painted over with the skin round it (each texel within a tenth of the skin's
    colour), and the skin beside it left as it was."""
    points, triangles = grid_mesh(np.linspace(-0.06, 0.06, 121), np.linspace(-0.03, 0.06, 91),
                                  lambda x, y: 0.0 * x + 0.02)
    uv = np.column_stack([(points[:, 0] + 0.06) / 0.12, (points[:, 1] + 0.03) / 0.09])
    texture = np.ones((180, 240, 3)) * np.array(SKIN)
    rows, cols = np.mgrid[:180, :240]
    place_x, place_y = cols / 239 * 0.12 - 0.06, (179 - rows) / 179 * 0.09 - 0.03
    brow = (np.abs(place_x + 0.032) < 0.018) & (np.abs(place_y - 0.018) < 0.004)
    texture[brow] = (0.25, 0.18, 0.12)
    painted, count = lids.unpainted(points, triangles, uv, texture, LID_EYES)
    covered = np.abs(painted[brow] - np.array(SKIN)).max(axis=1) < 0.1 * np.array(SKIN).max()
    return [bool(count > 0 and covered.mean() > 0.98), bool(np.allclose(painted[~brow & (place_x > 0.0)], SKIN))]


def cloth_grid(rows=30, columns=30):
    """A flat grid (x right, y up, 1 cm apart) as triangles: (points, faces)."""
    x, y = np.meshgrid(np.arange(columns) * 0.01, np.arange(rows) * 0.01)
    points = np.stack([x.ravel(), y.ravel(), np.zeros(x.size)], 1)
    corner = (np.arange(rows - 1)[:, None] * columns + np.arange(columns - 1)[None]).ravel()
    faces = np.concatenate([np.stack([corner, corner + 1, corner + columns], 1),
                            np.stack([corner + 1, corner + columns + 1, corner + columns], 1)])
    return points, faces


def cloth_kinds_settled():
    """A grid painted jacket over jeans with a fleck of shirt in the jacket and a few jeans faces in it: after the
    vote and the islands, how many faces are of the wrong kind (0)."""
    points, faces = cloth_grid()
    middles = points[faces].mean(1)
    wanted = np.where(middles[:, 1] > 0.15, cloth.KINDS.index("jacket"), cloth.KINDS.index("jeans"))
    found = wanted.copy()
    found[np.flatnonzero(middles[:, 1] > 0.2)[[5, 40, 41, 300]]] = cloth.KINDS.index("shirt")
    found[np.flatnonzero(middles[:, 1] > 0.2)[[100, 230]]] = cloth.KINDS.index("jeans")
    free = np.ones(len(faces), bool)
    return int((cloth.islands_joined(faces, cloth.settled(faces, found, free), free) != wanted).sum())


def cloth_waistband():
    """A tube (radius 15 cm, 40 cm long) whose top loop is the jeans' top: each point's distance over its surface from
    that loop against its height under it (within 2 mm), and which ride (the band's width under the top)."""
    turns, rows = 60, 41
    angle, height = np.meshgrid(np.arange(turns) * 2 * np.pi / turns, np.arange(rows) * 0.01)
    points = np.stack([0.15 * np.cos(angle.ravel()), height.ravel(), 0.15 * np.sin(angle.ravel())], 1)
    corner = (np.arange(rows - 1)[:, None] * turns + np.arange(turns)[None]).ravel()
    right = (corner // turns) * turns + (corner + 1) % turns
    faces = np.concatenate([np.stack([corner, right, corner + turns], 1),
                            np.stack([right, right + turns, corner + turns], 1)])
    top = np.flatnonzero(points[:, 1] > 0.395)
    distance = cloth.over_surface(points, faces, top)
    under = 0.40 - points[:, 1]
    riding = distance < cloth.WAISTBAND_M
    return [bool(np.abs(distance - under).max() < 0.002), bool(np.all(riding == (under < cloth.WAISTBAND_M - 1e-9)))]


def cloth_walk_tiled():
    """A two-joint walk of 5 frames whose last repeats its first 0.3 m on: its cycle (4 frames, 0.3 m), and the
    tiled walk's tenth frame (the third cycle's second frame) 0.6 m on from the clip's second."""
    worlds = np.tile(np.eye(4), (5, 2, 1, 1))
    for frame in range(5):
        worlds[frame, :, 2, 3] = 0.075 * frame
        turn = np.radians(20.0 * np.sin(frame / 4 * 2 * np.pi))
        worlds[frame, 1, :3, :3] = [[np.cos(turn), -np.sin(turn), 0], [np.sin(turn), np.cos(turn), 0], [0, 0, 1]]
    length, travel = cloth.cycle_of(worlds)
    played, inside, cycle, _ = cloth.tiled(worlds, 12)
    moved = played[9, 0, 2, 3] - worlds[1, 0, 2, 3]
    return [length, round(float(travel[2]), 6), int(inside[9]), round(float(moved), 6)]


def cloth_body_pushed():
    """A body ball (radius 1) under a shell ball: pushed in to the margin under a shell 5 mm over it, never moved
    under a shell 10 cm over it, never outward."""
    ball = trimesh.creation.icosphere(subdivisions=3)
    found = []
    for shell_radius in (1.005, 1.1):
        moves = cloth.pushes(ball.vertices, ball.faces, ball.vertex_normals, ball.vertices * shell_radius,
                             ball.faces, cloth.MARGIN_M)
        inward = -np.einsum("pd,pd->p", moves, ball.vertex_normals)
        found.append(round(float(inward.mean()), 3))
    return found


def cloth_tube_laid():
    """A body column (radius 10 cm, 60 cm tall, closed) inside a two-walled garment tube (walls at 12.6 and 13 cm,
    40 cm tall, open at both ends) with a sliver and a speck off it: the sim mesh laid over the body and cleaned is one
    piece with two rims (the tube's ends), no edge on three faces, at the inner wall's radius."""
    turn = trimesh.transformations.rotation_matrix(np.pi / 2, (1, 0, 0))
    body = trimesh.creation.cylinder(radius=0.1, height=0.6, sections=48, transform=turn)
    walls = []
    for radius in (0.126, 0.13):
        wall = trimesh.creation.cylinder(radius=radius, height=0.4, sections=64, transform=turn)
        wall.update_faces(np.abs(wall.face_normals[:, 1]) < 0.5)  # the caps off: an open tube
        wall.remove_unreferenced_vertices()
        walls.append(wall)
    sliver = trimesh.Trimesh([[0.2, 0.0, 0.0], [0.2, 0.01, 0.0], [0.2, 0.02, 1e-12]], [[0, 1, 2]])
    speck = trimesh.Trimesh([[0.5, 0.0, 0.0], [0.5, 0.01, 0.0], [0.5, 0.0, 0.01]], [[0, 1, 2]])
    shell = trimesh.util.concatenate(walls + [sliver, speck])
    garment = np.arange(len(shell.faces))
    points, faces = cloth.cloth_mesh.laid_over((body.vertices, body.faces), np.zeros(len(body.vertices), int),
                                               (shell.vertices, shell.faces), garment, np.zeros(len(garment), int),
                                               (["Hips"], [-1]), edge=0.02)
    points, faces = cloth.cloth_mesh.cleaned(points, faces)
    edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    shared = np.unique(edges, axis=0, return_counts=True)[1].max()
    radius = np.hypot(points[:, 0], points[:, 2])
    return [len(cloth.cloth_mesh.rims(faces)), len(np.unique(cloth.cloth_mesh.pieces_of(faces, len(points)))),
            int(shared), bool(np.abs(radius - 0.126).max() < 0.002)]


def cloth_mesh_mended():
    """A needle triangle in a grid collapsed (no corner under ANGLE_LEAST, the grid's other faces kept), and two
    triangles meeting at one point only made two fans (that point given twice)."""
    points, faces = cloth_grid(6, 6)
    points = np.vstack([points, [[0.0195, 0.0101, 0.0]]])  # half a millimetre off point 8: a needle to 13
    needle = int(np.flatnonzero((faces == 7).any(1) & (faces == 8).any(1) & (faces == 13).any(1))[0])
    faces = np.vstack([np.delete(faces, needle, axis=0), [[7, 36, 13], [36, 8, 13]]])
    mended_points, mended_faces = cloth.cloth_mesh.slivers_collapsed(points, faces)
    bow = cloth.cloth_mesh.fans_split(np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0.0]]),
                                      np.array([[0, 1, 2], [0, 3, 4]]))
    return [bool(cloth.cloth_mesh.corner_angles(mended_points, mended_faces).min() >= cloth.cloth_mesh.ANGLE_LEAST),
            len(mended_faces) >= len(faces) - 3, len(bow[0]), sorted(bow[1].ravel().tolist())]


def cloth_mesh_collapsed_once():
    """[how many points of a jittered grid's one collapse round lie neither at a grid point nor at the middle of a grid
    edge]: a point takes one collapse a round, as either end (a point kept by one collapse and taking another was
    moved twice, and merged away into a third it left the faces merged into it on a point that had gone: the man's
    hoodie's back crossed itself round a 5 cm hole, #223)."""
    points, faces = cloth_grid(24, 24)
    points[:, :2] += np.random.default_rng(1).uniform(-0.0049, 0.0049, (len(points), 2))
    made, _ = cloth.cloth_mesh.slivers_collapsed(points, faces, rounds=1)
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    allowed = np.concatenate([points, 0.5 * (points[edges[:, 0]] + points[edges[:, 1]])])
    return [int((cKDTree(allowed).query(made)[0] > 1e-9).sum())]


def cloth_mesh_never_folded():
    """[the rims' point counts, whether the area is kept] after one collapse round on a disc whose 1 mm edge's ends
    share a third neighbour (a triangle round one point): collapsed, two faces came down on each other, the smaller face
    beside them was dropped with them and the sheet had a hole (c's coat's collar, #223)."""
    ring = [[np.cos(angle) * 0.04, np.sin(angle) * 0.04, 0.0] for angle in np.arange(8) * np.pi / 4]
    points = np.array(ring + [[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, 0.02, 0.0], [0.006, 0.008, 0.0],
                              [-0.002, 0.01, 0.0]])
    start, end, top, middle, side = 8, 9, 10, 11, 12
    faces = np.array([[end, 6, 7], [end, 7, 0], [end, 0, 1], [end, 1, top], [top, 1, 2], [top, 2, 3], [top, 3, side],
                      [side, 3, 4], [side, 4, start], [start, 4, 5], [start, 5, 6], [start, 6, end],
                      [start, end, middle], [end, top, middle], [top, start, middle], [top, side, start]])
    mesh = trimesh.Trimesh(points, faces, process=False)
    trimesh.repair.fix_winding(mesh)
    made, made_faces = cloth.cloth_mesh.slivers_collapsed(points, np.asarray(mesh.faces), rounds=1)
    area = cloth.cloth_mesh.areas(points, np.asarray(mesh.faces)).sum()
    return [sorted(len(loop) for loop in cloth.cloth_mesh.rims(made_faces))[::-1],
            bool(abs(cloth.cloth_mesh.areas(made, made_faces).sum() - area) < 1e-9)]


def cloth_mesh_unfolded():
    """[a flat 5 x 5 grid, 1 cm apart, its middle point pushed 1.5 cm across past its neighbour: its faces turned over
    onto their neighbours (`cloth_mesh.turned_over`), none after `cloth_mesh.unfolded`, every point it moved a corner
    of a turned face, and the flat grid itself none]."""
    xs, ys = np.meshgrid(np.arange(5) * 0.01, np.arange(5) * 0.01, indexing="ij")
    points = np.stack([xs.ravel(), ys.ravel(), np.zeros(25)], axis=1)
    faces = np.array([face for row in range(4) for column in range(4) for face in (
        (row * 5 + column, row * 5 + 5 + column, row * 5 + 6 + column),
        (row * 5 + column, row * 5 + 6 + column, row * 5 + column + 1))])
    bent = points.copy()
    bent[12] = [0.035, 0.02, 0.0]
    turned = cloth_mesh.turned_over(bent, faces)
    laid = cloth_mesh.unfolded(bent, faces)
    moved = np.flatnonzero(np.linalg.norm(laid - bent, axis=1) > 0)
    return [int(turned.sum()), int(cloth_mesh.turned_over(laid, faces).sum()),
            bool(set(moved.tolist()) <= set(faces[turned].ravel().tolist())), int(cloth_mesh.turned_over(points, faces).sum())]


def cloth_mesh_caps_flipped():
    """[the least corner height over its edge before, in mm; after `cloth_mesh.caps_flipped`, above `CAP_M`; the face
    not on the capped edge kept; faces as many]: a corner 1.7 mm over an 11 mm inner edge (c's trouser hem, whose rim
    edge folded through the face beyond it in two walk frames, #223), its pair flipped to the other diagonal."""
    points = np.array([[0.0, 0.0, 0.0], [0.011, 0.0, 0.0], [0.0055, 0.0017, 0.0], [0.0055, -0.008, 0.0],
                       [0.016, 0.006, 0.0]])
    first, second, cap, low, beyond = range(5)
    faces = np.array([[first, second, cap], [second, first, low], [second, beyond, cap]])
    _, made_faces = cloth_mesh.caps_flipped(points, faces)
    return [round(float(cloth_mesh.heights(points, faces).min()) * 1000, 1),
            bool(cloth_mesh.heights(points, made_faces).min() > cloth_mesh.CAP_M),
            sorted(faces[2].tolist()) in [sorted(face) for face in made_faces.tolist()], len(made_faces)]


def rim_caps_in(points, faces):
    """How many rim caps a sheet holds: a face's rim edge with its far corner off the rim, nearer it than CAP_M, its
    foot on it."""
    sides = faces[:, [[0, 1, 2], [1, 2, 0], [2, 0, 1]]].reshape(-1, 3)
    _, inverse, counts = np.unique(np.sort(sides[:, :2], axis=1), axis=0, return_inverse=True, return_counts=True)
    rim = counts[inverse.ravel()] == 1
    on_rim = np.zeros(len(points), bool)
    on_rim[sides[rim, :2].ravel()] = True
    start, along, corner = points[sides[:, 0]], points[sides[:, 1]] - points[sides[:, 0]], points[sides[:, 2]]
    share = np.einsum("ij,ij->i", corner - start, along) / np.einsum("ij,ij->i", along, along)
    height = np.linalg.norm(np.cross(along, corner - start), axis=1) / np.linalg.norm(along, axis=1)
    return int((rim & ~on_rim[sides[:, 2]] & (height < cloth_mesh.CAP_M) & (share > 0) & (share < 1)).sum())


def cloth_mesh_rim_caps_cleared(corner_x, top):
    """[rim caps before; after `cloth_mesh.rim_caps_cleared`, in the rest and the start together; faces after; points
    after; how far any other point moved in either shape, renumbered, in mm; the corner's height over the rim's line
    in the rest, in mm; the start's corner where it was]: a corner 2.2 mm over
    an 18 mm rim edge at `corner_x` m along it (c's rollneck's left cuff, 152 degrees, which blew up in three of four
    turn runs, #223 12-17), its face the rim's only one, ringed by four faces more with their fifth point at `top`, the
    sheet's start carried `along` with its corner 5 mm off the rim (no cap there). With room above it, it is lifted
    to LIFT_SHARE of CAP_M; with a point 4 mm above it (lifted, its edge to it falls under SHORT_LEAST of EDGE_M and
    that point's height over its edge across under CAP_M), laid onto the rim, its face dropped; 3.2 mm from the rim
    edge's end as well (laid, its edge to that end 3.2 mm), its face dropped with the corner where it stands (a's
    jeans' and c's scarf's last caps, #223 12-18). Laid whatever it left, c's coat's start took a least angle of 0.0
    degrees; laid only, the cuff's was refused (#223 12-18)."""
    points = np.array([[0.0, 0.0, 0.0], [0.018, 0.0, 0.0], [corner_x, 0.0022, 0.0], [0.0, 0.012, 0.0],
                       [0.018, 0.012, 0.0], [*top, 0.0]])
    first, second, corner, left, right, peak = range(6)
    faces = np.array([[first, second, corner], [second, right, corner], [right, peak, corner], [peak, left, corner],
                      [left, first, corner]])
    start = points.copy()
    start[corner, 1] = 0.005
    made, made_faces, made_start = cloth_mesh.rim_caps_cleared(points, faces, along=[start])
    others = np.delete(np.arange(6), corner)
    moved = max(np.abs(made[others] - points[others]).max(), np.abs(made_start[others] - start[others]).max())
    return [rim_caps_in(points, faces), rim_caps_in(made, made_faces) + rim_caps_in(made_start, made_faces),
            len(made_faces), len(made), round(float(moved) * 1000, 1), round(float(made[corner, 1]) * 1000, 2),
            bool(np.allclose(made_start[corner], start[corner]))]


def cloth_mesh_rim_cap_merged():
    """[rim caps before, in the rest and the start; after `cloth_mesh.rim_caps_cleared`; faces after; points after;
    the start numbered as the rest (each kept point where it was in both, but the lifted corner in the rest); how far
    the kept points moved, in mm]: an inner point within CAP_M of its own rim edge, its four faces round it so
    near that lifting it, laying it onto the rim and opening its face are each refused (`change_holds`), is merged into
    the rim edge's nearer end (the point taken out of both shapes, the one after it numbered down), and a corner 1.5 mm
    over the rim edge beside it lifted."""
    first, second, corner, left, right, top, inner, outer = range(8)
    points = np.array([[0.0, 0.0, 0.0], [0.018, 0.0, 0.0], [0.002, 0.0015, 0.0], [0.0, 0.012, 0.0],
                       [0.018, 0.012, 0.0], [0.009, 0.012, 0.0], [0.0, 0.0025, 0.0], [-0.006, 0.004, 0.0]])
    faces = np.array([[first, second, corner], [second, right, corner], [right, top, corner], [top, left, corner],
                      [left, inner, corner], [inner, first, corner], [left, outer, inner], [outer, first, inner]])
    start = points.copy()
    start[corner, 1] += 0.003
    made, made_faces, made_start = cloth_mesh.rim_caps_cleared(points, faces, along=[start])
    kept = np.delete(np.arange(8), inner)
    still = np.delete(np.arange(7), corner)
    return [[rim_caps_in(points, faces), rim_caps_in(start, faces)],
            [rim_caps_in(made, made_faces), rim_caps_in(made_start, made_faces)], len(made_faces), len(made),
            bool(len(made_start) == len(made) and np.allclose(made_start, start[kept])),
            round(float(np.abs(made[still] - points[kept][still]).max()) * 1000, 1)]


def cloth_mesh_kept_upright():
    """[how many pairs of neighbouring faces face against each other] after one collapse round on a fan whose 2 mm
    edge's middle lies past the far side of a face round its end: collapsed there, that face turned over onto its
    neighbours (c's mended rollneck's thinned wall: 70 folded pairs, 9 crossings and a 2.5 cm hole at the shoulder,
    #223)."""
    points = np.array([[0.0, 0.0, 0.0], [0.002, 0.0, 0.0], [0.0036, 0.005, 0.0], [0.0111, 0.02, 0.0], [0.009, 0.0, 0.0],
                       [0.001, -0.006, 0.0], [-0.006, 0.0, 0.0], [-0.002, 0.006, 0.0]])
    start, end, near, far, right, low, left, top = range(8)
    faces = np.array([[start, end, near], [start, near, top], [start, top, left], [start, left, low], [start, low, end],
                      [end, low, right], [end, right, far], [end, far, near], [near, far, top]])
    mesh = trimesh.Trimesh(points, faces, process=False)
    trimesh.repair.fix_winding(mesh)
    made, made_faces = cloth.cloth_mesh.slivers_collapsed(points, np.asarray(mesh.faces), rounds=1)
    normals = np.cross(made[made_faces[:, 1]] - made[made_faces[:, 0]], made[made_faces[:, 2]] - made[made_faces[:, 0]])
    pairs = worn.face_adjacency_pairs(made_faces)
    return [int((np.einsum("ij,ij->i", normals[pairs[:, 0]], normals[pairs[:, 1]]) < 0.0).sum())]

def cloth_drawn_rides():
    """Points over and under a bent sheet bound to it move by none of the sheet's own move off its targets at rest and
    by all of a move the whole sheet makes off them; normals turn with their skinned turn (a zero one stays zero); a
    piece of the mesh with no riding point rides whole, one with a riding point keeps its loose."""
    points, faces = cloth_grid(8, 8)
    points[:, 2] = 0.3 * points[:, 0] ** 2
    render = np.random.default_rng(4).uniform([0.005, 0.005, -0.01], [0.065, 0.065, 0.01], (200, 3))
    binding = cloth.cloth_mesh.bound(render, points, faces)
    targets = np.stack([points, points + (0.0, 0.1, 0.0)])
    positions = np.stack([points, points + (0.0, 0.1, 0.03)])
    off = cloth.cloth_mesh.displaced(binding, positions, targets, faces)
    turn = trimesh.transformations.rotation_matrix(0.7, (0.3, 1.0, 0.2))
    moves = np.stack([np.eye(4), turn])[:, None]
    normals = np.array([[0.0, 0.0, 1.0], [0.0, 0.0, 0.0]])
    shaded = cloth.skinned_normals(normals, np.ones((2, 1)), moves)
    two = np.vstack([faces, faces + len(points)])
    riding = np.zeros(2 * len(points), bool)
    riding[0] = True
    anchored = cloth.anchored(two, riding)
    return [bool(np.abs(off[0]).max() < 1e-12), bool(np.abs(off[1] - (0.0, 0.0, 0.03)).max() < 1e-12),
            int(anchored[:len(points)].sum()), bool(anchored[len(points):].all()),
            bool(np.abs(shaded[1, 0] - turn[:3, 2]).max() < 1e-9), bool(np.abs(shaded[:, 1]).max() == 0.0)]

def cloth_jacket_off_legs():
    """[a face at the hips hanging from the hips may be jacket, the same face hanging from a thigh may not, a face
    under the wrist hanging from the hand may not], then under a long coat's hem at 0.6 m [the thigh's face at 0.92 m
    may, one at 0.7 m may, one at 0.5 m may not, the hand's may not]."""
    names = ["Hips", "Spine2", "Neck2", "Chest", "LeftFoot", "RightFoot", "LeftHand", "RightHand"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.15, 1.5, 1.3, 0.06, 0.06, 0.85, 0.85]
    person = {"names": names, "bind": bind}
    middles = np.array([[0.1, 0.92, 0.1], [0.1, 0.92, 0.1], [0.3, 0.8, 0.0]])
    short = cloth.allowed(person, middles, np.array(["Hips", "LeftLeg", "LeftHand"]))["jacket"].tolist()
    middles = np.array([[0.1, 0.92, 0.1], [0.1, 0.7, 0.1], [0.1, 0.5, 0.1], [0.3, 0.8, 0.0]])
    long = cloth.allowed(person, middles, np.array(["LeftLeg", "LeftLeg", "LeftLeg", "LeftHand"]), hem=0.6)
    return [short, long["jacket"].tolist()]


def cloth_shirt_round_neck():
    """[a face behind the neck 5 cm under Neck2 may be the T-shirt (a hood), one behind the chest 20 cm under it may
    not, one at the hood's height hanging from an upper arm may not, one in the open front at the chest may]
    (`allowed`: the garment under the jacket round the neck, ROUND_NECK_M)."""
    names = ["Hips", "Spine2", "Neck2", "Chest", "LeftFoot", "RightFoot", "LeftHand", "RightHand"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.15, 1.5, 1.3, 0.06, 0.06, 0.85, 0.85]
    person = {"names": names, "bind": bind}
    middles = np.array([[0.0, 1.45, -0.1], [0.0, 1.3, -0.1], [0.15, 1.45, 0.0], [0.0, 1.3, 0.1]])
    return cloth.allowed(person, middles, np.array(["Chest", "Chest", "LeftArm", "Chest"]))["shirt"].tolist()


def cloth_jeans_off_arms():
    """A jeans face whose points ride the hand wholly, half and half with the thigh, and the thigh, beside a laid
    hand's face (still_rig's hand part) sharing the last two (`cloth.jeans_off_arms`): [the hand's share at each of
    the four points]."""
    names = ["Hips", "LeftHand", "LeftLeg"]
    points = np.array([[0.0, 0.9, 0.0], [0.02, 0.9, 0.0], [0.04, 0.9, 0.0], [0.03, 0.88, 0.0], [0.0, 0.85, 0.0]])
    faces = np.array([[0, 1, 4], [1, 2, 3]])
    weights = np.array([[0.0, 1.0, 0.0], [0.0, 0.5, 0.5], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    person = {"names": names, "points": points, "faces": faces, "weights": weights, "hand": np.array([False, True])}
    kinds = np.array([cloth.KINDS.index("jeans"), cloth.KINDS.index("skin")])
    found = cloth.jeans_off_arms(person, kinds)
    return [round(float(found[number, 1]), 6) for number in (0, 1, 3, 4)]


def cloth_laid_hands_skin():
    """A person's laid hand (still_rig's hand part) whose wrist faces hang from the forearm and are painted the
    jacket's colour: [those faces' kinds are the skin's, the sleeve's are the jacket's] (`kinds_of` not taking the
    hand part as skin: the laid hands' wrists read as jacket and hung on its sim mesh)."""
    names = ["Hips", "Spine1", "Spine2", "Chest", "Neck2", "LeftArm", "LeftForeArm", "LeftHand", "LeftShin",
             "LeftFoot", "RightFoot", "RightArm", "RightForeArm", "RightHand", "RightShin"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.1, 1.15, 1.3, 1.5, 1.4, 1.05, 0.8, 0.45, 0.06, 0.06, 1.4, 1.05, 0.8, 0.45]
    bind[names.index("LeftArm"):names.index("LeftHand") + 1, 0, 3] = 0.3
    bind[names.index("RightArm"):names.index("RightHand") + 1, 0, 3] = -0.3
    places = ([("LeftArm", [0.3, 1.25 + 0.01 * k, 0.0], "jacket", False) for k in range(4)]
              + [("LeftShin", [0.1, 0.3 + 0.01 * k, 0.0], "jeans", False) for k in range(4)]
              + [("LeftHand", [0.3, 0.62 + 0.005 * k, 0.0], "skin", True) for k in range(3)]
              + [("LeftForeArm", [0.3, 0.80 + 0.01 * k, 0.0], "jacket", True) for k in range(3)])
    colour = {"jacket": [45.0, 10.0, 25.0], "jeans": [30.0, 0.0, -25.0], "skin": [70.0, 15.0, 18.0]}
    corner = np.array([[0.0, 0.0, 0.0], [0.004, 0.0, 0.0], [0.0, 0.004, 0.0]])
    points = np.concatenate([np.asarray(middle) + corner for _, middle, _, _ in places])
    faces = np.arange(len(points)).reshape(-1, 3)
    weights = np.zeros((len(points), len(names)))
    for number, (joint, _, _, _) in enumerate(places):
        weights[3 * number:3 * number + 3, names.index(joint)] = 1.0
    person = {"names": names, "bind": bind, "points": points, "faces": faces, "weights": weights,
              "lab": np.array([colour[kind] for _, _, kind, _ in places]),
              "head": np.zeros(len(faces), bool), "hand": np.array([hand for _, _, _, hand in places])}
    kinds = cloth.kinds_of(person)
    return [bool((kinds[-3:] == cloth.KINDS.index("skin")).all()),
            bool((kinds[:4] == cloth.KINDS.index("jacket")).all())]


def cloth_nowhere_kind():
    """Faces painted as the jeans hanging from a forearm under the jacket's hem (TRELLIS.2's trousers fused to the
    arm: no kind's place allows them) beside a sleeve, a shin and a hand: [their kind is the jeans', never the
    head's] (`kinds_of`: argmin over no allowed kind gave KINDS' first, the head)."""
    names = ["Hips", "Spine1", "Spine2", "Chest", "Neck2", "LeftArm", "LeftForeArm", "LeftHand", "LeftShin",
             "LeftFoot", "RightFoot", "RightArm", "RightForeArm", "RightHand", "RightShin"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.1, 1.15, 1.3, 1.5, 1.4, 1.05, 0.8, 0.45, 0.06, 0.06, 1.4, 1.05, 0.8, 0.45]
    bind[names.index("LeftArm"):names.index("LeftHand") + 1, 0, 3] = 0.3
    bind[names.index("RightArm"):names.index("RightHand") + 1, 0, 3] = -0.3
    places = ([("LeftArm", [0.3, 1.25 + 0.01 * k, 0.0], "jacket") for k in range(4)]
              + [("LeftShin", [0.1, 0.3 + 0.01 * k, 0.0], "jeans") for k in range(4)]
              + [("LeftHand", [0.3, 0.62 + 0.005 * k, 0.0], "skin") for k in range(3)]
              + [("LeftForeArm", [0.2, 0.70 + 0.01 * k, 0.0], "jeans") for k in range(3)])
    colour = {"jacket": [45.0, 10.0, 25.0], "jeans": [30.0, 0.0, -25.0], "skin": [70.0, 15.0, 18.0]}
    corner = np.array([[0.0, 0.0, 0.0], [0.004, 0.0, 0.0], [0.0, 0.004, 0.0]])
    points = np.concatenate([np.asarray(middle) + corner for _, middle, _ in places])
    weights = np.zeros((len(points), len(names)))
    for number, (joint, _, _) in enumerate(places):
        weights[3 * number:3 * number + 3, names.index(joint)] = 1.0
    person = {"names": names, "bind": bind, "points": points, "faces": np.arange(len(points)).reshape(-1, 3),
              "weights": weights, "lab": np.array([colour[kind] for _, _, kind in places]),
              "head": np.zeros(len(places), bool), "hand": np.zeros(len(places), bool)}
    kinds = cloth.kinds_of(person)
    return [cloth.KINDS[kind] for kind in kinds[-3:]]


def cloth_hood_inside():
    """A sheet round the neck (40 x 40 cells, 1.2 to 1.6 m, hanging from the Chest; Neck2 at 1.5 m) of the T-shirt's
    kind with two jacket pieces of 200 faces in it: one wholly round the neck (over 1.38 m) and one reaching down to
    1.2 m: [the first is the T-shirt's, the second stays the jacket's] (`cloth.hood_inside`: the hood's shaded inside
    hung on the jacket's sim mesh)."""
    names = ["Hips", "Chest", "Neck2", "LeftArm", "RightArm"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.3, 1.5, 1.4, 1.4]
    grid = np.array([[0.01 * col, 1.2 + 0.01 * row, 0.0] for row in range(41) for col in range(41)])
    cells = [(row, col) for row in range(40) for col in range(40)]
    faces = np.array([face for row, col in cells for face in
                      ([row * 41 + col, row * 41 + col + 1, (row + 1) * 41 + col],
                       [row * 41 + col + 1, (row + 1) * 41 + col + 1, (row + 1) * 41 + col])])
    weights = np.zeros((len(grid), len(names)))
    weights[:, names.index("Chest")] = 1.0
    person = {"names": names, "bind": bind, "points": grid, "faces": faces, "weights": weights}
    kinds = np.full(len(faces), cloth.KINDS.index("shirt"))
    inside = np.array([(25 <= row < 35) and (5 <= col < 15) for row, col in cells for _ in range(2)])
    reaching = np.array([(row < 30) and (25 <= col < 29) and row >= 5 for row, col in cells for _ in range(2)])
    kinds[inside | reaching] = cloth.KINDS.index("jacket")
    found = cloth.hood_inside(person, kinds)
    return [cloth.KINDS[found[np.flatnonzero(inside)[0]]], cloth.KINDS[found[np.flatnonzero(reaching)[0]]]]


def cloth_fused_to_leg():
    """Faces hanging from a forearm under a jacket's hem at 0.8 m beside a thigh's face at 0.1 m across: one 7 cm
    from it, one 15 cm out (a hand held out beside the thigh), one over the hem: [True, False, False]
    (`cloth.fused_to_leg`; the hoodie man's lump faces before his thighs took the jacket and stretched to his hands
    as straps)."""
    middles = np.array([[0.1, 0.7, 0.0], [0.15, 0.7, 0.05], [0.25, 0.7, 0.0], [0.15, 0.85, 0.05]])
    strongest = np.array(["LeftLeg", "LeftForeArm", "LeftForeArm", "LeftForeArm"])
    return cloth.fused_to_leg(middles, strongest, 0.8)[1:].tolist()


def beard_density_read():
    """A 4 cm beard square's strands at the style's `beard_density_m2` (0.4e6) over those at beard.DENSITY: about
    their ratio, 0.5 (the style's density left unread: 1.0)."""
    square = np.array([[0.0, -0.1, 0.05], [0.04, -0.1, 0.05], [0.04, -0.06, 0.05], [0.0, -0.06, 0.05],
                       [1.0, 1.0, 1.0]])
    faces = np.array([[0, 1, 2], [0, 2, 3], [4, 4, 4]])
    bearded = np.array([True, True, False])
    normals = np.tile([0.0, 0.0, 1.0], (5, 1))
    frame = {"centre": np.zeros(3), "nose": np.array([0.0, 0.0, 0.1]), "middle_x": 0.0}
    style = {"beard_length_m": 0.006, "beard_stubble_m": 0.002}
    counts = [len(beard.beard_strands(square, faces, bearded, normals, frame, given)[0])
              for given in ({**style, "beard_density_m2": 0.4e6}, style)]
    return round(counts[0] / counts[1], 1)


def beard_shaped():
    """A beard's roots on the cheek (over the chin's line): the share kept at the beard's edge and EDGE_FADE_M in;
    the chin's and the cheek's full lengths and grey shares (a style of 7 mm and 5% grey, the chin 12 mm and 25%);
    the moustache's way turned out to its side (its x) and the cheek's straight down (its y). The chin's point is
    found among a lip, the chin, a throat and a cheek root (`beard.chin_point`)."""
    frame = {"centre": np.zeros(3), "nose": np.array([0.0, -0.035, 0.1]), "middle_x": 0.0}
    smooth = np.array([[0.05, -0.05, 0.05], [0.05 + beard.EDGE_FADE_M, -0.05, 0.05], [1.0, 1.0, 1.0]])
    places = np.repeat(smooth[:2], 2000, axis=0)
    faces = np.array([[0, 0, 2], [0, 1, 1]])
    kept = beard.neck_kept(places, smooth, faces, np.array([False, True]), frame, np.random.default_rng(3))
    style = {"beard_length_m": 0.007, "beard_stubble_m": 0.002, "beard_chin_length_m": 0.012,
             "beard_white_share": 0.05, "beard_chin_white_share": 0.25}
    chin, cheek = [0.0, -0.1, 0.1], [0.06, -0.06, 0.05]
    spots = np.array([chin] * 4000 + [cheek] * 4000)
    far = np.array([[1.0, 1.0, 1.0], [1.0, 1.0, 1.1], [1.1, 1.0, 1.0]])
    found = beard.chin_point(np.array([[0.0, -0.06, 0.12], chin, [0.0, -0.13, 0.04], cheek]), frame)
    lengths = beard.beard_lengths(spots[[0, -1]], far, np.array([[0, 1, 2]]), np.array([False]), found, style)
    white = beard.beard_white(spots, found, style, np.random.default_rng(4))
    ways = beard.grown_way(np.array([[0.02, -0.03, 0.1], cheek]), np.array([[0.0, 0.0, 1.0], [1.0, 0.0, 0.0]]), frame)
    return (kept[:2000].mean() < 0.05 and kept[2000:].mean() > 0.95, np.round(lengths, 3).tolist(),
            [round(float(white[:4000].mean()), 2), round(float(white[4000:].mean()), 2)],
            bool(ways[0, 0] > 0.3), bool(ways[1, 1] < -0.99))


def beard_hairs_read():
    """A photo beard of dense dark hairs (a quarter of its pixels), lit skin between them (three fifths), pixels
    mixing the two and a few grey hairs: the hairs' colour is the dark hairs' own, within 1 L and 1 chroma
    (`beard.hairs_colour`). A beard root 2 and 5 mm in from the beard's edge, a style of 7 mm from 2 mm of stubble:
    half grown and full (`beard.beard_lengths`, FULL_FROM_EDGE_M)."""
    rng = np.random.default_rng(5)
    kinds = rng.choice(4, size=(80, 80), p=[0.25, 0.6, 0.13, 0.02])
    colours = np.array([[0.10, 0.075, 0.06], [0.75, 0.55, 0.45], [0.42, 0.31, 0.25], [0.75, 0.75, 0.73]])
    photo = colours[kinds]
    _, lab = beard.hairs_colour(photo, np.ones((80, 80), bool))
    hair = skin.rgb2lab(colours[:1][None])[0, 0]
    style = {"beard_length_m": 0.007, "beard_stubble_m": 0.002}
    edge = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.001], [0.001, 0.0, 0.0], [0.0, 1.0, 0.0]])
    lengths = beard.beard_lengths(np.array([[0.0, 0.002, 0.0], [0.0, 0.005, 0.0]]), edge,
                                  np.array([[0, 1, 2], [1, 2, 3]]), np.array([False, True]), np.zeros(3), style)
    return (bool(abs(lab[0] - hair[0]) < 1.0 and abs(np.hypot(*lab[1:]) - np.hypot(*hair[1:])) < 1.0),
            np.round(lengths, 4).tolist())


def beard_trimmed():
    """A trimmed beard (beard5, 2026-12-01). The skin under a beard, a lumpy 6 cm square with a mouth's rim in its
    middle, laid smooth and set in (`body.beard_inset`) by its `body.mouth_held`: the most the lips (within
    MOUTH_HELD_M of the rim) move, in mm, and whether the skin past the hold is laid smooth (its 2 mm lumps under a
    tenth of that) while a round chin under a full beard (a 5 cm ball, its front facing the face's) keeps its front
    within half a millimetre (#223 face, 2026-12-15: 150 rounds of neighbours' means set the hoodie man's chin 5.2 mm
    inside his head model's. Break, applied once, seen red, reverted: `body.masked_smooth` for Taubin's in
    `beard_inset`, the ball's front 17.5 mm in). The grey share
    under a mouth's corner (35 mm from the chin's point) and up a cheek (70 mm), for a chin's 35% over the beard's 5%
    (`beard.grey_weight`). On a beard square half grey, half under the moustache: whether a grey strand is thicker
    and a moustache strand thinner than a dark cheek strand."""
    steps = np.linspace(-0.03, 0.03, 31)
    grid_x, grid_y = np.meshgrid(steps, steps)
    flat = np.c_[grid_x.ravel(), grid_y.ravel()]
    points = np.c_[flat, 0.002 * np.sin(flat[:, 0] * 900.0) * np.sin(flat[:, 1] * 700.0)]
    index = np.arange(31 * 31).reshape(31, 31)
    faces = np.concatenate([np.c_[index[:-1, :-1].ravel(), index[:-1, 1:].ravel(), index[1:, 1:].ravel()],
                            np.c_[index[:-1, :-1].ravel(), index[1:, 1:].ravel(), index[1:, :-1].ravel()]])
    rim = np.flatnonzero(np.linalg.norm(flat, axis=1) < 0.003)
    held = body.mouth_held(points, rim)
    moved = np.linalg.norm(body.beard_inset(points, faces, np.ones(len(points)), np.array([0.0, 0.0, 1.0]), held)
                           - points, axis=1)
    near = np.linalg.norm(flat[:, None] - flat[rim][None], axis=2).min(axis=1)
    edge = np.abs(flat).max(axis=1) > 0.027
    past = (near > body.MOUTH_HELD_M + body.MOUTH_FADE_M) & ~edge
    smooth = np.abs(body.beard_inset(points, faces, np.ones(len(points)), np.array([0.0, 0.0, 1.0]), held)[past, 2])
    ball = trimesh.creation.icosphere(subdivisions=4, radius=0.05)
    round_chin = body.beard_inset(np.asarray(ball.vertices), np.asarray(ball.faces), np.ones(len(ball.vertices)),
                                  np.array([0.0, 0.0, 1.0]), np.ones(len(ball.vertices)))
    chin_front = np.argmax(ball.vertices[:, 2])
    style = {"beard_white_share": 0.05, "beard_chin_white_share": 0.35}
    spots = np.repeat([[0.035, 0.0, 0.0], [0.07, 0.0, 0.0]], 4000, axis=0)
    white = beard.beard_white(spots, np.zeros(3), style, np.random.default_rng(5))
    square = np.array([[-0.02, -0.06, 0.05], [0.06, -0.06, 0.05], [0.06, -0.02, 0.05], [-0.02, -0.02, 0.05],
                       [1.0, 1.0, 1.0]])
    frame = {"centre": np.zeros(3), "nose": np.array([0.0, 0.0, 0.1]), "middle_x": 0.0}
    counts, path, radius, grey, _ = beard.beard_strands(
        square, np.array([[0, 1, 2], [0, 2, 3], [4, 4, 4]]), np.array([True, True, False]),
        np.tile([0.0, 0.0, 1.0], (5, 1)), frame,
        {"beard_length_m": 0.006, "beard_stubble_m": 0.002, "beard_white_share": 0.5, "beard_density_m2": 0.4e6})
    roots, first = path[::beard.POINTS], radius[::beard.POINTS]
    mouth = beard.over_mouth(roots, frame)
    return (round(float(moved[near < body.MOUTH_HELD_M].max() * 1000.0), 2),
            bool(smooth.max() < 0.0002) and bool(abs(round_chin[chin_front, 2] - 0.05) < 0.0005),
            [round(float(white[:4000].mean()), 1), round(float(white[4000:].mean()), 2)],
            bool(first[grey].min() > first[~grey & ~mouth].max()),
            bool(first[~grey & mouth].max() < first[~grey & ~mouth].min()))


def under_beard_even():
    """Three speckled points (light, dark, mid) under a full beard's share, half its BEARD_FULL and none: their
    colour's spread under the full share (the shade even: none), and whether the bare one kept its paint; and whether
    the same points on the lips (`body.beard_painted` with no `mouth_held` share) keep theirs under a full beard and
    darker beard round them (#223 face, 2026-12-15: smoothed over BEARD_ROUNDS the beard's share laid the hoodie man's
    lips in the even shade. Break, applied once, seen red, reverted: `beard_painted` ignoring `lips`); and the
    beard's paint a point may wear where the photo's face texture is worn (its beard, the lips) and where it is not
    (`body.beard_unseen`; breaks, each applied once, seen red, reverted: the photo's share ignored, a pale patch under
    his lower lip; the share by the lips alone, `mouth_held` (12-15's), the photo's beard laid in the even shade, #223
    face, 2026-12-16)."""
    speckled = np.array([[0.6, 0.4, 0.3], [0.05, 0.03, 0.02], [0.3, 0.2, 0.15]])
    skin = np.array([0.5, 0.35, 0.3])
    full = body.under_beard(speckled, skin, np.ones(3))
    some = body.under_beard(speckled, skin, np.full(3, body.BEARD_FULL / 2.0))
    bare = body.under_beard(speckled, skin, np.zeros(3))
    lips = body.beard_painted(speckled, speckled * 0.5, skin, np.ones(3), np.zeros(3))
    return (round(float(np.ptp(full, axis=0).max()), 3), bool(np.allclose(full[0], skin * body.BEARD_SKIN_SHADE)),
            bool(np.ptp(some, axis=0).max() < np.ptp(speckled, axis=0).max()), bool(np.allclose(bare, speckled)),
            bool(np.allclose(lips, speckled)), body.beard_unseen(np.array([1.0, 0.0])).tolist())


def cloth_hem_found():
    """A coat (a ring of radius 20 cm from 0.6 to 1.2 m, its paint the jacket's) over two legs (rings of 7 cm either
    side, from the floor to 1.0 m, their paint the jeans', so inside the coat they outnumber it): the hem read from
    0.9 m down, in metres (0.6), and read off every face of a band rather than its outermost (`outer_share` broken:
    under 0.9 m the legs outnumber the coat and the hem stays at its start)."""
    angles = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    coat = [[0.2 * np.cos(a), y, 0.2 * np.sin(a)] for a in angles for y in np.arange(0.605, 1.2, 0.01)]
    legs = [[side * 0.09 + 0.07 * np.cos(a), y, 0.07 * np.sin(a)] for side in (-1, 1) for a in angles
            for y in np.arange(0.005, 1.0, 0.005)]
    middles = np.array(coat + legs)
    nearer = np.r_[np.ones(len(coat), bool), np.zeros(len(legs), bool)]
    clothes = np.ones(len(middles), bool)
    found = cloth.jacket_hem(middles, nearer, clothes, 0.9)
    band = np.abs(middles[:, 1] - 0.8) < 0.01
    return [round(found, 2), bool(nearer[band].mean() < cloth.HEM_SHARE)]


def cloth_scarf_split():
    """A front of a chest: a cream scarf (two strands 3 to 9 cm off the middle, 4 cm forward) over a black shirt (the
    middle 3 cm, behind it) inside a camel jacket: [the scarf's faces found, the shirt's found]; the same front with the
    two colours side by side at one depth (a hoodie's grey and its dark drawstrings) has no scarf."""
    names = ["Spine1", "Chest", "Neck2"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.05, 1.2, 1.5]
    xs, ys = np.meshgrid(np.arange(-0.105, 0.106, 0.005), np.arange(1.1, 1.45, 0.005))
    xs, ys = xs.ravel(), ys.ravel()
    scarf = (np.abs(xs) > 0.03) & (np.abs(xs) < 0.09)
    shirt = np.abs(xs) <= 0.03
    middles = np.r_[np.c_[xs, ys, np.where(scarf, 0.12, 0.08)], np.c_[np.full(400, 0.2), np.linspace(1.1, 1.4, 400),
                                                                     np.full(400, 0.05)]]
    lab = np.r_[np.where(scarf[:, None], [85.0, 1.0, 8.0], np.where(shirt[:, None], [5.0, 0.0, 0.0], [58.0, 13.0, 24.0])),
                np.tile([58.0, 13.0, 24.0], (400, 1))]
    jacket = np.r_[~scarf & ~shirt, np.ones(400, bool)]
    person = {"names": names, "bind": bind, "lab": lab, "head": np.zeros(len(middles), bool)}
    strongest = np.full(len(middles), "Chest")
    found = cloth.scarf_split(person, middles, strongest, {"jacket": jacket})
    flat = middles.copy()
    flat[:, 2] = np.where(jacket, flat[:, 2], 0.08)
    none = cloth.scarf_split(person, flat, strongest, {"jacket": jacket})
    return [bool(np.array_equal(found["scarf"][:len(xs)], scarf)), bool(np.array_equal(found["shirt"][:len(xs)], shirt)),
            none == {}]


def cloth_scarf_rides_round_neck():
    """A scarf hanging 37 cm down the chest from a turtleneck's collar (the shirt, its top 3 cm, over the chest joint),
    meeting no head or skin (a cut just under the chin keeps the body's own neck): [its top rides, its foot hangs]
    (read off the head and skin alone it rode nowhere, rode whole and the measures had no loose point)."""
    points, faces = cloth_grid(40, 10)
    points[:, 1] += 1.11
    names = ["Spine1", "Chest", "Neck1"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.05, 1.2, 1.45]
    kinds = np.where(points[faces].mean(1)[:, 1] > 1.47, cloth.KINDS.index("shirt"), cloth.KINDS.index("scarf"))
    person = {"points": points, "faces": faces, "names": names, "bind": bind}
    used, scarf_faces = cloth.garment_of(person, kinds, "scarf")
    riding = cloth.riding_of(person, kinds, "scarf", used, scarf_faces)
    heights = points[used, 1]
    return [bool(riding[heights > 1.45].all()), bool(~riding[heights < 1.3].any())]


def cloth_under_coloured():
    """A person painted a mid grey jacket (L 53.4: sRGB 0.5), a camel shirt (CIELAB 58, 13, 24) and black trousers:
    the body under them [the trunk the jacket's grey in linear RGB (0.214), the legs near black], and with no jacket
    [the trunk the shirt's camel] (the trunk's and legs' fixed white and denim showed as patches)."""
    kinds = np.array([cloth.KINDS.index(kind) for kind in ("jacket", "shirt", "jeans")])
    person = {"lab": np.array([[53.389, 0.0, 0.0], [58.0, 13.0, 24.0], [3.0, 0.0, 0.0]])}
    found = cloth.under_colours(person, kinds)
    shirt_only = cloth.under_colours(person, np.where(kinds == cloth.KINDS.index("jacket"),
                                                      cloth.KINDS.index("shirt"), kinds))
    return [bool(np.allclose(found[0], 0.214, atol=0.003)), bool(found[1].max() < 0.01),
            bool(shirt_only[0][0] > shirt_only[0][2] * 1.5)]


SKIRT_NAMES = ["Hips", "LeftLeg", "RightLeg", "Chest", "LeftArm", "LeftForeArm", "LeftHand", "RightArm",
               "RightForeArm", "RightHand"]


def skirt_person(points, faces, weights):
    """A toy person on SKIRT_NAMES: the hips at 1 m, the hip joints at 0.9 m 10 cm either side, the chest at 1.3 m,
    the shoulders (Arm joints) at 1.4 m 20 cm either side."""
    bind = np.repeat(np.eye(4)[None], len(SKIRT_NAMES), axis=0)
    places = {"Hips": (0, 1.0), "LeftLeg": (0.1, 0.9), "RightLeg": (-0.1, 0.9), "Chest": (0, 1.3),
              "LeftArm": (0.2, 1.4), "LeftForeArm": (0.2, 1.15), "LeftHand": (0.2, 0.9), "RightArm": (-0.2, 1.4),
              "RightForeArm": (-0.2, 1.15), "RightHand": (-0.2, 0.9)}
    for name, (x, y) in places.items():
        bind[SKIRT_NAMES.index(name), :2, 3] = x, y
    return {"names": SKIRT_NAMES, "bind": bind, "points": points, "faces": faces, "weights": weights}


def cloth_skirted():
    """A coat panel 40 cm wide from 1.1 m down to 0.5 m (1 cm apart), skinned to the hips over the hip joints (0.9 m)
    and to the thigh on its side under them, its outer lowest corner a cuff (on the left hand): under the hip joints its middle at
    the hem hangs from both thighs alike and from the pelvis (SKIRT_HIPS's hem share), its side (beyond its thigh)
    from its own thigh alone; over the hip joints and at the cuff the weights are
    their own, every row sums to one; a short jacket (all over 0.9 m) is left. A hand resting on the middle at 0.6 m
    (one point on the left hand) eases the skirt in over the surface: 2 cm under it a quarter of the skirt's (its
    pelvis 0.135 of the skirt's 0.54), so the coat by a swinging hand never tears (round 6)."""
    x, y = np.meshgrid(np.linspace(-0.2, 0.2, 41), np.linspace(0.5, 1.1, 61))
    points = np.round(np.c_[x.ravel(), y.ravel(), np.full(x.size, 0.1)], 6)
    corner = (np.arange(60)[:, None] * 41 + np.arange(40)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + 42], np.c_[corner, corner + 42, corner + 41]]
    weights = np.zeros((len(points), len(SKIRT_NAMES)))
    weights[points[:, 1] >= 0.9, 0] = 1.0
    weights[(points[:, 1] < 0.9) & (points[:, 0] > 0), 1] = 1.0
    weights[(points[:, 1] < 0.9) & (points[:, 0] <= 0), 2] = 1.0
    cuff = int(np.flatnonzero((points[:, 0] == 0.2) & (points[:, 1] == 0.5))[0])
    weights[cuff] = 0.0
    weights[cuff, SKIRT_NAMES.index("LeftHand")] = 1.0
    resting = int(np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == 0.6))[0])
    weights[resting] = 0.0
    weights[resting, SKIRT_NAMES.index("LeftHand")] = 1.0
    kinds = np.full(len(faces), cloth.KINDS.index("jacket"))
    found = cloth.skirted(skirt_person(points, faces, weights), kinds)
    middle = int(np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == 0.5))[0])
    side = int(np.flatnonzero((points[:, 0] == -0.2) & (points[:, 1] == 0.5))[0])
    over = points[:, 1] >= 0.9
    short = np.where((points[faces][:, :, 1] >= 0.9).all(1), cloth.KINDS.index("jacket"), cloth.KINDS.index("jeans"))
    return [round(float(found[middle, 0]), 3), bool(np.isclose(found[middle, 1], found[middle, 2])),
            [round(float(value), 3) for value in found[side, :3]], bool(np.allclose(found[over], weights[over])),
            bool(np.allclose(found[cuff], weights[cuff])), bool(np.allclose(found.sum(1), 1.0)),
            bool(np.allclose(cloth.skirted(skirt_person(points, faces, weights), short), weights)),
            round(float(found[int(np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == 0.58))[0]), 0]), 3)]


def hem_turns_with_shoe():
    """A jeans leg panel 30 cm wide from 0.30 m down to 0.08 m (1 cm apart) skinned to the left shin, over a shoe panel
    from 0.07 m down to 0.0 m on the left foot (`cloth.hem_on_shoes`): the hem's lowest row takes the foot's weights
    (all but the 1 cm gap's third), a row 4 cm up keeps the shin's; every row sums to one."""
    x, y = np.meshgrid(np.linspace(-0.15, 0.15, 31), np.r_[np.linspace(0.0, 0.07, 8), np.linspace(0.08, 0.30, 23)])
    points = np.round(np.c_[x.ravel(), y.ravel(), np.zeros(x.size)], 6)
    corner = (np.arange(30)[:, None] * 31 + np.arange(30)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + 32], np.c_[corner, corner + 32, corner + 31]]
    names = ["LeftShin", "LeftFoot"]
    weights = np.zeros((len(points), 2))
    weights[points[:, 1] >= 0.08, 0] = 1.0
    weights[points[:, 1] < 0.08, 1] = 1.0
    shoe = (points[faces][:, :, 1] <= 0.07).all(1)
    kinds = np.where(shoe, cloth.KINDS.index("shoes"), cloth.KINDS.index("jeans"))
    found = cloth.hem_on_shoes({"names": names, "points": points, "faces": faces, "weights": weights}, kinds)
    hem = int(np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == 0.08))[0])
    up = int(np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == 0.12))[0])
    return [round(float(found[hem, 1]), 3), round(float(found[up, 1]), 3), bool(np.allclose(found.sum(1), 1.0))]


def seam_held_to_shoe():
    """`hem_turns_with_shoe`'s jeans over its shoe (`cloth.seam_eased`): the hem's row on the shoe takes none of the
    cloth's move, the row 1 cm up a third, the row 5 cm up all of it."""
    x, y = np.meshgrid(np.linspace(-0.15, 0.15, 31), np.r_[np.linspace(0.0, 0.07, 8), np.linspace(0.08, 0.30, 23)])
    points = np.round(np.c_[x.ravel(), y.ravel(), np.zeros(x.size)], 6)
    corner = (np.arange(30)[:, None] * 31 + np.arange(30)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + 32], np.c_[corner, corner + 32, corner + 31]]
    shoe = (points[faces][:, :, 1] <= 0.07).all(1)
    kinds = np.where(shoe, cloth.KINDS.index("shoes"), cloth.KINDS.index("jeans"))
    used, own = cloth.garment_of({"faces": faces}, kinds, "jeans")
    share = cloth.seam_eased({"points": points, "faces": faces}, kinds, "jeans", used, own)
    rows = [int(np.flatnonzero(used == np.flatnonzero((points[:, 0] == 0.0) & (points[:, 1] == height))[0])[0])
            for height in (0.07, 0.08, 0.12)]
    return [round(float(share[row]), 2) for row in rows]


def grid_sheet(count=21, spacing=0.01):
    """A flat sheet of count x count points `spacing` apart (z 0) and its triangles."""
    x, y = np.meshgrid(np.arange(count) * spacing, np.arange(count) * spacing)
    points = np.c_[x.ravel(), y.ravel(), np.zeros(x.size)]
    corner = (np.arange(count - 1)[:, None] * count + np.arange(count - 1)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + count + 1], np.c_[corner, corner + count + 1, corner + count]]
    return points, faces


def jeans_weights_smoothed():
    """A jeans sheet over a row of shoe faces, each point's shin and foot shares speckled 0 to 0.3 apart from its
    neighbours (`cloth.weights_smoothed`): the jeans' own points' shares within a tenth of the speckle of their
    neighbours', the points the shoes share kept, every row summing to one."""
    points, faces = grid_sheet()
    rng = np.random.default_rng(4)
    foot = rng.uniform(0.0, 0.3, len(points))
    weights = np.c_[1.0 - foot, foot]
    shoe = points[faces].mean(1)[:, 1] < 0.02
    kinds = np.where(shoe, cloth.KINDS.index("shoes"), cloth.KINDS.index("jeans"))
    found = cloth.weights_smoothed({"points": points, "faces": faces, "weights": weights}, kinds, "jeans")
    shared = np.zeros(len(points), bool)
    shared[faces[shoe].ravel()] = True
    edges = faces[~shoe][:, [0, 1]]
    edges = edges[~shared[edges].any(1)]
    return [bool(np.abs(found[edges[:, 0], 1] - found[edges[:, 1], 1]).mean()
                 < np.abs(weights[edges[:, 0], 1] - weights[edges[:, 1], 1]).mean() / 10),
            bool(np.allclose(found[shared], weights[shared])), bool(np.allclose(found.sum(1), 1.0))]


def cloth_short_edge_collapsed():
    """A tiny triangle of 1 mm sides set in a 1 cm hexagon (no corner under ANGLE_LEAST) collapsed: no edge under
    3 mm is left (the hoodie man's jeans kept a 1 mm edge, read as a stretch of 0.68)."""
    ring = np.array([[np.cos(angle), np.sin(angle), 0.0] for angle in np.arange(6) * np.pi / 3]) * 0.01
    inner = np.array([[np.cos(angle), np.sin(angle), 0.0] for angle in np.arange(3) * 2 * np.pi / 3]) * 0.000577
    points = np.r_[ring, inner]
    faces = [[6, 7, 8]]
    for side in range(6):
        near = 6 + (side // 2)
        faces.append([side, (side + 1) % 6, near if side % 2 == 0 else 6 + ((side + 1) // 2) % 3])
    for inner_point in range(3):
        faces.append([6 + inner_point, 6 + (inner_point + 1) % 3, (2 * inner_point + 1) % 6])
    mesh = trimesh.Trimesh(points, np.array(faces), process=False)
    trimesh.repair.fix_winding(mesh)
    before = cloth.cloth_mesh.corner_angles(points, np.asarray(mesh.faces)).min()
    mended, mended_faces = cloth.cloth_mesh.slivers_collapsed(points, np.asarray(mesh.faces))
    return [bool(before >= cloth.cloth_mesh.ANGLE_LEAST),
            bool(cloth.cloth_mesh.edge_lengths(mended, mended_faces).min() >= 0.003)]


def cloth_paint_read_from_top():
    """A picture red in its top half and blue in its bottom, read at a face whose glTF texture places lie near the
    top (v 0.1, glTF's v runs down): red, not blue (`file_places` left out: every face read its mirror row)."""
    picture = np.zeros((8, 8, 3))
    picture[:4, :, 0] = 1.0
    picture[4:, :, 2] = 1.0
    places = cloth.file_places(np.array([[0.4, 0.1], [0.6, 0.1], [0.5, 0.15]]))
    lab = cloth.face_paint(picture, places, np.array([[0, 1, 2]]))[0]
    return bool(lab[1] > 50 and lab[2] > 30)


def colour_toy():
    """A toy front (points on a plane facing +z, 0.6 m by 1.2 m, UV its box) painted as TRELLIS.2 paints, and its photo
    (RGBA, a margin of air round the person): (points, uv, paint texture, photo)."""
    xs, ys = np.meshgrid(np.linspace(0.0, 0.6, 150), np.linspace(0.0, 1.2, 300))
    points = np.column_stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)])
    uv = np.column_stack([xs.ravel() / 0.6, ys.ravel() / 1.2])
    height = 1.0 - (np.arange(128) + 0.5) / 128  # the texture's rows, top down, as heights
    paint = np.zeros((128, 64, 4), np.uint8)
    paint[..., 3] = 255
    fold = (np.arange(128) // 6) % 2 == 1
    paint[height > 0.5, :, :3] = (65, 72, 68)
    paint[(height > 0.5) & fold, :, :3] = (48, 54, 51)
    paint[(height <= 0.5) & (height > 0.1), :, :3] = (7, 7, 8)
    paint[height <= 0.1, :, :3] = (14, 3, 0)
    grain = np.random.default_rng(2).integers(-5, 6, paint[..., :3].shape)  # boots, trousers overlap
    paint[..., :3] = np.clip(paint[..., :3].astype(int) + grain, 0, 255).astype(np.uint8)
    photo = np.zeros((280, 160, 4), np.uint8)
    rows = 1.0 - (np.arange(240) + 0.5) / 240
    person = photo[20:260, 20:140]
    person[..., 3] = 255
    person[rows > 0.5, :, :3] = (131, 137, 123)
    person[(rows <= 0.5) & (rows > 0.1), :, :3] = (15, 15, 21)
    person[rows <= 0.1, :, :3] = (89, 51, 41)
    noise = np.random.default_rng(3).integers(-3, 4, person[..., :3].shape)
    person[..., :3] = np.clip(person[..., :3].astype(int) + noise, 0, 255).astype(np.uint8)
    return points, uv, paint, photo


def colour_body_toy():
    """A toy bust as `colour_toy`'s front: (points, uv, paint, photo, the paint's texture rows as heights)."""
    xs, ys = np.meshgrid(np.linspace(0.0, 0.6, 150), np.linspace(0.0, 1.2, 300))
    points = np.column_stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)])
    uv = np.column_stack([xs.ravel() / 0.6, ys.ravel() / 1.2])
    height = 1.0 - (np.arange(128) + 0.5) / 128
    paint = np.zeros((128, 64, 4), np.uint8)
    paint[..., 3] = 255
    paint[height > 0.9, :, :3] = (47, 37, 32)
    paint[(height <= 0.9) & (height > 0.6), :32, :3] = (166, 109, 99)
    paint[(height <= 0.9) & (height > 0.6), 32:, :3] = (55, 39, 35)
    paint[height <= 0.6, :, :3] = (65, 72, 68)
    grain = np.random.default_rng(2).integers(-3, 4, paint[..., :3].shape)
    paint[..., :3] = np.clip(paint[..., :3].astype(int) + grain, 0, 255).astype(np.uint8)
    photo = np.zeros((280, 160, 4), np.uint8)
    rows = 1.0 - (np.arange(240) + 0.5) / 240
    person = photo[20:260, 20:140]
    person[..., 3] = 255
    person[rows > 0.9, :, :3] = (36, 28, 23)
    person[(rows <= 0.9) & (rows > 0.6), :, :3] = (208, 158, 137)
    person[rows <= 0.6, :, :3] = (131, 137, 123)
    noise = np.random.default_rng(3).integers(-3, 4, person[..., :3].shape)
    person[..., :3] = np.clip(person[..., :3].astype(int) + noise, 0, 255).astype(np.uint8)
    return points, uv, paint, photo, height


def colour_body_kept():
    """The toy bust toned: its hair, the face's skin half and its dark half each within 2 Lab units of their paint;
    the jacket within 6 of the photo's sage."""
    from skimage.color import rgb2lab
    points, uv, paint, photo, height = colour_body_toy()
    centres, table, _, _ = colour.fitted(points, colour.texel_colours(paint, uv), photo)
    before = rgb2lab(paint[..., :3] / 255.0)
    after = rgb2lab(colour.toned_texture(paint, colour.heights_of(points), uv, centres, table)[..., :3] / 255.0)
    face = (height < 0.88) & (height > 0.62)

    def moved(rows, columns):
        return float(np.linalg.norm(after[rows][:, columns].reshape(-1, 3).mean(0)
                                    - before[rows][:, columns].reshape(-1, 3).mean(0)))

    sage = rgb2lab(np.array([[[131, 137, 123]]], float) / 255.0)[0, 0]
    jacket = float(np.linalg.norm(after[height < 0.55].reshape(-1, 3).mean(0) - sage))
    return [moved(height > 0.92, slice(None)) < 2.0, moved(face, slice(2, 30)) < 2.0,
            moved(face, slice(34, 62)) < 2.0, jacket < 6.0]


def colour_toned():
    """The toy's paint toned toward its photo: the jacket, trousers and boots within 6 Lab units of the photo's (the
    boots' trace of red never lost to the trousers), and the jacket's fold stripes keeping over half their depth."""
    from skimage.color import rgb2lab
    points, uv, paint, photo = colour_toy()
    centres, table, _, _ = colour.fitted(points, colour.texel_colours(paint, uv), photo)
    toned = rgb2lab(colour.toned_texture(paint, colour.heights_of(points), uv, centres, table)[..., :3] / 255.0)
    height = 1.0 - (np.arange(128) + 0.5) / 128
    fold = (np.arange(128) // 6) % 2 == 1

    def lab_of(rgb):
        return rgb2lab(np.array(rgb, float)[None, None] / 255.0)[0, 0]

    def off(rows, rgb):
        return float(np.linalg.norm(toned[rows].reshape(-1, 3).mean(0) - lab_of(rgb)))

    jacket, flat = height > 0.55, (height > 0.55) & ~fold
    depth_before = lab_of((65, 72, 68))[0] - lab_of((48, 54, 51))[0]
    depth_after = toned[flat].reshape(-1, 3)[:, 0].mean() - toned[jacket & fold].reshape(-1, 3)[:, 0].mean()
    return [off(jacket, (131, 137, 123)) < 6.0, off((height < 0.45) & (height > 0.15), (15, 15, 21)) < 6.0,
            off(height < 0.06, (89, 51, 41)) < 6.0, bool(depth_after > 0.5 * depth_before)]


def colour_placed():
    """Clusters taken by the photo's place a seen texel lies on: [a shaded scarf texel seen on the scarf's place takes
    the scarf's lift though its colour and height lie nearer the grey hair's kept cluster, a hair texel seen on the
    hair's place keeps its paint, a neck texel seen on the turtleneck's place (like none of its clusters) is clustered
    by colour and keeps its paint, points' places read off the front: the front ones facing it (wound either way) on
    their cells' place, one behind them and one seen edge on on none, a scarf's place takes the scarf's clusters
    alone and a place the kept hair is worn on says nothing]."""
    centres = np.array([[62.0, 6.0, 10.0, 41.0], [53.0, 3.5, 4.6, 56.0], [4.0, 0.5, -1.0, 30.0],
                        [59.5, 16.0, 22.0, 54.0]])
    table = [(centres[0, :3], np.ones(3), np.array([85.0, 2.0, 8.0])), None,
             (centres[2, :3], np.ones(3), np.array([6.0, 1.0, -4.0])), None]
    allowed = np.array([[True, False, False, False], [False, True, True, False], [False, False, True, False]])
    lab = np.array([[54.0, 4.0, 6.0], [53.0, 3.5, 4.6], [60.0, 15.0, 21.0]])
    toned = colour.toned_lab(lab, np.array([0.85, 0.93, 0.86]), centres, table, allowed)
    moved = np.linalg.norm(toned - lab, axis=1)
    points = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.5, 0.5, 0.0], [0.5, 0.5, -0.1]])
    normals = np.array([[0.0, 0.0, 1.0], [0.0, 0.0, -1.0], [0.0, 0.0, 1.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]])
    points = np.vstack([points, [[1.0, 0.0, 0.0]]])
    places = colour.seen_places(points, normals, (2, slice(0, 2), slice(0, 3)), np.full((2, 3), 7))
    pixel_places = np.repeat([0, 1], 200)
    paint = np.concatenate([np.repeat([0, 1], [180, 20]), np.repeat([1, 0], [150, 50])])
    rows = colour.place_clusters(pixel_places, paint, np.array([2, -1]), 2)
    return [bool(moved[0] > 15.0), bool(moved[1] < 0.5), bool(moved[2] < 0.5), places.tolist(), rows.tolist()]


def colour_two_parts():
    """The toy front as a swapped model's two textured primitives (its left half on the paint, its right half on the
    paint at twice the size), toned through the file: each picture keeps its size and each half's jacket reads within
    6 Lab units of the photo's sage."""
    import pathlib
    import tempfile
    from PIL import Image
    from skimage.color import rgb2lab
    from tools.props import glb_file
    points, uv, paint, photo = colour_toy()
    grid = np.arange(points.shape[0]).reshape(300, 150)
    scene = trimesh.Scene()
    halves = (("left", slice(0, 75), paint), ("right", slice(74, 150), paint.repeat(2, 0).repeat(2, 1)))
    for name, columns, picture in halves:
        block = grid[:, columns]
        corners = block[:-1, :-1].ravel(), block[:-1, 1:].ravel(), block[1:, :-1].ravel(), block[1:, 1:].ravel()
        triangles = np.vstack([np.column_stack([corners[0], corners[1], corners[3]]),
                               np.column_stack([corners[0], corners[3], corners[2]])])
        used = np.unique(triangles)
        mesh = trimesh.Trimesh(points[used], np.searchsorted(used, triangles), process=False)
        material = trimesh.visual.material.PBRMaterial(name=name, baseColorTexture=Image.fromarray(picture))
        mesh.visual = trimesh.visual.TextureVisuals(uv=uv[used], material=material)
        scene.add_geometry(mesh, geom_name=name)
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        scene.export(folder / "model.glb")
        Image.fromarray(photo).save(folder / "photo.png")
        colour.toned(folder / "model.glb", folder / "photo.png", folder / "toned.glb", folder / "colour.json")
        document, views = glb_file.read(folder / "toned.glb")
        parts = colour.parts_of(document, views)
        pictures = [colour.picture_of(document, views, image) for _, _, image in parts]
    sage = rgb2lab(np.array([[[131, 137, 123]]], float) / 255.0)[0, 0]
    jackets = [rgb2lab(colour.texel_colours(picture, part_uv)[part_points[:, 1] > 0.7]).mean(0)
               for (part_points, part_uv, _), picture in zip(parts, pictures)]
    return [[picture.shape[:2] for picture in pictures], [bool(np.linalg.norm(jacket - sage) < 6.0) for jacket in jackets]]


def tether_curtain():
    """A curtain (30 cm square, 2 cm apart, its top row riding) swung 2.5 cm toward and away from a ball behind it,
    as tethered cloth feeling g toward the ball (its limb turned a quarter): [its riding row on its targets, every point
    within its tether, no point deeper toward the ball than its target or half a millimetre past the clearance, the
    loose cloth hanging over a centimetre off its targets, no edge stretched past 5%]."""
    xs, ys = np.meshgrid(np.linspace(-0.15, 0.15, 16), np.linspace(0.0, -0.3, 16))
    points = np.column_stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)])
    grid = np.arange(256).reshape(16, 16)
    corners = grid[:-1, :-1].ravel(), grid[:-1, 1:].ravel(), grid[1:, :-1].ravel(), grid[1:, 1:].ravel()
    faces = np.vstack([np.column_stack([corners[0], corners[2], corners[1]]),
                       np.column_stack([corners[1], corners[2], corners[3]])])
    riding = np.zeros(256, bool)
    riding[:16] = True
    ball = trimesh.creation.icosphere(3, 0.1)
    centre = np.array([0.0, -0.25, -0.13])
    frames = 45
    targets = np.repeat(points[None], frames, axis=0)
    targets[:, :, 2] -= 0.025 * np.sin(np.arange(frames) / 30.0 * 4.0 * np.pi)[:, None]
    body = np.repeat((np.asarray(ball.vertices) + centre)[None], frames, axis=0)
    tether = cloth_tether.tethers(cloth_tether.TETHER_M["jeans"], -points[:, 1])
    least = cloth_tether.allowances(targets, body, np.asarray(ball.faces), 0.0015)
    run = cloth_tether.tethered(targets, tether, faces, body, np.asarray(ball.faces), 30.0, least,
                                np.tile([0.0, 0.0, -9.81], (frames, 256, 1)))

    def depth(positions):
        return 0.1 - np.linalg.norm(positions - centre, axis=2)

    edges = cloth_tether.edges_of(faces)
    built = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1)
    now = np.linalg.norm(run[:, edges[:, 0]] - run[:, edges[:, 1]], axis=2)
    return [float(np.abs(run[:, riding] - targets[:, riding]).max()) == 0.0,
            bool((np.linalg.norm(run - targets, axis=2) - tether).max() < 1e-9),
            bool((depth(run) - np.maximum(depth(targets), -0.0015)).max() < 0.0005),
            bool(np.linalg.norm(run - targets, axis=2).max() > 0.01), bool((now / built - 1.0).max() < 0.05)]


def tether_gravity():
    """The gravity a point feels beyond its rest hang (m/s^2), its limb unturned, turned a quarter and turned over."""
    moves = np.repeat(np.eye(4)[None, None], 3, axis=0)
    moves[1, 0, :3, :3] = [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
    moves[2, 0, :3, :3] = np.diag([-1.0, -1.0, 1.0])
    felt = cloth_tether.turned_gravity(np.ones((1, 1)), moves)[:, 0]
    return [round(float(np.linalg.norm(force)), 2) for force in felt]


def person_hair_removed():
    """The hair step's removed triangles read back from kept.glb's faces (`person.removed_faces`)."""
    faces = np.random.default_rng(3).integers(0, 50, (40, 3))
    taken = np.zeros(40, bool)
    taken[[1, 7, 8, 30]] = True
    return np.flatnonzero(person.removed_faces(faces, faces[~taken])).tolist()


def neck_fans_found():
    """A neck tube open at the cut (the swapped model's points) and a rig made of its faces, a fan from the cut loop's
    middle, one from a loop far under it (an armpit's), and one from a loop along the tube's front just under the cut
    and back round a collar over it, its middle on the model (a hood layer kept there): `person.neck_fans` finds the
    cut's fan and the whole collar fan, those faces lying along the tube too (the tube's kept, the armpit's kept)."""
    angles = np.linspace(0.0, 2.0 * np.pi, 48, endpoint=False)
    heights = np.linspace(0.0, 0.2, 41)
    ring = np.stack([np.cos(angles) * 0.05, np.zeros(48), np.sin(angles) * 0.05], -1)
    tube = np.concatenate([ring + (0.0, height, 0.0) for height in heights])
    faces = []
    for level in range(40):
        for step in range(48):
            first, second = level * 48 + step, level * 48 + (step + 1) % 48
            faces += [[first, second, second + 48], [first, second + 48, first + 48]]
    tube_faces = tube[np.array(faces)]
    cut_ring = ring + (0.0, 0.2, 0.0)
    cut_fan = np.stack([cut_ring, np.roll(cut_ring, -1, 0), np.tile((0.0, 0.2, 0.0), (48, 1))], 1)
    low_ring = ring * 0.6 + (0.3, -0.2, 0.0)
    low_fan = np.stack([low_ring, np.roll(low_ring, -1, 0), np.tile((0.3, -0.2, 0.0), (48, 1))], 1)
    wedge = np.array([[[0.05, 0.3, 0.0], [0.09, 0.33, 0.03], [0.1, 0.36, -0.02]]])  # out under the hair, over the band
    turns = np.linspace(-np.pi / 2, np.pi / 2, 13)
    loop = np.concatenate([np.stack([np.sin(turns) * 0.05, np.full(13, 0.19), np.cos(turns) * 0.05], -1),
                           np.stack([np.sin(turns[::-1]) * 0.09, np.full(13, 0.23), np.cos(turns[::-1]) * 0.09], -1)])
    collar_fan = np.stack([loop, np.roll(loop, -1, 0), np.tile(loop.mean(0), (len(loop), 1))], 1)
    around = np.linspace(-np.pi, np.pi, 200)
    collar = np.stack([np.sin(around) * 0.09, np.full(200, 0.23), np.cos(around) * 0.09], -1)
    swapped = np.concatenate([tube, low_ring, collar, loop.mean(0)[None]])
    found = person.neck_fans(swapped, np.eye(4), 0.2, 1.7,
                             np.concatenate([tube_faces, cut_fan, low_fan, wedge, collar_fan]))
    rest = len(tube_faces) + 97
    return [int(found[len(tube_faces):len(tube_faces) + 48].sum()), int(found[:len(tube_faces)].sum()),
            int(found[len(tube_faces) + 48:rest - 1].sum()), int(found[rest - 1]), int(found[rest:].sum())]


def neck_off_the_head():
    """Five points' weights over Chest, Neck1, Neck2 and the Head (the chain's joints 0.2 and 0.03 under the cut and
    at it): `person.neck_chained` moves the Head's share under the cut onto the chain by height, all of it at
    Neck1's height 0.03 under the cut (onto Neck1), half of it 0.01 under (onto Neck1 and Neck2 by height), none at
    the cut or over it, and leaves a nape's point hanging from no Head as it was: [each point's weights, rounded]."""
    weights = np.array([[0.6, 0.0, 0.0, 0.4], [0.0, 0.5, 0.0, 0.5], [0.0, 0.0, 0.0, 1.0], [0.0, 0.0, 0.0, 1.0],
                        [1.0, 0.0, 0.0, 0.0]])
    over = np.array([-0.03, -0.01, 0.0, 0.01, -0.03])  # NECK_UNDER 0.02
    chained = person.neck_chained(weights, over, 3, [0, 1, 2], np.array([-0.2, -0.03, 0.0]))
    return np.round(chained, 3).tolist()


def head_edge_skirted():
    """A neck tube open at its foot (the head's edge at the cut) and closed nowhere else: `head_swap.skirt` hangs one
    copy of each foot point 1.3 cm down and 5 mm in and joins each open edge to its copies by two triangles facing
    out as the tube does: [new faces, the copies' lowest, their farthest from the axis, the share facing out]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 24, endpoint=False)
    ring = np.stack([np.cos(angles) * 0.05, np.sin(angles) * 0.05, np.zeros(24)], -1)
    points = np.concatenate([ring + (0.0, 0.0, height) for height in (0.0, 0.01, 0.02)])
    faces = np.array([face for level in range(2) for step in range(24) for face in
                      ([level * 24 + step, level * 24 + (step + 1) % 24, 24 + level * 24 + (step + 1) % 24],
                       [level * 24 + step, 24 + level * 24 + (step + 1) % 24, 24 + level * 24 + step])])
    copies, _, made = head_swap.skirt(points, faces, points[:, 2] < 0.005, (0.0, 0.0, -1.0), 0.013, 0.005)
    corners = np.r_[points, copies][made]
    normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    out = np.einsum("ij,ij->i", normals[:, :2], corners.mean(axis=1)[:, :2]) > 0
    return [len(made), round(float(copies[:, 2].min()), 4), round(float(np.hypot(*copies[:, :2].T).max()), 4),
            float(out.mean())]


def skirt_landed_neck_level():
    """The neck's photo skin, the skirt's landing and the level cut: [the lower face's points read (under the jaw, the
    face, the face with half a share, over the band), all photo points read when the face shows under
    NECK_PHOTO_LEAST, the copies landed (the near on its found point, the far and the unfound left), a point on the
    level plane at its height and its normal pointing up]."""
    heights = np.r_[np.full(120, 0.05), 0.01, 0.05, 0.1]
    share = np.r_[np.ones(120), 1.0, 0.5, 1.0]
    face = head_swap.photo_on_face(heights, share)
    few = head_swap.photo_on_face(heights[110:], share[110:])
    copies = np.zeros((3, 3))
    found = np.array([[0.0, 0.0, 0.004], [0.0, 0.0, 0.03], [9.0, 9.0, 9.0]])
    landed = head_swap.landed(copies, found, [0.004, 0.03, np.inf], 0.02)
    turn = np.array([[0.0, 0.0, 2.0], [0.0, 0.5, 0.0], [-2.0, 0.0, 0.0]])
    point, normal = head_swap.level_plane(turn, np.array([0.1, 0.3, -0.2]), 0.8)
    return [face[-4:].tolist(), int(few.sum()), bool(np.allclose(landed, [found[0], copies[1], copies[2]])),
            bool(np.isclose((turn @ point)[1] + 0.3, 0.8)), bool((turn @ (point + normal))[1] + 0.3 > 0.8)]


def neck_roles_read():
    """A swapped model's head (a neck tube from the cut up) and body (a neck tube under it and a collar ring 9 cm out
    over the cut), the head model's hair and skin middles beside the head: [the collar's face released, the head's
    neck not, the body 40 cm under the cut not; a head face on the hair read as the hair, one on the skin not]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 64, endpoint=False)
    ring = np.stack([np.cos(angles), np.zeros(64), np.sin(angles)], -1)
    head = np.concatenate([ring * 0.05 + (0.0, height, 0.0) for height in np.linspace(0.2, 0.3, 21)])
    body = np.concatenate([ring * radius + (0.0, height, 0.0) for radius, heights in
                           ((0.05, np.linspace(-0.3, 0.2, 101)), (0.09, np.linspace(0.2, 0.24, 9)))
                           for height in heights])
    middles = np.array([[0.09, 0.22, 0.0], [0.05, 0.25, 0.0], [0.05, -0.2, 0.0], [0.0, 0.28, 0.05],
                        [0.0, 0.28, -0.05]])
    hair, skin = np.array([[0.0, 0.281, 0.051]]), np.array([[0.0, 0.281, -0.051]])
    released, on_hair = person.neck_roles(head, body, np.eye(4), 0.2, 1.7, middles, hair, skin)
    return released[:3].tolist() + on_hair[3:].tolist()


def cloth_neck_released():
    """Four faces of still_rig's head part at the chest's height (strongest on the Chest) and a few hair faces over
    them: released and painted as the jacket, as the hair and as the skin, and one painted as the jacket never
    released; and a face outside the head part on the upper arm painted as the skin, released (a scarf over the
    shoulder): [their kinds]."""
    names = ["Hips", "Spine1", "Spine2", "Chest", "Neck2", "LeftArm", "LeftForeArm", "LeftHand", "LeftShin",
             "LeftFoot", "RightFoot", "RightArm", "RightForeArm", "RightHand", "RightShin"]
    bind = np.repeat(np.eye(4)[None], len(names), axis=0)
    bind[:, 1, 3] = [1.0, 1.1, 1.15, 1.3, 1.5, 1.4, 1.05, 0.8, 0.45, 0.06, 0.06, 1.4, 1.05, 0.8, 0.45]
    bind[names.index("LeftArm"):names.index("LeftHand") + 1, 0, 3] = 0.3
    colour = {"jacket": [45.0, 10.0, 25.0], "jeans": [30.0, 0.0, -25.0], "skin": [70.0, 15.0, 18.0],
              "hair": [12.0, 3.0, 3.0]}
    places = ([("LeftArm", [0.3, 1.25 + 0.01 * k, 0.0], "jacket", "") for k in range(4)]
              + [("LeftShin", [0.1, 0.3 + 0.01 * k, 0.0], "jeans", "") for k in range(4)]
              + [("LeftHand", [0.3, 0.62 + 0.005 * k, 0.0], "skin", "hand") for k in range(3)]
              + [("Neck2", [0.0, 1.6 + 0.01 * k, -0.05], "hair", "hair") for k in range(3)]
              + [("Chest", [0.05 * k, 1.45, -0.05], kind, "released") for k, kind in
                 enumerate(("jacket", "hair", "skin"))]
              + [("Chest", [0.15, 1.45, -0.05], "jacket", "head")]
              + [("LeftArm", [0.3, 1.32, 0.0], "skin", "outside")])
    corner = np.array([[0.0, 0.0, 0.0], [0.004, 0.0, 0.0], [0.0, 0.004, 0.0]])
    points = np.concatenate([np.asarray(middle) + corner for _, middle, _, _ in places])
    faces = np.arange(len(points)).reshape(-1, 3)
    weights = np.zeros((len(points), len(names)))
    for number, (joint, _, _, _) in enumerate(places):
        weights[3 * number:3 * number + 3, names.index(joint)] = 1.0
    role = np.array([role for _, _, _, role in places])
    person = {"names": names, "bind": bind, "points": points, "faces": faces, "weights": weights,
              "lab": np.array([colour[kind] for _, _, kind, _ in places]),
              "head": np.isin(role, ("hair", "released", "head")), "hand": role == "hand"}
    kinds = cloth.kinds_of(person, np.isin(role, ("released", "outside")), role == "hair")
    return [cloth.KINDS[kind] for kind in kinds[-5:]]


def old_hair_painted_over():
    """A jacket face and a neck's skin face, each with a face of the body's old hair beside it (released and kept the
    head), and a head face never released nearer the second old hair than the skin face: [the old hair's and the head
    face's kinds, which faces are painted over, the joint weighting the first old hair's own point]."""
    points = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0],        # jacket
                       [0.011, 0.011, 0.0], [0.02, 0.0, 0.0],                       # old hair on it (shares point 1)
                       [0.47, 0.0, 0.0], [0.48, 0.0, 0.0], [0.47, 0.01, 0.0],      # skin
                       [0.51, 0.011, 0.0], [0.52, 0.0, 0.0], [0.52, 0.01, 0.0],    # old hair beside it
                       [0.52, 0.02, 0.0], [0.53, 0.02, 0.0], [0.52, 0.03, 0.0]])   # head
    faces = np.array([[0, 1, 2], [1, 3, 4], [5, 6, 7], [8, 9, 10], [11, 12, 13]])
    joint = np.array([0, 0, 0, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2])
    head, jacket, skin = (cloth.KINDS.index(kind) for kind in ("head", "jacket", "skin"))
    person = {"points": points, "faces": faces, "weights": np.eye(3)[joint]}
    kinds, over, weights = cloth.painted_over(person, np.array([jacket, head, skin, head, head]),
                                              np.array([True, True, True, True, False]))
    return [cloth.KINDS[kind] for kind in kinds[[1, 3, 4]]], over.tolist(), int(weights[3].argmax())


def old_hair_repainted():
    """A garment's square (z 0, its texture places the picture's left half, whose red rises with u) and a face of old
    hair 1 cm over it (its own places in the dark right half) repainted (`painted.repainted`): [its texels' red the
    garment's at their nearest points (within 1e-6), that red not one flat paint (spread over 0.02), a triangle smaller
    than a texel given texels, a dark paint among sage ones not read as the garment's (`painted.kind_like`)]."""
    size = 32
    picture = np.zeros((size, size, 3))
    picture[..., 0] = ((np.arange(size) + 0.5) / size)[None, :]
    picture[..., 1:] = 0.5
    picture[:, size // 2:] = (0.1, 0.05, 0.05)
    square = np.array([[[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 1.0, 0.0]],
                       [[0.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 1.0, 0.0]]])
    square_places = square[..., :2] * np.array([0.5, 1.0])

    def nearest(points):
        located = np.clip(points, 0.0, 1.0) * np.array([1.0, 1.0, 0.0])
        return located, (located[:, 0] < located[:, 1]).astype(int)
    over = np.array([[[0.3, 0.4, 0.01], [0.6, 0.4, 0.01], [0.3, 0.6, 0.01]]])
    places = np.array([[[0.7, 0.5], [0.8, 0.5], [0.7, 0.6]]])
    painted_picture, count = painted.repainted(picture, places, over, square, square_places, nearest,
                                               lambda found, triangle: painted.bilinear(picture, found))
    rows, columns, _, weights = painted.texels(places, (size, size))
    wanted = 0.5 * np.clip(weights @ over[0], 0.0, 1.0)[:, 0]
    red = painted_picture[rows, columns, 0]
    tiny = painted.texels(np.array([[[0.5, 0.5], [0.5004, 0.5], [0.5, 0.5004]]]), (size, size))[0]
    sage = np.column_stack([np.linspace(0.4, 0.5, 20), np.full(20, 0.5), np.full(20, 0.45)])
    like = painted.kind_like(np.vstack([sage, [[0.1, 0.05, 0.05]]]))
    return [bool(count and np.abs(red - wanted).max() < 1e-6), bool(np.ptp(red) > 0.02), bool(len(tiny)),
            bool(like[:-1].all() and not like[-1])]


def hood_kept(open_front=False):
    """A body 1 high whose neck (4 cm radius) rises out of a high collar (a ring 10 to 12 cm out) above a cut at 0.80,
    the hood kept from 0.85 down (`head_swap.kept_region`; `open_front`, a hoodie's): which of the head's faces under
    the hood's depth it keeps (the throat in front, the chin's underside in front turned down, the collar's front at
    10 cm, the collar's side at 10 cm, the neck's side turned out, the neck's side turned in, a bearded chin's front
    8.5 cm out)."""
    angles = np.linspace(-np.pi, np.pi, 72, endpoint=False)
    heights = np.linspace(0.80, 0.82, 5)
    neck = [(0.04 * np.sin(angle), -0.04 * np.cos(angle), height) for angle in angles for height in heights]
    collar = [(radius * np.sin(angle), -radius * np.cos(angle), height) for angle in angles for height in heights
              for radius in (0.10, 0.12)]
    kept = head_swap.kept_region(0.80, 1.0, 1.0, (0.0, 0.0), 0.15, np.array(neck + collar), open_front)
    point = types.SimpleNamespace
    faces = [(point(x=0.0, y=-0.04, z=0.81), point(x=0.0, y=-1.0, z=0.0)),
             (point(x=0.0, y=-0.03, z=0.84), point(x=0.0, y=0.0, z=-1.0)),
             (point(x=0.05, y=-0.087, z=0.81), point(x=0.0, y=-1.0, z=0.0)),
             (point(x=-0.1, y=0.0, z=0.81), point(x=-1.0, y=0.0, z=0.0)),
             (point(x=-0.04, y=0.0, z=0.81), point(x=-1.0, y=0.0, z=0.0)),
             (point(x=-0.04, y=0.0, z=0.81), point(x=1.0, y=0.0, z=0.0)),
             (point(x=0.0, y=-0.085, z=0.83), point(x=0.0, y=-1.0, z=0.0))]
    return [bool(kept(centre, normal)) for centre, normal in faces]


def seam_order():
    """A head path that runs 3 cm and doubles back 1 cm, 6 mm further on, laid along a straight body path 2 mm in front
    of its first leg (`head_swap.laid_path`): (whether the points' nearest body points keep the head's order, whether
    the laid targets do, the targets' largest distance off the body path in mm)."""
    head_line = np.vstack([np.column_stack([np.linspace(0.0, 0.03, 31), np.zeros(31), np.zeros(31)]),
                           np.column_stack([np.linspace(0.029, 0.02, 10), np.full(10, -0.006), np.zeros(10)])])
    body_line = np.array([[0.0, -0.002, 0.0], [0.04, -0.002, 0.0]])
    lengths = head_swap.along(body_line)
    nearest, _ = head_swap.on_polyline(head_line, body_line, lengths)
    targets, laid = head_swap.laid_path(head_line, body_line, 0.003, 0.012)
    placed, off = head_swap.on_polyline(targets[laid], body_line, lengths)
    return [bool((np.diff(nearest) >= -1e-12).all()), bool((np.diff(placed) >= -1e-12).all()),
            round(float(off.max()) * 1000, 6)]


def seam_loop():
    """A neck's cut just under the jaw: the body's edge a closed loop 5 cm round (its ends 3 mm apart, opened at the
    back), the head's a loop 5.3 cm round run the other way and opened at the side (`head_swap.laid_path`, closing at
    1 cm): (the head's share laid, whether every target lies within 0.5 mm of the body's loop, whether they run once
    round)."""
    body_angles = np.linspace(0.0, 2.0 * np.pi - 0.06, 120)
    body_line = np.column_stack([0.05 * np.sin(body_angles), 0.05 * np.cos(body_angles), np.zeros(120)])
    head_angles = np.pi / 2.0 - np.linspace(0.0, 2.0 * np.pi, 140)
    head_line = np.column_stack([0.053 * np.sin(head_angles), 0.053 * np.cos(head_angles), np.zeros(140)])
    targets, laid = head_swap.laid_path(head_line, body_line, 0.003, 0.012, 0.01)
    radius = np.linalg.norm(targets[laid, :2], axis=1)
    turn = np.unwrap(np.arctan2(targets[laid, 0], targets[laid, 1]))
    return [round(float(laid.mean()), 2), bool(np.abs(radius - 0.05).max() < 0.0005),
            bool(abs(abs(turn[-1] - turn[0]) - 2.0 * np.pi) < 0.2)]


def seam_band():
    """A head's band, two walls 3 mm apart (the outer facing out, the inner in, joined at the sides) with a ragged
    edge (every other edge point 1.5 mm off), laid onto a body cut edge 2 to 5 mm in front of it
    (`head_swap.seam_shifts`, a body 1 high): (new folds, the outer edge's share laid at least 0.9, its laid points'
    largest distance off the body's edge under a micrometre)."""
    columns, rows, level, band = 61, 14, 0.0, head_swap.BAND
    across = np.linspace(-0.03, 0.03, columns)
    heights = np.linspace(level, level + band * 1.3, rows)
    walls = []
    for depth, facing in ((0.0, -1.0), (0.003, 1.0)):
        grid = np.zeros((rows, columns, 3))
        grid[..., 0] = across[None]
        grid[..., 1] = -0.010 + depth + 0.002 * np.sin(60 * across)[None]
        grid[0, 1::2, 1] += 0.0015
        grid[..., 2] = heights[:, None]
        walls.append((grid.reshape(-1, 3), facing))
    points = np.vstack([wall for wall, _ in walls])
    normals = np.vstack([np.tile([0.0, facing, 0.0], (rows * columns, 1)) for _, facing in walls])
    triangles = []
    for wall in range(2):
        start = wall * rows * columns
        for row in range(rows - 1):
            for column in range(columns - 1):
                corner = start + row * columns + column
                triangles += [[corner, corner + 1, corner + columns], [corner + 1, corner + columns + 1, corner + columns]]
    for side in (0, columns - 1):  # the walls joined at the sides
        for row in range(rows - 1):
            outer, inner = row * columns + side, rows * columns + row * columns + side
            triangles += [[outer, inner, outer + columns], [inner, inner + columns, outer + columns]]
    body_x = np.linspace(-0.035, 0.035, 71)
    body = np.column_stack([body_x, -0.0135 + 0.0015 * np.sin(60 * body_x + 0.5), np.zeros(71)])
    segments = (body[:-1], body[1:], np.tile([0.0, -1.0, 0.0], (70, 1)))
    moved, _, new = head_swap.seam_shifts(points, np.array(triangles), normals, level, band, (0.0, 0.02), segments,
                                          1.0, head_swap.SNAP_REACH)
    edge = np.arange(columns)
    shifted = np.linalg.norm(moved[edge] - points[edge], axis=1) > 1e-9
    _, off = head_swap.on_polyline(moved[edge][shifted], body, head_swap.along(body))
    return [new, bool(shifted.mean() >= 0.9), bool(off.max() < 1e-6)]


def chin_read():
    """A face's middle column over the cut: the throat 1 cm forward up to 2 cm, the chin and face 5 cm forward above,
    a shoulder 9 cm forward off the column (`head_swap.chin_over_cut`): (the chin's height, a column with no chin
    refused)."""
    heights = np.linspace(0.0, 0.07, 141)
    forward = np.where(heights < 0.02, 0.01, 0.05)
    shoulder = (np.full(20, 0.005), np.full(20, 0.09), np.full(20, 0.05))
    chin = head_swap.chin_over_cut(np.r_[heights, shoulder[0]], np.r_[forward, shoulder[1]],
                                   np.r_[np.zeros(141), shoulder[2]])
    try:
        head_swap.chin_over_cut(heights, np.full(141, 0.01), np.zeros(141))
    except ValueError:
        return [round(chin, 4), "refused"]
    return [round(chin, 4), "read"]


def chin_profile(chin_depth):
    """A face's middle column in Blender's frame (z up, the face toward -y), body 1 high with its crown at 1: the nose
    8 cm forward at 0.07 under the crown, the face 6 cm forward down to `chin_depth`, the throat 3 cm forward under it."""
    depths = np.linspace(0.0, 0.24, 481)
    forward = np.where(depths < chin_depth, np.where(np.abs(depths - 0.07) < 0.01, 0.08, 0.06), 0.03)
    return np.c_[np.zeros(len(depths)), -forward, 1.0 - depths]


def chin_cut():
    """The cut read off the swapped head (`head_swap.chin_under_crown`, `chin_whole`): [the chin's bottom under the
    crown, its front; a cut there kept, the hood's chin kept the head's, the hood's collar front the body's; a face 2 cm
    off the body's axis: its chin's front read on its own column through the nose, its chin under the hood kept the
    head's; a column with no chin refused; a cut that took the chin refused]."""
    points = chin_profile(0.142)
    chin = head_swap.chin_of(points, (0.0, 0.0), 1.0, 1.0)
    level = 1.0 - chin[0] - head_swap.CUT_UNDER_CHIN
    whole = head_swap.chin_whole(points[points[:, 2] > level], (0.0, 0.0), 1.0, 1.0, chin, level)
    kept = head_swap.kept_region(level, 1.0, 1.0, (0.0, 0.0), 0.125, np.zeros((0, 3)),
                                   chin=(1.0 - chin[0], chin[1]))
    point = types.SimpleNamespace
    held = [kept(point(x=0.0, y=-0.06, z=0.87), point(x=0.0, y=-1.0, z=0.0)),
            kept(point(x=0.05, y=-0.087, z=0.86), point(x=0.0, y=-1.0, z=0.0))]
    found = [round(chin[0], 4), round(chin[1], 3), round(whole[0], 4), *held]
    side = chin_profile(0.142)  # a face 2 cm off the axis, the chin's side 4.5 cm forward on the axis
    side[:, 1] = np.where(side[:, 2] > 1.0 - 0.142, -0.045, -0.015)
    off = np.r_[chin_profile(0.142) + [0.02, 0.0, 0.0], side]
    off_chin = head_swap.chin_of(off, (0.0, 0.0), 1.0, 1.0)
    reach = head_swap.face_reach(off, (0.0, 0.0), 1.0, 1.0, (0.125, off_chin[0]))
    off_kept = head_swap.kept_region(level, 1.0, 1.0, (0.0, 0.0), 0.125, np.zeros((0, 3)),
                                     chin=(1.0 - off_chin[0], reach))
    found += [round(off_chin[1], 3), off_kept(point(x=0.02, y=-0.06, z=0.87), point(x=0.0, y=-1.0, z=0.0))]
    for cut in (lambda: head_swap.chin_of(chin_profile(0.3), (0.0, 0.0), 1.0, 1.0),
                lambda: head_swap.chin_whole(points[points[:, 2] < 0.87], (0.0, 0.0), 1.0, 1.0, chin, level)):
        try:
            cut()
            found.append("read")
        except (ValueError, SystemExit):
            found.append("refused")
    return found


def jaw_corner_kept():
    """Under a hood from 0.125 down over a chin 6 cm forward (`head_swap.kept_region`, JAW_BAND): which faces 55 degrees
    off the front 5.5 cm out the head keeps (5 mm under the hood's depth, 1.5 cm under it, the body's 5 mm under it,
    the head's 7.5 cm out past the face's reach 5 mm under it)."""
    chin = head_swap.chin_of(chin_profile(0.142), (0.0, 0.0), 1.0, 1.0)
    level = 1.0 - chin[0] - head_swap.CUT_UNDER_CHIN
    kept = head_swap.kept_region(level, 1.0, 1.0, (0.0, 0.0), 0.125, np.zeros((0, 3)), chin=(1.0 - chin[0], chin[1]))
    way = np.array([np.sin(np.radians(55.0)), -np.cos(np.radians(55.0))])
    point = types.SimpleNamespace
    out = point(x=way[0], y=way[1], z=0.0)
    return [bool(kept(point(x=radius * way[0], y=radius * way[1], z=height), normal))
            for radius, height, normal in ((0.055, 0.870, out), (0.055, 0.860, out), (0.055, 0.870, None),
                                           (0.075, 0.870, out))]


def person_framed():
    """A body (a box with a nose) thinned to a third, moved by a known similarity (scale 1.7, a 6 degree turn, a shift) and given half a
    millimetre of noise, framed again from a start 5% off in scale and 3 cm off in place (`person.framed`): (scale
    within 0.5%, every point within 2 mm)."""
    rng = np.random.default_rng(5)
    nose = trimesh.creation.icosphere(2, 0.05)
    nose.apply_translation((0.06, 0.3, 0.1))
    shape = trimesh.util.concatenate([trimesh.creation.box((0.3, 1.0, 0.2)), nose])
    source = trimesh.sample.sample_surface(shape, 6000, seed=5)[0]
    rotation = turned(6.0, [0.0, 1.0, 0.0])
    target = 1.7 * source[::3] @ rotation.T + (0.02, 0.9, -0.01) + rng.normal(scale=5e-4, size=(2000, 3))
    scale, found, shift, _ = person.framed(source, target, (1.7 * 1.05, np.eye(3), np.array((0.05, 0.9, 0.0))))
    off = np.linalg.norm(scale * source @ found.T + shift - (1.7 * source @ rotation.T + (0.02, 0.9, -0.01)), axis=1)
    return [bool(abs(scale / 1.7 - 1.0) < 0.005), bool(off.max() < 0.002)]


def person_still_settings():
    """The whole person's render: (stills' samples, film's samples) as `person.render_step` hands them to Blender, and
    the `use_denoising` values `blender_person.main` sets, in order (the stills', then the film's)."""
    calls = []
    kept = person.blender
    person.blender = lambda script, arguments, log, card=False: calls.append(arguments)
    try:
        person.render_step({"closeup": "photo.png"}, pathlib.Path("out"))
    finally:
        person.blender = kept
    tree = ast.parse((pathlib.Path(person.__file__).parent / "blender_person.py").read_text())
    main = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "main")
    pairs = []
    for node in ast.walk(main):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Tuple) and isinstance(node.value, ast.Tuple):
            pairs += zip(node.targets[0].elts, node.value.elts)
        elif isinstance(node, ast.Assign):
            pairs.append((node.targets[0], node.value))
    denoised = [value.value for target, value in pairs
                if isinstance(target, ast.Attribute) and target.attr == "use_denoising"]
    return [int(calls[0][5]), int(calls[0][7]), denoised]


def tether_inside_read():
    """A box body's points round it: (outside points the planes push past 1 mm, inside points they leave past 1 mm
    in, inside points), each read off the box's NEIGHBOURS nearest points' planes."""
    box = trimesh.creation.box((0.2, 0.4, 0.1)).subdivide().subdivide().subdivide()
    points = np.random.default_rng(0).uniform([-0.15, -0.25, -0.08], [0.15, 0.25, 0.08], (3000, 3))
    truth = trimesh.proximity.signed_distance(box, points)
    corners = np.asarray(box.vertices)
    over, normals = cloth_tether.outside(points, corners, cloth_tether.vertex_normals(corners, np.asarray(box.faces)))
    pushed = points + np.maximum(0.0, 0.002 - over)[:, None] * normals
    after = trimesh.proximity.signed_distance(box, pushed)
    moved = np.linalg.norm(pushed - points, axis=1)
    return [int(((truth < -0.003) & (moved > 0.001)).sum()), int(((truth > 0.001) & (after > 0.001)).sum()),
            int((truth > 0.001).sum())]


def neck_toned():
    """The body's neck under the cut toned to the head's skin: [its pink paint (L 61, a 20, b 19, spread 4) moved onto
    the photo's skin (L 76, a 13, b 16, spread 10) lands within 0.5 of its median, its spread not widened; the move's
    share 2 cm over the cut (over the paint's band), half way up the band, at the cut, 11 cm and 14 cm under it, 18 cm
    under it; the hoodie man's neck, a white scarf, a black collar, the stairwell woman's neck read as skin; the
    head's stubble share 0.4 carried 5 cm and 18 cm down; the seam's colour whole on the head and none past its
    fade]."""
    rng = np.random.default_rng(3)
    paint = np.array([61.0, 20.0, 19.0]) + rng.normal(0.0, 4.0, (2000, 3))
    photo = np.array([76.0, 13.0, 16.0]) + rng.normal(0.0, 10.0, (2000, 3))
    move = head_swap.neck_move(paint, photo)
    moved = head_swap.lab_of(head_swap.moved_srgb(head_swap.srgb_of(paint), move))
    band = head_swap.PAINT_BAND
    seam = head_swap.seam_offsets(np.full((2, 3), 0.6), np.full((2, 3), 0.8),
                                  np.array([0.0, head_swap.SEAM_FADE_M]))
    return [bool(np.abs(np.median(moved, 0) - np.median(photo, 0)).max() < 0.5),
            bool(np.all(np.std(moved, 0) <= np.std(paint, 0) * 1.05)),
            head_swap.neck_share([0.02, band / 2, 0.0, -0.06, -0.08, -0.1]).round(2).tolist(),
            head_swap.skin_like(np.array([[60.8, 20.0, 19.2], [87.0, 3.0, 8.0], [10.0, 0.5, 0.5],
                                          [67.1, 13.5, 23.5]])).tolist(),
            head_swap.stubble_carried(np.zeros(2), np.array([-0.03, -0.1]), np.full(2, 0.4)).round(2).tolist(),
            [bool(np.all(seam[0] < -0.1)), bool(np.all(seam[1] == 0.0))]]


def plate_cast(origins, ways, reaches):
    """The first meeting of each ray with a plate z = 0.2 x over |x|, |y| < 0.1 wound face down."""
    normal = np.array([0.2, 0.0, -1.0]) / np.sqrt(1.04)
    rise = ways[:, 2] - 0.2 * ways[:, 0]
    along = -(origins[:, 2] - 0.2 * origins[:, 0]) / np.where(np.abs(rise) > 1e-12, rise, 1e-12)
    location = origins + ways * along[:, None]
    hit = (along >= 0.0) & (along <= reaches) & (np.abs(location[:, :2]) < 0.1).all(axis=1)
    return hit, location, np.tile(normal, (len(origins), 1))


def hair_over_plate():
    """[strands moved, every point over the plate at least CLEAR_M over it, every step 5 cm still, a strand slid off
    the plate's low edge, the strand beside the plate unchanged]."""
    heights = np.linspace(0.125, -0.125, 6)
    strands = np.array([[[x, 0.0, z] for z in heights] for x in (-0.05, -0.025, 0.0, 0.025, 0.05, 0.3)])
    grid = np.stack(np.meshgrid(np.linspace(-0.1, 0.1, 41), np.linspace(-0.1, 0.1, 41)), -1).reshape(-1, 2)
    points = np.c_[grid, 0.2 * grid[:, 0]]
    size = over_cloth.voxel_size(np.linalg.norm(np.diff(strands, axis=1), axis=2), [0.005])
    laid, moved = over_cloth.laid_over(strands, plate_cast, over_cloth.cloth_keys(points, np.zeros((0, 3), int), size),
                                       size)
    over = (np.abs(laid[..., :2]) < 0.1).all(axis=-1)
    height = (laid[..., 2] - 0.2 * laid[..., 0]) / np.sqrt(1.04)
    steps = np.linalg.norm(np.diff(laid, axis=1), axis=2)
    return [moved, bool(height[over].min() >= over_cloth.CLEAR_M - 1e-9), bool(np.allclose(steps, 0.05)),
            bool((laid[0, -1, 0] < -0.09) & (laid[0, -1, 2] < -0.05)), bool(np.array_equal(laid[-1], strands[-1]))]


def hair_off_skin():
    """Strands kept off the bare skin (`strands.off_skin`), the skin a plate at y = 0 over |x|, |z| < 0.05: [strands
    moved, every point of the strand hanging through it from its second on at least CLEAR_M over it, the strand rooted
    just under it unmoved (its root and first step are the scalp's), the strand beside it unmoved]."""
    plate = (np.array([[-0.05, 0.0, -0.05], [0.05, 0.0, -0.05], [0.05, 0.0, 0.05], [-0.05, 0.0, 0.05]]),
             np.array([[0, 1, 2], [0, 2, 3]]))
    heights = np.linspace(0.03, -0.03, 7)
    hanging = np.array([[0.0, height, 0.01 * number] for number, height in enumerate(heights)])
    under = np.array([[0.02, -0.001 + 0.01 * number, 0.0] for number in range(7)])
    beside = hanging + [0.2, 0.0, 0.0]
    strands_in = np.stack([hanging, under, beside])
    laid, moved = strands.off_skin(strands_in, plate)
    over = (np.abs(laid[0, 1:, [0, 2]]) < 0.05).all(axis=0)
    return [moved, bool(laid[0, 1:, 1][over].min() >= over_cloth.CLEAR_M - 1e-9),
            bool(np.array_equal(laid[1], under)), bool(np.array_equal(laid[2], beside))]


def nose_base_read():
    """The nose's base read on a face's middle column (`beard.nose_base`): a nose receding 17 mm over its first 13 mm
    under the tip (smoothly) then a flat lip, and the same nose 1.3 times as big, both sampled with a gap 2 mm under
    the tip where only the back of the head lies in the column (behind the head's middle; on the hoodie man's head
    read as the face's front it put the base 2 mm under his tip): [each base's depth under the tip (m)]."""
    found = []
    for size in (1.0, 1.3):
        under = np.linspace(0.0, 0.03, 301)
        under = under[(under < 0.0019) | (under > 0.0031)]
        rise = np.clip(under / (0.013 * size), 0.0, 1.0)
        front = np.c_[np.zeros(len(under)), -under, -0.017 * size * rise * rise * (3.0 - 2.0 * rise)]
        back = np.c_[np.zeros(5), -np.linspace(0.0021, 0.0029, 5), np.full(5, -0.2)]
        frame = {"nose": np.zeros(3), "middle_x": 0.0, "centre": np.array([0.0, 0.0, -0.1])}
        found.append(round(-float(beard.nose_base(np.vstack([front, back]), frame)), 3))
    return found


def beard_off_nose():
    """A beard kept off the nose (`beard.off_nose`, `over_cloth.ended_before`), the nose's places round the origin: [which
    strands are kept (one rooted 1 mm under the nose, one growing up to it from 10 mm under, one growing down from 5
    mm under), the one growing up ending NOSTRIL_CLEAR_M under the nose with its points spread evenly, the one growing
    down unchanged]."""
    grid = np.stack(np.meshgrid(*[np.linspace(-0.002, 0.002, 5)] * 2), -1).reshape(-1, 2)
    nose = np.c_[grid[:, 0], np.zeros(len(grid)), grid[:, 1]]
    rooted = np.array([[0.0, -0.001 - 0.001 * number, 0.0] for number in range(8)])
    rising = np.array([[0.0, -0.010 + 0.0015 * number, 0.0] for number in range(8)])
    falling = np.array([[0.0, -0.005 - 0.001 * number, 0.0] for number in range(8)])
    kept_strands, kept = beard.off_nose(np.stack([rooted, rising, falling]), nose)
    steps = np.linalg.norm(np.diff(kept_strands[1], axis=0), axis=1)
    return [kept.tolist(), bool(kept_strands[1, -1, 1] <= -over_cloth.NOSTRIL_CLEAR_M + 1e-9) and bool(np.allclose(
        steps, steps[0])), bool(np.array_equal(kept_strands[2], falling))]


def beard_before_ears():
    """Where a beard may be (`beard.beard_room`), a head whose middle is at z = 0: [a cheek's triangle 3 cm in front
    of the middle, an earlobe's 1 cm in front of it]."""
    frame = {"nose": np.array([0.0, 0.0, 0.1]), "eyes_middle": np.array([0.0, 0.035, 0.08]),
             "centre": np.array([0.0, 0.035, 0.0])}
    corners = np.array([[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, 0.001, 0.0]])
    points = np.vstack([corners + [0.07, -0.03, 0.03], corners + [0.07, -0.03, 0.01]])
    return beard.beard_room(points, np.array([[0, 1, 2], [3, 4, 5]]), frame).tolist()


def beard_under_jaw():
    """The beard under a jaw (`beard.neckline_depth`, `jaw_front`, `under_jaw`): [the photo's read reaching 10 mm under
    its jaw line (mm), the jaw front carried down to where the head recedes 2 cm (rows 50 to 59) and no further (40 to
    49), which triangles are a beard's: the underside 5 mm behind the jaw's front, 15 mm behind it, the neck's front
    5 mm under the jaw]."""
    rows = 100
    front, whole = np.zeros((rows, 6)), np.zeros((rows, 6))
    front[60:] = 1.0
    whole[40:] = 1.0
    depth = np.full((rows, 6), 0.1)
    depth[:50] = 0.08
    grid = {"seen": np.ones((rows, 6), bool), "depth": depth}
    carried = beard.jaw_front(grid, front, whole)
    corners = np.array([[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, 0.0, -0.001]])
    points = np.vstack([corners + [0.0, -0.06, 0.1], corners + [0.0, -0.06, 0.095], corners + [0.0, -0.06, 0.085],
                        np.array([[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, -0.001, 0.0003]]) + [0.0, -0.065, 0.098]])
    faces = np.arange(12).reshape(4, 3)
    frame = {"centre": np.zeros(3)}
    jaw_edge = np.array([True, False, False, False])
    under = beard.under_jaw(points, faces, frame, jaw_edge, np.full(4, 0.01), np.full(4, np.inf))
    return [round(float(beard.neckline_depth(front, whole)[0]) * 1000.0, 1),
            bool(carried[50:60].all()), bool(not carried[40:50].any()), under[1:].tolist()]


def beard_off_lips():
    """The photo's beard round a mouth (a ring of rows 40 to 69 with the lips' hole, rows 50 to 59, in columns 2 to
    3): [the jaw line's height in each column (`beard.jaw_line`, mm), which triangles are the jaw's underside (all
    facing down, within the neckline's reach of the front beard): a lip's face 20 mm over the jaw line, one 5.5 mm
    under it, one 1.5 mm over it]
    (#223 face, 2026-12-16: half the hoodie man's lumpy lips face down, were read as the underside and settled into
    the beard, his strands rooted over his mouth. Break, applied once, seen red, reverted: `under_jaw` ignoring the
    line, the lip's face kept)."""
    carried = np.zeros((100, 6))
    carried[40:70] = 1.0
    carried[50:60, 2:4] = 0.0
    carried[:, 5] = 0.0
    grid = {"ys": (np.arange(100) + 0.5) * 0.001 - 0.08, "xs": np.arange(6) * 0.001}
    line = beard.jaw_line(grid, carried)
    corners = np.array([[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, 0.0, -0.001]])
    heights = np.array([-0.0195, -0.045, -0.038])
    points = np.vstack([corners + [0.002, height, 0.1] for height in heights] + [corners + [0.002, -0.0395, 0.103]])
    faces = np.arange(12).reshape(4, 3)
    under = beard.under_jaw(points, faces, {"centre": np.zeros(3)}, np.array([False, False, False, True]),
                            np.full(4, 0.05), np.full(4, line[2]))
    return [np.round(np.where(np.isfinite(line), line, 0.0) * 1000.0, 1).tolist(), under[:3].tolist()]


def beard_rooted_along():
    """Beard strands moved onto the skin along their roots' ways (`over_cloth.rooted_along`), the skin a plate at z = 0
    with a flap (an ear) standing on it at x = 0.02: [which are kept (a root 9 mm over the plate and 8 mm beside the
    flap, one past the plate's edge, one 4 mm under the plate, one whose way meets the plate at 64 degrees off its
    normal), the first landing on the plate under it (not the flap, its closest place), the buried one on the plate,
    the first's strand moved whole]."""
    plate = np.array([[-0.05, -0.05, 0.0], [0.05, -0.05, 0.0], [0.05, 0.05, 0.0], [-0.05, 0.05, 0.0]])
    flap = np.array([[0.02, -0.05, 0.0], [0.02, 0.05, 0.0], [0.02, 0.05, 0.03], [0.02, -0.05, 0.03]])
    cast = strands.skin_caster(np.vstack([plate, flap]), np.array([[0, 1, 2], [0, 2, 3], [4, 5, 6], [4, 6, 7]]))
    roots = np.array([[0.012, 0.0, 0.009], [0.08, 0.0, 0.005], [-0.01, 0.0, -0.004], [-0.02, 0.0, 0.005]])
    ways = np.array([[0.0, 0.0, 1.0], [0.0, 0.0, 1.0], [0.0, 0.0, 1.0], [0.0, 0.9, 0.436]])
    ways = ways / np.linalg.norm(ways, axis=1, keepdims=True)
    strands_in = roots[:, None] + np.linspace(0.0, 0.006, 8)[None, :, None] * np.array([0.0, -1.0, 0.0])
    moved, kept = over_cloth.rooted_along(strands_in, ways, cast)
    return [kept.tolist(), bool(np.allclose(moved[0, 0], [0.012, 0.0, 0.0], atol=1e-6)),
            bool(abs(moved[2, 0, 2]) < 1e-6), bool(np.allclose(moved[0] - moved[0, 0], strands_in[0] - roots[0]))]


def refine_toy_model(planes):
    """An own_refine.Model of squares (each (x from, x to, z, label number)) facing +z, y from -0.1 to 0.1, the
    skeleton a bone down the y axis behind them."""
    points, faces, labels = [], [], []
    for x_from, x_to, depth, label in planes:
        base = len(points)
        points += [[x_from, -0.1, depth], [x_to, -0.1, depth], [x_to, 0.1, depth], [x_from, 0.1, depth]]
        faces += [[base, base + 1, base + 2], [base, base + 2, base + 3]]
        labels += [label, label]
    names = np.array(["tee", "puffer body", "head and neck"])
    return own_refine.Model(np.array(points, float), np.array(faces), np.array(labels), names,
                            np.array([[0.0, -1.0, -0.2]]), np.array([[0.0, 1.0, -0.2]]), count=4000)


def refine_pulls_past_bounds():
    """[the label the body point is paired with, its weight, how many pair with the puffer]: a body point 4 cm behind
    a tee strip (label 1, 5 cm out) whose nearest model point is a puffer's front (label 2, 3 cm out, 2 cm across)."""
    model = refine_toy_model([(-0.05, 0.05, 0.05, 1), (0.06, 0.2, 0.03, 2)])
    body_ids, model_ids, weight = own_refine.pulls(model, np.array([[0.045, 0.0, 0.01]]), np.array([[0.0, 0.0, 1.0]]),
                                                   np.array([True]))
    label = ["none", "tee", "puffer body", "head and neck"][int(model.label[model_ids[0]])] if len(model_ids) else ""
    return [label, round(float(weight[0]), 2) if len(weight) else 0.0, int((model.label[model_ids] == 2).sum())]


def refine_bound_faces():
    """[a body point 2 cm outside a puffer, facing as it, is bounded; the same point facing across is not]."""
    model = refine_toy_model([(-0.2, 0.2, 0.03, 2)])
    point = np.array([[0.0, 0.0, 0.05]])
    return [len(own_refine.bounding(model, point, np.array([[0.0, 0.0, 1.0]]), np.array([True]))[0]) == 1,
            len(own_refine.bounding(model, point, np.array([[1.0, 0.0, 0.0]]), np.array([True]))[0]) == 1]


def refine_normals():
    """[every normal of a square wound toward the bone turned away from it, the rough normals' neighbours' means within
    10 degrees of the surface's (median), the rough ones themselves not]."""
    starts, ends = np.array([[0.0, -1.0, -0.2]]), np.array([[0.0, 1.0, -0.2]])
    points = np.random.default_rng(0).uniform(-0.1, 0.1, (2000, 3)) * [1.0, 1.0, 0.0]
    turned = own_refine.outward(points, np.tile([0.0, 0.0, -1.0], (len(points), 1)), starts, ends)
    rough = np.tile([0.0, 0.0, 1.0], (len(points), 1)) + np.random.default_rng(1).normal(0.0, 0.8, (len(points), 3))
    rough[:, 2] = np.abs(rough[:, 2])
    rough /= np.linalg.norm(rough, axis=1, keepdims=True)
    smooth = own_refine.smoothed(cKDTree(points), rough)
    within = lambda normals: bool(np.median(np.degrees(np.arccos(np.clip(normals[:, 2], -1, 1)))) < 10)
    return [bool((turned[:, 2] > 0).all()), within(smooth), within(rough)]


def refine_face():
    """[the heights (m) of the nose's tip, the forehead's and the mouth's profile points]: a face's skin, its nose 2 cm
    out at 1.55 m, over its neck."""
    xs, ys = np.meshgrid(np.linspace(-0.06, 0.06, 61), np.linspace(1.40, 1.70, 151))
    depth = 0.02 * np.exp(-((ys - 1.55) ** 2 + xs ** 2) / 0.0002)
    grid = np.c_[xs.ravel(), ys.ravel(), depth.ravel()]
    rows, columns = xs.shape
    corner = (np.arange(rows - 1)[:, None] * columns + np.arange(columns - 1)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + columns + 1], np.c_[corner, corner + columns + 1, corner + columns]]
    model = own_refine.Model(grid, faces, np.full(len(faces), 3), np.array(["tee", "puffer body", "head and neck"]),
                             np.array([[0.0, 1.0, -0.1]]), np.array([[0.0, 1.8, -0.1]]), count=60000)
    return [round(float(model.points[number, 1]), 2) for number in model.face]


def refine_read_holds():
    """[each body point's hold on the read's place, the anchor term (1e-4 m2) with every point 1 cm off]: five points,
    the first pulled by a face's skin, the second by a tee, the third by the skin pulling back and by a tee, the fourth
    by the skin pulling back, the fifth pulled by nothing (under a puffer, wide jeans or hair)."""
    pairs = {"pull": (np.array([0, 1, 2]), np.array([10, 11, 12]), np.array([1.0, 0.3, 0.3])),
             "back": (np.array([2, 3]), np.array([13, 14]), np.array([1.0, 1.0]))}
    weights = own_refine.anchor_weights(5, pairs)
    offsets0 = np.zeros((5, 3))
    return [np.round(weights, 2).tolist(),
            round(float(own_refine.anchored(offsets0 + [0.0, 0.01, 0.0], offsets0, weights)) * 1e4, 3)]


def refine_joints_named():
    """[a finger and a toe are not bounded; the thigh (it pulls nothing), the arm and the chest are]."""
    strongest = np.array(["LeftHandIndex1", "RightToeBase", "LeftLeg", "LeftArm", "Chest"])
    return own_refine.of_joints(strongest, own_refine.UNBOUNDED).tolist()


def refine_keypoint_rides():
    """[a keypoint carried by a joint turned 90 degrees about z, then turned instead 90 about y and moved, lands where
    that turn takes it, the joint it rides]: two joints, the keypoint nearer the second."""
    world = np.tile(np.eye(4), (2, 1, 1))
    world[1, :3, :3] = [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
    world[1, :3, 3] = [0.0, 0.5, 0.0]
    keypoint = np.array([[0.1, 0.5, 0.0]])
    joints, local = own_refine.keypoint_attached(keypoint, world, [0, 1])
    world[1, :3, :3] = [[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]]
    world[1, :3, 3] = [0.2, 0.5, 0.0]
    moved = world[joints[0], :3, :3] @ local[0] + world[joints[0], :3, 3]
    return [bool(np.allclose(moved, [0.2, 0.4, 0.0])), int(joints[0])]


def model_placed_by_matrix():
    """whether `body.model_placed` stands the model's raw points where own.npz's matrix (a scale, a turn and a shift)
    takes them."""
    import tempfile
    matrix = np.eye(4)
    matrix[:3, :3] = 1.1 * np.array([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]])
    matrix[:3, 3] = [0.1, 0.02, -0.3]
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "model.glb"
        trimesh.creation.box(extents=(0.1, 0.2, 0.3)).export(path)
        raw = trimesh.load(path, force="mesh", process=False)
        placed = body.model_placed(path, {"model_matrix": matrix})
    return bool(np.allclose(placed.vertices, np.asarray(raw.vertices) @ matrix[:3, :3].T + matrix[:3, 3]))


def soma_head_refined():
    """[the refined ball closed, its area kept, its top faces four times as many, the weights and places carried]."""
    ball = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    points, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    places = np.zeros((len(faces), 3, 2))
    marked = points[faces][:, :, 1].min(1) > 0.05
    refined, refined_faces, refined_places, parents = body.refined(points, faces, places + 0.5, marked)
    whole = trimesh.Trimesh(refined, refined_faces, process=False)
    weights = parents @ np.c_[points[:, 1] > 0, points[:, 1] <= 0].astype(float)
    return [bool(whole.is_watertight), bool(abs(whole.area - ball.area) < 1e-9),
            bool((refined[refined_faces].mean(1)[:, 1] > 0.05).sum() >= 4 * marked.sum()),
            bool(np.allclose(weights.sum(1), 1.0) and np.allclose(refined_places, 0.5))]


def closest_on_faces():
    """the closest places on a ball's triangles, for points all round them, as trimesh finds them (within 1e-9)."""
    ball = trimesh.creation.icosphere(subdivisions=1, radius=1.0)
    rng = np.random.default_rng(3)
    queries = rng.normal(size=(400, 3)) * 0.8
    triangles = rng.integers(0, len(ball.faces), 400)
    corners = ball.vertices[ball.faces[triangles]]
    places, shares = body.closest_on_triangles(queries, corners[:, 0], corners[:, 1], corners[:, 2])
    wanted = np.array([trimesh.triangles.closest_point(corners[[number]], queries[[number]])[0]
                       for number in range(len(queries))])
    return bool(np.allclose(places, wanted, atol=1e-9) and np.allclose(shares.sum(1), 1.0))


def margin_matched():
    """[each circle point met at its own turn on a wider, shifted ring: its four ends (right, top, left, bottom) on
    the ring's], and how far apart the matched points' turns are at most (degrees)."""
    turns = np.linspace(0, 2 * np.pi, 36, endpoint=False)
    circle = np.c_[np.cos(turns), np.sin(turns)] * 0.004
    ring_turns = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    ring_flat = np.c_[np.cos(ring_turns) * 0.012 + 0.003, np.sin(ring_turns) * 0.005 - 0.001]
    ring = np.c_[ring_flat, np.zeros(400)]
    met = body.margin_targets(circle, ring, ring_flat)[:, :2]
    met_turns = np.arctan2((met[:, 1] + 0.001) / 0.005, (met[:, 0] - 0.003) / 0.012)
    apart = np.degrees(np.abs((met_turns - turns + np.pi) % (2 * np.pi) - np.pi)).max()
    ends = [bool(np.allclose(met[index], ring_flat[index * 100 // 9])) for index in (0, 9, 18, 27)]
    return ends + [bool(apart < 1.0)]


def socket_behind_ball():
    """[the eye bag's inner points in front of and behind the ball's middle both laid inside it, a rim point kept, the
    mouth bag's inner point drawn behind its rim]."""
    points = np.array([[0.0, 0.0, 0.02], [0.0, 0.0, -0.02], [0.0, 0.015, 0.012]])
    interior = np.array([True, True, False])
    moved = body.bags_in_balls(points, interior, [(np.zeros(3), 0.012, np.array([0.0, 0.0, 1.0]))])
    on_ball = np.linalg.norm(moved[:2], axis=1)
    mouth = np.array([[-0.02, 0.0, 0.0], [0.02, 0.0, 0.0], [0.0, 0.004, 0.0], [0.0, 0.0, -0.03]])
    drawn = body.mouth_drawn_in(mouth, np.array([False, False, False, True]), np.array([0, 1, 2]),
                                np.array([0.0, 0.0, 1.0]))
    return [bool(np.allclose(on_ball, 0.012 * body.EYE_INSIDE)), bool(np.allclose(moved[2], points[2])),
            bool(-0.03 < drawn[3, 2] - mouth[:3, 2].mean() < 0.0 and np.allclose(drawn[:3], mouth[:3]))]


def flat_grid(count=21, step=0.005):
    """A flat square grid in x and y, its faces wound toward +z."""
    xs, ys = np.meshgrid(np.arange(count) * step, np.arange(count) * step)
    points = np.c_[xs.ravel(), ys.ravel(), np.zeros(count * count)]
    faces = []
    for row in range(count - 1):
        for column in range(count - 1):
            a = row * count + column
            faces += [[a, a + 1, a + count], [a + 1, a + count + 1, a + count]]
    return points, np.array(faces)


def neck_paint_faded():
    """[a point under the band (none), one in the band's middle far from hair (its share), one over the band far from
    hair (whole), one on the head's hair on bare skin (none), one 1.5 cm inside the hair's edge (half)]: the head's
    paint is SOMA's head share (`neck.share`), never kept on hair over bare skin, eased in from there."""
    points, faces = flat_grid(count=41, step=0.005)
    points = points - [0.1, 0.1, 0.0]
    share = np.clip((points[:, 1] + 0.05) / 0.05, 0.0, 1.0)

    class Paint:
        @staticmethod
        def hair_at(queries, normals):
            return np.where(np.hypot(queries[:, 0], queries[:, 1] - 0.07) < 0.012, 1.0, 0.0)
    alpha = body.head_kept(points, faces, share, Paint, (1.0, np.eye(3), np.zeros(3)), np.ones(len(points), bool))

    def at(x, y):
        return round(float(alpha[np.argmin(np.hypot(points[:, 0] - x, points[:, 1] - y))]), 2)
    return [at(0.0, -0.07), at(0.08, -0.025), at(-0.08, 0.02), at(0.0, 0.07), at(0.0, 0.04)]


def neck_read_off_photo():
    """the photo's neck colour read under the eyes by the pupils' distance (a neck patch unlike the face and the
    backdrop round it)."""
    import json
    import tempfile
    from PIL import Image
    photo = np.full((400, 400, 3), 200, np.uint8)
    photo[100:200, 120:280] = (180, 140, 120)  # face
    photo[210:245, 170:230] = (150, 110, 90)  # neck: 2.4 to 2.9 pupils' distances under the eyes (rows 216 to 236)
    folder = pathlib.Path(tempfile.mkdtemp())
    Image.fromarray(photo).save(folder / "photo.png")
    marks = {"eyes": [{"upper": [[165.0, 120.0]], "lower": [[165.0, 120.0]]},
                      {"upper": [[205.0, 120.0]], "lower": [[205.0, 120.0]]}]}
    (folder / "marks.json").write_text(json.dumps(marks))
    return bool(np.allclose(body.photo_neck(folder / "photo.png", folder / "marks.json") * 255, (150, 110, 90), atol=2))


def texels_found():
    """[a square of two triangles over a quarter of a 16 texel picture: its 64 texels found, each once, each share
    summing to 1 and inside its face]."""
    places = np.array([[[0.25, 0.25], [0.75, 0.25], [0.75, 0.75]], [[0.25, 0.25], [0.75, 0.75], [0.25, 0.75]]])
    texels, faces, shares = body.texels_on(places, 16)
    centres = np.c_[(texels[:, 1] + 0.5) / 16, 1.0 - (texels[:, 0] + 0.5) / 16]
    again = np.einsum("pc,pck->pk", shares, places[faces])
    return [len(texels) == 64, len({tuple(texel) for texel in texels}) == 64, bool(np.allclose(shares.sum(1), 1.0)),
            bool(np.allclose(again, centres))]


def head_pitch_laid():
    """[a face laid 10 degrees up, 10 down and 2 up, as laid at 4.25 down (degrees); whether its way across and middle
    stay]."""
    points = np.random.default_rng(4).normal(size=(50, 3))
    found, kept = [], True
    for degrees in (10.0, -10.0, 2.0):
        rotation = (trimesh.transformations.rotation_matrix(np.radians(degrees), [-1.0, 0.0, 0.0])
                    @ trimesh.transformations.rotation_matrix(np.radians(30.0), [0.0, 1.0, 0.0]))[:3, :3]
        scale, laid, shift, _ = body.pitch_laid(points, (1.0, rotation, np.zeros(3), 0.0), -4.25)
        front = laid @ np.array([0.0, 0.0, 1.0])
        found.append(round(float(np.degrees(np.arcsin(front[1]))), 2))
        kept &= abs(np.degrees(np.arctan2(front[0], front[2])) - 30.0) < 1.0
        kept &= bool(np.allclose(head_swap.moved(points, scale, laid, shift).mean(0), (points @ rotation.T).mean(0)))
    return [found, bool(kept)]


def head_laid_level():
    """[the face's pitch (degrees) as `body.head_laid` lays a head the trimmed ICP found 6.4 degrees up, turned 30
    round]: laid level at the rest, where the standing frame stands (`body.clips_on_rest`)."""
    from types import SimpleNamespace
    from unittest import mock
    rotation = (trimesh.transformations.rotation_matrix(np.radians(6.4), [-1.0, 0.0, 0.0])
                @ trimesh.transformations.rotation_matrix(np.radians(30.0), [0.0, 1.0, 0.0]))[:3, :3]
    points = np.random.default_rng(5).normal(size=(80, 3)) * 0.1
    reference = SimpleNamespace(points=points + [0.0, 1.6, 0.0], kind=np.full(len(points), "skin"))
    with mock.patch.object(body, "head_placed", return_value=(1.0, rotation, np.zeros(3), 0.0)), \
            mock.patch.object(head_swap, "chin_under_crown", return_value=(0.12, 0.05)):
        _, laid, _, _ = body.head_laid(points, reference, 1.7)[0]
    return round(float(np.degrees(np.arcsin((laid @ [0.0, 0.0, 1.0])[1]))), 2)


def body_clips_on_rest():
    """[the Spine's keys' pitch (degrees, + forward) in the standing clip's first frame and through the walk, its bind 0
    in the world, its node's rest 30 round, the clip's Hips 3 forward as it stands (so the Spine's key is -3 and it
    stands at its bind's 0 in the world); the Hips' walk keys kept]: `body.clips_on_rest` on a toy two-clip document,
    the standing clip stooped 10 degrees, the walk 10, 15 and 5, one accessor shared by both clips' Hips."""
    from scipy.spatial.transform import Rotation
    names, parents = ["Hips", "Spine"], np.array([-1, 0])
    pitch = lambda degrees: Rotation.from_euler("x", degrees, degrees=True).as_quat()
    arrays = [np.array([pitch(10.0)]), np.array([pitch(10.0), pitch(15.0), pitch(5.0)]),
              np.array([pitch(3.0), pitch(-3.0), pitch(1.0)])]
    blob = b"".join(array.astype("<f4").tobytes() for array in arrays)
    offsets = np.cumsum([0] + [len(array) * 16 for array in arrays])
    document = {"skins": [{"joints": [0, 1]}],
                "nodes": [{"name": "Hips"}, {"name": "Spine", "rotation": Rotation.from_euler("y", 30, degrees=True)
                                             .as_quat().tolist()}],
                "bufferViews": [{"byteOffset": int(offset)} for offset in offsets[:3]],
                "accessors": [{"bufferView": number, "componentType": 5126, "type": "VEC4", "count": len(array)}
                              for number, array in enumerate(arrays)],
                "animations": [{"name": "standing", "samplers": [{"output": 0}, {"output": 2}],
                                "channels": [{"sampler": 0, "target": {"node": 1, "path": "rotation"}},
                                             {"sampler": 1, "target": {"node": 0, "path": "rotation"}}]},
                               {"name": "walking", "samplers": [{"output": 1}, {"output": 2}],
                                "channels": [{"sampler": 0, "target": {"node": 1, "path": "rotation"}},
                                             {"sampler": 1, "target": {"node": 0, "path": "rotation"}}]}]}
    bind = np.tile(np.eye(4), (2, 1, 1))
    laid = body.clips_on_rest(document, blob, names, parents, bind, joints=("Spine",))
    read = lambda index: body.still_rig.skel_usd.accessor(document, laid, index)
    degrees = lambda keys: [round(float(np.degrees(Rotation.from_quat(key).as_rotvec()[0])), 2) for key in keys]
    return [degrees(read(0)), degrees(read(1)), bool(np.allclose(read(2), arrays[2]))]


def walk_gaze_levelled():
    """[the walk's Head pitch in the world (degrees, + = the face up) at each key, its Neck's keys kept, the bench's
    Head keys kept]: `body.gaze_levelled` on a toy Hips, Neck and Head whose standing clip stands at the rest, whose
    walk turns the Neck 5 degrees down and the Head 5, 15 and 25 more (the face 10, 20 and 30 down: its mean 20 taken
    out, its bob kept) and whose bench holds the Head 15 down (a clip with work in front keeps its own look)."""
    from scipy.spatial.transform import Rotation
    names, parents = ["Hips", "Neck", "Head"], np.array([-1, 0, 1])
    down = lambda *degrees: np.array([Rotation.from_euler("x", each, degrees=True).as_quat() for each in degrees])
    arrays = [down(0.0, 0.0), down(5.0, 5.0, 5.0), down(5.0, 15.0, 25.0), down(15.0, 15.0)]
    blob = b"".join(array.astype("<f4").tobytes() for array in arrays)
    offsets = np.cumsum([0] + [len(array) * 16 for array in arrays])
    clip = lambda name, neck, head: {"name": name, "samplers": [{"output": neck}, {"output": head}],
                                     "channels": [{"sampler": 0, "target": {"node": 1, "path": "rotation"}},
                                                  {"sampler": 1, "target": {"node": 2, "path": "rotation"}}]}
    document = {"skins": [{"joints": [0, 1, 2]}],
                "nodes": [{"name": "Hips"}, {"name": "Neck", "translation": [0.0, 0.5, 0.0]},
                          {"name": "Head", "translation": [0.0, 0.1, 0.0]}],
                "bufferViews": [{"byteOffset": int(offset)} for offset in offsets[:4]],
                "accessors": [{"bufferView": number, "componentType": 5126, "type": "VEC4", "count": len(array)}
                              for number, array in enumerate(arrays)],
                "animations": [clip("standing", 0, 0), clip("walking", 1, 2), clip("bench", 0, 3)]}
    laid = body.gaze_levelled(document, blob, names, parents)
    walk = body.still_rig.clip_worlds(document, laid, document["animations"][1], names, parents)
    pitches = [round(float(-np.degrees(Rotation.from_matrix(world[2, :3, :3]).as_rotvec()[0])), 2) for world in walk]
    read = lambda index: body.still_rig.skel_usd.accessor(document, laid, index)
    return [pitches, bool(np.allclose(read(1), arrays[1])), bool(np.allclose(read(3), arrays[3]))]


def face_marks_placed():
    """[each SOMA lid rim point on the head's lid margin at its own turn round the eye (largest miss of the turn,
    degrees, under 12), both lips' rim points at one place across pinned to one seam point, the nose's tip and the
    menton the head's, the right eye's rim on the right eye's margin]: `head_fit.face_marks` on a face of two
    eyes and a mouth in the plane."""
    turns = np.linspace(0.0, 2 * np.pi, 24, endpoint=False)
    points = []
    eye_rims = []
    margins = []
    balls = []
    for centre_x in (-0.032, 0.032):
        centre = np.array([centre_x, 0.0, 0.0])
        eye_rims.append(np.arange(len(points), len(points) + 24))
        points += list(centre + np.c_[0.012 * np.cos(turns), 0.005 * np.sin(turns), np.zeros(24)])
        margins.append(centre + np.c_[0.015 * np.cos(np.linspace(0, 2 * np.pi, 360, endpoint=False)),
                                      0.006 * np.sin(np.linspace(0, 2 * np.pi, 360, endpoint=False)) + 0.001,
                                      np.full(360, 0.002)])
        balls.append((centre, 0.012, np.array([0.0, 0.0, 1.0])))
    mouth = np.array([[-0.02, -0.06, 0.0], [0.0, -0.058, 0.0], [0.02, -0.06, 0.0], [0.0, -0.062, 0.0]])
    mouth_rim = np.arange(len(points), len(points) + 4)
    points = np.array(points + list(mouth) + [[0.0, -0.03, 0.02], [0.0, -0.1, 0.0]])
    seam = np.c_[np.linspace(0.022, -0.022, 23), np.full(23, -0.061), np.zeros(23)]
    face = {"margins": margins[::-1], "seam": seam, "nose": np.array([0.0, -0.031, 0.022]),
            "menton": np.array([0.0, -0.102, 0.0])}
    ids, places = head_fit.face_marks(points, eye_rims, mouth_rim, len(points) - 2, len(points) - 1, face, balls,
                                      np.eye(3))
    misses = []
    for rim, ball in zip(eye_rims, balls):
        at = np.isin(ids, rim)
        flat = places[at] - ball[0]
        found = np.arctan2((flat[:, 1] - 0.001) / 0.006, flat[:, 0] / 0.015)
        misses.append(np.degrees(np.abs((found - turns + np.pi) % (2 * np.pi) - np.pi)).max())
    lips = places[np.isin(ids, mouth_rim)]
    right = places[np.isin(ids, eye_rims[0])]
    return [bool(max(misses) < 12.0), bool(np.allclose(lips[1], lips[3]) and np.allclose(lips[1][1], -0.061)),
            bool(np.allclose(places[-2], face["nose"]) and np.allclose(places[-1], face["menton"])),
            bool((right[:, 0] < 0).all())]


def hairline_evened():
    """[the hair share of a row of points across a hairline (hair from x 0 up) with one skin notch in the hair and
    one hair stray in the skin, as drawn; the notch's and the stray's colour (red share)]."""
    xs, ys = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(-0.2, 0.2, 5))
    points = np.c_[xs.ravel(), ys.ravel(), np.zeros(xs.size)]
    rows, columns = xs.shape
    number = np.arange(xs.size).reshape(rows, columns)
    faces = np.vstack([np.c_[number[:-1, :-1].ravel(), number[1:, :-1].ravel(), number[:-1, 1:].ravel()],
                       np.c_[number[1:, :-1].ravel(), number[1:, 1:].ravel(), number[:-1, 1:].ravel()]])
    hair = (points[:, 0] >= 0).astype(float)
    notch, stray = number[2, 15], number[2, 5]
    hair[notch], hair[stray] = 0.0, 1.0
    colour = np.where(hair[:, None] > 0.5, [1.0, 0.0, 0.0], [0.0, 0.0, 1.0])
    middle = number[2]
    corners, shares = np.repeat(middle[:, None], 3, 1), np.tile([1.0, 0.0, 0.0], (len(middle), 1))
    drawn, drawn_hair = body.hairline_even(colour[middle], hair[middle], corners, shares, colour, hair,
                                           np.ones(len(points), bool), faces, rounds=6)
    return [drawn_hair.astype(int).tolist(), round(float(drawn[15, 0]), 2), round(float(drawn[5, 0]), 2)]


def hairline_drawn_bared():
    """[a bared beardless head's row of texels across its hairline (its scalp from x 0 up): each texel's hair as
    drawn; the red share (the hair's paint) of a scalp read and of two leftover unlabelled reads on the skin's side;
    their relief and a scalp texel's]: the leftover faces (x -0.7 to -0.3, a nostril's or the temple's) read as hair."""
    xs, ys = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(-0.2, 0.2, 5))
    points = np.c_[xs.ravel(), ys.ravel(), np.zeros(xs.size)]
    number = np.arange(xs.size).reshape(xs.shape)
    faces = np.vstack([np.c_[number[:-1, :-1].ravel(), number[1:, :-1].ravel(), number[:-1, 1:].ravel()],
                       np.c_[number[1:, :-1].ravel(), number[1:, 1:].ravel(), number[:-1, 1:].ravel()]])
    scalp = (points[:, 0] >= 0).astype(float)
    other = ((points[:, 0] >= -0.75) & (points[:, 0] <= -0.25)).astype(float)
    scalp[number[2, 1]] = 1.0  # the scalp crossing the skin's shell, read on the skin's side
    colour = np.where(np.maximum(scalp, other)[:, None] > 0.5, [1.0, 0.0, 0.0], [0.0, 0.0, 1.0])
    middle = number[2]
    corners, shares = np.repeat(middle[:, None], 3, 1), np.tile([1.0, 0.0, 0.0], (len(middle), 1))
    drawn, hair, relief = body.hairline_drawn(colour[middle], other[middle], scalp[middle], True,
                                              np.full(len(middle), 0.003), np.zeros(len(middle)), corners, shares,
                                              colour, other, scalp, np.ones(len(points), bool), faces, rounds=6)
    return [hair.astype(int).tolist(), [round(float(drawn[index, 0]), 2) for index in (1, 4, 6)],
            [round(float(relief[index]), 4) for index in (1, 6, 15)]]


def bared_found():
    """[the head's faces the hair step took off as hair; the hair's scale; the step's moved point and the scalp's and
    neck tube's first points in the head's units; the tube's colour; whether a groom from another head is refused]:
    on a toy head.glb (a head of four triangles and an eye), the hair step's kept.glb (head.glb read as one mesh, the
    eye first, scaled to a 0.42 m groom, its second triangle off and one point moved) and groom.npz."""
    import tempfile
    head_points = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 2, 0]], float)
    head_faces = np.array([[0, 1, 2], [1, 3, 2], [2, 3, 4], [0, 2, 4]])
    eye = trimesh.Trimesh([[0, 0, 1], [0.1, 0, 1], [0, 0.1, 1]], [[0, 1, 2]], process=False)
    scene = trimesh.Scene()
    scene.add_geometry(eye, node_name="eyes", geom_name="eyes")
    scene.add_geometry(trimesh.Trimesh(head_points, head_faces, process=False), node_name="head", geom_name="head")
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        (folder / "head").mkdir()
        (folder / "hair").mkdir()
        scene.export(str(folder / "head/head.glb"))
        whole = trimesh.load(str(folder / "head/head.glb"), force="mesh", process=False)
        scale = 0.42 / float(np.ptp(whole.vertices[:, 1]))
        start = body.head_start(np.asarray(whole.vertices), head_points)
        points = np.asarray(whole.vertices) * scale
        points[start + 4] += [0.0, 0.0, 0.01]
        faces = np.asarray(whole.faces)
        removed = np.zeros(len(faces), bool)
        removed[[index for index, face in enumerate(faces) if sorted(face - start) == [1, 2, 3]]] = True
        trimesh.Trimesh(points, faces[~removed], process=False).export(str(folder / "hair/kept.glb"))
        np.savez(folder / "hair/groom.npz", height=0.42, scalp_points=np.array([[0.0, 0.21, 0.0]] * 3),
                 scalp_triangles=np.array([[0, 1, 2]]), scalp_colours=np.full((3, 3), 0.5),
                 neck_points=np.array([[0.0, 0.042, 0.0]] * 3), neck_triangles=np.array([[0, 1, 2]]),
                 skin_colour=np.array([0.8, 0.6, 0.5]), centre=np.array([0.0, 0.2, 0.0]),
                 eyes=np.array([[-0.03, 0.3, 0.1], [0.03, 0.3, 0.1]]),
                 points=np.array([[0.0, 0.21, 0.0], [0.0, 0.25, 0.0], [0.021, 0.21, 0.0]]), counts=np.array([2, 1]))
        bare = body.bared_head(folder / "head/head.glb", head_points, head_faces, body.groom_of(folder / "head"))
        try:
            body.head_start(np.asarray(whole.vertices), head_points + 1.0)
            refused = False
        except SystemExit:
            refused = True
    return [np.flatnonzero(bare["hair"]).tolist(), round(bare["scale"], 3), np.round(bare["points"][4], 3).tolist(),
            np.round(bare["scalp_points"][[0, 3]], 3).tolist(), bare["scalp_colours"][3].tolist(), refused,
            np.round(bare["roots"], 3).tolist()]


def rootless_found():
    """[a point 2 mm from a strand's root, one 5 mm from it, one with no roots at all]: whether each has no root within
    3 mm (`HeadPaint.rootless`): a body point reading the scalp where no strand grows reads it as skin."""
    paint = object.__new__(body.HeadPaint)
    paint.roots = cKDTree(np.array([[0.0, 0.0, 0.0], [0.0, 0.05, 0.0]]))
    found = paint.rootless(np.array([[0.002, 0.0, 0.0], [0.0, 0.0, 0.005]]), 0.003).tolist()
    paint.roots = None
    return found + paint.rootless(np.array([[0.0, 0.0, 0.0]]), 0.003).tolist()


def unseen_toned_by_scalp():
    """[the red of an unseen skin texel 1 cm from the scalp, one 4.5 cm off it, a seen one and a hair one 1 cm from
    it]: on a 10 cm grid seen skin (red 0.8) at its foot, the scalp at its top and unseen skin (red 0.3) between, the
    unseen skin near the scalp is taken halfway to the seen skin's colour, the rest kept."""
    points, faces = flat_grid()
    height, across = points[:, 1], points[:, 0]
    scalp = (height >= 0.09).astype(float)
    seen = (height <= 0.03).astype(float)
    colour = np.where((height <= 0.03)[:, None], [0.8, 0.5, 0.4], [0.3, 0.2, 0.1])
    corners = np.repeat(np.arange(len(points))[:, None], 3, axis=1)
    shares = np.tile([1.0, 0.0, 0.0], (len(points), 1))
    texel_seen, hair = seen.copy(), np.zeros(len(points))
    texel_seen[np.isclose(height, 0.08) & np.isclose(across, 0.05)] = 1.0
    hair[np.isclose(height, 0.08) & np.isclose(across, 0.06)] = 1.0
    toned = body.unseen_toned(colour, hair, scalp, texel_seen, corners, shares, points, colour, scalp, seen, scalp,
                              np.ones(len(points), bool), faces)
    picks = [(0.08, 0.0), (0.045, 0.0), (0.08, 0.05), (0.08, 0.06)]
    return [round(float(toned[np.isclose(height, up) & np.isclose(across, side), 0][0]), 2) for up, side in picks]


def cast_by_tree():
    """[hit, where and the face's way] of two rays cast by `over_cloth.caster` on a tree meeting only the first."""
    class Tree:
        def ray_cast(self, origin, way, reach):
            return ((origin[0], origin[1], 1.0), (0.0, 0.0, -1.0), 0, 1.0) if origin[0] < 1 else (None,) * 4
    hit, location, normal = over_cloth.caster(Tree())(np.array([[0.0, 0, 0], [2.0, 0, 0]]),
                                                       np.array([[0.0, 0, 1], [0.0, 0, 1]]), np.array([2.0, 2.0]))
    return [hit.tolist(), location[0].tolist(), normal[0].tolist()]


def unknown_label_refused():
    """whether a full-person model's label body.KINDS does not name is refused (read as nothing, a woman's puffer and
    jeans pulled nothing and her body came back as SOMA's mean)."""
    model = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    try:
        body.Reference(model, np.ones(len(model.faces), int), np.array(["cape"]), count=500)
    except SystemExit:
        return True
    return False


def grey_hair_kept():
    """[the share of a grey-painted head's top kept where the full-person model is hair there, the share of its
    grey-painted bottom kept where the model is skin (a grey hood the labeller did not see)]."""
    head = trimesh.creation.icosphere(subdivisions=4, radius=0.1)
    model = trimesh.creation.icosphere(subdivisions=4, radius=0.102)
    labels = np.where(model.vertices[model.faces].mean(1)[:, 1] > 0, 1, 2)
    reference = body.Reference(model, labels, np.array(["hair", "head and neck"]), count=20000)
    paint = np.full((len(head.faces), 3), 0.75)
    kept = body.head_piece(np.asarray(head.vertices), np.asarray(head.faces), paint, reference)
    top = head.vertices[head.faces].mean(1)[:, 1] > 0.01
    low = head.vertices[head.faces].mean(1)[:, 1] < -0.01
    return [bool(kept[top].mean() > 0.9), bool(kept[low].mean() < 0.05)]


def neck_skin_only():
    """[the neck's colour read past a white tee across half the patch, the cheeks' colour where a navy roll-neck
    covers it all]."""
    import json
    import tempfile
    from PIL import Image
    marks = {"eyes": [{"upper": [[165.0, 120.0]], "lower": [[165.0, 120.0]]},
                      {"upper": [[205.0, 120.0]], "lower": [[205.0, 120.0]]}]}
    found = []
    for neck in ((150, 110, 90), (30, 35, 70)):
        photo = np.full((400, 400, 3), 200, np.uint8)
        photo[100:200, 120:280] = (180, 140, 120)  # face
        photo[210:245, 170:230] = neck
        photo[226:245, 170:230] = (245, 245, 245)  # a white tee over the patch's lower half
        folder = pathlib.Path(tempfile.mkdtemp())
        Image.fromarray(photo).save(folder / "photo.png")
        (folder / "marks.json").write_text(json.dumps(marks))
        found.append(body.photo_neck(folder / "photo.png", folder / "marks.json") * 255)
    return [bool(np.allclose(found[0], (150, 110, 90), atol=2)), bool(np.allclose(found[1], (180, 140, 120), atol=2))]


def jaw_kept_bare():
    """[a point under the mouth in front of the ears, one behind the ears, one over the mouth: bare on a woman], the
    same three on a bearded man."""
    eyes = (np.array([-0.03, 1.6, 0.0]), np.array([0.03, 1.6, 0.0]))
    points = np.array([[0.04, 1.5, 0.02], [0.05, 1.5, -0.12], [0.06, 1.56, 0.0]])
    front = np.array([0.0, 0.0, 1.0])
    return [body.bare_jaw(points, eyes, front, False).tolist(), body.bare_jaw(points, eyes, front, True).tolist()]


def hair_underside_shaded():
    """[a hair texel facing down taken to the hair's upward median shaded, one facing up kept, a skin texel facing
    down kept]."""
    colour = np.array([[0.1, 0.05, 0.02], [0.5, 0.5, 0.5], [0.6, 0.4, 0.3], [0.5, 0.5, 0.5]])
    shaded, _ = body.under_hair(colour, np.array([1.0, 1.0, 0.0, 1.0]), np.array([-0.9, 0.9, -0.9, 0.8]))
    return [bool(np.allclose(shaded[0], 0.5 * body.HAIR_UNDER_SHADE)), bool(np.allclose(shaded[1], colour[1])),
            bool(np.allclose(shaded[2], colour[2]))]


def read_along_normal():
    """[a point 5 mm over a plane, a sliver 3 mm beside it: its place along its normal is on the plane under it, a
    point whose normal meets nothing within reach is not found]."""
    plane = trimesh.Trimesh([[-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0], [0.003, -0.01, 0.005],
                             [0.003, 0.01, 0.005], [0.0031, 0.0, 0.004]], [[0, 1, 2], [0, 2, 3], [4, 5, 6]],
                            process=False)
    places, _, found = body.along_normals(plane, np.array([[0.0, 0.0, 0.005], [5.0, 0.0, 0.005]]),
                                          np.array([[0.0, 0.0, 1.0], [0.0, 0.0, 1.0]]), 0.01)
    return [bool(np.allclose(places[0], 0.0, atol=1e-9)), found.tolist()]


def closest_never_lost():
    """[a query on a flat grid whose normal only a wall 2 cm off agrees with reads that wall (among the wider
    candidates), one whose normal nothing agrees with reads the grid under it 1 mm off, its shares summing to one]."""
    points, faces = flat_grid(count=11, step=0.01)
    points = points - [0.05, 0.05, 0.0]
    wall = np.array([[0.02, -0.01, -0.01], [0.02, 0.01, -0.01], [0.02, 0.0, 0.01]])
    surface = body.Surface(np.r_[points, wall], np.r_[faces, [[len(points), len(points) + 1, len(points) + 2]]])
    _, triangles, shares, distance = surface.closest(np.array([[0.0, 0.0, 0.001], [0.0, 0.0, 0.001]]),
                                                     np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]]))
    return [bool(triangles[0] == len(faces)), round(float(distance[1]), 4), round(float(shares[1].sum()), 3)]


def ear_folds_filled():
    """[whether an ear's fold the skin step missed, and a missed fold in the beard's room, are skin; how much each is
    hair]."""
    paint = body.HeadPaint.__new__(body.HeadPaint)
    paint.points = np.array([[0, 0.05, 0.0], [0, 0.06, 0.0], [0, 0.05, 0.01], [0, 0.05, -0.01], [0, 0.04, -0.01],
                             [0, 0.05, 0.05], [0, 0.06, 0.05], [0, 0.05, 0.06]], float)
    paint.faces = np.array([[0, 1, 2], [0, 3, 4], [5, 6, 7]])
    paint.painted, paint.scalp = np.array([True, False, False]), np.zeros(3, bool)
    paint.thin = np.zeros(8)
    paint.ears_filled(np.zeros(3), np.array([[-0.03, 0.1, 0.1], [0.03, 0.1, 0.1]]), 1.0)
    middles = np.full((2, 3), 1.0 / 3.0)
    return paint.painted[1:].tolist() + paint.hair_on(np.array([1, 2]), middles)[0].tolist()


def relief_low_masked():
    """the relief's low pass at a head point beside the neck's (unmasked) zeros: the head's own 2 mm."""
    points, faces = flat_grid(count=11, step=0.005)
    mask = points[:, 0] < 0.025
    values = np.where(mask, 0.002, 0.0)
    return round(float(body.masked_smooth(values, mask, faces, rounds=6)[np.argmin(
        np.hypot(points[:, 0] - 0.02, points[:, 1] - 0.025))]) * 1000, 3)


def beard_evened():
    """[a pale blot in the beard taken to the beard's colour, halfway at half its share, a darker hair kept; the
    beard read in SOMA's beard zone only (a point under the eyes in it, one over the eyes and one at the nape out)]."""
    colour = np.array([[0.8, 0.7, 0.6], [0.8, 0.7, 0.6], [0.05, 0.04, 0.03]])
    darkened = body.beard_darkened(colour, np.full((3, 3), 0.2), np.array([1.0, 0.5, 1.0]))
    share = body.beard_of(np.ones(3), np.zeros(3), np.array([True, False, False]))
    return np.round(darkened[:, 0], 3).tolist() + share.tolist()


def beard_mirrored_unseen():
    """[a lower left cheek the photo did not see, an upper left cheek it saw bare, the seen right beard]'s thin dark
    mark read across the face's midplane: the unseen cheek wears its mirror image's beard, the seen bare cheek stays
    bare (a beard uneven where the photo saw both sides), the seen beard keeps its own."""
    points, faces = flat_grid(count=41, step=0.005)
    points = points - [0.1, 0.1, 0.0]
    middles = points[faces].mean(1)
    right, low = middles[:, 0] > 0.0, middles[:, 1] < 0.0

    class Paint:
        surface = body.Surface(points, faces)

        @staticmethod
        def colour_on(triangles, shares):
            return np.where(right[triangles], 0.05, 0.6)[:, None] * np.ones(3)

        @staticmethod
        def hair_on(triangles, shares):
            return np.zeros(len(triangles)), np.where(right[triangles], 1.0, 0.0)

        @staticmethod
        def rootless(queries, reach):
            return np.zeros(len(queries), bool)

    class View:
        @staticmethod
        def at(places, triangles, shares):
            return np.zeros((len(places), 3)), np.where((places[:, 0] > 0.0) | (places[:, 1] >= 0.0), 1.0, 0.1)

        @staticmethod
        def kept_at(points):
            return np.ones(len(points))

        @staticmethod
        def jaw_at(points):
            return np.zeros(len(points))

    class Fill:
        @staticmethod
        def at(queries):
            return np.zeros((len(queries), 3))
    Paint.points, Paint.faces, Paint.scalp = points, faces, np.zeros(len(faces), bool)
    Paint.painted = np.zeros(len(faces), bool)
    Paint.lifted_on = Paint.colour_on
    Paint.skin_on = staticmethod(lambda triangles: np.ones(len(triangles), bool))
    mesh = trimesh.Trimesh(points, faces, process=False)
    queries = np.array([[-0.05, -0.05, 0.002], [-0.05, 0.05, 0.002], [0.05, -0.05, 0.002]])
    read = body.sides_read(Paint, mesh, queries, np.tile([0.0, 0.0, 1.0], (3, 1)), (1.0, np.eye(3), np.zeros(3)),
                           ([0.03, 0.05, 0.0], [-0.03, 0.05, 0.0]), View, Fill)
    return [round(float(value), 2) for value in read[:, 4]]


def worn_spread():
    """[the middle of a 10 cm cloth pushed 1 cm out keeps 4 mm or more of its push in one solve, the cloth's corner 7
    cm off moves under 2 mm, and no two neighbours move more than 2 mm apart]."""
    points, faces = flat_grid(count=21, step=0.005)
    middle = np.hypot(points[:, 0] - 0.05, points[:, 1] - 0.05) < 0.012
    moves = np.where(middle[:, None], [0.0, 0.0, 0.01], 0.0)
    made = worn.spread(moves, middle, faces, 30.0)
    apart = np.linalg.norm(made[faces] - made[np.roll(faces, 1, axis=1)], axis=2).max()
    return [bool(made[middle, 2].min() > 0.004), bool(abs(made[0, 2]) < 0.002), bool(apart < 0.002)]


def worn_one_sided():
    """[two faces on one edge wound the same way are both found, wound against each other none]."""
    return [worn.unoriented(np.array([[0, 1, 2], [0, 1, 3]])).tolist(),
            worn.unoriented(np.array([[0, 1, 2], [1, 0, 3]])).tolist()]


def worn_toned():
    """[a paint's median lightness moved onto the photo's (CIELAB L within 1), its light and dark kept in order; its
    spread widened toward a photo's wider plaid, at most twice]."""
    from skimage.color import rgb2lab
    paint = np.array([[0.2, 0.2, 0.2], [0.4, 0.4, 0.4], [0.6, 0.6, 0.6]])
    toned, record = worn.toned_paint(paint, np.ones(3, bool), np.full((5, 3), 0.6))
    lightness = rgb2lab(toned[None])[0][:, 0]
    narrow = np.array([[0.40, 0.40, 0.40], [0.45, 0.45, 0.45], [0.50, 0.50, 0.50]])
    _, plaid = worn.toned_paint(narrow, np.ones(3, bool), np.linspace(0.1, 0.9, 9)[:, None].repeat(3, axis=1))
    return [bool(abs(np.median(lightness) - record["photo"][0]) < 1.0),
            bool(lightness[2] > lightness[1] > lightness[0]), plaid["contrast"]]


def worn_arm_turned():
    """[an arm turned 10 degrees out at its shoulder carries its hand away from the hips by the turn, the other arm
    and the trunk kept]."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    places = [[0, 1, 0], [0.2, 1.4, 0], [0.2, 1.1, 0], [0.2, 0.85, 0], [-0.2, 1.4, 0], [-0.2, 1.1, 0], [-0.2, 0.85, 0]]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = places
    posed = worn.arm_posed(joints, names, "Left", 10.0, 0.0)
    hand = posed[names.index("LeftHand")][:3, 3]
    return [round(float(np.degrees(np.arctan2(hand[0] - 0.2, 1.4 - hand[1]))), 1),
            bool(np.allclose(posed[names.index("RightHand")], joints[names.index("RightHand")]))]


def worn_clip():
    """A tiny run for the drawing's frames: (the body's record, the hoodie's cloth at six frames, the stride)."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0, 1, 0], [0.2, 1.4, 0], [0.3, 1.2, 0], [0.4, 1.0, 0], [-0.2, 1.4, 0], [-0.3, 1.2, 0],
                        [-0.4, 1.0, 0]]
    body_record = {"clip": np.array(["standing", "standing", "walking", "walking", "walking", "walking"]),
                   "seconds": np.array([0.0, 0.0, 0.0, 1 / 30, 0.0, 1 / 30]),
                   "cycle": np.array([-1, -1, 0, 0, 1, 1]), "arms_out_deg": np.array(12.0), "names": np.array(names),
                   "joints": joints, "worlds": np.repeat(joints[None], 7, axis=0), "clip_start": np.array(1),
                   "parents": np.array([-1, 0, 1, 2, 0, 4, 5])}
    drape = {"hoodie": np.arange(6)[:, None, None] * np.ones((6, 2, 3))}
    stride = {"left_ahead": 0.0, "passing": 1 / 30, "right_ahead": 0.0}
    return body_record, drape, stride


def worn_frames():
    """[the run's keys the drawing reads: the standing rest's last frame, the stride's passing on the last walk at its
    time, the film every walking frame after the first walk; the arms' and legs' turns, the legs' turned frame by
    frame drawn at each key's own frames (one turn for every frame, b's feet stood 23 cm apart against his clip's
    14.1, #223 12-18)]."""
    body_record, drape, stride = worn_clip()
    joints = body_record["joints"]
    frames = worn.drawn_frames(drape, ["hoodie"], body_record, stride)
    turned = worn.drawn_frames(drape, ["hoodie"], body_record, stride, arms_in=12.0)
    hand = turned["walking/passing/skinning"][0, 3] @ np.r_[joints[3, :3, 3], 1.0]
    framed = worn.drawn_frames(drape, ["hoodie"], {**body_record, "legs_out_deg": np.arange(7.0)}, stride)
    return [float(frames["standing/standing/hoodie"][0, 0, 0]), float(frames["walking/passing/hoodie"][0, 0, 0]),
            frames["walking/film/hoodie"][:, 0, 0].tolist(), float(frames["arms_out_deg"][0]),
            bool(np.allclose(frames["walking/film/skinning"], np.eye(4))),
            bool(np.allclose(turned["walking/film/cloth_skinning"], np.eye(4))), bool(hand[0] < 0.4 - 0.05),
            float(turned["arms_out_deg"][0]), float(frames["legs_out_deg"][0]),
            float(worn.drawn_frames(drape, ["hoodie"], {**body_record, "legs_out_deg": np.array(3.0)}, stride,
                                    arms_in=12.0)["legs_out_deg"][0]),
            framed["standing/standing/legs_out_deg"].tolist(), framed["walking/film/legs_out_deg"].tolist(),
            "legs_out_deg" in framed]


def worn_sheet_drawn():
    """[a drawn folder made into a sheet-drawn one: the garment's sheet npz holds the sim's keys alone, its flat colour
    is its photo's median in linear light (L 50 grey: 0.184), the body is posed as the run had it (the drawing's
    skinning the run's, its arms still out 12 degrees), and the shoe's entry and files are kept]."""
    import tempfile
    body_record, drape, stride = worn_clip()
    with tempfile.TemporaryDirectory() as scratch:
        drawn, out = pathlib.Path(scratch) / "drawn", pathlib.Path(scratch) / "sheet"
        (drawn / "fabric_hoodie").mkdir(parents=True)
        (drawn / "fabric_hoodie" / "surface.json").write_text("{}")
        np.savez(drawn / "hoodie_drawing.npz", points=np.zeros((5, 3)), rest=np.zeros((5, 3)),
                 sim_rest=np.zeros((2, 3)), sim_weights=np.ones((2, 7)) / 7, sim_faces=np.array([[0, 1, 1]]),
                 rounds=np.array(20), outer=np.array("jacket"), outer_share=np.zeros(2))
        np.savez(drawn / "body_hidden.npz", points=np.zeros((1, 3)))
        for name in ("shoe_left_render.glb", "shoe_left_paint.png", "shoe_left_skin.npz"):
            (drawn / name).write_bytes(b"shoe")
        shoe = {"name": "shoe_left", "render": "shoe_left_render.glb", "paint": "shoe_left_paint.png",
                "skin": "shoe_left_skin.npz", "fabric": "fabric_hoodie"}
        listing = [{"name": "hoodie", "drawing": "hoodie_drawing.npz", "fabric": "fabric_hoodie", "sheen": 0.2,
                    "tone": {"photo": [50.0, 0.0, 0.0]}, "hide_body": "body_hidden.npz"}, shoe]
        (drawn / "worn.json").write_text(json.dumps(listing))
        worn.sheet_folder(drawn, body_record, stride, drape, out, {"hoodie": 0.002})
        written = json.loads((out / "worn.json").read_text())
        sheet = np.load(out / "hoodie_sheet.npz")
        frames = np.load(out / "frames.npz")
        return [sorted(sheet.files), np.round(written[0]["sheet"]["colour"], 3).tolist(),
                bool(np.allclose(frames["walking/film/skinning"], frames["walking/film/cloth_skinning"])),
                float(frames["arms_out_deg"][0]), written[1] == shoe and (out / "shoe_left_skin.npz").exists()]


def worn_pattern_drawn():
    """[a pattern route's run made into blender_worn's folder: the sheet npz holds the sim's keys and each face
    corner's flat place in metres (the record's copy 3, at 20 and 30 cm on its panel), each sheet point the weights of
    the body's nearest bind point, a grey fabric's sRGB 240 tint in linear light and a tile's own colour left null,
    the run's film frames kept, the stride's passing read off the last walk that reaches it (the run cut short in
    its last walk), and a run sewn from another pattern refused]."""
    import tempfile
    body_record, _, stride = worn_clip()
    skin, skin_faces = flat_grid(count=3, step=0.1)
    weights = np.zeros((len(skin), 7))
    weights[np.arange(len(skin)), np.arange(len(skin)) % 7] = 1.0
    body_record = {**body_record, "bind": skin, "faces": skin_faces, "weights": weights}
    sewn = skin[[0, 1, 3]] + [0.0, 0.0, 0.01]
    drape = {"tee": np.repeat(sewn[None], 5, axis=0), "tee/sewn": sewn, "tee/faces": np.array([[0, 1, 2]])}
    record = {"box": np.array([0, 1, 2, 2]), "faces": np.array([[0, 1, 3]]),
              "flat": np.array([[0.0, 0.0], [10.0, 0.0], [0.0, 10.0], [20.0, 30.0]])}
    with tempfile.TemporaryDirectory() as scratch:
        root = pathlib.Path(scratch)
        (root / "jersey").mkdir()
        (root / "jersey" / "surface.json").write_text(json.dumps({"tile_m": 0.1}))
        np.savez(root / "tee.npz", **record)
        np.savez(root / "other.npz", **{**record, "faces": np.array([[0, 2, 3]])})
        looks = [("tee", root / "tee.npz", root / "jersey", 0.3, 0.0006, [240.0, 240.0, 240.0])]
        worn.pattern_folder(drape, body_record, stride, root / "out", looks)
        worn.pattern_folder(drape, body_record, stride, root / "own", [(*looks[0][:5], None)])
        sheet = np.load(root / "out" / "tee_sheet.npz")
        written = json.loads((root / "out" / "worn.json").read_text())[0]
        frames = np.load(root / "out" / "frames.npz")
        try:
            worn.pattern_folder(drape, body_record, stride, root / "bad", [(looks[0][0], root / "other.npz",
                                                                           *looks[0][2:])])
            refused = False
        except ValueError:
            refused = True
        return [sorted(sheet.files), np.round(sheet["fabric_flat_m"][0, 2].astype(float), 3).tolist(),
                bool(np.array_equal(sheet["sim_weights"], weights[[0, 1, 3]])),
                np.round(written["sheet"]["colour"], 3).tolist(), written["fabric"],
                json.loads((root / "own" / "worn.json").read_text())[0]["sheet"]["colour"],
                frames["walking/passing/tee"].shape[0], frames["walking/film/tee"].shape[0], refused]


def worn_pattern_marked():
    """[a pattern route's garment whose outfit entry names details carries its library marks (worn.pattern_marks):
    the marks npz's keys, the mark folders copied in (the seam's strip on each panel's side, then the patch), every
    drawn key's marks beside its sheet's with as many frames, the marks laid CLEAR_M plus half the cloth's thickness
    out of the sheet's middle at the frame drawn (it is solidified about it), and a garment without details drawn with no marks]."""
    import tempfile
    from tools.characters.garments import details
    body_record, _, stride = worn_clip()
    skin, skin_faces = flat_grid(count=3, step=0.1)
    weights = np.zeros((len(skin), 7))
    weights[:, 0] = 1.0
    body_record = {**body_record, "bind": skin, "faces": skin_faces, "weights": weights}
    flat = np.array([[0.0, 0.0], [10.0, 0.0], [0.0, 10.0], [10.0, 10.0],
                     [10.0, 0.0], [20.0, 0.0], [10.0, 10.0], [20.0, 10.0]])
    box = np.array([0, 1, 3, 4, 1, 2, 4, 5])
    points = np.array([[0.0, 0.0], [0.1, 0.0], [0.2, 0.0], [0.0, 0.1], [0.1, 0.1], [0.2, 0.1]])
    sewn = np.c_[points, np.full(6, 0.01)]
    faces = np.array([[0, 1, 3], [0, 3, 2], [4, 5, 7], [4, 7, 6]])
    record = {"box": box, "faces": faces, "flat": flat, "panel": np.array([0, 0, 0, 0, 1, 1, 1, 1]),
              "panel_names": np.array(["front", "back"]), "copies": sewn[box] * 100.0}
    drape = {"jeans": sewn[None] + np.arange(6)[:, None, None] * [0.0, 0.0, 0.002], "jeans/sewn": sewn,
             "jeans/faces": box[faces]}
    garments = {"jeans": {"name": "jeans", "details": {
        "seam": {"name": "stitch", "address": "surface/stitch@1"},
        "patches": [{"mark": {"name": "pocket", "address": "surface/pocket@1"}, "panel": "front",
                     "anchor": "top-side", "across_cm": -4.0, "down_cm": 4.0}]}}}
    with tempfile.TemporaryDirectory() as scratch:
        root = pathlib.Path(scratch)
        (root / "denim").mkdir()
        (root / "denim" / "surface.json").write_text(json.dumps({"tile_m": 0.1}))
        for mark, size, form in (("stitch", [0.012, 0.01], "strip"), ("pocket", [0.04, 0.03], "patch")):
            (root / "lib" / "surface" / mark / "1").mkdir(parents=True)
            (root / "lib" / "surface" / mark / "1" / "surface.json").write_text(json.dumps(
                {"family": "decal", "form": form, "size_m": size}))
        np.savez(root / "jeans.npz", **record)
        look = ("jeans", root / "jeans.npz", root / "denim", 0.1, 0.002, None)
        worn.pattern_folder(drape, body_record, stride, root / "out", [look], details=(garments, root / "lib"))
        worn.pattern_folder(drape, body_record, stride, root / "bare", [look], details=({}, root / "lib"))
        entry = json.loads((root / "out" / "worn.json").read_text())[0]
        frames = np.load(root / "out" / "frames.npz")
        keys = [key[:-len("/jeans_marks")] for key in frames.files if key.endswith("/jeans_marks")]
        lift = sorted({round(float(height - frames["walking/film/jeans"][0, 0, 2]) * 1000.0, 2)
                       for height in frames["walking/film/jeans_marks"][0, :, 2]})
        return [sorted(np.load(root / "out" / entry["marks"]["drawing"]).files), entry["marks"]["surfaces"],
                all((root / "out" / folder / "surface.json").exists() for folder in entry["marks"]["surfaces"]),
                sorted(keys) == sorted(key[:-len("/jeans")] for key in frames.files if key.endswith("/jeans")),
                all(len(frames[f"{key}/jeans_marks"]) == len(frames[f"{key}/jeans"]) for key in keys),
                lift == [round((details.CLEAR_M + 0.001) * 1000.0, 2)],
                "marks" in json.loads((root / "bare" / "worn.json").read_text())[0]]


def quilt_toy(count=9, step=5.0):
    """A pattern record of two panels sewn side by side down a seam, `front` (x 0 to 40 cm) and `side` (on past it),
    each a grid of `count` x 13 points `step` cm apart, laid flat 0.1 m in front of a skin grid at z 0 (its middle at
    x 0.4 m) from y 0.5 to 1.1 m: (record, sewn sheet points, the skin)."""
    rows = 13
    flat_front = np.array([[column * step, row * step] for row in range(rows) for column in range(count)])
    flat = np.concatenate([flat_front, flat_front + [(count - 1) * step, 0.0]])
    row, column = np.divmod(np.arange(rows * count), count)
    box = np.r_[row * (2 * count - 1) + column, row * (2 * count - 1) + count - 1 + column]  # the seam shared
    points = np.array([[column * step * 0.01, 0.5 + row * step * 0.01, 0.1] for row in range(rows)
                       for column in range(2 * count - 1)])
    faces = []
    for start in (0, rows * count):
        for row in range(rows - 1):
            for column in range(count - 1):
                corner = start + row * count + column
                faces += [[corner, corner + 1, corner + count], [corner + 1, corner + count + 1, corner + count]]
    record = {"box": box, "faces": np.array(faces), "flat": flat, "panel": np.r_[np.zeros(rows * count, int),
                                                                                np.ones(rows * count, int)],
              "panel_names": np.array(["front", "side"]), "copies": points[box] * 100.0}
    skin, _ = flat_grid(count=17, step=0.05)
    skin = skin[skin[:, 1] <= 0.6 + 1e-9] * [1.0, 1.0, 0.0] + [0.0, 0.5, 0.0]
    return record, points, skin


def worn_quilted():
    """[a quilted panel's loft (outer wall over inner, less the cloth) on its stitch line (none), mid channel 15 cm
    from the line and its edge (QUILT_RISE_SHARE of its 30 cm channel), 1.25 cm from its seam to the panel the quilt
    leaves flat (eased as a quarter round over QUILT_ROUND_SHARE of it, 0.64 of the rise) and on
    that flat panel just inside its open hem (its bound edge's stack); the walls standing the same over a frame turned
    and moved as the sewn rest (it rides the sheet), the outer wall away from the body, and the walls closed at the open
    edges (no edge of the drawn cloth left open)]."""
    from tools.characters.generated import sheet_bound
    record, sewn, skin = quilt_toy()
    quilt = {"shares": [0.5], "quilted": ["front"], "zipped": []}
    turn = np.array([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [-1.0, 0.0, 0.0]])
    moved = sewn @ turn.T + [0.3, 0.1, -0.2]
    drawing, points, _ = worn.quilted_sheet(record, sewn, {"rest": sewn[None], "moved": moved[None]}, skin, 0.003,
                                            quilt)
    rest, after = points["rest"][0].astype(float), points["moved"][0].astype(float)
    half = len(rest) // 2
    loft = np.linalg.norm(rest[:half] - rest[half:], axis=1) - 0.003
    loft_after = np.linalg.norm(after[:half] - after[half:], axis=1) - 0.003
    middle = (rest[:half] + rest[half:]) / 2.0

    def at(place):
        return round(float(loft[np.argmin(np.linalg.norm(middle - place, axis=1))]) * 1000.0, 2)
    edges = np.sort(drawing["faces"][:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    nylon = sheet_bound.FABRIC["nylon"]
    return [at([0.2, 0.8, 0.1]), at([0.2, 0.95, 0.1]), at([0.3875, 0.95, 0.1]),
            at([0.6, 0.5125, 0.1]) == round((nylon["stack"] - nylon["cloth"]) * 1000.0, 2),
            bool(np.allclose(loft, loft_after, atol=1e-5)), bool((rest[:half, 2] > rest[half:, 2]).all()),
            int((counts == 1).sum())]


def worn_loft_dense():
    """[a quilted sheet sewn at a's drape's 15 mm edges cut to its loft's few mm (a quarter round over 4 cm needs no
    finer): each wall's points a m2 of the sewn sheet (thousands), at most LOFT_DENSEST]."""
    record, sewn, skin = quilt_toy(step=1.5)
    skin = skin + [0.06 - float(np.median(skin[:, 0])), 0.0, 0.0]  # her middle on the smaller front
    quilt = {"shares": [0.5], "quilted": ["front"], "zipped": []}
    _, points, _ = worn.quilted_sheet(record, sewn, {"rest": sewn[None]}, skin, 0.003, quilt)
    faces = np.asarray(record["box"])[np.asarray(record["faces"])]
    corners = np.asarray(sewn, float)[faces]
    area = np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1).sum() / 2
    density = points["rest"].shape[1] / 2 / area
    return [round(float(density) / 1000.0), bool(density <= LOFT_DENSEST)]

def worn_loft_smooth():
    """[a sheet creased 40 degrees down a line between its 5 cm triangles, cut for its loft (`worn.subdivided`): the
    most its fine triangles turn from one to the next (a smooth surface over the crease spreads its 40), degrees; its
    fine points' most off the creased sheet away from its top and bottom rims, mm]."""
    bend = np.radians(40.0)
    row, column = np.meshgrid(np.arange(7), np.arange(7), indexing="ij")
    across = (column.ravel() - 3) * 0.05
    points = np.c_[np.where(across > 0, np.cos(bend) * across, across), row.ravel() * 0.05,
                   np.where(across > 0, np.sin(bend) * across, 0.0)]
    corner = (np.arange(6)[:, None] * 7 + np.arange(6)[None]).ravel()
    faces = np.concatenate([np.c_[corner, corner + 1, corner + 7], np.c_[corner + 1, corner + 8, corner + 7]])
    fine, weights, _, _ = worn.subdivided(faces, len(points), worn.LOFT_LEVELS)
    laid = weights @ points
    normal = np.cross(laid[fine[:, 1]] - laid[fine[:, 0]], laid[fine[:, 2]] - laid[fine[:, 0]])
    normal /= np.linalg.norm(normal, axis=1, keepdims=True)
    sides = np.sort(fine[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    owner = np.repeat(np.arange(len(fine)), 3)
    order = np.lexsort((sides[:, 1], sides[:, 0]))
    sides, owner = sides[order], owner[order]
    shared = (sides[1:] == sides[:-1]).all(axis=1)
    turn = np.degrees(np.arccos(np.clip((normal[owner[:-1][shared]] * normal[owner[1:][shared]]).sum(axis=1), -1, 1)))
    off = np.where(laid[:, 0] <= 0.0, np.abs(laid[:, 2]), np.abs(laid @ [-np.sin(bend), 0.0, np.cos(bend)]))
    inner = np.abs(laid[:, 1] - 0.15) < 0.1
    return [round(float(turn.max())), round(float(off[inner].max()) * 1000.0, 1)]


def taffeta_even():
    """[the puffer's shell tile (fabrics' nylon_taffeta_grey, drawn at a quarter its size, the threads still drawn):
    its colour's columns' spread over their mean (each end's own shade, slubs or a twill line leave it over 0), its
    rows' the same, its roughness's spread]."""
    entry = fabrics.FABRICS["nylon_taffeta_grey"]
    colour, _, roughness = entry["maps"]({**entry["spec"], "ends": 150, "picks": 150}, 512)
    grey = colour.mean(axis=-1)
    columns, rows = grey.mean(axis=0), grey.mean(axis=1)
    return [round(float(columns.std() / columns.mean()), 3), round(float(rows.std() / rows.mean()), 3),
            round(float(roughness.std()), 3)]


def worn_zipped():
    """[a zip's lines: one up the front's open edge (its points all at the edge, x 0), none up its seam or along its
    hem or top; the strip running from its tape's width inside the panel (v 0) to the edge (v 1); the pull on that
    line's foot (the front lies at +x of the garment's middle) hanging 3 cm under the hem (its 5 cm less the 2 cm it
    sits up the tape)]."""
    record, sewn, _ = quilt_toy()
    lines = worn.zip_lines(record, ["front"])
    flat = np.asarray(record["flat"], float)
    sewn = sewn + [0.5, 0.0, 0.0]  # the front's edge on the +x side of the garment's middle
    sewn[record["box"][record["panel"] == 1], 0] -= 1.2
    pieces = worn.zip_pieces(record, sewn, lines, (0.012, 0.01), (0.016, 0.05), 0.02)
    teeth, pull = pieces[0], pieces[-1]
    rows = len(teeth[2]) // 2
    return [len(lines), sorted({float(x) for x in flat[lines[0][1], 0]}),
            [round(float(teeth[2][:rows, 0].max()), 2), round(float(teeth[2][rows:, 0].max()), 2)],
            pull[0], round(float(pull[2][:, 1].min()), 2)]


def worn_drawing():
    """[a model lying on a sim sheet whose fitted rest is the carried sheet moved 1 cm out takes that move, and the
    sim's weights at its place (all the first joint's on the sheet's left half, the second's on its right)]."""
    points, faces = flat_grid(count=11, step=0.01)
    weights = np.where(points[:, :1] < 0.05, [[1.0, 0.0]], [[0.0, 1.0]])
    model, model_faces = flat_grid(count=5, step=0.005)
    model = model + [0.005, 0.03, 0.0]
    rest, skin, _, _ = worn.drawing_of(model, model_faces, points, points + [0.0, 0.0, 0.01], faces, weights)
    return [np.round(rest[:, 2], 4).max().item(), np.round(rest[:, 2], 4).min().item(), np.round(skin[0], 2).tolist()]


def worn_outer_followed():
    """[inner sim points 1, 3.5 and 8 cm under an outer sheet take all, half and none of its offset]."""
    outer, outer_faces = flat_grid(count=11, step=0.02)
    inner = np.array([[0.1, 0.1, -0.01], [0.1, 0.1, -0.035], [0.1, 0.1, -0.08]])
    return np.round(worn.outer_followed(inner, outer, outer_faces)[2], 3).tolist()


def worn_specks_lifted():
    """[on cloth of luminance 0.5, a dark blotch 5 texels across is lifted to the cloth round it and a dark line 3
    texels wide and 60 long is kept; texels no face covers count as their nearest covered one]."""
    luminance = np.full((80, 80), 0.5)
    luminance[10:15, 10:15] = 0.1
    luminance[40:43, 10:70] = 0.1
    used = np.ones((80, 80), bool)
    used[70:, :] = False
    luminance[70:, :] = 0.0
    lifted = worn.specks_lifted(luminance, used, 15)
    return [round(float(lifted[12, 12]), 2), round(float(lifted[41, 40]), 2), round(float(lifted[60, 40]), 2)]


def worn_sleeve_shortened():
    """[a sleeve running 10 cm past the wrist along a straight arm ends 1 cm past it, its points by the armhole kept,
    its offset round the arm kept]."""
    names = ["LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.2, 1.4, 0], [0.5, 1.4, 0], [0.75, 1.4, 0], [-0.2, 1.4, 0], [-0.5, 1.4, 0], [-0.75, 1.4, 0]]
    skin = np.array([[x, 1.4, 0.0] for x in np.linspace(0.2, 0.85, 40)] + [[-x, 1.4, 0.0] for x in
                                                                           np.linspace(0.2, 0.85, 40)])
    weights = np.zeros((len(skin), len(names)))
    weights[:40, 1], weights[40:, 4] = 1.0, 1.0
    sleeve = np.array([[x, 1.45, 0.0] for x in np.linspace(0.25, 0.85, 30)])
    made, found = worn.sleeves_to_wrists(sleeve, skin, np.zeros((0, 3), int), weights, joints, names, past=0.01)
    return [round(float(made[:, 0].max()), 3), bool(np.isclose(made[0, 0], 0.25)), bool(np.allclose(made[:, 1], 1.45)),
            found["Left"]]


def worn_sleeve_short():
    """[a tee's sleeve ending 15 cm down a 55 cm arm is kept as it is, named short; a long one beside it is drawn to
    the wrist]."""
    names = ["LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.2, 1.4, 0], [0.5, 1.4, 0], [0.75, 1.4, 0], [-0.2, 1.4, 0], [-0.5, 1.4, 0], [-0.75, 1.4, 0]]
    skin = np.array([[x, 1.4, 0.0] for x in np.linspace(0.2, 0.85, 40)] + [[-x, 1.4, 0.0] for x in
                                                                           np.linspace(0.2, 0.85, 40)])
    weights = np.zeros((len(skin), len(names)))
    weights[:40, 1], weights[40:, 4] = 1.0, 1.0
    short = np.array([[x, 1.45, 0.0] for x in np.linspace(0.25, 0.35, 10)])
    long = np.array([[-x, 1.45, 0.0] for x in np.linspace(0.25, 0.85, 30)])
    made, found = worn.sleeves_to_wrists(np.r_[short, long], skin, np.zeros((0, 3), int), weights, joints, names,
                                         past=0.01)
    return [bool(np.allclose(made[:10], short)), found["Left"][1], round(float(-made[10:, 0].min()), 3)]


def worn_legs_centred():
    """[a trouser leg standing 10 cm out of the body's leg is moved onto it at the hem, a fifth of the way 9 cm under
    the hip; the other leg too, the other way]."""
    names = ["LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "RightLeg", "RightShin", "RightFoot", "RightToeBase"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.1, 0.9, 0], [0.1, 0.5, 0], [0.1, 0.1, 0], [0.1, 0.0, 0.1],
                        [-0.1, 0.9, 0], [-0.1, 0.5, 0], [-0.1, 0.1, 0], [-0.1, 0.0, 0.1]]
    heights = np.linspace(0.05, 0.9, 60)
    ring = [(np.cos(turn), np.sin(turn)) for turn in np.linspace(0, 2 * np.pi, 12, endpoint=False)]
    skin = np.array([[side * 0.1 + 0.05 * c, y, 0.05 * z] for side in (1, -1) for y in heights for c, z in ring])
    weights = np.zeros((len(skin), len(names)))
    weights[: len(skin) // 2, 1], weights[len(skin) // 2:, 5] = 1.0, 1.0
    cloth = np.array([[side * 0.2 + 0.08 * c, y, 0.08 * z] for side in (1, -1) for y in heights[:-6]
                      for c, z in ring])
    moved, found = worn.legs_centred(cloth, skin, weights, joints, names)
    hem = moved[:12]
    top = moved[len(heights[:-6]) * 12 - 12: len(heights[:-6]) * 12]
    return [round(float(hem[:, 0].mean()), 3), round(float(top[:, 0].mean() - 0.2), 2),
            round(float(moved[-12:, 0].mean()), 2) < 0, sorted(found)]


def worn_legs_apart():
    """[wide trouser legs (8 cm round) centred onto body legs 16 cm apart keep their inner sides 1.5 cm off the middle
    at the hem, so the closed shell never joins them]."""
    names = ["LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "RightLeg", "RightShin", "RightFoot", "RightToeBase"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.08, 0.9, 0], [0.08, 0.5, 0], [0.08, 0.1, 0], [0.08, 0.0, 0.1],
                        [-0.08, 0.9, 0], [-0.08, 0.5, 0], [-0.08, 0.1, 0], [-0.08, 0.0, 0.1]]
    heights = np.linspace(0.05, 0.9, 60)
    ring = [(np.cos(turn), np.sin(turn)) for turn in np.linspace(0, 2 * np.pi, 12, endpoint=False)]
    skin = np.array([[side * 0.08 + 0.04 * c, y, 0.04 * z] for side in (1, -1) for y in heights for c, z in ring])
    weights = np.zeros((len(skin), len(names)))
    weights[: len(skin) // 2, 1], weights[len(skin) // 2:, 5] = 1.0, 1.0
    cloth = np.array([[side * 0.2 + 0.08 * c, y, 0.08 * z] for side in (1, -1) for y in heights[:-6]
                      for c, z in ring])
    moved, _ = worn.legs_centred(cloth, skin, weights, joints, names)
    return round(float(moved[:12, 0].min()), 3)


def leg_rig():
    """Two legs 20 cm apart, hips at 0.9 m, knees at 0.5 m: (joints, names)."""
    names = ["LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "RightLeg", "RightShin", "RightFoot", "RightToeBase"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.1, 0.9, 0], [0.1, 0.5, 0], [0.1, 0.1, 0], [0.1, 0.0, 0.1],
                        [-0.1, 0.9, 0], [-0.1, 0.5, 0], [-0.1, 0.1, 0], [-0.1, 0.0, 0.1]]
    return joints, names


def worn_legs_rounded():
    """[a trouser leg (8 cm round) folded 3 cm in at its inner side under the knee is filled out to within the fold's
    allowance of its outline; its round side, and the leg over the knee, kept]."""
    joints, names = leg_rig()
    turns = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    rings = []
    for height in np.arange(0.1, 0.7, 0.01):
        radius = np.where((np.abs(turns - np.pi) < 0.3) & (height < 0.5), 0.05, 0.08)  # the fold at the inner side
        rings.append(np.c_[0.1 + radius * np.cos(turns), np.full(72, height), radius * np.sin(turns)])
    leg = np.concatenate(rings)
    made, _ = worn.legs_rounded(leg, joints, names)
    fold = (np.abs(np.tile(turns, len(rings)) - np.pi) < 0.2)
    low, high = leg[:, 1] < 0.45, leg[:, 1] > 0.55
    return [bool(made[fold & low, 0].min() < 0.1 - 0.08 + worn.LEG_FOLD_M + 0.005),
            bool(np.allclose(made[~fold & low & (np.cos(np.tile(turns, len(rings))) > 0.5)],
                             leg[~fold & low & (np.cos(np.tile(turns, len(rings))) > 0.5)], atol=1e-6)),
            bool(np.allclose(made[high], leg[high]))]


def worn_grey_toned():
    """[a grey paint toned onto a cream photo: its median lands on the photo's, a bluish speck in it keeps a chroma
    under 10 (scaled with the paint's 13 times it read as a bright colour)]."""
    from skimage.color import lab2rgb, rgb2lab
    lab = np.tile([60.0, 0.5, 0.5], (100, 1))
    lab[0] = [60.0, 0.0, -6.0]
    paint = lab2rgb(lab[None])[0]
    photo = lab2rgb(np.tile([80.0, 3.0, 9.0], (50, 1))[None])[0]
    toned, _ = worn.toned_paint(paint, np.ones(100, bool), photo, most=1.0)
    out = rgb2lab(toned[None])[0]
    return [np.round(np.median(out[:, 1:], axis=0)).tolist(), bool(np.hypot(*out[0, 1:]) < 10.0)]


def arm_rig():
    """A left arm hanging from its shoulder (and a right one), its joints at the bind."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0, 1, 0], [0.2, 1.4, 0], [0.3, 1.12, 0], [0.38, 0.88, 0], [-0.2, 1.4, 0], [-0.3, 1.12, 0],
                        [-0.38, 0.88, 0]]
    return joints, names


def tube_along(path, radius=0.06, around=16):
    """An open tube round a polyline (points x 3), its rings along the path: (points, faces)."""
    rings, faces = [], []
    for index, place in enumerate(path):
        along = path[min(index + 1, len(path) - 1)] - path[max(index - 1, 0)]
        along = along / np.linalg.norm(along)
        side = np.cross(along, [0.0, 0.0, 1.0])
        side = side / np.linalg.norm(side)
        up = np.cross(along, side)
        rings += [place + radius * (np.cos(angle) * side + np.sin(angle) * up)
                  for angle in np.linspace(0, 2 * np.pi, around, endpoint=False)]
    for ring in range(len(path) - 1):
        for step in range(around):
            a, b = ring * around + step, ring * around + (step + 1) % around
            faces += [[a, b, a + around], [b, b + around, a + around]]
    return np.array(rings), np.array(faces)


def worn_sleeve_pose():
    """[a sleeve held 10 degrees lower than the arm, a coat's wide side panel hanging beside it: the arm pose read off
    the sleeve alone is the sleeve's (-10 degrees), and the sleeve alone holds none of the panel]."""
    joints, names = arm_rig()
    posed = worn.arm_posed(joints, names, "Left", -10.0, 0.0)
    shoulder, elbow, hand = (posed[names.index(bone)][:3, 3] for bone in ("LeftArm", "LeftForeArm", "LeftHand"))
    beyond = hand + 0.04 * (hand - elbow) / np.linalg.norm(hand - elbow)
    path = np.r_[np.linspace(shoulder, elbow, 12, endpoint=False), np.linspace(elbow, beyond, 12)]
    sleeve, sleeve_faces = tube_along(path)
    panel, panel_faces = flat_grid(count=15, step=0.03)
    panel = panel[:, [2, 1, 0]] + [0.22, 0.75, -0.2]  # standing in x = 0.22 from the hips up past the hand
    points, faces = np.r_[sleeve, panel], np.r_[sleeve_faces, panel_faces + len(sleeve)]
    alone = worn.sleeve_alone(points, faces, joints, names, "Left")
    found = worn.arm_pose_by_sleeve(points[alone], joints, names, "Left")
    return [found[1], bool(not alone[len(sleeve):].any())]


def worn_across_cut():
    """[a drawn sheet over a sim cut between a sleeve (its arm share 1) and the trunk (0): only its faces spanning the
    cut are taken off; over a sim whose weights run smoothly across, none]."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    sim, sim_faces = flat_grid(count=11, step=0.01)
    cut = np.where(sim[:, :1] < 0.05, [[0.0, 1.0, 0, 0, 0, 0, 0]], [[1.0, 0.0, 0, 0, 0, 0, 0]])
    smooth = np.clip(sim[:, :1] / 0.1, 0.0, 1.0) * [[1.0, -1.0, 0, 0, 0, 0, 0]] + [[0.0, 1.0, 0, 0, 0, 0, 0]]
    model, model_faces = flat_grid(count=9, step=0.0125)
    corners, shares = worn.bound_to(sim, sim_faces, model)
    spans = worn.across_cut(model_faces, corners, shares, cut, names)
    middles = model[model_faces].mean(axis=1)[:, 0]
    return [bool(spans.any() and np.all(np.abs(middles[spans] - 0.05) < 0.02)),
            int(worn.across_cut(model_faces, corners, shares, smooth, names).sum())]


def worn_chroma_narrowed():
    """[a boot's paint in brown and crimson patches (chroma 15 and 45) toned onto a photo's even brown (chroma 20 to
    24): its crimson ends within 6 of the photo's chroma, its median on it]."""
    from skimage.color import lab2rgb, rgb2lab
    hue = np.radians(40.0)
    lab = np.array([[30.0, chroma * np.cos(hue), chroma * np.sin(hue)] for chroma in [15.0] * 60 + [45.0] * 40])
    photo = np.array([[25.0, chroma * np.cos(hue), chroma * np.sin(hue)] for chroma in np.linspace(20.0, 24.0, 50)])
    toned, _ = worn.toned_paint(lab2rgb(lab[None])[0], np.ones(100, bool), lab2rgb(photo[None])[0], most=1.0)
    chroma = np.hypot(*rgb2lab(toned[None])[0][:, 1:].T)
    return [bool(abs(chroma[-1] - 22.0) < 6.0), bool(abs(np.median(chroma) - 22.0) < 2.0)]


def worn_hue_narrowed():
    """[a paint in brown (hue 40) and crimson (hue 10) patches toned onto an even brown photo: its crimson turned to
    within 8 degrees of the photo's hue; a plaid whose two hues the photo shows too keeps them 30 degrees apart]."""
    from skimage.color import lab2rgb, rgb2lab

    def lab_of(hues, chroma=25.0):
        return np.array([[30.0, chroma * np.cos(np.radians(hue)), chroma * np.sin(np.radians(hue))] for hue in hues])

    def hues_of(rgb):
        lab = rgb2lab(rgb[None])[0]
        return np.degrees(np.arctan2(lab[:, 2], lab[:, 1]))

    paint = lab2rgb(lab_of([40.0] * 60 + [10.0] * 40)[None])[0]
    toned, _ = worn.toned_paint(paint, np.ones(100, bool), lab2rgb(lab_of(np.linspace(38.0, 42.0, 50))[None])[0], 1.0)
    plaid = lab2rgb(lab_of([40.0] * 50 + [10.0] * 50)[None])[0]
    kept, _ = worn.toned_paint(plaid, np.ones(100, bool), plaid, 1.0)
    return [bool(abs(hues_of(toned)[-1] - 40.0) < 8.0), bool(abs(np.ptp(hues_of(kept)) - 30.0) < 2.0)]


def worn_piece_painted():
    """[a scarf's labelled faces cut out of a person, the few painted in the coat's camel under the labels' edge left
    out, its cream faces kept]."""
    from PIL import Image
    points, faces = flat_grid(count=11, step=0.01)
    picture = Image.fromarray(np.array([[[235, 230, 215], [190, 140, 90]]], np.uint8))
    uv = np.c_[np.where(points[:, 0] > 0.085, 0.75, 0.25), np.full(len(points), 0.5)]
    person = trimesh.Trimesh(points, faces, process=False, visual=trimesh.visual.TextureVisuals(
        uv=uv, material=trimesh.visual.material.PBRMaterial(baseColorTexture=picture)))
    label = np.where(points[faces].mean(axis=1)[:, 0] < 0.08, 5, 2)
    label[points[faces].mean(axis=1)[:, 0] > 0.088] = 5  # the coat's paint labelled scarf
    piece, left = worn.piece_of(person, label, {"scarf": 5, "coat body": 2}, ["scarf"])
    return [left, len(piece.faces)]


def scarf_laid_and_hung():
    """[the least gap (mm) of a band's inner face laid round a 5 cm ball, its width across the ball's equator, and
    whether an end drawn back in under a bust falls straight from its most forward point]."""
    from tools.characters.generated import scarf
    ball = trimesh.creation.icosphere(subdivisions=5, radius=0.05)
    turns = np.radians(np.linspace(-60.0, 60.0, 25))
    line = np.c_[0.1 * np.cos(turns), np.zeros(len(turns)), 0.1 * np.sin(turns)]
    normal = line / 0.1
    across = np.tile([0.0, 1.0, 0.0], (len(line), 1))
    shape, inner = scarf.section(0.06, 0.011)
    for _ in range(3):
        line = line + scarf.laid(line, normal, across, shape, inner, [ball])[:, None] * normal
    inner_points = (line[:, None] + shape[inner][None, :, :1] * across[:, None]
                    + shape[inner][None, :, 1:] * normal[:, None]).reshape(-1, 3)
    gap = np.linalg.norm(inner_points, axis=1).min() - 0.05
    end = np.c_[np.zeros(6), np.linspace(1.3, 0.8, 6), [0.10, 0.14, 0.12, 0.09, 0.09, 0.08]]
    places = np.arange(6) * 0.1
    hanging = scarf.hung(end[::-1], np.tile([0.0, 0.0, 1.0], (6, 1)), places, [0.5, 0.6])[::-1]
    return [round(float(gap) * 1000, 1), bool(np.allclose(hanging[1:, 2], 0.14))]


def scarf_paint_read():
    """[the share of a band's paint rows the same as the row above, how many texels carry another garment's navy, and
    the most texels in a row of one colour side by side] read off a flat piece painted cream darkening smoothly down
    its length, with a grain across it, navy along its rim."""
    from tools.characters.generated import scarf
    from PIL import Image
    points = np.array([[-0.05, 0.0, 0.0], [0.05, 0.0, 0.0], [0.05, 0.3, 0.0], [-0.05, 0.3, 0.0]])
    uv = np.array([[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]])
    picture = np.zeros((16, 64, 3), np.uint8)  # 16 texels down 30 cm, as coarse as the model's
    picture[:] = (np.linspace(250, 170, 16)[::-1, None, None] * (1.0 + 0.04 * np.sin(np.arange(64)))[None, :, None]
                  * np.array([1.0, 0.95, 0.85]))
    picture[:, :12] = picture[:, -12:] = [20, 25, 60]  # the navy on the piece's rim, past the paint's edge read
    piece = trimesh.Trimesh(points, [[0, 1, 2], [0, 2, 3]], process=False)
    piece.visual = trimesh.visual.TextureVisuals(uv=uv, material=trimesh.visual.material.PBRMaterial(
        baseColorTexture=Image.fromarray(picture)))
    line = np.c_[np.zeros(53), np.linspace(0.28, 0.02, 53), np.full(53, 0.005)]  # 5 mm steps, as STEP_M
    places = np.linspace(0.0, 0.26, 53)
    normal, across = np.tile([0.0, 0.0, 1.0], (53, 1)), np.tile([1.0, 0.0, 0.0], (53, 1))
    paint = np.asarray(scarf.painted(line, places, [1.0, 1.0], normal, across, 0.1, 0.01, piece, texture=(64, 32),
                                     reach=0.02), int)
    repeated = float(np.mean(np.all(paint[1:] == paint[:-1], axis=(1, 2))))
    navy = int((np.abs(paint - [20, 25, 60]).max(axis=2) < 40).sum())
    same = np.all(paint[:, 1:] == paint[:, :-1], axis=2)
    run = int(max(np.diff(np.flatnonzero(np.r_[True, ~row, True])).max() for row in same))
    return [round(repeated, 2), navy, run]


def worn_slits_welded():
    """[a sheet slit 15 cm up from its hem, the slit's sides 2 cm apart: welded, its rim is shorter by the slit's sides
    and each merged point lies at the middle; a sheet with no slit is left alone]."""
    from tools.characters.generated import cloth_mesh
    points, faces = flat_grid(count=21, step=0.01)
    count = 21
    slit = [row * count + 10 for row in range(15)]  # the middle column, from the hem up 15 rows
    copies = np.arange(len(points), len(points) + len(slit))
    points = np.r_[points, points[slit] + [0.02, 0.0, 0.0]]
    points[[row * count + column for row in range(15) for column in range(11, 21)], 0] += 0.02
    remap = dict(zip(slit, copies))
    for number, face in enumerate(faces):
        if points[face, 0].mean() > 0.1:  # the right side's faces take the copies
            faces[number] = [remap.get(int(corner), corner) for corner in face]
    rim = lambda found: sum(len(loop) for loop in cloth_mesh.rims(found))  # noqa: E731
    welded, welded_faces, merged = worn.slits_welded(points, faces)
    plain, plain_faces = flat_grid(count=21, step=0.01)
    return [rim(faces) - rim(welded_faces) >= 10, merged >= 5, worn.slits_welded(plain, plain_faces)[2]]


def worn_layer_pairs():
    """[four garments innermost first: each under the next alone, or with `every` under each one over it, nearest
    first; a hoodie's hood may lie over the garment over it, a scarf's never]."""
    made = [{"name": name} for name in ("trousers", "rollneck", "scarf", "coat")]
    named = lambda pairs: [f"{inner['name']}<{outer['name']}" for inner, outer in pairs]  # noqa: E731
    return [named(worn.layer_pairs(made)), named(worn.layer_pairs(made, every=True)), worn.hooded("hoodie"),
            worn.hooded("scarf")]


def worn_closed_shell():
    """[a 2 mm thick shell 20 cm square in front of the skin, slit 6 mm wide across its middle as TRELLIS.2 slits a
    garment: its outer side is one piece with one rim, round its own edge, none along the slit]."""
    skin = trimesh.creation.box(extents=[0.4, 0.4, 0.2])
    skin.apply_translation([0.1, 0.1, -0.12])
    skin = skin.subdivide_to_size(0.01)
    pieces = []
    for low, high in (([0.0, 0.0], [0.097, 0.2]), ([0.103, 0.0], [0.2, 0.2]), ([0.09, 0.0], [0.11, 0.04]),
                      ([0.09, 0.16], [0.11, 0.2])):  # two halves, joined above and below the slit
        pieces.append(trimesh.creation.box(bounds=[[*low, -0.001], [*high, 0.001]]).subdivide_to_size(0.004))
    torn = trimesh.util.concatenate(pieces)
    shell, shell_faces = worn.closed_shell(np.asarray(torn.vertices), np.asarray(torn.faces))
    outer, _ = worn.outer_side(shell, shell_faces, [np.asarray(skin.vertices)], np.asarray(skin.faces))
    points, faces = worn.main_cloth(*cloth_mesh.tidy(shell, shell_faces[outer]), least=0.01)
    return [int(len(np.unique(cloth_mesh.pieces_of(faces, len(points))))), len(cloth_mesh.rims(faces))]


def worn_shell_grid_fixed():
    """[a garment's closed shell round a ball is the same whether or not another piece reaches 1.3 mm lower than a
    whole voxel under it: the grid is fixed in the body's frame, not set by the lowest sample]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.05)
    alone = worn.closed_shell(np.asarray(ball.vertices), np.asarray(ball.faces))[0]
    low = np.array([[0.0, -0.3013, 0.0], [0.01, -0.3013, 0.0], [0.0, -0.3013, 0.01]])
    points = np.concatenate([ball.vertices, low])
    faces = np.concatenate([ball.faces, [[len(ball.vertices), len(ball.vertices) + 1, len(ball.vertices) + 2]]])
    joined = worn.closed_shell(points, faces)[0]
    near = joined[joined[:, 1] > -0.1]
    return bool(len(near) == len(alone) and cKDTree(alone).query(near)[0].max() < 1e-6)  # marching cubes works in float32


def layered_tucked():
    """[a tee's hem 9 cm under the top of jeans worn over it, reaching to the floor, is tucked; under a scarf hanging
    only on the chest it is not; nor under jeans whose top stands 3 mm over it]."""
    return [layered.tucked(0.96, [(0.1, 1.05)], 0.005), layered.tucked(0.96, [(1.1, 1.4)], 0.005),
            layered.tucked(0.96, [(0.1, 0.963)], 0.005)]


def worn_under_hold():
    """[an inner cloth's point under the outer cloth is held by the outer cloth's weights, one 20 cm past its edge by
    its own, each summing to one; with the hold's reach under the gap between them, by its own]."""
    skin = trimesh.creation.box(extents=[0.6, 0.2, 0.2])
    skin.apply_translation([0.2, 0.05, -0.1])
    skin = skin.subdivide_to_size(0.01)
    outer = np.array([[-0.05, -0.05, 0.02], [0.1, -0.05, 0.02], [0.1, 0.15, 0.02], [-0.05, 0.15, 0.02]])
    outer_faces = np.array([[0, 1, 2], [0, 2, 3]])
    inner, inner_faces = flat_grid(count=11, step=0.04)
    inner = inner * [1.0, 0.25, 0.0] + [0.0, 0.0, 0.01]  # 40 cm along x, under the outer cloth to x 0.1
    own = np.tile([1.0, 0.0], (len(inner), 1))
    weights, _ = worn.under_hold(inner, inner_faces, own, np.zeros(len(inner), bool), outer, outer_faces,
                                 np.tile([0.0, 1.0], (4, 1)), np.asarray(skin.vertices), np.asarray(skin.faces))
    under, past = np.argmin(np.abs(inner[:, 0] - 0.04)), np.argmin(np.abs(inner[:, 0] - 0.36))
    near, _ = worn.under_hold(inner, inner_faces, own, np.zeros(len(inner), bool), outer, outer_faces,
                              np.tile([0.0, 1.0], (4, 1)), np.asarray(skin.vertices), np.asarray(skin.faces),
                              reach=0.005)
    return [weights[under].round(3).tolist(), weights[past].round(3).tolist(),
            bool(np.allclose(weights.sum(axis=1), 1.0)), near[under].round(3).tolist()]


def worn_drawn_depth():
    """[a sim sheet on a model's outer wall, its inner wall 3 mm under on one half and a lining 8 mm under on the
    other: the drawn depth read 3 and 8 mm (to half a millimetre) away from where they meet; a point past the model's
    edge takes its neighbours' depth]."""
    points, faces = flat_grid(count=21, step=0.005)
    walls = []
    for depth, low, high in ((0.0, 0.0, 0.1), (-0.003, 0.0, 0.05), (-0.003, 0.05, 0.1), (-0.008, 0.05, 0.1)):
        wall = trimesh.creation.box(bounds=[[-0.01, low, depth - 0.0001], [0.09, high, depth + 0.0001]])
        walls.append(wall)
    model = trimesh.util.concatenate(walls)
    depth = worn.drawn_depth(points, faces, np.asarray(model.vertices), np.asarray(model.faces))
    thin, lined = (points[:, 1] < 0.03) & (points[:, 0] < 0.08), (points[:, 1] > 0.07) & (points[:, 0] < 0.08)
    past = points[:, 0] > 0.095
    return [bool(np.all(np.abs(depth[thin] - 0.003) < 0.0005)), bool(np.all(np.abs(depth[lined] - 0.008) < 0.0005)),
            bool(np.all(depth[past & thin] > 0.002))]


def worn_drawn_out():
    """[a model lying on a flat sim sheet, the sheet's drawn depth 3 mm on one half and 8 mm on the other: its points
    are moved 3 and 8 mm out along the sheet's normal, nothing across]."""
    points, faces = flat_grid(count=11, step=0.01)
    depth = np.where(points[:, 0] < 0.05, 0.003, 0.008)
    model = np.array([[0.02, 0.05, -0.002], [0.08, 0.05, -0.002]])
    moved = worn.drawn_out(model, points, faces, depth)
    return [np.round(moved[:, 2] - model[:, 2], 4).tolist(), bool(np.allclose(moved[:, :2], model[:, :2]))]


def worn_cuff_whole():
    """[a sleeve running 10 cm past the wrist ends 1 cm past it with its last 7 cm (its cuff) moved whole, the points'
    spacing there kept; with no cuff band the end's spacing is pressed]."""
    names = ["LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.2, 1.4, 0], [0.5, 1.4, 0], [0.75, 1.4, 0], [-0.2, 1.4, 0], [-0.5, 1.4, 0], [-0.75, 1.4, 0]]
    skin = np.array([[x, 1.4, 0.0] for x in np.linspace(0.2, 0.85, 40)])
    weights = np.zeros((len(skin), len(names)))
    weights[:, 1] = 1.0
    sleeve = np.array([[x, 1.45, 0.0] for x in np.linspace(0.25, 0.85, 61)])
    band = sleeve[:, 0] > 0.78 - 1e-9
    made, _ = worn.sleeves_to_wrists(sleeve, skin, np.zeros((0, 3), int), weights, joints, names, past=0.01)
    pressed, _ = worn.sleeves_to_wrists(sleeve, skin, np.zeros((0, 3), int), weights, joints, names, past=0.01,
                                        cuff=0.0)
    return [round(float(made[:, 0].max()), 3), bool(np.allclose(np.diff(made[band, 0]), 0.01)),
            bool(np.all(np.diff(pressed[band, 0]) < 0.009))]


def worn_skin_covered():
    """[an arm's skin 5 cm round under a sleeve 7 cm round from 10 cm under its middle to 15 cm over it: the skin at
    its middle is left undrawn, 2 cm inside the sleeve's end (beside the bare skin) and past the sleeve it is drawn,
    and with the sleeve out of reach the middle is drawn too]."""
    skin = trimesh.creation.cylinder(radius=0.05, height=0.4, sections=24).subdivide_to_size(0.01)
    sleeve = trimesh.creation.cylinder(radius=0.07, height=0.25, sections=24).subdivide_to_size(0.01)
    sleeve.apply_translation([0.0, 0.0, 0.025])
    side = np.abs(sleeve.face_normals[:, 2]) < 0.5  # the tube without its caps
    tube = (np.asarray(sleeve.vertices), np.asarray(sleeve.faces)[side])
    points = np.asarray(skin.vertices)
    places = [np.argmin(np.linalg.norm(points - [0.05, 0.0, height], axis=1)) for height in (0.0, 0.13, -0.18)]
    hidden = worn.skin_covered(points, np.asarray(skin.faces), [tube])
    short = worn.skin_covered(points, np.asarray(skin.faces), [tube], reach=0.01)
    return [bool(hidden[place]) for place in places] + [bool(short[places[0]])]


def worn_over_collar():
    """[a hood's points lying out over the garment over it round a neck joint: behind (within 20 degrees) its drape
    from 10 cm under the joint to 10 cm over it, at its sides (40 to 80 degrees) its fold from 5 to 10 cm over the
    joint and its foot at 2 cm (`worn.over_collar`): the lowest kept behind and at the sides and the highest left in
    behind (m over the joint). The hood lies out from its own fold less 2 cm: laid out down to the drape's foot 8 cm
    under the joint, b's hood crossed his jacket's back and shoulders at 393 places (#223 12-16); laid out from the
    joint up all round, its foot at his shoulders went out through his jacket's standing collar and his hoodie's fit
    turned 435 faces over, the carry's 106 (#223 12-18)]."""
    def ring(heights, low, high):
        return np.array([[0.15 * np.sin(np.radians(angle)), height, -0.15 * np.cos(np.radians(angle))]
                         for angle in np.arange(low, high + 1.0, 5.0) for height in heights])
    behind = ring(np.round(np.arange(-0.1, 0.101, 0.01), 3), -20.0, 20.0)
    sides = np.concatenate([ring(np.round(np.r_[0.02, np.arange(0.05, 0.101, 0.005)], 3), low, low + 40.0)
                            for low in (-80.0, 40.0)])
    hood = np.concatenate([behind, sides])
    kept = worn.over_collar(hood, np.ones(len(hood), bool), np.zeros(3))
    height, back = hood[:, 1], np.arange(len(hood)) < len(behind)
    return [round(float(height[kept & back].min()), 3), round(float(height[kept & ~back].min()), 3),
            round(float(height[~kept & back].max(initial=-1.0)), 3)]


def worn_main_cloth():
    """[of a 30 cm cloth and a 2 cm flap beside it, the cloth is kept, renumbered, and the flap dropped]."""
    cloth, cloth_faces = flat_grid(count=7, step=0.05)
    flap, flap_faces = flat_grid(count=3, step=0.01)
    points = np.concatenate([cloth, flap + [1.0, 0.0, 0.0]])
    faces = np.concatenate([cloth_faces, flap_faces + len(cloth)])
    kept, kept_faces = worn.main_cloth(points, faces)
    return [len(kept), len(kept_faces), int(kept_faces.max())]


def worn_hem_target():
    """[each leg's hem over the floor as the full-person model wears it: 5 cm over its sole on a leg as long as the
    body's, 7.5 cm on a model leg two thirds the body's; the drawn shoes' tops; none without drawn shoes]."""
    joints, names = leg_rig()
    skin = np.array([[side * 0.1, y, 0.0] for side in (1, -1) for y in np.linspace(0.0, 0.9, 10)])
    person = np.array([[0.1, 0.0, 0.0], [0.1, 1.5, 0.0], [-0.1, 0.3, 0.0], [-0.1, 1.5, 0.0]])
    garment = np.array([[0.1, 0.05, 0.0], [0.1, 0.9, 0.0], [-0.1, 0.35, 0.0], [-0.1, 0.9, 0.0]])
    found = worn.hem_target(person, garment, skin, joints, names)
    body = {"bind": skin, "joints": joints, "shoe/bind": np.array([[0.1, 0.12, 0.05], [-0.1, 0.15, 0.05]])}
    return [round(found["Left"], 3), round(found["Right"], 3), worn.shoe_tops(body, names),
            worn.shoe_tops({"bind": skin, "joints": joints}, names)]


def worn_hem_on_shoe():
    """[a hem patch run into a low shoe's toe is laid up on its top, never through its sole; one run into its side wall
    goes out sideways at its own height; none moves without a drawn shoe]."""
    shoe = trimesh.creation.box(extents=[0.1, 0.04, 0.24])
    shoe.apply_translation([0.0, 0.02, 0.0])
    body = {"shoe/bind": np.asarray(shoe.vertices), "shoe/faces": np.asarray(shoe.faces)}
    grid, faces = flat_grid(count=5, step=0.005)
    toe = np.c_[grid[:, 0] - 0.01, np.full(len(grid), 0.01), grid[:, 1] + 0.05]
    side = np.c_[np.full(len(grid), 0.047), grid[:, 0] + 0.01, grid[:, 1] - 0.01]
    laid, sideways = worn.off_shoes(toe, body)[0], worn.off_shoes(side, body)[0]
    return [bool(laid[:, 1].min() > 0.04), bool(sideways[:, 0].min() > 0.05 and np.allclose(sideways[:, 1], side[:, 1])),
            worn.off_shoes(toe, {})[1]]


def worn_born_apart():
    """[the inner sheet's highest start, the outer sheet's lowest (a sheet tilted through the inner one laid wholly
    over it), the inner sheet's `over` point laid over the outer sheet, every point kept over its own place on the skin,
    set between the skin's points]."""
    skin, skin_faces = flat_grid(count=11, step=0.01)
    sheet, faces = flat_grid(count=5, step=0.01)
    sheet = sheet + [0.0325, 0.0325, 0.02]
    tilted = sheet.copy()
    tilted[:, 2] = 0.01 + 0.5 * (tilted[:, 0] - 0.0325)
    over = np.zeros(len(sheet), bool)
    over[12] = True
    starts = worn.born_apart(skin, skin_faces, [{"points": sheet, "standoff": np.full(len(sheet), 0.0005), "over": over},
                                                {"points": tilted, "standoff": np.full(len(sheet), 0.0005)}], 0.5)
    return [round(float(starts[0][~over, 2].max()), 4), round(float(starts[1][:, 2].min()), 4),
            bool(starts[0][12, 2] > starts[1][:, 2].max()),
            bool(np.abs(starts[0][:, :2] - sheet[:, :2]).max() < 1e-9 and np.abs(starts[1][:, :2] - tilted[:, :2]).max()
                 < 1e-9)]


def worn_fit_inputs():
    """[the twill's standoff half its 0.70 mm, the puffer shell's its 0.03 mm and the 2 mm loft; an inner point 2 mm
    out through the outer sheet untrusted, one 1 cm under it trusted, one 2 mm out but lying over it (a hood) trusted,
    one 5 cm out past the reach trusted; the fit's body the skin's 3 points and the shoe's 3, the trust passed on, a
    start passed on where one is given]."""
    outer, faces = flat_grid(count=11, step=0.01)
    inner = np.array([[0.05, 0.05, 0.002], [0.05, 0.05, -0.01], [0.04, 0.04, 0.002], [0.05, 0.05, 0.05]])
    made = [{"name": "tee", "points": inner, "faces": np.array([[0, 1, 2], [1, 2, 3]]),
             "over": np.array([False, False, True, False])}, {"name": "coat", "points": outer, "faces": faces}]
    trusted = worn.wall_trusted(made, [(made[0], made[1])])
    made[0].update(trusted=trusted["tee"], standoff=worn.standoff_of("twill", 4), wall=(inner, made[0]["faces"]))
    made[1].update(trusted=trusted["coat"], standoff=worn.standoff_of("puffer_shell", len(outer)), wall=(outer, faces))
    body = {"bind": np.eye(3), "faces": np.array([[0, 1, 2]]), "shoe/bind": np.eye(3) + 1.0,
            "shoe/faces": np.array([[0, 2, 1]])}
    made[0]["start"] = inner + [0.0, 0.0, 0.01]
    inputs = worn.fit_inputs(body, made)
    return [round(float(made[0]["standoff"][0]), 5), round(float(made[1]["standoff"][0]), 6),
            trusted["tee"].tolist(), bool(trusted["coat"].all()), len(inputs["body_points"]),
            inputs["body_faces"].tolist(), inputs["tee_data"].tolist(), sorted(k for k in inputs if k.endswith("_start"))]


def leg_tubes(radius, low=0.02, high=0.6, step=0.02, around=16):
    """Two open trouser-leg tubes of `radius` round x = +-0.1 from `low` to `high`: (points, faces, rows of y)."""
    rows = np.arange(low, high + 1e-9, step)
    points, faces = [], []
    for side in (0.1, -0.1):
        first = len(points)
        points += [[side + radius * np.cos(angle), y, radius * np.sin(angle)] for y in rows
                   for angle in np.linspace(0, 2 * np.pi, around, endpoint=False)]
        for row in range(len(rows) - 1):
            for column in range(around):
                a, b = first + row * around + column, first + row * around + (column + 1) % around
                faces += [[a, b, a + around], [b, b + around, a + around]]
    return np.array(points), np.array(faces), rows


def worn_legs_ended():
    """[a trouser leg holed round its ankle (8 to 10 cm, bridged at two places) over a band down to 2 cm ends at the
    holes' top, both legs, nothing under it, one piece a leg; a leg with its hem alone is kept whole]."""
    joints, names = leg_rig()
    skin = np.array([[side * 0.1, y, 0.0] for side in (1, -1) for y in np.linspace(0.0, 0.9, 10)])
    points, faces, rows = leg_tubes(0.06)
    row_of = np.round((points[faces, 1].min(axis=1) - rows[0]) / 0.02).astype(int)
    column = (faces.min(axis=1) % 16)
    holed = faces[~((row_of == 3) & ~np.isin(column, [0, 8]))]
    ended, ended_faces, found = worn.legs_ended(points, holed, skin, joints, names)
    whole = worn.legs_ended(points, faces, skin, joints, names)
    return [found, round(float(ended[:, 1].min()), 3), len(np.unique(cloth_mesh.pieces_of(ended_faces, len(ended)))),
            len(whole[1]) == len(faces) and whole[2] == {}]


def worn_hems_over_shoes():
    """[a leg 38 cm round laid 2 cm over the floor round a shoe 68 cm round under 8 cm, a shaft 31 cm round over it,
    is raised to stand on the shoe's foot (8 to 9 cm); one 75 cm round keeps its 2 cm; nothing without drawn shoes]."""
    joints, names = leg_rig()
    skin = np.array([[side * 0.1, y, 0.0] for side in (1, -1) for y in np.linspace(0.0, 0.9, 10)])
    parts = []
    for side in (0.1, -0.1):
        foot = trimesh.creation.box(extents=[0.1, 0.08, 0.24])
        foot.apply_translation([side, 0.04, 0.0])
        shaft = trimesh.creation.cylinder(radius=0.05, height=0.1)
        shaft.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        shaft.apply_translation([side, 0.13, 0.0])
        parts += [foot, shaft]
    shoe = trimesh.util.concatenate(parts)
    body = {"bind": skin, "joints": joints, "shoe/bind": np.asarray(shoe.vertices), "shoe/faces": np.asarray(shoe.faces)}
    narrow, narrow_faces, _ = leg_tubes(0.06)
    wide, wide_faces, _ = leg_tubes(0.12)
    raised = worn.hems_over_shoes({"Left": 0.02, "Right": 0.02}, narrow, narrow_faces, body, names)[0]
    kept = worn.hems_over_shoes({"Left": 0.02, "Right": 0.02}, wide, wide_faces, body, names)[0]
    bare = worn.hems_over_shoes({"Left": 0.02}, narrow, narrow_faces, {"bind": skin, "joints": joints}, names)
    return [bool(0.079 <= raised["Left"] <= 0.09 and 0.079 <= raised["Right"] <= 0.09), kept, bare]


def layered_legs_let_down():
    """[a pair of trouser legs cut at a boot's top (18 cm; drawn to 2 cm, `whole`) let down round a shoe 68 cm round
    under 8 cm and 31 cm round its shaft: legs 50 cm round stand on the shoe's foot, not at the drawn 2 cm (cm, both
    legs), a leg's hip unmoved; legs 75 cm round go down to 2 cm; a leg drawn as two walls 35 cm round each stands
    on the foot too; nothing moves without drawn shoes].
    Breaks (2026-12-17, each seen red, reverted): the legs lowered to `worn.hem_target` alone (both 2 cm, into the
    shoe); the round read by length off the hem's rim, not the convex girth (every leg held at 8 cm)."""
    joints, names = leg_rig()
    skin = np.array([[side * 0.1, y, 0.0] for side in (1, -1) for y in np.linspace(0.0, 0.9, 46)])
    weights = np.zeros((len(skin), len(names)))
    weights[:46, 1], weights[46:, 5] = 1.0, 1.0
    parts = []
    for side in (0.1, -0.1):
        foot = trimesh.creation.box(extents=[0.1, 0.08, 0.24])
        foot.apply_translation([side, 0.04, 0.0])
        shaft = trimesh.creation.cylinder(radius=0.05, height=0.1)
        shaft.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        shaft.apply_translation([side, 0.13, 0.0])
        parts += [foot, shaft]
    shoe = trimesh.util.concatenate(parts)
    body = {"bind": skin, "joints": joints, "weights": weights, "shoe/bind": np.asarray(shoe.vertices),
            "shoe/faces": np.asarray(shoe.faces)}

    def let_down(radii, given=body):
        whole, cut, faces = [], [], []
        for radius in radii:
            drawn = leg_tubes(radius)[0]
            points, tube_faces, _ = leg_tubes(radius, low=0.18)
            faces.append(tube_faces + sum(len(part) for part in cut))
            whole.append(drawn)
            cut.append(points)
        cut, faces = np.concatenate(cut), np.concatenate(faces)
        moved, found = layered.legs_let_down(cut, faces, np.concatenate(whole), given, skin, joints, names)
        return moved, found, cut

    narrow, found, cut = let_down([0.08])
    wide = let_down([0.12])[0]
    walls = let_down([0.055, 0.057])[0]
    bare = let_down([0.08], {"bind": skin, "joints": joints, "weights": weights})
    hip = cut[:, 1] >= 0.9 - 1e-9
    return [[round(float(found["hems"][side][1]) * 100, 1) for side in ("Left", "Right")],
            bool(np.allclose(narrow[hip], cut[hip])), round(float(wide[:, 1].min()) * 100, 1),
            round(float(walls[:, 1].min()) * 100, 1), bool(np.array_equal(bare[0], cut)) and bare[1] == {}]


def worn_legs_lengthened():
    """[a trouser leg reaching 5 cm under the floor is shortened to stand 3 cm over it: its points under 10 cm over the
    knee moved up whole (the knee's slack and the hem's shape kept), its length taken out between there and the hip,
    nothing at the hip moved, nothing moved sideways]."""
    names = ["LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "RightLeg", "RightShin", "RightFoot", "RightToeBase"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0.1, 0.9, 0], [0.1, 0.5, 0], [0.1, 0.08, 0], [0.1, 0.02, 0.1],
                        [-0.1, 0.9, 0], [-0.1, 0.5, 0], [-0.1, 0.08, 0], [-0.1, 0.02, 0.1]]
    skin = np.array([[side * 0.1, y, 0.0] for side in (1, -1) for y in np.linspace(0.0, 0.9, 46)])
    weights = np.zeros((len(skin), len(names)))
    weights[:46, 1], weights[46:, 5] = 1.0, 1.0
    leg = np.array([[0.1 + 0.06 * np.cos(angle), y, 0.06 * np.sin(angle)] for y in np.linspace(-0.05, 0.9, 20)
                    for angle in np.linspace(0, 2 * np.pi, 8, endpoint=False)])
    made, found = worn.legs_lengthened(leg, skin, weights, joints, names, {"Left": 0.03, "Right": 0.03})
    under = leg[:, 1] < 0.5 + worn.HEM_KEPT_OVER_KNEE_M - 1e-9
    return [round(float(made[:, 1].min()), 3), bool(np.allclose(made[under, 1] - leg[under, 1], 0.08)),
            bool(np.allclose(made[leg[:, 1] >= 0.9], leg[leg[:, 1] >= 0.9])),
            bool(np.allclose(made[:, [0, 2]], leg[:, [0, 2]])), found["Left"]]


def worn_sleeved():
    """[a cloth round both arms has sleeves; one round the trunk and legs alone, or round one arm, has none]."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0, 1.0, 0], [0.2, 1.4, 0], [0.45, 1.2, 0], [0.7, 1.0, 0], [-0.2, 1.4, 0], [-0.45, 1.2, 0],
                        [-0.7, 1.0, 0]]
    arms = [[side * x, 1.4 - 0.8 * (x - 0.2), 0.0] for side in (1, -1) for x in np.linspace(0.2, 0.7, 30)]
    trunk = [[x, y, 0.0] for x in np.linspace(-0.15, 0.15, 7) for y in np.linspace(0.2, 1.3, 30)]
    skin = np.array(arms + trunk)
    weights = np.zeros((len(skin), len(names)))
    weights[:30, 2], weights[30:60, 5], weights[60:, 0] = 1.0, 1.0, 1.0
    sleeves = skin[:60] + [0.0, 0.0, 0.03]
    legs = skin[60:] + [0.0, 0.0, 0.03]
    return [worn.covers_arms(np.r_[sleeves, legs], skin, weights, names, joints),
            worn.covers_arms(legs, skin, weights, names, joints),
            worn.covers_arms(np.r_[sleeves[:30], legs], skin, weights, names, joints)]


def worn_held_trousers():
    """[trousers 40 cm from waist to knee, reaching no shoulder: tethered 1.5 cm at the waistband, their longest, 3
    cm, 40 cm down]."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0, 1.0, 0], [0.2, 1.4, 0], [0.4, 1.3, 0], [0.6, 1.2, 0], [-0.2, 1.4, 0], [-0.4, 1.3, 0],
                        [-0.6, 1.2, 0]]
    cloth, faces = flat_grid(count=41, step=0.01)
    cloth = cloth + [-0.2, 0.6, 0.1]  # y from 0.6 up to 1.0
    skin = cloth - [0.0, 0.0, 0.1]
    weights = np.zeros((len(skin), len(names)))
    weights[:, 0] = 1.0
    _, tether = worn.held(cloth, faces, skin, np.zeros((0, 3), int), weights, joints, names, "trousers")
    top, hem = (np.argmin(np.abs(cloth[:, 1] - level) + np.abs(cloth[:, 0])) for level in (1.0, 0.6))
    return [round(float(tether[top]), 3), round(float(tether[hem]), 3)]


def shoes_laid():
    """[a toy shoe (its heel's end standing higher) turned 30 degrees about up and drawn heel first: laid toe ahead on
    +x, 0.3 m long, its sole at nought]."""
    along = np.linspace(0.0, 0.3, 31)
    sole = [[x, 0.0, z] for x in along for z in (-0.05, 0.05)]
    top = [[x, 0.06 + (0.06 if x < 0.08 else 0.0), z] for x in along for z in (-0.05, 0.05)]
    shoe = np.array(sole + top)
    turn = trimesh.transformations.rotation_matrix(np.radians(30.0), [0, 1, 0])[:3, :3]
    given = shoe @ turn.T * 2.0 + [1.0, 3.0, -2.0]
    rotation, scale, shift = shoes.oriented(given, 0.3)
    laid = given @ rotation.T * scale + shift
    heel = laid[np.argmax(laid[:, 1])]
    return [round(float(np.ptp(laid[:, 0])), 3), round(float(laid[:, 1].min()), 3), bool(heel[0] < 0.1)]


def shoes_skinned():
    """[a drawn shoe point keeps its four heaviest joints, its shares summing to one: the foot's and the toes' at the
    ball]."""
    weights = np.array([[0.05, 0.5, 0.3, 0.1, 0.05], [0.0, 0.0, 1.0, 0.0, 0.0]])
    joints, shares = shoes.strongest(weights)
    return [sorted(joints[0].tolist()), shares.sum(axis=1).round(4).tolist(), int(joints[1, 0])]


def shoes_in_body():
    """[each drawn shoe's points moved as its joint moved from its bind, the right shoe's faces after the left's
    points, the body's frames all kept]: two boxes as drawn shoes, the left on a foot joint bound at x 0.2 and moved 0.1
    on x at frame 2, the right on the other joint, never moved (`shoes.in_body`)."""
    import tempfile
    folder = pathlib.Path(tempfile.mkdtemp())
    binds = np.stack([np.eye(4), np.eye(4)])
    binds[0, 0, 3] = 0.2
    worlds = np.repeat(binds[None], 3, axis=0)
    worlds[2, 0, 0, 3] += 0.1
    for side, joint in (("left", 0), ("right", 1)):
        box = trimesh.creation.box((0.1, 0.1, 0.3))
        box.export(folder / f"shoe_{side}_render.glb")
        np.savez(folder / f"shoe_{side}_skin.npz", points=np.asarray(box.vertices, np.float32),
                 joints=np.full((len(box.vertices), 4), joint, np.int16),
                 shares=np.tile(np.float32([1.0, 0.0, 0.0, 0.0]), (len(box.vertices), 1)))
    found = shoes.in_body(folder, {"worlds": worlds, "joints": binds}, count=12)
    count = len(found["shoe/bind"]) // 2
    moved = found["shoe/frames"][2] - found["shoe/bind"]
    return [np.round(moved[:count].mean(axis=0), 4).tolist(), np.round(np.abs(moved[count:]).max(), 4).tolist(),
            int(found["shoe/faces"][len(found["shoe/faces"]) // 2:].min()) == count, found["shoe/frames"].shape[0]]


def projected_camera_fitted():
    """[a picture's camera found from its silhouette alone: its scale within 1% and its shift within 2 px of the
    camera that drew it]: a box 0.6 wide, 0.4 high and 0.2 deep seen turned 0.1 about its height (so the silhouette's
    box alone gives the wrong scale; the turn's sign the silhouette cannot tell), drawn as a silhouette, then fitted."""
    from scipy.ndimage import binary_closing, binary_fill_holes
    box = trimesh.creation.box((0.6, 0.4, 0.2))
    points = trimesh.sample.sample_surface(box, 60000, seed=0)[0]
    camera = {"scale": 500.0, "stretch": 1.0, "shift": [200.0, 160.0], "yaw": 0.1, "pitch": 0.0, "back": False}
    pixels = np.round(projected.pixels_of(points, camera)[0]).astype(int)
    garment = np.zeros((320, 400), bool)
    garment[pixels[:, 1], pixels[:, 0]] = True
    garment = binary_fill_holes(binary_closing(garment, iterations=2))
    found = projected.camera_fitted(points[::10], garment, back=False)
    return [bool(abs(found["scale"] / camera["scale"] - 1) < 0.01),
            bool(np.abs(np.subtract(found["shift"], camera["shift"])).max() < 2.0)]


def projected_toned_flat():
    """[the contrast a paint laid from its pictures (`projected.painted_written`, its glb read back) is toned at, the
    contrast a plain model's is, against a photo of a far wider spread]."""
    import tempfile
    from PIL import Image
    model = trimesh.creation.box()
    model.visual = trimesh.visual.TextureVisuals(uv=np.random.default_rng(0).random((len(model.vertices), 2)),
                                                 material=trimesh.visual.material.PBRMaterial(
                                                     baseColorTexture=Image.new("RGB", (8, 8))))
    narrow = np.array([[0.40, 0.40, 0.40], [0.45, 0.45, 0.45], [0.50, 0.50, 0.50]])
    photo = np.linspace(0.1, 0.9, 9)[:, None].repeat(3, axis=1)
    painted = projected.pictures_painted
    with tempfile.TemporaryDirectory() as folder:
        model.export(pathlib.Path(folder) / "plain.glb")
        projected.pictures_painted = lambda model, pictures, size: (np.full((8, 8, 3), 0.5), {})
        try:
            projected.painted_written(pathlib.Path(folder) / "plain.glb", [], pathlib.Path(folder) / "laid.glb", 8)
        finally:
            projected.pictures_painted = painted
        laid, plain = (trimesh.load(pathlib.Path(folder) / f"{name}.glb", force="mesh") for name in ("laid", "plain"))
        return [worn.toned_paint(narrow, np.ones(3, bool), photo, worn.contrast_most(model))[1]["contrast"]
                for model in (laid, plain)]


def projected_phase_found():
    """[the phase a check's seen texels show is found to a step: a tile with one dark column band and one dark row
    band, read at random grain spots at phase (0.5, 0.25), gives (0.5, 0.25) back]."""
    tile = np.full((32, 32, 3), 0.6)
    tile[:, 4:8] = 0.1
    tile[20:23, :] = 0.2
    spots = np.random.default_rng(1).uniform(0.0, 1.0, (4000, 2))
    repeat = np.array([0.09, 0.1])
    seen = projected.tile_read(tile, spots[:, 0], spots[:, 1], repeat, (0.5, 0.25)) @ projected.LUMINANCE
    return [float(value) for value in projected.phase_fitted(tile, spots[:, 0], spots[:, 1], repeat, seen)]


def shoes_lifted():
    """[a shoe fitted a centimetre under the floor is raised onto it (the foot's lowest where it was fitted), its bind
    points with it; one standing a centimetre over the floor stays]."""
    names = ["LeftShin", "LeftFoot", "LeftToeEnd", "RightShin", "RightFoot", "RightToeEnd"]
    places = [[0.1, 0.5, 0.0], [0.1, 0.08, 0.0], [0.1, 0.0, 0.18], [-0.1, 0.5, 0.0], [-0.1, 0.08, 0.0],
              [-0.1, 0.0, 0.18]]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = places
    foot = np.array([[side * x, y, z] for side in (1, -1) for x in (0.08, 0.12) for y in (0.0, 0.06)
                     for z in np.linspace(-0.05, 0.15, 11)])
    legs = {"names": np.array(names), "joints": joints, "worlds": np.repeat(joints[None], 2, axis=0),
            "frames": np.repeat(foot[None], 2, axis=0), "clip_start": 0, "bind": foot}
    model = np.array([[x, y, z] for x in (-0.06, 0.2) for y in (0.0, 0.1) for z in (-0.04, 0.04)])
    steps = np.array([-0.06, 0.2])
    found = []
    for under in (0.01, -0.01):
        frame = shoe_model.foot_frame(legs, "Left", 0)
        place = {"shift": np.array([-0.04, -0.08 - under, 0.0]), "scale": np.ones(3), "mirror": 1.0, "frame": frame}
        weights = np.zeros((len(model), len(names)))
        weights[:, 1] = 1.0
        made = {"place": place, "model": {"points": model, "top": (steps, np.array([0.1, 0.1]))},
                "weights": weights, "fit moves": np.repeat(np.eye(4)[None], len(names), axis=0)}
        lift = shoes.lifted(made, legs, "Left")
        found += [round(lift, 4), round(float(made["points"][:, 1].min()), 4)]
    return found


def worn_held():
    """[a jacket's cloth hanging 30 cm from his yoke: tethered 1.5 cm at the yoke, a quarter of its way down the cloth
    10 cm under it (2.5 cm), and the jacket's longest, 3 cm, at its hem 30 cm down; its weights the trunk's, summing to
    one]."""
    names = ["Chest", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[:, :3, 3] = [[0, 1.3, 0], [0.2, 1.4, 0], [0.4, 1.3, 0], [0.6, 1.2, 0], [-0.2, 1.4, 0], [-0.4, 1.3, 0],
                        [-0.6, 1.2, 0]]
    cloth, faces = flat_grid(count=31, step=0.01)
    cloth = cloth[:, [0, 1, 2]] + [-0.15, 1.08, 0.1]  # x across, y from 1.08 up to 1.38
    skin = cloth - [0.0, 0.0, 0.1]
    weights = np.zeros((len(skin), len(names)))
    weights[:, 0] = 1.0
    made, tether = worn.held(cloth, faces, skin, np.zeros((0, 3), int), weights, joints, names, "jacket")
    top, ten, hem = (np.argmin(np.abs(cloth[:, 1] - level) + np.abs(cloth[:, 0])) for level in (1.38, 1.24, 1.08))
    return [round(float(tether[top]), 3), round(float(tether[ten]), 3), round(float(tether[hem]), 3),
            bool(np.allclose(made.sum(axis=1), 1.0))]


def toy_hand():
    """A right hand hanging down (-y), its palm forward (+z), its thumb's tip forward of the palm: its joints, and two
    points on each finger's end bone (one on its back, one on its palm side, half along it) and one on its base,
    each held wholly by its joint."""
    joints = {"RightHand": np.zeros(3)}
    across = {"Index": 0.03, "Middle": 0.01, "Ring": -0.01, "Pinky": -0.03}
    for finger, x in across.items():
        for number, y in zip(("1", "2", "3", "4", "End"), (-0.02, -0.09, -0.135, -0.165, -0.19)):
            joints[f"RightHand{finger}{number}"] = np.array([x, y, 0.0])
    for number, place in zip(("1", "2", "3", "End"), ((0.03, -0.02, 0.01), (0.045, -0.05, 0.02),
                                                      (0.05, -0.07, 0.03), (0.05, -0.09, 0.04))):
        joints[f"RightHandThumb{number}"] = np.array(place)
    points, weights = [], {}
    for finger in across:
        names = hands.chain("Right", finger)
        middle = (joints[names[3]] + joints[names[4]]) / 2
        for place, name in ((middle + [0.0, 0.0, -0.008], names[3]), (middle + [0.0, 0.0, 0.008], names[3]),
                            (joints[names[0]], names[0])):
            weights.setdefault(name, []).append(len(points))
            points.append(place)
    held = {name: np.isin(np.arange(len(points)), numbers).astype(float) for name, numbers in weights.items()}
    return np.array(points), joints, held


def hands_curled():
    """The back of the toy hand's z, its index and little fingers' tips' moves forward, and how far its index's
    base in the palm moved."""
    points, joints, weights = toy_hand()
    moves = hands.bends(joints, "Right")
    moved = hands.curled(points, weights, moves) - points
    return [round(float(hands.back_of(joints, "Right")[2]), 2), bool(moved[0, 2] > 0.005),
            bool(moved[9, 2] > moved[0, 2] and moved[9, 1] > moved[0, 1] > 0.0), round(float(abs(moved[2]).max()), 6)]


def hands_relaxed():
    """The toy hand with its index's knuckle in the palm bent 12 degrees back (SOMA's own index stood so): the least
    bend over every finger's knuckles over 15 degrees, the index's least at least 20, and the thumb's tip brought
    under 0.7 of its distance to the index's middle bone (the toy thumb is too short to reach it)."""
    points, joints, weights = toy_hand()
    joints = dict(joints)
    base = joints["RightHandIndex2"]
    back_turn = hands.turn_about(np.array([1.0, 0.0, 0.0]), 12.0, base)
    for name in hands.chain("Right", "Index")[2:]:
        joints[name] = (back_turn @ np.r_[joints[name], 1.0])[:3]
    moves = hands.bends(joints, "Right")
    bent = {name: (move @ np.r_[joints[name], 1.0])[:3] for name, move in moves.items()}
    back = hands.back_of(joints, "Right")
    least = {}
    for finger in hands.FINGERS[1:]:
        names = hands.chain("Right", finger)
        axis = np.cross(back, joints[names[-1]] - joints[names[1]])
        axis /= np.linalg.norm(axis)
        bones = [bent[names[number + 1]] - bent[names[number]] for number in range(len(names) - 1)]
        flat = [bone - (bone @ axis) * axis for bone in bones]
        least[finger] = min(hands.flexion(flat[number] / np.linalg.norm(flat[number]), bones[number + 1], axis)
                            for number in range(len(bones) - 1))
    index = hands.chain("Right", "Index")

    def gap(places):
        middle = (places[index[2]] + places[index[3]]) / 2
        return float(np.linalg.norm(places["RightHandThumbEnd"] - middle))
    return [bool(min(least.values()) > 15.0), bool(least["Index"] >= 20.0),
            bool(gap(bent) < 0.7 * gap(joints))]


def hands_fielded():
    """The toy index's end bone points' fields unbent: (its place along the end bone, which way it faces) on its
    back and on its palm side."""
    points, joints, weights = toy_hand()
    moves = {name: np.eye(4) for name in weights}
    numbers, first, _ = hands.fields(points, weights, joints, moves, ("Right",))
    rows = {int(number): row for number, row in zip(numbers, first)}
    return [[round(float(rows[number][0]), 2), round(float(rows[number][1]), 1)] for number in (0, 1)]


def toy_arms(webbed=False, ease_m=0.025, metres_px=0.005, side_m=0.0):
    """A mannequin's front silhouette (a trunk 38 cm wide, both arms 45 degrees out from shoulder joints at 1.42 m
    inside it) and a garment's
    over it (the mannequin grown by `ease_m`; webbed: the gap under each arm filled some 15 cm down; its side hanging
    `side_m` further off the trunk from 1.30 m down, a boxy jacket's), at `metres_px`: (garment, body, places, top m)."""
    from PIL import Image, ImageDraw
    from scipy import ndimage
    top, width, height = 1.7, 1.6, 1.0
    size = (int(width / metres_px), int(height / metres_px))

    def px(x, y):
        return ((x + width / 2) / metres_px, (top - y) / metres_px)

    picture = Image.new("L", size, 0)
    draw = ImageDraw.Draw(picture)
    draw.rectangle([px(-0.19, 1.47), px(0.19, 0.8)], fill=255)  # the shoulder joints inside the trunk, as SOMA's
    for side in (1, -1):
        shoulder = np.array([side * 0.17, 1.42])
        hand = shoulder + 0.6 * np.array([side * np.sin(np.radians(45)), -np.cos(np.radians(45))])
        draw.line([px(*shoulder), px(*hand)], fill=255, width=int(0.09 / metres_px))
    body_mask = np.asarray(picture) > 0
    garment = ndimage.binary_dilation(body_mask, iterations=int(ease_m / metres_px))
    if side_m:
        boxy = Image.new("L", size, 0)
        ImageDraw.Draw(boxy).rectangle([px(-0.19 - ease_m - side_m, 1.30), px(0.19 + ease_m + side_m, 0.8)], fill=255)
        garment = garment | (np.asarray(boxy) > 0)
    if webbed:
        web = Image.new("L", size, 0)
        for side in (1, -1):
            ImageDraw.Draw(web).polygon([px(side * 0.19, 1.40), px(side * 0.36, 1.18), px(side * 0.19, 1.18)], fill=255)
        garment = garment | (np.asarray(web) > 0)
    places = {"Left": list(px(0.17, 1.42)), "Right": list(px(-0.17, 1.42)), "centre": list(px(0.0, 1.0))}
    return garment, body_mask, places, top


def mannequin_arms():
    """Each upper arm of a toy skeleton bound 12 and 20 degrees out ends 45 degrees from straight down."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    for side, sign, bind in (("Left", 1.0, 12.0), ("Right", -1.0, 20.0)):
        shoulder = np.array([sign * 0.18, 1.42, 0.0])
        down = np.array([sign * np.sin(np.radians(bind)), -np.cos(np.radians(bind)), 0.0])
        for share, bone in zip((0.0, 0.3, 0.55), ("Arm", "ForeArm", "Hand")):
            joints[names.index(side + bone)][:3, 3] = shoulder + share * down
    posed = mannequin.posed_joints(joints, names)
    return [round(mannequin.upper_arm_deg(posed, names, side), 1) for side in ("Left", "Right")]


def mannequin_gap_gated():
    """The free picture gate and the model gate on a clean 45-degree garment, on one whose side hangs 5 cm off the
    trunk (the boxy jacket's, parting cleanly at its own side line) and on one webbed under the arms: (each one's gap
    and model gates passed)."""
    found = []
    for webbed, side_m in ((False, 0.0), (False, 0.05), (True, 0.0)):
        garment, body_mask, places, top = toy_arms(webbed, side_m=side_m)
        new = dict(mannequin.measures(garment, body_mask, places, 0.005, top, "jacket"), laid_overlap=1.0)
        old = dict(new, floor_m=0.0, wrist_m={"Left": 0.55, "Right": 0.55})
        gates = mannequin.picture_gates(new, old, 0.0, "jacket")
        gates.update(mannequin.model_gate_of(new, "jacket"))
        found.append(all(value for key, value in gates.items() if "angle" not in key and "fit" not in key))
    return found


def mannequin_sleeve_fit():
    """The sleeve-length gate (`fit_off`) against an old sleeve 0.69 m from the shoulder joint (the photo's, to the
    knuckles) and a wrist 0.55 m out: a long sleeve drawn to the wrist as asked, one 4 cm short of the fit's goal
    (wrist and SLEEVE_PAST_M), one 8 cm past the old; a tee's short sleeve at the old's length and 6 cm past it:
    (each within FIT_M)."""
    old = {"hem_m": 1.0, "floor_m": 0.0, "wrist_m": {"Left": 0.55, "Right": 0.55},
           "Left": {"sleeve_m": 0.69}, "Right": {"sleeve_m": 0.69}}
    found = []
    for item, drawn in (("hoodie", 0.6), ("hoodie", 0.535), ("hoodie", 0.77), ("tee", 0.69), ("tee", 0.75)):
        new = {"hem_m": 1.0, "Left": {"sleeve_m": drawn}, "Right": {"sleeve_m": drawn}}
        found.append(all(value <= mannequin.FIT_M for value in mannequin.fit_off(new, old, item).values()))
    return found


def mannequin_unseen():
    """Toy photos (400 x 300 px): a's tee seen as a strip between her open jacket's fronts, its hem tucked under her
    jeans; c's roll-neck between her coat's fronts, its hem hanging free over her trousers (worn under it); the tee
    with nothing over it. Then the gates on a tee whose hem and sleeves lie 15, 11.5 and 9.5 cm off its old model (all
    hidden) and on a roll-neck whose hem lies 8.6 cm off (seen): (each photo's unseen parts, the tee passes, the
    roll-neck's hem gate passes)."""
    def cloth(*boxes):
        mask = np.zeros((400, 300), bool)
        for top, bottom, left, right in boxes:
            mask[top:bottom, left:right] = True
        return mask
    fronts = cloth((90, 231, 90, 130), (90, 231, 171, 211))
    found = [mannequin.unseen_parts(cloth((100, 240, 130, 171)), fronts | cloth((240, 380, 110, 191)), "tee"),
             mannequin.unseen_parts(cloth((100, 261, 130, 171)), cloth((90, 300, 90, 130), (90, 300, 171, 211)),
                                    "rollneck"),
             mannequin.unseen_parts(cloth((100, 240, 130, 171), (100, 130, 100, 201)), cloth(), "tee")]
    stand = {"split_below_armpit_m": 0.0, "gap_low_m": 0.05, "sleeve_deg": 45.0}
    old = {"hem_m": 1.0, "floor_m": 0.0, "wrist_m": {"Left": 0.55, "Right": 0.55},
           "Left": {"sleeve_m": 0.14}, "Right": {"sleeve_m": 0.14}}
    tee = {"hem_m": 0.847, "laid_overlap": 1.0, "Left": dict(stand, sleeve_m=0.255), "Right": dict(stand, sleeve_m=0.235)}
    found.append(all(mannequin.picture_gates(tee, old, 1.2, "tee", found[0]).values()))
    rollneck = {"hem_m": 0.914, "laid_overlap": 1.0, "Left": dict(stand, sleeve_m=0.6), "Right": dict(stand, sleeve_m=0.6)}
    found.append(mannequin.picture_gates(rollneck, dict(old, Left={"sleeve_m": 0.5}, Right={"sleeve_m": 0.5}), 1.2,
                                         "rollneck", found[1])["fit_hem_m"])
    return found


def mannequin_photo_hem(item):
    """A toy photo (400 x 300 px, its ground brightening toward the floor) of a person 320 px tall standing 40 px
    down, her cut-out a crop of it from 20 px down and 30 across; her body's bind 0 to 1.6 m (0.005 m a pixel). The
    roll-neck's seen hem ends 80 px over her soles (0.40 m), its old model placed to a span set by eye at 0.60 m, its
    picture at 0.41 m; the scarf's ends 160 px over (0.80 m), its old model at 0.82 m, its picture at 0.50 m: (the
    photo's hem, the hem gate on the picture against it)."""
    import tempfile
    from PIL import Image
    shade = np.random.default_rng(3).integers(20, 230, (400, 300, 3))
    photo = np.broadcast_to(np.linspace(180, 210, 400)[:, None, None], (400, 300, 3)).astype(np.uint8).copy()
    photo[40:360, 110:190] = shade[40:360, 110:190]
    cutout = np.zeros((360, 220, 4), np.uint8)
    cutout[..., :3], cutout[20:340, 80:160, 3] = photo[20:380, 30:250], 255
    cloth = np.zeros((400, 300), bool)
    bottom, old_hem, drawn = {"rollneck": (280, 0.60, 0.41), "scarf": (200, 0.82, 0.50)}[item]
    cloth[100:bottom, 130:170] = True
    with tempfile.TemporaryDirectory() as folder:
        Image.fromarray(photo).save(f"{folder}/photo.png"), Image.fromarray(cutout).save(f"{folder}/cut.png")
        hem = mannequin.photo_hem_m(cloth, mannequin.person_in_photo(f"{folder}/cut.png", f"{folder}/photo.png"),
                                    0.0, 1.6)
    old = {"hem_m": hem, "model_hem_m": old_hem, "floor_m": 0.0}
    new = {"hem_m": drawn, "laid_overlap": 1.0}
    return [round(hem, 3), mannequin.picture_gates(new, old, 1.0, "scarf")["fit_hem_m"]]


def mannequin_lit_colour():
    """A navy photo garment 60% in near-black shade (on the masked photo's grey ground) against a navy picture and a
    dark green one: (each within COLOUR_DE)."""
    import tempfile
    from PIL import Image
    photo = np.full((100, 100, 3), mannequin.GREY, np.uint8)
    photo[20:80, 20:44], photo[20:80, 44:80] = (30, 35, 90), (6, 6, 10)
    found = []
    with tempfile.TemporaryDirectory() as folder:
        Image.fromarray(photo).save(f"{folder}/photo.png")
        for drawn in ((30, 35, 90), (30, 80, 40)):
            picture = np.zeros((100, 100, 4), np.uint8)
            picture[20:80, 20:80] = (*drawn, 255)
            Image.fromarray(picture).save(f"{folder}/cut.png")
            found.append(mannequin.colour_off(f"{folder}/cut.png", f"{folder}/photo.png")[0] <= mannequin.COLOUR_DE)
    return found


def mannequin_sleeve_read():
    """The clean toy garment's sleeves read at 45 degrees and some 0.6 m long (rounded to 5 degrees and 5 cm)."""
    garment, body_mask, places, top = toy_arms()
    new = mannequin.measures(garment, body_mask, places, 0.005, top, "jacket")
    return [[round(new[side]["sleeve_deg"] / 5) * 5, round(new[side]["sleeve_m"] * 20) / 20] for side in ("Left", "Right")]


def mannequin_registered():
    """A garment drawn 0.8 times as large and 30 px to one side is laid back on its mannequin: its overlap with the
    true placing over 0.85."""
    garment, body_mask, _, _ = toy_arms()
    drawn = mannequin.warped(garment, 0.8, (40.0, 70.0), garment.shape)
    laid, _ = mannequin.registered(drawn, body_mask, "jacket", 0.005)
    return bool((laid & garment).sum() / (laid | garment).sum() > 0.85)


def mannequin_keyed():
    """A dressed toy mannequin's picture (a shaded KEY magenta figure on the grey ground, a navy garment over its
    middle, a 3 px magenta glint on the garment) cut whole off its ground: (the key covers the figure's uncovered
    part, the glint is left to the garment, the cut-out keeps nothing of the uncovered figure, it keeps the garment's
    middle)."""
    from PIL import Image
    rgb = np.full((200, 200, 3), 226, np.uint8)
    figure = np.zeros((200, 200), bool)
    figure[20:190, 60:140] = True
    shade = np.linspace(96.0, 196.0, 80) / mannequin.SHADE[1]
    rgb[20:190, 60:140] = np.round(shade[None, :, None] * np.array(mannequin.KEY, float)).astype(np.uint8)
    garment = np.zeros((200, 200), bool)
    garment[40:120, 50:150] = True
    rgb[garment] = (20, 25, 60)
    rgb[80:83, 100:103] = mannequin.KEY
    key = mannequin.key_mask(Image.fromarray(rgb))
    cutout = np.dstack([rgb, ((figure | garment) * 255).astype(np.uint8)])
    alpha = np.asarray(mannequin.key_removed(Image.fromarray(cutout), key))[..., 3] > 127
    shown = figure & ~garment
    return [bool((key & shown).sum() / shown.sum() > 0.95), not bool(key[80:83, 100:103].any()),
            not bool((alpha & shown).any()), bool(alpha[60, 70] and alpha[80, 100])]


def mannequin_scarf_laid():
    """A scarf (a loop round the toy mannequin's neck, two ends down its front) drawn 0.8 times as large and to one
    side, with the mannequin's keyed parts beside it: (laid back by the whole dressed figure, its overlap with the true
    placing over 0.85; laid by its own overlap alone, as a ghost picture was)."""
    from PIL import Image, ImageDraw
    _, body_mask, _, top = toy_arms()
    picture = Image.new("L", body_mask.shape[::-1], 0)
    draw = ImageDraw.Draw(picture)

    def px(x, y):
        return ((x + 0.8) / 0.005, (top - y) / 0.005)

    draw.rectangle([px(-0.11, 1.47), px(0.11, 1.40)], fill=255)
    for inner, outer in ((0.02, 0.08), (-0.08, -0.02)):
        draw.rectangle([px(inner, 1.47), px(outer, 1.05)], fill=255)
    scarf = np.asarray(picture) > 0
    shown = body_mask & ~scarf
    drawn = mannequin.warped(scarf, 0.8, (40.0, 70.0), scarf.shape)
    found = []
    for figure in (mannequin.warped(shown, 0.8, (40.0, 70.0), scarf.shape), None):
        laid, _ = mannequin.registered(drawn, body_mask, "scarf", 0.005, figure)
        found.append(bool((laid & scarf).sum() / (laid | scarf).sum() > 0.85))
    return found


def mannequin_placed():
    """A toy model laid by its matrix lands where `laid_model` lays it, and its trunk's depth, 30 cm in front of a toy
    mannequin's, is moved onto it: (the matrix and the laying agree, the shift in m)."""
    names = ["Hips", "LeftArm", "RightArm"]
    posed = np.repeat(np.eye(4)[None], 3, axis=0)
    posed[0][:3, 3], posed[1][:3, 3], posed[2][:3, 3] = (0.0, 1.0, 0.0), (0.17, 1.42, 0.0), (-0.17, 1.42, 0.0)
    across, up, deep = np.meshgrid(np.linspace(-0.15, 0.15, 7), np.linspace(1.0, 1.5, 11), np.linspace(-0.1, 0.2, 7))
    skin = np.stack([across.ravel(), up.ravel(), deep.ravel()], axis=1)
    garment, body_mask, _, top = toy_arms()
    box, size = (-0.8, 0.8, top - 1.0, top), garment.shape[::-1]
    model = trimesh.creation.box(extents=(0.4, 0.6, 0.3)).subdivide_to_size(0.03)
    points, faces = np.asarray(model.vertices) + [0.0, 0.0, 0.3], np.asarray(model.faces)
    matrix = mannequin.laid_matrix(points, faces, body_mask, box, size)
    laid = points @ matrix[:3, :3].T + matrix[:3, 3]
    shifted = laid + [0.0, 0.0, mannequin.depth_shift(laid, skin, posed, names)]
    return [bool(np.allclose(laid, mannequin.laid_model(points, faces, body_mask, box, size))),
            round(float(shifted[:, 2].min() + shifted[:, 2].max()) / 2.0, 3)]


def mannequin_worded():
    """The picture's wording names the mannequin and copies no A-pose or arm angle off the person, every garment, and
    asks the mannequin dressed and kept in the picture, never left out (a ghost picture's sleeves hung by the side)."""
    texts = [mannequin.wording(item, "front") for item in mannequin.ITEMS]
    return [all("mannequin in image 1" in text for text in texts),
            any("A-pose" in text or "same angle" in text for text in texts),
            all("dress THIS mannequin" in text and "stays visible" in text for text in texts),
            any("NOT shown" in text for text in texts)]


def delit_face(light_from, albedo):
    """A toy face's front grid (a dome with a nose ridge, 12 cm), lit by a key `light_from` (unit, x y forward) with
    the shadow the nose casts marched toward it, and as much again as fill, over `albedo` (H x W x 3, linear); its light
    taken off by `skin.shading`, `skin.hollows` and `skin.delit`: (the flattened face, the grid, the face's mask)."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5, 0.12)
    grid_x, grid_y = np.meshgrid(grid["xs"], grid["ys"])
    dome = np.sqrt(np.clip(0.09 ** 2 - grid_x ** 2 - (0.8 * grid_y) ** 2, 0.0, None))
    depth = dome + 0.018 * np.exp(-0.5 * (grid_x / 0.006) ** 2) * np.exp(-0.5 * ((grid_y + 0.005) / 0.016) ** 2)
    slope_y, slope_x = np.gradient(depth, skin.STEP_M)
    facing = 1.0 / np.sqrt(1.0 + slope_x ** 2 + slope_y ** 2)
    grid.update(depth=depth, facing=facing, normal_x=-slope_x * facing, normal_y=-slope_y * facing)
    normal = np.stack([grid["normal_x"], grid["normal_y"], facing], axis=-1)
    across = np.hypot(light_from[0], light_from[1])
    shadow = np.zeros(depth.shape, bool)
    if across > 1e-6:
        step_col, step_row = light_from[0] / across, light_from[1] / across
        rows, cols = np.indices(depth.shape)
        for steps in range(1, 80):
            row = np.clip(np.round(rows + steps * step_row).astype(int), 0, depth.shape[0] - 1)
            col = np.clip(np.round(cols + steps * step_col).astype(int), 0, depth.shape[1] - 1)
            shadow |= depth[row, col] > depth + steps * skin.STEP_M * light_from[2] / across
    lit = albedo * (0.5 + 0.5 * np.clip(normal @ light_from, 0.0, None) * ~shadow)[..., None]
    face = (np.abs(grid_x) < 0.055) & (np.abs(grid_y) < 0.06)
    share = face.astype(np.float64)
    weight = (face & (facing > 0.3)).astype(np.float64)
    light, fitted = skin.shading(grid, lit, weight)
    light = light * skin.hollows(grid, lit / light, weight)[..., None]
    gain, _ = skin.delit(grid, lit / light, weight, np.array([[-0.032, 0.03], [0.032, 0.03]]), share, fitted)
    return lit / (light * gain[..., None]), grid, face


def face_delit():
    """The close-up's side key, the shadow its nose casts, the key falling off over the face's far half (30%) and a
    dark band under one cheekbone (25%) taken off the face in brightness (`skin.delit`): its cheeks within 8% of each
    other (1.18 with `shading` and `hollows` alone), its broad brightness's (8 mm) side-to-side part spread under 0.015
    stops (0.0126; 0.0174 with no 9-term fit: the roll-off top to bottom is the face's own and stays, `delit_keeps_even`)
    with no patch past 0.1 stops under the face's middle (-0.26 alone); on an evenly lit face a mole keeps its dark,
    the freckles their spread and a red cheek its redness."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5, 0.12)
    grid_x, grid_y = np.meshgrid(grid["xs"], grid["ys"])
    skin_colour = np.array([0.5, 0.32, 0.24])
    plain = np.ones(grid_x.shape + (3,)) * skin_colour
    key = np.array([-0.75, 0.25, 0.6]) / np.linalg.norm([-0.75, 0.25, 0.6])
    falling = (1.0 - 0.3 * (1.0 + np.tanh(grid_x / 0.012)) / 2.0) * (
        1.0 - 0.25 * np.exp(-0.5 * ((grid_x - 0.03) ** 2 + (grid_y + 0.03) ** 2) / 0.008 ** 2))
    flat, _, face = delit_face(key, plain * falling[..., None])  # the key's fall and the band are light, not skin
    brightness = eyes.luminance(flat)

    def patch(x, y, radius):
        return np.hypot(grid_x - x, grid_y - y) < radius

    cheeks = [brightness[patch(side * 0.035, -0.012, 0.008)].mean() for side in (-1, 1)]
    middle = face & (np.abs(grid_x) < 0.045) & (np.abs(grid_y) < 0.045)
    broad = np.log2(skin.smoothed_over(brightness, middle.astype(np.float64), 16.0))
    marked = plain.copy()
    rng = np.random.default_rng(5)
    for x, y in zip(rng.uniform(-0.04, 0.04, 60), rng.uniform(-0.04, 0.02, 60)):
        marked[patch(x, y, 0.0008)] *= 0.8  # freckles
    marked[patch(0.02, 0.01, 0.002)] *= 0.45  # a mole
    blush = np.exp(-0.5 * ((grid_x - 0.035) ** 2 + (grid_y + 0.012) ** 2) / 0.012 ** 2)[..., None]
    marked = marked * (1.0 + blush * np.array([0.15, -0.05, -0.05]))
    kept, _, _ = delit_face(np.array([0.0, 0.0, 1.0]), marked)
    kept_light = eyes.luminance(kept)
    around = patch(0.02, 0.01, 0.006) & ~patch(0.02, 0.01, 0.003)
    mole = kept_light[patch(0.02, 0.01, 0.0012)].mean() / kept_light[around].mean()
    freckled = face & (np.abs(grid_x) < 0.04) & (grid_y < 0.02) & (grid_y > -0.04)
    def fine(values):
        return (values / skin.smoothed_over(values, np.ones(values.shape), 4.0))[freckled].std()

    spread = fine(kept_light) / fine(eyes.luminance(marked))
    redness = [kept[patch(side * 0.035, -0.012, 0.004)].mean(axis=0) for side in (1, -1)]
    across = (broad - broad[:, ::-1]) / 2.0  # the toy is square to x = 0: the broad light's side-to-side part
    return [bool(max(cheeks) / min(cheeks) < 1.08), bool(across[middle].std() < 0.015),
            bool(np.percentile(broad[middle] - np.median(broad[middle]), 5) > -0.1),
            bool(mole < 0.55), bool(spread > 0.9),
            bool((redness[0][0] / redness[0][1]) / (redness[1][0] / redness[1][1]) > 1.15)]


def delit_keeps_even():
    """The 9-term fit takes off only the light across the face (`skin.light_fitted`, ACROSS_TERMS): on the toy dome a
    light from above and the front (its forehead's roll-off) comes back as ones (main's: the whole fit divided out, 0.8
    to 1.25), a light from one side comes off (the far side under 0.9 of the near)."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5, 0.12)
    grid_x, grid_y = np.meshgrid(grid["xs"], grid["ys"])
    dome = np.sqrt(np.clip(0.09 ** 2 - grid_x ** 2 - (0.8 * grid_y) ** 2, 0.0, None))
    slope_y, slope_x = np.gradient(dome, skin.STEP_M)
    facing = 1.0 / np.sqrt(1.0 + slope_x ** 2 + slope_y ** 2)
    grid.update(depth=dome, facing=facing, normal_x=-slope_x * facing, normal_y=-slope_y * facing)
    normal = np.stack([grid["normal_x"], grid["normal_y"], facing], axis=-1)
    face = ((np.abs(grid_x) < 0.05) & (np.abs(grid_y) < 0.05)).astype(np.float64)
    above = 0.3 + 0.7 * np.clip(normal @ (np.array([0.0, 0.5, 0.87]) / np.linalg.norm([0.0, 0.5, 0.87])), 0.0, None)
    side = 0.3 + 0.7 * np.clip(normal @ (np.array([0.7, 0.0, 0.7]) / np.linalg.norm([0.7, 0.0, 0.7])), 0.0, None)
    kept, _ = skin.light_fitted(grid, above, face, np.array([0.0, 0.0, 1.0]))
    taken, _ = skin.light_fitted(grid, side, face, np.array([0.0, 0.0, 1.0]))
    held = face > 0.5
    near, far = [taken[held & (np.abs(grid_x - x) < 0.005) & (np.abs(grid_y) < 0.01)].mean() for x in (0.04, -0.04)]
    return [bool(np.abs(kept[held] - 1.0).max() < 0.03), bool(far / near < 0.9)]


def ears_kept_off():
    """The ears never wear the photo (`skin.ears_clear`): none beside the cheek at the ear's height, all of it on the
    cheek and on the jaw's beard side under the ear's band, round pupils 66 mm apart."""
    grid = skin_flat_grid(lambda x, y: np.ones(x.shape + (3,)) * 0.5, 0.2)
    clear = skin.ears_clear(grid, np.array([[-0.033, 0.03], [0.033, 0.03]]))

    def at(x, y):
        return float(clear[np.searchsorted(grid["ys"], y), np.searchsorted(grid["xs"], x)])

    return [at(0.078, 0.0) < 0.01, at(-0.078, 0.0) < 0.01, at(0.05, 0.0) > 0.99, at(0.07, -0.07) > 0.99]


def paint_delit_even():
    """A head's paint (a ball, its top a hair cap) lit from one side, the side away from the key under half the side
    toward it, comes back within 10% of it over the skin (`skin.paint_delit`); the hair cap's paint untouched."""
    columns, rows = 64, 32
    longitude = np.linspace(0.0, 2.0 * np.pi, columns + 1)
    latitude = np.linspace(-np.pi / 2.0, np.pi / 2.0, rows + 1)
    lon, lat = np.meshgrid(longitude, latitude)
    points = 0.09 * np.stack([np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lat) * np.cos(lon)], -1).reshape(-1, 3)
    uv = np.stack([lon / (2.0 * np.pi), (lat + np.pi / 2.0) / np.pi], -1).reshape(-1, 2) * 0.98 + 0.01
    index = np.arange((rows + 1) * (columns + 1)).reshape(rows + 1, columns + 1)
    quads = np.stack([index[:-1, :-1], index[:-1, 1:], index[1:, 1:], index[1:, :-1]], -1).reshape(-1, 4)
    triangles = np.concatenate([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]])
    triangles[: len(quads)] = triangles[: len(quads), ::-1]  # wound either way, as a generated model's are
    painted = skin.corner_split(points, triangles, uv[triangles])
    size = 256
    v_grid, u_grid = np.mgrid[:size, :size]
    texel_lon = (u_grid / (size - 1) - 0.01) / 0.98 * 2.0 * np.pi
    texel_lat = ((1.0 - v_grid / (size - 1)) - 0.01) / 0.98 * np.pi - np.pi / 2.0
    normal = np.stack([np.cos(texel_lat) * np.sin(texel_lon), np.sin(texel_lat),
                       np.cos(texel_lat) * np.cos(texel_lon)], -1)
    key = np.array([0.8, 0.0, 0.6])
    texture = skin.encoded(np.array([0.5, 0.32, 0.24]) * (0.5 + 0.6 * np.clip(normal @ key, 0.0, None))[..., None])
    hair = texel_lat > 1.05
    texture[hair] = [0.1, 0.08, 0.07]
    chosen = painted[0][painted[1]].mean(axis=1)[:, 1] < 0.09 * np.sin(0.85)
    delit, _ = skin.paint_delit(texture, painted, chosen, np.array([[-0.03, 0.02], [0.03, 0.02]]))
    brightness = eyes.luminance(skin.linear(delit))
    band = np.abs(texel_lat) < 0.3
    toward = band & (np.abs(texel_lon - np.radians(53.0)) < 0.2)
    away = band & (np.abs(texel_lon - np.radians(233.0)) < 0.2)
    before = eyes.luminance(skin.linear(texture))
    return [bool(before[away].mean() / before[toward].mean() < 0.5),
            bool(brightness[away].mean() / brightness[toward].mean() > 0.9), bool(np.array_equal(delit[hair],
                                                                                                    texture[hair]))]


def sewn_record():
    """A sewn garment's record and drape as drape.py writes them: two 5 x 5 panels (a front, then a left hood) side by
    side, their shared column welded (the hood's copies there are the front's points)."""
    grid, faces = flat_grid(count=5, step=0.01)
    flat = np.concatenate([grid[:, :2], grid[:, :2] + [0.04, 0.0]]) * 100.0  # centimetres
    box = np.concatenate([np.arange(25), np.arange(25) + 25])
    box[25:][np.arange(25) % 5 == 0] = np.arange(25)[np.arange(25) % 5 == 4]
    points_count = int(box.max()) + 1
    copies = np.concatenate([faces, faces + 25])
    record = {"box": box, "faces": copies, "flat": flat, "panel": np.repeat([0, 1], 25),
              "panel_names": np.array(["front", "left_hood"])}
    points = np.zeros((points_count, 3))
    points[box] = np.c_[flat * 0.01, np.zeros(len(flat))]
    drape = {"hoodie": points[None], "hoodie/faces": box[copies]}
    return record, drape


def patterned_sewn():
    """[the hood's points `over` and no other (the welded column the front's own, hood too), the flat places in metres,
    a drape whose faces are not its record's refused]."""
    record, drape = sewn_record()
    sheet = patterned.sewn_sheet(drape, record, "hoodie")
    hood = np.unique(record["box"][25:])
    wrong = dict(drape, **{"hoodie/faces": drape["hoodie/faces"][::-1][:, ::-1][:-1]})
    try:
        patterned.sewn_sheet(wrong, record, "hoodie")
        refused = False
    except ValueError:
        refused = True
    return [bool(sheet["over"][hood].all() and not sheet["over"][np.setdiff1d(np.arange(len(sheet["over"])), hood)].any()),
            round(float(sheet["flat"].max()), 3), refused]


def patterned_wound():
    """[every face of a panel wound into the skin wound out again, a panel already wound out left as it is]."""
    skin, skin_faces = flat_grid(count=11, step=0.01)
    sheet, faces = flat_grid(count=5, step=0.01)
    sheet = sheet + [0.03, 0.03, 0.01]
    faces = np.concatenate([faces, faces[:, ::-1]])
    panel = np.repeat([0, 1], len(faces) // 2)
    wound = patterned.wound_out(sheet, faces, panel, skin, skin_faces)
    normal = np.cross(sheet[wound[:, 1]] - sheet[wound[:, 0]], sheet[wound[:, 2]] - sheet[wound[:, 0]])[:, 2]
    return [bool((normal > 0).all()), bool(np.array_equal(wound[panel == 0], faces[panel == 0]))]


def patterned_atlas():
    """[every place inside the atlas, no two panels' boxes meeting, each panel at one scale (its flat edges over its
    atlas edges the atlas' span)]."""
    rng = np.random.default_rng(0)
    flats, panels = [], []
    for number, size in enumerate(([0.6, 0.4], [0.2, 0.7], [0.3, 0.3], [0.5, 0.1])):
        flats.append(rng.uniform(0, 1, (40, 2)) * size + rng.uniform(-1, 1, 2))
        panels.append(np.full(40, number))
    flat, panel = np.concatenate(flats), np.concatenate(panels)
    uv, span = patterned.atlas(flat, panel)
    boxes = [(uv[panel == n].min(0), uv[panel == n].max(0)) for n in range(4)]
    apart = all((boxes[a][1] < boxes[b][0]).any() or (boxes[b][1] < boxes[a][0]).any()
                for a in range(4) for b in range(a + 1, 4))
    scale = np.linalg.norm(flat[1:] - flat[:-1], axis=1) / np.maximum(np.linalg.norm(uv[1:] - uv[:-1], axis=1), 1e-12)
    same = panel[1:] == panel[:-1]
    return [bool(uv.min() >= 0 and uv.max() <= 1), apart, bool(np.allclose(scale[same], span))]


def patterned_dressed():
    """[no crossing left between an outer sheet sewn through the inner one and the inner one, the outer one over the
    inner's trunk by the gap and both half thicknesses but never lifted over the inner's hood lying on the trunk, the
    hood wholly over the outer one, the trunk unmoved]."""
    skin, skin_faces = flat_grid(count=11, step=0.02)
    patch, faces = flat_grid(count=9, step=0.005)
    trunk = patch + [0.05, 0.05, 0.02]
    hood = patch[:45] + [0.055, 0.055, 0.024]
    inner = np.concatenate([trunk, hood])
    inner_faces = np.concatenate([faces, faces[(faces < 45).all(axis=1)] + len(trunk)])
    over = np.r_[np.zeros(len(trunk), bool), np.ones(len(hood), bool)]
    outer, outer_faces = flat_grid(count=17, step=0.0075)
    outer = outer + [0.045, 0.045, 0.015]
    outer[:, 2] += 0.02 * (outer[:, 0] - 0.045)
    sheets = [{"points": inner, "faces": inner_faces, "over": over, "thickness_m": 0.001},
              {"points": outer, "faces": outer_faces, "over": np.zeros(len(outer), bool), "thickness_m": 0.001}]
    (inner_laid, outer_laid), left = patterned.dressed(sheets, skin, skin_faces, 0.004)
    on_trunk = (outer_laid[:, 0] > 0.05) & (outer_laid[:, 0] < 0.09) & (outer_laid[:, 1] > 0.05) \
        & (outer_laid[:, 1] < 0.09)
    under_hood = on_trunk & (outer_laid[:, 1] > 0.056) & (outer_laid[:, 1] < 0.074)
    return [sum(left.values()), bool(outer_laid[on_trunk, 2].min() >= 0.025 - 1e-9),
            bool(outer_laid[on_trunk, 2].max() < 0.028), bool(inner_laid[over, 2].min() > outer_laid[under_hood, 2].max()),
            bool(np.allclose(inner_laid[~over], trunk))]


def patterned_baked():
    """[a texel over the model's red half reads red and one over its blue half blue, the model 1 cm out read as 1 cm
    of height, its normal the sheet's own (a flat map), a model 7 cm in, past the cage's reach, seen nowhere]."""
    from PIL import Image
    skin, skin_faces = flat_grid(count=11, step=0.02)
    record, drape = sewn_record()
    record = dict(record, panel=np.zeros(50, int), panel_names=np.array(["front"]))
    sheet = patterned.sewn_sheet(drape, record, "hoodie")
    points = sheet["points"] + [0.05, 0.05, 0.02]
    picture = np.zeros((8, 8, 3), np.uint8)
    picture[:, :4] = (255, 0, 0)
    picture[:, 4:] = (0, 0, 255)

    def model_at(height):
        corners = np.array([[0.0, 0.0, height], [0.2, 0.0, height], [0.2, 0.2, height], [0.0, 0.2, height]])
        made = trimesh.Trimesh(corners, [[0, 1, 2], [0, 2, 3]], process=False)
        made.visual = trimesh.visual.TextureVisuals(uv=[[0, 0], [1, 0], [1, 1], [0, 1]],
                                                    material=trimesh.visual.material.PBRMaterial(
                                                        baseColorTexture=Image.fromarray(picture)))
        return made
    maps, uv, record_made = patterned.baked(sheet, points, model_at(0.03), skin, skin_faces, 64)
    places = points[sheet["box"]]
    texel = np.round(np.c_[uv[:, 0] * 64, (1 - uv[:, 1]) * 64]).astype(int).clip(0, 63)
    left, right = np.argmin(places[:, 0]), np.argmax(places[:, 0])
    red = maps["paint"][texel[left, 1], texel[left, 0]]
    blue = maps["paint"][texel[right, 1], texel[right, 0]]
    far = patterned.baked(sheet, points, model_at(-0.05), skin, skin_faces, 64)[2]
    return [bool(red[0] > 0.9 and red[2] < 0.1), bool(blue[2] > 0.9 and blue[0] < 0.1),
            round(float(np.median(maps["height"])), 4), bool(np.allclose(maps["normal"], [0.5, 0.5, 1.0], atol=0.01)),
            far["seen"]]


def tube(radius, low, high, count=128, rows=60):
    """An open tube round the y axis from height `low` to `high`, wound outward: (points, faces)."""
    turns = np.linspace(0.0, 2.0 * np.pi, count, endpoint=False)
    heights = np.linspace(low, high, rows)
    points = np.array([[radius * np.cos(turn), height, radius * np.sin(turn)] for height in heights for turn in turns])
    faces = []
    for row in range(rows - 1):
        for turn in range(count):
            a, b = row * count + turn, row * count + (turn + 1) % count
            faces += [[a, b + count, b], [a, a + count, b + count]]
    return points, np.array(faces)


def shell_closed_at_scale():
    """[two cubes 25 mm apart: their shells two outer pieces apart unclosed, one outer piece (the gap bridged) closed at
    8 mm; closed or not the shell keeps the cubes' outer size within a grid step]."""
    import trimesh
    first = trimesh.creation.box((0.1, 0.1, 0.1))
    second = first.copy()
    second.apply_translation((0.125, 0.0, 0.0))
    both = trimesh.util.concatenate([first, second])
    points, faces = trimesh.remesh.subdivide_to_size(np.asarray(both.vertices), np.asarray(both.faces), 0.01)
    found = []
    for closing in (0.0, 0.008):
        shell, shell_faces = worn.closed_shell(points, faces, closing=closing)
        pieces = trimesh.Trimesh(shell, shell_faces).split(only_watertight=False)
        outer = [piece for piece in pieces if piece.volume > 0]
        found += [len(outer), bool(abs(shell[:, 1].max() - 0.05 - worn.SHELL_REACH_M) < worn.SHELL_VOXEL_M)]
    return found


def layered_kept_opened():
    """[a plane's kept faces: a 10 cm panel with a 5 mm strip and a 3 cm strip running 5 cm off it: the 5 mm strip's
    faces past the panel's edge and the opening's reach kept, the 3 cm strip's share kept, the panel's share kept, any
    face kept that was not]."""
    grid = np.stack(np.meshgrid(np.arange(0.0, 0.2005, 0.002), np.arange(0.0, 0.2005, 0.002), indexing="ij"), -1)
    side = grid.shape[0]
    points = np.column_stack([grid.reshape(-1, 2), np.zeros(side * side)])
    corner = (np.arange(side - 1)[:, None] * side + np.arange(side - 1)[None]).ravel()
    faces = np.concatenate([np.column_stack([corner, corner + side, corner + 1]),
                            np.column_stack([corner + 1, corner + side, corner + side + 1])])
    middles = points[faces].mean(axis=1)
    panel = middles[:, 0] < 0.1
    narrow = (middles[:, 0] >= 0.1) & (middles[:, 0] < 0.15) & (middles[:, 1] > 0.1) & (middles[:, 1] < 0.105)
    wide = (middles[:, 0] >= 0.1) & (middles[:, 0] < 0.15) & (middles[:, 1] > 0.13) & (middles[:, 1] < 0.16)
    kept = panel | narrow | wide
    opened = layered.kept_opened(kept, points, faces)
    past = narrow & (middles[:, 0] > 0.1 + layered.CLOSING_M + worn.SHELL_VOXEL_M)
    inside = wide & (middles[:, 0] < 0.15 - layered.CLOSING_M - worn.SHELL_VOXEL_M)
    return [int(opened[past].sum()), bool(opened[inside].all()), round(float(opened[panel].mean()), 2),
            bool((opened & ~kept).any())]


def layered_walked():
    """[a walk of a tube over another: clear, then pressed flat through it on one side, then grown 10% all round; the
    outer's crossings with the inner per frame, its own (none), its stretch's 99th centile per frame]."""
    inner, outer = tube(0.10, 0.0, 0.3), tube(0.12, 0.0, 0.3)
    run = {"inner": np.repeat(inner[0][None], 3, axis=0), "inner/faces": inner[1], "inner/rest": inner[0],
           "outer": np.stack([outer[0], outer[0] * [0.8, 1.0, 1.0], outer[0] * 1.1]), "outer/faces": outer[1],
           "outer/rest": outer[0]}
    found = layered.walked(run, ["inner", "outer"])["outer"]
    return [[bool(count) for count in found["with inner"]], max(found["self"]), found["stretch_p99"]]


def layered_rest_parted():
    """[a 1 mm triangle between two 10 cm ones 2.5 mm over and under it, inside the run's 3 mm self contact: how many
    of its points `layered.rest_apart` finds near before and leaves near (pushed off both, a point's two ways cancel
    unless the triangles move too)]."""
    small = [[0.0, 0.0, 0.0], [0.001, 0.0, 0.0], [0.0, 0.001, 0.0]]
    big = np.array([[-0.05, -0.05, 0.0], [0.05, -0.05, 0.0], [0.0, 0.05, 0.0]])
    points = np.concatenate([small, big + [0.0, 0.0, 0.0025], big - [0.0, 0.0, 0.0025]])
    faces = np.array([[0, 1, 2], [3, 4, 5], [6, 8, 7]])
    _, before, left = layered.rest_apart(points, faces, 0.003)
    return before, left


def layered_worn_in():
    """[a body of two joints, its arm's joint turned a quarter round the up axis and lifted 1 m by the lead-in's end
    (the run's kept turn frame 31; frame 1 kept before it, the trunk turned away there), a shirt's two points worn
    there 1 cm off the arm's skin and 2 cm off the unturned trunk's, no neighbours of each other: where `layered.worn_in` wears them in on the
    pictured pose (frame 0), and whether a run that slid before it is refused; the rest its drawn model is bound on
    (`layered.made_rest`) read off a run whose rest is the drawn sheet's (the under run's: its own rest) and off one
    whose rest is that worn shape and whose `made` the drawn sheet's (the main run's)]."""
    turned = np.eye(4)
    turned[:3, :3] = [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
    turned[:3, 3] = [0.0, 1.0, 0.0]
    worlds = np.repeat(np.eye(4)[None, None], 32, axis=0).repeat(2, axis=1)
    worlds[31, 1] = turned
    worlds[1, 0] = turned
    skin = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    weights = np.array([[0.0, 1.0], [1.0, 0.0]])
    at_start = np.array([turned[:3, :3] @ skin[0] + turned[:3, 3], skin[1]])
    body = {"frames": np.stack([skin] * 31 + [at_start]), "worlds": worlds, "weights": weights, "clip_start": 40}
    worn = np.array([turned[:3, :3] @ [1.01, 0.0, 0.0] + turned[:3, 3], [0.0, 0.0, 1.02]])
    run = {"blown_at": -1, "blown_stage": "", "turn_frames": np.array([1, 31]), "shirt/turn": np.stack([worn, worn]),
           "shirt": worn[None] + 1.0, "shirt/faces": np.array([[0, 0, 0], [1, 1, 1]]), "shirt/rest": skin * 1.03}
    try:
        layered.worn_in({**run, "blown_at": 40, "blown_stage": "slid"}, body)
        refused = False
    except SystemExit:
        refused = True
    points, _, made = layered.worn_in(run, body)["shirt"]
    main = {"shirt/rest": points, "shirt/made": made}
    return (np.round(points, 6).tolist(), refused, np.round(made, 6).tolist(),
            np.round(layered.made_rest(main, "shirt"), 6).tolist())


def layered_carried_smoothed():
    """[a body of two joints, its arm's joint turned a quarter round the forward axis by the lead-in's end (the run's
    kept turn frame 31), a strip of 11 cloth points worn there 1 cm off the trunk's skin point at the strip's foot to
    the turned arm's at its top, each its neighbours' along it: the strip's longest edge carried back onto the
    pictured pose (`layered.carried_back`) over its edge as worn (b's hoodie carried by each point's nearest skin
    point's weights alone crossed itself twice on his left shoulder and his jacket's sheet crossed it 16 times under
    his left arm, #223 12-18)]."""
    turned = np.eye(4)
    turned[:3, :3] = [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
    worlds = np.repeat(np.eye(4)[None, None], 32, axis=0).repeat(2, axis=1)
    worlds[31, 1] = turned
    skin = np.array([[0.0, 0.0, 0.0], [0.1, 0.0, 0.0]])
    body = {"frames": np.stack([skin] * 31 + [np.array([[0.0, 0.0, 0.0], [0.0, 0.1, 0.0]])]), "worlds": worlds,
            "weights": np.array([[1.0, 0.0], [0.0, 1.0]])}
    strip = np.stack([np.full(11, 0.01), np.linspace(0.0, 0.1, 11), np.full(11, 0.01)], axis=1)
    faces = np.stack([np.arange(10), np.arange(1, 11), np.arange(1, 11)], axis=1)
    carried = layered.carried_back(strip, faces, body, 31)
    return round(float(np.linalg.norm(np.diff(carried, axis=0), axis=1).max() / 0.01), 1)

def layered_hems_ordered():
    """[a tube 10 cm round from 5 to 35 cm under one 12 cm round from 0 to 30 cm, settled where it rests, then slid
    6 cm down in the clip's last frame: how far the inner's hem stands over the outer's where it settled and at each
    clip frame (`layered.walked`'s `hem_over_m`), read on all their points, then on the outer's trunk alone (its
    lowest ring off it), then with the inner's rest alone 8 cm lower (its hem under the outer's there, never drawn)]."""
    inner, outer = tube(0.10, 0.05, 0.35, 32, 7), tube(0.12, 0.0, 0.30, 32, 7)
    run = {"inner": np.stack([inner[0], inner[0], inner[0] - [0.0, 0.06, 0.0]]), "inner/faces": inner[1],
           "inner/rest": inner[0], "inner/settled": inner[0], "outer": np.repeat(outer[0][None], 3, axis=0),
           "outer/faces": outer[1], "outer/rest": outer[0], "outer/settled": outer[0]}
    trunk = {"outer": outer[0][:, 1] > 0.01}
    low_rest = {**run, "inner/rest": inner[0] - [0.0, 0.08, 0.0]}
    return [layered.walked(ran, ["inner", "outer"], hemmed=[("inner", "outer")], trunks=given)["inner"]["hem_over_m"]
            for ran, given in ((run, None), (run, trunk), (low_rest, None))]


def layered_drawn_hems():
    """[a thin inner tube's sheet 4.5 mm over a thick outer's, its model on its sheet, the outer's model hanging 7 mm
    under its sheet (a puffer's finished hem); the same with the inner's model hanging 2 cm under its sheet (an inner
    whose drawn hem shows under the outer's): each run's least `hem_over_m`, as `layered.walked` reads it with the
    drops `layered.drawn_hem_drop` measures off the models, and whether it keeps surface_carry.LAYER_ROOM_M;
    `layered.hem_pairs` of two pairs]."""
    from tools.characters.generated.surface_carry import LAYER_ROOM_M
    inner, outer = tube(0.10, 0.0045, 0.3045, 32, 7), tube(0.12, 0.0, 0.30, 32, 7)
    run = {"inner": np.stack([inner[0]] * 2), "inner/faces": inner[1], "inner/rest": inner[0],
           "inner/settled": inner[0], "outer": np.stack([outer[0]] * 2), "outer/faces": outer[1],
           "outer/rest": outer[0], "outer/settled": outer[0]}
    hung = outer[0] - [0.0, 0.007, 0.0]
    found = []
    for inner_model in (inner[0], inner[0] - [0.0, 0.02, 0.0]):
        drops = (layered.drawn_hem_drop(inner[0], inner_model), layered.drawn_hem_drop(outer[0], hung))
        least = min(layered.walked(run, ["inner", "outer"], hemmed=[("inner", "outer", *drops)])["inner"]
                    ["hem_over_m"]["outer"])
        found.append([least, bool(least >= LAYER_ROOM_M)])
    return found, [list(pair) for pair in layered.hem_pairs("tee:puffer,hood:jacket")]


def layered_lead_drops():
    """[a tube over a still skin: settled, its top 5 cm down in the turn's kept frame and back at the clip's start:
    the lead's drops, lead_stays_on, stays_on, crossings_read, its self-crossings read; the same with the skin sunk
    5 cm under it in the turn: the lead's drops, crossings_read, self-crossing frames read; a run with no turn frames:
    the lead's drops; a run with no settled points: whether a lead is read]."""
    points, faces = tube(0.12, 0.0, 0.3, 32, 20)
    skin = tube(0.10, 0.0, 0.3, 32, 20)[0]
    slid = points.copy()
    slid[points[:, 1] > 0.27, 1] -= 0.05  # its two top rows: the top part
    run = {"cloth": np.stack([points, points]), "cloth/faces": faces, "cloth/rest": points, "cloth/settled": points,
           "cloth/turn": slid[None], "turn_frames": np.array([1])}
    lead = np.stack([skin, skin, skin])
    found = layered.walked(run, ["cloth"], np.stack([skin, skin]), lead)["cloth"]
    bobbing = layered.walked(run, ["cloth"], np.stack([skin, skin]),
                             np.stack([skin, skin - [0.0, 0.05, 0.0], skin]))["cloth"]
    older = {key: value for key, value in run.items() if key not in ("cloth/turn", "turn_frames")}
    old = layered.walked(older, ["cloth"], np.stack([skin, skin]), lead)["cloth"]
    unsettled = layered.walked({key: value for key, value in older.items() if key != "cloth/settled"}, ["cloth"])
    return [found["lead_drop_m"], found["lead_stays_on"], found["stays_on"], found["crossings_read"], found["self"],
            bobbing["lead_drop_m"], bobbing["crossings_read"], len(bobbing["self"]), old["lead_drop_m"],
            "lead_drop_m" in unsettled["cloth"]]


def layered_support():
    """[a tube sheet 5 mm over a skin tube, 4 cm off it, and hanging under it (the skin above its top): each one's
    `layered.support` (its top's median gap to what is under it, the share with something within 1 cm below it)]."""
    skin = tube(0.10, 0.0, 0.3)[0]
    sheets = [tube(0.105, 0.0, 0.3)[0], tube(0.14, 0.0, 0.3)[0], tube(0.105, -0.3, 0.0)[0]]
    return [list(layered.support(sheet, sheet, [skin]).values()) for sheet in sheets]


def layered_closed_behind_neck():
    """[a scarf's model round a neck over a collar, open 90 degrees behind it (c's scarf, #223 scarf): its kept faces
    reach the back of the neck with the neck given, not without; a coat round the same collar open 60 degrees in front
    gets no faces behind the neck added and keeps its front open; the scarf's crossings with the collar]."""
    skin, skin_faces = tube(0.05, 0.0, 0.3)
    collar = tube(0.08, 0.0, 0.2)
    limbs, neck = np.full(len(skin), "trunk"), (np.zeros(3), np.array([0.0, 0.3, 0.0]))
    points, faces = tube(0.10, 0.12, 0.18)
    turns = np.degrees(np.arctan2(points[faces].mean(axis=1)[:, 2], points[faces].mean(axis=1)[:, 0]))
    scarf = (points, faces[np.abs(turns + 90.0) > 45.0])
    coat = (points, faces[np.abs(turns - 90.0) > 30.0])
    found = []
    for model, given in ((scarf, neck), (scarf, None)):
        shell, kept, _ = layered.outer_kept(*model, [collar], skin, skin_faces, limbs, neck=given)
        middles = shell[kept].mean(axis=1)
        found.append(bool((np.abs(np.degrees(np.arctan2(middles[:, 2], middles[:, 0])) + 90.0) < 10.0).any()))
    shell, kept, band = layered.outer_kept(*coat, [collar], skin, skin_faces, limbs, neck=neck)
    middles = shell[kept].mean(axis=1)
    found += [len(band), bool(np.abs(np.degrees(np.arctan2(middles[:, 2], middles[:, 0])) - 90.0).min() > 15.0)]
    shell, kept, _ = layered.outer_kept(*scarf, [collar], skin, skin_faces, limbs, neck=neck)
    return found + [layered.crossings_of((shell, kept), [collar])[1][0]]


def layered_stays_on():
    """[a tube garment over three frames: still, bobbing 2 cm down with the skin under it, then its top 5 cm down
    with the skin back up: its top's drops per frame against the skin, its lowest part's, whether it stays on; the
    same read on heights alone; a garment only bobbing with the skin stays on]."""
    points, faces = tube(0.12, 0.0, 0.3)
    skin = tube(0.10, 0.0, 0.3)[0]
    top = points[:, 1] > 0.27
    slid = points.copy()
    slid[top, 1] -= 0.05
    bob = [0.0, -0.02, 0.0]
    skins = np.stack([skin + [0.0, drop, 0.0] for drop in bob])
    walking = np.stack([points, points + [0.0, -0.02, 0.0], slid])
    run = {"cloth": walking, "cloth/faces": faces, "cloth/rest": points}
    found = layered.walked(run, ["cloth"], skins)["cloth"]
    heights = layered.walked(run, ["cloth"])["cloth"]
    bobbing = layered.walked({**run, "cloth": np.stack([points, points + [0.0, -0.02, 0.0], points])}, ["cloth"],
                             skins)["cloth"]
    return [found["top_drop_m"], found["low_drop_m"], found["stays_on"], heights["top_drop_m"], bobbing["stays_on"]]


def layered_rest_apart():
    """[one sheet of two 10 cm plates 1 mm apart (a hem lying on its own panel): the points near their own sheet before,
    those left after `rest_apart`, whether every pair then stands the contact distance apart, how far it moved a
    point at most (mm, rounded); one plate alone: the points it moved]."""
    rows = np.arange(21) * 0.005
    grid = np.stack(np.meshgrid(rows, rows, indexing="ij"), axis=-1).reshape(-1, 2)
    plate = np.c_[grid, np.zeros(len(grid))]
    cells = np.array([[row * 21 + column, row * 21 + column + 1, (row + 1) * 21 + column]
                      for row in range(20) for column in range(20)]
                     + [[row * 21 + column + 1, (row + 1) * 21 + column + 1, (row + 1) * 21 + column]
                        for row in range(20) for column in range(20)])
    points = np.r_[plate, plate + [0.0, 0.0, 0.001]]
    faces = np.r_[cells, cells + len(plate)]
    moved, before, left = layered.rest_apart(points, faces, 0.003)
    alone = layered.rest_apart(plate, cells, 0.003)[0]
    return [before, left, len(layered.own_near(moved, faces, 0.003)[0]) == 0,
            round(float(1000 * np.linalg.norm(moved - points, axis=1).max())),
            int((np.linalg.norm(alone - plate, axis=1) > 0).sum())]


def layered_outer_over_inner():
    """[an outer model lying 2 cm inside the sheet under it (the inner garment bulging past it), open down its front
    (a 60 degree slit): its kept shell faces the outermost, all at least the shell's reach (less a grid step) off that
    sheet, crossing it nowhere, kept only where the outer model lies under them (none 3 cm past its hems, none across
    its slit), and the tubes' own crossings counted]."""
    skin, skin_faces = tube(0.07, 0.0, 0.3)
    inner = tube(0.10, 0.0, 0.3)
    points, faces = tube(0.08, 0.1, 0.2)
    turns = np.arctan2(points[faces].mean(axis=1)[:, 2], points[faces].mean(axis=1)[:, 0])
    model = (points, faces[np.abs(turns) > np.radians(30.0)])
    shell, kept, _ = layered.outer_kept(*model, [inner], skin, skin_faces, np.full(len(skin), "trunk"))
    middles = shell[kept].mean(axis=1)
    off = np.linalg.norm(middles[:, [0, 2]], axis=1) - 0.10
    return [bool(off.min() >= worn.SHELL_REACH_M - worn.SHELL_VOXEL_M),
            layered.crossings_of((shell, kept), [inner])[1][0],
            bool(middles[:, 1].min() > 0.07 and middles[:, 1].max() < 0.23),
            bool(np.abs(np.arctan2(middles[:, 2], middles[:, 0])).min() > np.radians(15.0)),
            layered.crossings_of(tube(0.12, 0.0, 0.3), [inner])[1][0],
            bool(layered.crossings_of((inner[0] * [1.3, 1.0, 0.8], inner[1]), [inner])[1][0] > 0)]


def layered_lining_dropped():
    """[a garment with a lining wall 4 cm inside its own (c's coat's back lining): its sheet one piece, every point at
    least the shell's reach (less a grid step) off the body's axis past the lining, none on the lining]."""
    import trimesh
    skin, skin_faces = tube(0.06, 0.0, 0.3)
    model = layered.joined([tube(0.12, 0.05, 0.25), tube(0.08, 0.08, 0.22)])
    sheet, faces = layered.sheet_of(*model, skin, skin_faces, np.full(len(skin), "trunk"))
    radii = np.linalg.norm(sheet[:, [0, 2]], axis=1)
    return [len(trimesh.Trimesh(sheet, faces, process=False).split(only_watertight=False)),
            bool(radii.min() >= 0.12 - worn.SHELL_VOXEL_M)]


def layered_legs_apart():
    """[a pair of trousers round two legs 2.7 cm apart at the top (the man's thighs at 0.7 m) and a trunk over them,
    the legs' inner walls 3 mm apart there, splaying to their hems: the sheet one piece, two loops round the legs 3 cm
    under the legs' top, every point outside the legs' skin; a skirt's hem crossing between the legs, or one trunk:
    no parting]."""
    import trimesh
    legs = [tube(0.06, 0.0, 0.3) for _ in range(2)]
    models = [tube(0.072, 0.05, 0.27) for _ in range(2)]
    for side, (leg, model) in zip((1.0, -1.0), zip(legs, models)):
        for points in (leg[0], model[0]):
            points[:, 0] += side * (0.0735 + 0.3 * np.maximum(0.25 - points[:, 1], 0.0))
    skin, skin_faces = layered.joined([*legs, tube(0.135, 0.27, 0.45)])
    limbs = np.repeat(["Leftleg", "Rightleg", "trunk"], len(legs[0][0]))
    sheet, faces = layered.sheet_of(*layered.joined([*models, tube(0.15, 0.25, 0.4)]), skin, skin_faces, limbs)
    section = trimesh.Trimesh(sheet, faces, process=False).section(plane_origin=[0, 0.22, 0], plane_normal=[0, 1, 0])
    axes = [side * (0.0735 + 0.3 * np.maximum(0.25 - sheet[:, 1], 0.0)) for side in (1.0, -1.0)]
    inside = [(np.hypot(sheet[:, 0] - axis, sheet[:, 2]) < 0.06) & (sheet[:, 1] < 0.27) for axis in axes]
    skirt = tube(0.2, 0.0, 0.25)[0]
    return [len(trimesh.Trimesh(sheet, faces, process=False).split(only_watertight=False)), len(section.discrete),
            bool(not (inside[0] | inside[1]).any()), layered.legs_parted(skirt, skin, skin_faces, limbs) is None,
            layered.legs_parted(skin, skin, skin_faces, np.full(len(skin), "trunk")) is None]


def layered_crotch_in_flesh():
    """[a pair of trousers over a top (two legs and a trunk, as `layered_legs_apart`), its model drawn 1 cm inside the
    trunk's skin from 0.30 to 0.36 m (a's jeans' crotch, TRELLIS.2 drawn on pressed flesh): its sheet's kept faces hold
    that band all round (every 30 degree turn), and every kept point there lies outside the skin]."""
    legs = [tube(0.06, 0.0, 0.3) for _ in range(2)]
    models = [tube(0.072, 0.05, 0.27) for _ in range(2)]
    for side, (leg, model) in zip((1.0, -1.0), zip(legs, models)):
        for points in (leg[0], model[0]):
            points[:, 0] += side * (0.0735 + 0.3 * np.maximum(0.25 - points[:, 1], 0.0))
    skin, skin_faces = layered.joined([*legs, tube(0.135, 0.27, 0.45)])
    limbs = np.repeat(["Leftleg", "Rightleg", "trunk"], len(legs[0][0]))
    trunk = tube(0.15, 0.25, 0.4)
    trunk[0][:, [0, 2]] *= np.where((trunk[0][:, 1] > 0.29) & (trunk[0][:, 1] < 0.37), 0.125 / 0.15, 1.0)[:, None]
    top = tube(0.15, 0.38, 0.45)
    shell, kept, _ = layered.outer_kept(*layered.joined([*models, trunk]), [top], skin, skin_faces, limbs)
    middles = shell[kept].mean(axis=1)
    band = (middles[:, 1] > 0.31) & (middles[:, 1] < 0.35)
    turns = np.floor((np.degrees(np.arctan2(middles[band, 2], middles[band, 0])) + 180.0) / 30.0).astype(int)
    radii = np.linalg.norm(shell[np.unique(kept[band])][:, [0, 2]], axis=1)
    return [len(np.unique(turns)), bool(len(radii) and radii.min() > 0.135)]


def layered_hood_parted():
    """[a hoodie's model (its body a 5 mm thick wall 1.5 to 2 cm off the neck's skin, its hood a 5 mm thick wall 3 to
    3.5 cm off it behind the neck from 10 cm under the shoulders): no parting for its body alone; its hood's points read
    behind the neck as hood (share) and none of its body's; the places 1.3 cm off the body behind the neck, in front of it and over
    the neckline's top, and 9 mm off the body behind the neck (at the mantle's parting height, within the parting's
    start of the garment's own cloth) parted [True, False, False, False]; the mantle laid on the yoke's skin only (its lowest over the yoke's
    foot), behind the neck, at the body's room off the skin (mm)]."""
    joints, names = joints_at(NECK_AND_ARMS)
    skin, skin_faces = tube(0.07, 1.0, 1.6, 64, 61)
    weights = np.zeros((len(skin), len(names)))
    weights[:, names.index("Neck1")] = skin[:, 1] > 1.35
    weights[:, names.index("LeftArm")] = skin[:, 1] <= 1.35
    body = layered.joined([tube(0.09, 1.05, 1.6, 64, 56), tube(0.085, 1.05, 1.6, 64, 56)])
    hood = [tube(radius, 1.33, 1.58, 64, 26) for radius in (0.105, 0.10)]
    hood = layered.joined([(points, faces[(points[faces][:, :, 2] < 0.0).all(axis=1)]) for points, faces in hood])
    model, model_faces = layered.joined([body, hood])
    parted, hooded, (mantle, _) = layered.hood_parted(model, model_faces, skin, skin_faces, weights, joints, names)
    places = np.array([[0.0, 1.40, -0.103], [0.0, 1.40, 0.103], [0.0, 1.52, -0.103], [0.0, 1.40, -0.099]])
    off = worn.signed_off(mantle, skin, skin_faces)[0]
    return [layered.hood_parted(*body, skin, skin_faces, weights, joints, names) is None,
            round(float(hooded[len(body[0]):][hood[0][:, 2] < 0.0].mean()), 1), int(hooded[:len(body[0])].sum()),
            parted(places).tolist(), bool(mantle[:, 2].max() < 0.0 and mantle[:, 1].min() > 1.34),
            round(1000.0 * float(np.median(off)))]


def layered_hood_pocket():
    """[a closed shell's three walls round a neck (an outer one looking out, a pocket's inner wall and a garment's
    inside, both looking in), each with a 4 by 4 patch the verdict drops: the share of the pocket wall's patch read as a
    pocket, then the faces read so of the outer wall's patch (a speck) and of the whole inside (larger than a patch
    sides_settled gives away); a parting kept everywhere withheld within its reach of the pocket's wall and not past
    it (`unpocketed`)]."""
    skin, skin_faces = tube(0.07, 1.0, 1.4, 64, 30)
    outer, pocket = tube(0.10, 1.0, 1.4, 64, 30), tube(0.09, 1.0, 1.4, 64, 30)
    inside = tube(0.085, 1.0, 1.4, 64, 30)
    shell, faces = layered.joined([outer, (pocket[0], pocket[1][:, ::-1]), (inside[0], inside[1][:, ::-1])])
    each = len(outer[1])
    patch = np.zeros(each, bool)
    patch[np.add.outer(np.arange(4) * 128, np.arange(8)).ravel()] = True
    kept = np.concatenate([~patch, ~patch, np.zeros(each, bool)])
    found = layered.pockets(kept, shell, faces, skin, skin_faces)
    wall = shell[faces[each:2 * each][patch]].mean(axis=1)
    out = wall[0] * np.array([1.0, 0.0, 1.0]) / np.linalg.norm(wall[0, [0, 2]])
    places = wall[:1] + np.outer([0.0, 0.5, 2.0], out) * layered.HOOD_PART_FROM_M
    withheld = layered.unpocketed(lambda at: np.ones(len(at), bool), wall)
    return [round(float(found[each:2 * each][patch].mean()), 2), int(found[:each].sum()),
            int(found[2 * each:].sum()), withheld(places).tolist()]

def layered_shoulder_in_flesh():
    """[a jacket's model over a top, drawn 1 cm inside the skin from 0.12 to 0.18 m (a's puffer's shoulders, drawn on
    her earlier body, inside her new one): its sheet's kept faces hold that band all round (every 30 degree turn), and
    every kept point there lies outside the top]."""
    skin, skin_faces = tube(0.07, 0.0, 0.3, 64, 30)
    top = tube(0.08, 0.0, 0.3, 64, 30)
    points, faces = tube(0.10, 0.05, 0.25, 64, 30)
    band = (points[:, 1] > 0.12) & (points[:, 1] < 0.18)
    points[band, 0] *= 0.06 / 0.10
    points[band, 2] *= 0.06 / 0.10
    shell, kept, _ = layered.outer_kept(points, faces, [top], skin, skin_faces, np.full(len(skin), "trunk"))
    middles = shell[kept].mean(axis=1)
    held = (middles[:, 1] > 0.13) & (middles[:, 1] < 0.17)
    turns = np.floor((np.degrees(np.arctan2(middles[held, 2], middles[held, 0])) + 180.0) / 30.0).astype(int)
    radii = np.linalg.norm(shell[np.unique(kept[held])][:, [0, 2]], axis=1)
    return [len(np.unique(turns)), bool(len(radii) and radii.min() > 0.08)]


def layered_cuff_over_sleeve():
    """[a sleeve round an arm with a cuff turned back 5.5 cm out over its lower third (the man's hoodie's cuff, its
    shell's inner side 4 cm over the sleeve's, its outer side past OUTERMOST_REACH_M): no point of the sheet on the
    sleeve under the cuff]."""
    skin, skin_faces = tube(0.06, 0.0, 0.3)
    model = layered.joined([tube(0.08, 0.05, 0.25), tube(0.135, 0.05, 0.12)])
    sheet, _ = layered.sheet_of(*model, skin, skin_faces, np.full(len(skin), "Leftarm"))
    under = (sheet[:, 1] > 0.06) & (sheet[:, 1] < 0.11) & (np.linalg.norm(sheet[:, [0, 2]], axis=1) < 0.11)
    return [int(under.sum())]


def layered_waist_outside_skin():
    """[a waistband drawn 30 mm inside a coarse skin (faces 2 cm across, the man's waist's 1.5 cm; his trousers' waist,
    TRELLIS.2 drawn on pressed flesh), its top slanting 2 cm either way: its sheet one piece, every point outside the
    skin, half of them at least the shell's reach (less a grid step) out, none past the model's own top and bottom by
    more than the reach and a grid step, its top rim at most 5% longer than the circle the shell's reach round the
    skin (its slant adds under 1%)]."""
    import trimesh
    skin, skin_faces = tube(0.10, 0.0, 0.3, count=32, rows=16)
    points, model_faces = tube(0.07, 0.1, 0.2)
    turns = np.arctan2(points[:, 2], points[:, 0])
    points[:, 1] += 0.2 * (points[:, 1] - 0.1) * np.cos(turns)  # its top slanting 2 cm either way, as a waistband's
    model = (points, model_faces)
    sheet, faces = layered.sheet_of(*model, skin, skin_faces, np.full(len(skin), "trunk"))
    radii = np.linalg.norm(sheet[:, [0, 2]], axis=1)
    past = worn.SHELL_REACH_M + worn.SHELL_VOXEL_M
    edges = trimesh.Trimesh(sheet, faces, process=False).edges_sorted
    unique, counts = np.unique(edges, axis=0, return_counts=True)
    rim = unique[counts == 1]
    top = rim[sheet[rim].mean(axis=1)[:, 1] > 0.15]
    circle = 2.0 * np.pi * (0.10 + worn.SHELL_REACH_M)
    return [len(trimesh.Trimesh(sheet, faces, process=False).split(only_watertight=False)),
            bool(radii.min() > 0.10 and np.median(radii) >= 0.10 + worn.SHELL_REACH_M - worn.SHELL_VOXEL_M),
            bool(sheet[:, 1].min() >= 0.1 - past and sheet[:, 1].max() <= 0.22 + past),
            bool(np.linalg.norm(sheet[top[:, 0]] - sheet[top[:, 1]], axis=1).sum() <= 1.05 * circle)]


def layered_rest_outside_skin():
    """[a sheet's rest on a model drawn 3 cm inside the skin below and 2 cm outside it above (the man's trousers'
    waist drawn on pressed flesh, their ease over it): below, every rest point at least the cloth's thickness (less a
    millimetre) off the skin; above, the rest nearer the model than the start (its median more than half the 1 cm
    ease in: laid stiffly over the model's folds, `layered_rest_keeps_edges`, it stops some 3 mm short); no rest
    triangle collapsed on a coarse skin (each with an area, Newton's own test as worn.py's builder meets it: snapped
    to their nearest skin points, the man's trousers' 4818 points fell on 539 places and Newton refused the sheet)]."""
    from tools.characters import garments
    skin, skin_faces = tube(0.10, 0.0, 0.3, count=32, rows=16)
    start, faces = tube(0.13, 0.05, 0.25)
    model = layered.joined([tube(0.07, 0.05, 0.15), tube(0.12, 0.15, 0.25)])
    rest = layered.rest_of(start, faces, *model, skin, skin_faces)
    radii = np.linalg.norm(rest[:, [0, 2]], axis=1)
    low, high = start[:, 1] < 0.13, start[:, 1] > 0.17

    def areas(points):
        corners = points[faces]
        return 0.5 * np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
    return [bool(radii[low].min() >= 0.10 + garments.THICKNESS_M - 0.001),
            bool(np.median(radii[high]) < 0.125),
            bool((areas(rest.astype(np.float32)) > 0.0).all())]


def layered_hood_over_outer():
    """[a hoodie's sheet (a body tube 8.5 cm round to 25 cm, its hood a tube 13 cm round from 26 to 34 cm) under a
    jacket's model 10 cm round to 35 cm: the hood lies out over the model (`layered.body_under`); the jacket's kept
    shell, made over the hoodie's body alone, stands nowhere past the model's shell (made over the hood the man's
    jacket's sheet stood 7 to 11 cm off his shoulders, #223 layer); a scarf open behind the neck over a collar is
    closed there (`behind_neck`) when no hood lies out over it there, and not where one does (`under_hood`)]."""
    skin, skin_faces = tube(0.07, 0.0, 0.4)
    outer = tube(0.10, 0.05, 0.35)
    inner = layered.joined([tube(0.085, 0.0, 0.25), tube(0.13, 0.26, 0.34)])
    body_of, lying = layered.body_under([inner], *outer, skin, skin_faces, [inner[0][:, 1] > 0.255],
                                        np.array([0.0, 0.25, 0.0]))
    shell, kept, _ = layered.outer_kept(*outer, body_of, skin, skin_faces, np.full(len(skin), "trunk"))
    radius = np.linalg.norm(shell[kept].mean(axis=1)[:, [0, 2]], axis=1)
    neck_skin, neck_faces = tube(0.05, 0.0, 0.3)
    collar, neck = tube(0.08, 0.0, 0.2), (np.zeros(3), np.array([0.0, 0.3, 0.0]))
    points, faces = tube(0.10, 0.12, 0.18)
    turns = np.degrees(np.arctan2(points[faces].mean(axis=1)[:, 2], points[faces].mean(axis=1)[:, 0]))
    scarf = (points, faces[np.abs(turns + 90.0) > 45.0])
    hood = np.array([[0.12 * np.cos(np.radians(turn)), height, 0.12 * np.sin(np.radians(turn))]
                     for turn in np.arange(-180.0, 1.0, 5.0) for height in (0.13, 0.15, 0.17)])
    bands = [len(layered.outer_kept(*scarf, [collar], neck_skin, neck_faces, np.full(len(neck_skin), "trunk"),
                                    neck=neck, lying=given)[2]) for given in (None, hood)]
    return [bool(len(lying) > 0), bool(radius.max() <= 0.10 + worn.SHELL_REACH_M + worn.SHELL_VOXEL_M),
            bands[0] > 0, bands[1]]


def layered_over_top():
    """[a shell 9 cm round the neck from 10 cm under its joint to 10 cm over it, and one 25 cm round, over a jacket's
    model reaching 2 cm over the joint (`layered.over_top`): the lowest and highest heights (m over the joint) of the
    near shell's faces over the model's top edge less a grid step, and how many of the far shell's (the jacket ends at
    its top edge, never climbing over a hood rising out of its collar: b's sheets crossed 312 times there, #223
    12-16)]."""
    near, far, model = tube(0.09, -0.1, 0.1, rows=41), tube(0.25, -0.1, 0.1, rows=41), tube(0.06, -0.1, 0.02)[0]
    flagged = layered.over_top(*near, model, np.zeros(3))
    heights = near[0][near[1]].mean(axis=1)[:, 1]
    return [round(float(heights[flagged].min()), 3), round(float(heights[~flagged].max()), 3),
            int(layered.over_top(*far, model, np.zeros(3)).sum())]


def layered_collar_stands_under_hood():
    """[a jacket's model 10 cm round to 35 cm over a hoodie's sheet whose hood (13 cm round, 26 to 34 cm) lies out
    over it, the neck joint at 20 cm (`layered.body_under`, `layered.over_sheet`): with the hood lying over it and with
    none, whether the model is laid as given (its collar standing, never turned under the hood) and the sheet's top
    (m): under the hood's foot with it (`layered.in_hood`: ended at the collar's top, b's jacket's sheet crossed his
    hood 462 times round its foot, #223 12-18), at the collar's with none (turned down under the hood's fold wherever
    some of its points lay at the neck joint, b's dressed jacket's collar, 6515 points, had no stand round his neck
    and the jacket sank 2 cm in the lead-in, #223 12-18)]."""
    skin, skin_faces = tube(0.07, 0.0, 0.4)
    outer = tube(0.10, 0.05, 0.35)
    inner = layered.joined([tube(0.085, 0.0, 0.25), tube(0.13, 0.26, 0.34)])
    neck = (np.array([0.0, 0.2, 0.0]), np.array([0.0, 0.4, 0.0]))
    body_of, lying = layered.body_under([inner], *outer, skin, skin_faces, [inner[0][:, 1] > 0.255], neck[0])
    found = [len(lying) > 0]
    for given in (lying, np.zeros((0, 3))):
        (start, _), laid = layered.over_sheet(*outer, body_of, skin, skin_faces, np.full(len(skin), "trunk"),
                                              neck=neck, lying=given)
        found += [bool(np.array_equal(laid[0][:len(outer[0])], outer[0])), round(float(start[:, 1].max()), 2)]
    return found


def layered_hood_room_reaches_left_out_faces():
    """[a hoodie's sheet, one tube 8.5 cm round to 24 cm and its hood 13 cm round from 26 to 34 cm lying out over a
    jacket's model (10 cm round), the row joining them at 25 cm standing out 14 cm under the hood's foot (`layered.
    body_under`): the hood's room's farthest reach off the neck's axis (m) and its lowest height (m): every corner of
    a face left out, the joining row's 14 cm and 25 cm (read from the lying points alone, 13 cm and 26 cm: b's
    jacket's sheet, kept from 20.6 cm out where his lying hood reached 20.3 cm and its joining faces 21.3 cm, crossed
    them 3 times, #223 12-18 b7)]."""
    skin, skin_faces = tube(0.07, 0.0, 0.4)
    outer = tube(0.10, 0.05, 0.35)
    inner, inner_faces = tube(0.085, 0.0, 0.34, rows=35)
    across = np.where(inner[:, 1] > 0.255, 0.13, np.where(inner[:, 1] > 0.245, 0.14, 0.085))
    inner = inner * np.column_stack([across / 0.085, np.ones(len(inner)), across / 0.085])
    _, lying = layered.body_under([(inner, inner_faces)], *outer, skin, skin_faces, [inner[:, 1] > 0.255],
                                  np.array([0.0, 0.2, 0.0]))
    return [round(float(np.hypot(lying[:, 0], lying[:, 2]).max()), 3), round(float(lying[:, 1].min()), 3)]


def layered_hung_over_torso():
    """[a top's model, a tube 11 cm round drawn 1 cm inside a torso's skin (a tube 12 cm round) and 5 to 7 cm inside
    its bust (a bump 6 cm out in front between 30 and 36 cm up), hung over the torso's hull (`layered.hung`): every
    point at least the cloth's thickness off the torso's tube; its girth 15 cm under the bust, past the hang's slope
    from it, within the skin's there and a layer's room round (`girth_capped`, HANG_ROOM_M; hung free onto the hull,
    c's roll-neck's waist stood 4.9 cm deeper than its fitted model's, #223 12-19); 4 cm under the bust it hangs more
    than 3 cm off the skin
    (lifted onto the skin point by point it lay 3 mm off it, #223 tee29: a's tee clung under her bust); its back at
    the skin's 12 cm and the cloth's thickness; neighbours stay neighbours, no edge more than twice its length (moved
    out along the hull's face each lay nearest under, the front deep in the bust went partly forward and partly to
    the sides, an edge torn to 9.4 times its length)]."""
    from scipy.spatial import ConvexHull
    from tools.characters import garments
    skin, _ = tube(0.12, 0.0, 0.5, count=64, rows=51)
    front = np.clip(skin[:, 2] / 0.12, 0.0, 1.0) ** 4
    bump = np.clip(1.0 - np.abs(skin[:, 1] - 0.33) / 0.03, 0.0, 1.0) * front
    skin = skin + np.column_stack([np.zeros(len(skin)), np.zeros(len(skin)), 0.06 * bump])
    model, faces = tube(0.11, 0.05, 0.45, count=64, rows=41)
    spine = np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 0.0]])
    hull = (ConvexHull(skin).equations, np.ones(len(skin), bool), spine)
    hung, _ = layered.hung(model, skin, hull)
    out = np.linalg.norm(hung[:, [0, 2]], axis=1).min() >= 0.12 + garments.THICKNESS_M - 1e-6
    slab = (hung[:, 1] >= 0.14) & (hung[:, 1] < 0.16)
    lying = skin[(skin[:, 1] >= 0.14) & (skin[:, 1] < 0.16)]
    girth = layered.perimeter(hung[slab]) <= layered.perimeter(lying) + 2.0 * np.pi * layered.HANG_ROOM_M + 1e-6
    under_bust = np.flatnonzero((np.abs(model[:, 1] - 0.29) < 0.006) & (model[:, 2] > 0.109))
    back = np.flatnonzero(model[:, 2] < -0.109)
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    growth = (np.linalg.norm(hung[edges[:, 0]] - hung[edges[:, 1]], axis=1)
              / np.linalg.norm(model[edges[:, 0]] - model[edges[:, 1]], axis=1))
    thick = garments.THICKNESS_M
    return [bool(out), bool(girth), bool(hung[under_bust, 2].min() - 0.12 > 0.03),
            bool(np.abs(np.linalg.norm(hung[back][:, [0, 2]], axis=1) - 0.12 - thick).max() < 0.002),
            bool(growth.max() < 2.0)]


def sheet_bound_rest_hung():
    """[a top's model (a tube 11 cm round drawn inside a torso 12 cm round and 5 to 7 cm inside its bust, with a sleeve
    round an arm) as it is bound (`sheet_bound.model_rest`): 4 cm under the bust it lies more than 3 cm off the skin,
    as its sheet's hung model does (bound from the model as drawn, a's tee lay 5 to 8 cm inside her bust under its
    sheet and drew torn open there, #223 tee30); some of its points were hung; a lower garment's (the same tube with no
    sleeve) hung nowhere, within 2 mm of where it was drawn]."""
    skin, _ = tube(0.12, 0.0, 0.5, count=64, rows=51)
    front = np.clip(skin[:, 2] / 0.12, 0.0, 1.0) ** 4
    bump = np.clip(1.0 - np.abs(skin[:, 1] - 0.33) / 0.03, 0.0, 1.0) * front
    skin = skin + np.column_stack([np.zeros(len(skin)), np.zeros(len(skin)), 0.06 * bump])
    arm_path = np.column_stack([np.linspace(0.16, 0.4, 13), np.full(13, 0.45), np.zeros(13)])
    arm, _ = tube_along(arm_path, radius=0.04)
    sleeve, sleeve_faces = tube_along(arm_path, radius=0.05)
    names = ["Hips", "Spine1", "Spine2", "Chest", "Neck1", "LeftArm"]
    weights = np.zeros((len(skin) + len(arm), len(names)))
    weights[:len(skin), names.index("Spine2")] = 1.0
    weights[len(skin):, names.index("LeftArm")] = 1.0
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    for index, place in enumerate([(0, 0, 0), (0, 0.15, 0), (0, 0.3, 0), (0, 0.4, 0), (0, 0.5, 0), (0.15, 0.45, 0)]):
        joints[index, :3, 3] = place
    body = np.vstack([skin, arm])
    torso, torso_faces = tube(0.11, 0.05, 0.45, count=64, rows=41)
    top = np.vstack([torso, sleeve]), np.vstack([torso_faces, sleeve_faces + len(torso)])
    rest, _, hung_count = sheet_bound.model_rest(*top, body, weights, names, joints)
    under_bust = np.flatnonzero((np.abs(rest[:, 1] - 0.29) < 0.006) & (np.abs(rest[:, 0]) < 0.02) & (rest[:, 2] > 0.0))
    lower_rest, _, lower_count = sheet_bound.model_rest(torso, torso_faces, body, weights, names, joints)
    return [bool(len(under_bust) and rest[under_bust, 2].min() - 0.12 > 0.03), hung_count > 0,
            bool(lower_count == 0 and np.abs(lower_rest - sheet_bound.welded(torso, torso_faces)[0]).max() < 0.002)]


def layered_neck_cut():
    """[a top (a tube 13 cm round up to 50 cm, closed there by a lid across the inside of a neck 5.5 cm round, as a's
    TRELLIS.2 tee's collar fill ran across her neck) cut by `layered.neck_cut`: how many of its points still lie inside
    the neck (hung out over the torso's hull they drew as a ribbon across her throat; folded down inside her, as
    shards and a crumpled wedge up her neck), whether the cut's edge lies its seat out of the skin (a clean line, as
    `sheet_bound.cut_snapped` lays an open front's), and which open edges are read as necklines
    (`sheet_bound.neck_loops`: the cut, never the tube's hem; a neckline read as an open front draws a zip tape round
    the neck)]."""
    profile = np.array([[0.0, 0.0], [0.12, 0.0], [0.12, 0.44], [0.055, 0.47], [0.055, 0.7], [0.0, 0.7]])
    trunk = trimesh.creation.revolve(profile, sections=48)
    trunk.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))  # its axis up y
    arm = trimesh.creation.icosphere(2, 0.03).apply_translation([0.3, 0.45, 0.0])
    skin_mesh = trimesh.util.concatenate([trunk, arm])
    skin, skin_faces = np.asarray(skin_mesh.vertices), np.asarray(skin_mesh.faces)
    names = ["Spine2", "Neck1", "LeftArm"]
    weights = np.zeros((len(skin), len(names)))
    weights[:len(trunk.vertices), 0] = 1.0
    weights[:len(trunk.vertices)][skin[:len(trunk.vertices), 1] > 0.45, :] = [0.0, 1.0, 0.0]
    weights[len(trunk.vertices):, 2] = 1.0
    count = 48
    turns = np.linspace(0.0, 2 * np.pi, count, endpoint=False)
    rings = [(0.13, height) for height in np.linspace(0.10, 0.50, 21)] + [(radius, 0.50) for radius in
                                                                          np.linspace(0.13, 0.005, 26)[1:]]
    points = np.array([[radius * np.cos(turn), height, radius * np.sin(turn)] for radius, height in rings
                       for turn in turns])
    faces = []
    for ring in range(len(rings) - 1):
        for turn in range(count):
            a, b = ring * count + turn, ring * count + (turn + 1) % count
            faces += [[a, b + count, b], [a, a + count, b + count]]
    sleeve = trimesh.creation.icosphere(2, 0.04).apply_translation([0.3, 0.45, 0.0])
    faces = np.vstack([faces, np.asarray(sleeve.faces) + len(points)])
    points = np.vstack([points, sleeve.vertices])
    kept, kept_faces, _, _, edge = layered.neck_cut(points, faces, skin, skin_faces, weights, names)
    left = int(layered.neck_inside(kept, skin, skin_faces, weights, names).sum())
    seat = trimesh.proximity.closest_point(skin_mesh, kept[edge])[1] if edge.any() else np.zeros(0)
    welded, welded_faces, index = sheet_bound.welded(kept, kept_faces)
    on_cut = np.zeros(len(welded), bool)
    on_cut[index[edge]] = True
    necklines = sheet_bound.neck_loops(sheet_bound.open_edges(welded, welded_faces), on_cut)
    return [left, bool(edge.any() and np.abs(seat - layered.NECK_CUT_SEAT_M).max() < 1e-4), sorted(necklines)]


def sheet_bound_neck_line_cut():
    """[a top (a tube 13 cm round up to 50 cm, closed there by a lid across a neck 5.5 cm round, as a's TRELLIS.2
    tee's collar fill ran across her neck; over two of its 48 turns the lid's ring by the neck stands 2 cm up, as her
    tee's shoulder met its collar's front in a step) cut by `sheet_bound.neck_line_cut`: how many of its points still
    lie inside the neck, the most a kept point by the neck stands over the neckline's line (mm, the step cut down when
    under NECK_LINE_OVER_M; left, it crumpled into a tuft her sheet ran up her neck over, and the bind stood it up as a
    flap), the cut's edge's height range (mm: one line round the neck) and whether its edge is read as lying on the
    neck (`on_neck`, more than NECK_LOOP_SHARE of it, so its loop is a neckline), and how many of no points lie on
    it (0: a garment with no finished edge, c's wound scarf, asked trimesh for the nearest skin of none and failed)]."""
    profile = np.array([[0.0, 0.0], [0.12, 0.0], [0.12, 0.44], [0.055, 0.47], [0.055, 0.7], [0.0, 0.7]])
    trunk = trimesh.creation.revolve(profile, sections=48)
    trunk.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))  # its axis up y
    skin, skin_faces = np.asarray(trunk.vertices), np.asarray(trunk.faces)
    names = ["Spine2", "Neck1"]
    weights = np.zeros((len(skin), len(names)))
    weights[:, 0] = 1.0
    weights[skin[:, 1] > 0.45] = [0.0, 1.0]
    count = 48
    turns = np.linspace(0.0, 2 * np.pi, count, endpoint=False)
    rings = [(0.13, height) for height in np.linspace(0.10, 0.50, 21)] + [(radius, 0.50) for radius in
                                                                          np.linspace(0.13, 0.005, 26)[1:]]
    points = np.array([[radius * np.cos(turn), height + (0.02 if 0.055 < radius < 0.075 and turn < np.pi / 12
                                                           else 0.0), radius * np.sin(turn)]
                       for radius, height in rings for turn in turns])
    faces = []
    for ring in range(len(rings) - 1):
        for turn in range(count):
            a, b = ring * count + turn, ring * count + (turn + 1) % count
            faces += [[a, b + count, b], [a, a + count, b + count]]
    faces = np.asarray(faces)
    laid, keep, _, _ = sheet_bound.neck_line_cut(points, faces, skin, skin_faces, weights, names)
    kept = np.unique(faces[keep])
    left = int(layered.neck_inside(laid[kept], skin, skin_faces, weights, names).sum())
    near = kept[sheet_bound.on_neck(laid[kept], skin, skin_faces, weights, names, sheet_bound.NECK_LINE_REACH_M)]
    edge = sheet_bound.cut_edge(faces, keep, len(points))
    return [left, round(float(laid[near, 1].max() - 0.50) * 1000, 1), round(float(np.ptp(laid[edge, 1])) * 1000, 1),
            bool(sheet_bound.on_neck(laid[edge], skin, skin_faces, weights, names).mean()
                 > sheet_bound.NECK_LOOP_SHARE),
            len(sheet_bound.on_neck(np.zeros((0, 3)), skin, skin_faces, weights, names))]


def layered_rest_keeps_edges():
    """[a sheet's rest on a model drawn with folds (a tube 12 cm round, rippled 12 mm in and out 24 times round it,
    under a smooth start 13 cm round): its edges' start over rest at its 99th centile and most, each under 1.1 (laid
    with the shell's own spread, the folds left edges twice shorter than the start's, read as stretch the cloth never
    undoes)]."""
    skin, skin_faces = tube(0.08, 0.0, 0.3, count=32, rows=16)
    start, faces = tube(0.13, 0.05, 0.25, count=128, rows=30)
    points, model_faces = tube(0.12, 0.04, 0.26, count=512, rows=60)
    turns = np.arctan2(points[:, 2], points[:, 0])
    radii = 0.12 + 0.012 * np.sin(24.0 * turns)
    model = (np.c_[radii * np.cos(turns), points[:, 1], radii * np.sin(turns)], model_faces)
    rest = layered.rest_of(start, faces, *model, skin, skin_faces)
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)
    ratio = (np.linalg.norm(start[edges[:, 0]] - start[edges[:, 1]], axis=1)
             / np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1))
    return [bool(np.quantile(ratio, 0.99) < 1.1), bool(ratio.max() < 1.1)]


def layered_rest_under_build():
    """[a puffer sleeve's rest (a 6 cm model tube under a 7 cm start round a 3.5 cm arm) given its cloth: the nylon's
    drawn build (`sheet_bound.drawn_build`, mm), and the rest's median radius under the model by that build within a
    millimetre (laid onto the model, the drawn sleeve stood its build wider than its model all round: a's puffer's
    forearm 15.7 cm across drawn at rest, its model 13.2, #223 sleeve28); given no cloth, nearer the model than the
    start]. Breaks: `layered.under_model` ignoring the cloth; one spread round (`UNDER_ROUNDS` 1: a thin tube's turning
    moves held back)."""
    skin, skin_faces = tube(0.035, 0.0, 0.3, count=32, rows=16)
    start, faces = tube(0.07, 0.05, 0.25, count=64, rows=30)
    model = tube(0.06, 0.04, 0.26, count=256, rows=60)
    build = layered.under_model("nylon")
    found = [round(build * 1000, 1)]
    for depth, near in ((build, 0.06 - build), (layered.under_model(), 0.06)):
        rest = layered.rest_of(start, faces, *model, skin, skin_faces, depth=depth)
        middle = np.abs(rest[:, 1] - 0.15) < 0.05
        radius = float(np.median(np.linalg.norm(rest[middle][:, [0, 2]], axis=1)))
        found.append(abs(radius - near) < 0.001 if depth else radius < 0.07 - 0.0025)
    return found


def layered_rest_not_through_body():
    """[a sheet's rest over a box foot, its model drawn inside the foot, then under its sole: every rest point stays
    over the foot's top by the cloth's thickness (less a millimetre), never laid into or through it]."""
    from tools.characters import garments
    foot = trimesh.creation.box(extents=(0.12, 0.06, 0.12))
    foot.apply_translation([0.0, 0.03, 0.0])
    foot = foot.subdivide().subdivide().subdivide()
    across = np.linspace(-0.05, 0.05, 15)
    grid = np.array([[x, z] for x in across for z in across])
    faces = np.array([[row * 15 + col, row * 15 + col + 1, (row + 1) * 15 + col] for row in range(14)
                      for col in range(14)] + [[row * 15 + col + 1, (row + 1) * 15 + col + 1, (row + 1) * 15 + col]
                                               for row in range(14) for col in range(14)])
    start = np.c_[grid[:, 0], np.full(len(grid), 0.08), grid[:, 1]]
    found = []
    for height in (0.02, -0.02):
        model = np.c_[grid[:, 0], np.full(len(grid), height), grid[:, 1]]
        rest = layered.rest_of(start, faces, model, faces, foot.vertices, foot.faces)
        found.append(bool(rest[:, 1].min() >= 0.06 + garments.THICKNESS_M - 0.001))
    return found


def layered_crotch_closed():
    """[a flat sheet with a slot 1 cm across and 6 cm long down the legs' middle: its rims before and after
    `layered.crotch_closed`, the slot's added faces all within it, every directed edge used once (wound one way), the
    sheet's outer rim kept open]."""
    points, faces = flat_grid(count=21, step=0.005)
    centres = points[faces].mean(axis=1)
    slot = (np.abs(centres[:, 0] - 0.05) < 0.005) & (centres[:, 1] > 0.02) & (centres[:, 1] < 0.08)
    faces = faces[~slot]

    def apart(at):
        return 2.0 * np.abs(at[:, 0] - 0.05), np.zeros(len(at))
    closed_points, closed = layered.crotch_closed(points, faces, (apart, None, None))
    added = closed[len(faces):]
    middles = closed_points[added].mean(axis=1)
    directed = closed[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2)
    outer = [loop for loop in cloth_mesh.rims(closed) if np.abs(closed_points[loop, 0] - 0.05).max() > 0.04]
    return [len(cloth_mesh.rims(faces)), len(cloth_mesh.rims(closed)),
            bool(len(added) and (np.abs(middles[:, 0] - 0.05) < 0.005).all()),
            bool(len(np.unique(directed, axis=0)) == len(directed)), len(outer) == 1]


def layered_out_of_shoes():
    """[a hem patch standing in a box shoe's top: how many of its points start inside the shoe's hull, every point
    then at least the cloth's thickness out of it, each lifted straight up (never sideways or down), its longest edge
    over its start, the hulls of a body with no shoes; a small patch 4 mm inside the shoe's upright side, 3 cm under its
    top: its most moved (mm) lifted as an outer garment's and the shorter way (an innermost garment's); of the hem
    patch's faces, how many `clear_of_shoes` keeps and how many it has]."""
    from tools.characters import garments
    shoe = trimesh.creation.box(extents=[0.1, 0.06, 0.24])
    shoe.apply_translation([0.0, 0.03, 0.0])
    skin = trimesh.creation.box(extents=[0.05, 0.05, 0.05])
    skin.apply_translation([0.0, 0.3, 0.0])
    body = {"bind": np.asarray(skin.vertices), "faces": np.asarray(skin.faces), "frames": np.asarray(skin.vertices)[None]}
    shod = {**body, "shoe/bind": np.asarray(shoe.vertices), "shoe/faces": np.asarray(shoe.faces),
            "shoe/frames": np.asarray(shoe.vertices)[None]}
    planes = layered.shoe_planes(shod)
    grid, faces = flat_grid(count=15, step=0.01)
    hem = np.c_[grid[:, 0] - 0.07, grid[:, 1] + 0.03, np.full(len(grid), 0.05)]
    out = layered.out_of_shoes(hem, faces, planes)
    side = np.array([[0.046, 0.03, 0.0], [0.046, 0.03, 0.01], [0.046, 0.035, 0.0]])
    side_faces = np.array([[0, 1, 2]])
    edges = faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2)
    longest = np.max(np.linalg.norm(np.diff(out[edges], axis=1), axis=2)
                     / np.linalg.norm(np.diff(hem[edges], axis=1), axis=2))
    heights = [(points @ planes[0][:, :3].T + planes[0][:, 3]).max(axis=1) for points in (hem, out)]
    return [int((heights[0] < 0.0).sum()), bool(heights[1].min() >= garments.THICKNESS_M - 1e-9),
            bool(np.allclose(out[:, [0, 2]], hem[:, [0, 2]])), round(float(longest), 2), len(layered.shoe_planes(body)),
            [round(float(np.linalg.norm(layered.out_of_shoes(side, side_faces, planes, shorter=shorter) - side,
                                        axis=1).max()) * 1000, 1) for shorter in (False, True)],
            [int(layered.clear_of_shoes(hem, faces, planes).sum()), len(faces)]]


def layered_hemmed_on_shoes():
    """[a trouser leg seen from the side (an upright grid) run down into a box shoe's hull 6 cm tall and on behind
    its heel to the floor, with a strip along the floor out past the shoe's toe (joined to the leg only through the
    hull, as c's forefoot tube) and a loose patch over the toe: its kept faces with a corner within the cloth's
    thickness of the hull, the toe strip's faces kept, the loose patch's faces kept and its own, the lowest kept
    point (mm: the leg's hem level on the shoe's top, behind the heel too); the floor 5 cm up, the lowest kept point
    over it (mm, at least layered.HEM_FLOOR_M); a skin box half in the hull with a model 5 mm under it: its covered
    skin points in the hull without the shoes given and with them]."""
    from tools.characters import garments
    shoe = trimesh.creation.box(extents=[0.1, 0.06, 0.24])
    shoe.apply_translation([0.0, 0.03, 0.0])
    skin = trimesh.creation.box(extents=[0.05, 0.05, 0.05])
    skin.apply_translation([0.0, 0.3, 0.0])
    planes = layered.shoe_planes({"bind": np.asarray(skin.vertices), "faces": np.asarray(skin.faces),
                                  "frames": np.asarray(skin.vertices)[None], "shoe/bind": np.asarray(shoe.vertices),
                                  "shoe/faces": np.asarray(shoe.faces), "shoe/frames": np.asarray(shoe.vertices)[None]})
    grid, faces = flat_grid(count=41, step=0.01)
    side = np.c_[np.zeros(len(grid)), grid[:, 1], grid[:, 0] - 0.2]  # z -0.2 to 0.2, the shoe's heel at -0.12
    middles = side[faces].mean(axis=1)
    toe = (middles[:, 1] < 0.03) & (middles[:, 2] > 0.13)
    loose = (middles[:, 1] > 0.25) & (middles[:, 2] > 0.1)
    shape = (middles[:, 2] < 0.0) | (middles[:, 1] < 0.03) | loose  # the leg, its floor strip and the loose patch
    model_faces, toe, loose = faces[shape], toe[shape], loose[shape]
    kept = layered.hemmed_on_shoes(side, model_faces, planes, -1.0)
    heights = (side @ planes[0][:, :3].T + planes[0][:, 3]).max(axis=1)
    floored = layered.hemmed_on_shoes(side, model_faces, planes, 0.05)
    body, body_faces = trimesh.remesh.subdivide_to_size(*(lambda box: (box.vertices, box.faces))(
        trimesh.creation.box(extents=[0.06, 0.2, 0.06], transform=trimesh.transformations.translation_matrix(
            [0.0, 0.1, 0.0]))), 0.01)
    inner = trimesh.creation.box(extents=[0.05, 0.19, 0.05])
    inner.apply_translation([0.0, 0.1, 0.0])
    covered = [layered.covered_skin(np.asarray(inner.vertices), np.asarray(inner.faces), body, body_faces,
                                    shoes=given)[0] for given in ((), planes)]
    return [int((heights[model_faces[kept]] < garments.THICKNESS_M).any(axis=1).sum()), int((kept & toe).sum()),
            [int((kept & loose).sum()), int(loose.sum())], round(float(side[model_faces[kept], 1].min()) * 1000, 1),
            round(float(side[model_faces[floored], 1].min() - 0.05) * 1000, 1),
            [int(((points @ planes[0][:, :3].T + planes[0][:, 3]).max(axis=1) < 0.0).sum()) for points in covered]]


def layered_clear_of_floor():
    """[an upright hem patch hanging to 5 mm over the floor: the lowest kept point's height over the floor and the
    floor's clearance (mm), how many kept faces reach under it, how many faces it keeps]."""
    grid, faces = flat_grid(count=20, step=0.01)
    hem = np.c_[grid[:, 0], grid[:, 1] + 0.105, np.zeros(len(grid))]
    kept = layered.clear_of_floor(hem, faces, 0.1)
    lowest = hem[faces[kept]][..., 1].min() - 0.1
    return [[round(float(lowest) * 1000, 1), round(layered.HEM_FLOOR_M * 1000, 1)],
            int((hem[faces[kept]][..., 1] < 0.1 + layered.HEM_FLOOR_M).any(axis=1).sum()), int(kept.sum())]


def layered_topped_up_off_closest():
    """[points 2 mm inside a coarse box's top (its corners' normals slanting 55 degrees off it) and one 1 mm out past
    its top edge, topped up: those inside each at the cloth's thickness off it, all moved alike (straight up); the one
    by the edge at the thickness off it too]."""
    from tools.characters import garments
    box = trimesh.creation.box(extents=(0.2, 0.1, 0.2))
    across = np.linspace(-0.09, 0.09, 10)
    grid = np.array([[x, 0.048, z] for x in across for z in across] + [[0.101, 0.0505, 0.0]])
    lifted = layered.topped_up(grid, box.vertices, box.faces, garments.THICKNESS_M)
    off = -trimesh.proximity.signed_distance(box, lifted) - garments.THICKNESS_M
    moves = lifted[:-1] - grid[:-1]
    return [bool(np.abs(off[:-1]).max() < 1e-6), bool(np.abs(moves - moves[0]).max() < 1e-9), bool(abs(off[-1]) < 1e-6)]


def layered_topped_up_off_folded_skin():
    """[how far (mm) a point 1 cm under a closed skin's fold is moved (a box's top's middle pushed down through its
    bottom: the point's closest skin place is that tip, every face round it facing away from the point, and the point
    outside), and whether a point 2 mm inside the box's bottom is topped up to the cloth's thickness under it]."""
    from tools.characters import garments
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.1)).subdivide()
    points = box.vertices.copy()
    points[np.flatnonzero(np.isclose(points, [0.0, 0.05, 0.0]).all(axis=1)), 1] = -0.08
    skin = trimesh.Trimesh(points, box.faces, process=False)
    given = np.array([[0.0, -0.09, 0.0], [0.03, -0.048, 0.03]])
    lifted = layered.topped_up(given, skin.vertices, skin.faces, garments.THICKNESS_M)
    off = -trimesh.proximity.signed_distance(skin, lifted[1:])[0]
    return [round(float(np.linalg.norm(lifted[0] - given[0])) * 1000.0, 1),
            bool(abs(off - garments.THICKNESS_M) < 1e-6)]

def layered_waist_held():
    """[a pair of trousers' sheet (a tube, its top opening at 0.25 m, its hem at 0.05 m, resting 1 cm in from its
    start) on a trunk's skin: a lower garment, an arm's skin under it not; its top opening's points alone held (every
    one at 0.25 m), each within its start's distance from its rest and the slack, every other point free; its weights
    its nearest skin points' (rows summing to 1)]."""
    skin, skin_faces = tube(0.10, 0.0, 0.3, count=32, rows=16)
    start, faces = tube(0.13, 0.05, 0.25, count=64, rows=21)
    rest = start * [0.12 / 0.13, 1.0, 0.12 / 0.13]
    skin_weights = np.zeros((len(skin), 2))
    skin_weights[:, 0] = 1.0
    weights, tether = layered.waist_held(start, rest, faces, skin, skin_weights)
    held = np.isfinite(tether)
    trunk, arm = np.full(len(skin), "trunk"), np.full(len(skin), "Leftarm")
    return [layered.lower(start, skin, trunk), layered.lower(start, skin, arm),
            int(held.sum()), bool(np.allclose(start[held, 1], 0.25)),
            bool(np.allclose(tether[held], 0.01 + layered.BAND_SLACK_M, atol=1e-6)),
            bool(np.allclose(weights.sum(axis=1), 1.0))]


def layered_held_drop():
    """[a hold's four points, two held (tethers 15 mm and 5 mm), one free and one a yoke's (tether 20 mm, sinking 0.7
    with the LeftShoulder): how far each may stand under its skinned place (mm; inf: endlessly, the yoke's tether alone
    holding it), and whether the drop is float32 as the run reads it]."""
    sinks = np.array([[0.0, 0.0], [0.0, 0.0], [0.0, 0.0], [0.3, 0.7]])  # Chest, LeftShoulder
    drop = layered.held_drop(np.array([0.015, 0.005, np.inf, 0.020], np.float32), sinks)
    return [[round(float(value) * 1000, 1) for value in drop], drop.dtype == np.float32]


def layered_hem_held():
    """[a top's sheet (a trunk tube from its hem at 0.25 m to 0.45 m, resting 1 cm in from its start) and its sleeve (a
    tube 0.3 m off its middle from its cuff at 0.15 m to 0.30 m) over a trunk's and an arm's skin: how many points
    are held, every one on the trunk's hem at 0.25 m, each within its start's distance from its rest and the slack,
    every other point free; with the arm's skin read as the trunk's, whether the cuff is held instead]."""
    trunk_skin, arm_skin = tube(0.10, 0.2, 0.5, count=32, rows=16), tube(0.04, 0.1, 0.35, count=16, rows=12)
    arm_skin[0][:, 0] += 0.3
    skin, skin_faces = layered.joined([trunk_skin, arm_skin])
    trunk, sleeve = tube(0.13, 0.25, 0.45, count=64, rows=21), tube(0.05, 0.15, 0.30, count=32, rows=16)
    sleeve[0][:, 0] += 0.3
    start, faces = layered.joined([trunk, sleeve])
    rest = start.copy()
    rest[:len(trunk[0])] *= [0.12 / 0.13, 1.0, 0.12 / 0.13]
    limbs = np.repeat(["trunk", "Leftarm"], [len(trunk_skin[0]), len(arm_skin[0])])
    weights = np.ones((len(skin), 1))
    _, tether = layered.hem_held(start, rest, faces, skin, weights, limbs)
    held = np.isfinite(tether)
    _, misread = layered.hem_held(start, rest, faces, skin, weights, np.full(len(skin), "trunk"))
    return [int(held.sum()), bool(np.allclose(start[held, 1], 0.25) and held[:len(trunk[0])].sum() == held.sum()),
            bool(np.allclose(tether[held], 0.01 + layered.BAND_SLACK_M, atol=1e-6)),
            bool(np.isfinite(misread[len(trunk[0]):]).any())]


def layered_shoulder_held():
    """[a jacket's sheet over a ball's skin (0.10 m round; its top cap and its side band the left shoulder's, its
    bottom the chest's): a point 3 cm over the top, one 3 cm out from the side band (the neck's side, the clavicle's
    skin facing across) and one 3 cm under the bottom, each start 8 mm off its rest: which points are held (the top
    alone), the held one's tether (mm: its start's distance from its rest and the slack), its weights its nearest skin
    point's (rows summing to 1)]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.10)
    skin, skin_faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    names = ["Chest", "LeftShoulder", "LeftArm"]
    skin_weights = np.zeros((len(skin), 3))
    shoulder = (skin[:, 1] > 0.07) | (np.abs(skin[:, 1]) < 0.03)
    skin_weights[shoulder, 1], skin_weights[~shoulder, 0] = 1.0, 1.0
    rest = np.array([[0.0, 0.13, 0.0], [0.13, 0.0, 0.0], [0.0, -0.13, 0.0]])
    start = rest + [0.0, 0.008, 0.0]
    weights, tether = layered.shoulder_held(start, rest, np.zeros((0, 3), int), skin, skin_faces, skin_weights, names)
    return [np.isfinite(tether).tolist(), round(float(tether[0]) * 1000, 1),
            bool(np.allclose(weights.sum(axis=1), 1.0))]


def layered_yoke_sinks():
    """[a held yoke point 72% on the LeftShoulder, an unheld sleeve point on the LeftArm: whether the held point keeps
    its own weights to sink by, whether the unheld one has none]."""
    weights = np.array([[0.28, 0.72, 0.0], [0.0, 0.0, 1.0]])  # Chest, LeftShoulder, LeftArm
    sinks = layered.yoke_sinks(weights, np.array([True, False]))
    return [bool(np.allclose(sinks[0], weights[0])), bool(not sinks[1].any())]


def layered_trunk_held():
    """[a hem point 12 cm behind and 5 cm under the left hip joint, skinned 0.7 on the LeftLeg and 0.3 on the Hips, a
    jacket point 0.72 on the LeftShoulder and 0.28 on the Chest, and a sleeve point on the LeftArm, the first two held:
    the hem point's drop (mm) as the thigh flexes 30 degrees forward, carried by its weights as they were and as
    held; the held jacket point's weight on the Chest; the unheld sleeve point's on the LeftArm]."""
    names = ["Root", "Hips", "Spine1", "Chest", "LeftShoulder", "LeftArm", "LeftLeg"]
    parents = np.array([-1, 0, 1, 2, 3, 4, 1])
    weights = np.zeros((3, len(names)))
    weights[0, [6, 1]], weights[1, [4, 3]], weights[2, 5] = [0.7, 0.3], [0.72, 0.28], 1.0
    held = layered.trunk_held(weights, np.array([True, True, False]), names, parents)
    joint, point, turn = np.array([0.1, 0.9, 0.0]), np.array([0.1, 0.85, -0.12]), np.radians(30.0)
    turned = np.array([[1.0, 0.0, 0.0], [0.0, np.cos(turn), np.sin(turn)], [0.0, -np.sin(turn), np.cos(turn)]])
    flexed = joint + turned @ (point - joint)  # the thigh's down turned forward, its back down
    drop = lambda row: round(float(point[1] - (row[6] * flexed + (1.0 - row[6]) * point)[1]) * 1000.0, 1)  # noqa: E731
    return [drop(weights[0]), drop(held[0]), round(float(held[1, 3]), 2), round(float(held[2, 5]), 2)]


def layered_hoods_held():
    """[a hoodie's sheet made here (four points resting 1 cm under their start; its hem's first point held at 7 mm, the
    last two its hood lying out over the garment made next, their nearest skin the LeftShoulder's) and the same sheet
    worn in (unheld, its rest its start): the made one's tethers (mm, None free), its hood points' weight on the
    Chest, the worn-in one's tethers (None when left unheld)]."""
    names, parents = ["Hips", "Chest", "LeftShoulder"], np.array([-1, 0, 1])
    start = np.array([[0.0, 0.9, 0.1], [0.0, 1.2, 0.1], [0.0, 1.5, -0.15], [0.05, 1.5, -0.15]])
    rest = start - [0.0, 0.01, 0.0]
    skin = np.array([[0.0, 0.9, 0.0], [0.0, 1.45, -0.1]])
    skin_weights = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    hem = (np.array([[1.0, 0.0, 0.0]] * 4, np.float32), np.array([0.007, np.inf, np.inf, np.inf], np.float32))
    over = np.array([False, False, True, True])
    made = layered.hoods_held([("hoodie", start, rest, None, hem), ("worn", start, start, None, None)], [over, over],
                              skin, skin_weights, names, parents)
    weights, tether = made[0][4][:2]
    worn = None if made[1][4] is None else made[1][4][1]
    return [[round(float(each) * 1000, 1) if np.isfinite(each) else None for each in tether],
            [round(float(each), 2) for each in weights[2:, 1]],
            None if worn is None else [round(float(each) * 1000, 1) if np.isfinite(each) else None for each in worn]]


def layered_hood_front():
    """[a hoodie's sheet as an open tube 0.1 m round the neck (Neck1 at 1.5 m), its top opening at 1.6 m but for a V
    down to 1.45 m at its front: whether its V's lowest rim point is held, a point 2.5 cm under it, the back's rim
    point and a side's rim point at 1.6 m]."""
    angles = np.radians(np.arange(-180.0, 180.0, 15.0))
    tops = np.where(np.abs(angles) < np.radians(20.0), 1.45, 1.6)
    rows = 7
    points = np.array([[0.1 * np.sin(angle), 1.3 + row * (top - 1.3) / (rows - 1), 0.1 * np.cos(angle)]
                       for row in range(rows) for angle, top in zip(angles, tops)])
    count = len(angles)
    faces = np.array([face for row in range(rows - 1) for slot in range(count) for face in (
        [row * count + slot, row * count + (slot + 1) % count, (row + 1) * count + slot],
        [(row + 1) * count + slot, row * count + (slot + 1) % count, (row + 1) * count + (slot + 1) % count])])
    joints = np.tile(np.eye(4), (1, 1, 1))
    joints[0, :3, 3] = [0.0, 1.5, 0.0]
    held = layered.hood_front(points, faces, joints, ["Neck1"])
    front, back, side = (rows - 1) * count + 12, (rows - 1) * count, (rows - 1) * count + 6
    return [bool(held[front]), bool(held[front - count]), bool(held[back]), bool(held[side])]


def layered_neck_held():
    """[a scarf's sheet: a ring of 16 points 0.10 m round a neck (its foot at 1.40 m, its head at 1.50 m) at 1.45 m, two
    hanging ends 0.05 m in front of it at 1.20 m and 1.30 m, each point's start 2 mm off its rest: the ring's points
    held within its start's distance from its rest and the band's slack, each end free (mm: no tether);
    its weights its nearest skin points' (rows summing to 1)]."""
    turns = np.linspace(0.0, 2.0 * np.pi, 16, endpoint=False)
    ring = np.stack([0.10 * np.cos(turns), np.full(16, 1.45), 0.10 * np.sin(turns)], axis=1)
    rest = np.vstack([ring, [[0.0, 1.20, 0.05], [0.0, 1.30, 0.05]]])
    start = rest + [0.0, 0.002, 0.0]
    skin = np.array([[0.0, 1.45, 0.05], [0.0, 1.25, 0.10], [0.0, 1.0, 0.0]])
    skin_weights = np.array([[1.0, 0.0], [0.5, 0.5], [0.0, 1.0]])
    neck = (np.array([0.0, 1.40, 0.0]), np.array([0.0, 1.50, 0.0]))
    weights, tether = layered.neck_held(start, rest, np.zeros((0, 3), int), skin, skin_weights, neck)
    return [int(np.isclose(tether[:16], 0.002 + layered.BAND_SLACK_M, atol=1e-6).sum()),
            [round(float(value) * 1000, 1) for value in tether[[17, 16]]], True,
            bool(np.allclose(weights.sum(axis=1), 1.0))]


def layered_led_in():
    """[the run's body led in from the pictured pose: its first frame the arms at mannequin.POSE_DEG, its last lead
    frame within a lead step of the bind, the clip's own frames and start kept after it]."""
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    for side, sign in (("Left", 1.0), ("Right", -1.0)):
        shoulder = np.array([sign * 0.18, 1.42, 0.0])
        down = np.array([sign * np.sin(np.radians(20.0)), -np.cos(np.radians(20.0)), 0.0])
        for share, bone in zip((0.0, 0.3, 0.55), ("Arm", "ForeArm", "Hand")):
            joints[names.index(side + bone)][:3, 3] = shoulder + share * down
    bind = np.array([joints[index][:3, 3] for index in range(len(names))]) + [0.0, 0.0, 0.01]
    weights = np.eye(len(names))
    path = pathlib.Path("/tmp") / "layered_body.npz"
    np.savez(path, bind=bind, faces=np.zeros((0, 3), int), weights=weights, names=np.array(names), joints=joints,
             frames=np.repeat(bind[None], 3, axis=0), worlds=np.repeat(joints[None], 3, axis=0),
             clip_start=np.array(1))
    led = layered.led_in(np.load(path), frames=10)
    first = [round(mannequin.upper_arm_deg(led["worlds"][0], names, side), 1) for side in ("Left", "Right")]
    last = [round(mannequin.upper_arm_deg(led["worlds"][9], names, side), 1) for side in ("Left", "Right")]
    return [first, last, int(led["clip_start"]), bool(np.allclose(led["frames"][10:], bind)),
            bool(np.allclose(led["frames"][0], layered.pictured_pose(np.load(path))[0]))]


def two_legs(rings=24, around=24, radius=0.06):
    """Two open tubes 0.2 m apart (x), 0.8 m long (y) as one sheet, and its regions: the left leg at +x."""
    angles = np.linspace(0.0, 2.0 * np.pi, around, endpoint=False)
    heights = np.linspace(0.0, 0.8, rings)
    points, faces, regions = [], [], []
    for side, centre in ((0, 0.1), (1, -0.1)):
        start = len(points)
        for height in heights:
            for angle in angles:
                points.append([centre + radius * np.cos(angle), height, radius * np.sin(angle)])
                regions.append(sheet_bound.REGIONS.index(("left_leg", "right_leg")[side]))
        for ring in range(rings - 1):
            for step in range(around):
                a, b = start + ring * around + step, start + ring * around + (step + 1) % around
                faces += [[a, b, b + around], [a, b + around, a + around]]
    return np.array(points), np.array(faces), np.array(regions)


def sheet_bound_settled():
    """[a flat sheet (20 by 10 cm, 1 cm squares) the run settled with a band 4 cm wide bowed 5 cm up (its edges there
    up to 3.6 times their made length) and a model 2 mm over the made sheet bound on it as the draw takes it
    (`sheet_bound.made_as_settled`), then drawn on the settled sheet turned a quarter: the model's edges' most stretch
    over the model as drawn at rest, and the most any made point off the band moved (mm)]."""
    def grid(across, along):
        rows, columns = np.meshgrid(across, along, indexing="ij")
        points = np.column_stack([rows.ravel(), columns.ravel(), np.zeros(rows.size)])
        count = len(along)
        faces = [[row * count + column, (row + 1) * count + column, (row + 1) * count + column + 1,
                  row * count + column + 1] for row in range(len(across) - 1) for column in range(count - 1)]
        return points, np.array([[quad[0], quad[1], quad[2]] for quad in faces] + [[quad[0], quad[2], quad[3]]
                                                                                    for quad in faces])
    made, faces = grid(np.linspace(0.0, 0.2, 21), np.linspace(0.0, 0.1, 11))
    rest = made.copy()
    band = (rest[:, 0] > 0.08 + 1e-9) & (rest[:, 0] < 0.12 - 1e-9)
    rest[band, 2] = 0.05 * np.sin(np.pi * (rest[band, 0] - 0.08) / 0.04)
    sheet = sheet_bound.made_as_settled(made, rest, faces)
    model, model_faces = grid(np.linspace(0.01, 0.19, 37), np.linspace(0.01, 0.09, 17))
    model[:, 2] = 0.002
    pelvis = sheet_bound.REGIONS.index("pelvis")
    binding = sheet_bound.bound(model, np.full(len(model), pelvis), sheet, faces, np.full(len(sheet), pelvis))
    turn = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    at_rest, now = sheet_bound.drawn(binding, sheet, faces), sheet_bound.drawn(binding, rest @ turn.T, faces)
    edges = np.unique(np.sort(model_faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    stretch = (np.linalg.norm(now[edges[:, 0]] - now[edges[:, 1]], axis=1)
               / np.linalg.norm(at_rest[edges[:, 0]] - at_rest[edges[:, 1]], axis=1))
    return [round(float(stretch.max()), 2), round(float(np.abs(sheet - made)[~band].max()) * 1000, 1)]


def sheet_bound_fold_opened():
    """[a strip 10 cm wide made Z-folded (a base 30 cm long, a layer back over its end 5 mm up facing down, a layer
    forward again 1 cm up facing up), the run's settled rest the strip laid out flat (unstretched), and a model 2 mm
    over the base bound on it as the draw takes it (`sheet_bound.made_as_settled`), then drawn on the settled sheet
    turned a quarter: the model's edges' most stretch over the model as drawn at rest, and the most any base point
    15 cm or more from the fold moved (mm)]."""
    along, across = np.linspace(0.0, 0.48, 49), np.linspace(0.0, 0.1, 11)
    lengths, widths = np.meshgrid(along, across, indexing="ij")
    rest = np.column_stack([lengths.ravel(), widths.ravel(), np.zeros(lengths.size)])
    made = rest.copy()
    back = (rest[:, 0] > 0.3) & (rest[:, 0] <= 0.4 + 1e-9)
    made[back] = np.column_stack([0.6 - rest[back, 0], rest[back, 1], np.full(back.sum(), 0.005)])
    forward = rest[:, 0] > 0.4 + 1e-9
    made[forward] = np.column_stack([rest[forward, 0] - 0.2, rest[forward, 1], np.full(forward.sum(), 0.01)])
    count = len(across)
    quads = [[row * count + column, (row + 1) * count + column, (row + 1) * count + column + 1,
              row * count + column + 1] for row in range(len(along) - 1) for column in range(count - 1)]
    faces = np.array([[quad[0], quad[1], quad[2]] for quad in quads] + [[quad[0], quad[2], quad[3]] for quad in quads])
    sheet = sheet_bound.made_as_settled(made, rest, faces)
    model_along, model_across = np.meshgrid(np.linspace(0.01, 0.29, 57), np.linspace(0.01, 0.09, 17), indexing="ij")
    model = np.column_stack([model_along.ravel(), model_across.ravel(), np.full(model_along.size, 0.002)])
    columns = model_across.shape[1]
    model_quads = [[row * columns + column, (row + 1) * columns + column, (row + 1) * columns + column + 1,
                    row * columns + column + 1] for row in range(model_along.shape[0] - 1)
                   for column in range(columns - 1)]
    model_faces = np.array([[quad[0], quad[1], quad[2]] for quad in model_quads]
                           + [[quad[0], quad[2], quad[3]] for quad in model_quads])
    pelvis = sheet_bound.REGIONS.index("pelvis")
    binding = sheet_bound.bound(model, np.full(len(model), pelvis), sheet, faces, np.full(len(sheet), pelvis))
    turn = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    at_rest, now = sheet_bound.drawn(binding, sheet, faces), sheet_bound.drawn(binding, rest @ turn.T, faces)
    edges = np.unique(np.sort(model_faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    stretch = (np.linalg.norm(now[edges[:, 0]] - now[edges[:, 1]], axis=1)
               / np.linalg.norm(at_rest[edges[:, 0]] - at_rest[edges[:, 1]], axis=1))
    base = made[:, 0] <= 0.15 + 1e-9
    return [round(float(stretch.max()), 2), round(float(np.abs(sheet - made)[base].max()) * 1000, 1)]


def sheet_bound_carried():
    """[a model point is rebuilt exactly at its rest on the sheet at rest; a turned and moved sheet turns and moves
    the bound points with it]."""
    sheet, faces, regions = two_legs()
    angles = np.linspace(0.1, 6.0, 40)
    model = np.concatenate([np.stack([side * 0.1 + 0.065 * np.cos(angles), np.linspace(0.1, 0.7, 40),
                                      0.065 * np.sin(angles)], axis=1) for side in (1, -1)])
    model_regions = np.repeat([0, 1], 40)
    binding = sheet_bound.bound(model, model_regions, sheet, faces, regions)
    turn = trimesh.transformations.rotation_matrix(0.7, [0.3, 1.0, 0.2])[:3, :3]
    moved = sheet @ turn.T + [0.1, 0.2, -0.3]
    return [bool(np.abs(sheet_bound.drawn(binding, sheet, faces) - model).max() < 1e-9),
            bool(np.abs(sheet_bound.drawn(binding, moved, faces) - (model @ turn.T + [0.1, 0.2, -0.3])).max() < 1e-6)]


def sheet_bound_far_filled():
    """[a point far off its sheet (the left leg's axis) moves as the bound points round it on its own mesh do; it was
    not bound]."""
    sheet, faces, regions = two_legs()
    model = np.array([[0.165, 0.4, 0.0], [0.1, 0.4, 0.065], [0.035, 0.4, 0.0], [0.1, 0.4, -0.065], [0.1, 0.4, 0.0]])
    model_faces = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])
    binding = sheet_bound.bound(model, np.zeros(5, int), sheet, faces, regions)
    fill = sheet_bound.fill_of(model_faces, 5, np.linalg.norm(binding["offsets"][:, 0], axis=1) > sheet_bound.FAR_M)
    moved = sheet + [0.02, 0.03, 0.0]
    drawn = sheet_bound.filled(sheet_bound.drawn(binding, moved, faces), model, fill)
    return [bool(np.allclose(drawn[4], model[4] + [0.02, 0.03, 0.0])), fill["far"].tolist()]

def sheet_bound_far_turned():
    """[a leg's hem (its lowest three rings far: past its sheet's rim) turns with the leg's bound rings above it as the
    leg swings 0.6 rad forward and shifts (mm, the farthest hem point off the swung leg); it moved as the leg did]."""
    sheet, faces, _ = two_legs()
    leg = np.flatnonzero(sheet[:, 0] > 0.0)
    model, model_faces = sheet[leg], np.searchsorted(leg, faces[np.isin(faces, leg).all(axis=1)])
    fill = sheet_bound.fill_of(model_faces, len(model), model[:, 1] < 0.08)
    turn = trimesh.transformations.rotation_matrix(0.6, [1.0, 0.0, 0.0], [0.1, 0.8, 0.0])[:3, :3]
    swung = (model - [0.1, 0.8, 0.0]) @ turn.T + [0.1, 0.8, 0.0] + [0.02, 0.0, 0.03]
    drawn = sheet_bound.filled(swung, model, fill)
    off = float(np.linalg.norm(drawn - swung, axis=1).max())
    return [round(off * 1000, 2), bool(off < 1e-9)]


def sheet_bound_left_leg():
    """[the right leg's point follows its sheet; a left leg point between the legs, nearer the right leg's sheet,
    stays where the left leg's sheet holds it; points bound across regions; to the other leg]."""
    sheet, faces, regions = two_legs()
    model = np.array([[-0.17, 0.4, 0.0], [-0.03, 0.4, 0.0]])
    model_regions = np.array([1, 0])
    binding = sheet_bound.bound(model, model_regions, sheet, faces, regions)
    moved = sheet + np.where(regions[:, None] == 1, [0.0, 0.0, 0.05], 0.0)
    drawn = sheet_bound.drawn(binding, moved, faces)
    return [bool(np.allclose(drawn[0], model[0] + [0.0, 0.0, 0.05])), bool(np.allclose(drawn[1], model[1])),
            *sheet_bound.across_regions(binding, model_regions, faces, regions)]


def sheet_bound_kept_out():
    """[no point bound under a flat sheet (two walls 4 and 10 mm under it) lies under it once the sheet folds 60
    degrees down along its middle; a point 3 mm over the sheet, beyond the walls' reach, keeps its place]."""
    ticks = np.linspace(-0.1, 0.1, 41)
    grid_x, grid_z = np.meshgrid(ticks, ticks, indexing="ij")
    sheet = np.stack([grid_x.ravel(), np.zeros(grid_x.size), grid_z.ravel()], axis=1)
    rows = np.arange(40)[:, None] * 41 + np.arange(40)[None, :]
    faces = np.concatenate([np.stack([rows, rows + 1, rows + 42], -1).reshape(-1, 3),
                            np.stack([rows, rows + 42, rows + 41], -1).reshape(-1, 3)])
    spots = np.stack(np.meshgrid(np.linspace(-0.03, 0.03, 13), np.linspace(-0.03, 0.03, 13), indexing="ij"),
                     -1).reshape(-1, 2)
    model = np.concatenate([np.c_[spots[:, 0], np.full(len(spots), depth), spots[:, 1]] for depth in (-0.004, -0.01)]
                           + [[[-0.08, 0.003, 0.0]]])
    binding = sheet_bound.bound(model, np.zeros(len(model), int), sheet, faces, np.zeros(len(sheet), int))
    binding = sheet_bound.laid_out(binding, model, np.zeros(len(model), bool))[0]
    turn = trimesh.transformations.rotation_matrix(np.radians(-60.0), [0.0, 0.0, 1.0])[:3, :3]
    folded = np.where(sheet[:, :1] > 0.0, sheet @ turn.T, sheet)
    drawn = sheet_bound.drawn(binding, folded, faces)
    mesh = trimesh.Trimesh(folded, faces, process=False)
    closest, _, triangle = trimesh.proximity.closest_point(mesh, drawn)
    heights = np.sum((drawn - closest) * mesh.face_normals[triangle], axis=1)
    return [bool(heights.min() > 0.0), bool(np.allclose(drawn[-1], model[-1]))]


def sheet_bound_cloth_thick():
    """[a model's two walls 4 and 7 mm under a flat sheet laid out: the inner wall CLOTH_M under the outer, in mm
    (its least and most gap to the outer point over it), none of it under CLEAR_M; the turned-up hem's lift at a
    leg's lowest edge, past its quarter round, and past the turn's top, in mm; a tube leg with a slanted lowest edge
    read 0 over it all round]."""
    ticks = np.linspace(-0.1, 0.1, 41)
    grid_x, grid_z = np.meshgrid(ticks, ticks, indexing="ij")
    sheet = np.stack([grid_x.ravel(), np.zeros(grid_x.size), grid_z.ravel()], axis=1)
    rows = np.arange(40)[:, None] * 41 + np.arange(40)[None, :]
    faces = np.concatenate([np.stack([rows, rows + 1, rows + 42], -1).reshape(-1, 3),
                            np.stack([rows, rows + 42, rows + 41], -1).reshape(-1, 3)])
    spots = np.stack(np.meshgrid(np.linspace(-0.03, 0.03, 13), np.linspace(-0.03, 0.03, 13), indexing="ij"),
                     -1).reshape(-1, 2)
    model = np.concatenate([np.c_[spots[:, 0], np.full(len(spots), depth), spots[:, 1]] for depth in (-0.004, -0.007)])
    binding = sheet_bound.bound(model, np.zeros(len(model), int), sheet, faces, np.zeros(len(sheet), int))
    binding, outer = sheet_bound.laid_out(binding, model, np.zeros(len(model), bool))
    heights = sheet_bound.heights_of(binding)
    gap = heights[:len(spots)] - heights[len(spots):]
    leg = tube(0.06, 0.0, 0.3)[0]
    leg[:, 1] += 0.02 * leg[:, 0] / 0.06
    over, _ = sheet_bound.hem_places(leg, np.full(len(leg), sheet_bound.REGIONS.index("left_leg")))
    lowest = np.abs(leg[:, 1] - (0.02 * leg[:, 0] / 0.06)) < 1e-9
    return [outer[:len(spots)].all() and not outer[len(spots):].any(), round(float(gap.min()) * 1000, 2),
            round(float(gap.max()) * 1000, 2), bool(heights.min() >= sheet_bound.CLEAR_M - 1e-12),
            [round(float(value) * 1000, 2) for value in sheet_bound.hem_turn(np.array([0.0, 0.01, 0.03]))],
            bool(np.abs(over[lowest]).max() < 0.002)]


def sheet_bound_far_in_flesh():
    """[a point 3 cm under its flat sheet drawn 2 cm inside the body (the skin 1 cm under the sheet): far; the same
    point with the skin 5 cm under the sheet (the point in the garment's room, not the body's): far]."""
    ticks = np.linspace(-0.1, 0.1, 21)
    grid_x, grid_z = np.meshgrid(ticks, ticks, indexing="ij")
    rows = np.arange(20)[:, None] * 21 + np.arange(20)[None, :]
    faces = np.concatenate([np.stack([rows, rows + 1, rows + 22], -1).reshape(-1, 3),
                            np.stack([rows, rows + 22, rows + 21], -1).reshape(-1, 3)])
    def plane(height):
        return np.stack([grid_x.ravel(), np.full(grid_x.size, height), grid_z.ravel()], axis=1)
    model = np.array([[0.0, -0.03, 0.0]])
    binding = sheet_bound.bound(model, np.zeros(1, int), plane(0.0), faces, np.zeros(len(plane(0.0)), int))
    return [bool(sheet_bound.far_of(binding, model, plane(depth), faces)[0]) for depth in (-0.01, -0.05)]


def sheet_bound_stacks():
    """[the outer wall's lift in mm at a hem 1 cm over its leg's lowest edge, a waistband 2 cm under the top edge, a
    point 2 mm across a seam, and a point clear of all three; across to a seam in mm, on two tube legs, of a point on
    the left leg's inner side, its outer side and its front]."""
    lifts = sheet_bound.stack_lift(np.array([0.01, np.inf, np.inf, 0.5]), np.array([np.inf, 0.02, np.inf, 0.5]),
                                   np.array([np.inf, np.inf, 0.002, 0.05]))
    points, _, regions = two_legs()
    left = (regions == 0) & (np.abs(points[:, 1] - 0.8 * 11 / 23) < 1e-9)
    across = sheet_bound.seam_places(points, regions)[left]
    angles = np.arctan2(points[left, 2], points[left, 0] - 0.1)
    pick = [np.argmin(np.abs(np.angle(np.exp(1j * (angles - turn))))) for turn in (np.pi, 0.0, np.pi / 2)]
    return [[round(float(value) * 1000, 2) for value in lifts], [round(float(across[at]) * 1000, 1) for at in pick]]


def sheet_bound_relief_banded():
    """[a 3 mm bump (sd 1.5 cm) left on an offset over a 40 cm wave, under 0.35; the wave kept, over 0.7; a 10 cm
    tube's radius moved by the sheet's band, mm; a 2 mm lump (sd 1.2 cm) left on the tube, share: SHEET_BAND_M's soft
    band takes off some 40% of it]."""
    flat = np.linspace(-0.2, 0.2, 81)
    points, faces = grid_mesh(flat, flat, lambda x, y: 0.0 * x)
    wave = 0.005 * np.cos(2 * np.pi * points[:, 0] / 0.4)
    bump = 0.003 * np.exp(-np.sum(points[:, :2] ** 2, axis=1) / (2 * 0.015 ** 2))
    laplacian = sheet_bound.surface_laplacian(points, faces)
    cut, wave_cut = sheet_bound.band_cut(wave + bump, laplacian), sheet_bound.band_cut(wave, laplacian)
    middle = np.argmin(np.sum(points[:, :2] ** 2, axis=1))
    edge = np.argmin(np.sum((points[:, :2] - [0.2, 0.0]) ** 2, axis=1))
    turns, heights = np.meshgrid(np.linspace(0, 2 * np.pi, 126, endpoint=False), np.linspace(0, 0.3, 61), indexing="ij")
    ring = np.arange(126 * 61).reshape(126, 61)
    corners = ring[:, :-1].ravel(), np.roll(ring, -1, axis=0)[:, :-1].ravel(), np.roll(ring, -1, axis=0)[:, 1:].ravel(), \
        ring[:, 1:].ravel()
    tube_faces = np.concatenate([np.stack(corners[:3], 1), np.stack([corners[0], corners[2], corners[3]], 1)])
    lumps = 0.002 * np.exp(-((turns - np.pi) ** 2 * 0.01 + (heights - 0.15) ** 2) / (2 * 0.012 ** 2))
    radius = (0.1 + lumps).ravel()
    tube = np.stack([radius * np.cos(turns.ravel()), heights.ravel(), radius * np.sin(turns.ravel())], axis=1)
    banded = sheet_bound.sheet_banded([tube], tube, tube_faces)[0]
    radii = np.hypot(banded[:, 0], banded[:, 2]).reshape(126, 61)
    return [float(cut[middle] - wave_cut[middle]) / 0.003 < 0.35,
            float(wave_cut[middle] - wave_cut[edge]) / float(wave[middle] - wave[edge]) > 0.7,
            round(float(np.median(radii[:, 20:40][lumps[:, 20:40] < 1e-5]) - 0.1) * 1000, 1),
            round(float((radii[63, 30] - np.median(radii[:, 30][lumps[:, 30] < 1e-5])) / 0.002), 1)]


def sheet_bound_worn():
    """[a sphere's mean curvature over its radius's inverse, along its outward normals; on a flat cloth, worn: a
    narrow ridge (a whisker), a narrow groove (a crease), the bottom of a broad hollow, a seam's line and plain cloth;
    the cloth on the skin rubbed, 3 cm off it not]."""
    sphere = trimesh.creation.icosphere(subdivisions=4, radius=0.1)
    points, faces = np.asarray(sphere.vertices), np.asarray(sphere.faces)
    curvature = sheet_bound.mean_curvature(points, sheet_bound.surface_laplacian(points, faces),
                                           points / 0.1, 0.005)
    grid, grid_faces = grid_mesh(np.linspace(-0.15, 0.15, 121), np.linspace(-0.05, 0.05, 41), lambda x, y: (
        0.003 * np.exp(-((x - 0.1) / 0.004) ** 2) - 0.003 * np.exp(-((x - 0.04) / 0.004) ** 2)
        - 0.012 * np.exp(-((x + 0.08) / 0.04) ** 2)))
    at = [np.argmin(np.sum((grid[:, :2] - [x, 0.0]) ** 2, axis=1)) for x in (0.1, 0.04, -0.08, -0.13, 0.0)]
    height = np.where(np.arange(len(grid)) == at[0], 0.002, 0.03)
    raised, rubbed = sheet_bound.worn_of(grid, sheet_bound.surface_laplacian(grid, grid_faces),
                                         np.tile([0.0, 0.0, 1.0], (len(grid), 1)), height, np.abs(grid[:, 0] + 0.13))
    return [round(float(np.median(curvature)) * 0.1, 1), [round(float(raised[point]), 2) for point in at],
            [round(float(rubbed[at[0]]), 1), round(float(rubbed[at[1]]), 1)]]


def sheet_bound_walls_seen():
    """[the share of points told rightly as the outer wall's or not by what covers them (`seen_out`) and by height
    (`outer_wall`), on a cloth whose outer wall steps 6 mm down beside itself, each wall 0.4 mm over its inner one;
    the walls denim is built with]."""
    xs, ys = np.linspace(0.0, 0.03, 31), np.linspace(0.0, 0.01, 11)
    pieces = [grid_mesh(xs + shift, ys, lambda x, y, z=level + under: np.full_like(x, z))
              for shift, level in ((0.0, 0.0), (0.031, -0.006)) for under in (0.0, -0.0004)]
    points = np.vstack([piece for piece, _ in pieces])
    starts = np.cumsum([0] + [len(piece) for piece, _ in pieces])
    faces = np.vstack([piece_faces + starts[index] for index, (_, piece_faces) in enumerate(pieces)])
    truth = np.concatenate([np.full(len(piece), index % 2 == 0) for index, (piece, _) in enumerate(pieces)])
    seen = sheet_bound.seen_out(points, faces, np.tile([0.0, 0.0, 1.0], (len(points), 1)))
    by_height = sheet_bound.outer_wall(points[:, 2], sheet_bound.wall_ball(points, np.ones(len(points), bool)))
    return [round(float((seen == truth).mean()), 2), round(float((by_height == truth).mean()), 2),
            sheet_bound.FABRIC["denim"]["walls"]]


def sheet_bound_denim_twill_kept():
    """[the far tile's fine texture (log luminance less its 2 mm blur) correlates along the twill's line (an end across,
    a pick up) more than 0.8 over across it; a warp float's shade correlates with the next float up its own end over
    0.7, with its own end's float by float under 0.2]."""
    from scipy.ndimage import gaussian_filter
    luminance = np.array([0.2126, 0.7152, 0.0722])
    size = 512
    far = sheet_bound.far_tile(fabrics.denim_maps(fabrics.DENIM, size)[0], fabrics.TILE_M)

    def along(field, down, across):
        moved = np.roll(np.roll(field, -down, 0), -across, 1)
        return float(np.corrcoef(field.ravel(), moved.ravel())[0, 1])
    logged = np.log(far @ luminance)
    fine = logged - gaussian_filter(logged, 0.002 / fabrics.TILE_M * size, mode="wrap")
    step = (int(round(size / fabrics.DENIM["picks"])), int(round(size / fabrics.DENIM["ends"])))  # a pick, an end
    end, pick = np.meshgrid(np.arange(fabrics.DENIM["ends"]), np.arange(0, fabrics.DENIM["picks"], 4), indexing="xy")
    floats = [fabrics.yarn_floats(end, pick + end % 4, spec)[0] for spec in (fabrics.DENIM,
                                                                             {**fabrics.DENIM, "slub_floats": 1})]
    run = [float(np.corrcoef(shade[:-1].ravel(), shade[1:].ravel())[0, 1]) for shade in floats]
    return [bool(along(fine, *step) - along(fine, step[0], -step[1]) > 0.8), bool(run[0] > 0.7 and run[1] < 0.2)]


def sheet_bound_denim_washed():
    """[the library denim (a 512 px tile) seen from a28's waist (its far tile over the photo's 0.86 mm pixel, at 17.69
    pixels a mm): its fine texture (L less its 2 mm blur) correlates with itself 2 mm up the leg under 0.3 (no streak up
    the warp: drawn end by end it was 0.45, the twill's diagonal unmasked 0.82) and a pixel across over 0.1 (soft
    patches, not specks one end wide: -0.03); its twill seen close (60 pixels a cm) holds over 10 L at its
    fundamental and harmonics (the wash on the warp alone left 2 L); its mean colour is the spec's within 0.1%]."""
    from scipy.ndimage import gaussian_filter
    size, waist, close = 512, 1769.0, 6000.0
    colour = fabrics.denim_maps(fabrics.DENIM, size)[0]

    def lightness(linear, per_m):
        return denim_fit.lab_of(denim_fit.flat_seen(linear, fabrics.TILE_M, per_m))[..., 0]
    seen = lightness(sheet_bound.far_tile(colour, fabrics.TILE_M, 1.0 / 1159.0), waist)
    fine = seen - gaussian_filter(seen, 0.002 * waist, mode="wrap")

    def moved(down, across):
        return float(np.corrcoef(fine.ravel(), np.roll(np.roll(fine, down, 0), across, 1).ravel())[0, 1])
    side = int(round(fabrics.TILE_M * close))
    near = lightness(colour, close)[:side, :side]
    power = np.abs(np.fft.fft2(near - near.mean()) / near.size) ** 2
    lines = [(-harmonic * fabrics.DENIM["picks"] // 4, harmonic * fabrics.DENIM["ends"] // 4) for harmonic in (1, 2, 3)]
    twill = np.sqrt(2.0 * sum(power[down % side, across % side] + power[-down % side, -across % side]
                              for down, across in lines))
    return [bool(moved(int(round(0.002 * waist)), 0) < 0.3), bool(moved(0, 1) > 0.1), bool(twill > 10.0),
            bool(np.allclose(colour.reshape(-1, 3).mean(axis=0), fabrics.DENIM["mean"], rtol=0.001))]


def denim_fit_read():
    """[lines drawn 20 degrees off up, rising to the right, 2 mm apart, at 2000 pixels a metre: their read direction
    (degrees), period (mm, 0.1) and whether their coherence is over 0.9; a cloth's spread and 1 mm band read on its
    held pixels alone (a white patch outside them changes neither: True)]."""
    rows, cols = np.meshgrid(np.arange(400), np.arange(400), indexing="ij")
    turn = np.radians(20.0)
    across = cols * np.cos(turn) + rows * np.sin(turn)  # the way square to lines rising to the right (rows run down)
    linear = (0.1 + 0.05 * np.sin(2.0 * np.pi * across / 4.0))[..., None] * np.ones(3)
    lines = denim_fit.lines_read(denim_fit.lab_of(linear)[..., 0], np.ones((400, 400), bool), 2000.0)
    rng = np.random.default_rng(5)
    cloth = np.clip(0.1 + 0.02 * rng.standard_normal((200, 200, 1)), 0.0, 1.0) * np.ones(3)
    held = np.zeros((200, 200), bool)
    held[:, :100] = True
    patched = cloth.copy()
    patched[:, 150:] = 0.9
    reads = [denim_fit.cloth_read(picture, held, 2000.0) for picture in (cloth, patched)]
    return [round(lines["lines_deg"]), round(lines["period_mm"], 1), bool(lines["coherence"] > 0.9),
            all(abs(reads[0][key] - reads[1][key]) < 0.05 * reads[0][key] for key in ("spread_L", "band_1mm"))]


def denim_fit_solved():
    """[the solve started at the library denim recovers a recipe's own statistics (a 256 px tile at the photo's 1159
    pixels a metre, carried by a render that darkens 10 L and keeps half each contrast): the solve's cost under 1, the
    mean colour within 5% channel by channel; the fitted settings read back as the spec they were drawn into]."""
    carry = {"L": -10.0, "hue_deg": 1.0, "chroma": 0.8,
             **{key: 0.5 for key in ("spread_L", "spread_a", "spread_b", *(f"band_{size * 1000:g}mm"
                                                                           for size in denim_fit.BANDS_M))}}
    truth = {**fabrics.DENIM, "mean": (0.06, 0.1, 0.19), "heather": 0.8}
    wanted = denim_fit.carried(denim_fit.recipe_read(truth, 1159.0, 256), carry)
    spec, _, cost = denim_fit.fitted(wanted, 1159.0, carry, size=256, workers=1, rounds=12)
    back = denim_fit.spec_of(denim_fit.values_of(spec))
    return [cost < 1.0, bool(np.allclose(spec["mean"], truth["mean"], rtol=0.05)),
            all(np.allclose(back[key], spec[key]) for key in denim_fit.recorded_spec(spec))]


def sheet_bound_washed():
    """[a leg's wash share on its thigh's front, its thigh's outer side, its shin's front, its thigh's back; a top's
    thigh's front]."""
    turns = np.array([0.0, np.pi / 2.0, 0.0, np.pi])
    outward = np.stack([np.sin(turns), np.zeros(4), np.cos(turns)], axis=1)
    points = np.c_[0.1 + 0.06 * outward[:, 0], [0.6, 0.6, 0.1, 0.6], 0.06 * outward[:, 2]]
    points = np.vstack([points, [0.1, 0.0, 0.0]])
    outward = np.vstack([outward, [0.0, 0.0, 1.0]])
    return [[round(float(value), 2) for value in sheet_bound.washed_of(points, outward, True)[:4]],
            round(float(sheet_bound.washed_of(points, outward, False)[0]), 2)]


def sheet_bound_seam_sides():
    """[a point on the left leg's outer side a 24th of a turn either way off its side seam: its signed way across
    (mm); the signed ways' sizes the unsigned ones]."""
    points, _, regions = two_legs()
    left = (regions == 0) & (np.abs(points[:, 1] - 0.8 * 11 / 23) < 1e-9)
    signed = sheet_bound.seam_places(points, regions, signed=True)[left]
    angles = np.arctan2(points[left, 2], points[left, 0] - 0.1)
    pick = [np.argmin(np.abs(np.angle(np.exp(1j * (angles - turn))))) for turn in (np.pi / 12, -np.pi / 12)]
    return [[round(float(signed[at]) * 1000, 1) for at in pick],
            bool(np.allclose(np.abs(signed), sheet_bound.seam_places(points, regions)[left]))]


def sheet_bound_labelled():
    """The regions read off the skin's dominant bones: a point by the left thigh, by the right, by the hips."""
    names = ["Hips", "LeftLeg", "RightLeg"]
    skin = np.array([[0.1, 0.5, 0.0], [-0.1, 0.5, 0.0], [0.0, 0.95, 0.0]])
    weights = np.array([[0.3, 0.7, 0.0], [0.3, 0.0, 0.7], [0.8, 0.1, 0.1]])
    found = sheet_bound.labelled(np.array([[0.12, 0.45, 0.0], [-0.12, 0.45, 0.0], [0.0, 1.0, 0.0]]), skin, weights,
                                 names)
    return [sheet_bound.REGIONS[region] for region in found]


def sheet_bound_torso_parted():
    """The torso's bones' points parted front and back about their bone's skin's middle, the shoulder's and the arm's
    their own: a point before the chest, behind it, by the left shoulder, by the left upper arm."""
    names = ["Chest", "LeftShoulder", "LeftArm"]
    skin = np.array([[0.0, 1.3, 0.1], [0.0, 1.3, -0.1], [0.1, 1.45, 0.0], [0.25, 1.3, 0.0]])
    weights = np.array([[1.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.2, 0.8, 0.0], [0.0, 0.1, 0.9]])
    found = sheet_bound.labelled(np.array([[0.0, 1.3, 0.12], [0.0, 1.3, -0.12], [0.1, 1.47, 0.0], [0.27, 1.3, 0.0]]),
                                 skin, weights, names)
    return [sheet_bound.REGIONS[region] for region in found]


def sheet_bound_sleeve_by_side():
    """[a sleeve's point hanging by the torso's side, nearer the torso's sheet, stays with its sleeve's sheet as the
    torso's moves; points bound across regions; sheet faces joining the sleeve to the torso's side and to its
    shoulder]."""
    torso, torso_faces = tube(0.12, 0.9, 1.4, count=32, rows=12)
    sleeve, sleeve_faces = tube(0.04, 0.9, 1.4, count=16, rows=12)
    sleeve[:, 0] += 0.2
    sheet = np.concatenate([torso, sleeve])
    faces = np.concatenate([torso_faces, sleeve_faces + len(torso)])
    regions = np.r_[np.full(len(torso), sheet_bound.REGIONS.index("torso_front")),
                    np.full(len(sleeve), sheet_bound.REGIONS.index("left_sleeve"))]
    model = np.array([[0.135, 1.1, 0.0]])
    model_regions = np.array([sheet_bound.REGIONS.index("left_sleeve")])
    binding = sheet_bound.bound(model, model_regions, sheet, faces, regions)
    moved = sheet + np.where(np.arange(len(sheet))[:, None] < len(torso), [0.0, 0.0, 0.05], 0.0)
    bridge = np.array([[0, len(torso), 1]])
    shoulder = regions.copy()
    shoulder[0] = sheet_bound.REGIONS.index("left_shoulder")
    return [bool(np.allclose(sheet_bound.drawn(binding, moved, faces), model)),
            sheet_bound.across_regions(binding, model_regions, faces, regions)[0],
            sheet_bound.regions_bridged(bridge, regions), sheet_bound.regions_bridged(bridge[:, [0, 1, 0]], shoulder)]


def sheet_bound_top_edges():
    """[a sleeve slanted 45 degrees down its arm read 0 over its cuff all round, mm most; a tee's body read 0 over its
    hem and 0 under its neckline all round, mm most; a tee read as no trousers, a pair as trousers]."""
    sleeve = tube(0.05, 0.0, 0.3)[0]
    turn = trimesh.transformations.rotation_matrix(np.radians(45.0), [0.0, 0.0, 1.0])[:3, :3]
    sleeve = sleeve @ turn.T + [0.4, 1.0, 0.0]
    arm = np.linspace([0.15, 1.45, 0.0], [0.6, 1.0, 0.0], 60)
    skin = np.concatenate([arm, tube(0.1, 0.9, 1.5)[0]])
    skin_regions = np.r_[np.full(len(arm), sheet_bound.REGIONS.index("left_sleeve")),
                         np.full(len(skin) - len(arm), sheet_bound.REGIONS.index("torso_front"))]
    body = tube(0.12, 0.95, 1.45)[0]
    points = np.concatenate([sleeve, body])
    regions = np.r_[np.full(len(sleeve), sheet_bound.REGIONS.index("left_sleeve")),
                    np.full(len(body), sheet_bound.REGIONS.index("torso_front"))]
    over, under = sheet_bound.top_places(points, regions, skin, skin_regions)
    cuff = np.abs((sleeve - [0.4, 1.0, 0.0]) @ (turn @ [0.0, 1.0, 0.0])) < 1e-9
    hem, neck = np.abs(body[:, 1] - 0.95) < 1e-9, np.abs(body[:, 1] - 1.45) < 1e-9
    legs = np.full(10, sheet_bound.REGIONS.index("left_leg"))
    return [round(float(np.abs(over[:len(sleeve)][cuff]).max()) * 1000, 1),
            round(float(np.abs(over[len(sleeve):][hem]).max()) * 1000, 1),
            round(float(np.abs(under[len(sleeve):][neck]).max()) * 1000, 1),
            sheet_bound.trousers(regions), sheet_bound.trousers(legs)]


def sheet_bound_quilt_kept():
    """[a puffer's quilting channels (8 mm deep, 10 cm apart, its shell 8 mm under a flat sheet, its lining 3 mm under
    the shell, the walls told by facing) laid out as nylon: its depth left, mm; laid out as denim (the channel pressed
    flat), mm; nylon puts no shell point under its floor, and its lining a cloth under its shell, mm, median]."""
    ticks = np.linspace(-0.15, 0.15, 61)
    sheet, faces = grid_mesh(ticks, ticks, lambda x, y: 0.0 * x)
    spots = np.stack(np.meshgrid(np.linspace(-0.1, 0.1, 81), np.linspace(-0.05, 0.05, 21), indexing="ij"),
                     -1).reshape(-1, 2)
    channel = 0.004 * (1.0 + np.cos(2.0 * np.pi * spots[:, 0] / 0.1))
    model = np.concatenate([np.c_[spots, -0.008 - channel], np.c_[spots, -0.011 - channel]])
    shell = np.r_[np.ones(len(spots), bool), np.zeros(len(spots), bool)]
    binding = sheet_bound.bound(model, np.zeros(len(model), int), sheet, faces, np.zeros(len(sheet), int))
    groove, crest = np.argmin(np.abs(spots[:, 0]) + np.abs(spots[:, 1])), np.argmin(
        np.abs(spots[:, 0] - 0.05) + np.abs(spots[:, 1]))
    found = []
    for cloth in ("nylon", "denim"):
        fabric = sheet_bound.FABRIC[cloth]
        laid = sheet_bound.laid_out(binding, model, np.zeros(len(model), bool), cloth=fabric["cloth"],
                                    relief=fabric["relief"], wall_reach=fabric["wall_reach"], facing=shell)[0]
        heights = sheet_bound.heights_of(laid)
        found.append(round(float(heights[crest] - heights[groove]) * 1000, 1))
        if cloth == "nylon":
            kept = [bool(heights[shell].min() >= sheet_bound.CLEAR_M + fabric["cloth"] - 1e-9),
                    round(float(np.median(heights[shell] - heights[~shell])) * 1000, 1)]
    return [*found, *kept]


def sheet_bound_walls_facing():
    """[a thin cloth's two walls (1 mm apart, the outer facing out, 1 to 5 mm bumps under the sheet) told apart by the
    way they face; the same wound inside out]."""
    spots = np.random.default_rng(0).uniform(-0.05, 0.05, (200, 2))
    bumps = 0.002 * np.sin(spots[:, 0] / 0.01) - 0.003
    heights = np.r_[bumps, bumps - 0.001]
    normals = np.r_[np.tile([0.0, 0.0, 1.0], (200, 1)), np.tile([0.0, 0.0, -1.0], (200, 1))]
    outward = np.tile([0.0, 0.0, 1.0], (400, 1))
    truth = np.r_[np.ones(200, bool), np.zeros(200, bool)]
    return [bool((sheet_bound.facing_out(normals, outward, heights) == truth).all()),
            bool((sheet_bound.facing_out(-normals, outward, heights) == truth).all())]


def sheet_bound_quilt_lumps_smoothed():
    """[a puffer's shell (8 mm deep channels 10 cm apart, 1.5 mm lumps every 1.5 cm along them) laid out as nylon
    with no band and with its own, smoothed along its channels only (`across` the way over them): the channels' depth
    kept, mm; the lumps left (their spread along each channel), mm]."""
    ticks = np.linspace(-0.15, 0.15, 61)
    sheet, faces = grid_mesh(ticks, ticks, lambda x, y: 0.0 * x)
    xs, ys = np.linspace(-0.1, 0.1, 161), np.linspace(-0.06, 0.06, 97)
    shell, shell_faces = grid_mesh(xs, ys, lambda x, y: -0.012 - 0.004 * np.cos(2.0 * np.pi * x / 0.1)
                                   - 0.0015 * np.sin(2.0 * np.pi * y / 0.015))
    binding = sheet_bound.bound(shell, np.zeros(len(shell), int), sheet, faces, np.zeros(len(sheet), int))
    found = []
    for band in (None, sheet_bound.FABRIC["nylon"]["band"]):
        fabric = sheet_bound.FABRIC["nylon"]
        laid = sheet_bound.laid_out(binding, shell, np.zeros(len(shell), bool), cloth=fabric["cloth"],
                                    faces=shell_faces, band=band, relief=fabric["relief"],
                                    wall_reach=fabric["wall_reach"], facing=np.ones(len(shell), bool),
                                    across=np.tile([1.0, 0.0, 0.0], (len(shell), 1)))[0]
        heights = sheet_bound.heights_of(laid).reshape(len(ys), len(xs))[20:-20, 30:-30]
        profile = heights.mean(axis=0)
        found += [round(float(profile.max() - profile.min()) * 1000, 1), round(float(heights.std(axis=0).mean()) * 1000,
                                                                               2)]
    return found


def sheet_bound_front_opened():
    """[the photo's gap read row by row down two fronts to their hem from the first row both hold (one collar's tip
    over it), the sleeves under it left out: rows read, the first and last gap (px); the toy jacket cut open down its
    front as wide as that gap (no drape allowance, its own row, nor the finish's): kept faces in the gap, cut faces
    behind the body's middle, cut faces beside the gap]."""
    mask = np.zeros((100, 60), bool)
    mask[10:81, 5:25] = mask[10:81, 36:56] = True
    mask[81:96, 0:11] = mask[81:96, 50:56] = True
    mask[7:10, 36:40] = True  # one collar's tip over the other's
    shares, gaps = sheet_bound.photo_gap(mask)
    skin = tube(0.12, 0.9, 1.6, count=64, rows=36)[0]
    model, faces = tube(0.15, 1.0, 1.5, count=96, rows=40)
    keep = sheet_bound.opened_front(model, faces, skin, 0.0, shares, gaps / 120.0, drape=(0.6, 0.8, 0.0), finish=0.0)
    centres = model[faces].mean(axis=1)
    front, gap = centres[:, 2] > 0.0, np.abs(centres[:, 0]) < 0.045
    return [len(gaps), float(gaps[0]), float(gaps[-1]), int((keep & front & gap).sum()), int((~keep & ~front).sum()),
            int((~keep & (np.abs(centres[:, 0]) > 0.055)).sum())]


def sheet_bound_deep_raised():
    """[a cloth 5 cm under a sheet ridged every 19 cm (3 cm deep) laid out as jersey, bound where it lies and bound
    from its place raised to 4 mm under the sheet (`bound_raised`): the drawn surface's most a point stands off its
    four neighbours' middle, mm]."""
    ticks = np.linspace(-0.15, 0.15, 31)
    sheet, faces = grid_mesh(ticks, ticks, lambda x, y: 0.03 * np.cos(x / 0.03))
    xs, ys = np.linspace(-0.08, 0.08, 81), np.linspace(-0.05, 0.05, 51)
    model, model_faces = grid_mesh(xs, ys, lambda x, y: 0.03 * np.cos(x / 0.03) - 0.05)
    fabric = sheet_bound.FABRIC["jersey"]
    found = []
    for deep in (None, fabric["deep"]):
        place, binding = sheet_bound.bound_raised(model, model_faces, np.zeros(len(model), int), sheet, faces,
                                                  np.zeros(len(sheet), int),
                                                  lambda tied, points: np.zeros(len(points), bool), deep)[:2]
        laid = sheet_bound.laid_out(binding, place, np.zeros(len(place), bool), cloth=fabric["cloth"],
                                    relief=fabric["relief"], wall_reach=fabric["wall_reach"],
                                    facing=np.ones(len(place), bool))[0]
        grid = sheet_bound.drawn(laid, sheet, faces).reshape(len(ys), len(xs), 3)
        off = grid[1:-1, 1:-1] - 0.25 * (grid[:-2, 1:-1] + grid[2:, 1:-1] + grid[1:-1, :-2] + grid[1:-1, 2:])
        found.append(round(float(np.linalg.norm(off, axis=-1).max()) * 1000, 1))
    return found


def sheet_bound_raised_onto_sheet():
    """[a cloth 6 cm under a sheet's dome (a bust, 5 cm round, 4 cm high) and 2.5 cm beside it, raised to 4 mm under
    the sheet (`bound_raised`) and laid out as jersey: the drawn surface's most outside the sheet (closest point,
    signed by the sheet's normal) under 3 mm; its most under the sheet after the raise, mm]."""
    def dome(x, y):
        return 0.04 * np.clip(1.0 - (x * x + y * y) / 0.0025, 0.0, 1.0) ** 0.5
    ticks = np.linspace(-0.12, 0.12, 49)
    sheet, faces = grid_mesh(ticks, ticks, dome)
    xs = np.linspace(-0.08, 0.08, 81)
    model, model_faces = grid_mesh(xs, xs, lambda x, y: dome(x - 0.025, y) - 0.06)
    fabric = sheet_bound.FABRIC["jersey"]
    place, binding = sheet_bound.bound_raised(model, model_faces, np.zeros(len(model), int), sheet, faces,
                                              np.zeros(len(sheet), int), lambda tied, points: np.zeros(len(points), bool),
                                              fabric["deep"])[:2]
    laid = sheet_bound.laid_out(binding, place, np.zeros(len(place), bool), cloth=fabric["cloth"],
                                relief=fabric["relief"], wall_reach=fabric["wall_reach"],
                                facing=np.ones(len(place), bool))[0]
    drawn = sheet_bound.drawn(laid, sheet, faces)
    mesh = trimesh.Trimesh(sheet, faces, process=False)
    closest, way, triangle = trimesh.proximity.closest_point(mesh, drawn)
    signed = way * np.sign(np.sum((drawn - closest) * mesh.face_normals[triangle], axis=1))
    return [bool(signed.max() < 0.003), round(float(-sheet_bound.heights_of(binding).min()) * 1000, 1)]


def sheet_bound_relief_flattened():
    """[a puffer's own relief (8 mm bumps 2 cm across over 6 mm waves 10 cm long, 10 mm over its sheet) where its tubes
    are drawn, flattened over QUILT_OWN_M (`relief_flattened`): its sd before and after, mm; outside the kept points
    unchanged; nothing kept under the floor]."""
    xs = np.linspace(-0.15, 0.15, 121)
    points, faces = grid_mesh(xs, xs, lambda x, y: 0.0 * x)
    relief = 0.01 + 0.004 * np.sin(points[:, 0] / 0.02 * np.pi) + 0.003 * np.sin(points[:, 1] / 0.1 * 2 * np.pi)
    binding = {"offsets": np.zeros((len(points), 1, 3)), "weights": np.ones((len(points), 1))}
    binding["offsets"][:, 0, 2] = relief
    kept = points[:, 0] < 0.1
    flat = sheet_bound.relief_flattened(binding, points, faces, kept, sheet_bound.QUILT_OWN_M, 0.0035)
    after = sheet_bound.heights_of(flat)
    inner = kept & (np.abs(points[:, 0]) < 0.05) & (np.abs(points[:, 1]) < 0.1)
    return [round(float(relief[inner].std()) * 1000, 1), round(float(after[inner].std()) * 1000, 1),
            bool(np.array_equal(after[~kept], relief[~kept])), bool(after[kept].min() >= 0.0035)]


def sheet_bound_neck_rounded():
    """[a tee's neckline (a tube 6 cm round, its top edge wavy 6 mm seven times round, its front 2.5 cm inside a neck 7
    cm round, `neck_rounded`): its height's most jump between 10-degree turns before and after, mm; its most inside the
    neck's skin plus NECK_SEAT_M before and after, mm; a point 25 cm under the rim not moved]."""
    turns = np.linspace(0.0, 2.0 * np.pi, 180, endpoint=False)
    heights = np.linspace(1.2, 1.45, 66)
    places = []
    for level in heights:
        grown = max(level - 1.3, 0.0) / 0.15
        lift = grown * 0.006 * np.sin(7.0 * turns)
        radius = 0.06 - 0.025 * np.clip(np.sin(turns), 0.0, None) * grown
        places.append(np.c_[radius * np.cos(turns), level + lift, radius * np.sin(turns)])
    points = np.concatenate(places)
    skin, skin_faces = tube(0.07, 1.2, 1.6, count=96, rows=40)
    moved, found = sheet_bound.neck_rounded(points, skin, skin_faces, np.zeros(2))
    low = np.flatnonzero(np.abs(points[:, 1] - heights[0]) < 1e-9)
    return [found["height_jump_range_mm"], found["inside_neck_mm"], bool(np.allclose(moved[low], points[low]))]


def layered_hung_walls_kept():
    """[a two-walled top (walls 1.2 mm apart) round a tube body with a bust bump grazing it, hung: its inner wall still
    inside its outer wall everywhere (mm, least gap), faces turned over by the hang, and the most a move changes over
    an edge per metre of it (within HANG_SLOPE)]."""
    from scipy.spatial import ConvexHull
    from tools.characters.generated import surface_carry
    skin, _ = tube(0.12, 0.0, 0.5, count=64, rows=51)
    front = np.clip(skin[:, 2] / 0.12, 0.0, 1.0) ** 4
    bump = np.clip(1.0 - np.abs(skin[:, 1] - 0.33) / 0.05, 0.0, 1.0) * front
    skin = skin + np.column_stack([np.zeros(len(skin)), np.zeros(len(skin)), 0.04 * bump])
    outer, faces = tube(0.13, 0.05, 0.45, count=64, rows=41)
    inner = outer * [0.13 - 0.0012, 1.0, 0.13 - 0.0012] / [0.13, 1.0, 0.13]
    model, model_faces = np.r_[outer, inner], np.r_[faces, faces + len(outer)]
    spine = np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 0.0]])
    hull = (ConvexHull(skin).equations, np.ones(len(skin), bool), spine)
    hung, _ = layered.hung(model, skin, hull)
    radius = np.linalg.norm(hung[:, [0, 2]], axis=1)
    edges = np.unique(np.sort(model_faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    move = np.linalg.norm(hung - model, axis=1)
    change = np.abs(move[edges[:, 0]] - move[edges[:, 1]]) / np.linalg.norm(model[edges[:, 0]] - model[edges[:, 1]],
                                                                            axis=1)
    return [bool((radius[:len(outer)] - radius[len(outer):]).min() > 0.0005),
            surface_carry.folded(model, hung, model_faces), bool(change.max() <= layered.HANG_SLOPE + 1e-6)]


def surface_carry_sleeves_laid():
    """[a top's sleeves hanging 10 degrees from straight down beside its trunk on a body whose arms are bound 30 degrees out: the
    pose each holds as read (out, forward degrees), and laid onto the pictured pose's arms its forearm half's mean
    distance to the arm's bones (its 4.5 cm radius, cm) and the faces turned over]."""
    from tools.characters.generated import mannequin, surface_carry
    names = ["Hips", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]

    def arm_line(sign, degrees, lengths=(0.0, 0.3, 0.55, 0.75)):
        way = np.array([sign * np.sin(np.radians(degrees)), -np.cos(np.radians(degrees)), 0.0])
        return [np.array([sign * 0.2, 1.4, 0.0]) + length * way for length in lengths]

    joints = np.repeat(np.eye(4)[None], len(names), axis=0)
    joints[0, :3, 3] = [0.0, 1.0, 0.0]
    for sign, first in ((1.0, 1), (-1.0, 4)):
        joints[first:first + 3, :3, 3] = arm_line(sign, 30.0)[:3]
    trunk, trunk_faces = tube(0.12, 0.9, 1.4, count=32, rows=20)
    parts, faces, bones = [trunk], [trunk_faces], [np.zeros(len(trunk), int)]
    for sign, first in ((1.0, 1), (-1.0, 4)):
        shoulder, elbow, wrist, end = arm_line(sign, 30.0)
        path = np.array([shoulder + share * (end - shoulder) for share in np.linspace(0.0, 1.0, 40)])
        points, arm_faces = tube_along(path, radius=0.035)
        reach = np.repeat(np.linspace(0.0, 0.75, 40), 16)
        faces.append(arm_faces + sum(len(part) for part in parts))
        parts.append(points)
        bones.append(first + (reach > 0.3) + (reach > 0.55))
    bind, bone = np.concatenate(parts), np.concatenate(bones)
    weights = np.eye(len(names))[bone]
    body = {"names": np.array(names), "bind": bind, "weights": weights, "joints": joints,
            "faces": np.concatenate(faces)}
    body_shell, body_faces = tube(0.13, 0.95, 1.4, count=32, rows=20)
    sleeves, sleeve_faces = [body_shell], [body_faces]
    for sign in (1.0, -1.0):
        shoulder, _, wrist, _ = arm_line(sign, 10.0)
        points, tube_faces = tube_along(np.array([shoulder + share * (wrist - shoulder)
                                                  for share in np.linspace(0.1, 1.0, 30)]), radius=0.045)
        sleeve_faces.append(tube_faces + sum(len(part) for part in sleeves))
        sleeves.append(points)
    model, model_faces = np.concatenate(sleeves), np.concatenate(sleeve_faces)
    laid, read = surface_carry.sleeves_laid(model, model_faces, body)
    posed = mannequin.posed_joints(joints, names)
    distances = []
    for side, first in (("Left", 1), ("Right", 4)):
        sleeve = sleeves[1 if side == "Left" else 2]
        start = len(body_shell) + (0 if side == "Left" else len(sleeves[1]))
        half = np.arange(start + len(sleeve) // 2, start + len(sleeve))
        elbow, wrist = posed[first + 1][:3, 3], posed[first + 2][:3, 3]
        distances.append(worn.to_bone(laid[half], elbow, wrist).mean())
    return [read["Left"][:2], read["Right"][:2], round(float(np.mean(distances)) * 100, 1),
            surface_carry.folded(model, laid, model_faces)]


def sheet_bound_cuffs_drawn_in():
    """[a sleeve (a tube down its forearm, elbow 1.0 m, wrist 0.75 m) ending 5 cm past the wrist: its end past the
    wrist before and after (cm), the most a point 12 cm before the wrist moved (cm), the end of one ending 0.5 cm past
    it after (cm, unmoved)]."""
    names = ["LeftForeArm", "LeftHand"]
    joints = np.tile(np.eye(4), (2, 1, 1))
    joints[0, :3, 3], joints[1, :3, 3] = [0.0, 1.0, 0.0], [0.0, 0.75, 0.0]
    sleeve = sheet_bound.REGIONS.index("left_sleeve")

    def ended(low):
        points, _ = tube(0.05, low, 1.0, count=16, rows=60)
        moved, ends = sheet_bound.cuffs_drawn_in(points, np.full(len(points), sleeve), joints, names)
        return points, moved, ends
    points, moved, ends = ended(0.70)
    before = np.abs(points[:, 1] - 0.87) < 0.003
    short = ended(0.745)
    return [round(ends["left"] * 100, 1), round(float(0.75 - moved[:, 1].min()) * 100, 1),
            round(float(np.abs(moved[before] - points[before]).max()) * 100, 1),
            round(float(0.75 - short[1][:, 1].min()) * 100, 1)]


def sheet_bound_cuffs_gathered():
    """[a sleeve 7 cm round its forearm (elbow 1.0 m, wrist 0.75 m, a tube ending 5 cm past the wrist) with an inner
    wall 3.2 cm round, over a forearm's skin 3 cm round: its cuff's outer edge before and after (cm, its points from 1
    cm before the wrist on, 90th percentile), its inner wall's least way across after (cm), the most a point 12 cm
    before the wrist moved (cm), the most a sleeve 3.5 cm round moved (cm)]."""
    names = ["LeftForeArm", "LeftHand"]
    joints = np.tile(np.eye(4), (2, 1, 1))
    joints[0, :3, 3], joints[1, :3, 3] = [0.0, 1.0, 0.0], [0.0, 0.75, 0.0]
    sleeve = sheet_bound.REGIONS.index("left_sleeve")
    skin = tube(0.03, 0.70, 1.0, count=16, rows=60)[0]

    def gathered(*radii):
        points = np.vstack([tube(radius, 0.70, 1.0, count=16, rows=60)[0] for radius in radii])
        return points, sheet_bound.cuffs_gathered(points, np.full(len(points), sleeve), joints, names, skin,
                                                  np.full(len(skin), sleeve))[0]

    def across(points):
        return np.hypot(points[:, 0], points[:, 2])
    points, moved = gathered(0.07, 0.032)
    outer, cuff, before = across(points) > 0.05, points[:, 1] < 0.76, np.abs(points[:, 1] - 0.87) < 0.003
    narrow, kept = gathered(0.035)
    return [round(float(np.percentile(across(points[cuff & outer]), 90)) * 100, 1),
            round(float(np.percentile(across(moved[cuff & outer]), 90)) * 100, 1),
            round(float(across(moved[~outer]).min()) * 100, 1),
            round(float(np.abs(moved[before] - points[before]).max()) * 100, 1),
            round(float(np.abs(kept - narrow).max()) * 100, 1)]

def sheet_bound_uncarried_laid():
    """[a flat sheet 10 cm square (its normal +z) and model points bound to it: one 3 cm past its rim inside the body
    (a box under the sheet's far side), one 3 cm past it outside the body, one 3 cm under the sheet's middle and far
    but 4 cm off the body (a fold's valley on the outer wall), one 3 cm over it and far, one 2 mm over it, one 3 cm
    under the sheet's side and far inside the body (a facing): which its sheet cannot carry; the first and last drawn
    (mm: their way across from their sheet place, their height over the sheet)]. Break (2026-12-17, seen red,
    reverted): `uncarried_of` laying every far point under the sheet, off the skin or not, takes the fold's valley
    (the third True), as c's trousers' 20,784 points were laid flat and crushed."""
    import trimesh
    sheet, faces = flat_grid(21, 0.005)
    front = sheet_bound.REGIONS.index("torso_front")
    points = np.array([[0.13, 0.05, -0.001], [-0.03, 0.05, 0.0], [0.05, 0.05, -0.03], [0.05, 0.05, 0.03],
                       [0.05, 0.05, 0.002], [0.095, 0.05, -0.03]])
    binding = sheet_bound.bound(points, np.full(len(points), front), sheet, faces, np.full(len(sheet), front))
    body = trimesh.creation.box(extents=[0.12, 0.1, 0.12])
    body.apply_translation([0.15, 0.05, -0.0605])
    body = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(body.vertices, body.faces, 0.005)[:2])  # a skin's density
    far = np.array([False, False, True, True, False, True])
    uncarried = sheet_bound.uncarried_of(binding, points, far, faces, np.asarray(body.vertices),
                                         np.asarray(body.faces), 0.007)
    drawn = sheet_bound.drawn(sheet_bound.laid_on_sheet(binding, uncarried), sheet, faces)
    return [uncarried.tolist(), [round(float(drawn[0, 0] - 0.1) * 1000, 2), round(float(drawn[0, 2]) * 1000, 2)],
            [round(float(drawn[5, 0] - 0.095) * 1000, 2), round(float(drawn[5, 2]) * 1000, 2)]]


def sheet_bound_seated():
    """[how far (cm) an outer garment's model is lifted onto a box body's top (its shoulders, 1.5 m): its shoulders
    2.9 cm inside it, its shoulders already 1 cm over it, and the first again with its collar front (within 8 cm of
    the middle line, 6 cm inside the throat) counted as shoulder; a 3 cm lift's move (cm) on a shoulder point, a sleeve
    point 5.4 cm down its sleeve and one 32 cm down it]."""
    skin = trimesh.creation.box(extents=[0.4, 0.3, 0.2])
    skin.apply_translation([0.0, 1.35, 0.0])
    skin = skin.subdivide_to_size(0.01)
    across, deep = np.meshgrid(np.linspace(-0.18, 0.18, 19), np.linspace(-0.08, 0.08, 9))
    top = np.c_[across.ravel(), np.zeros(across.size), deep.ravel()]
    shoulder = sheet_bound.REGIONS.index("left_shoulder")
    regions = np.full(len(top), shoulder)

    def lift(height, past=sheet_bound.SEAT_PAST_M):
        model = top + [0.0, height, 0.0]
        model[np.abs(model[:, 0]) < 0.05, 1] -= 0.06
        return round(sheet_bound.seat_lift(model, np.asarray(skin.vertices), np.asarray(skin.faces), regions, 0.0,
                                           past) * 100, 1)
    shoulder_and_sleeve = np.array([[0.15, 1.5, 0.0], [0.2, 1.48, 0.0], [0.4, 1.3, 0.0]])
    moved = sheet_bound.seat_moved(shoulder_and_sleeve, np.array([shoulder] + [
        sheet_bound.REGIONS.index("left_sleeve")] * 2), 0.03)
    return [lift(1.5 - 0.029), lift(1.51), lift(1.5 - 0.029, past=0.0),
            [round(float(value) * 100, 2) for value in moved[:, 1] - shoulder_and_sleeve[:, 1]]]


def sheet_bound_seated_on_tops():
    """[how far (cm) an outer garment's model is lifted onto a box body's top (1.5 m): its shoulders 0.9 cm inside the
    top and a few points 2 cm inside the box's side 4 cm under its top (the arm's steep side), read on the tops alone,
    then on every shoulder point (SEAT_UP below every normal)]."""
    skin = trimesh.creation.box(extents=[0.4, 0.3, 0.2])
    skin.apply_translation([0.0, 1.35, 0.0])
    skin = skin.subdivide_to_size(0.01)
    across, deep = np.meshgrid(np.linspace(0.09, 0.17, 5), np.linspace(-0.06, 0.06, 5))
    model = np.r_[np.c_[across.ravel(), np.full(across.size, 1.5 - 0.009), deep.ravel()],
                  [[0.18, 1.46, 0.0], [0.18, 1.46, 0.03], [0.18, 1.46, -0.03]]]
    regions = np.full(len(model), sheet_bound.REGIONS.index("left_shoulder"))
    return [round(sheet_bound.seat_lift(model, np.asarray(skin.vertices), np.asarray(skin.faces), regions, 0.0,
                                        up=up) * 100, 1) for up in (sheet_bound.SEAT_UP, -1.0)]


def sheet_bound_seated_off_slopes():
    """[how far (cm) an outer garment's model is lifted onto a shoulder's prism (its top level at 1.5 m out to 10 cm
    across, then a slope down at 56 degrees, its skin 0.56 up): its top's points 0.3 cm inside the top and three points
    0.5 cm inside the slope, read on SEAT_UP's tops, then from 0.5 up]."""
    drop = 0.1 * np.tan(np.radians(56.0))
    section = [[0.0, 1.2], [0.0, 1.5], [0.1, 1.5], [0.2, 1.5 - drop], [0.2, 1.2]]
    skin = trimesh.convex.convex_hull([[x, y, z] for x, y in section for z in (-0.1, 0.1)])
    skin = skin.subdivide_to_size(0.01)
    across, deep = np.meshgrid(np.linspace(0.085, 0.095, 3), np.linspace(-0.04, 0.04, 5))
    normal = np.array([np.sin(np.radians(56.0)), np.cos(np.radians(56.0)), 0.0])
    slope = np.array([[0.15, 1.5 - drop / 2, z] for z in (-0.03, 0.0, 0.03)]) - 0.005 * normal
    model = np.r_[np.c_[across.ravel(), np.full(across.size, 1.5 - 0.003), deep.ravel()], slope]
    regions = np.full(len(model), sheet_bound.REGIONS.index("left_shoulder"))
    points, faces = np.asarray(skin.vertices), np.asarray(skin.faces)
    return [round(sheet_bound.seat_lift(model, points, faces, regions, 0.0, up=up) * 100, 1)
            for up in (sheet_bound.SEAT_UP, 0.5)]


def surface_carry_mended():
    """[a garment model over a skin slab: two 1 mm cloth slabs 2 mm apart over the skin (a slit), the same pair over a
    floor slab 3 mm under them (a crease's valley), the same valley with its floor inside a bump of the skin (a's tee
    inside her skin), a slab wound inside out (c's roll-neck's pieces), and one slab whose inner wall is pushed up
    1 mm through its outer wall (a pit): the rays down through the slit's middle reaching the skin before and after
    the mend; the most a valley point, a sunk valley point and an inside-out slab's point moved (mm); the rays down
    over the pit meeting a face turned toward the body first, before and after]."""
    from tools.characters.generated import surface_carry

    def slab(centre, extents):
        made = trimesh.creation.box(extents=extents)
        for _ in range(4):
            made = made.subdivide()
        return np.asarray(made.vertices) + centre, np.asarray(made.faces)

    def joined(pieces):
        points, faces, count = [], [], 0
        for piece_points, piece_faces in pieces:
            points.append(piece_points)
            faces.append(piece_faces + count)
            count += len(piece_points)
        return np.concatenate(points), np.concatenate(faces)

    skin, skin_faces = joined([slab([0.0, 0.0, -0.03], [0.4, 0.2, 0.04]),
                               slab([0.15, 0.07, -0.0055], [0.024, 0.05, 0.008])])
    side = [0.05, 0.05, 0.001]
    slit = [slab([-0.026, 0.0, 0.0], side), slab([0.026, 0.0, 0.0], side)]
    valley = [slab([-0.026 + 0.15, 0.0, 0.0], side), slab([0.026 + 0.15, 0.0, 0.0], side),
              slab([0.15, 0.0, -0.003], [0.02, 0.05, 0.001])]
    sunk = [slab([-0.026 + 0.15, 0.07, 0.0], side), slab([0.026 + 0.15, 0.07, 0.0], side),
            slab([0.15, 0.07, -0.003], [0.02, 0.05, 0.001])]
    turned_points, turned_faces = slab([0.0, 0.07, 0.0], side)
    turned = [(turned_points, turned_faces[:, ::-1])]
    pit_points, pit_faces = slab([-0.15, 0.0, 0.0], [0.05, 0.05, 0.001])
    pushed = (pit_points[:, 2] < -0.0004) & (np.linalg.norm(pit_points[:, :2] - [-0.15, 0.0], axis=1) < 0.008)
    pit_points[pushed, 2] = 0.0015
    model, model_faces = joined(slit + valley + sunk + turned + [(pit_points, pit_faces)])
    mended, _ = surface_carry.mended(model, model_faces, skin, skin_faces)
    along = np.linspace(-0.015, 0.015, 31)
    slit_rays = np.array([[0.0, y, 0.05] for y in along])
    pit_rays = np.array([[-0.15 + x, y, 0.05] for x in along[10:21] / 3 for y in along[10:21] / 3])
    down = np.array([0.0, 0.0, -1.0])

    def through(points):
        mesh = trimesh.Trimesh(points, model_faces, process=False)
        return int((mesh.ray.intersects_first(slit_rays, np.tile(down, (len(slit_rays), 1))) < 0).sum())

    def inward_first(points):
        mesh = trimesh.Trimesh(points, model_faces, process=False)
        hit = mesh.ray.intersects_first(pit_rays, np.tile(down, (len(pit_rays), 1)))
        return int((mesh.face_normals[hit[hit >= 0], 2] < 0.0).sum())

    starts = np.cumsum([0] + [len(points) for points, _ in slit + valley + sunk + turned])
    moved = np.linalg.norm(mended - model, axis=1)
    return [[through(model), through(mended)],
            [round(float(moved[starts[2]:starts[5]].max()) * 1000, 2),
             round(float(moved[starts[5]:starts[8]].max()) * 1000, 2),
             round(float(moved[starts[8]:starts[9]].max()) * 1000, 2)],
            [inward_first(model), inward_first(mended)]]


def surface_carry_stub_cut():
    """[a cloth sheet 1 cm over a skin slab with a column 1.3 cm across standing 3.5 cm out of its face (c's coat's
    top button as TRELLIS.2 made it), the same column at the sheet's edge (c's roll-neck's rim drawn up by the fit)
    and a ridge as tall, 7 cm long (a collar, a hood's edge): the column's top over the sheet before and after the
    mend (mm); the most a ridge point and an edge column point moved (mm)]. Breaks that turn it red (each applied
    once, seen red, reverted, 2026-12-14): no stub ever narrow (`surface_carry.STUB_NECK_M` 0: the column stands
    35 mm after); a stub read off the cloth's edge (`surface_carry.STUB_ROUND` 0: the edge column moved 35 mm)."""
    from tools.characters.generated import surface_carry

    skin_box = trimesh.creation.box(extents=[0.4, 0.3, 0.04]).subdivide_to_size(0.004)
    skin, skin_faces = np.asarray(skin_box.vertices) + [0.0, 0.0, -0.03], np.asarray(skin_box.faces)
    across, along = np.meshgrid(np.linspace(-0.1, 0.1, 201), np.linspace(-0.08, 0.08, 161))

    def column(off_across, off_along):
        return 0.035 * np.clip((0.0065 - np.hypot(off_across, off_along)) / 0.0005, 0.0, 1.0)

    stub = column(across + 0.05, along)
    edge = column(across - 0.1, along - 0.04)
    ridge = column(across - 0.04, np.maximum(np.abs(along + 0.02) - 0.03, 0.0))
    model = np.c_[across.ravel(), along.ravel(), (stub + edge + ridge).ravel()]
    rows, cols = across.shape
    corner = (np.arange(rows - 1)[:, None] * cols + np.arange(cols - 1)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + 1, corner + cols + 1], np.c_[corner, corner + cols + 1, corner + cols]]
    mended, _ = surface_carry.mended(model, faces, skin, skin_faces)
    moved = np.linalg.norm(mended - model, axis=1)
    return [[round(float(points[stub.ravel() > 0, 2].max()) * 1000, 1) for points in (model, mended)],
            round(float(moved[ridge.ravel() > 0].max()) * 1000, 1),
            round(float(moved[edge.ravel() > 0].max()) * 1000, 1)]


def surface_carry_yoke_levelled():
    """[a trunk's top as a box 44 cm across, a yoke sheet over it 6 mm over its left ridge and 15 mm over its right
    (as a's puffer stood over the library body's lower right shoulder): how much lower the right ridge of the body it
    was placed on lies (mm, its right top sheared 9 mm down), the yoke's air over the left and right ridges after it
    is levelled (mm) and the faces it turned over; placed on a body with level shoulders (a scarf wrapped thicker on
    one side), its right ridge's drop (mm)]. Break that turns it red (applied once, seen red, reverted, 2026-12-15):
    the drop not held to how much lower the placed-on body's ridge lay (`yoke_levelled` taking the whole difference:
    the level body's drop 9.0 mm)."""
    from tools.characters.generated import surface_carry

    box = trimesh.creation.box(extents=[0.44, 0.2, 0.2]).subdivide_to_size(0.01)
    skin, skin_faces = np.asarray(box.vertices), np.asarray(box.faces)
    names = ["Spine2", "LeftShoulder", "RightShoulder"]
    weights = np.eye(3)[np.where(skin[:, 0] > 0.06, 1, np.where(skin[:, 0] < -0.06, 2, 0))]
    sheared = skin.copy()
    sheared[:, 1] -= 0.009 * np.clip((-skin[:, 0] - 0.06) / 0.04, 0.0, 1.0) * (skin[:, 1] + 0.1) / 0.2
    across, deep = np.meshgrid(np.linspace(-0.2, 0.2, 101), np.linspace(-0.08, 0.08, 41))
    air = 0.006 + 0.009 * np.clip(-across / 0.1, 0.0, 1.0)
    yoke = np.c_[across.ravel(), (0.1 + air).ravel(), deep.ravel()]
    rows, cols = across.shape
    corner = (np.arange(rows - 1)[:, None] * cols + np.arange(cols - 1)[None]).ravel()
    faces = np.r_[np.c_[corner, corner + cols + 1, corner + 1], np.c_[corner, corner + cols, corner + cols + 1]]
    lower = surface_carry.ridges_lower(*surface_carry.ridges_of(sheared, skin_faces, weights, names))
    levelled, found = surface_carry.yoke_levelled(yoke, skin, skin_faces, weights, names, lower)
    level = surface_carry.ridges_lower(*surface_carry.ridges_of(skin, skin_faces, weights, names))
    kept = surface_carry.yoke_levelled(yoke, skin, skin_faces, weights, names, level)[1]
    return [round(lower["right"] * 1000, 1), [found["left"][1], found["right"][1]],
            surface_carry.folded(yoke, levelled, faces), kept["right"][2]]


def surface_carry_fitted():
    """[a toy garment tube 5 cm round a toy trunk's skin (a closed cylinder 15 cm round) laid at half its way off the
    skin: its radius (mm), and how far a point 1 cm inside the skin moved (mm); the tube fitted to a chest girth of
    2 pi 0.17 m: its girth then (cm); a hidden garment's targets kept a layer's room inside those over it, only where
    its own are past them; a lone neck band's scale at the band, half way down its fade and under it; a two-walled toy
    sheet (TRELLIS.2's: its outer wall 5 cm out of the skin, its inner wall 1 cm inside it, joined at its rims) fitted
    to that chest girth: whether every outer point still lies farther out than its inner one, the faces the fit turned
    over and the inner wall's most move (mm); a strip 10 cm in front of two toy limbs 4 cm apart, the right one an
    arm, its way off them scaled 3 times off the arm (as `scales_fitted` lays it) along its ways and arm share
    smoothed: the faces turned over; the girths and depths a hidden garment is held inside the one over it by]."""
    skin = trimesh.creation.cylinder(radius=0.15, height=0.8, sections=96)  # along z: stood up along y, at 1 m
    skin.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
    skin_points, skin_faces = trimesh.remesh.subdivide_to_size(skin.vertices + [0.0, 1.0, 0.0], skin.faces, 0.02)
    skin = trimesh.Trimesh(skin_points, skin_faces)
    surface = body.Surface(skin_points, skin_faces)
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)
    heights = np.linspace(0.7, 1.3, 31)
    tube = np.array([[0.2 * np.cos(angle), height, 0.2 * np.sin(angle)] for height in heights for angle in angles])
    tube_faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col] for row in range(30)
                           for col in range(96)] + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96,
                                                     (row + 1) * 96 + col] for row in range(30) for col in range(96)])
    laid = np.vstack([tube, [[0.14, 1.0, 0.0]]])
    places, triangles, shares, outward, signed = surface_carry.skin_offsets(laid, surface, skin)
    halved = surface_carry.offsets_scaled(laid, outward, signed, 0.5)
    radius = np.hypot(halved[:, 0], halved[:, 2])
    levels = {"hip": 0.9, "waist": 1.0, "chest": 1.1, "neck": 1.4}
    read = (places[:-1], outward[:-1], signed[:-1], np.zeros((len(tube), 2)))
    target = {"girth_m.chest": 2.0 * np.pi * 0.17}
    axis = {"Hips": np.array([0.0, 1.0, 0.0])}  # the trunk's middle the girths are measured round
    fitted_tube, _ = surface_carry.scales_fitted(tube, read, tube_faces, axis, 0.0, levels, target)
    girth = garment_measure.covered_girths(fitted_tube, tube_faces, levels)["chest"]
    over = {"girth_m.chest": 1.30, "girth_m.hip": 1.30, "hem_m": 0.85, "sleeve_past_m.Left": 0.08}
    own = {"girth_m.chest": 1.31, "girth_m.hip": 1.00, "hem_m": 0.78, "sleeve_past_m.Left": 0.02}
    hidden, unseen = surface_carry.hidden_targets(over, own)
    scales = surface_carry.level_scales(np.array([1.4, 1.37, 1.2]), levels, {"neck": 1.5})
    inner = tube * [0.7, 1.0, 0.7]  # 14 cm round: inside the skin
    rims = [[row * 96 + col, row * 96 + (col + 1) % 96, len(tube) + row * 96 + col] for row in (0, 30)
            for col in range(96)]
    walls, wall_faces = np.vstack([tube, inner]), np.vstack([tube_faces, tube_faces[:, ::-1] + len(tube), rims])
    wall_places, _, _, wall_outward, wall_signed = surface_carry.skin_offsets(walls, surface, skin)
    wall_read = (wall_places, wall_outward, wall_signed, np.zeros((len(walls), 2)))
    fitted_walls, _ = surface_carry.scales_fitted(walls, wall_read, wall_faces, axis, 0.0, levels, target)
    wall_radius = np.hypot(fitted_walls[:, 0], fitted_walls[:, 2])
    legs = []
    for side in (-0.1, 0.1):
        leg = trimesh.creation.cylinder(radius=0.08, height=0.8, sections=96)
        leg.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
        legs.append(trimesh.Trimesh(leg.vertices + [side, 1.0, 0.0], leg.faces))
    legs = trimesh.util.concatenate(legs)
    across = np.linspace(-0.15, 0.15, 61)
    strip = np.array([[x, y, 0.1] for y in np.linspace(0.9, 1.1, 21) for x in across])
    corners = [(row * 61 + col, row * 61 + col + 1, (row + 1) * 61 + col, (row + 1) * 61 + col + 1)
               for row in range(20) for col in range(60)]
    strip_faces = np.array([[low, right, up] for low, right, up, _ in corners]
                           + [[right, high, up] for _, right, up, high in corners])
    _, _, _, strip_outward, strip_signed = surface_carry.skin_offsets(
        strip, body.Surface(np.asarray(legs.vertices), np.asarray(legs.faces)), legs)
    strip_ways, strip_arm = surface_carry.ways_smoothed(strip, strip_faces, strip_outward,
                                                        (strip[:, 0] > 0.0).astype(float))
    spread = surface_carry.offsets_scaled(strip, strip_ways, strip_signed, 3.0 * (1.0 - strip_arm) + strip_arm)
    kept = round(float(np.linalg.norm(halved[-1] - [0.14, 1.0, 0.0])) * 1000, 1)
    return [round(float(np.median(radius[:-1])) * 1000, 1), kept, round(girth * 100, 1),
            {key: round(value, 4) for key, value in hidden.items()}, unseen, np.round(scales, 3).tolist(),
            [bool((wall_radius[:len(tube)] > wall_radius[len(tube):]).all()),
             surface_carry.folded(walls, fitted_walls, wall_faces),
             round(float(np.linalg.norm(fitted_walls[len(tube):] - inner, axis=1).max()) * 1000, 1),
             surface_carry.folded(strip, spread, strip_faces)],
            sorted(key for key in surface_carry.hidden_kinds() if key.split("_m.")[0] in ("girth", "depth"))]


def surface_carry_layered_in():
    """[a hoodie's model (its body two walls 2.5 mm apart from 5 to 30 cm round the y axis, 10.15 cm round with folds
    2.5 mm high every 2 cm, from 22 to 25 cm rising to 11 cm round, past the jacket's outer wall as b's back and
    shoulder tops stood as carried; its hood's drape two walls 12.2 and 12.5 cm round from 25 to 30 cm over that rise;
    the hood's band, where a hood may lie, over 20 cm) under a jacket's model of two walls 10 and 10.3 cm round over
    skin 7 cm round (`surface_carry.layered_in`): its drape lies a layer over the jacket's outer wall (worn.lying_over
    of its hood, the band's points over its own body, worn.over_own); its whole body, the rise under the drape too,
    inside the jacket's inner wall; the faces turned over; the body's folds keep 80% of their relief; the median move
    (mm) of its rows under 10 cm when the photo sees them (`seen`, never moved in; -5.1 when moved in with the rest);
    a hidden garment's shoulder top and neck band held a layer under the outer's (`hidden_targets`)]."""
    skin, skin_faces = tube(0.07, 0.0, 0.4, count=64, rows=41)
    over = layered.joined([tube(0.10, 0.0, 0.4, count=64, rows=41), tube(0.103, 0.0, 0.4, count=64, rows=41)])
    wall, wall_faces = tube(1.0, 0.05, 0.30, count=64, rows=101)
    height = wall[:, 1]
    rise = np.clip((height - 0.22) / 0.03, 0.0, 1.0)
    rise = rise * rise * (3.0 - 2.0 * rise)
    fold = 0.0025 * np.sin(2.0 * np.pi * height / 0.02) * (1.0 - rise)
    radius = 0.1015 + fold + rise * (0.11 - 0.1015)
    outer_wall, inner_wall = wall.copy(), wall.copy()
    outer_wall[:, [0, 2]] *= radius[:, None]
    inner_wall[:, [0, 2]] *= (radius - 0.0025)[:, None]
    points, faces = layered.joined([(outer_wall, wall_faces), (inner_wall, wall_faces),
                                    tube(0.122, 0.25, 0.30, count=64, rows=21), tube(0.125, 0.25, 0.30, count=64,
                                                                                     rows=21)])
    body = np.arange(len(points)) < 2 * len(wall)
    drape, height = ~body, points[:, 1]
    band = height > 0.20
    neck = np.array([0.0, 0.25, 0.0])
    moved, record = surface_carry.layered_in(points, faces, over, skin, skin_faces, band, np.zeros(len(points), bool),
                                             neck)
    radius = np.linalg.norm(moved[:, [0, 2]], axis=1)
    seen = (height < 0.1) & body
    shown = surface_carry.layered_in(points, faces, over, skin, skin_faces, band, seen, neck)[0]
    low = (height < 0.20) & (np.arange(len(points)) < len(wall))
    rows = radius[low].reshape(-1, 64).mean(axis=1)
    before = np.linalg.norm(points[low][:, [0, 2]], axis=1).reshape(-1, 64).mean(axis=1)
    laid_over = 0.103 + surface_carry.LAYER_ROOM_M - surface_carry.LAYER_MET_M
    return [bool(radius[drape].min() >= laid_over), bool(radius[body].max() <= 0.10),
            surface_carry.folded(points, moved, faces),
            bool(np.ptp(rows[len(rows) // 3:]) >= 0.8 * np.ptp(before[len(before) // 3:])),
            round(float(np.median(np.linalg.norm(shown[seen][:, [0, 2]], axis=1) - np.linalg.norm(
                points[seen][:, [0, 2]], axis=1))) * 1000, 1),
            {key: round(value, 4) for key, value in surface_carry.hidden_targets(
                {"shoulder_m.Left": 0.03, "gap_m": 0.04}, {"shoulder_m.Left": 0.05, "gap_m": 0.02})[0].items()}]


def surface_carry_neck_band():
    """[a neck (a tube 5 cm round from 30 to 40 cm, Neck1's) on shoulders (a disc at 30 cm out to 20 cm, the Chest's)
    under a roll-neck's collar (a ring 7 cm round at 35 cm) and its shoulders' tops (a ring 15 cm round at 32 cm),
    both over the neck band's floor at 31 cm: how many of the collar's and of the shoulders' points are its neck band
    (`surface_carry.neck_band`), the part the photo's neck measure sees and the layer never moves in, and how many of
    the shoulders' are a hooded garment's]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 48, endpoint=False)

    def ring(radius, height):
        return np.column_stack([radius * np.cos(angles), np.full(len(angles), height), radius * np.sin(angles)])

    neck = np.vstack([ring(0.05, height) for height in np.linspace(0.30, 0.40, 11)])
    shoulders = np.vstack([ring(radius, 0.30) for radius in np.linspace(0.06, 0.20, 15)])
    skin, names = np.vstack([neck, shoulders]), ["Chest", "Neck1"]
    weights = np.zeros((len(skin), 2))
    weights[:len(neck), 1], weights[len(neck):, 0] = 1.0, 1.0
    worn = np.vstack([ring(0.07, 0.35), ring(0.15, 0.32)])
    band = surface_carry.neck_band(worn, skin, weights, names, 0.31)
    hood = surface_carry.neck_band(worn, skin, weights, names, 0.31, hooded=True)
    return [int(band[:48].sum()), int(band[48:].sum()), int(hood[48:].sum())]


def surface_carry_sleeve_widths():
    """[a toy left arm (a tube 4 cm round, hanging from its shoulder joint at 1.4 m down to its wrist at 0.8) in a
    sleeve 8 cm round over it, its upper part fitted to a width of 15 cm and its forearm to 13: the arm's widths (cm)
    across it at its bones' middles, the sleeve's before and after the fit]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)

    def tube(radius, heights):
        points = np.array([[0.3 + radius * np.cos(angle), height, radius * np.sin(angle)] for height in heights
                           for angle in angles])
        faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                          for row in range(len(heights) - 1) for col in range(96)]
                         + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                            for row in range(len(heights) - 1) for col in range(96)])
        return points, faces

    arm, arm_faces = tube(0.04, np.linspace(1.45, 0.75, 71))
    arm_mesh = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(arm, arm_faces, 0.01), process=False)
    arm_mesh.fill_holes()
    sleeve, sleeve_faces = tube(0.08, np.linspace(1.38, 0.82, 57))
    joint = {"LeftArm": np.array([0.3, 1.4, 0.0]), "LeftForeArm": np.array([0.3, 1.1, 0.0]),
             "LeftHand": np.array([0.3, 0.8, 0.0])}
    places, _, _, outward, signed = surface_carry.skin_offsets(
        sleeve, body.Surface(np.asarray(arm_mesh.vertices), np.asarray(arm_mesh.faces)), arm_mesh)
    shares = np.column_stack([np.ones(len(sleeve)), np.zeros(len(sleeve))])
    skin = surface_carry.sleeve_widths(arm, arm_faces, joint, "Left")
    targets = {"sleeve_width_m.Left.upper": 0.15, "sleeve_width_m.Left.fore": 0.13}
    levels = {"neck": 2.0}
    fitted_sleeve, _ = surface_carry.scales_fitted(sleeve, (places, outward, signed, shares), sleeve_faces, joint,
                                                   0.0, levels, targets)
    widths = lambda points: surface_carry.sleeve_widths(points, sleeve_faces, joint, "Left")  # noqa: E731
    return [{key: round(value * 100, 1) for key, value in measures.items()}
            for measures in (skin, widths(sleeve), widths(fitted_sleeve))]


def surface_carry_leg_widths():
    """[a toy left leg (a tube 10 cm across standing from its hip joint at 0.9 m down to its ankle at 0.1) in a trouser
    leg 18 cm across over it, its thigh fitted to a width of 14 cm and its shin to 12: the leg's widths (cm) across
    it at its bones' middles, the trouser leg's before and after the fit]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)

    def tube(radius, heights):
        points = np.array([[0.1 + radius * np.cos(angle), height, radius * np.sin(angle)] for height in heights
                           for angle in angles])
        faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                          for row in range(len(heights) - 1) for col in range(96)]
                         + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                            for row in range(len(heights) - 1) for col in range(96)])
        return points, faces

    leg, leg_faces = tube(0.05, np.linspace(0.95, 0.05, 91))
    leg_mesh = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(leg, leg_faces, 0.01), process=False)
    leg_mesh.fill_holes()
    cloth, cloth_faces = tube(0.09, np.linspace(0.88, 0.12, 77))
    joint = {"LeftLeg": np.array([0.1, 0.9, 0.0]), "LeftShin": np.array([0.1, 0.5, 0.0]),
             "LeftFoot": np.array([0.1, 0.1, 0.0])}
    places, _, _, outward, signed = surface_carry.skin_offsets(
        cloth, body.Surface(np.asarray(leg_mesh.vertices), np.asarray(leg_mesh.faces)), leg_mesh)
    shares = np.column_stack([np.ones(len(cloth)), np.zeros(len(cloth))])
    targets = {"leg_width_m.Left.thigh": 0.14, "leg_width_m.Left.shin": 0.12}
    fitted_leg, _ = surface_carry.scales_fitted(cloth, (places, outward, signed, np.zeros((len(cloth), 2)), shares),
                                                cloth_faces, joint, 0.0, {"neck": 2.0}, targets)
    widths = lambda points, faces: surface_carry.sleeve_widths(  # noqa: E731
        points, faces, joint, "Left", surface_carry.LEG_PARTS)
    return [{key: round(value * 100, 1) for key, value in measures.items()}
            for measures in (widths(leg, leg_faces), widths(cloth, cloth_faces), widths(fitted_leg, cloth_faces))]


def surface_carry_photo_narrowed():
    """[a toy whole model (a trunk 40 cm across from 0.7 to 1.6 m, a coat 44 cm across over it from 0.45 to 1.5, two
    legs 14 cm across from the floor to 0.75, two arms 8 cm across, 35 cm out, from 1.0 to 1.4) against its photo's
    silhouette (1000 rows a metre: an arm against the trunk at 1.2 m, the trunk 36 cm
    across, each leg 10, at 0.61 m the coat 40 cm across with a hand apart on each side, at 1.31 m a hand apart from
    the trunk where the model's lies within it): the photo's width over the model's at the trunk's middle at 1.55 m,
    the left shin's at 0.25, the coat's at 0.61 and the trunk's at 1.31 (rounded), whether the
    left thigh (at 0.55, under the coat) and the shin (at 0.25) are shown, and a target of 0.40 at the trunk and 0.14
    at the shin narrowed by them (m)]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)

    def tube(radius, heights, middle):
        points = np.array([[middle + radius * np.cos(angle), height, radius * np.sin(angle)] for height in heights
                           for angle in angles])
        faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                          for row in range(len(heights) - 1) for col in range(96)]
                         + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                            for row in range(len(heights) - 1) for col in range(96)])
        return points, faces

    pieces = [tube(0.2, np.linspace(0.7, 1.6, 46), 0.0), tube(0.22, np.linspace(0.45, 1.5, 43), 0.0),
              tube(0.07, np.linspace(0.0, 0.75, 31), 0.1), tube(0.07, np.linspace(0.0, 0.75, 31), -0.1),
              tube(0.04, np.linspace(1.0, 1.4, 21), 0.35), tube(0.04, np.linspace(1.0, 1.4, 21), -0.35)]
    points, faces, first = [], [], 0
    for piece_points, piece_faces in pieces:
        points.append(piece_points)
        faces.append(piece_faces + first)
        first += len(piece_points)
    leg_faces = faces[2]
    points, faces = np.concatenate(points), np.concatenate(faces)
    mask = np.zeros((1601, 1600), bool)  # row 1600 the floor, row 0 the top (1.6 m), column 800 x = 0
    mask[1:901, 620:981] = True  # the trunk, 36 cm across, from 0.7 m up
    mask[850:1601, 850:951] = True  # the left leg (x 0.1), 10 cm across
    mask[850:1601, 650:751] = True  # ... and the right
    mask[0, 800] = True
    mask[400, 580:1200] = True  # at 1.2 m an arm against the trunk (on the model 13 cm apart)
    mask[990, 600:1001] = True  # at 0.61 m the coat, 40 cm across, its hands apart beside it (none on the model)
    mask[990, 400:451] = mask[990, 1150:1201] = True
    mask[290] = False  # at 1.31 m a hand apart from the trunk in the photo, on the model within its trunk's run
    mask[290, 650:901] = mask[290, 920:981] = mask[290, 400:451] = mask[290, 1150:1201] = True
    centre = np.array([0.0, 1.55, 0.0])
    places = {"width_m.chest": centre, "leg_width_m.Left.shin": np.array([0.1, 0.25, 0.0]),
              "width_m.waist": np.array([0.0, 1.2, 0.0]), "width_m.skirt": np.array([0.0, 0.61, 0.0]),
              "width_m.hip": np.array([0.0, 1.31, 0.0])}
    ratios = surface_carry.photo_ratios(points, faces, mask, places, centre)
    shown = [surface_carry.leg_shown(points, faces, leg_faces, np.array([0.1, height, 0.0])) for height in (0.55, 0.25)]
    narrowed = surface_carry.photo_narrowed({"width_m.chest": 0.40, "leg_width_m.Left.shin": 0.14}, ratios)
    return [{key: round(value, 2) for key, value in ratios.items()}, shown,
            {key: round(value, 3) for key, value in narrowed.items()}]


def surface_carry_photo_shown():
    """[a toy labelled whole model (a trunk tube 20 cm round from 0.7 to 1.5 m over a body 15 cm round, its thighs'
    middle at 0.75 m, each arm's sleeve a tube 6 cm round hanging 30 cm out from 1.4 to 0.8 m) read by `photo_measures`: its targets' keys; a tube
    20 cm round on a skin 15 cm round (at 1 m, the chest level) fitted to a lone width of 36 cm: its width and depth
    (cm) after]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)

    def tube(radius, heights, middle=0.0):
        points = np.array([[middle + radius * np.cos(angle), height, radius * np.sin(angle)] for height in heights
                           for angle in angles])
        faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                          for row in range(len(heights) - 1) for col in range(96)]
                         + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                            for row in range(len(heights) - 1) for col in range(96)])
        return points, faces

    pieces = [tube(0.2, np.linspace(0.7, 1.5, 41)), tube(0.06, np.linspace(1.4, 0.8, 31), 0.3),
              tube(0.06, np.linspace(1.4, 0.8, 31), -0.3)]
    points = np.vstack([piece[0] for piece in pieces])
    starts = np.cumsum([0] + [len(piece[0]) for piece in pieces])
    faces = np.vstack([piece[1] + start for piece, start in zip(pieces, starts)])
    face_label = np.concatenate([np.full(len(piece[1]), number + 1) for number, piece in enumerate(pieces)])
    joint = {"Hips": np.array([0.0, 1.0, 0.0]), "Spine1": np.array([0.0, 1.0, 0.0]),
             "Spine2": np.array([0.0, 1.1, 0.0]), "Neck1": np.array([0.0, 1.6, 0.0])}
    for side, x in (("Left", 0.3), ("Right", -0.3)):
        joint.update({side + "Arm": np.array([x, 1.4, 0.0]), side + "ForeArm": np.array([x, 1.1, 0.0]),
                      side + "Hand": np.array([x, 0.8, 0.0]), side + "Leg": np.array([x / 3.0, 0.95, 0.0]),
                      side + "Shin": np.array([x / 3.0, 0.55, 0.0])})
    skin = trimesh.creation.cylinder(radius=0.15, height=1.6, sections=96)
    skin.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
    skin.apply_translation([0.0, 0.8, 0.0])
    shown = surface_carry.photo_measures(points, faces, face_label, ["coat", "left sleeve", "right sleeve"],
                                         {"trunk": ["coat"], "sleeves": ["left sleeve", "right sleeve"]},
                                         np.asarray(skin.vertices), np.asarray(skin.faces), joint)
    cloth, cloth_faces = tube(0.2, np.linspace(0.7, 1.3, 31))
    skin_points, skin_faces = trimesh.remesh.subdivide_to_size(
        skin.vertices, skin.faces, 0.02)
    near = trimesh.Trimesh(skin_points, skin_faces)
    places, _, _, outward, signed = surface_carry.skin_offsets(cloth, body.Surface(skin_points, skin_faces), near)
    levels = {"chest": 1.0, "neck": 1.4}
    fitted_cloth, _ = surface_carry.scales_fitted(cloth, (places, outward, signed, np.zeros((len(cloth), 2))),
                                                  cloth_faces, {}, 0.0, levels, {"width_m.chest": 0.36})
    return [sorted(shown), {key: round(value * 100, 1)
                            for key, value in surface_carry.covered_spans(fitted_cloth, cloth_faces, levels).items()}]


def surface_carry_hidden_hem():
    """[the photo targets (`photo_targets`) of a garment hidden under another with its trunk shown (c's roll-neck),
    of one hidden with only its neck band labelled, of one whose hem its record reads off the photo itself (b's
    hoodie, `hem_m`), and of a seen one, each by a reader giving every measure its labels name]."""
    def read(fit):
        return {**({"width_m.waist": 0.03, "hem_m": 0.827} if fit.get("trunk") else {}),
                **({"gap_m": 0.02} if fit.get("neck") else {}),
                **({"sleeve_past_m.Left": 0.01} if fit.get("sleeves") else {})}
    fits = ({"trunk": ["roll-neck"], "neck": ["roll-neck"], "under": "coat"}, {"neck": ["hood"], "under": "jacket"},
            {"neck": ["hood"], "under": "jacket", "hem_m": 0.886}, {"trunk": ["coat"], "sleeves": ["left sleeve"]})
    return [surface_carry.photo_targets(read, fit) for fit in fits]


def surface_carry_spans_fitted():
    """[a tube 20 cm round on a skin 15 cm round (both at 1 m, the chest level), fitted to a width of 36 cm and a
    depth of 44: its width and depth (cm) before and after; fitted to a girth 17 cm round and a lone depth (a hidden
    garment's, only its depth past the one over it): its girth (cm) after; a hidden garment's targets with only its
    depth past the one over it: its width kept as carried]."""
    skin = trimesh.creation.cylinder(radius=0.15, height=0.8, sections=96)
    skin.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
    skin_points, skin_faces = trimesh.remesh.subdivide_to_size(skin.vertices + [0.0, 1.0, 0.0], skin.faces, 0.02)
    skin = trimesh.Trimesh(skin_points, skin_faces)
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)
    tube = np.array([[0.2 * np.cos(angle), height, 0.2 * np.sin(angle)] for height in np.linspace(0.7, 1.3, 31)
                     for angle in angles])
    tube_faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col] for row in range(30)
                           for col in range(96)] + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96,
                                                     (row + 1) * 96 + col] for row in range(30) for col in range(96)])
    places, _, _, outward, signed = surface_carry.skin_offsets(tube, body.Surface(skin_points, skin_faces), skin)
    levels = {"chest": 1.0, "neck": 1.4}
    targets = {"width_m.chest": 0.36, "depth_m.chest": 0.44}
    fitted_tube, _ = surface_carry.scales_fitted(tube, (places, outward, signed, np.zeros((len(tube), 2))), tube_faces,
                                                 {}, 0.0, levels, targets)
    spans = lambda points: {key: round(value * 100, 1)  # noqa: E731
                            for key, value in surface_carry.covered_spans(points, tube_faces, levels).items()}
    lone, _ = surface_carry.scales_fitted(tube, (places, outward, signed, np.zeros((len(tube), 2))), tube_faces,
                                          {"Hips": np.zeros(3)}, 0.0, levels,  # the trunk's middle on the axis
                                          {"girth_m.chest": 2.0 * np.pi * 0.17, "depth_m.chest": 0.36})
    return [spans(tube), spans(fitted_tube),
            round(garment_measure.covered_girths(lone, tube_faces, levels)["chest"] * 100, 1),
            surface_carry.hidden_targets({"width_m.chest": 0.5, "depth_m.chest": 0.30},
                                         {"width_m.chest": 0.45, "depth_m.chest": 0.34})[0]]


def surface_carry_armpit_fitted():
    """[a tube 20 cm round on a skin 15 cm round (at 1 m, the chest level) fitted to a width and depth of 40 cm and a
    girth of 130 (b's jacket's: its cut's shape not the photo's): its width, depth and girth (cm) after; a toy left
    arm (a tube 4 cm round, its shoulder at 1.4 m, its wrist at 0.8) 6 cm off a toy trunk's side (a skin 15 cm round)
    in a sleeve 8 cm round, all of it the arm's, whose inner side lies nearer the trunk's skin than the arm's (a's
    puffer's under her arm), fitted to an upper width of 12 cm: its upper width (cm) after]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)

    def tube(radius, heights, middle=0.0):
        points = np.array([[middle + radius * np.cos(angle), height, radius * np.sin(angle)] for height in heights
                           for angle in angles])
        faces = np.array([[row * 96 + col, row * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                          for row in range(len(heights) - 1) for col in range(96)]
                         + [[row * 96 + (col + 1) % 96, (row + 1) * 96 + (col + 1) % 96, (row + 1) * 96 + col]
                            for row in range(len(heights) - 1) for col in range(96)])
        return points, faces

    def skin_of(radius, middle):
        cylinder = trimesh.creation.cylinder(radius=radius, height=0.8, sections=96)
        cylinder.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
        return trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(cylinder.vertices + [middle, 1.0, 0.0],
                                                                 cylinder.faces, 0.02))

    trunk = skin_of(0.15, 0.0)
    cloth, cloth_faces = tube(0.2, np.linspace(0.7, 1.3, 31))
    levels = {"chest": 1.0, "neck": 1.4}
    places, _, _, outward, signed = surface_carry.skin_offsets(
        cloth, body.Surface(np.asarray(trunk.vertices), np.asarray(trunk.faces)), trunk)
    targets = {"width_m.chest": 0.40, "depth_m.chest": 0.40, "girth_m.chest": 1.30}
    rounded, _ = surface_carry.scales_fitted(cloth, (places, outward, signed, np.zeros((len(cloth), 2))), cloth_faces,
                                             {"Hips": np.zeros(3)}, 0.0, levels, targets)
    spans = surface_carry.covered_spans(rounded, cloth_faces, levels)
    girth = garment_measure.covered_girths(rounded, cloth_faces, levels)["chest"]
    skin = trimesh.util.concatenate([skin_of(0.15, 0.0), skin_of(0.04, 0.25)])
    sleeve, sleeve_faces = tube(0.08, np.linspace(1.38, 0.82, 57), 0.25)
    joint = {"LeftArm": np.array([0.25, 1.4, 0.0]), "LeftForeArm": np.array([0.25, 1.1, 0.0]),
             "LeftHand": np.array([0.25, 0.8, 0.0])}
    places, _, _, outward, signed = surface_carry.skin_offsets(
        sleeve, body.Surface(np.asarray(skin.vertices), np.asarray(skin.faces)), skin)
    shares = np.column_stack([np.ones(len(sleeve)), np.zeros(len(sleeve))])
    fitted_sleeve, _ = surface_carry.scales_fitted(sleeve, (places, outward, signed, shares), sleeve_faces, joint,
                                                   0.0, {"chest": 1.0, "neck": 2.0},
                                                   {"sleeve_width_m.Left.upper": 0.12})
    upper = surface_carry.sleeve_widths(fitted_sleeve, sleeve_faces, joint, "Left")["Left.upper"]
    return [{key: round(value * 100, 1) for key, value in spans.items()}, round(girth * 100, 1), round(upper * 100, 1)]


def surface_carry_layer_field_needle():
    """[a flat grid of 1 cm squares whose middle edge carries a needle face, its third corner 4.9 to 5.1 um off the
    edge's middle (where the clipped cotangents' least eigenvalue crosses zero), one end of that edge needing 1 cm:
    the most `surface_carry.layer_field` moves any point, a share of that need]."""
    count, step = 11, 0.01
    across, up = np.meshgrid(np.arange(count) * step, np.arange(count) * step)
    grid = np.column_stack([across.ravel(), up.ravel(), np.zeros(count * count)])
    squares = [(row * count + col, row * count + col + 1, (row + 1) * count + col + 1, (row + 1) * count + col)
               for row in range(count - 1) for col in range(count - 1)]
    faces = np.array([face for first, second, third, fourth in squares
                      for face in ([first, second, third], [first, third, fourth])])
    start, end = 5 * count + 5, 5 * count + 6
    above = next(number for number, face in enumerate(faces) if start in face and end in face
                 and grid[face, 1].mean() > grid[start, 1])
    third = next(corner for corner in faces[above] if corner not in (start, end))
    needle = len(grid)
    laid = np.vstack([np.delete(faces, above, axis=0), [[start, needle, third], [needle, end, third],
                                                        [start, end, needle]]])
    most = 0.0
    for off in np.linspace(4.9e-6, 5.1e-6, 21):
        points = np.vstack([grid, (grid[start] + grid[end]) / 2.0 + [0.0, off, 0.0]])
        needs = np.zeros_like(points)
        needs[start, 2] = 0.01
        move = surface_carry.layer_field(points, laid, needs, np.zeros(len(points), bool))
        most = max(most, float(np.abs(move).max()) / 0.01)
    return round(most, 2)


def surface_carry_needles_not_folded():
    """[two faces turned over, one 1 cm high and one a needle 0.1 mm high: the faces `folded` counts]."""
    before = np.array([[0.0, 0.0, 0.0], [0.02, 0.0, 0.0], [0.0, 0.01, 0.0], [0.0, 0.0001, 0.0]])
    after = before * [1.0, -1.0, 1.0]
    return surface_carry.folded(before, after, np.array([[0, 1, 2], [0, 1, 3]]))


def surface_carry_unturned():
    """[a square fan whose centre the fit moves past an edge, 0.5 mm in a 4 mm square and 3 cm in a 10 cm one: each
    one's faces `folded` as fitted, after `unturned`, and the faces it moved]."""
    def fan(side, past):
        before = np.array([[0, 0, 0], [side, 0, 0], [side, side, 0], [0, side, 0], [side / 2, side / 2, 0]], float)
        faces = np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])
        after = before.copy()
        after[4, 1] = -past
        fixed, moved = surface_carry.unturned(before, after, faces)
        return [surface_carry.folded(before, after, faces), surface_carry.folded(before, fixed, faces), moved]
    return [fan(0.004, 0.0005), fan(0.1, 0.03)]


def surface_carry_neck_outer():
    """[a two-walled toy neck band (TRELLIS.2's: 30 outer points 20 mm off the skin, 70 inner ones 3 mm inside it),
    over the neck level: its measured `gap_m` (mm)]."""
    points = np.column_stack([np.zeros(100), np.full(100, 1.5), np.zeros(100)])
    gaps = np.r_[np.full(30, 0.02), np.full(70, -0.003)]
    found = surface_carry.worn_measures(points, np.zeros((0, 3), int), np.zeros((100, 2)), {}, 0.0, {"neck": 1.4},
                                        gaps, {"gap_m"})
    return [round(found["gap_m"] * 1000, 2)]


def surface_carry_round_levels():
    """[the girths measured on a toy trunk 15 cm round (its Hips and Chest joints on its axis): of a tube 20 cm round
    it, of the same tube open over a quarter of its front (an open coat), of two strips 6 cm wide hanging 2 cm in front
    of it 5 cm either side of its middle (a scarf's ends inside the coat): each its sorted girth levels]."""
    angles = np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False)
    heights = np.linspace(0.85, 1.25, 21)

    def sheet(columns, closed):
        cols = len(columns)
        points = np.array([[x, y, z] for y in heights for x, z in columns])
        faces = [[row * cols + col, row * cols + (col + 1) % cols, (row + 1) * cols + col] for row in range(20)
                 for col in range(cols if closed else cols - 1)]
        faces += [[row * cols + (col + 1) % cols, (row + 1) * cols + (col + 1) % cols, (row + 1) * cols + col]
                  for row in range(20) for col in range(cols if closed else cols - 1)]
        return points, np.array(faces)

    tube = [(0.2 * np.sin(angle), 0.2 * np.cos(angle)) for angle in angles]
    coat = [place for place, angle in zip(tube, angles) if abs((angle + np.pi) % (2.0 * np.pi) - np.pi) > np.pi / 4.0]
    ends = [sheet([(x, 0.17 + 2.0 * (x - side) ** 2) for x in np.linspace(side - 0.03, side + 0.03, 7)], False)
            for side in (-0.05, 0.05)]  # each bowed 2 mm as a knit strip lies
    strips = (np.vstack([ends[0][0], ends[1][0]]), np.vstack([ends[0][1], ends[1][1] + len(ends[0][0])]))
    joint = {"Hips": np.array([0.0, 0.9, 0.0]), "Chest": np.array([0.0, 1.2, 0.0])}
    levels = {"hip": 0.95, "waist": 1.05, "chest": 1.15, "neck": 1.4}
    kinds = {f"girth_m.{level}" for level in ("hip", "waist", "chest")}
    found = []
    for points, faces in (sheet(tube, True), sheet(coat, False), strips):
        measured = surface_carry.worn_measures(points, faces, np.zeros((len(points), 2)), joint, 0.0, levels,
                                               np.zeros(len(points)), kinds)
        found.append(sorted(measured))
    return found


def worn_thinned_closed():
    """[a flat sheet 40 cm square on a 1 cm grid with a third face on its middle cell's diagonal (an edge three share,
    as quadric decimation leaves on a coat's wall) thinned to 3000 faces: its holes and openings (m)]."""
    side = np.linspace(0.0, 0.4, 41)
    grid = np.array([[x, y, 0.0] for y in side for x in side] + [[0.205, 0.205, 0.01]])
    corner = (np.arange(40)[:, None] * 41 + np.arange(40)[None]).ravel()
    middle = 20 * 41 + 20
    faces = np.r_[np.c_[corner, corner + 1, corner + 42], np.c_[corner, corner + 42, corner + 41],
                  [[middle, middle + 42, len(grid) - 1]]]
    rims = layered.rims_of(*worn.thinned(grid, faces, 3000))
    return [rims["holes"], rims["openings_m"]]


def layered_rims_round_bone():
    """[a cuff 18 cm round and 4 cm long, 1 to 5 cm past a forearm's end joint (its hand, a leaf, the skin it carries
    reaching 8 cm on), and a flat sheet 30 cm square 3 cm over that forearm with a 4 cm square hole: each one's holes
    (`layered.rims_of` given the body's `bone_segments`)]."""
    turns = np.linspace(0.0, 2.0 * np.pi, 48, endpoint=False)
    radius = 0.18 / (2.0 * np.pi)
    ring = np.array([[x, radius * np.cos(turn), radius * np.sin(turn)] for x in (0.26, 0.28, 0.30) for turn in turns])
    cuff = np.array([[row * 48 + col, row * 48 + (col + 1) % 48, (row + 1) * 48 + col] for row in range(2)
                     for col in range(48)] + [[row * 48 + (col + 1) % 48, (row + 1) * 48 + (col + 1) % 48,
                                               (row + 1) * 48 + col] for row in range(2) for col in range(48)])
    side = np.linspace(0.0, 0.3, 31)
    grid = np.array([[x, y - 0.15, 0.03] for y in side for x in side])
    cells = [(row, col) for row in range(30) for col in range(30) if not (13 <= row < 17 and 13 <= col < 17)]
    sheet = np.array([face for row, col in cells for face in (
        [row * 31 + col, row * 31 + col + 1, (row + 1) * 31 + col + 1],
        [row * 31 + col, (row + 1) * 31 + col + 1, (row + 1) * 31 + col])])
    posed = np.stack([np.eye(4), np.eye(4)])
    posed[1, 0, 3] = 0.25
    skin = np.array([[x, 0.0, 0.0] for x in np.linspace(0.0, 0.33, 34)])
    weights = np.stack([skin[:, 0] < 0.25, skin[:, 0] >= 0.25], axis=1).astype(float)
    bones = layered.bone_segments(posed, np.array([-1, 0]), skin, weights)
    return [layered.rims_of(ring, cuff, bones)["holes"], layered.rims_of(grid, sheet, bones)["holes"]]


def surface_carry_seam_welded():
    """[the most two copies of a seam's points lie apart (mm) after one step of averaging with their neighbours, run on
    a strip split down its middle as glTF splits a UV seam: on the split strip, then through `seam_welded`]."""
    across = np.linspace(-0.1, 0.1, 21)
    grid = np.array([[x, y, 0.0] for y in np.linspace(0.0, 0.1, 11) for x in across])
    seam = np.flatnonzero(np.isclose(grid[:, 0], 0.0))
    points = np.concatenate([grid, grid[seam]])  # the seam's right copies
    copy = dict(zip(seam.tolist(), range(len(grid), len(grid) + len(seam))))
    faces = []
    for row in range(10):
        for col in range(20):
            low, right, up, high = row * 21 + col, row * 21 + col + 1, (row + 1) * 21 + col, (row + 1) * 21 + col + 1
            if col >= 10:  # the right half takes the seam's own copies
                low, up = copy.get(low, low), copy.get(up, up)
            faces += [[low, right, up], [right, high, up]]
    faces = np.array(faces)

    def averaged(places, triangles):
        sums, counts = np.zeros_like(places), np.zeros(len(places))
        for corner in range(3):
            for other in (1, 2):
                np.add.at(sums, triangles[:, corner], places[triangles[:, (corner + other) % 3]])
                np.add.at(counts, triangles[:, corner], 1.0)
        return places + 0.5 * (sums / np.maximum(counts, 1.0)[:, None] - places), {}

    split = averaged(points, faces)[0]
    welded = surface_carry.seam_welded(points, faces, averaged)[0]
    return [round(float(np.linalg.norm(found[seam] - found[len(grid):], axis=1).max()) * 1000, 2)
            for found in (split, welded)]


def surface_carry_stretched():
    """[a toy sleeve hanging straight down an arm (shoulder 1.4 m, elbow 1.12, wrist 0.85) 10 cm past the wrist,
    stretched to end 5 cm past it: its end past the wrist then (cm, its 99.5th centile, so 4.7) and the most its points over the elbow's ease moved
    (mm); a toy trunk's hem at 0.6 m stretched up from the waist (1.0) to 0.75: its hem then (m), the most a point over
    the waist's ease moved (mm), and how far a hanging cuff of no trunk share moved (mm)]."""
    shoulder, elbow, wrist = np.array([0.0, 1.4, 0.0]), np.array([0.0, 1.12, 0.0]), np.array([0.0, 0.85, 0.0])
    sleeve = np.array([[0.05, height, 0.0] for height in np.linspace(1.4, 0.75, 66)])
    stretched = surface_carry.sleeve_stretched(sleeve, np.ones(len(sleeve)), shoulder, elbow, wrist, 0.10, 0.05)
    over_elbow = sleeve[:, 1] > 1.12 + surface_carry.STRETCH_EASE_M
    trunk = np.array([[0.1, height, 0.0] for height in np.linspace(1.3, 0.6, 71)] + [[0.3, 0.8, 0.0]])
    share = np.r_[np.ones(71), 0.0]
    hemmed = surface_carry.hem_stretched(trunk, share, 1.0, 0.6, 0.75)
    over_waist = trunk[:, 1] > 1.0 + surface_carry.STRETCH_EASE_M
    return [round(float(garment_measure.sleeve_past(stretched, shoulder, wrist)) * 100, 1),
            round(float(np.abs(stretched - sleeve)[over_elbow].max()) * 1000, 3),
            round(float(hemmed[:71, 1].min()), 3), round(float(np.abs(hemmed - trunk)[:71][over_waist[:71]].max()) * 1000, 3),
            round(float(np.abs(hemmed[71] - trunk[71]).max()) * 1000, 3)]


def surface_carried():
    """[a point 1 cm over a skin patch, and one 1 cm inside it, carried onto the patch turned a quarter about z and
    moved 10 cm up (cm); a point 1 cm over the left leg's patch 1 cm from the gap to the right leg's (the legs moved
    1 cm apart, out, each its own way): its move across (cm); the patch's turn read off its ring (the quarter, its
    z column); the faces turned over by a mirror; a skin 5 mm out of a ball laid back onto it (its most mm off)]."""
    across = np.linspace(-0.05, 0.05, 11)
    grid = np.array([[x, 0.0, z] for x in across for z in across])
    faces = np.array([[row * 11 + col, (row + 1) * 11 + col, row * 11 + col + 1] for row in range(10) for col in range(10)]
                     + [[(row + 1) * 11 + col, (row + 1) * 11 + col + 1, row * 11 + col + 1]
                        for row in range(10) for col in range(10)])
    quarter = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    placed = grid @ quarter.T + [0.0, 0.1, 0.0]
    turns = surface_carry.surface_turns(grid, placed, faces)
    normals = surface_carry.point_normals(grid, faces)
    areas = surface_carry.point_areas(grid, faces)
    moved, _ = surface_carry.carried(np.array([[0.0, 0.01, 0.0], [0.01, -0.01, 0.0]]), grid, normals, placed, turns,
                                     areas, np.zeros(len(grid), int), near=121)
    left, right = grid + [-0.06, 0.0, 0.0], grid + [0.06, 0.0, 0.0]
    legs = np.concatenate([left, right])
    leg_faces = np.concatenate([faces, faces + len(grid)])
    leg_placed = np.concatenate([left + [-0.01, 0.0, 0.0], right + [0.01, 0.0, 0.0]])
    leg_moved, _ = surface_carry.carried(np.array([[-0.02, 0.01, 0.0]]), legs, surface_carry.point_normals(legs, leg_faces),
                                         leg_placed, np.tile(np.eye(3), (len(legs), 1, 1)),
                                         surface_carry.point_areas(legs, leg_faces), np.repeat([1, 2], len(grid)),
                                         near=242)
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    ball_points, ball_faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    laid = surface_carry.registered(ball_points * 1.05, ball_faces, ball_points, ball_faces,
                                    np.zeros(len(ball_points), bool), steps=((0.05, 0.02), (0.02, 0.01)), rounds=3)
    off = np.abs(np.linalg.norm(laid, axis=1) - 0.1).max()
    return [np.round(moved * 100, 2).tolist(), round(float(leg_moved[0, 0] + 0.02) * 100, 2),
            np.round(turns[60][:, 2], 3).tolist(), surface_carry.folded(grid, grid * [-1.0, 1.0, 1.0], faces),
            bool(off < 0.0005)]


def joint_laid_kept():
    """[a neck point, a head point and a chest point registered 1 to 2 cm across and 3 to 4 cm down off their
    joints' place on a neck standing straight up, each one's laid place after `surface_carry.joint_laid` less its
    joints' place (cm)]: the neck's height its joints', its place across the registration's; the head wholly its joints'
    place; the chest the registration's."""
    names = ["Chest", "Neck1", "Neck2", "Head", "HeadEnd"]
    weights = np.eye(5)[[1, 3, 0]]
    start = np.array([[0.0, 1.45, 0.05], [0.0, 1.6, 0.0], [0.0, 1.3, 0.08]])
    laid = start + np.array([[0.01, -0.04, 0.0], [0.02, -0.03, 0.0], [0.01, -0.03, 0.0]])
    kept = surface_carry.joint_laid(laid, start, weights, names, np.array([0.0, 0.14, 0.0]))
    return np.round((kept - start) * 100, 2).tolist()


def drawn_inside_counted():
    """[a ball of skin under a garment 5 mm out and one 10 mm out: the outer garment's points inside the skin and
    inside the garment under, with 3 of its points laid 3 mm under the inner garment, 2 4 mm inside the skin (under the
    inner garment too) and 2 against the inner garment (1 mm under it: contact, not counted); the
    same with the inner garment's points on the skin's feet only (its faces hidden: none counted inside there)]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    outer = skin * 1.10
    outer[:3] = skin[:3] * 1.02
    outer[3:5] = skin[3:5] * 0.96
    outer[5:7] = skin[5:7] * 1.04
    drawn = {"inner": skin * 1.05, "outer": outer}
    garment_faces = {"inner": faces, "outer": faces}
    counts, _ = drawn_inside.frame_counts(drawn, garment_faces, skin, faces, np.zeros(len(faces), bool),
                                          ["inner", "outer"])
    hidden, _ = drawn_inside.frame_counts({"inner": skin * 0.97}, {"inner": faces}, skin, faces,
                                          np.ones(len(faces), bool), ["inner"])
    return [counts, hidden]


def drawn_inside_shoes():
    """[a shoe (a closed box 10 cm a side, skinned whole to a foot joint) round a skin ball's feet (its faces hidden),
    and a trouser hem's points: 3 laid 1 cm inside the box's side, 2 against it 1 mm in (contact) and 4 1 cm out: the
    hem's counts with the shoes at the bind, then with the foot moved 30 cm forward (the shoe gone from round them),
    and none read without shoes]."""
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.1))
    box = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(box.vertices, box.faces, 0.01), process=True)
    points = np.asarray(box.vertices, float)
    shoes = (points, np.asarray(box.faces), np.zeros((len(points), 4), int),
             np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))]))
    hem = np.array([[0.04, 0.0, 0.0], [0.04, 0.01, 0.0], [0.04, -0.01, 0.0], [0.049, 0.0, 0.01], [0.049, 0.01, 0.01],
                    [0.06, 0.0, 0.0], [0.06, 0.01, 0.0], [0.06, -0.01, 0.0], [0.06, 0.0, 0.01]])
    ball = trimesh.creation.icosphere(subdivisions=2, radius=0.03)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    hidden = np.ones(len(faces), bool)
    bind = np.eye(4)[None]
    moved = np.eye(4)
    moved[2, 3] = 0.3
    counts = [drawn_inside.frame_counts({"trousers": hem}, {"trousers": np.zeros((0, 3), int)}, skin, faces, hidden,
                                        ["trousers"], shoes=drawn_inside.shoes_posed(shoes, world, bind))[0]
              for world in (bind[0][None], moved[None])]
    bare = drawn_inside.frame_counts({"trousers": hem}, {"trousers": np.zeros((0, 3), int)}, skin, faces, hidden,
                                     ["trousers"])[0]
    return [*counts, bare]


def drawn_inside_shoe_hull():
    """[a shoe (a closed box 10 by 10 by 4 cm, its 8 corners its points) and two drawn points: one 5 mm inside it by its
    corner, and one 3 mm over its top and 4.5 cm off that corner, behind the corner's outward normal (read along it
    17.9 mm under the shoe): whether the inside gate counts each in it (`drawn_inside.inside_shoes`)]."""
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.04))
    points = np.asarray(box.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(box.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    drawn = np.array([[0.045, 0.045, 0.015], [0.006, 0.053, 0.03]])
    return [int(inside) for inside in drawn_inside.inside_shoes(drawn, shoes)]

def surface_carry_body_bounds():
    """[a trunk (a box 0.30 m wide, 0.20 deep, a bust 3 cm out in front of it 10 to 14 cm over the waist), a left leg
    (a tube 0.12 m across from hip to ankle) and a left arm (a tube 0.08 m across hanging from its shoulder joint) as
    the skin, a garment's photo targets the hip's and waist's width, the shin's (0.16: 2 cm a side) and the forearm's
    (0.12: 4 cm over the arm), as measured 0.33 and 0.22 deep at the hip and waist, its thigh 0.20 across and its upper
    sleeve 0.18, one layer worn under it at the hip: the bounds the fit takes (`surface_carry.body_bounds`: the depth
    hanging from the bust and back plus a layer's room front and back, the thigh the body's and the photo's room, the
    upper sleeve the arm's and the forearm's room), rounded to mm]."""
    from tools.characters.generated import surface_carry
    box = trimesh.creation.box(extents=(0.30, 0.40, 0.20))
    box.apply_translation([0.0, 1.05, 0.0])
    bust = trimesh.creation.box(extents=(0.20, 0.04, 0.03))
    bust.apply_translation([0.0, 1.22, 0.115])
    tube = trimesh.creation.cylinder(radius=0.06, height=0.8, sections=32)
    tube.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
    tube.apply_translation([0.1, 0.5, 0.0])
    arm = trimesh.creation.cylinder(radius=0.04, height=0.5, sections=32)
    arm.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1.0, 0.0, 0.0]))
    arm.apply_translation([0.3, 1.0, 0.0])
    parts = [trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, 0.02))
             for mesh in (box, tube, arm, bust)]
    starts = np.cumsum([0] + [len(part.vertices) for part in parts])
    skin = np.vstack([part.vertices for part in parts])
    faces = np.vstack([part.faces + start for part, start in zip(parts, starts)])
    leg, arms = np.zeros((len(skin), 2)), np.zeros((len(skin), 2))
    leg[starts[1]:starts[2], 0] = 1.0
    arms[starts[2]:starts[3], 0] = 1.0
    joint = {"LeftLeg": np.array([0.1, 0.9, 0.0]), "LeftShin": np.array([0.1, 0.5, 0.0]),
             "LeftFoot": np.array([0.1, 0.1, 0.0]), "Hips": np.array([0.0, 0.9, 0.0]),
             "Chest": np.array([0.0, 1.2, 0.0]), "LeftArm": np.array([0.3, 1.25, 0.0]),
             "RightArm": np.array([-0.3, 1.25, 0.0]), "LeftForeArm": np.array([0.3, 1.0, 0.0]),
             "LeftHand": np.array([0.3, 0.75, 0.0])}
    targets = {"width_m.hip": 0.36, "width_m.waist": 0.36, "leg_width_m.Left.shin": 0.16,
               "sleeve_width_m.Left.fore": 0.12}
    measured = {"depth_m.hip": 0.33, "depth_m.waist": 0.22, "leg_width_m.Left.thigh": 0.20,
                "sleeve_width_m.Left.upper": 0.18}
    bounds = surface_carry.body_bounds(targets, measured, skin, faces, arms, leg, joint, {"hip": 1.0, "waist": 1.1},
                                       {"hip": 1, "waist": 0})
    return {key: round(value, 3) for key, value in sorted(bounds.items())}


def surface_carry_depths_held():
    """[a trunk (a box 0.30 m wide, 0.20 deep from 0.85 to 1.25 m, a bust 3 cm out in front 1.20 to 1.24 m) under a
    garment whose waist depth is bounded, its chest carried to 0.22 deep (as carried 0.27) and its hip to 0.30, one
    layer worn under it at the chest: the depths held (`surface_carry.depths_held`, the chest at the body's own
    there plus a layer's room front and back for it and the one under it, the hip past its floor kept); the same with its chest as carried 0.235
    (held there, never blown out); and with no depth bounded (none held), rounded to mm]."""
    from tools.characters.generated import surface_carry
    box = trimesh.creation.box(extents=(0.30, 0.40, 0.20))
    box.apply_translation([0.0, 1.05, 0.0])
    bust = trimesh.creation.box(extents=(0.20, 0.04, 0.03))
    bust.apply_translation([0.0, 1.22, 0.115])
    parts = [trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, 0.02))
             for mesh in (box, bust)]
    skin = np.vstack([part.vertices for part in parts])
    faces = np.vstack([parts[0].faces, parts[1].faces + len(parts[0].vertices)])
    joint = {"Hips": np.array([0.0, 0.9, 0.0]), "Chest": np.array([0.0, 1.2, 0.0]),
             "LeftArm": np.array([0.3, 1.25, 0.0]), "RightArm": np.array([-0.3, 1.25, 0.0])}
    levels, layers = {"hip": 1.0, "waist": 1.1, "chest": 1.21}, {"hip": 0, "waist": 0, "chest": 1}
    carried = {"depth_m.chest": 0.22, "depth_m.hip": 0.30, "depth_m.waist": 0.24}

    def held(bounds, chest):
        found = surface_carry.depths_held(bounds, carried, {"depth_m.chest": chest, "depth_m.hip": 0.31}, skin,
                                          faces, np.zeros((len(skin), 2)), joint, levels, layers)
        return {key: round(value, 3) for key, value in sorted(found.items())}
    return [held({"depth_m.waist": 0.24}, 0.27), held({"depth_m.waist": 0.24}, 0.235), held({}, 0.27)]


def drawn_inside_stretched():
    """[a drawn model of two triangles (1 cm edges) at rest, saved at three frames: stretched 1.5 times along x, its
    far point then pulled to 3.5 cm and to 8 cm: each saved frame's p99.9 over the drawn rest (rounded) and its edges
    past EDGE_TORN (`drawn_inside.drawn_stretch`), and the inside step's count of them (`drawn_inside.stretched_count`:
    only at a frame past STRETCHED_P999_MOST)]."""
    from tools.characters.generated import drawn_inside
    rest = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0], [0.01, 0.01, 0.0]])
    faces = np.array([[0, 1, 2], [1, 3, 2]])
    still = rest * [1.5, 1.0, 1.0]
    pulled, torn = still.copy(), still.copy()
    pulled[3], torn[3] = [0.035, 0.01, 0.0], [0.08, 0.01, 0.0]
    edges = drawn_inside.rest_edges(rest, faces)
    read = [drawn_inside.drawn_stretch(frame, *edges) for frame in (still, pulled, torn)]
    return [[round(p999, 2) for p999, _ in read], [count for _, count in read],
            [drawn_inside.stretched_count(frame, *edges) for frame in (still, pulled, torn)]]


def drawn_inside_drawn_frames():
    """[the run frames the inside gate counts of 0 to 11 with the film from frame 6, all of them and pod 1 of 3's
    share (frames 1, 4, 7, 10)]."""
    from tools.characters.generated import drawn_inside
    return [drawn_inside.drawn_numbers(list(range(12)), 6), drawn_inside.drawn_numbers([1, 4, 7, 10], 6)]


def sheet_bound_shoes_kept():
    """[a shoe (a closed box 10 cm a side, posed at the bind) and a trouser hem's points, 3 laid 1 cm inside its side, 2
    1 mm in and 4 1 cm out, kept out of it by the draw (`sheet_bound.kept_out_of_shoes`): the points the inside gate
    still counts in the shoe, the least lie over its top (mm) of those that were inside, and how far the point 18 cm
    out moved (mm)]."""
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.1))
    box = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(box.vertices, box.faces, 0.01), process=True)
    points = np.asarray(box.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(box.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    hem = np.array([[0.04, 0.0, 0.0], [0.04, 0.01, 0.0], [0.04, -0.01, 0.0], [0.049, 0.0, 0.01], [0.049, 0.01, 0.01],
                    [0.06, 0.0, 0.0], [0.06, 0.01, 0.0], [0.06, -0.01, 0.0], [0.23, 0.0, 0.0]])
    kept = sheet_bound.kept_out_of_shoes(hem, shoes, [(np.zeros(3), np.array([0.0, 1.0, 0.0]), 0.45)] * 2)
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(kept[:5, 1].min() - 0.05) * 1000, 1),
            round(float(np.linalg.norm(kept[8] - hem[8])) * 1000, 1)]


def sheet_bound_finish_shod():
    """[a shoe (a closed box 10 cm a side, posed at the bind) and a trouser hem's finish points past its model's one
    point, 3 laid 1 cm inside its side, kept by `finish_kept` given the frame's shoes: the points the inside gate still
    counts in the shoe]."""
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.1))
    box = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(box.vertices, box.faces, 0.01), process=True)
    points = np.asarray(box.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(box.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    skin = trimesh.creation.box(extents=(0.1, 0.1, 0.1))
    skin.apply_translation([1.0, 0.0, 0.0])
    hem = np.array([[0.3, 0.0, 0.0], [0.04, 0.0, 0.0], [0.04, 0.01, 0.0], [0.04, -0.01, 0.0]])
    kept = sheet_bound.finish_kept({"frames": hem[None]}, 1, [np.asarray(skin.vertices)], np.asarray(skin.faces),
                                   np.zeros(len(skin.faces), bool), [],
                                   shoes=[(shoes, [(np.zeros(3), np.array([0.0, 1.0, 0.0]), 0.45)] * 2)])
    return [int(drawn_inside.inside_shoes(kept["frames"][0, 1:], shoes).sum())]


def sheet_bound_shoe_ring():
    """[a boot's shaft (a closed tube 6 cm round, 15 cm high, posed at the bind) and a trouser leg's tube 5 cm round
    its shin line from its foot to 30 cm up, its rings 5 mm apart, kept out of it by the draw
    (`sheet_bound.kept_out_of_shoes`): the points the inside gate still counts in the shaft, the leg's edges' most
    stretch over their rest, and its top ring's move (mm)]."""
    shaft = trimesh.creation.cylinder(radius=0.06, height=0.15, sections=72)
    shaft.apply_translation([0.0, 0.0, 0.075])
    shaft = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(shaft.vertices, shaft.faces, 0.005), process=True)
    points = np.asarray(shaft.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(shaft.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    turns, heights = np.meshgrid(np.arange(60) / 60 * 2.0 * np.pi, np.arange(61) * 0.005, indexing="ij")
    leg = np.column_stack([0.05 * np.cos(turns.ravel()), 0.05 * np.sin(turns.ravel()), heights.ravel()])
    edges = np.concatenate([np.column_stack([np.arange(60 * 61), (np.arange(60 * 61) + 61) % (60 * 61)]),
                            np.column_stack([np.arange(60 * 61), np.arange(60 * 61) + 1])[heights.ravel() < 0.2999]])
    kept = sheet_bound.kept_out_of_shoes(leg, shoes, [(np.zeros(3), np.array([0.0, 0.0, 1.0]), 0.45)] * 2)
    stretch = (np.linalg.norm(kept[edges[:, 0]] - kept[edges[:, 1]], axis=1)
               / np.linalg.norm(leg[edges[:, 0]] - leg[edges[:, 1]], axis=1))
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(stretch.max()), 2),
            round(float(np.linalg.norm(kept[60] - leg[60])) * 1000, 1)]


def sheet_bound_shoe_knee():
    """[the boot's shaft and trouser leg of `sheet_bound_shoe_ring` on shins whose knees stand 36 and 30 cm over the
    ankle, kept out of the shaft by the draw (`sheet_bound.kept_out_of_shoes`): per shin the points the inside gate
    still counts in the shaft, the most any of the leg's points within SHOE_KNEE_CLEAR_M of the knee or over it moved
    (mm), and how many of the leg's points up its line ended under the one below them]."""
    shaft = trimesh.creation.cylinder(radius=0.06, height=0.15, sections=72)
    shaft.apply_translation([0.0, 0.0, 0.075])
    shaft = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(shaft.vertices, shaft.faces, 0.005), process=True)
    points = np.asarray(shaft.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(shaft.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    turns, heights = np.meshgrid(np.arange(60) / 60 * 2.0 * np.pi, np.arange(61) * 0.005, indexing="ij")
    leg = np.column_stack([0.05 * np.cos(turns.ravel()), 0.05 * np.sin(turns.ravel()), heights.ravel()])
    found = []
    for knee in (0.36, 0.3):
        kept = sheet_bound.kept_out_of_shoes(leg, shoes, [(np.zeros(3), np.array([0.0, 0.0, 1.0]), knee)] * 2)
        near_knee = leg[:, 2] >= knee - sheet_bound.SHOE_KNEE_CLEAR_M
        rings = kept[:, 2].reshape(60, 61)
        found.append([int(drawn_inside.inside_shoes(kept, shoes).sum()),
                      round(float(np.linalg.norm(kept - leg, axis=1)[near_knee].max()) * 1000, 1),
                      int((np.diff(rings, axis=1) < 0.0).sum())])
    return found


def sheet_bound_shoe_overhangs():
    """[three thin rings of a shoe (annuli 3 to 8 cm round, 6 mm thick, 2 cm apart, posed at the bind) through a trouser
    leg's tube 5 cm round its shin line, kept out of them by the draw (`sheet_bound.kept_out_of_shoes`): the points the
    inside gate still counted in them, and the leg's edges' most stretch over their rest]: each ring's lift carries the
    leg into the ring over it, so it is cleared only read again past 8 times (b's trousers, walk frames 54 to 117)."""
    rings = []
    for number in range(3):
        ring = trimesh.creation.annulus(r_min=0.03, r_max=0.08, height=0.006, sections=72)
        ring.apply_translation([0.0, 0.0, 0.03 + number * 0.02])
        rings.append(trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(ring.vertices, ring.faces, 0.004), process=True))
    shell = trimesh.util.concatenate(rings)
    points = np.asarray(shell.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(shell.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    turns, heights = np.meshgrid(np.arange(60) / 60 * 2.0 * np.pi, np.arange(61) * 0.005, indexing="ij")
    leg = np.column_stack([0.05 * np.cos(turns.ravel()), 0.05 * np.sin(turns.ravel()), heights.ravel()])
    edges = np.concatenate([np.column_stack([np.arange(60 * 61), (np.arange(60 * 61) + 61) % (60 * 61)]),
                            np.column_stack([np.arange(60 * 61), np.arange(60 * 61) + 1])[heights.ravel() < 0.2999]])
    kept = sheet_bound.kept_out_of_shoes(leg, shoes, [(np.zeros(3), np.array([0.0, 0.0, 1.0]), 0.45)] * 2,
                                         np.zeros(len(leg), int))
    stretch = (np.linalg.norm(kept[edges[:, 0]] - kept[edges[:, 1]], axis=1)
               / np.linalg.norm(leg[edges[:, 0]] - leg[edges[:, 1]], axis=1))
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(stretch.max()), 2)]


def sheet_bound_shoe_legs():
    """[a boot's shaft (a closed tube 6 cm round, 8 cm high, 3 cm off the left shin line) and the left trouser leg's
    tube of `sheet_bound_shoe_ring` round that line, the right shin line 4 cm beside it (the legs passing in the walk),
    kept out of the shaft by the draw (`sheet_bound.kept_out_of_shoes`), every point's leg the left as read at the bind:
    the points the inside gate still counts in the shaft and the leg's edges' most stretch over their rest]."""
    shaft = trimesh.creation.cylinder(radius=0.06, height=0.08, sections=72)
    shaft.apply_translation([-0.03, 0.0, 0.04])
    shaft = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(shaft.vertices, shaft.faces, 0.005), process=True)
    points = np.asarray(shaft.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(shaft.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    turns, heights = np.meshgrid(np.arange(60) / 60 * 2.0 * np.pi, np.arange(61) * 0.005, indexing="ij")
    leg = np.column_stack([0.05 * np.cos(turns.ravel()), 0.05 * np.sin(turns.ravel()), heights.ravel()])
    edges = np.concatenate([np.column_stack([np.arange(60 * 61), (np.arange(60 * 61) + 61) % (60 * 61)]),
                            np.column_stack([np.arange(60 * 61), np.arange(60 * 61) + 1])[heights.ravel() < 0.2999]])
    shins = [(np.zeros(3), np.array([0.0, 0.0, 1.0]), 0.45), (np.array([0.04, 0.0, 0.0]), np.array([0.0, 0.0, 1.0]), 0.45)]
    kept = sheet_bound.kept_out_of_shoes(leg, shoes, shins, np.zeros(len(leg), int))
    stretch = (np.linalg.norm(kept[edges[:, 0]] - kept[edges[:, 1]], axis=1)
               / np.linalg.norm(leg[edges[:, 0]] - leg[edges[:, 1]], axis=1))
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(stretch.max()), 2)]


def sheet_bound_shoe_front():
    """[a shoe's front (a closed box 10 cm across, 25 cm up its shin line, its side 0.5 mm into a trouser leg's tube
    of `sheet_bound_shoe_ring`: a shoe's front pitched along the shin at toe-off) kept out of by the draw
    (`sheet_bound.kept_out_of_shoes`): the points the inside gate still counts in it, the leg's edges' most stretch
    over their rest, and the most any of its points moved (mm)]: a point just under the shoe's side is pushed out
    over it, never lifted up the shin line past the shoe's top (a's jeans at walk frame 216, n19)."""
    box = trimesh.creation.box(extents=(0.1, 0.1, 0.25))
    box.apply_translation([0.0995, 0.0, 0.1])
    box = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(box.vertices, box.faces, 0.005), process=True)
    points = np.asarray(box.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(box.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    turns, heights = np.meshgrid(np.arange(60) / 60 * 2.0 * np.pi, np.arange(61) * 0.005, indexing="ij")
    leg = np.column_stack([0.05 * np.cos(turns.ravel()), 0.05 * np.sin(turns.ravel()), heights.ravel()])
    edges = np.concatenate([np.column_stack([np.arange(60 * 61), (np.arange(60 * 61) + 61) % (60 * 61)]),
                            np.column_stack([np.arange(60 * 61), np.arange(60 * 61) + 1])[heights.ravel() < 0.2999]])
    kept = sheet_bound.kept_out_of_shoes(leg, shoes, [(np.zeros(3), np.array([0.0, 0.0, 1.0]), 0.45)] * 2,
                                         np.zeros(len(leg), int))
    stretch = (np.linalg.norm(kept[edges[:, 0]] - kept[edges[:, 1]], axis=1)
               / np.linalg.norm(leg[edges[:, 0]] - leg[edges[:, 1]], axis=1))
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(stretch.max()), 2),
            round(float(np.linalg.norm(kept - leg, axis=1).max()) * 1000, 1)]


def sheet_bound_moved_one_way():
    """[a cloth's 11 points in a row 1 mm apart, the first needing 1 cm up and the rest facing sideways (their own
    ways, as the under sheet's normals or a shoe point's turn beside a needing point), moved together
    (`sheet_bound.moved_together`): the longest edge over its rest, the first point's move up (mm); then a point on a
    garment under's sheet needing its 4 cm room and one 6 cm over it, past the read, kept off it
    (`sheet_bound.kept_off_under`): each one's height after (mm)]."""
    row = np.column_stack([np.arange(11) * 0.001, np.zeros(11), np.zeros(11)])
    need = np.where(np.arange(11) == 0, 0.01, 0.0)
    ways = np.tile([1.0, 0.0, 0.0], (11, 1))
    ways[0] = [0.0, 0.0, 1.0]
    moved = sheet_bound.moved_together(row, need, ways)
    edges = np.linalg.norm(np.diff(moved, axis=0), axis=1) / 0.001
    grid = np.stack(np.meshgrid(np.linspace(0.0, 0.2, 21), np.linspace(0.0, 0.2, 21), indexing="ij"), -1).reshape(-1, 2)
    sheet = np.column_stack([grid, np.zeros(len(grid))])
    corners = (np.arange(20)[:, None] * 21 + np.arange(20)[None, :]).ravel()
    faces = np.concatenate([np.column_stack([corners, corners + 21, corners + 1]),
                            np.column_stack([corners + 21, corners + 22, corners + 1])])
    kept = sheet_bound.kept_off_under(np.array([[0.1, 0.1, 0.0], [0.1, 0.1, 0.06]]), sheet, faces, 0.04)
    return [round(float(edges.max()), 2), round(float(moved[0, 2]) * 1000, 1),
            [round(float(height) * 1000, 1) for height in kept[:, 2]]]


def drawn_inside_joined():
    """[the counts of three frames counted on two pods (frames 0 and 2 on part 0, frame 1 on part 1) joined: each
    garment's counts in run order, its standing and most, the worst frame, the total, and whether the parts are gone;
    the join refused when a frame is missing; two parts counting the drawn frames 0, 6 and 7 of a run whose film
    starts at 6 (`expected`) joined, and refused when frame 6 is missing]."""
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        out = pathlib.Path(folder) / "inside" / "inside.json"
        drawn_inside.summed({"tee": {"skin": [0, 4]}}, {"frame": 2, "points": 4}, [0, 2],
                            out.with_name("inside_part0.json"))
        drawn_inside.summed({"tee": {"skin": [7]}}, {"frame": 1, "points": 7}, [1], out.with_name("inside_part1.json"))
        total = drawn_inside.joined(out, 2)
        record = json.loads(out.read_text())
        gone = not any(out.parent.glob("inside_part*"))
        drawn_inside.summed({"tee": {"skin": [0]}}, {}, [0], out.with_name("inside_part0.json"))
        drawn_inside.summed({"tee": {"skin": [0]}}, {}, [2], out.with_name("inside_part1.json"))
        try:
            drawn_inside.joined(out, 2)
            refused = False
        except SystemExit:
            refused = True
        drawn = []
        for counted in ([0, 6, 7], [0, 7]):
            for part, numbers in enumerate((counted[:1], counted[1:])):
                drawn_inside.summed({"tee": {"skin": [0] * len(numbers)}}, {}, numbers,
                                    out.with_name(f"inside_part{part}.json"), [0, 6, 7])
            try:
                drawn_inside.joined(out, 2)
                drawn.append(json.loads(out.read_text())["numbers"])
            except SystemExit:
                drawn.append("refused")
    return [record["garments"]["tee"]["skin"], record["standing"], record["most"], record["worst"]["frame"], total,
            gone, refused, drawn]


def drawn_inside_beside():
    """[a ball of skin under a garment of two walls (5 and 9 mm out, each turned out of the cloth) and an outer
    garment's points: 3 3 mm under its inner wall, 2 between its walls, the rest 2 cm out: how many count inside it
    when both lie on the chest, when the outer one's lie on the arm over the chest's skin, when both lie on the chest
    over the arm's skin (read across the gap from the arm), and when the outer one's lie on the arm over the arm's
    skin (beside it): in the last three only those within its cloth]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    under = np.concatenate([skin * 1.05, skin * 1.09])
    under_faces = np.concatenate([faces[:, ::-1], faces + len(skin)])
    outer = skin * 1.2
    outer[:3] = skin[:3] * 1.02
    outer[3:5] = skin[3:5] * 1.06
    names = ["Root", "Chest", "LeftShoulder", "LeftArm"]
    parents = np.array([0, 0, 1, 2])
    counted = []
    for bone, skin_bone in ((1, 1), (3, 1), (1, 3), (3, 3)):
        parts = {"inner": np.full(len(under), 1), "outer": np.full(len(outer), bone), "parents": parents,
                 "limbs": drawn_inside.limbs_of(names, parents), "skin": np.full(len(skin), skin_bone)}
        counts, _ = drawn_inside.frame_counts({"inner": under, "outer": outer}, {"inner": under_faces, "outer": faces},
                                              skin, faces, np.zeros(len(faces), bool), ["inner", "outer"], parts)
        counted.append(counts["outer"]["under inner"])
    return counted


def drawn_inside_entered():
    """[an arm's ball of skin and an outer garment's points 2 cm out of it, a garment under of two walls (9 and 9.4 cm
    round a chest beside it, each turned out of the cloth, its outer wall read off the chest's skin at rest) 2.6 cm
    out along the arm's way at the nearest, on the arm's parent bone: how many count inside it (each way out enters its
    outer wall from outside); the beside garment's four counts (`drawn_inside_beside`) with its walls read]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=1.0)
    unit, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    middle = np.array([0.24, 0.0, 0.0])
    under = np.concatenate([middle + unit * 0.09, middle + unit * 0.094])
    under_faces = np.concatenate([faces[:, ::-1], faces + len(unit)])
    walls = {"inner": drawn_inside.outer_walls(under, under_faces, middle + unit * 0.085, faces)}
    names, parents = ["Root", "Chest", "LeftShoulder", "LeftArm"], np.array([0, 0, 1, 2])
    parts = {"inner": np.full(len(under), 2), "outer": np.full(len(unit), 3), "parents": parents,
             "limbs": drawn_inside.limbs_of(names, parents), "skin": np.full(len(unit), 3)}
    counts, _ = drawn_inside.frame_counts({"inner": under, "outer": unit * 0.12},
                                          {"inner": under_faces, "outer": faces}, unit * 0.1, faces,
                                          np.zeros(len(faces), bool), ["inner", "outer"], parts, walls)
    skin = unit * 0.1
    beside = np.concatenate([skin * 1.05, skin * 1.09])
    beside_walls = {"inner": drawn_inside.outer_walls(beside, under_faces, skin, faces)}
    outer = skin * 1.2
    outer[:3] = skin[:3] * 1.02
    outer[3:5] = skin[3:5] * 1.06
    counted = []
    for bone, skin_bone in ((1, 1), (3, 1), (1, 3), (3, 3)):
        parts = {"inner": np.full(len(beside), 1), "outer": np.full(len(outer), bone), "parents": parents,
                 "limbs": drawn_inside.limbs_of(names, parents), "skin": np.full(len(skin), skin_bone)}
        beside_counts, _ = drawn_inside.frame_counts({"inner": beside, "outer": outer},
                                                     {"inner": under_faces, "outer": faces}, skin, faces,
                                                     np.zeros(len(faces), bool), ["inner", "outer"], parts,
                                                     beside_walls)
        counted.append(beside_counts["outer"]["under inner"])
    return [counts["outer"]["under inner"], counted]


def drawn_inside_under_a_flap():
    """[a ball of skin, a garment under drawn in two walls (10.5 and 10.9 cm, each turned out of the cloth) with a flap
    of two walls lying out over it (11.6 and 11.8 cm, as b's hood over his jacket's collar), its sheet at 10.8 and
    11.7 cm, and an outer garment's points 12 cm out but 3 laid at 10.2 cm (under the garment), 2 at 10.65 (within its
    cloth) and 4 across the ball from them at 11.2 (over it, under the flap), its sheet at 11.2 cm: how many the inside gate counts inside the
    garment under without the run's sheets and with them; how many of the 4 and of the 5 `kept_out_of_drawn` moves
    with the sheets]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    count = len(skin)
    under = np.concatenate([skin * 1.05, skin * 1.09, skin * 1.16, skin * 1.18])
    under_faces = np.concatenate([faces[:, ::-1], faces + count, faces[:, ::-1] + 2 * count, faces + 3 * count])
    outer = skin * 1.2
    outer[:3] = skin[:3] * 1.02
    outer[3:5] = skin[3:5] * 1.065
    flap = np.argsort(skin[:, 0] - skin[0, 0])[:4]  # beside each other, far from the 5 moved
    outer[flap] = skin[flap] * 1.12
    sheets = {"outer": (skin * 1.12, faces), "inner": (np.concatenate([skin * 1.08, skin * 1.17]),
                                                         np.concatenate([faces, faces + count]))}
    counted = [drawn_inside.frame_counts({"inner": under, "outer": outer}, {"inner": under_faces, "outer": faces},
                                         skin, faces, np.zeros(len(faces), bool), ["inner", "outer"],
                                         sheets=given)[0]["outer"]["under inner"] for given in (None, sheets)]
    bone, one = np.zeros(count, np.int64), np.array([0])
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone),
                                         [(under, under_faces, np.zeros(len(under), np.int64), None)],
                                         sheets=[(sheets["outer"], sheets["inner"])])
    moved = np.linalg.norm(kept - outer, axis=1) > 1e-6  # past its float32 rounding
    return [*counted, int(moved[flap].sum()), int(moved[:5].sum())]


def drawn_inside_sheet_cut_away():
    """[a ball of skin, a garment under drawn in two walls (10.5 and 10.9 cm, each turned out of the cloth), its sheet
    at 10.8 cm, and an outer garment's points 12 cm out but 3 laid at 10.2 cm (under that sheet) where the outer
    garment's sheet was cut away (the ball's far side, as `layered.in_hood` cuts b's jacket's behind his neck: only a
    piece of it 14 cm out, over the sheet under, is left there) and 3 so laid where it is kept (11.2 cm): how many the
    inside gate counts inside the garment under without the run's sheets and with them; how many of the cut-away 3
    and of the kept 3 `kept_out_of_drawn` moves with the sheets, and `kept_off_under` (room 4 mm) given the outer
    garment's own sheet]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    count = len(skin)
    under = np.concatenate([skin * 1.05, skin * 1.09])
    under_faces = np.concatenate([faces[:, ::-1], faces + count])
    order = np.argsort(skin[:, 0])
    cut, kept_side = order[:3], order[-3:]
    outer = skin * 1.2
    outer[cut] = skin[cut] * 1.02
    outer[kept_side] = skin[kept_side] * 1.02
    near_half = (skin[faces, 0] > 0.0).all(axis=1)
    own = (np.concatenate([skin * 1.12, skin * 1.4]), np.concatenate([faces[near_half], faces[~near_half] + count]))
    sheets = {"outer": own, "inner": (skin * 1.08, faces)}
    counted = [drawn_inside.frame_counts({"inner": under, "outer": outer}, {"inner": under_faces, "outer": faces},
                                         skin, faces, np.zeros(len(faces), bool), ["inner", "outer"],
                                         sheets=given)[0]["outer"]["under inner"] for given in (None, sheets)]
    bone, one = np.zeros(count, np.int64), np.array([0])
    drawn_kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone),
                                               [(under, under_faces, np.zeros(len(under), np.int64), None)],
                                               sheets=[(own, sheets["inner"])])
    under_kept = sheet_bound.kept_off_under(outer, skin * 1.08, faces, 0.004, own=own)
    moved = [np.linalg.norm(kept - outer, axis=1) > 1e-6 for kept in (drawn_kept, under_kept)]  # past float32 rounding
    return [*counted, *([int(each[cut].sum()), int(each[kept_side].sum())] for each in moved)]


def drawn_inside_hood_covers():
    """[which of a hoodie's drawn points are its hood (`drawn_inside.hood_of`: a back point in the band behind the
    neck, a throat point over the neck joint, a chest point under it) and a jacket's hood (None); a ball of skin, a
    garment under drawn in two walls (10.5 and 10.9 cm, each turned out of the cloth) whose half at +x is its hood, and
    an outer garment's points 12 cm out but 3 laid at 10.2 cm under the hood and 3 under its body (-x): how many the
    inside gate counts inside the garment under without the hood and with it; how many of the 3 under the hood and of
    the 3 under its body `kept_out_of_drawn` moves given the hood]."""
    joints, names = joints_at(NECK_AND_ARMS)
    neck_skin = np.array([[0.0, 1.45, 0.05], [0.0, 1.45, -0.05]])
    weights = np.zeros((2, len(names)))
    weights[:, names.index("Neck1")] = 1.0
    drawn = np.array([[0.05, 1.42, -0.08], [0.0, 1.47, 0.08], [0.0, 1.30, 0.10]])
    labels = [drawn_inside.hood_of(name, drawn, neck_skin, weights, joints, names) for name in ("hoodie", "jacket")]
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    count = len(skin)
    under = np.concatenate([skin * 1.05, skin * 1.09])
    under_faces = np.concatenate([faces[:, ::-1], faces + count])
    hood = under[:, 0] > 0.0
    order = np.argsort(skin[:, 0])
    body, hooded = order[:3], order[-3:]
    outer = skin * 1.2
    outer[body] = skin[body] * 1.02
    outer[hooded] = skin[hooded] * 1.02
    counted = [drawn_inside.frame_counts({"inner": under, "outer": outer}, {"inner": under_faces, "outer": faces},
                                         skin, faces, np.zeros(len(faces), bool), ["inner", "outer"],
                                         hoods=given)[0]["outer"]["under inner"]
               for given in (None, {"inner": hood, "outer": None})]
    bone, one = np.zeros(count, np.int64), np.array([0])
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone),
                                         [(under, under_faces, np.zeros(len(under), np.int64), None, hood)])
    moved = np.linalg.norm(kept - outer, axis=1) > 1e-6  # past float32 rounding
    return [labels[0].tolist(), labels[1], *counted, int(moved[hooded].sum()), int(moved[body].sum())]

def sheet_bound_room_between():
    """[a coat's point 5 mm over a roll-neck's flat sheet (its room 22 mm: its own 4.5 and a scarf's 17.5 worn between,
    `unders_of`), the scarf's sheet 1 m aside and then 1 cm over the roll-neck's: the point's room over the roll-neck
    (`sheet_bound.rooms_over`, mm) each; its height over the roll-neck after `kept_off_unders` with the scarf aside
    (mm)]."""
    grid = np.stack(np.meshgrid(np.linspace(0.0, 0.2, 21), np.linspace(0.0, 0.2, 21), indexing="ij"), -1).reshape(-1, 2)
    corners = (np.arange(20)[:, None] * 21 + np.arange(20)[None, :]).ravel()
    faces = np.concatenate([np.column_stack([corners, corners + 21, corners + 1]),
                            np.column_stack([corners + 21, corners + 22, corners + 1])])
    rollneck = np.column_stack([grid, np.zeros(len(grid))])
    point = np.array([[0.1, 0.1, 0.005]])
    rooms = []
    for scarf in (rollneck + [1.0, 0.0, 0.0], rollneck + [0.0, 0.0, 0.01]):
        unders = [(rollneck, faces, 0.022), (scarf, faces, 0.0175)]
        rooms.append(round(float(sheet_bound.rooms_over(point, unders)[0]) * 1000, 2))
    kept = sheet_bound.kept_off_unders(point, [(rollneck, faces, 0.022), (rollneck + [1.0, 0.0, 0.0], faces, 0.0175)])
    return [*rooms, round(float(kept[0, 2]) * 1000, 2)]


def sheet_bound_kept_over_and_out():
    """[a flat sheet (normal +z) with points bound 2 and 5 mm over it, drawn 3 mm low and 3 mm high, and one bound 1 cm
    past its rim, drawn 3 mm low: their heights after `kept_over_sheet` (mm); points 2 mm inside a box of skin, one where it is drawn and one over its hidden
    faces, and one 3 mm out of it: their heights over its top after `kept_out_of_skin` (mm); and a cloth's two walls
    0.6 mm apart, the inner 1 mm in the skin: their gap after (mm, its outer wall carried with it); a point 2 mm in a
    box of skin of 10 cm faces, 7 cm from its nearest point, and one 3 mm out of a skin whose normals turn in (read
    in by them alone), one 2 mm in it (its height by them outward, never moved out by them) and its neighbour 0.5 mm
    out of it (carried out with it, never in along them): their heights over its top after (mm); points 2 and 10 mm over the flat sheet and one
    10 mm up 3 cm past its rim after `kept_within_build` to 6 mm (mm); `far_split` of (far, past, uncarried) for each of
    eight points: (filled, laid)]."""
    sheet, faces = flat_grid(21, 0.005)
    front = sheet_bound.REGIONS.index("torso_front")
    points = np.array([[0.05, 0.05, 0.002], [0.05, 0.06, 0.005], [0.11, 0.05, 0.0]])
    binding = sheet_bound.bound(points, np.full(len(points), front), sheet, faces, np.full(len(sheet), front))
    placed = sheet_bound.drawn(binding, sheet, faces) + np.array([[0.0, 0.0, -0.003], [0.0, 0.0, 0.003],
                                                                  [0.0, 0.0, -0.003]])
    kept = sheet_bound.kept_over_sheet(placed, binding, sheet, faces, np.zeros(len(points), bool))
    box = trimesh.creation.box(extents=[0.1, 0.1, 0.1]).subdivide_to_size(0.01)
    skin, skin_faces = np.asarray(box.vertices), np.asarray(box.faces)
    hidden = skin[skin_faces].mean(axis=1)[:, 0] > 0.0
    near = np.array([[-0.02, 0.0, 0.048], [0.02, 0.0, 0.048], [-0.02, 0.03, 0.053], [-0.03, -0.03, 0.049],
                     [-0.03, -0.03, 0.0496]])
    out = sheet_bound.kept_out_of_skin(near, skin, skin_faces, hidden)
    coarse = trimesh.creation.box(extents=[0.1, 0.1, 0.1])
    middle = np.array([[0.0, 0.0, 0.048]])
    far = sheet_bound.kept_out_of_skin(middle, np.asarray(coarse.vertices), np.asarray(coarse.faces),
                                       np.zeros(len(coarse.faces), bool))
    turned = sheet_bound.kept_out_of_skin(np.array([[0.0, 0.0, 0.053], [0.01, 0.0, 0.048], [0.0105, 0.0, 0.0505]]), skin,
                                          skin_faces[:, ::-1], np.zeros(len(skin_faces), bool))
    within = sheet_bound.kept_within_build(np.array([[0.03, 0.05, 0.002], [0.07, 0.05, 0.01], [0.13, 0.05, 0.01]]),
                                           sheet, faces, 0.006, np.zeros(3, bool))
    return [np.round(kept[:, 2] * 1000, 2).tolist(), np.round((out[:3, 2] - 0.05) * 1000, 2).tolist(),
            round(float(out[4, 2] - out[3, 2]) * 1000, 2), round(float(far[0, 2] - 0.05) * 1000, 2),
            np.round((turned[:, 2] - 0.05) * 1000, 2).tolist(), np.round(within[:, 2] * 1000, 2).tolist(),
            [list(map(bool, pair)) for pair in zip(*sheet_bound.far_split(*np.array(
                [[far, past, laid] for far in (False, True) for past in (False, True) for laid in (False, True)]).T))]]


def sheet_bound_facing_now():
    """[a point bound evenly to two separate sheet triangles, its nearest first, the second lying flat beside it,
    turned 75.5 degrees (cosine 0.25) and folded right over: each case's weights as the sheet now lies
    (`sheet_bound.facing_now`), rounded to 3 places]."""
    def weights(degrees):
        turn = np.radians(degrees)
        second = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, np.cos(turn), np.sin(turn)]]) + [2.0, 0.0, 0.0]
        sheet = np.r_[[[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]], second]
        binding = {"triangles": np.array([[0, 1]]), "bary": np.full((1, 2, 3), 1.0 / 3.0),
                   "offsets": np.zeros((1, 2, 3)), "weights": np.array([[0.5, 0.5]])}
        now = sheet_bound.facing_now(binding, sheet, np.array([[0, 1, 2], [3, 4, 5]]))
        return np.round(now["weights"][0], 3).tolist()
    return [weights(0.0), weights(float(np.degrees(np.arccos(0.25)))), weights(180.0)]


def sheet_bound_far_left():
    """[on a flat sheet (normal +z), a point bound 5 mm over it drawn 3 mm low and a point 10 mm up, each once near and
    once far (`fill_of`'s far, which follow their near neighbours): their heights after `kept_over_sheet` and after
    `kept_within_build` to 6 mm (mm)]."""
    sheet, faces = flat_grid(21, 0.005)
    front = sheet_bound.REGIONS.index("torso_front")
    points = np.array([[0.05, 0.05, 0.005], [0.03, 0.05, 0.005]])
    binding = sheet_bound.bound(points, np.full(2, front), sheet, faces, np.full(len(sheet), front))
    low = sheet_bound.drawn(binding, sheet, faces) - np.array([0.0, 0.0, 0.003])
    over = sheet_bound.kept_over_sheet(low, binding, sheet, faces, np.array([False, True]))
    up = np.array([[0.05, 0.05, 0.01], [0.03, 0.05, 0.01]])
    within = sheet_bound.kept_within_build(up, sheet, faces, 0.006, np.array([False, True]))
    return [np.round(over[:, 2] * 1000, 2).tolist(), np.round(within[:, 2] * 1000, 2).tolist()]


def sheet_bound_kept_out_in_rounds():
    """[two closed boxes of skin with a 4 mm slot between them (the lower's top at 0, the upper's bottom 4 mm over it),
    a point 12 mm deep in the lower and its neighbour in the slot 1.5 mm over the lower: the heights of both after
    `kept_out_of_skin` (mm), and how many of them the inside gate counts in the skin (`drawn_inside.inside_body`)]."""
    lower = trimesh.creation.box(extents=[0.1, 0.1, 0.1]).subdivide_to_size(0.01)
    lower.apply_translation([0.0, -0.05, 0.0])
    upper = trimesh.creation.box(extents=[0.1, 0.1, 0.1]).subdivide_to_size(0.01)
    upper.apply_translation([0.0, 0.054, 0.0])
    skin = np.concatenate([lower.vertices, upper.vertices])
    skin_faces = np.concatenate([lower.faces, upper.faces + len(lower.vertices)])
    hidden = np.zeros(len(skin_faces), bool)
    points = np.array([[0.0, -0.012, 0.0], [0.002, 0.0015, 0.0]])
    kept = sheet_bound.kept_out_of_skin(points, skin, skin_faces, hidden)
    inside = drawn_inside.inside_body(kept, skin, skin_faces, hidden)
    return [np.round(kept[:, 1] * 1000, 1).tolist(), int(inside.sum())]


def sheet_bound_shod_and_skinned():
    """[a boot's shaft (a closed ring 4 to 5 cm round, 10 cm high, posed at the bind) round a shin's skin 4.6 cm round, and
    a trouser point 3.6 cm off the shin's line inside the skin, kept out of the shoes and the skin
    (`sheet_bound.kept_out_of_shoes_and_skin`): the points the inside gate counts in the shoe, the point's way off the
    line and its height after (mm): carried out over the shaft's top]."""
    shaft = trimesh.creation.annulus(r_min=0.04, r_max=0.05, height=0.1, sections=72)
    shaft.apply_translation([0.0, 0.0, 0.05])
    shaft = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(shaft.vertices, shaft.faces, 0.005), process=True)
    points = np.asarray(shaft.vertices, float)
    shoes = drawn_inside.shoes_posed((points, np.asarray(shaft.faces), np.zeros((len(points), 4), int),
                                      np.column_stack([np.ones(len(points)), np.zeros((len(points), 3))])),
                                     np.eye(4)[None], np.eye(4)[None])
    shin = trimesh.creation.cylinder(radius=0.046, height=0.3, sections=72)
    shin.apply_translation([0.0, 0.0, 0.15])
    shin = trimesh.Trimesh(*trimesh.remesh.subdivide_to_size(shin.vertices, shin.faces, 0.005), process=True)
    shins = [(np.zeros(3), np.array([0.0, 0.0, 1.0]), 0.45)] * 2
    point = np.array([[0.036, 0.0, 0.08]])
    kept = sheet_bound.kept_out_of_shoes_and_skin(point, (shoes, shins, sheet_bound.legs_of(point, shins)),
                                                  np.asarray(shin.vertices), np.asarray(shin.faces),
                                                  np.zeros(len(shin.faces), bool))
    return [int(drawn_inside.inside_shoes(kept, shoes).sum()), round(float(np.linalg.norm(kept[0, :2])) * 1000, 1),
            round(float(kept[0, 2]) * 1000, 1)]


def sheet_bound_kept_under_a_hood():
    """[a jacket's point 5 mm under a hoodie's sheet, kept off it (`sheet_bound.kept_off_under`, room 4 cm) with its own
    sheet 5 mm under the hoodie's there (the hood lying out over its collar), and with its own sheet 5 mm over it: its
    height after (mm), each]."""
    grid = np.stack(np.meshgrid(np.linspace(0.0, 0.2, 21), np.linspace(0.0, 0.2, 21), indexing="ij"), -1).reshape(-1, 2)
    corners = (np.arange(20)[:, None] * 21 + np.arange(20)[None, :]).ravel()
    faces = np.concatenate([np.column_stack([corners, corners + 21, corners + 1]),
                            np.column_stack([corners + 21, corners + 22, corners + 1])])
    sheet = np.column_stack([grid, np.zeros(len(grid))])
    point = np.array([[0.1, 0.1, -0.005]])
    return [round(float(sheet_bound.kept_off_under(point, sheet, faces, 0.04,
                                                   own=(sheet + [0.0, 0.0, lift], faces))[0, 2]) * 1000, 1)
            for lift in (-0.005, 0.005)]


def sheet_bound_kept_off_the_skin():
    """[a closed box of skin whose top is a fan of long triangles (as her shin's by her boot top, #223 cinside), its
    sides 4 mm ones, and 500 points up to 2 cm under its top: how many of them ray parity reads inside it after
    `kept_out_of_skin`, as drawn and rounded to float32 as saved; their least distance off the skin (mm)]."""
    box = trimesh.creation.box(extents=[0.1, 0.1, 0.1]).subdivide_to_size(0.004)
    vertices, faces = np.asarray(box.vertices), np.asarray(box.faces)
    top = (vertices[faces][:, :, 2] > 0.0499).all(axis=1)
    sides = trimesh.Trimesh(vertices, faces[~top], process=False)
    rim = sides.edges[trimesh.grouping.group_rows(sides.edges_sorted, require_count=1)]
    whole = trimesh.Trimesh(np.r_[vertices, [[0.0, 0.0, 0.05]]],
                            np.r_[faces[~top], np.c_[rim, np.full(len(rim), len(vertices))]], process=False)
    trimesh.repair.fix_normals(whole)
    skin, skin_faces = np.asarray(whole.vertices), np.asarray(whole.faces)
    points = np.c_[np.random.default_rng(0).uniform(-0.045, 0.045, (500, 2)),
                   np.random.default_rng(1).uniform(0.03, 0.0499, 500)]
    kept = sheet_bound.kept_out_of_skin(points, skin, skin_faces, np.zeros(len(skin_faces), bool))
    off = trimesh.proximity.closest_point(whole, kept)[1]
    return [[int(whole.contains(kept).sum()), int(whole.contains(kept.astype(np.float32).astype(float)).sum())],
            round(float(off.min()) * 1000, 2)]


def sheet_bound_frames_shared():
    """[the run frames of 10 pod 1 of 4 draws and its part; every frame unshared; two parts' frames (numbers 0, 2 and
    1, 3, each frame's points its number) joined: the frames' numbers in order, the worst drawn stretch and its frame,
    and the parts left]."""
    import tempfile
    shared, unshared = sheet_bound.shared_frames(10, "1/4"), sheet_bound.shared_frames(4, "")
    with tempfile.TemporaryDirectory() as folder:
        out = pathlib.Path(folder)
        for part, numbers, worst in ((0, [0, 2], 1.5), (1, [1, 3], 2.5)):
            frames = np.repeat(np.asarray(numbers, np.float32)[:, None, None], 2, axis=1).repeat(3, axis=2)
            np.savez(out / f"tee_bound_part{part}.npz", numbers=np.asarray(numbers), frames=frames, faces=np.zeros((1, 3)))
            (out / f"tee_bound_part{part}.json").write_text(json.dumps(
                {"drawn_stretch_p99": 1.0, "drawn_stretch_p999_most": 1.1, "drawn_stretch_most": worst,
                 "drawn_stretch_most_frame": numbers[1], "sheet_stretch_p99_most": 1.0, "sheet_stretch_most": 1.0}))
        found = sheet_bound.joined(out, "tee", 2)
        frames = np.load(out / "tee_bound.npz")["frames"]
        left = sorted(path.name for path in out.iterdir())
    return [list(shared), list(unshared), frames[:, 0, 0].tolist(), found["drawn_stretch_most"], found["drawn_stretch_most_frame"],
            left]


def sheet_bound_kept_out_of_drawn():
    """[a ball of skin under a garment drawn 5 mm out (its faces its outer wall) and an outer garment's points 10 mm out
    but 3 laid 3 mm under the inner garment: the outer's points the inside gate counts inside the inner garment before
    and after `kept_out_of_drawn`, those 3's heights over the inner garment after (mm), and how many points moved; a
    jeans' draw words with two `drawn=` read apart (`drawn_words_of`); whether its points are those it saves (float32)]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    inner, outer = skin * 1.05, skin * 1.10
    outer[:3] = skin[:3] * 1.02
    bone, one = np.zeros(len(skin), np.int64), np.array([0])
    gate = {"inner": bone, "outer": bone, "parents": one, "limbs": one, "skin": bone}
    walls = {"inner": np.ones(len(faces), bool), "outer": np.ones(len(faces), bool)}
    counted = [drawn_inside.frame_counts({"inner": inner, "outer": points}, {"inner": faces, "outer": faces}, skin, faces,
                                         np.zeros(len(faces), bool), ["inner", "outer"], gate, walls)[0]["outer"]["under inner"]
               for points in (outer, sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone),
                                                                    [(inner, faces, bone, walls["inner"])]))]
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone), [(inner, faces, bone, walls["inner"])])
    words = sheet_bound.drawn_words_of(["draw", "run.npz", "under=tee:jersey", "drawn=/a/tee_bound.npz", "drawn=/b/x.npz"])
    return [counted, np.round((np.linalg.norm(kept[:3], axis=1) - 0.105) * 1000, 2).tolist(),
            int((np.linalg.norm(kept - outer, axis=1) > 1e-7).sum()), list(words),
            bool(np.array_equal(kept, kept.astype(np.float32).astype(float)))]


def sheet_bound_kept_out_of_walls():
    """[a ball of skin under a garment of five walls 3 mm apart (103 to 115 mm out, each its outer wall) and an outer
    garment 118 mm out but 3 points laid 100.5 mm out, under them all: those 3 the inside gate counts inside the walls
    before and after `kept_out_of_drawn`, their height over the outermost wall after (mm)]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    walls = np.concatenate([skin * scale for scale in (1.03, 1.06, 1.09, 1.12, 1.15)])
    wall_faces = np.concatenate([faces + number * len(skin) for number in range(5)])
    outer = skin * 1.18
    outer[:3] = skin[:3] * 1.005
    bone, one = np.zeros(len(skin), np.int64), np.array([0])
    under = [(walls, wall_faces, np.zeros(len(walls), np.int64), np.ones(len(wall_faces), bool))]
    gate = {"walls": np.zeros(len(walls), np.int64), "outer": bone, "parents": one, "limbs": one, "skin": bone}
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone), under)
    counted = [drawn_inside.frame_counts({"walls": walls, "outer": points}, {"walls": wall_faces, "outer": faces}, skin,
                                         faces, np.zeros(len(faces), bool), ["walls", "outer"], gate,
                                         {"walls": under[0][3], "outer": np.ones(len(faces), bool)})[0]["outer"]["under walls"]
               for points in (outer, kept)]
    return [counted, np.round((np.linalg.norm(kept[:3], axis=1) - 0.115) * 1000, 2).tolist()]


def sheet_bound_kept_out_of_forty_walls():
    """[a ball of skin under a garment of 40 walls 3 mm apart (103 to 220 mm out, each its outer wall: a read passes one)
    and an outer garment 223 mm out but 3 points laid 100.5 mm out, under them all: those 3 the inside gate counts inside
    the walls before and after `kept_out_of_drawn`, their height over the outermost wall after (mm)]."""
    ball = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    skin, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    scales = 1.03 + 0.03 * np.arange(40)
    walls = np.concatenate([skin * scale for scale in scales])
    wall_faces = np.concatenate([faces + number * len(skin) for number in range(len(scales))])
    outer = skin * 2.23
    outer[:3] = skin[:3] * 1.005
    bone, one = np.zeros(len(skin), np.int64), np.array([0])
    under = [(walls, wall_faces, np.zeros(len(walls), np.int64), np.ones(len(wall_faces), bool))]
    gate = {"walls": np.zeros(len(walls), np.int64), "outer": bone, "parents": one, "limbs": one, "skin": bone}
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone), under)
    counted = [drawn_inside.frame_counts({"walls": walls, "outer": points}, {"walls": wall_faces, "outer": faces}, skin,
                                         faces, np.zeros(len(faces), bool), ["walls", "outer"], gate,
                                         {"walls": under[0][3], "outer": np.ones(len(faces), bool)})[0]["outer"]["under walls"]
               for points in (outer, kept)]
    return [counted, np.round((np.linalg.norm(kept[:3], axis=1) - 0.1 * scales[-1]) * 1000, 2).tolist()]


def sheet_bound_kept_out_solved_once():
    """[a flat skin (a 10 cm square, 2 mm grid) under a garment of 5 flat walls 3 mm apart (3 to 15 mm over it, a 4 cm
    square) and an outer garment laid flat 0.5 mm over the skin, under them all where they are, kept out by
    `kept_out_of_drawn`: the points the inside gate counts in the walls after, and the outer's edges' most stretch over
    their rest]."""
    across = np.arange(51) * 0.002 - 0.05
    grid = np.stack(np.meshgrid(across, across, indexing="ij"), axis=-1).reshape(-1, 2)
    index = np.arange(51 * 51).reshape(51, 51)
    corner = index[:-1, :-1].ravel()
    faces = np.concatenate([np.column_stack([corner, corner + 51, corner + 1]),
                            np.column_stack([corner + 1, corner + 51, corner + 52])])
    skin = np.column_stack([grid, np.zeros(len(grid))])
    covered = np.flatnonzero((np.abs(grid[faces]).max(axis=(1, 2)) <= 0.02))
    walls = np.concatenate([skin + [0.0, 0.0, 0.003 * (number + 1)] for number in range(5)])
    wall_faces = np.concatenate([faces[covered] + number * len(skin) for number in range(5)])
    outer = skin + [0.0, 0.0, 0.0005]
    bone, one = np.zeros(len(skin), np.int64), np.array([0])
    under = [(walls, wall_faces, np.zeros(len(walls), np.int64), np.ones(len(wall_faces), bool))]
    gate = {"walls": np.zeros(len(walls), np.int64), "outer": bone, "parents": one, "limbs": one, "skin": bone}
    kept = sheet_bound.kept_out_of_drawn(outer, skin, faces, (bone, one, one, bone), under)
    counted = drawn_inside.frame_counts({"walls": walls, "outer": kept}, {"walls": wall_faces, "outer": faces}, skin,
                                        faces, np.zeros(len(faces), bool), ["walls", "outer"], gate,
                                        {"walls": under[0][3], "outer": np.ones(len(faces), bool)})[0]["outer"]["under walls"]
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    stretch = (np.linalg.norm(kept[edges[:, 0]] - kept[edges[:, 1]], axis=1)
               / np.linalg.norm(outer[edges[:, 0]] - outer[edges[:, 1]], axis=1))
    return [counted, round(float(stretch.max()), 2)]


def sheet_bound_wholly_hidden():
    """[two skin triangles on one edge, the first hidden (inside a shoe), the second drawn: places inside the first, on
    the shared edge (named by the first), on the first's own corner, inside the second, each on hidden skin alone]."""
    faces = np.array([[0, 1, 2], [1, 3, 2]])
    hidden = np.array([True, False])
    shares = np.array([[0.4, 0.3, 0.3], [0.0, 0.5, 0.5], [1.0, 0.0, 0.0], [0.3, 0.3, 0.4]])
    return sheet_bound.wholly_hidden(np.array([0, 0, 0, 1]), shares, faces, hidden).tolist()


def sheet_bound_fronts_run_up():
    """[how many of an open tube's loops run up the body: its two level end rings, then a slit's loop 20 cm tall, then
    the end rings tilted 6 mm across the tube's 30 cm (a hem cut level on a shoe)]."""
    model, faces = tube(0.15, 1.0, 1.5, count=96, rows=40)
    rings = sheet_bound.open_edges(model, faces)
    slit = np.flatnonzero((np.abs(model[:, 0] - 0.15) < 1e-6) & (model[:, 1] > 1.1) & (model[:, 1] < 1.3))
    tilted = model + np.outer(model[:, 0] * 0.02, [0.0, 1.0, 0.0])
    return [len(sheet_bound.running_up(model, rings)), len(sheet_bound.running_up(model, [slit])),
            len(sheet_bound.running_up(tilted, rings))]


def sheet_bound_scarf_unfinished():
    """[an open tube's (two end loops) edges finished as an open front's: given no rules, a skirt's, a scarf's]."""
    model, faces = tube(0.15, 1.0, 1.5, count=96, rows=40)
    return [len(sheet_bound.finished_edges(model, faces, rules)) for rules in ((), ("skirt",), ("scarf",))]


def sheet_bound_kept_off_under():
    """[the heights (mm) over a flat sheet of a garment worn under (its room 4 mm) of points 1 mm over it, 2 mm under
    it, 2 cm over it, 1 mm over it 3 mm past its rim and 1 mm over its rim's triangle, after `kept_off_under`; a puffer's draw words as the route writes
    them read into its words and the garments under it, and those as the draw keeps off them (their rooms, mm); a
    model point 1 mm under that sheet and two finish points past it, 1 mm and 2 cm over it: their heights after
    `finish_kept` (mm, the model's own left as drawn); a 3 mm bump on the tee's run sheet as `unders_of` keeps off it
    (mm, band-stopped as the tee's own draw)]."""
    sheet, faces = flat_grid(21, 0.005)
    words, pairs = sheet_bound.worn_under_of(["draw", "run.npz", "puffer", "p.glb", "body.npz", "out", "nylon",
                                              "m.npz", "q.json", "under=tee:jersey", "under=jeans:denim"])
    run = {f"{low}{key}": value for low in ("tee", "jeans")
           for key, value in (("/rest", sheet), ("", sheet[None]), ("/faces", faces))}
    rooms = [round(room * 1000, 2) for *_, room in sheet_bound.unders_of(run, pairs)]
    bumped = sheet.copy()
    bumped[len(sheet) // 2, 2] = 0.003  # a 3 mm bump finer than the sheet band: the tee's draw takes it off
    banded = sheet_bound.unders_of({"tee/rest": sheet, "tee": bumped[None], "tee/faces": faces}, [("tee", "jersey")])
    bump = round(float(banded[0][1][0][len(sheet) // 2, 2]) * 1000, 1)
    points = np.array([[0.03, 0.03, 0.001], [0.07, 0.03, -0.002], [0.05, 0.07, 0.02], [-0.003, 0.095, 0.001],
                       [0.002, 0.005, 0.001]])
    kept = sheet_bound.kept_off_under(points, sheet, faces, 0.004)
    box = trimesh.creation.box(extents=[0.1, 0.1, 0.1])
    box.apply_translation([0.05, 0.05, -1.0])
    finish = np.array([[[0.03, 0.03, -0.001], [0.07, 0.03, 0.001], [0.05, 0.07, 0.02]]])
    finished = sheet_bound.finish_kept({"frames": finish}, 1, [np.asarray(box.vertices)], np.asarray(box.faces),
                                       np.zeros(len(box.faces), bool), [(sheet[None], faces, 0.004)])
    return [np.round(kept[:, 2] * 1000, 2).tolist(), len(words), pairs, rooms,
            np.round(finished["frames"][0, :, 2] * 1000, 2).tolist(), bump]


def sheet_bound_skin_last():
    """[a box of skin (its top at 0) under a garment's flat sheet 3 mm over it whose normal faces the skin (a roll-neck's
    collar seen from the scarf over it), its room 4 mm: the height (mm) of a finish point 2 mm over the skin after
    `finish_kept`: kept off the sheet, then out of the skin; a frame with no finish points past the model's left as
    drawn]."""
    sheet, faces = flat_grid(21, 0.005)
    sheet = sheet + np.array([0.0, 0.0, 0.003])
    box = trimesh.creation.box(extents=[0.1, 0.1, 0.1]).subdivide_to_size(0.01)
    box.apply_translation([0.05, 0.05, -0.05])
    kept = sheet_bound.finish_kept({"frames": np.array([[[0.05, 0.05, 0.002]]])}, 0, [np.asarray(box.vertices)],
                                   np.asarray(box.faces), np.zeros(len(box.faces), bool),
                                   [(sheet[None], faces[:, ::-1], 0.004)])
    none = sheet_bound.finish_kept({"frames": np.array([[[0.05, 0.05, 0.002]]])}, 1, [np.asarray(box.vertices)],
                                   np.asarray(box.faces), np.zeros(len(box.faces), bool),
                                   [(sheet[None], faces[:, ::-1], 0.004)])
    return [round(float(kept["frames"][0, 0, 2]) * 1000, 2), round(float(none["frames"][0, 0, 2]) * 1000, 2)]


def sheet_bound_quilt_risen():
    """[a puffer's tube's rise, mm: on a stitch line at 1.2 m, 4 and 8 cm over it, on its collar (over its base at
    1.45 m), on its hem's edge, on a sleeve, on a shoulder 6 cm off the sleeve; the photo's stitch lines (a dark row
    across both fronts, a crease on one front alone, a line a row apart on the two), as shares of the fronts' height]."""
    names = sheet_bound.REGIONS
    points = np.array([[0.1, 1.2, 0.1], [0.1, 1.24, 0.1], [0.1, 1.28, 0.1], [0.1, 1.5, 0.1], [0.1, 1.24, 0.1],
                       [0.3, 1.24, 0.0], [0.24, 1.24, 0.0]])
    regions = np.array([names.index("torso_front")] * 5 + [names.index("left_sleeve"), names.index("left_shoulder")])
    edge = np.array([np.inf, np.inf, np.inf, np.inf, 0.0, np.inf, np.inf])
    mask = np.zeros((120, 80), bool)
    mask[10:111, 5:35] = mask[10:111, 45:75] = True
    lightness = np.full(mask.shape, 150.0)
    lightness[40, 5:35] = lightness[40, 45:75] = 90.0
    lightness[60, 45:75] = 90.0
    lightness[95, 5:35] = lightness[96, 45:75] = 90.0
    return [[round(float(value) * 1000, 1) for value in sheet_bound.quilt_rise(points, regions, [1.2], 1.45, edge)],
            [round(float(value), 2) for value in sheet_bound.photo_stitches(lightness, mask, panel=(2, 25))]]


def sheet_bound_collar_and_edges():
    """[the open front's half width (cm) on a collar over its base at 1.45 m, at its base, under it, and with no collar
    held, the photo's gap 20 cm at the top and 10 cm from a fifth down; the toy jacket cut open: its open edges, the
    front's rim's most way off the cut's line, mm; a front edge's finish over a rim 4 mm either side of its line: the
    turned edge's thickness and width, mm, the zip tape's way across from the line, mm, its closed pieces; a neck's
    middle front to back at 1.5 m (cm) with a chin 20 cm forward there, the chin's skin on the head]."""
    shares, gaps = np.array([0.0, 0.2, 1.0]), np.array([0.2, 0.1, 0.1])
    halves = sheet_bound.cut_half(np.array([1.5, 1.45, 1.40, 1.2]), 1.5, 1.0, shares, gaps, collar_base=1.45,
                                  finish=0.0)
    skin = tube(0.12, 0.9, 1.6, count=64, rows=36)[0]
    model, faces = tube(0.15, 1.0, 1.5, count=96, rows=40)
    keep = sheet_bound.opened_front(model, faces, skin, 0.0, np.array([0.0, 1.0]), np.array([0.09, 0.09]),
                                    finish=0.0)
    snapped = sheet_bound.cut_snapped(model, faces, keep, 0.0, np.full(len(model), 0.045))
    loops = sheet_bound.open_edges(snapped, faces[keep])
    rim = np.concatenate(loops)
    rim = rim[(snapped[rim, 2] > 0.05) & (snapped[rim, 1] > 1.05) & (snapped[rim, 1] < 1.45)]
    line = np.c_[np.zeros(50), np.linspace(1.0, 1.5, 50), np.full(50, 0.15)]
    cloth = np.c_[np.full(200, 0.03), np.linspace(1.0, 1.5, 200), np.full(200, 0.15)]
    ragged = line + np.c_[np.zeros(50), np.zeros(50), np.where(np.arange(50) % 2, 0.004, -0.004)]
    points, finish_faces, kinds = sheet_bound.edge_finish(line, cloth, np.tile([0.0, 0.0, 1.0], (50, 1)), 0.007,
                                                           ragged)[:3]
    turned, tape = points[kinds == 1], points[kinds == 2]
    chin = np.c_[np.linspace(-0.03, 0.03, 7), np.full(7, 1.5), np.full(7, 0.2)]
    neck = np.concatenate([skin, chin])
    weights = np.zeros((len(neck), 3))
    weights[:len(skin), 0] = weights[len(skin):, 1] = 1.0
    levels, middles = sheet_bound.body_middle(sheet_bound.headless(neck, weights, ["Neck2", "Head", "HeadEnd"]), 1.4,
                                              1.6, 0.0)
    return [[round(float(value) * 100, 2) for value in np.r_[halves, sheet_bound.cut_half(np.array([1.5]), 1.5, 1.0,
                                                                                            shares, gaps, finish=0.0)]],
            len(loops), round(float(np.abs(np.abs(snapped[rim, 0]) - 0.045).max()) * 1000, 2),
            [round(float(np.ptp(turned[:, 2])) * 1000, 1), round(float(np.ptp(turned[:, 0])) * 1000, 1)],
            [round(float(tape[:, 0].min()) * 1000, 1), round(float(tape[:, 0].max()) * 1000, 1)],
            len(trimesh.graph.split(trimesh.Trimesh(points, finish_faces, process=False), only_watertight=True)),
            round(float(np.interp(1.5, levels, middles)) * 100, 2)]


def sheet_bound_zip_pulled():
    """[a front edge's finish with its pull (its line up 1.0 to 1.5 m at x 0, the cloth toward +x, the front facing
    +z): the pull's points, its plate's lowest and highest points under and over the line's foot, mm, its middle across
    and the tape's, mm, its back's way off the tape's face, mm; the library zip's teeth along one strip's repeat 7 mm
    out, and its pull's cover at its patch's corner, its slider and its tab]."""
    line = np.c_[np.zeros(50), np.linspace(1.0, 1.5, 50), np.full(50, 0.15)]
    cloth = np.c_[np.full(200, 0.03), np.linspace(1.0, 1.5, 200), np.full(200, 0.15)]
    ragged = line + np.c_[np.zeros(50), np.zeros(50), np.where(np.arange(50) % 2, 0.004, -0.004)]
    points, _, kinds, ways, shares = sheet_bound.edge_finish(line, cloth, np.tile([0.0, 0.0, 1.0], (50, 1)), 0.007,
                                                             ragged, pull=True)
    plate, tape = points[kinds == 3], points[kinds == 2]
    teeth = fabrics.MARKS["zip_moulded_grey"][1]()
    row = teeth.cover[np.argmin(np.abs(teeth.v_mm[:, 0] - 7.0))] > 0.5
    pull = fabrics.MARKS["zip_pull_grey"][1]()

    def cover(u_mm, v_mm):
        return round(float(pull.cover[np.argmin(np.abs(pull.v_mm[:, 0] - v_mm)),
                                      np.argmin(np.abs(pull.u_mm[0] - u_mm))]), 2)
    return [int((kinds == 3).sum()), [round(float(plate[:, 1].min() - 1.0) * 1000, 1),
                                      round(float(plate[:, 1].max() - 1.0) * 1000, 1)],
            [round(float(plate[:, 0].mean()) * 1000, 1), round(float(tape[:, 0].mean()) * 1000, 1)],
            round(float(plate[:, 2].min() - tape[:, 2].max()) * 1000, 1),
            int(np.sum(row & ~np.roll(row, 1))), [cover(0.5, 0.5), cover(8.0, 40.0), cover(8.0, 15.0)]]


def sheet_bound_diffuse_toned():
    """[of a glossy sage's 900 cloth pixels, 300 white highlights and 200 bright greyed ones, the cloth's kept and the
    highlights' kept by `diffuse`; a sage at chroma 8.6 carried through a render that drew chroma 8.2 as 5.2 and added 6 L:
    its median L and chroma]."""
    from skimage.color import lab2rgb
    rng = np.random.default_rng(0)
    sage = np.c_[rng.uniform(35.0, 65.0, 900), np.tile([-5.0, 7.0], (900, 1))]
    glints = np.r_[np.tile([95.0, 0.5, 0.5], (300, 1)), np.tile([66.0, -1.0, 1.0], (200, 1))]
    pixels = np.clip(lab2rgb(np.r_[sage, glints][None])[0], 0.0, 1.0)
    moved = sheet_bound.through_render(pixels[:900], np.array([53.0, 8.2, 2.2]), np.array([59.0, 5.2, 2.2]))
    read = sheet_bound.lab_medians(moved)
    kept = sheet_bound.diffuse(pixels)
    cloth = np.isin(kept.view([("", kept.dtype)] * 3), pixels[:900].view([("", pixels.dtype)] * 3)).ravel()
    return [int(cloth.sum()), int((~cloth).sum()), round(float(read[0])), round(float(read[1]), 1)]
def body_menton():
    """The chin's underside is the lowest midline point just behind the chin's most forward one: not the throat
    further back and lower, not a point off the midline, not the lips over the chin, not the chest far under it."""
    profile = np.array([[0.0, -0.03, 0.12], [0.0, -0.10, 0.10], [0.0, -0.112, 0.092], [0.0, -0.125, 0.07],
                        [0.0, -0.16, 0.04], [0.03, -0.2, 0.1], [0.0, -0.25, 0.1]])
    return round(body.menton(profile, np.zeros(3), np.eye(3)), 3)


def body_neck_kept():
    """The menton of a face whose lips stand over its chin and whose nose stands further out."""
    face = np.array([[0.0, -0.05, 0.13], [0.0, -0.06, 0.11], [0.0, -0.075, 0.105], [0.0, -0.09, 0.096],
                     [0.0, -0.105, 0.094], [0.0, -0.11, 0.09], [0.0, -0.115, 0.06], [0.0, -0.13, 0.05],
                     [0.0, -0.16, 0.045]])
    return round(body.menton(face, np.zeros(3), np.eye(3)), 3)


def body_girdle_held():
    """[a shoulder-top point 8 cm over the left arm's joint, half the arm's and half the clavicle's: its arm, spine
    and clavicle weights after `body.girdle_held`; the arm's weight of a point 15 cm down the arm, all the arm's]."""
    names = ["Chest", "LeftShoulder", "LeftArm", "LeftForeArm", "RightShoulder", "RightArm", "RightForeArm"]
    bind = np.tile(np.eye(4), (len(names), 1, 1))
    for side, sign in (("Left", 1.0), ("Right", -1.0)):
        bind[names.index(side + "Shoulder"), :3, 3] = [0.02 * sign, 1.43, 0.0]
        bind[names.index(side + "Arm"), :3, 3] = [0.16 * sign, 1.40, 0.0]
        bind[names.index(side + "ForeArm"), :3, 3] = [0.31 * sign, 1.15, 0.0]
    joint, elbow = bind[2, :3, 3], bind[3, :3, 3]
    points = np.array([joint + [0.0, 0.08, 0.0], joint + 0.15 * (elbow - joint) / np.linalg.norm(elbow - joint)])
    weights = np.zeros((2, len(names)))
    weights[0, [1, 2]] = 0.5
    weights[1, 2] = 1.0
    held = body.girdle_held(points, weights, bind, names)
    return [round(float(held[0, 2]), 3), round(float(held[0, 0]), 3), round(float(held[0, 1]), 3),
            round(float(held[1, 2]), 3)]


def body_rests_laid():
    """[the most a joint stands off its bind (mm) when the clips' rest is played at the bind's own turns, after
    `body.rests_laid`; the root's translation kept]: a toy Root, Hips and Arm whose bind holds the hips turned 30 degrees and the
    arm a quarter round, the root's rest turned a quarter round too (the dressed body's)."""
    from scipy.spatial.transform import Rotation
    parents = np.array([-1, 0, 1])
    quarter = Rotation.from_euler("y", 90, degrees=True)
    document = {"skins": [{"joints": [0, 1, 2]}],
                "nodes": [{"rotation": quarter.as_quat().tolist(), "translation": [0.0, 0.0, 0.0]},
                          {"translation": [0.0, 1.0, 0.0]}, {"translation": [0.0, 0.3, 0.0]}]}
    bind = np.tile(np.eye(4), (3, 1, 1))
    bind[1, :3, :3] = Rotation.from_euler("y", 30, degrees=True).as_matrix()
    bind[1, :3, 3] = [0.1, 0.9, 0.05]
    bind[2, :3, :3] = Rotation.from_euler("z", 90, degrees=True).as_matrix()
    bind[2, :3, 3] = [0.35, 1.3, 0.05]
    body.rests_laid(document, ["Root", "Hips", "Arm"], parents, bind)
    world = [bind[0]]
    for number in (1, 2):
        local = np.eye(4)
        local[:3, :3] = bind[parents[number], :3, :3].T @ bind[number, :3, :3]
        local[:3, 3] = document["nodes"][number]["translation"]
        world.append(world[parents[number]] @ local)
    return [round(float(np.abs(np.array(world)[:, :3, 3] - bind[:, :3, 3]).max()) * 1000, 3),
            document["nodes"][0]["translation"]]


def body_own_bind():
    """[the most a bind's bone turn is off a rotation, each turn's determinant, the most a turn moved off its posed
    frame's, the joints' places kept]: `body.own_bind` on a toy own.npz in another joint order whose posed Hand frame
    is turned 30 degrees and scaled 1% along one axis (SOMA-X's posed frames are not pure turns)."""
    from scipy.spatial.transform import Rotation
    turn = Rotation.from_euler("z", 30, degrees=True).as_matrix()
    world = np.tile(np.eye(4), (2, 1, 1))
    world[0, :3, :3] = turn @ np.diag([1.0, 0.99, 1.0])
    world[0, :3, 3] = [0.5, 1.0, 0.1]
    world[1, :3, 3] = [0.0, 0.9, 0.0]
    bind = body.own_bind({"names": np.array(["Hand", "Hips"]), "world": world}, ["Hips", "Hand"])
    rotations = bind[:, :3, :3]
    off = np.abs(rotations @ rotations.transpose(0, 2, 1) - np.eye(3)).max()
    return [bool(off < 1e-12), np.round(np.linalg.det(rotations), 9).tolist(),
            bool(np.abs(rotations[1] - turn).max() < 0.01), bind[:, :3, 3].tolist()]


def own_body_stood():
    """[whether the head top leans over the feet's middle under half a degree front to back and across, the soles' height, the hips'
    place across and front to back, the Hips joint carried with the points]: `own_body.stood` on a toy person (a
    column with feet in front and arms out), pitched 10 degrees toward the camera and turned 20 round its height, as
    SAM 3D Body reads it in a camera looking down."""
    from scipy.spatial.transform import Rotation
    rng = np.random.default_rng(5)
    column = np.c_[rng.uniform(-0.15, 0.15, 3000), rng.uniform(0.0, 1.7, 3000), rng.uniform(-0.1, 0.1, 3000)]
    feet = np.c_[rng.uniform(-0.15, 0.15, 400), rng.uniform(0.0, 0.06, 400), rng.uniform(-0.1, 0.18, 400)]
    arms = np.c_[rng.uniform(-0.8, 0.8, 600), rng.uniform(1.35, 1.45, 600), rng.uniform(-0.05, 0.05, 600)]
    points = np.r_[column, feet, arms]
    world = np.tile(np.eye(4), (2, 1, 1))
    world[1, :3, 3] = [0.0, 0.95, 0.0]
    turn = (Rotation.from_euler("y", 20, degrees=True) * Rotation.from_euler("x", 10, degrees=True)).as_matrix()
    move = np.eye(4)
    move[:3, :3] = turn
    move[:3, 3] = [0.3, 0.5, 2.0]
    stood_world, stood_points = own_body.stood(move @ world, points @ turn.T + move[:3, 3], ["Root", "Hips"])
    low, high = stood_points[:, 1].min(), stood_points[:, 1].max()
    head = stood_points[stood_points[:, 1] > high - 0.06 * (high - low)].mean(0)
    base = stood_points[stood_points[:, 1] < low + 0.08 * (high - low)].mean(0)
    lean = lambda axis: abs(float(np.degrees(np.arctan2(head[axis] - base[axis], head[1] - base[1])))) < 0.5
    hips = stood_world[1, :3, 3]
    carried = np.allclose(np.linalg.inv(stood_world[0]) @ stood_world[1], np.linalg.inv(world[0]) @ world[1])
    return [lean(2), lean(0), round(float(low), 6), round(float(hips[0]), 6), round(float(hips[2]), 6), carried]


def body_strides_scaled():
    """[the Hips' translation keys scaled by 0.9; another node's rotation keys kept; one accessor shared by two clips
    scaled once]: `body.strides_scaled` on a toy two-clip document."""
    hips_keys = np.array([[0.0, 1.0, 0.0], [0.1, 1.02, 0.5]])
    turns = np.array([[0.0, 0.0, 0.0, 1.0]])
    blob = hips_keys.astype("<f4").tobytes() + turns.astype("<f4").tobytes()
    channels = [{"sampler": 0, "target": {"node": 0, "path": "translation"}},
                {"sampler": 1, "target": {"node": 1, "path": "rotation"}}]
    document = {"skins": [{"joints": [0, 1]}], "nodes": [{"name": "Hips"}, {"name": "Spine"}],
                "bufferViews": [{"byteOffset": 0}, {"byteOffset": 24}],
                "accessors": [{"bufferView": 0, "componentType": 5126, "type": "VEC3", "count": 2},
                              {"bufferView": 1, "componentType": 5126, "type": "VEC4", "count": 1}],
                "animations": [{"name": name, "samplers": [{"output": 0}, {"output": 1}], "channels": channels}
                               for name in ("standing", "walking")]}
    scaled = body.strides_scaled(document, blob, ["Hips", "Spine"], 0.9)
    read = lambda index: body.still_rig.skel_usd.accessor(document, scaled, index)
    return [np.round(read(0).astype(float), 4).tolist(), bool(np.allclose(read(1), turns))]


def swing_chain(count=8, link=0.02):
    """One guide chain hanging out sideways and curling down: K points `link` apart."""
    angles = np.linspace(0.0, 1.2, count)
    steps = np.stack([np.cos(angles), np.zeros(count), -np.sin(angles)], axis=1) * link
    return np.cumsum(steps, axis=0)[None] - steps[:1][None]


def swing_hangs_still():
    """The sag-free rest holds a chain still under gravity; its bending is -dE/dx of its energy."""
    chain = swing_chain()
    mass, coefficient = np.array([2e-6]), np.array([1e-6])
    gravity = np.array([0.0, 0.0, -9.81])
    rest = swing.sag_free_rest(chain, coefficient, mass, gravity)
    left = swing.bending_forces(chain, rest, coefficient)[0, swing.CLAMPED:] + mass[0] * gravity
    still = float(np.abs(left).max()) < 1e-12
    pushed = chain + np.random.default_rng(3).normal(0.0, 1e-3, chain.shape)
    energy = lambda points: float(coefficient[0] * np.sum((swing.second_differences(points) - rest) ** 2))
    probe = np.zeros_like(pushed)
    probe[0, 4, 2] = 1e-7
    slope = (energy(pushed + probe) - energy(pushed - probe)) / 2e-7
    gradient = bool(abs(-slope - swing.bending_forces(pushed, rest, coefficient)[0, 4, 2]) < 1e-4 * max(abs(slope), 1e-9))
    return still, gradient


def swing_walked(bob_m, steps=48):
    """A 20 cm guide (swing_chain's curl, 16 points, a 1500-guide head's lock) swung in numpy over a second still and
    a second of a head bobbing `bob_m` up and down at 1.8 Hz and swaying half that sideways at 0.9 Hz, at 24 fps:
    (its links' most stretch, its tip's swing off the head-carried groom over the moving second, in m)."""
    rest = swing_chain(16, 0.0125)
    fps, frames = 24.0, 48
    times = np.arange(frames) / fps
    moving = np.clip(times - 1.0, 0.0, None)
    matrices = np.repeat(np.eye(4)[None], frames, axis=0)
    matrices[:, 2, 3] = bob_m * np.sin(2.0 * np.pi * 1.8 * moving)
    matrices[:, 1, 3] = 0.5 * bob_m * np.sin(2.0 * np.pi * 0.9 * moving)
    _, stiffness, per_metre, diameter = swing.lock_of(1500)
    links = np.array([0.0125])
    mass, coefficient = per_metre * links, swing.bending_coefficient(stiffness, links)
    drag = 0.5 * swing.AIR_DENSITY * swing.DRAG_COEFFICIENT * diameter * links
    substeps = swing.substeps_for(1.0 / fps, swing.top_frequency(coefficient, mass))
    points = swing.swung(rest, matrices, fps, coefficient, mass, drag, substeps)
    lengths = np.linalg.norm(np.diff(points, axis=2), axis=3)
    stretch = float(np.abs(lengths / lengths[0] - 1.0).max())
    tips = points[steps // 2:, 0, -1] - (rest[0, -1] + matrices[steps // 2:, :3, 3])
    return stretch, float(np.linalg.norm(tips, axis=1).max())


def swing_walks_sanely():
    """A hanging guide keeps its length within 1% and its groom when the head is still; a head bobbing 2.5 cm swings
    its tip a few cm, never decimetres."""
    still_stretch, still_swing = swing_walked(0.0)
    stretch, swing_m = swing_walked(0.025)
    return still_stretch < 0.01, still_swing < 0.002, stretch < 0.01, 0.003 < swing_m < 0.08


def swing_followed():
    """A strand follows the guides by its root and way out, never across a parting, and each point takes its guide's
    move at its own arc length (past the guide's tip, the tip's)."""
    guides = np.array([[[0.0, 0.0, 0.0], [0.0, 0.0, -0.1], [0.0, 0.0, -0.2]],
                       [[0.002, 0.0, 0.0], [0.1, 0.0, 0.0], [0.2, 0.0, 0.0]]])
    strand = np.array([[[0.0015, 0.0, 0.0], [0.0015, 0.0, -0.05], [0.0015, 0.0, -0.1], [0.0015, 0.0, -0.3]]])
    indices, weights = swing.weights_of(strand, guides, count=1)
    moves = np.zeros_like(guides)
    moves[0] = [[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.03, 0.0, 0.0]]
    moved = swing.offsets_on(strand, moves, np.array([0.2, 0.2]), indices, weights)[0, :, 0]
    return int(indices[0, 0]), np.round(moved, 4).tolist()


def swing_locks_held():
    """A lock's guides move together and its strands with them (#223 hair, 2026-12-16): five guides hanging 5 mm apart
    in one lock, one whipping its tip 5 cm alone, and a sixth across the parting whipping too; two strands of the lock
    rooted 8 mm apart. [the whipping guide's tip move as locked (m), the lone guide's (m), the two strands' tips'
    moves apart (m), a whipping strand's lock jump and a still one's (m), LOCK_M as hair.py's lock reach]."""
    down = np.stack([np.zeros(8), np.zeros(8), -np.linspace(0.0, 0.2, 8)], axis=1)
    guides = np.stack([down + [0.005 * step, 0.0, 0.0] for step in range(5)] + [down * [1, 1, -1] + [0.3, 0.0, 0.0]])
    lengths = np.full(len(guides), 0.2)
    offsets = np.zeros_like(guides)
    offsets[1, :, 0] = np.linspace(0.0, 1.0, 8) ** 2 * 0.05
    offsets[5, :, 0] = offsets[1, :, 0]
    moves = swing.locked(guides, offsets, lengths, {})
    strands = np.stack([down + [0.006, 0.0, 0.0], down + [0.014, 0.0, 0.0]])
    tips = swing.offsets_on(strands, moves, lengths, *swing.weights_of(strands, guides))[:, -1]
    steps = np.zeros((2, 5, 3))
    steps[1, :, 0] = 0.001
    steps[1, 1, 0] = 0.03
    jumps = swing.lock_jumps(steps, guides[:5, 0])[0]
    return (round(float(moves[1, -1, 0]), 4), round(float(moves[5, -1, 0]), 4),
            round(float(np.linalg.norm(tips[0] - tips[1])), 4), np.round(jumps[[1, 4]], 4).tolist(),
            swing.LOCK_M == hair.LOCK_REACH_M)


def swing_faces_kept():
    """A garment's faces are wound one way, its rims found, a guide picked per cell as the longest there."""
    triangles = np.array([[0, 1, 2], [1, 2, 3], [2, 3, 4]])  # the second wound against the first
    wound = swing.oriented(triangles)
    edges = [{(int(face[step]), int(face[(step + 1) % 3])) for step in range(3)} for face in wound]
    one_way = not (edges[0] & edges[1]) and not (edges[1] & edges[2])
    rims = swing.rim_edges(triangles).tolist()
    strands = np.zeros((3, 2, 3))
    strands[:, 1, 2] = [-0.1, -0.3, -0.2]
    strands[2, :, 0] += 0.05
    return one_way, rims, swing.guides_of(strands, 0.01).tolist()


def strands_combed_back():
    """Without a fringe the front hairline over the face is combed up and back to its parting's sweep; a root at the
    side, one hanging and one behind the face keep their comb."""
    frame = {"eyes_middle": np.array([0.0, 0.0, 0.08]), "centre": np.array([0.0, 0.0, 0.0])}
    places = np.array([[0.01, 0.1, 0.06], [0.09, 0.1, 0.06], [0.01, 0.1, 0.06], [0.01, 0.1, 0.0]])
    normals = np.tile([0.0, 1.0, 0.0], (4, 1))
    combed = np.tile([0.0, 0.0, 1.0], (4, 1))
    hanging = np.array([False, False, True, False])
    out = strands.combed_back(places, normals, np.ones(4), frame, hanging, combed)
    return np.round(out, 3).tolist()


def swing_kept_off():
    """A point coming within a surface's clearance is set the clearance in front of it; one that lay within it at the
    start (hair lying on the scalp), one far behind its plane (across a fold), one clear of it and one that came up
    from behind it (a collar rising behind a lock) are never moved."""
    grid = np.stack(np.meshgrid(np.linspace(-0.05, 0.05, 11), np.linspace(-0.05, 0.05, 11)), axis=-1).reshape(-1, 2)
    places = np.repeat(np.concatenate([grid, np.zeros((len(grid), 1))], axis=1)[None], 2, axis=0)
    normals = np.tile([0.0, 0.0, 1.0], places.shape[:2] + (1,))
    kept = swing.kept_off([(places, normals, 0.01)])
    first = np.array([[0.0, 0.0, 0.02], [0.01, 0.0, 0.005], [0.02, 0.0, 0.02], [0.0, 0.01, 0.03], [0.0, 0.0, 0.2]])
    kept(first, 0, 1.0)
    later = np.array([[0.0, 0.0, 0.004], [0.01, 0.0, 0.004], [0.02, 0.0, -0.02], [0.0, 0.01, 0.03], [0.0, 0.02, -0.003]])
    return np.round(kept(later, 1, 0.5)[:, 2], 4).tolist()


def swing_unhooked():
    """A lock hanging 6 cm and folding back up 3 cm (a hairpin, its end curled into the volume) is simulated up to its
    fold, at its own root and way; a gently curled lock (`swing_chain`'s 70 degrees) is kept whole: (the hairpin's kept
    length in cm, its most turn after the cut over 120 degrees, the curl's kept length in cm)."""
    down = np.stack([np.zeros(13), np.zeros(13), -np.linspace(0.0, 0.06, 13)], axis=1)
    up = np.stack([np.full(6, 0.002), np.zeros(6), np.linspace(-0.055, -0.03, 6)], axis=1)
    hairpin = np.concatenate([down, up])[None]
    kept, lengths = swing.unhooked(hairpin, 8)
    ways = np.diff(kept, axis=1)
    ways = ways / np.linalg.norm(ways, axis=2, keepdims=True)
    turned = np.degrees(np.arccos(np.clip(np.sum(ways[:, 1:] * ways[:, :-1], axis=2), -1.0, 1.0))).max()
    _, curl = swing.unhooked(swing_chain(16, 0.01), 8)
    return round(float(lengths[0]) * 100, 1), bool(turned > swing.HOOK_DEG), round(float(curl[0]) * 100, 1)


def swing_pushed_not_thrown():
    """A push off a surface moves a hanging guide's points but never gives them its length as speed: a still head's
    curling lock held up off a shelf 5 cm under its root lies on it (taken as speed, the pushes threw it 15 cm above
    its root and 33 cm off its rest; a puffer's collar threw locks 38 cm, #223 head8)."""
    rest = swing_chain(16, 0.0125)
    matrices = np.repeat(np.eye(4)[None], 30, axis=0)
    _, stiffness, per_metre, diameter = swing.lock_of(1500)
    links = np.array([0.0125])
    mass, coefficient = per_metre * links, swing.bending_coefficient(stiffness, links)
    drag = 0.5 * swing.AIR_DENSITY * swing.DRAG_COEFFICIENT * diameter * links
    shelf = lambda points, frame, share: np.concatenate([points[..., :2], np.maximum(points[..., 2:], -0.05)], axis=-1)
    points = swing.swung(rest, matrices, 30.0, coefficient, mass, drag, 26, kept=shelf)
    return float(np.linalg.norm(points - rest[None], axis=3).max()) < 0.1, float(points[..., 2].max()) < 0.001


def swing_groom_framed():
    """The groom's space follows the Head's move from its bind, through head_to_rig, shrunk by hair_scale, in Blender's
    axes: a head raised 10 cm (glTF y) lifts the groom 10 cm in Blender's z, its size halved for a hair_scale of 2."""
    joints = np.repeat(np.eye(4)[None], 2, axis=0)
    worlds = np.repeat(joints[None], 1, axis=0).copy()
    worlds[0, 1, 1, 3] = 0.1
    matrix = swing.groom_frames(worlds, joints, 1, np.eye(4), 2.0)[0]
    return np.round(matrix, 3).tolist()


def swing_held_standing():
    """A lock standing straight up off the scalp is held as hard as the same lock laid out sideways (its weight's rise
    over each joint counted as the sideways one's moment), a lock hanging straight down keeps its own stiffness and
    swings free: (the standing lock's first joint's stiffness over the sideways one's, the hanging one's all its own)."""
    _, stiffness, per_metre, _ = swing.lock_of(1500)
    along = np.linspace(0.0, 0.14, 8)[None, :, None]
    masses = np.full((1, 7), per_metre * 0.02)
    own = np.array([stiffness / 0.02])
    up, sideways, down = (swing.held_bending(along * way, masses, own)
                          for way in ([0.0, 0.0, 1.0], [1.0, 0.0, 0.0], [0.0, 0.0, -1.0]))
    return round(float(up[0, 0] / sideways[0, 0]), 3), bool(np.allclose(down, own[0]))


def swing_laid_on():
    """A lock groomed down through a sheet (a flat cloth under its root, 10 mm clearance) is laid on it from the start:
    no free node under the clearance, every link its own length, its root kept; a lock clear of the sheet is untouched;
    a lock falling straight into it keeps every link's length (a step with no way along the sheet is left as groomed,
    never folded to nothing): (the first's lowest free node over the sheet in mm, every lock's links kept, its root
    kept, the clear lock moved)."""
    grid = np.stack(np.meshgrid(np.linspace(-0.2, 0.2, 41), np.linspace(-0.2, 0.2, 41)), axis=-1).reshape(-1, 2)
    places = np.concatenate([grid, np.zeros((len(grid), 1))], axis=1)
    normals = np.tile([0.0, 0.0, 1.0], (len(places), 1))
    along = np.linspace(0.0, 0.15, 16)[:, None]
    through = np.concatenate([0.5 * along, np.zeros_like(along), 0.05 - along], axis=1)
    clear = through + [0.0, 0.0, 0.3]
    straight = np.concatenate([np.zeros_like(along), np.zeros_like(along), 0.05 - along], axis=1)
    groomed = np.stack([through, clear, straight])
    laid, moved = swing.laid_on(groomed, [(places, normals, 0.01)])
    links = np.linalg.norm(np.diff(laid, axis=1), axis=2) - np.linalg.norm(np.diff(groomed, axis=1), axis=2)
    return (round(float(laid[0, swing.CLAMPED:, 2].min()) * 1000, 1), bool(np.abs(links).max() < 1e-9),
            bool(moved[0, :swing.CLAMPED].max() == 0.0), float(moved[1].max()))


def swing_laid_unfolded():
    """A lock groomed down through a sheet (flat, 10 mm clearance) heading +x as it reaches it and -x past it (its
    groom turns 60 degrees) is laid without turning back: (its laid steps' sharpest turn in whole degrees, at most
    swing.HOOK_DEG, every link its own length)."""
    grid = np.stack(np.meshgrid(np.linspace(-0.2, 0.2, 41), np.linspace(-0.2, 0.2, 41)), axis=-1).reshape(-1, 2)
    places = np.concatenate([grid, np.zeros((len(grid), 1))], axis=1)
    normals = np.tile([0.0, 0.0, 1.0], (len(places), 1))
    steps = np.array([[0.01, 0.0, -0.01 * np.sqrt(3.0)]] * 6 + [[-0.01, 0.0, -0.01 * np.sqrt(3.0)]] * 9)
    groomed = (np.array([0.0, 0.0, 0.06]) + np.concatenate([np.zeros((1, 3)), np.cumsum(steps, axis=0)]))[None]
    laid, _ = swing.laid_on(groomed, [(places, normals, 0.01)])
    ways = np.diff(laid[0], axis=0)
    links = np.linalg.norm(ways, axis=1)
    turns = np.degrees(np.arccos(np.clip(np.sum(ways[1:] * ways[:-1], axis=1) / (links[1:] * links[:-1]), -1, 1)))
    kept = np.abs(links - np.linalg.norm(steps, axis=1)).max() < 1e-9
    return bool(turns.max() <= swing.HOOK_DEG + 1e-6), bool(kept)


def swing_contact_room():
    """The rods' contact room from one measured collision: 7 candidate pairs and 8 contacts among a static skin (shape
    0), a kinematic root (shape 1, body 0, in 5 contacts) and three moving segments (the busiest, body 1, in 4): (pairs,
    contacts, the most on one moving body), each three times its measure."""
    shape0 = np.array([2, 2, 0, 1, 1, 0, 1, 4])
    shape1 = np.array([3, 4, 2, 2, 3, 1, 4, 1])
    return swing.contact_room(7, shape0, shape1, np.array([-1, 0, 1, 2, 3]), np.array([False, True, True, True]),
                              room=3.0)


def swing_short_carried():
    """A guide carried by the head (a short one riding it whole) is the groom moved by each frame's head: raised 10 cm
    and turned a quarter about z, its tip goes with it: (the tip at the two frames, in cm)."""
    guide = np.array([[[0.0, 0.0, 0.0], [0.05, 0.0, 0.0]]])
    turned = np.eye(4)
    turned[:3, :3] = [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
    turned[2, 3] = 0.1
    return np.round(swing.head_carried(guide, np.stack([np.eye(4), turned]))[:, 0, -1] * 100, 3).tolist()


def sheet_bound_construction_placed():
    """[an elliptic tube's (180 x 130 mm half axes, a's jeans' top) quarter way round, mm (Ramanujan's 245.9); the button's shares at
    the centre front on the waistband's middle; the fly's u share 20 mm toward her left 100 mm under the waistband, and
    20 mm toward her right; the scoop's u share 5 mm in front of each side seam 10 mm under the waistband and 5 mm past
    its opening's start; the belt loops round the
    top edge 10 mm under it; the lift at the button's middle, a loop's middle, the fly's placket 10 mm off the
    centre and its folded edge at the centre and 1.5 mm past it on the other front, mm; the topstitch's way across 5 and 30 mm under the top edge, mm, and on a rise seam 10 mm either side of
    the centre on the fly]."""
    turns = np.linspace(-np.pi, np.pi, 1440, endpoint=False)
    heights = np.arange(0.0, 0.3, 0.0025)
    turn, height = (grid.ravel() for grid in np.meshgrid(turns, heights))
    points = np.stack([0.18 * np.sin(turn), height, 0.13 * np.cos(turn)], axis=1)
    depth = 0.3 - height
    arc, quarter, _ = sheet_bound.front_arcs(points, 0.0)
    marks = sheet_bound.construction_places(points, depth, 0.0)
    band = sheet_bound.WAIST_BAND_M

    def nearest(way, down):
        return int(np.argmin(np.abs(arc - way) + np.abs(depth - down)))
    top = np.abs(depth - 0.01) < 0.002
    order = np.argsort(arc[top])
    on = marks["belt_loop_jeans_gold"][top][order, 0] >= 0.0
    loops = int(np.sum(on & ~np.roll(on, 1)))
    lift = sheet_bound.construction_lift(marks)
    first = np.flatnonzero(on & ~np.roll(on, 1))[0]
    run = first + np.flatnonzero(~on[first:])[0]  # the first loop's points along the top edge end here
    loop_middle = int(np.flatnonzero(top)[order][(first + run) // 2])
    fly = sheet_bound.fly_zone(sheet_bound.front_arcs(points, 0.0), depth)
    across, _ = sheet_bound.waistband_stitched(arc, height, depth, arc, fly)  # a rise seam down the centre front
    return [round(float(quarter[0, 0]) * 1000, 1),
            [round(float(value), 2) for value in marks["button_jeans_brass"][nearest(0.0, band / 2.0)]],
            round(float(marks["fly_jeans_gold"][nearest(0.02, band + 0.1), 0]), 2),
            round(float(marks["fly_jeans_gold"][nearest(-0.02, band + 0.1), 0]), 2),
            [round(float(marks["pocket_front_jeans_gold"][nearest(way, band + 0.01), 0]), 2)
             for way in (*(quarter[0] - [0.005, -0.005]), sheet_bound.SCOOP_FROM_FRONT_M + 0.005)],
            loops,
            [round(float(lift[index]) * 1000, 1) for index in (nearest(0.0, band / 2.0), loop_middle,
                                                                 nearest(0.01, band + 0.1), nearest(0.0005, band + 0.1),
                                                                 nearest(-0.0015, band + 0.1))],
            [round(float(across[nearest(0.0, down)]) * 1000, 1) for down in (0.005, 0.03)]
            + [round(float(across[nearest(way, band + 0.1)]), 1) for way in (0.01, -0.01)]]


def sheet_bound_thread_toned():
    """[the topstitch's, the fly's and the button's colour where their cover is fullest, linear (the thread shaded by
    its round); the way across to its side seam of a ring's point at its side (+x), mm, its front holding three times
    the ring's points]."""
    marks = sheet_bound.thread_marks(("topstitch_jeans_gold", "fly_jeans_gold", "button_jeans_brass"))
    drawn = {name: entry[1]() for name, entry in marks.items()}

    def fullest(mark):
        return [round(float(value), 2) for value in mark.colour[np.unravel_index(np.argmax(mark.cover), mark.cover.shape)]]
    turns = np.linspace(-np.pi, np.pi, 72, endpoint=False)
    ring = np.stack([0.15 * np.sin(turns), np.zeros(72), 0.12 * np.cos(turns)], axis=1)
    front = ring[np.cos(turns) > 0.5] * [1.0, 1.0, 0.99]
    points = np.r_[ring, front, front * [1.0, 1.0, 0.98]]
    across = sheet_bound.seam_places(points, np.full(len(points), sheet_bound.REGIONS.index("pelvis")))
    return [fullest(drawn["topstitch_jeans_gold"]), fullest(drawn["fly_jeans_gold"]),
            fullest(drawn["button_jeans_brass"]), round(float(across[54]) * 1000, 1)]


def jeans_front_marks():
    """An elliptic tube (180 x 130 mm half axes, a's jeans' top, 0.3 m tall) and its marks (`construction_places`):
    (nearest(way round, depth) -> point index, marks)."""
    turns = np.linspace(-np.pi, np.pi, 1440, endpoint=False)
    turn, height = (grid.ravel() for grid in np.meshgrid(turns, np.arange(0.0, 0.3, 0.0025)))
    points = np.stack([0.18 * np.sin(turn), height, 0.13 * np.cos(turn)], axis=1)
    depth = 0.3 - height
    arc = sheet_bound.front_arcs(points, 0.0)[0]
    marks = sheet_bound.construction_places(points, depth, 0.0)
    return (lambda way, down: int(np.argmin(np.abs(arc - way) + np.abs(depth - down)))), marks


def sheet_bound_whiskers_laid():
    """[the whiskers' (u, v) shares 50 mm round from the centre front either side 190 mm under the top edge; 20 mm
    round (beside the fly) and 100 mm under the top edge, and on the back: off the patch]."""
    nearest, marks = jeans_front_marks()
    whiskers = marks["whiskers_denim_fade"]
    return [[round(float(value), 2) for value in whiskers[nearest(way, 0.19)]] for way in (0.05, -0.05)] + [
        [float(whiskers[nearest(0.02, 0.19), 0]), float(whiskers[nearest(0.05, 0.1), 0]),
         float(whiskers[nearest(0.4, 0.19), 0])]]


def sheet_bound_wash_laid():
    """Two leg rings (90 mm round, 100 mm either side of the middle) under a pelvis ring, the knees 0.45 m up, and the
    library wash marks: [the front patch's (u, v) at the +x leg's front middle 1 cm under its knee, at its inseam's front,
    at its back's middle (mirrored past the patch and over its top), the back patch's there; the front patch's u on
    the pelvis's centre front and 44 degrees round toward its side seam; the front mark's cover on a thigh's front over and
    under the knee, 1 mm and 8 mm off the side seam on the shin (its edge worn, its line not), the back mark's on the
    seat over the front's there]."""
    turns = np.linspace(-np.pi, np.pi, 72, endpoint=False)
    rings, regions = [], []
    for height in np.arange(0.1, 0.8, 0.02):
        for side, name in ((1.0, "left_leg"), (-1.0, "right_leg")):
            rings.append(np.stack([side * 0.1 + 0.09 * np.sin(turns), np.full(72, height), 0.09 * np.cos(turns)], 1))
            regions += [sheet_bound.REGIONS.index(name)] * 72
    for height in np.arange(0.8, 1.0, 0.02):
        rings.append(np.stack([0.18 * np.sin(turns), np.full(72, height), 0.13 * np.cos(turns)], 1))
        regions += [sheet_bound.REGIONS.index("pelvis")] * 72
    points, regions = np.concatenate(rings), np.array(regions)
    wash = sheet_bound.wash_places(points, regions, 0.0, {1.0: 0.45, -1.0: 0.45})

    def at(x, y, z):
        return int(np.argmin(np.linalg.norm(points - [x, y, z], axis=1)))
    front, back = wash["wash_denim_front"], wash["wash_denim_back"]
    knee, inseam, behind = at(0.1, 0.44, 0.09), at(0.01, 0.44, 0.0), at(0.1, 0.44, -0.09)
    pelvis = front[[at(0.0, 0.9, 0.13), at(0.103, 0.9, 0.1065)], 0]
    marks = {back_side: fabrics.wash_mark(back=back_side) for back_side in (False, True)}

    def cover(back_side, u_mm, v_mm):
        mark = marks[back_side]
        return float(mark.cover[mark.shape[0] - 1 - int(v_mm * mark.px_per_mm), int(u_mm * mark.px_per_mm)])
    width = fabrics.WASH_MM[0]
    return [[round(float(value), 2) for value in front[index]] for index in (knee, inseam, behind)] + [
        [round(float(value), 2) for value in back[behind]], [round(float(value), 2) for value in pelvis],
        cover(False, 0.52 * width, 800.0) > 0.1, cover(False, 0.52 * width, 200.0) < 0.01,
        cover(False, width - 1.0, 200.0) < 0.01 < cover(False, width - 8.0, 200.0),
        cover(True, 0.45 * width, 980.0) > cover(False, 0.45 * width, 980.0)]


def sheet_bound_loops_by_photo():
    """[a front belt loop's u share 60 mm round from the centre front either side 10 mm under the top edge (its
    middle), and 80 mm round (a's model's own loops' place)]."""
    nearest, marks = jeans_front_marks()
    loop = marks["belt_loop_jeans_gold"]
    return [round(float(loop[nearest(way, 0.01), 0]), 2) for way in (0.06, -0.06, 0.08, -0.08)]


def fly_edge_drawn():
    """[the fly mark's cover a quarter mm and a mm off the centre front (the lap's edge's crease), and 3 mm off it (its
    rubbed ridge), 100 mm up; that ridge's colour, linear]."""
    mark = fabrics.fly_mark()
    row = mark.shape[0] - int(round(100.0 * mark.px_per_mm))
    columns = [int(np.argmin(np.abs(mark.u_mm[row] - way))) for way in (0.25, 1.0, 3.0)]
    return [round(float(mark.cover[row, column]), 2) for column in columns] + [
        [round(float(value), 2) for value in mark.colour[row, columns[2]] / mark.cover[row, columns[2]]]]



def sheet_bound_open_draped():
    """[the open front's half width (cm) at 0.5, 0.7 and 0.9 of the front's height down, the photo's gap 14 cm all
    the way]: the cut widened from the waist down by what the fronts drape in."""
    halves = sheet_bound.cut_half(np.array([1.25, 1.15, 1.05]), 1.5, 1.0, np.array([0.0, 1.0]), np.array([0.14, 0.14]),
                                  finish=0.0)
    return [round(float(value) * 100, 2) for value in halves]


def sheet_bound_open_finished():
    """[the open front's half width (cm) with its collar's base at 1.55 m, the photo's gap 10 cm all the way: at 1.5 m
    (under the base by the ease and more), 1.525 and 1.55 m (the finish eased out onto the collar's own cut); a front
    edge finished on a cut at the first over a rim 7 mm across either side of its line (a's drawn turned edge): the zip
    tape's inner edge, cm off the middle]: the finish is drawn past the cut's line, so the cut leaves room for it."""
    halves = sheet_bound.cut_half(np.array([1.5, 1.525, 1.55]), 1.6, 1.0, np.array([0.0, 1.0]), np.array([0.1, 0.1]),
                                  collar_base=1.55)
    half = float(halves[0])
    line = np.c_[np.full(50, half), np.linspace(1.0, 1.5, 50), np.full(50, 0.15)]
    cloth = np.c_[np.full(200, half + 0.03), np.linspace(1.0, 1.5, 200), np.full(200, 0.15)]
    rim = line + np.c_[np.where(np.arange(50) % 2, 0.007, -0.007), np.zeros(50), np.zeros(50)]
    points, _, kinds = sheet_bound.edge_finish(line, cloth, np.tile([0.0, 0.0, 1.0], (50, 1)),
                                               sheet_bound.FABRIC["nylon"]["stack"], rim)[:3]
    return [[round(float(value) * 100, 2) for value in halves], round(float(points[kinds == 2, 0].min()) * 100, 2)]


def sheet_bound_bare_open():
    """[the photo's gap rows read and its gap (px) at the knee, where the garment's lining shows between its fronts (a
    patch a fourteenth of a front's size on the middle column); a bare front's finish (its fabric's turned edge alone)
    with its pull asked: its tape's and pull's points; the open step's words read: the rest, the drape, the finish (m)]:
    a coat hanging open is read and cut as wide as its fronts stand apart, and finished with no zip."""
    mask = np.zeros((100, 60), bool)
    mask[10:81, 5:25] = mask[10:81, 36:56] = True
    mask[60:75, 27:34] = True  # the lining seen through the gap
    shares, gaps = sheet_bound.photo_gap(mask)
    line = np.c_[np.zeros(50), np.linspace(1.0, 1.5, 50), np.full(50, 0.15)]
    cloth = np.c_[np.full(200, 0.03), np.linspace(1.0, 1.5, 200), np.full(200, 0.15)]
    kinds = sheet_bound.edge_finish(line, cloth, np.tile([0.0, 0.0, 1.0], (50, 1)), 0.0055, line, tape=None,
                                    pull=True)[2]
    words, given = sheet_bound.open_words_of(["open", "a.glb", "drape=0.6,0.8,0.0", "bare=melton"])
    return [len(gaps), float(gaps[55]), [int((kinds == 2).sum()), int((kinds == 3).sum())],
            [words, list(given["drape"]), round(given["finish"], 4)]]


def whiskers_faint():
    """[the whiskers mark's mean cover over its patch, its most]: the creases alone, no soft fade under them."""
    mark = fabrics.whiskers_mark()
    return [round(float(mark.cover.mean()), 3), round(float(mark.cover.max()), 2)]


def belt_loop_denim():
    """[the belt loop mark's cover 0.3 mm inside its strip's edge and at its middle, halfway up; its stitch row's
    colour there, linear, over its cover]: the strip shows the cloth under it, its rows the thread."""
    mark = fabrics.belt_loop_mark(colour=(0.5, 0.35, 0.2))
    row = mark.shape[0] // 2
    columns = [int(np.argmin(np.abs(mark.u_mm[row] - way))) for way in (3.3, 9.0, 5.0)]
    return [round(float(mark.cover[row, column]), 2) for column in columns[:2]] + [
        [round(float(value), 2) for value in mark.colour[row, columns[2]] / mark.cover[row, columns[2]]]]

def puffer_down_layered():
    """[the puffer_down row's areal density, membrane young (N/m) and bending (J) against its layers' sums; its layers'
    names; whether every layer names its source; Newton's density from it (`material_of`)]: the puffer's cloth is its
    shell, lining and down together, not its bare shell (#223 puff10: the run's 0.128 kg/m2 shell alone)."""
    from score.stages.people_cloth import material_of
    from tools.characters import garments
    row = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]["puffer_down"]
    layers = row["layers"]
    sums = [round(sum(layer[key] for layer in layers.values()), 9) for key in ("density", "young", "bending")]
    points = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0]])
    return [[row["density"], row["young"], row["bending"]] == sums, sorted(layers),
            all(len(layer["source"]) > 40 for layer in layers.values()),
            material_of(row, points, np.array([[0, 1, 2]]), 0.003)["density"]]


def sheet_bound_photo_scale():
    """[the photo's pixels a metre (`photo_scale`): a person 1216 px tall in her cut-out over a body 1.0 m tall
    standing at the clip's first frame, 1.2 m in the frame before it]: read off her height, never typed."""
    person = np.zeros((1400, 50), bool)
    person[100:1316, 20:30] = True
    standing = np.array([[0.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
    body = {"frames": np.stack([standing * 1.2, standing]), "clip_start": 1}
    return round(sheet_bound.photo_scale(person, body), 1)


def sheet_bound_raised_held():
    """[a raised point bound 4 cm beside its triangle on a flat sheet, 1 mm over it, as the sheet bends down under it
    (z = -8 x^2 past x = 0): how far it stands out of the sheet along its nearest point's normal, drawn free and held
    (`drawn_held`), mm; a point not raised left as drawn]."""
    ticks = np.linspace(-0.05, 0.05, 11)
    sheet, faces = grid_mesh(ticks, ticks, lambda x, y: 0.0 * x)
    normals = sheet_bound.cloth_tether.vertex_normals(sheet, faces)
    if normals[:, 2].mean() < 0:
        faces = faces[:, ::-1]
        normals = sheet_bound.cloth_tether.vertex_normals(sheet, faces)
    centres = sheet[faces].mean(axis=1)
    triangle = int(np.argmin(np.linalg.norm(centres - [-0.01, 0.0, 0.0], axis=1)))
    bary = np.full((2, 1, 3), 1.0 / 3.0)
    triangles = np.full((2, 1), triangle)
    origin, across, along, normal = sheet_bound.frames_at(sheet, faces, normals, triangles, bary)
    points = np.array([[0.03, 0.0, 0.001], [0.03, 0.0, 0.001]])
    offsets = np.stack([np.sum((points[:, None] - origin) * axis, axis=-1) for axis in (across, along, normal)], -1)
    binding = {"triangles": triangles, "bary": bary, "offsets": offsets, "weights": np.ones((2, 1))}
    bent = sheet.copy()
    bent[:, 2] = -8.0 * np.maximum(bent[:, 0], 0.0) ** 2
    bent_normals = sheet_bound.cloth_tether.vertex_normals(bent, faces)
    found = []
    for placed in (sheet_bound.drawn(binding, bent, faces),
                   sheet_bound.drawn_held(binding, bent, faces, np.array([True, False]))):
        nearest = cKDTree(bent).query(placed)[1]
        found.append([round(float(value) * 1000, 1)
                      for value in np.sum((placed - bent[nearest]) * bent_normals[nearest], axis=1)])
    return [found[0][0], found[1][0], found[1][1] == found[0][1]]


def head_tube(radius=0.05, height=0.2, rings=41, around=24):
    """A tube of `rings` rings of `around` points up y, its faces: (points, faces)."""
    turns = np.linspace(0.0, 2.0 * np.pi, around, endpoint=False)
    levels = np.linspace(0.0, height, rings)
    points = np.array([[radius * np.sin(turn), level, radius * np.cos(turn)] for level in levels for turn in turns])
    ring, step = np.meshgrid(np.arange(rings - 1), np.arange(around), indexing="ij")
    first, second = (ring * around + step).ravel(), (ring * around + (step + 1) % around).ravel()
    return points, np.r_[np.c_[first, second, first + around], np.c_[second, second + around, first + around]]


def soma_rings():
    """[the jaw ring cut by a plane rising to the back of a capped tube, and the neck ring NECK_UNDER_JAW under its
    lowest point: each a closed loop of the mesh's edges; the jaw ring wholly over the neck ring]."""
    points, faces = head_tube()
    top = len(points)
    points = np.r_[points, [[0.0, 0.2, 0.0]]]
    rim = 40 * 24 + np.arange(24)
    faces = np.r_[faces, np.c_[rim, np.full(24, top), np.roll(rim, -1)]]
    cut = soma_marks.cut_height(points, np.array([0.12, 0.05]), np.array([0.16, -0.05]))
    _, jaw = soma_marks.region_over(faces, points[:, 1] > cut)
    _, neck = soma_marks.region_over(faces, points[:, 1] > points[jaw, 1].min() - soma_marks.NECK_UNDER_JAW)
    edges = {tuple(sorted(pair)) for face in faces for pair in ((face[0], face[1]), (face[1], face[2]), (face[2], face[0]))}
    def closed(loop):
        return all(tuple(sorted((loop[index], loop[(index + 1) % len(loop)]))) in edges for index in range(len(loop)))
    return [closed(jaw), closed(neck), bool(points[jaw, 1].min() > points[neck, 1].max())]


def soma_marks_written():
    """[every id in data/people/head/soma.json is one of SOMA's 18056 mid points; its head, band, beard and scalp
    marks share no point, the band holds neither ring and the beard none of the scalp]."""
    record = json.loads((soma_marks.OUT).read_text())
    ids = np.concatenate([np.ravel(value) for key, value in record.items() if key not in ("source", "landmarks",
                                                                                          "masks", "eye_rims")]
                         + [list(record["landmarks"].values())] + record["eye_rims"]
                         + [record["masks"][name] for name in record["masks"]])
    masks = record["masks"]
    shared = (set(masks["head"]) & set(masks["band"])) | (set(masks["beard"]) & set(masks["scalp"])) \
        | (set(masks["band"]) & (set(record["jaw_ring"]) | set(record["neck_ring"]))) \
        | (set(masks["beard"]) - set(masks["head"])) | (set(masks["scalp"]) - set(masks["head"]))
    return [bool(ids.min() >= 0 and ids.max() < 18056), not shared]


def head_target():
    """[a faceted open ball's skin (its points 1% in or out, its top hair, a second wall 3 mm inside it joined at its
    open bottom as one sheet, every face wound inward and a third of them back out) made the target: its faces'
    normals within 3 degrees of the ball's at the median (8 as faceted); how many target faces lie on the hair; how
    many on the inner wall over the joining strip; every face over it wound outward]."""
    ball = trimesh.creation.icosphere(subdivisions=4, radius=0.1)
    rng = np.random.default_rng(0)
    open_faces = ball.faces[ball.vertices[ball.faces].mean(1)[:, 1] > -0.08]
    rim = body.boundary_loops(open_faces)[0]
    count = len(ball.vertices)
    faceted = ball.vertices * (1.0 + rng.uniform(-0.01, 0.01, (count, 1)))
    points = np.r_[faceted, ball.vertices * 0.97]
    joined = np.c_[rim, np.roll(rim, -1), rim + count], np.c_[np.roll(rim, -1), np.roll(rim, -1) + count, rim + count]
    faces = np.r_[open_faces[:, ::-1], open_faces + count, *joined]
    turned = rng.random(len(faces)) < 0.3
    faces[turned] = faces[turned][:, ::-1]
    hair = points[faces].mean(1)[:, 1] > 0.07
    target = head_fit.skin_target(points, faces, ~hair, np.zeros(3))
    middles = target.triangles_center
    ways = middles / np.linalg.norm(middles, axis=1, keepdims=True)
    facing = np.einsum("ij,ij->i", target.face_normals, ways)
    degrees = np.degrees(np.arccos(np.clip(facing, -1.0, 1.0)))
    over_rim = middles[:, 1] > -0.07  # the strip joining the walls at the open bottom stands edge-on
    return [bool(np.median(degrees) < 3.0), int((middles[:, 1] > 0.075).sum()),
            int((over_rim & (np.linalg.norm(middles, axis=1) < 0.0975)).sum()), bool((facing[over_rim] > 0).all())]


def head_registered():
    """[a SOMA-like ellipsoid's front registered onto one 1.3 times deeper, faceted 1%, four marks pulled onto their
    deeper places and its rim held at its own: faces turned over; every face's area within 0.85 to 1.6 of its own;
    the marks within 1 mm; the median off the faceted surface between 0.2 and 1 mm (its facets not copied); the rim
    within 2 mm of its place]."""
    ball = trimesh.creation.icosphere(subdivisions=3, radius=1.0)
    source = ball.vertices * [0.07, 0.1, 0.09]
    mesh, _ = head_fit.region_mesh(source, ball.faces, source[:, 2] > -0.03)
    rest, faces = np.asarray(mesh.vertices), np.asarray(mesh.faces)
    deep = trimesh.creation.icosphere(subdivisions=5, radius=1.0)
    rng = np.random.default_rng(1)
    faceted = trimesh.Trimesh(deep.vertices * [0.07, 0.1, 0.117] * (1.0 + rng.uniform(-0.01, 0.01, (len(deep.vertices), 1))),
                              deep.faces, process=False)
    marks = np.array([np.argmax(rest[:, 2]), np.argmax(rest[:, 1]), np.argmax(rest[:, 0]), np.argmin(rest[:, 0])])
    places = rest[marks] * [1.0, 1.0, 1.3]
    rim = body.boundary_loops(faces)[0]
    ids, held = head_fit.repeated(np.r_[marks, rim], np.r_[places, rest[rim]], np.r_[np.full(4, 50), np.ones(len(rim))])
    laid = head_fit.registered(rest, faces, head_fit.smoothed(faceted), ids, held)
    ratios = head_fit.area_ratios(rest, laid, faces)
    _, off, _ = trimesh.proximity.closest_point(faceted, laid)
    return [head_fit.turned_faces(rest, laid, faces), bool(ratios.min() > 0.85 and ratios.max() < 1.6),
            bool(head_fit.mark_misses(laid, marks, places).max() < 0.001), bool(0.0002 < np.median(off) < 0.001),
            bool(np.linalg.norm(laid[rim] - rest[rim], axis=1).max() < 0.002)]


def neck_joined():
    """[no edge across the join stretched past 1.25 of its rest, no line down the tube turning 15 degrees or more, the
    drawn colour changing from ring to ring at most 1.5 times the photo's own change, the skin field the tone under the
    neck ring, the head's share on the neck's, the band's lower, middle and upper rows and the head's, the photo's
    most at head shares 0.5, 0.9 and 1, how far each of four jaw ring points is laid down (mm: over a plate facing down
    2 cm under it, over one 6 cm under it, over one facing up, beside every plate)]: a tube's head registered 3 cm forward with its own 6 mm turn just over the jaw
    ring, joined to its unmoved neck (`neck.joined`), painted by the head's share (`neck.share`) with the photo where it
    saw (lighter toward its edge, as a's chin) and the skin field where it did not (`neck.SkinField`), over the tone;
    jaw ring points held over the skin under a chin (`neck.jaw_places`)."""
    points, faces = head_tube(height=0.12, rings=25)
    heights = points[:, 1]
    head = heights > 0.09 - 1e-9
    held = heights <= 0.03 + 1e-9
    none = np.zeros(len(points), bool)
    masks = {"head": head, "held": held, "eye": none, "mouth": none}
    laid = points.copy()
    laid[head, 2] += 0.03
    lip = head & (heights < 0.1 - 1e-9)
    laid[lip, 2] += 0.006 * np.sign(points[lip, 2])
    rings = neck.joined(points, laid, faces, masks).reshape(25, 24, 3)
    steps = np.diff(rings, axis=0)
    stretch = np.linalg.norm(steps, axis=2) / np.linalg.norm(np.diff(points.reshape(25, 24, 3), axis=0), axis=2)
    steps /= np.linalg.norm(steps, axis=2, keepdims=True)
    turns = np.degrees(np.arccos(np.clip(np.einsum("rak,rak->ra", steps[1:], steps[:-1]), -1.0, 1.0)))
    share = neck.share(points, faces, masks)
    tone, gradient = np.array([0.5, 0.45, 0.4]), np.array([1.0, 0.8, 0.7])
    seen = (heights > 0.1 - 1e-9).astype(float)
    photo = np.array([0.55, 0.38, 0.3]) + np.outer(np.clip(0.12 - heights, 0.0, None) * 5.0, gradient)
    field = neck.SkinField(points, faces, photo, seen, share > 0, tone).at(points)
    skin = seen[:, None] * photo + (1.0 - seen[:, None]) * field
    drawn = (share[:, None] * skin + (1.0 - share[:, None]) * tone).reshape(25, 24, 3).mean(1)
    change = np.linalg.norm(np.diff(drawn, axis=0), axis=1).max() / (0.005 * 5.0 * np.linalg.norm(gradient))
    under = held & (heights > 0.03 - 1e-9)
    return [bool(stretch.max() < 1.25), bool(turns.max() < 15.0), bool(change < 1.5),
            bool(np.abs(field[under] - tone).max() < 1e-4),
            share.reshape(25, 24).mean(1)[[0, 6, 12, 18, 24]].round(2).tolist(),
            np.round(neck.photo_kept(np.array([0.5, 0.9, 1.0])), 2).tolist(), jaw_dropped()]


def jaw_dropped():
    """How far `neck.jaw_places` lays four jaw ring points down (mm), for `neck_joined`."""
    corners = np.array([[-0.01, 0.0, -0.01], [0.01, 0.0, -0.01], [0.0, 0.0, 0.01]])
    target = trimesh.Trimesh(np.r_[corners, corners + [0.1, -0.04, 0.0], corners + [0.2, 0.0, 0.0]],
                             [[0, 1, 2], [3, 4, 5], [6, 8, 7]], process=False)  # facing down, down, up
    points = np.array([[0.0, 0.02, 0.0], [0.1, 0.02, 0.0], [0.2, 0.02, 0.0], [0.3, 0.02, 0.0]])
    return np.round((points - neck.jaw_places(points, target, [0.0, 1.0, 0.0]))[:, 1] * 1000.0, 1).tolist()


def join_continued():
    """[the drawn colour's largest step from ring to ring, sRGB levels, with the skin field continued from what the
    head wears (`body.worn_field`) and with it made from the photo alone, the beard's paint share eased in from its
    zone's edge (`body.eased_in`, BEARD_EDGE_M) 0, 1 and 2 cm inside it, and outside]: a tube whose head wears the
    photo over its top and, under it where the photo did not see, the head model's own paint 15% darker (as under
    a's and c's chins), its paint laid by the head's share over the tone."""
    points, faces = head_tube(height=0.12, rings=25)
    heights = points[:, 1]
    none = np.zeros(len(points), bool)
    masks = {"head": heights > 0.09 - 1e-9, "held": heights <= 0.03 + 1e-9, "eye": none, "mouth": none}
    share = neck.share(points, faces, masks)
    kept = neck.photo_kept(share)
    tone, light = np.array([0.5, 0.42, 0.38]), np.array([0.6, 0.45, 0.38])
    seen = (heights > 0.105 - 1e-9).astype(float)
    worn = np.where(seen[:, None] > 0, light, light * 0.85)

    def step(field):
        skin = kept[:, None] * worn + (1.0 - kept[:, None]) * field.at(points)
        drawn = share[:, None] * skin + (1.0 - share[:, None]) * tone
        rings = body.srgb_of_linear(drawn).reshape(25, 24, 3).mean(1)[:19] * 255.0  # under the photo's edge
        return round(float(np.abs(np.diff(rings, axis=0)).max()), 1)

    zone = heights > 0.06 - 1e-9
    eased = body.eased_in(points, faces, zone, body.BEARD_EDGE_M).reshape(25, 24).mean(1)[[12, 14, 16, 10]]
    return [step(body.worn_field(points, faces, worn, kept, share > 0, tone)),
            step(neck.SkinField(points, faces, worn, seen * kept, share > 0, tone)), np.round(eased, 2).tolist()]


def jaw_own_skin():
    """[the jaw's share (`body.under_mouth`) 6, 6.5, 7 and 8 cm under the eyes' middle; the share of the jaw's
    underside (`head_fit.jaw_underside`) of a grid under the mouth facing down, one under it facing front and one over
    it facing down; the ripple (mm, standard deviation along z) the top of a 10 cm grid takes pulled onto a skin
    sheet rippled 1.5 mm 3 mm in front of it (`head_fit.pulled_on`), and with its top the jaw's, pulled onto the
    sheet smoothed flat (its `jaw`, `smooth`); a menton 7 mm behind the flat sheet laid on it (mm,
    `head_fit.menton_smoothed`); the blue worn
    at a point reading painted skin the photo did not see, with no jaw share and under the mouth (`body.paint_read`:
    the head model's own paint lifted, 0.5, or the person's own skin, 0)]: c's chin and jaw (#223, 2026-12-16)."""
    eyes = (np.zeros(3), np.zeros(3))
    levels = np.c_[np.zeros(4), [-0.06, -0.065, -0.07, -0.08], np.zeros(4)]
    grid, faces = flat_grid(count=11, step=0.005)
    down = np.c_[grid[:, 0], -grid[:, 2], grid[:, 1]]  # turned a quarter about x: its faces wound toward -y
    shares = [float(np.median(head_fit.jaw_underside(placed, faces, eyes, [0.0, 1.0, 0.0])))
              for placed in (down + [0.0, -0.1, 0.0], grid + [0.0, -0.2, 0.0], down)]
    points, faces = flat_grid(count=21, step=0.005)
    none = np.zeros(len(points), bool)
    masks = {"head": points[:, 1] > 0.06, "held": points[:, 1] < 0.03, "eye": none, "mouth": none}
    sheet_points, sheet_faces = flat_grid(count=41, step=0.003)
    sheet_points = sheet_points - [0.01, 0.01, 0.0]
    sheet_points[:, 2] = 0.003 + 0.0015 * np.sin(2.0 * np.pi * sheet_points[:, 1] / 0.02)
    sheet = trimesh.Trimesh(sheet_points, sheet_faces, process=False)
    flat = trimesh.Trimesh(sheet_points * [1.0, 1.0, 0.0] + [0.0, 0.0, 0.003], sheet_faces, process=False)
    rim, top = np.array([0]), points[:, 1] > 0.075
    ripples = [round(float(np.std(head_fit.pulled_on(points, faces, masks, sheet, rim, points[rim], none, jaw,
                                                     flat)[top, 2])) * 1000.0, 2)
               for jaw in (None, (points[:, 1] > 0.07).astype(float))]
    menton = head_fit.menton_smoothed(flat, [0.02, 0.05, -0.004])
    head_points, head_faces = flat_grid(count=21, step=0.002)
    head_points = head_points - [0.02, 0.02, 0.0]

    class Paint:
        surface, points, faces = body.Surface(head_points, head_faces), head_points, head_faces
        front, painted = (head_points[:, 0] > -0.008).astype(float), np.ones(len(head_faces), bool)
        scalp = np.zeros(len(head_faces), bool)

        @staticmethod
        def photo_at(places):
            return np.ones((len(places), 3)), np.ones(len(places))

        @classmethod
        def seen_on(cls, triangles, shares):
            return np.einsum("pc,pc->p", shares, cls.front[cls.faces[triangles]])

        @staticmethod
        def colour_on(triangles, shares):
            return np.full((len(triangles), 3), 0.3)

        @staticmethod
        def lifted_on(triangles, shares):
            return np.full((len(triangles), 3), 0.5)

        @staticmethod
        def hair_on(triangles, shares):
            return np.zeros(len(triangles)), np.zeros(len(triangles))

        @staticmethod
        def rootless(queries, reach):
            return np.zeros(len(queries), bool)

        @staticmethod
        def skin_on(triangles):
            return np.ones(len(triangles), bool)

    class Own:
        @staticmethod
        def at(queries):
            return np.zeros((len(queries), 3))
    mesh = trimesh.Trimesh(head_points, head_faces, process=False)
    unseen, normal = np.array([[-0.014, 0.0, 0.002]]), np.array([[0.0, 0.0, 1.0]])
    placement = (1.0, np.eye(3), np.zeros(3))
    worn = [round(float(body.paint_read(Paint, mesh, unseen, normal, placement,
                                        body.PhotoRead(Paint, mesh, placement, unseen, [1.0], jaw), Own)[0, 2]), 3)
            for jaw in (None, [1.0])]
    return [np.round(body.under_mouth(levels, eyes), 2).tolist(), np.round(shares, 2).tolist(), ripples,
            np.round(menton * 1000.0, 1).tolist(), worn]


def head_unsheared():
    """[faces the posed rest turned over against the mean (it must be folded), faces turned over against the mean once
    unsheared, the head laid from the mean as one similarity, the neck under the band unmoved]: a tube whose posed head
    stands 3 cm back over its neck and whose band is crushed up over its jaw ring, folded (`head_fit.unsheared`)."""
    mean, faces = head_tube(height=0.12, rings=25)
    heights = mean[:, 1]
    head = heights > 0.09 - 1e-9
    band = (heights > 0.03 + 1e-9) & ~head
    held = ~head & ~band
    rest = mean.copy()
    rest[head] += [0.0, 0.0, -0.03]
    rest[band, 1] = 0.09 + (0.09 - heights[band]) * 0.3
    masks = {"head": head, "held": held, "eye": np.zeros(len(mean), bool), "mouth": np.zeros(len(mean), bool)}
    out, _ = head_fit.unsheared(rest, mean, faces, masks, {"eye_rims": [list(range(24 * 24, 25 * 24))],
                                                           "neck_ring": list(range(6 * 24, 7 * 24))})
    in_band = band[faces].any(1)
    return [bool(body.turned_over(mean, rest, faces, in_band) > 0), body.turned_over(mean, out, faces, in_band),
            bool(np.abs(out[head] - (mean[head] + [0.0, 0.0, -0.03])).max() < 1e-9),
            bool(np.abs(out[held] - rest[held]).max() == 0.0)]


def surface_asked_nothing():
    """[the shapes `Surface.closest` gives for no queries]: a bearded man's bare jaw asks none (#223 head34)."""
    points, faces = flat_grid(count=3, step=0.01)
    found = body.Surface(points, faces).closest(np.zeros((0, 3)), np.zeros((0, 3)))
    return [list(value.shape) for value in found]


def scalp_rooted_where_read():
    """[whether a body point 8 mm under a rooted scalp reads it as scalp, whether one under its rootless far end
    does]: the roots are looked for at the place read, never at the body point (`body.paint_read`)."""
    points, faces = flat_grid(count=11, step=0.01)
    points = points - [0.05, 0.05, -0.008]
    roots = cKDTree([[-0.04, -0.04, 0.008], [-0.04, -0.03, 0.008]])

    class Paint:
        surface = body.Surface(points, faces)

        @staticmethod
        def colour_on(triangles, shares):
            return np.zeros((len(triangles), 3))

        @staticmethod
        def hair_on(triangles, shares):
            return np.zeros(len(triangles)), np.zeros(len(triangles))

        @staticmethod
        def rootless(queries, reach):
            return ~np.isfinite(roots.query(queries, distance_upper_bound=reach)[0])

    class View:
        @staticmethod
        def at(places, triangles, shares):
            return np.zeros((len(places), 3)), np.zeros(len(places))

        @staticmethod
        def kept_at(points):
            return np.ones(len(points))

        @staticmethod
        def jaw_at(points):
            return np.zeros(len(points))
    Paint.points, Paint.faces, Paint.scalp = points, faces, np.ones(len(faces), bool)
    Paint.painted = np.zeros(len(faces), bool)
    Paint.lifted_on = Paint.colour_on
    Paint.skin_on = staticmethod(lambda triangles: np.zeros(len(triangles), bool))
    mesh = trimesh.Trimesh(points, faces, process=False)

    class Fill:
        @staticmethod
        def at(queries):
            return np.zeros((len(queries), 3))
    read = body.paint_read(Paint, mesh, np.array([[-0.04, -0.04, 0.0], [0.04, 0.04, 0.0]]),
                           np.tile([0.0, 0.0, 1.0], (2, 1)), (1.0, np.eye(3), np.zeros(3)), View, Fill)
    return read[:, 7].tolist()


def lid_opening_found():
    """[the opening's margin ring round the eye (its points within 1 mm of the hole, all round it), a face
    with no eye showing refused]: a head plate 5 mm in front of an eyeball with a 10 by 6 mm hole over it
    (`body.lid_openings`)."""
    points, faces = flat_grid(count=81, step=0.0005)
    points = points - [0.02, 0.02, -0.005]
    middles = points[faces].mean(1)
    hole = (middles[:, 0] / 0.005) ** 2 + (middles[:, 1] / 0.003) ** 2 < 1.0
    plate = trimesh.Trimesh(points, faces[~hole], process=False)
    ball = trimesh.creation.icosphere(subdivisions=3, radius=0.012)
    ball.apply_translation([0.0, 0.0, -0.008])
    ring = body.lid_openings(plate, ball, [np.zeros(3)], np.eye(3), half=0.012, cells=97)[0]
    near = cKDTree(middles[hole]).query(ring)[0].max() < 0.001
    turns = np.arctan2(ring[:, 1] / 0.003, ring[:, 0] / 0.005)
    whole = np.histogram(turns, bins=8, range=(-np.pi, np.pi))[0].min() > 0
    try:
        body.lid_openings(trimesh.Trimesh(points, faces, process=False), ball, [np.zeros(3)], np.eye(3))
        refused = False
    except SystemExit:
        refused = True
    return [bool(near and whole), refused]


def lip_seam_followed():
    """[a lip seam found 5 mm over SOMA's mouth and not at the chin's deeper fold under it (mm off its height), its
    height followed to the mouth's corners where it rises 3 mm (mm off), an upper and a lower lip point pinned to one
    place, a face with no crease refused]: `body.lip_seam` on a face with a nose, lips, a seam and a chin's fold."""
    def face(x, y):
        seam = -0.026 + 8.0 * x * x
        lips = np.exp(-(x / 0.022) ** 8)
        return (0.02 * np.exp(-(x * x + y * y) / 0.0001) + 0.002 * np.exp(-((y + 0.018) / 0.004) ** 2)
                + 0.002 * np.exp(-((y + 0.032) / 0.004) ** 2) - 0.003 * lips * np.exp(-((y - seam) / 0.0015) ** 2)
                - 0.005 * np.exp(-((y + 0.041) / 0.003) ** 2))
    points, triangles = grid_mesh(np.arange(-0.04, 0.0401, 0.0005), np.arange(-0.06, 0.0101, 0.0005), face)
    mesh = trimesh.Trimesh(points, triangles, process=False)
    frame = np.eye(3)
    nose = np.array([0.0, 0.0, face(0.0, 0.0)])
    seams = body.lip_seam(mesh, nose, np.array([0.0, -0.031, 0.0]), 0.02, frame)
    columns = (seams - nose) @ frame[0]
    middle = seams[np.argmin(np.abs(columns))]
    corner = seams[np.argmin(np.abs(columns - 0.02))]
    pins = body.seam_pins(np.array([[0.01, -0.024, 0.0], [0.01, -0.029, 0.0]]), nose, columns, seams, frame)
    flat = trimesh.Trimesh(*grid_mesh(np.arange(-0.04, 0.0401, 0.002), np.arange(-0.06, 0.0101, 0.002),
                                      lambda x, y: 0.0 * x), process=False)
    try:
        body.lip_seam(flat, np.zeros(3), np.array([0.0, -0.03, 0.0]), 0.02, frame)
        refused = False
    except SystemExit:
        refused = True
    return [bool(abs(middle[1] + 0.026) < 0.0005), bool(abs(corner[1] - (-0.026 + 8.0 * 0.0004)) < 0.0007),
            bool(np.allclose(pins[0], pins[1])), refused]


def mouth_spans_photo_lips():
    """[the lips' corners the photo shows (mm across), a rim point halfway out pinned halfway to the corner (mm
    across)]: `body.lips_spanned` on a seam 80 mm wide over lips 40 mm wide, `body.seam_pins` with a rim 70 mm wide."""
    seam = np.c_[np.arange(-0.04, 0.0401, 0.001), np.zeros(81), np.zeros(81)]
    nose = np.array([0.0, 0.02, 0.0])

    class Paint:
        @staticmethod
        def photo_at(places):
            return np.where(np.abs(places[:, :1]) < 0.0205, 0.05, 0.6) * np.ones((1, 3)), np.ones(len(places))
    lips = body.lips_spanned(seam, nose, Paint, (1.0, np.eye(3), np.zeros(3)), np.eye(3))
    columns = (lips - nose) @ np.eye(3)[0]
    rim = np.array([[-0.035, 0.0, 0.0], [0.0175, 0.0, 0.0], [0.035, 0.0, 0.0]])
    pins = body.seam_pins(rim, nose, columns, lips, np.eye(3))
    return [np.round(1000 * columns[[0, -1]], 1).tolist(), round(1000 * float(pins[1, 0]), 1)]


def inward_tube(middle, radius=0.003, depth=0.01, sides=16, rows=6):
    """An open tube along z from `middle` back `depth`, its faces wound toward its axis (a nostril's inside)."""
    turns = np.linspace(0.0, 2.0 * np.pi, sides, endpoint=False)
    points = np.array([[middle[0] + radius * np.cos(turn), middle[1] + radius * np.sin(turn), middle[2] - level]
                       for level in np.linspace(0.0, depth, rows) for turn in turns])
    faces = []
    for row in range(rows - 1):
        for side in range(sides):
            a, b = row * sides + side, row * sides + (side + 1) % sides
            faces += [[a, b, a + sides], [b, b + sides, a + sides]]
    return points, np.array(faces)


def nose_laid_by_nostrils():
    """[how many points `head_fit.tip_marks` moves with the nose's tip on the toy (those within TIP_REACH but the tip),
    whether the tip is among them, their marks' most off the tip's own move (mm); how many nostrils
    SOMA's toy shows (`head_fit.soma_nostrils`); the sides the head model's toy shows (`head_fit.model_nostrils`); how
    many marks `head_fit.nostril_marks` gives and each nostril's marks' middle off its side's head model nostril
    (mm)]: a skin grid with two tubes into it 8 mm each side of its nose tip, and a head model's skin with two 10 mm
    lower (#223 cnose: c's model's nostrils lay 12 to 14 mm under SOMA's laid ones and the pull stretched SOMA's
    nose's underside across her nose's front, a dark heart)."""
    def joined(pieces):
        points, faces, start = [], [], 0
        for piece_points, piece_faces in pieces:
            points.append(piece_points)
            faces.append(piece_faces + start)
            start += len(piece_points)
        return np.concatenate(points), np.concatenate(faces)
    grid_points, grid_faces = flat_grid(count=11, step=0.004)
    grid_points = grid_points - [0.02, 0.02, 0.0]
    soma_points, soma_faces = joined([(grid_points, grid_faces), inward_tube([-0.008, 0.0, -0.002]),
                                      inward_tube([0.008, 0.0, -0.002])])
    tip = 60
    model_points, model_faces = joined([(grid_points + [0.0, 0.0, 0.004], grid_faces),
                                        inward_tube([-0.008, -0.01, 0.002]), inward_tube([0.008, -0.01, 0.002])])
    skin = trimesh.Trimesh(model_points, model_faces, process=False)
    mark = soma_points[tip] + [0.0, 0.0, 0.004]
    across = np.array([1.0, 0.0, 0.0])
    tubes = head_fit.soma_nostrils(soma_points, soma_faces, tip)
    middles = head_fit.model_nostrils(skin, mark, across)
    ids, places = head_fit.nostril_marks(soma_points, soma_points, soma_faces, skin, [tip], [mark],
                                         [head_fit.POINT_WEIGHT], across)
    misses = []
    for side in (-1.0, 1.0):
        chosen = np.sign(soma_points[ids, 0]) == side
        misses.append(round(float(np.linalg.norm(places[chosen].mean(0) - middles[side])) * 1000.0, 2))
    weights = [head_fit.RIM_WEIGHT, head_fit.POINT_WEIGHT, head_fit.POINT_WEIGHT]
    tip_ids, tip_places = head_fit.tip_marks(soma_points, soma_points, [0, tip, 1], [soma_points[0], mark,
                                                                                    soma_points[1]], weights)
    shift = np.abs(tip_places - soma_points[tip_ids] - (mark - soma_points[tip])).max() * 1000.0
    return [len(tip_ids), bool(tip in tip_ids), round(float(shift), 3), len(tubes), sorted(middles), len(ids),
            misses]


def face_pulled_on_head():
    """[whether the face's median lies within 0.1 mm of the head model's skin, the most a point under the neck ring
    moved (mm), the rims' most off their pins (mm), a band point's move over the head's next to it (the head's share
    eased across the band), whether the lips are held while the faces round a rim dragged 11 mm across them are
    relaxed, how many faces stay turned where a corner crossed its neighbours with nothing held]: `head_fit.pulled_on`
    on a 10 cm grid under a skin sheet 3 mm in front of it, its head over y 6 cm, its neck under y 3 cm, and
    `head_fit.untangled` (#223 face68: a28's last step)."""
    points, faces = flat_grid(count=21, step=0.005)
    masks = {"head": points[:, 1] > 0.06, "held": points[:, 1] < 0.03, "eye": np.zeros(len(points), bool),
             "mouth": np.zeros(len(points), bool)}
    sheet = trimesh.Trimesh(*flat_grid(count=41, step=0.003), process=False)
    sheet.apply_translation([-0.01, -0.01, 0.003])
    rim = np.array([18 * 21 + 10])
    pin = points[rim] + [0.008, 0.008, 0.003]
    lips = np.zeros(len(points), bool)
    lips[18 * 21 + 11] = True
    laid = head_fit.pulled_on(points, faces, masks, sheet, rim, pin, lips)
    free = head_fit.pulled_on(points, faces, masks, sheet, rim, pin, np.zeros(len(points), bool))
    head = masks["head"] & (np.linalg.norm(points - points[rim], axis=1) > 0.015)
    band, beside = (np.flatnonzero(np.isclose(points[:, 1], level))[10] for level in (0.045, 0.065))
    flipped = points.copy()
    flipped[5 * 21 + 5, :2] += [0.007, 0.007]  # one corner across its neighbours: its faces turned
    relaxed = head_fit.untangled(points, flipped, faces, np.ones(len(points), bool))
    return [bool(np.median(np.abs(laid[head, 2] - 0.003)) < 1e-4),
            round(float(np.abs(laid[masks["held"]] - points[masks["held"]]).max()) * 1000.0, 3),
            round(float(np.abs(laid[rim] - pin).max()) * 1000.0, 3), round(float(laid[band, 2] / laid[beside, 2]), 1),
            bool(np.linalg.norm(laid[lips] - free[lips]) > 0.0005),
            body.turned_over(points, relaxed, faces, np.ones(len(faces), bool))]


def photo_read_at_place():
    """[the shares of a point the face keeps, of one the band keeps none of, of one reading a place the photo did not
    see (`HeadPaint.seen_on`); the colour read at the head's place (its x and y), not the body point's; the colour on
    painted skin (the photo by its share over the head's own paint lifted), on skin the head has no painted skin for
    (over the person's own skin) and down the band (the person's own skin); which faces wear the skin's paint on a head
    not bared and on a bared one (`HeadPaint.skin_on`)]: `body.PhotoRead` and `body.paint_read` on a head laid 2 mm
    behind the body points, its texture's colour the place's own x and y, a28's face (#223 face68)."""
    points, faces = flat_grid(count=21, step=0.002)
    points = points - [0.02, 0.02, 0.0]
    middles = points[faces].mean(1)

    class Paint:
        surface = body.Surface(points, faces)
        front = (points[:, 0] > -0.008).astype(float)  # the photo never saw the head's left of x -8 mm
        painted, scalp = middles[:, 1] > -0.008, np.zeros(len(faces), bool)  # no painted skin under y -8 mm

        @staticmethod
        def photo_at(places):
            return np.c_[places[:, :2], np.ones(len(places))], np.ones(len(places))

        @classmethod
        def seen_on(cls, triangles, shares):
            return np.einsum("pc,pc->p", shares, cls.front[cls.faces[triangles]])

        @staticmethod
        def colour_on(triangles, shares):
            return np.full((len(triangles), 3), 0.3)

        @staticmethod
        def lifted_on(triangles, shares):
            return np.full((len(triangles), 3), 0.5)

        @staticmethod
        def hair_on(triangles, shares):
            return np.zeros(len(triangles)), np.zeros(len(triangles))

        @staticmethod
        def rootless(queries, reach):
            return np.zeros(len(queries), bool)

        @staticmethod
        def skin_on(triangles):
            return np.ones(len(triangles), bool)
    Paint.points, Paint.faces = points, faces
    mesh = trimesh.Trimesh(points, faces, process=False)
    body_points = np.array([[0.004, 0.006, 0.002], [0.01, 0.0, 0.002], [-0.014, 0.0, 0.002], [-0.014, -0.014, 0.002]])
    kept = np.array([1.0, 0.0, 1.0, 1.0])
    view = body.PhotoRead(Paint, mesh, (1.0, np.eye(3), np.zeros(3)), body_points, kept)
    normals = np.tile([0.0, 0.0, 1.0], (4, 1))
    colour, share = view.photo_on(body_points, normals)

    class Fill:
        @staticmethod
        def at(queries):
            return np.zeros((len(queries), 3))
    read = body.paint_read(Paint, mesh, body_points, normals, (1.0, np.eye(3), np.zeros(3)), view, Fill)
    worn = np.round(read[:, 2], 3).tolist()  # the blue: the photo's is 1, the paint's 0.5, the person's own 0
    head = body.HeadPaint.__new__(body.HeadPaint)
    head.painted, head.scalp, head.roots = np.array([True, False, False]), np.array([False, False, True]), None
    unbared = head.skin_on(np.arange(3)).tolist()
    head.roots = cKDTree(np.zeros((1, 3)))
    return [np.round(share[:3], 2).tolist(), bool(np.allclose(colour[0, :2], [0.004, 0.006], atol=1e-6)), worn,
            unbared, head.skin_on(np.arange(3)).tolist()]


def bag_rims_region():
    """[how many points of a 3 by 3 bag in a grid are its rim, whether its middle is in the registered region, whether
    its rim is, whether a point over the head is]: `head_fit.rim_points` and `region_of` (the bags' insides are laid
    after, never registered)."""
    points, faces = flat_grid(count=7, step=0.01)
    bag = (np.abs(points[:, 0] - 0.03) < 0.011) & (np.abs(points[:, 1] - 0.03) < 0.011)
    head = points[:, 1] < 0.055
    masks = {"head": head, "eye": bag, "mouth": np.zeros(len(points), bool)}
    rim = head_fit.rim_points(faces, bag)
    region = head_fit.region_of(faces, masks)
    middle = int(np.argmin(np.hypot(points[:, 0] - 0.03, points[:, 1] - 0.03)))
    return [int(rim.sum()), bool(region[middle]), bool(region[rim].all()), bool(region[~head].any())]


def soma_head_marked():
    """[whether the refined ball is closed, its old points where they were (the carried rest), the new points on a
    head edge's middle head, on a head-to-band edge's middle the band's (neither head nor held), the held cap
    untouched]: `body.soma_head` refining over the head and band, carrying SOMA's marks."""
    ball = trimesh.creation.icosphere(subdivisions=2, radius=0.1)
    points, faces = np.asarray(ball.vertices), np.asarray(ball.faces)
    masks = {"head": points[:, 1] > 0.03, "held": points[:, 1] < -0.03}
    refined, refined_faces, _, _, marks, parents = body.soma_head(points, faces, np.zeros((len(faces), 3, 2)),
                                                                  np.ones((len(points), 1)), masks)
    ends = [np.flatnonzero(row) for row in (parents[len(points):] > 0).toarray()]
    head_edge = np.array([masks["head"][pair].all() for pair in ends])
    mixed = np.array([masks["head"][pair].any() and not masks["head"][pair].all() and not masks["held"][pair].any()
                      for pair in ends])
    under = points[:, 1] < -0.06
    return [bool(trimesh.Trimesh(refined, refined_faces, process=False).is_watertight),
            bool(np.allclose(parents @ points, refined) and np.allclose(refined[:len(points)], points)),
            bool(marks["head"][len(points):][head_edge].all()),
            bool(mixed.any() and not marks["head"][len(points):][mixed].any()
                 and not marks["held"][len(points):][mixed].any()),
            not any(under[pair].all() for pair in ends)]


def head_marks_masked():
    """[the held mask (neither head nor band), the landmark weights of two rim points and two single marks, the neck's
    ratio of a face 10 cm from eyes to chin over a 6 cm neck, whether a landmark outside the head region is refused]."""
    record = {"masks": {"head": [0, 1], "band": [2], "beard": [1]}}
    masks = head_fit.masks_of(record, np.zeros((4, 2), bool))
    weights = head_fit.landmark_weights(np.arange(4), 2)
    points = np.zeros((2, 3))
    points[:, 1] = [1.5, 1.44]
    ratio = head_fit.neck_ratio(points, {"landmarks": {"menton": 0, "jugular_notch": 1}}, np.array([0.0, 1.6, 0.0]))
    grid, faces = flat_grid(count=4, step=0.01)
    try:
        head_fit.region_laid(grid, faces, grid[:, 1] < 0.015, None, np.array([15]), np.zeros((1, 3)), np.ones(1, int))
        refused = False
    except SystemExit:
        refused = True
    return [masks["held"].tolist(), weights.tolist(), round(ratio, 3), refused]


def nose_menton_held():
    """[the ids the last pull holds of two rim points, a nose tip, a menton and two jaw ring points, whether a 2.9 mm
    nose tip and menton pass, whether a 3.5 mm nose tip fails naming both values]: `head_fit.pull_pins` and
    `head_fit.nose_menton_checked` (#223: c's nose tip slid onto the nose's sides, 12.5 mm off)."""
    weights = np.r_[np.full(2, head_fit.RIM_WEIGHT), np.full(2, head_fit.POINT_WEIGHT), np.full(2, head_fit.JAW_WEIGHT)]
    ids, _ = head_fit.pull_pins(np.arange(6), np.zeros((6, 3)), weights)
    head_fit.nose_menton_checked({"nose_menton_mm": [2.9, 2.9]})
    try:
        head_fit.nose_menton_checked({"nose_menton_mm": [3.5, 1.2]})
        message = ""
    except SystemExit as refused:
        message = str(refused)
    return [ids.tolist(), True, "3.5" in message and "1.2" in message]

WORKERS = 6  # the forked workers making the slow rows; more only fight the quick rows for the processor
ASIDE = []  # the slow rows' made values (each 0.4 s or more alone), made in forked workers beside the other rows


def aside(made_value):
    """Mark a slow row's made value to be made in a worker beside the other rows; the row still compares it."""
    ASIDE.append(made_value)
    return made_value


def made_at(index):
    """The made value of the slow row at `index` in ASIDE (run in a forked worker, which holds the same table)."""
    return ASIDE[index]()


@pytest.fixture(scope="module")
def made_aside(request):
    """The selected slow rows' made values, all started at the file's start in forked workers, side by side with each
    other and with the quick rows run here: {made value: its future}."""
    chosen = [item.callspec.params["made_value"] for item in request.session.items if hasattr(item, "callspec")]
    slow = [index for index, made_value in enumerate(ASIDE) if any(made_value is each for each in chosen)]
    if not slow:
        yield {}
        return
    with concurrent.futures.ProcessPoolExecutor(min(len(slow), WORKERS),
                                                mp_context=multiprocessing.get_context("fork")) as pool:
        yield {ASIDE[index]: pool.submit(made_at, index) for index in slow}


def joints_at(places):
    """4 x 4 joints standing at the given places ({name: (x, y, z)}): (joints, names)."""
    names = list(places)
    joints = np.tile(np.eye(4), (len(names), 1, 1))
    for index, name in enumerate(names):
        joints[index][:3, 3] = places[name]
    return joints, names


NECK_AND_ARMS = {"Neck1": (0.0, 1.45, 0.0), "LeftArm": (0.18, 1.40, 0.0), "RightArm": (-0.18, 1.40, 0.0)}


def sheet_bound_ruled():
    """Regions read with a garment's rules: [the hood's (a back point behind the neck over the shoulders, a sleeve's
    point there), the skirt's (a thigh's point), the scarf's (points hanging under the shoulders on her left and right,
    an arm's point, the ring's over the shoulders), the same seven with no rule]."""
    joints, names = joints_at(NECK_AND_ARMS)
    index = sheet_bound.REGIONS.index
    points = np.array([[0.05, 1.42, -0.08], [0.15, 1.42, -0.06], [0.08, 0.6, 0.05], [0.06, 1.2, 0.1],
                       [-0.06, 1.0, 0.1], [0.25, 1.3, 0.0], [0.0, 1.43, 0.06]])
    regions = np.array([index(name) for name in ("torso_back", "left_sleeve", "left_leg", "torso_front", "pelvis",
                                                 "left_sleeve", "torso_front")])
    found = [sheet_bound.ruled(points[:2], regions[:2], ("hood",), joints, names),
             sheet_bound.ruled(points[2:3], regions[2:3], ("skirt",), joints, names),
             sheet_bound.ruled(points[3:], regions[3:], ("scarf",), joints, names),
             sheet_bound.ruled(points, regions, (), joints, names)]
    return [[sheet_bound.REGIONS[region] for region in regions] for regions in found]


def sheet_bound_skirt_whole():
    """[a coat's skirt (one tube round both legs, its halves read as the two legs): sheet faces joining the legs; none
    read with the skirt's rule; its front's middle point, just left of the middle, bound to sheet faces of the right
    half with the rule; bound as the left leg's]."""
    sheet, faces = tube(0.2, 0.3, 0.9, count=64, rows=20)
    index = sheet_bound.REGIONS.index
    joints, names = joints_at(NECK_AND_ARMS)
    legs = np.where(sheet[:, 0] >= 0.0, index("left_leg"), index("right_leg"))
    skirt = sheet_bound.ruled(sheet, legs, ("skirt",), joints, names)
    model = np.array([[0.004, 0.6, 0.205]])
    across = []
    for regions, rules in ((skirt, ("skirt",)), (legs, ())):
        model_regions = sheet_bound.ruled(model, np.array([index("left_leg")]), rules, joints, names)
        binding = sheet_bound.bound(model, model_regions, sheet, faces, regions)
        used = binding["triangles"][0][binding["weights"][0] > 0]
        across.append(bool((sheet_bound.triangle_regions(faces, legs)[used] == index("right_leg")).any()))
    return [sheet_bound.regions_bridged(faces, legs), sheet_bound.regions_bridged(faces, skirt), *across]


def sheet_bound_scarf_ends():
    """[a scarf's end hanging on her left, its inner edge 1 cm from the right end's, keeps its place as the right end
    swings forward 3 cm, read with the scarf's rule; read without it; points bound to the other end without it]."""
    index = sheet_bound.REGIONS.index
    joints, names = joints_at(NECK_AND_ARMS)
    ticks = np.linspace(0.9, 1.35, 19)
    left, left_faces = grid_mesh(np.linspace(0.005, 0.065, 7), ticks, lambda x, y: 0.1 + 0.0 * x)
    right, right_faces = grid_mesh(np.linspace(-0.065, -0.005, 7), ticks, lambda x, y: 0.1 + 0.0 * x)
    sheet, faces = np.concatenate([left, right]), np.concatenate([left_faces, right_faces + len(left)])
    plain = np.full(len(sheet), index("torso_front"))
    ends = sheet_bound.ruled(sheet, plain, ("scarf",), joints, names)
    model = np.array([[0.006, 1.1, 0.104]])
    moved = sheet + np.where(np.arange(len(sheet))[:, None] >= len(left), [0.0, 0.0, 0.03], 0.0)
    found = []
    for regions, rules in ((ends, ("scarf",)), (plain, ())):
        model_regions = sheet_bound.ruled(model, np.array([index("torso_front")]), rules, joints, names)
        binding = sheet_bound.bound(model, model_regions, sheet, faces, regions)
        found.append(bool(np.allclose(sheet_bound.drawn(binding, moved, faces), model)))
    model_ends = sheet_bound.ruled(model, np.array([index("torso_front")]), ("scarf",), joints, names)
    across = sheet_bound.across_regions(binding, model_ends, faces, ends)
    return [*found, across[1]]


def sheet_bound_skirt_hem():
    """[a coat's body (torso over the hips, its skirt under them) read 0 over its hem at the skirt's lowest edge all
    round, mm most; every cloth's stacked edge at least the cloth and built of denim's keys, its walls told one of the
    three ways; every fabric `tone` lays is the library's]."""
    from tools.characters.garments import fabrics
    index = sheet_bound.REGIONS.index
    body = tube(0.2, 0.4, 1.45)[0]
    regions = np.where(body[:, 1] < 0.9, index("skirt"), index("torso_front"))
    skin = tube(0.15, 0.9, 1.5)[0]
    over = sheet_bound.top_places(body, regions, skin, np.full(len(skin), index("torso_front")))[0]
    hem = np.abs(body[:, 1] - 0.4) < 1e-9
    built = all(fabric["stack"] >= fabric["cloth"] and set(fabric) == set(sheet_bound.FABRIC["denim"])
                and fabric["walls"] in ("height", "facing", "seen") for fabric in sheet_bound.FABRIC.values())
    return [round(float(np.abs(over[hem]).max()) * 1000, 1), built, set(sheet_bound.TONED) <= set(fabrics.FABRICS)]


@pytest.mark.parametrize("case, made_value, wanted", [
    ("each painted pupil is found on the face", pupils_found, [True, True]),
    ("a drawn garment's points moved together read their neighbours a chunk at a time as all at once",
     moved_in_chunks, [True, 0.004]),
    ("the eyeball sits behind its lid margins, its cornea just behind their rim", behind_lids, [True, True]),
    ("the painted floor inside the ball is removed, nothing outside the opening is", floor_removed, [True, True]),
    ("the floor beside the ball is pushed straight back into the socket's shade, the lids stay", floor_pushed_lids_kept,
     [True, True, True, True]),
    ("the wet line runs on the lids' inner rims round both eyes", wet_line_on_rims, [True, True, True]),
    ("both eyes gaze at one point straight ahead", gaze_agrees, True),
    ("a brown iris is read off the photo", lambda: iris_read((0.36, 0.2, 0.12)), True),
    ("a grey-blue iris is read off the photo", lambda: iris_read((0.4, 0.47, 0.52)), True),
    ("a lid margin is read steep or gentle, past a bump on the floor, and never on a curved floor", margins_read,
     [6, 9, 8, None]),
    ("an eye with no lid over or under it is refused", lidless_refused, "refused"),
    ("the hair's labels cover the painted top and nothing else", lambda: bool(labels_hold()[0]), True),
    ("the scalp closes the hair's hole under its shell, flush with the skin", lambda: bool(scalp_closes()[0]), True),
    ("no scalp stands in front of the face where a mouth opening meets nothing", scalp_off_face_openings, 0),
    ("the strands root on the scalp, stay out of the head and reach into the shell",
     aside(lambda: bool(strands_fill()[0])), True),
    ("the hair's skin is laid onto the scalp at the hole's edge, no lip standing", lambda: skin_laid() < 0.002, True),
    ("a strand's layer runs from the scalp's side to the shell's outer surface", shell_layers, (True, True)),
    ("the shell's grooves and paint streaks are read as its flow", groove_and_streak, (True, True)),
    ("the photo's straight hair reads straight, its waves their size", aside(photo_waves), (True, True)),
    ("the roots fade in over the hairline, none on the chin, the beard fades down the neck", roots_and_beard_fade,
     (True, True, True)),
    ("the neck's back under a bob meets the scalp's foot behind it", neck_meets_nape, -0.0792),
    ("the neck closes the hole the hair left in the jaw's corner at the skin's height", neck_closes_jaw, 1.0),
    ("the neck runs all round under the jaw's skin, whichever side the swap gives the head", neck_under_jaw, 1.0),
    ("the scalp meets the jaw's corner standing out under the ear, never an ear", scalp_holds_jaw, (True, True)),
    ("a darker hair gets more melanin, a warm one its hue's redness, a grey head the white share, melanin and redness "
     "whose swatch shows its colour and spread", aside(lambda: bool(fibre_fitted()[0])), True),
    ("the photo's hair holds a silver bob as light as its backdrop and little else",
     lambda: (lambda found: (found[0] > 0.9, found[1] < 0.05))(silver_hair_read()), (True, True)),
    ("a hair-white bit on the forehead the clothes' colour claims is hair, the dark brows there never",
     white_bits_kept_as_hair, (1, 1.0, 0.0)),
    ("under a fringe no roots on the forehead under the hairline table, beside it and over it the paint's; with no "
     "fringe the paint's", forehead_roots,
     ((0.0, 1.0, 1.0), (1.0, 1.0, 1.0))),
    ("a swapped head's similarity is found exactly, a turn never a mirror",
     lambda: (similarity_found()[0] < 1e-9, similarity_found()[1]), (True, 1.0)),
    ("a swapped head's two-way ICP lands within a millimetre", lambda: icp_found() < 1e-3, True),
    ("the head's scale is read between the scan's steps", scale_scanned, 0.257),
    ("the seam's weight is all body at the cut, none at the band's top", seam_weights, [1.0, 0.5, 0.0]),
    ("a UV triangle's texels are those inside it", lambda: (0.5 <= texel_share()[0] < 0.56, texel_share()[1]),
     (True, True)),
    ("the head-to-body matrix moves a glTF point as Blender's moves it", lambda: frames_agree() < 1e-12, True),
    ("the close-up photo is registered onto the model's front from a start off by pixels and scale",
     aside(lambda: skin_registered()[0]), True),
    ("the photo's shading and gloss are taken off, plain skin kept", skin_light_off, [True, True, True]),
    ("plain skin between a brow and the lashes is no highlight, a cheek's highlight still is", skin_matte_beside_brows,
     [True, True]),
    ("a socket the photo shades deeper than the fit is lifted to the open skin, a stain on open skin kept dark",
     skin_socket_shade_off, [True, True]),
    ("under the hood's depth the head keeps its neck alone, its own collar front and side given to the body",
     hood_kept, [True, True, False, False, True, False, False]),
    ("the garment under the jacket may show round the neck (a hood) off the arms, not behind the chest",
     cloth_shirt_round_neck, [True, False, False, True]),
    ("the jeans' points ride no arm, a point a laid hand shares keeps its hand weights",
     cloth_jeans_off_arms, [0.0, 0.5, 1.0, 0.0]),
    ("a jacket piece wholly round the neck inside the hood is the hood's, a collar reaching down stays the jacket's",
     cloth_hood_inside, ["shirt", "jacket"]),
    ("an arm's face under the jacket's hem before a thigh is the trousers, a hand held out beside it is not",
     cloth_fused_to_leg, [True, False, False]),
    ("a beard grows as dense as its style reads off the close-up", beard_density_read, 0.5),
    ("a beard thins out to its cheek's edge, its chin longer and greyer, its moustache turned out", beard_shaped,
     (True, [0.012, 0.007], [0.25, 0.05], True, True)),
    ("a beard's colour is its dense hairs', never the skin between them, and its hairs are full a few mm in from "
     "its edge", beard_hairs_read, (True, [0.0045, 0.007])),
    ("a trimmed beard's skin is laid smooth but never the lips nor its chin shrunk, its grey reaches under the "
     "mouth's corners, its grey hairs thicker and its moustache's finer", beard_trimmed,
     (0.0, True, [0.3, 0.05], True, True)),
    ("the skin under a beard is one even shade of the face's own tone where the photo is not worn, a bare place, the "
     "lips and the photo's own beard keep their paint",
     under_beard_even, (0.0, True, True, True, True, [0.0, 1.0])),
    ("a face no kind's place allows takes the nearest paint's kind, never the head", cloth_nowhere_kind,
     ["jeans", "jeans", "jeans"]),
    ("under a hood open in front (a hoodie's) the head keeps its whole front, chin and beard, down to the cut",
     lambda: hood_kept(open_front=True), [True, True, True, False, True, False, True]),
    ("still_rig's fan across the cut's loop, one out over it and a collar's whole are found, the neck and an "
     "armpit's fan are kept", neck_fans_found, [48, 0, 0, 1, 26]),
    ("the Head's share on the neck under the cut moves down the neck chain by height, eased out over the cut",
     neck_off_the_head, [[0.6, 0.4, 0.0, 0.0], [0.0, 0.583, 0.167, 0.25], [0.0, 0.0, 0.0, 1.0], [0.0, 0.0, 0.0, 1.0],
                         [1.0, 0.0, 0.0, 0.0]]),
    ("the head's open edge at the cut is hung with a skirt down and in, facing out", head_edge_skirted,
     [48, -0.013, 0.045, 1.0]),
    ("the neck reads the photo's skin over the lower face, the skirt lands on the body's neck within reach, the "
     "neck is cut level", skirt_landed_neck_level, [[True, False, False, False], 12, True, True, True]),
    ("the body's own collar over the cut is released, the head's neck and the body under not; the hair read on it",
     neck_roles_read, [True, False, False, True, False]),
    ("the body's own faces round the neck take their kind by paint, its old hair and the rest stay the head",
     cloth_neck_released, ["jacket", "head", "skin", "head", "jacket"]),
    ("the body's old hair round the neck is painted over as the kind it lies on, its own points weighted as it",
     old_hair_painted_over, (["jacket", "skin", "head"], [False, True, False, True, False], 0)),
    ("the old hair's own texels wear the garment's paint at their nearest points, sage only, however small",
     old_hair_repainted, [True, True, True, True]),
    ("a hollow the model shuts reads shut, the photo's darker, warmer light in it divided out", skin_hollow_light_off,
     [True, True]),
    ("the photo's fringe and lid openings are kept off, its brows and moustache kept; the model's painted fringe "
     "wears no photo, its beard's middle may; the share rises from its outer edge", skin_photo_kept_off, [True] * 6),
    ("a bearded man's photo beard share holds his hairs, the hood's folds never, a shaded cheek is no beard; "
     "his model's painted cheeks are no head hair", skin_photo_beard_worn, [True] * 4),
    ("his photo's beard is SAM 3's instances on the face's beard places, written and read back as runs, within the "
     "jaw line; no beard read is refused", skin_photo_beard_read, [True] * 5),
    ("a point wears the photo only facing forward, on the front, in the photo's face, clear of the eye; the T-zone "
     "holds the nose", skin_shares, [True] * 7),
    ("the photo's iris is unrolled onto the eyeball: its pupil's share read, the catchlight gone, the white outside",
     iris_unrolled, [True, True, True]),
    ("the paint's dark baked shade is lifted to the skin round it, plain skin and hair left",
     paint_lifted, [True, True, True]),
    ("a painted brow wearing the photo is skin, one not wearing it keeps its own material", skin_wears_photo,
     [True, True]),
    ("a point on a steep side is on the front, one behind it is not", steep_point_seen, [True, False]),
    ("the paint on the skin gets the photo skin's colour and spread, the hair keeps its paint", paint_toned,
     [True, True, True]),
    ("a hidden layer never comes through the lid the move pulls forward", layers_kept, [True, True, True]),
    ("the lids' triangles split in four and closed round them with no crack", split_closed, [True, True, True]),
    ("the photo's opening is read round each eye and held inside the ball", photo_opening, [True] * 4),
    ("the lids moved onto the photo's opening, thin over the eye and never inside it", aside(lids_reshaped),
     [True, True, True]),
    ("upper lashes rise from the margin, lower ones fall, all leaving forward", lashes_grown, [True] * 6),
    ("a photo with dense lashes gets the full lashes, one with a few gets fewer", lashes_by_photo, [True, True]),
    ("a lash rooted over a hole in the head's front takes the skin beside it, none near it is refused",
     lashes_over_hole, [True, True]),
    ("the brow's hairs grow where the photo's brow is dark, lying on the skin", brows_follow_photo, [True, True]),
    ("the painted brow is painted over with the skin round it", brow_painted_over, [True, True]),
    ("a garment's kinds follow the paint: a fleck or stray faces join the piece round them", cloth_kinds_settled, 0),
    ("the jeans ride the skin a waistband's width under their top, measured over the cloth", cloth_waistband,
     [True, True]),
    ("a walk's repeated last frame is dropped and its travel carried on cycle after cycle", cloth_walk_tiled,
     [4, 0.3, 1, 0.6]),
    ("the body under the clothes is pushed in to the margin under a close shell, never under a far one",
     cloth_body_pushed, [round(cloth.MARGIN_M - 0.005, 3), 0.0]),
    ("a garment's sim mesh is laid over the body onto its inner wall: one piece, its two ends its only rims, manifold, "
     "the sliver and the speck gone", cloth_tube_laid, [2, 1, 2, True]),
    ("a remeshed needle is collapsed and a bow tie split into two fans", cloth_mesh_mended,
     [True, True, 6, [0, 1, 2, 3, 4, 5]]),
    ("a point takes one sliver collapse a round, as either end", cloth_mesh_collapsed_once, [0]),
    ("a sliver collapse never folds two faces onto each other and opens a hole", cloth_mesh_never_folded,
     [[8], True]),
    ("a sliver collapse never turns a face over onto its neighbours", cloth_mesh_kept_upright, [0]),
    ("a face the remesher turned over is laid back, nothing else moved", cloth_mesh_unfolded, [6, 0, True, 0]),
    ("a corner within the self contact margin of its edge is flipped off it, nothing else changed", cloth_mesh_caps_flipped,
     [1.7, True, True, 3]),
    ("a corner within the self contact margin of its own rim edge is lifted off it, the start where it is no cap and "
     "nothing else moved", lambda: cloth_mesh_rim_caps_cleared(0.0108, (0.009, 0.02)), [1, 0, 5, 6, 0.0, 3.75, True]),
    ("a rim cap whose lift would leave a short edge or a cap is laid onto the rim, its face dropped",
     lambda: cloth_mesh_rim_caps_cleared(0.0108, (0.0108, 0.0062)), [1, 0, 4, 6, 0.0, 0.0, True]),
    ("a rim cap whose lay would leave a short edge as well has its face dropped, nothing moved",
     lambda: cloth_mesh_rim_caps_cleared(0.0032, (0.0035, 0.0062)), [1, 0, 4, 6, 0.0, 2.2, True]),
    ("a rim cap no lift, lay or opening leaves clean is merged into its rim edge's nearer end, every shape renumbered "
     "alike", cloth_mesh_rim_cap_merged, [[2, 1], [0, 0], 6, 7, True, 0.0]),
    ("the drawn surface rides its sim mesh exactly at rest and rigidly when it moves; a piece hung by nothing rides "
     "whole; its own normals turn with its skinning", cloth_drawn_rides, [True, True, 1, True, True, True]),
    ("a face hanging from a leg is jacket only above a long coat's hem, never a hand's under its wrist",
     cloth_jacket_off_legs, [[True, False, False], [True, True, False, False]]),
    ("a laid hand's wrist painted like the jacket is skin, the sleeve stays jacket", cloth_laid_hands_skin,
     [True, True]),
    ("a long coat's hem is read from the outside, under the trousers it hangs over", cloth_hem_found, [0.6, True]),
    ("a scarf standing forward of the shirt in the open front is its own garment; one depth is no scarf",
     cloth_scarf_split, [True, True, True]),
    ("a long coat under the hip joints hangs from both thighs and the pelvis as a skirt; its cuff, its top and a "
     "short jacket keep their own; a hand on it eases it in", cloth_skirted,
     [0.6, True, [0.0, 0.0, 1.0], True, True, True, True, 0.135]),
    ("a garment's seam to a skinned kind takes none of the cloth's move, eased in over SEAM_EASE_M", seam_held_to_shoe,
     [0.0, 0.33, 1.0]),
    ("the jeans' weights are smoothed over their own surface, their seams to other kinds kept",
     jeans_weights_smoothed, [True, True, True]),
    ("a jeans hem resting on a shoe takes the foot's weights, the leg above keeps the shin's", hem_turns_with_shoe,
     [0.667, 0.0, True]),
    ("a remeshed edge under a third of the mesh's edge is collapsed", cloth_short_edge_collapsed, [True, True]),
    ("a face's paint is read at its own row of the picture, glTF's v running down", cloth_paint_read_from_top, True),
    ("the body under the clothes wears the person's own shirt and trousers", cloth_under_coloured, [True, True, True]),
    ("the paint is toned toward the photo garment by garment: the jacket's sage, the boots' brown under trousers "
     "painted as black, the folds kept", colour_toned, [True] * 4),
    ("the body is never toned: hair and a face painted half skin, half dark keep their paint, the jacket is toned",
     colour_body_kept, [True] * 4),
    ("a swapped model's head and body pictures are each toned through their own UVs and kept at their own size",
     colour_two_parts, [[(128, 64), (256, 128)], [True, True]]),
    ("a seen texel takes the clusters of the photo's place it lies on: a shaded scarf is lifted with the scarf, the "
     "hair and a neck on a turtleneck keep their paint; a point behind the front one or seen edge on is on no place",
     colour_placed, [True, True, True, [7, 7, 7, -1, -1], [[True, False], [False, False]]]),
    ("tethered cloth: riding points on their targets, every point within its tether, never deeper than its target, "
     "the loose cloth swinging, the edges held", aside(tether_curtain), [True] * 5),
    ("tethered cloth feels only the gravity its turn adds to its rest hang", tether_gravity, [0.0, 13.87, 19.62]),
    ("a point is inside the body only where all its nearest body points' planes say so",
     lambda: (lambda found: (found[0] <= 5, found[1] <= 0.03 * found[2]))(tether_inside_read()), (True, True)),
    ("the hair step's removed triangles are read back from the faces it kept", person_hair_removed, [1, 7, 8, 30]),
    ("head.glb wears the skin step's sRGB paint as it is, never encoded again",
     lambda: np.asarray(head.paint_picture(np.full((2, 2, 3), 0.5)))[0, 0].tolist(), [128, 128, 128]),
    ("the whole person's stills are drawn undenoised at 1024 samples, its walking film denoised at 64",
     person_still_settings, [1024, 64, [False, True]]),
    ("a body thinned and stood by a turn, a scale and a shift is framed again onto the rig", person_framed,
     [True, True]),
    ("the chin is the lowest slice standing forward of the throat, a shoulder off the face's column never",
     chin_read, [0.02, "refused"]),
    ("the cut lies under the chin read off the swapped head, never through it", chin_cut,
     [0.1425, 0.06, 0.1425, True, False, 0.06, True, "refused", "refused"]),
    ("under a hood's depth the jaw's corner within the face's reach stays the head's, the body keeping its own",
     jaw_corner_kept, [True, False, False, False]),
    ("a head path that doubles back is laid along the body path in order, on the path", seam_order, [False, True, 0.0]),
    ("a ragged two-walled band is laid onto the body's cut edge with no fold", seam_band, [0, True, True]),
    ("a head loop under the jaw is laid all round the body's closed loop", seam_loop, [1.0, True, True]),
    ("a scarf rides from where it meets anything over the chest, a turtleneck's collar too",
     cloth_scarf_rides_round_neck, [True, True]),
    ("the body's neck under the cut takes the photo's skin the head wears, whole under the cut, eased out, its "
     "blotches never widened, the head's stubble carried down, a scarf never skin", neck_toned,
     [True, True, [0.0, 0.5, 1.0, 1.0, 0.5, 0.0], [True, False, False, True], [0.4, 0.0], [True, True]]),
    ("strands hanging through a garment lie on and over it on their roots' side, their steps kept, the rest untouched",
     hair_over_plate, [5, True, True, True, True]),
    ("strands never pass through the bare skin: laid over it on their side from their second point, those rooted at "
     "it or beside it unmoved", hair_off_skin, [1, True, True, True]),
    ("the nose's base is where the face's middle stops receding under the tip, at any nose's size", nose_base_read,
     [0.012, 0.015]),
    ("a beard strand rooted at the nose is dropped, one growing into it ends before it", beard_off_nose,
     [[False, True, True], True, True]),
    ("a beard may lie on the cheek in front of the ears, never on an earlobe", beard_before_ears, [True, False]),
    ("a beard roots on the jaw's underside down to the photo's neckline, never on the neck's front", beard_under_jaw,
     [10.0, True, True, [True, False, False]]),
    ("a beard's underside lies under the photo's jaw line, never on the lips that face down over it", beard_off_lips,
     [[-39.5, -39.5, -39.5, -39.5, -39.5, 0.0], [False, True, True]]),
    ("a beard strand is moved onto the skin along its root's way, never to a flap beside it; one meeting no skin, or "
     "skin edge-on, is dropped", beard_rooted_along, [[True, False, True, False], True, True, True]),
    ("the refine pulls a body point to the nearest surface that pulls, past a nearer garment that only bounds",
     refine_pulls_past_bounds, ["tee", 0.3, 0]),
    ("a garment bounds only the body points facing as it does", refine_bound_faces, [True, False]),
    ("the model's normals face away from the skeleton and are their neighbours' mean", refine_normals,
     [True, True, False]),
    ("the model's face is read by its nose's tip and its forehead's and mouth's depth", refine_face,
     [1.55, 1.59, 1.52]),
    ("a body point the model's skin or a close garment does not pull keeps the read's place, a tee's 0.7 of it",
     refine_read_holds, [[0.0, 0.7, 0.0, 0.0, 1.0], 1.7]),
    ("a hand's fingers and a foot's toes are not bounded, the legs, arms and trunk are", refine_joints_named,
     [True, True, False, False, False]),
    ("a keypoint rides its nearest joint as the joint turns", refine_keypoint_rides, [True, 1]),
    ("the model stands where the refine placed it", model_placed_by_matrix, True),
    ("SOMA's head refined stays closed, its surface kept, its weights and places carried", soma_head_refined,
     [True, True, True, True]),
    ("the closest place on a triangle is found in each of its regions", closest_on_faces, True),
    ("a lid margin is met point by point at its turn round the opening", margin_matched, [True] * 5),
    ("the eye bag hugs the ball behind its rim, the mouth bag is drawn in behind its", socket_behind_ball,
     [True, True, True]),
    ("the head's paint is its share over SOMA's band, never on hair over bare skin, eased in from the hair's edge",
     neck_paint_faded, [0.0, 0.5, 1.0, 0.0, 0.5]),
    ("the photo's neck is read under the eyes by the pupils' distance", neck_read_off_photo, True),
    ("the photo's neck is read on its skin only, the cheeks' where cloth covers it", neck_skin_only, [True, True]),
    ("a full-person label the fit does not know is refused", unknown_label_refused, True),
    ("the head model's face is laid at the asked pitch, its way across and middle kept", head_pitch_laid,
     [[-4.25, -4.25, -4.25], True]),
    ("the head model's face is laid level at the rest, never at the trimmed ICP's pitch", head_laid_level, 0.0),
    ("the clips' trunk, neck and head play as turns from their standing frame laid on the bind", body_clips_on_rest,
     [[-3.0], [-3.0, 2.0, -8.0], True]),
    ("the walk's Head looks ahead on average, its bob kept; a clip with work in front keeps its look",
     walk_gaze_levelled, [[10.0, 0.0, -10.0], True, True]),
    ("SOMA's lid rims land on the fitted margins at their turn, both lips on the fitted seam, nose and menton the face's",
     face_marks_placed, [True, True, True, True]),
    ("the head is bared as the hair step left it: its hair off, its moved points, its scalp and neck tube",
     bared_found, [[1], 0.21, [0.0, 2.0, 0.048], [[0.0, 1.0, 0.0], [0.0, 0.2, 0.0]], [0.8, 0.6, 0.5], True,
                  [[0.0, 1.0, 0.0], [0.1, 1.0, 0.0]]]),
    ("a body point reading the scalp with no strand's root near it reads skin", rootless_found, [False, True, False]),
    ("unseen skin near a bared head's scalp wears the seen skin's colour, by how near", unseen_toned_by_scalp,
     [0.55, 0.3, 0.3, 0.3]),
    ("a strand's cast meets the cloth the tree says", cast_by_tree, [[True, False], [0.0, 0.0, 1.0], [0.0, 0.0, -1.0]]),
    ("a beardless hairline is drawn where the smoothed hair crosses a half", hairline_evened,
     [[0] * 10 + [1] * 11, 1.0, 0.0]),
    ("a bared head's hairline is its scalp's: a scalp or leftover read on the skin's side wears skin, no relief",
     hairline_drawn_bared, [[0] * 10 + [1] * 11, [0.0, 0.0, 0.0], [0.0, 0.0, 0.003]]),
    ("grey hair is kept in the head's piece, a grey hood is not", grey_hair_kept, [True, True]),
    ("no hair paint is kept under a woman's mouth in front of her ears; a bearded man's is", jaw_kept_bare,
     [[True, False, False], [False, False, False]]),
    ("a beardless head's hair facing down takes the hair's own shaded colour", hair_underside_shaded,
     [True, True, True]),
    ("the paint's texels are found in their faces on the texture places", texels_found, [True] * 4),
    ("a texel reads the head along its normal, never its closest place", read_along_normal, [True, [True, False]]),
    ("a query its nearest triangles all turn from reads an agreeing one further off, or the closest any way",
     closest_never_lost, [True, 0.001, 1.0]),
    ("an ear's fold the skin step missed wears the ear's skin and is no hair; one in the beard's room keeps its own",
     ear_folds_filled, [True, False, 0.0, 1.0]),
    ("the relief's low pass counts only the head's points", relief_low_masked, 2.0),
    ("a cheek the photo did not see wears its mirror image's beard, a seen bare cheek and a seen beard their own",
     beard_mirrored_unseen, [1.0, 0.0, 1.0]),
    ("a pale blot in the beard takes the beard's colour, a darker hair kept; no beard out of its zone", beard_evened,
     [0.2, 0.5, 0.05, 1.0, 0.0, 0.0]),
    ("a worn garment's push is carried over its cloth smoothly and fades out round it", worn_spread,
     [True, True, True]),
    ("faces wound against a neighbour are found to be cut", worn_one_sided, [[0, 1], []]),
    ("a garment's paint is toned onto the photo's median, its pattern kept", worn_toned, [True, True, 2.0]),
    ("an arm turned out at the shoulder carries its hand round, the other arm kept", worn_arm_turned, [10.0, True]),
    ("the run's keys the drawing reads are the rest, the stride on the last walk and the film after the first",
     worn_frames, [1.0, 5.0, [4.0, 5.0], 12.0, True, True, True, 0.0, 0.0, 3.0, [2.0], [5.0, 6.0], False]),
    ("a sleeve longer than the body's arm ends just past the wrist, its armhole kept", worn_sleeve_shortened,
     [0.76, True, True, [0.1, 0.01]]),
    ("a short sleeve stays as it is, a long one is drawn to the wrist", worn_sleeve_short, [True, "short", 0.76]),
    ("a trouser leg standing out of the body's leg is moved onto it under the knee", worn_legs_centred,
     [0.1, -0.02, True, ["Left", "Right"]]),
    ("wide trouser legs centred onto close legs keep apart at the middle", worn_legs_apart, 0.015),
    ("a trouser leg's deep fold under the knee is filled out, its round side kept", worn_legs_rounded,
     [True, True, True]),
    ("a grey paint is toned by a shift, a speck in it never made a bright colour", worn_grey_toned,
     [[3.0, 9.0], True]),
    ("a slit the sim opened is welded shut, a whole sheet left alone", worn_slits_welded, [True, True, 0]),
    ("a sleeve's arm pose is read off the sleeve alone, never a side panel beside it", worn_sleeve_pose,
     [-10.0, True]),
    ("a drawn face spanning a sleeve's cut in the sim is taken off, none over smooth weights", worn_across_cut,
     [True, 0]),
    ("a paint's chroma spread is never wider than the photo's", worn_chroma_narrowed, [True, True]),
    ("a paint's hue patches the photo lacks are narrowed, a plaid's hues kept", worn_hue_narrowed, [True, True]),
    ("a piece cut out by its labels leaves out faces painted as another garment", worn_piece_painted, [20, 160]),
    ("a scarf band lies on what is under it by its most standing point, its end hangs from the bust",
     scarf_laid_and_hung, [4.0, True]),
    ("a scarf band's paint is read smoothly along it and keeps its own colour at its rim, not copied across it",
     scarf_paint_read, [0.0, 0, 3]),
    ("garments are layered each under the next, or under every one over it; only a hood lies out over it",
     worn_layer_pairs, [["trousers<rollneck", "rollneck<scarf", "scarf<coat"],
                        ["trousers<rollneck", "rollneck<scarf", "scarf<coat", "trousers<scarf", "rollneck<coat",
                         "trousers<coat"], True, False]),
    ("a garment's sim mesh is one closed shell's outer side: no rim along a slit in the model", worn_closed_shell,
     [1, 1]),
    ("a garment's closed shell is laid on a grid fixed in the body's frame, whatever lies lowest beside it",
     worn_shell_grid_fixed, True),
    ("a hidden garment's hem inside a garment worn between it and its outer is tucked, never judged against the outer's",
     layered_tucked, [True, False, False]),
    ("an inner garment covered by the outer one is held by the outer one's weights, past it by its own",
     worn_under_hold, [[0.0, 1.0], [1.0, 0.0], True, [1.0, 0.0]]),
    ("a worn garment's drawn depth is read off its model's inner wall, a lining's too", worn_drawn_depth,
     [True, True, True]),
    ("a shortened sleeve's cuff band moves whole with its end", worn_cuff_whole, [0.76, True, True]),
    ("a drawn model is moved out by its sim's drawn depth", worn_drawn_out, [[0.003, 0.008], True]),
    ("a drawn model takes its sim's fit move and weights at its place", worn_drawing, [0.01, 0.01, [1.0, 0.0]]),
    ("a garment drawn as its run's sheet keeps the sim's keys alone, a flat photo colour and the run's own pose",
     worn_sheet_drawn, [["outer", "outer_share", "rounds", "sim_faces", "sim_rest", "sim_weights"],
                        [0.184, 0.184, 0.184], True, 12.0, True]),
    ("a pattern route's run is drawn as its own sheets in the library fabrics on their panels' flat places",
     worn_pattern_drawn, [["fabric_flat_m", "rounds", "sim_faces", "sim_rest", "sim_weights"], [0.2, 0.3], True,
                          [0.871, 0.871, 0.871], "fabric_tee", None, 1, 1, True]),
    ("a pattern route's garment wears the construction marks its outfit names, laid out of its drawn cloth",
     worn_pattern_marked, [["faces", "finish", "st"], ["mark_stitch", "mark_pocket"], True, True, True, True, False]),
    ("a quilted pattern sheet stands its loft out between the photo's stitch lines, eased to them and its edges, and "
     "rides its sheet closed", worn_quilted, [0.0, 16.2, 10.37, True, True, True, 0]),
    ("a quilted sheet's loft is laid on a smooth surface over its drape's triangles, not on their flat faces",
     worn_loft_smooth, [10, 5.0]),
    ("a puffer's taffeta shell is an even plain weave: no end's shade, slubs or twill line across its tile",
     taffeta_even, [0.0, 0.0, 0.0]),
    ("a quilted sheet's loft is cut no finer than its profile needs, its points a m2 bounded", worn_loft_dense,
     [74, True]),
    ("a zip runs up a front's open edge alone, its teeth at the edge, its pull hanging from her left front's foot",
     worn_zipped, [1, [0.0], [1.0, 0.02], 1, -3.0]),
    ("an inner garment's cloth takes the outer one's offset by how near it lies", worn_outer_followed,
     [1.0, 0.5, 0.0]),
    ("a dark speck in the paint is lifted, a check's line kept", worn_specks_lifted, [0.5, 0.1, 0.5]),
    ("skin under a garment is left undrawn, beside the bare skin and past the garment it is drawn", worn_skin_covered,
     [True, False, False, False]),
    ("a hood lies out over the garment over it from its own fold round the neck less 2 cm, its foot and drape under "
     "that inside it", worn_over_collar, [0.0, 0.05, -0.01]),
    ("a worn garment's sim keeps its cloth and drops a small loose piece", worn_main_cloth, [49, 72, 48]),
    ("a worn garment is held as the cloth code holds it: short at the yoke, longer down the cloth", worn_held,
     [0.015, 0.025, 0.03, True]),
    ("a trouser hem is laid where the full-person model wears it, scaled by the legs' lengths", worn_hem_target,
     [0.05, 0.075, {"Left": 0.12, "Right": 0.15}, {}]),
    ("a trouser leg holed round its ankle ends over the holes", worn_legs_ended,
     [{"Left": 0.1, "Right": 0.1}, 0.1, 2, True]),
    ("a trouser hem is raised to where the leg goes over the drawn shoe", worn_hems_over_shoes,
     [True, {"Left": 0.02, "Right": 0.02}, ({"Left": 0.02}, {})]),
    ("a trouser leg cut at a boot's top is let down round the shoe, never into it", layered_legs_let_down,
     [[6.5, 6.5], True, 2.0, 6.5, True]),
    ("a trouser leg's length comes out between the hip and over the knee, the lower leg moved up whole",
     worn_legs_lengthened, [0.03, True, True, True, [-0.05, 0.03]]),
    ("a hem run into a drawn shoe is laid onto it the short way, never down through its sole", worn_hem_on_shoe,
     [True, True, 0]),
    ("sheets born apart for the fit: each laid over the one under it, a hood over them all, over its own skin",
     worn_born_apart, [0.0145, 0.0245, True, True]),
    ("a sheet's standoff is half its fabric, a puffer's loft over it; an inner wall through the outer sheet is not "
     "trusted; the fit's body wears the shoes", worn_fit_inputs,
     [0.00035, 0.002015, [False, True, True, True], True, 6, [[0, 1, 2], [3, 5, 4]], [False, True, True, True],
      ["tee_start"]]),
    ("a garment has sleeves only where both arms are in it", worn_sleeved, [True, False, False]),
    ("trousers are held at their waistband, longer down the legs", worn_held_trousers, [0.015, 0.03]),
    ("a shoe model is laid toe ahead, heel back, at its length, its sole at nought", shoes_laid, [0.3, 0.0, True]),
    ("a drawn shoe point is skinned to its four heaviest joints, its shares summing to one", shoes_skinned,
     [[0, 1, 2, 3], [1.0, 1.0], 2]),
    ("a shoe fitted under the floor is raised onto it, one over it stays", shoes_lifted, [0.01, 0.0, 0.0, 0.01]),
    ("a drawn shoe in the run's body moves with its foot, both shoes' faces on their own points", shoes_in_body,
     [[0.1, 0.0, 0.0], 0.0, True, 3]),
    ("a picture's camera is found from the garment's silhouette", aside(projected_camera_fitted), [True, True]),
    ("the clean check laid on unseen texels takes the phase the seen texels show", projected_phase_found, [0.5, 0.25]),
    ("a paint laid from the garment's own pictures is toned at contrast 1, any other up to 2", projected_toned_flat,
     [1.0, 2.0]),
    ("a hand's fingers bend toward its palm, the little finger furthest, its palm unmoved", hands_curled,
     [-1.0, True, True, 0.0]),
    ("every finger stands bent at every knuckle, the index at least 20 degrees from a knuckle bent back, the thumb "
     "turned toward the index", hands_relaxed, [True, True, True]),
    ("a finger's end bone reads its nail's place along it and which way it faces", hands_fielded,
     [[0.5, 1.0], [0.5, -1.0]]),
    ("each upper arm of the mannequin stands 45 degrees from straight down, whatever its bind", mannequin_arms,
     [45.0, 45.0]),
    ("a sleeve standing apart passes the gap gates, a boxy side parting at its own line too, a webbed one fails",
     mannequin_gap_gated,
     [True, True, False]),
    ("a 45-degree sleeve is read at 45 degrees and its length", mannequin_sleeve_read, [[45, 0.6], [45, 0.6]]),
    ("a long sleeve ends between the fit's goal past the wrist and the photo's, a short one at the photo's",
     mannequin_sleeve_fit, [True, False, False, True, False]),
    ("a hem or sleeve the photo hides under a garment worn over it is unseen and not gated, a seen one off still fails",
     mannequin_unseen, [["hem_m", "Left_sleeve_m", "Right_sleeve_m"], ["Left_sleeve_m", "Right_sleeve_m"], [], True,
                        False]),
    ("a dark garment's colour is read on its lit pixels, a wrong hue still fails", mannequin_lit_colour, [True, False]),
    ("a roll-neck's seen hem is gated against the photo's, not its old model's placed by eye",
     lambda: mannequin_photo_hem("rollneck"), [0.4, True]),
    ("a scarf's ends are gated against the photo's, a picture's 30 cm lower fails",
     lambda: mannequin_photo_hem("scarf"), [0.8, False]),
    ("a picture drawn off its mannequin's framing is laid back on it", aside(mannequin_registered), True),
    ("a model laid on the mannequin by its matrix lands as laid, its trunk's depth on the mannequin's",
     mannequin_placed, [True, 0.05]),
    ("the picture's wording dresses the mannequin and keeps it, never the person's A-pose", mannequin_worded,
     [True, False, True, False]),
    ("a dressed mannequin's magenta is keyed out, a glint on the garment and the garment kept", mannequin_keyed,
     [True, True, True, True]),
    ("a scarf drawn off its mannequin's framing is laid back by the whole dressed figure", aside(mannequin_scarf_laid),
     [True, False]),
    ("the close-up's side key and its nose's shadow come off the face, a mole, freckles and a red cheek kept",
     aside(face_delit), [True, True, True, True, True, True]),
    ("the light from above stays on the face, the light from one side comes off", delit_keeps_even, [True, True]),
    ("the ears never wear the photo, the cheek and the jaw under them do", ears_kept_off, [True] * 4),
    ("a head's paint lit from one side comes back even over its skin, its hair's paint untouched", paint_delit_even,
     [True, True, True]),
    ("a sewn garment's hood is its over and nothing else, its flat places in metres, a drape not its record's refused",
     patterned_sewn, [True, 0.08, True]),
    ("a panel wound into the skin is wound out, one wound out kept", patterned_wound, [True, True]),
    ("the panels lie in one atlas at one scale, none meeting another", patterned_atlas, [True, True, True]),
    ("a garment is laid outside the one under it, that one's hood outside it, the trunk unmoved", patterned_dressed,
     [0, True, True, True, True]),
    ("the model's paint, height and normal are baked onto the sheet's atlas, a model past the cage seen nowhere",
     patterned_baked, [True, True, 0.01, True, 0.0]),
    ("a sheet's shell is closed at the cloth's scale: a gap narrower than twice it is bridged", shell_closed_at_scale,
     [2, True, 1, True]),
    ("a sheet's kept faces are opened at the cloth's scale: a strip narrower than twice it goes", layered_kept_opened,
     [0, True, 1.0, False]),
    ("the walk's gate reads each frame's crossings between garments and its stretch", aside(layered_walked),
     [[False, True, False], 0, [1.0, 1.0, 1.1]]),
    ("a rest's point caught between two of its triangles is parted from both, the triangles moved off it too",
     layered_rest_parted, (3, 0)),
    ("a garment under the outermost is worn in on the pictured pose as it settled at the lead-in's end, carried back by "
     "the body's own skinning, never from a run that stopped before it; its drawn model stays bound on the rest it was "
     "made on, never on the shape it settled to", layered_worn_in,
     ([[1.01, 0.0, 0.0], [0.0, 0.0, 1.02]], True, [[1.03, 0.0, 0.0], [0.0, 0.0, 1.03]],
      [[1.03, 0.0, 0.0], [0.0, 0.0, 1.03]])),
    ("a worn-in garment is carried back by its skin's weights averaged over its own cloth, its neighbours kept "
     "neighbours", layered_carried_smoothed, 1.3),
    ("the walk's gate reads how far a hidden garment's hem stands over its outer's from where it settled through the clip, "
     "on their trunks, its rest never read", layered_hems_ordered,
     [{"outer": [0.05, 0.05, 0.05, -0.01]}, {"outer": [0.0, 0.0, 0.0, -0.06]}, {"outer": [0.05, 0.05, 0.05, -0.01]}]),
    ("the walk's gate reads the drawn hems, each sheet's moved by how far its drawn model hangs under it: a thin inner "
     "4.5 mm over a thick outer's finished hem is hidden, an inner whose drawn hem hangs under the outer's is not",
     layered_drawn_hems, ([[0.0115, True], [-0.0085, False]],
                          [["tee", "puffer"], ["hood", "jacket"]])),
    ("a garment round the neck is closed behind it, never across a front opening", aside(layered_closed_behind_neck),
     [True, False, 0, True, 0]),
    ("the walk's gate reads whether each garment's top stays where it stood, the body's bob aside", aside(layered_stays_on),
     [[0.0, 0.0, 0.05], [0.0, 0.0, 0.0], False, [0.0, 0.02, 0.05], True]),
    ("the walk's gate reads a top's sink from where it settled through the turn, and no crossings once one fails",
     aside(layered_lead_drops), [[0.0, 0.05, 0.0], False, True, False, [], [0.0, 0.0, 0.0], True, 2, [0.0, 0.0],
                                 False]),
    ("a sheet's top records how far it stands off what is under it and how much of it is held up",
     aside(layered_support),
     [[0.005, 1.0], [0.04, 0.0], [0.0137, 0.0]]),
    ("a sheet's rest keeps its own surfaces the run's contact apart, so contact never fights it",
     aside(layered_rest_apart), [882, 0, True, 1, 0]),
    ("an outer garment's sheet is made outside the sheet under it, only where it is", aside(layered_outer_over_inner),
     [True, 0, True, True, 0, True]),
    ("a garment's sheet keeps only its shell's outermost wall, never a lining inside it", aside(layered_lining_dropped),
     [1, True]),
    ("a pair of trousers' legs stay apart between the legs, never one tube round both", aside(layered_legs_apart),
     [1, 2, True, True, True]),
    ("a sleeve's cuff turned back over it is the one layer there, never the sleeve kept under it",
     aside(layered_cuff_over_sleeve), [0]),
    ("the innermost sheet starts outside the skin where its model is drawn inside it", aside(layered_waist_outside_skin),
     [1, True, True, True]),
    ("a sheet's rest never lies inside the body, its ease over the skin kept, no triangle of it collapsed",
     layered_rest_outside_skin, [True, True, True]),
    ("a hood lying out over the model worn over it is no layer under that one's sheet, nor closed under behind the "
     "neck", layered_hood_over_outer, [True, True, True, 0]),
    ("an outer garment's sheet ends at its top edge round the neck, under a hood rising out of its collar",
     layered_over_top, [0.017, 0.013, 0]),
    ("an outer garment's collar stands as its model stands it under a hood lying out over it, its sheet ending under "
     "the hood's foot", aside(layered_collar_stands_under_hood), [True, True, 0.26, True, 0.35]),
    ("a hood's room under the sheet worn over it reaches every corner of the faces left out with it",
     layered_hood_room_reaches_left_out_faces, [0.14, 0.25]),
    ("a top's model hangs from the bust: off the skin everywhere, its girth past the hang's slope within the skin's "
     "and a layer's room, off the skin under the bust, its back on the skin, its neighbours still neighbours", layered_hung_over_torso, [True, True, True, True, True]),
    ("a top's detail is bound from the hung model its sheet was made from, a lower garment's as drawn",
     sheet_bound_rest_hung, [True, True, True]),
    ("a top's model is cut where it lies inside the neck, its cut's edge on a clean line and finished as a neckline",
     layered_neck_cut, [0, True, [False, True]]),
    ("a top's neckline is cut down to one line round the neck, its step cut off and its edge read as a neckline",
     sheet_bound_neck_line_cut, [0, 4.1, 5.1, True, 0]),
    ("a sheet's rest keeps its start's edge lengths over its model's drawn folds", layered_rest_keeps_edges,
     [True, True]),
    ("a sheet given its cloth rests that cloth's drawn build under its model, so the drawn garment is its model's size",
     layered_rest_under_build, [9.5, True, True]),
    ("a sheet's rest is never laid into or through the body, wherever its model is drawn", layered_rest_not_through_body,
     [True, True]),
    ("a rest point still short is topped up straight away from its closest skin point", layered_topped_up_off_closest,
     [True, True, True]),
    ("a closed skin says inside or out itself: a point outside its fold is never topped up through it",
     layered_topped_up_off_folded_skin, [0.0, True]),
    ("a pair of trousers' slot under the crotch is closed between its lips, no other rim", layered_crotch_closed,
     [2, 1, True, True, True]),
    ("a lower garment's model is hemmed on the drawn shoes: nothing in a hull, near the floor or left hanging off the "
     "cut", layered_hemmed_on_shoes, [0, 0, [300, 300], 60.0, 40.0, [612, 0]]),
    ("an innermost sheet keeps no face near the floor, so a hem never drags under a shoe", layered_clear_of_floor,
     [[45.0, 40.0], 0, 551]),
    ("a sheet standing in a drawn shoe's hull is lifted straight up out of it, its edges kept", layered_out_of_shoes,
     [30, True, True, 1.07, 0, [33.0, 7.0], [270, 392]]),
    ("a lower garment is held at its top opening alone, near its rest on the moving skin", layered_waist_held,
     [True, False, 64, True, True, True]),
    ("a held band may stand no more than its slack under its skinned place, a free point or a yoke endlessly",
     layered_held_drop, [[5.0, 5.0, float("inf"), float("inf")], True]),
    ("a banded top is held at its hem alone, never at a sleeve's cuff, near its rest on the moving skin",
     layered_hem_held, [64, True, True, True]),
    ("an outer top is held at its shoulders' tops alone, never at the neck's sides, near its rest on the moving skin",
     layered_shoulder_held, [[True, False, False], 13.0, True]),
    ("a hood lying out over the garment made next is held where it lies, made here or worn in",
     layered_hoods_held, [[7.0, None, 15.0, 15.0], [1.0, 1.0], [None, None, 5.0, 5.0]]),
    ("a hood's front crossing is held where it lies, its V's rim and nothing far from it",
     layered_hood_front, [True, False, False, False]),
    ("a hold's held points ride the trunk: a hem never dropped by a flexed thigh, a yoke never lifted by a shrug",
     layered_trunk_held, [37.3, 0.0, 1.0, 1.0]),
    ("a held yoke keeps its skin's own weights to sink with the shoulders' tops", layered_yoke_sinks, [True, True]),
    ("a scarf is held at its wrap round the neck, its hanging ends free", layered_neck_held,
     [16, [float("inf"), float("inf")], True, True]),
    ("the run's body is led in from the pose the garments were pictured on", layered_led_in,
     [[45.0, 45.0], [22.5, 22.5], 11, True, True]),
    ("a garment's model is rebuilt at rest on its sheet and turns and moves with it", sheet_bound_carried,
     [True, True]),
    ("a point on the left leg never moves with the right leg's sheet", sheet_bound_left_leg, [True, True, 0, 0]),
    ("a point far off its sheet moves as its own mesh's bound points round it", sheet_bound_far_filled, [True, [4]]),
    ("a hem past its sheet's rim turns with the leg's bound rings above it", sheet_bound_far_turned, [0.0, True]),
    ("a point bound under its sheet never lies under it once the sheet folds", sheet_bound_kept_out, [True, True]),
    ("a garment's two walls are drawn a cloth's thickness apart and its leg's hem turned up one more",
     sheet_bound_cloth_thick, [True, 1.0, 1.0, True, [0.0, 2.5, 0.0], True]),
    ("a trousers' crotch drawn inside the body still gets its sheet, outside the skin", aside(layered_crotch_in_flesh),
     [12, True]),
    ("a jacket's shoulders drawn inside the body under a top still get its sheet, outside the top",
     layered_shoulder_in_flesh, [12, True]),
    ("a hoodie's hood is parted from its back and its shoulders' cloth laid under it on the yoke",
     aside(layered_hood_parted), [True, 1.0, 0, [True, False, False, False], True, 17]),
    ("a hood's parting that opens no lip, its inner wall a pocket in the kept side, parts nothing there",
     layered_hood_pocket, [1.0, 0, 0, [False, False, True]]),
    ("a point drawn inside the body is never far off its sheet by the flesh's depth", sheet_bound_far_in_flesh,
     [False, True]),
    ("a hem, a waistband and a seam stand their layers thick", sheet_bound_stacks,
     [[2.5, 2.5, 2.0, 0.0], [0.0, 0.0, 94.2]]),
    ("a garment's soft bumps are taken off its offset and its sheet, its folds and a leg's round kept",
     sheet_bound_relief_banded, [True, True, 0.0, 0.6]),
    ("a worn pair fades on its folds' narrow tops, seams and where it rubs, darker in its narrow creases only",
     sheet_bound_worn, [1.0, [1.0, -1.0, 0.0, 1.0, 0.0], [1.0, 0.0]]),
    ("a garment's outer wall is what nothing of it covers, never what lies highest", sheet_bound_walls_seen,
     [1.0, 0.5, "seen"]),
    ("denim seen from a photo's distance keeps its twill's diagonal and its slubs' streaks up each end",
     aside(sheet_bound_denim_twill_kept), [True, True]),
    ("a cloth's lines are read in their own direction and period, its statistics on its held pixels alone",
     denim_fit_read, [20, 2.0, True, True]),
    ("a person's denim is the library recipe's settings solved at once against the photo's statistics through the "
     "render's carry, never a tone or a gain", aside(denim_fit_solved), [True, True, True]),
    ("the library denim's face is washed in soft patches over warp and weft alike: no streak up the warp from a "
     "photo's distance, its twill kept close, its mean colour jeans9's", aside(sheet_bound_denim_washed),
     [True, True, True, True]),
    ("a pair of jeans' wash fades each thigh's front, never its sides, shins or back, nor a top",
     sheet_bound_washed, [[1.0, 0.01, 0.0, 0.0], 0.0]),
    ("a seam's sides are told apart", sheet_bound_seam_sides, [[15.7, -15.7], True]),
    ("a model is bound on its sheet as the run settled it where the run strained it, so it never stretches with it",
     sheet_bound_settled, [1.0, 0.0]),
    ("a model is bound on its sheet as the run settled it where the run opened a fold of it, so it is never torn "
     "between its layers", sheet_bound_fold_opened, [1.0, 0.0]),
    ("a garment's points are labelled by the dominant bone of their nearest skin", sheet_bound_labelled,
     ["left_leg", "right_leg", "pelvis"]),
    ("a torso's points are parted front and back, a shoulder's and an arm's their own", sheet_bound_torso_parted,
     ["torso_front", "torso_back", "left_shoulder", "left_sleeve"]),
    ("a sleeve hanging by the torso's side never moves with the side's sheet", sheet_bound_sleeve_by_side,
     [True, 0, {"torso_front + left_sleeve": 1}, {}]),
    ("a top's hems are read along its body and its arms, its neckline under its top", sheet_bound_top_edges,
     [0.0, 0.0, 0.0, False, True]),
    ("a thin cloth's walls are told apart by the way they face, however it is wound", sheet_bound_walls_facing,
     [True, True]),
    ("a puffer's quilting keeps its depth, nothing of it under the sheet", sheet_bound_quilt_kept,
     [4.4, 0.9, True, 3.4]),
    ("a puffer's small lumps are smoothed away along its channels, its channels kept", aside(sheet_bound_quilt_lumps_smoothed),
     [2.6, 0.61, 2.3, 0.05]),
    ("a cloth far under its sheet is bound from its place raised toward it, drawn smooth", aside(sheet_bound_deep_raised),
     [45.2, 0.5]),
    ("a cloth far under its sheet is raised onto its sheet's place, never drawn out through it beside a curve",
     aside(sheet_bound_raised_onto_sheet), [True, 7.7]),
    ("a puffer's own channels and lumps are taken off where the photo's tubes are drawn, nowhere else",
     sheet_bound_relief_flattened, [3.5, 0.2, True, True]),
    ("a tee's neckline is made round and never left inside the neck", sheet_bound_neck_rounded,
     [[[7.1, 8.3], [3.2, 3.6]], [37.6, 1.4], True]),
    ("a top's hang is one smooth move: its two walls keep their order, no face turned over, no step between "
     "neighbours", layered_hung_walls_kept, [True, 0, True]),
    ("an outer garment's sleeve ending past the wrist is drawn in to end just past it, its upper sleeve unmoved",
     sheet_bound_cuffs_drawn_in, [5.0, 1.0, 0.0, 0.5]),
    ("an outer garment's cuff marked gathered is drawn round the wrist, its upper sleeve and a cuff already close "
     "unmoved, none drawn under the skin", sheet_bound_cuffs_gathered, [7.0, 4.2, 3.1, 0.0, 0.0]),
    ("a model's sleeves hanging by its trunk are read at the pose they hold and laid onto the pictured pose's arms",
     surface_carry_sleeves_laid, [[-20.0, 0.0], [-20.0, 0.0], 4.5, 0]),
    ("a model part its sheet cannot carry (far under it on the skin, or past its rim inside the body) is laid on the "
     "sheet; a fold's valley off the skin is not", sheet_bound_uncarried_laid,
     [[True, False, False, False, False, True], [0.0, 0.25], [0.0, 0.25]]),
    ("an outer garment's model is lifted onto its wearer's shoulders, never into them, read past the neck",
     sheet_bound_seated, [3.0, 0.0, 9.0, [3.0, 1.33, 0.0]]),
    ("an outer garment's model is lifted by what its shoulders' tops ask, never by the arm's steep side",
     sheet_bound_seated_on_tops, [1.0, 4.0]),
    ("an outer garment's model is lifted by what its shoulders' tops ask, never by a point inside a shoulder's steep "
     "outer slope", sheet_bound_seated_off_slopes, [0.4, 1.0]),
    ("a garment is carried from one body onto another by their surfaces: a rigid move kept, the other leg never "
     "carrying, a skin registered onto another's surface", surface_carried,
     [[[-1.0, 10.0, 0.0], [1.0, 11.0, 0.0]], -1.0, [0.0, 0.0, 1.0], 200, True]),
    ("the neck is carried at its joints' height, its place across the neck kept, the head at its joints' place",
     joint_laid_kept, [[1.0, 0.0, 0.0], [0.0, 0.0, 0.0], [1.0, -3.0, 0.0]]),
    ("a garment model's slit that lets the eye through to the skin is closed and a wall pushed through the one over it "
     "laid back under, a crease's valley left as it is, its floor inside the skin or not", surface_carry_mended,
     [[31, 0], [0.0, 0.0, 0.0], [121, 0]]),
    ("a stub standing out of a garment model's face through a narrow neck is cut off and its place closed flat, a "
     "ridge and a stub off the cloth's edge left as they are", surface_carry_stub_cut, [[35.0, 0.0], 0.0, 0.0]),
    ("a carried garment's way off the skin scaled to its photo's girth, never into the skin, a point inside it kept, "
     "a two-walled sheet's walls kept in order and a sheet over two limbs scaled with no face turned over, a hidden "
     "one kept inside the one over it and a lone neck band's scale faded out under it", surface_carry_fitted,
     [175.0, 0.0, 107.2, {"girth_m.chest": 1.2686, "hem_m": 0.855}, ["girth_m.chest", "hem_m"], [1.5, 1.25, 1.0],
      [True, 0, 0.0, 0], ["depth_m.chest", "depth_m.hip", "depth_m.waist", "girth_m.chest", "girth_m.hip",
                          "girth_m.waist"]]),
    ("a carried top's yoke laid down on the shoulder it stands further off, by as much as that shoulder lay lower on "
     "the body it was placed on, never on a body with level shoulders", surface_carry_yoke_levelled,
     [9.0, [6.0, 6.0], 0, 0.0]),
    ("a seam's copies moved as one point, never apart", surface_carry_seam_welded, [7.45, 0.0]),
    ("a thinned wall's holes its cleaning opens closed, its openings kept", worn_thinned_closed, [0, [1.6]]),
    ("a cuff round a bone is an opening however short, a hole beside the bone stays a hole", layered_rims_round_bone,
     [0, 1]),
    ("a girth only where the cut goes round the trunk's middle: a tube's and an open coat's, never a strip's hanging "
     "over it", surface_carry_round_levels,
     [["girth_m.chest", "girth_m.hip", "girth_m.waist"], ["girth_m.chest", "girth_m.hip", "girth_m.waist"], []]),
    ("a neck band's gap read off its outer wall, never its inner wall inside the skin", surface_carry_neck_outer, [20.0]),
    ("a trunk's width and depth fitted each to its photo's, never both by one girth", surface_carry_spans_fitted,
     [{"chest.width": 40.0, "chest.depth": 40.0}, {"chest.width": 36.0, "chest.depth": 44.0}, 107.2,
      {"depth_m.chest": 0.29, "width_m.chest": 0.45}]),
    ("a trunk's girth fitted with its width and depth by its corners, and a sleeve's inner side between the arm and "
     "the trunk brought in toward the arm", surface_carry_armpit_fitted,
     [{"chest.width": 40.0, "chest.depth": 40.0}, 129.9, 12.0]),
    ("a needle face turned over is not counted as folded, a real one is", surface_carry_needles_not_folded, 1),
    ("the layer's field moves no point past the needs round it, a needle face in the garment too",
     surface_carry_layer_field_needle, 0.49),
    ("a face the fit turns over by a crease's millimetre moved as one, a real fold left to count",
     surface_carry_unturned, [[1, 0, 1], [1, 1, 0]]),
    ("a hidden garment lies a layer inside the one over it, its hood lying out over it a layer over it",
     surface_carry_layered_in, [True, True, 0, True, -1.7, {"shoulder_m.Left": 0.025}]),
    ("a sleeve's widths fitted to its photo's across its upper arm and its forearm, each its own",
     surface_carry_sleeve_widths, [{"Left.upper": 8.0, "Left.fore": 8.0}, {"Left.upper": 16.0, "Left.fore": 16.0},
                                   {"Left.upper": 15.0, "Left.fore": 13.0}]),
    ("a lower garment's legs fitted to its photo's widths across its thigh and its shin, each its own",
     surface_carry_leg_widths, [{"Left.thigh": 10.0, "Left.shin": 10.0}, {"Left.thigh": 18.0, "Left.shin": 18.0},
                                {"Left.thigh": 14.0, "Left.shin": 12.0}]),
    ("the photo's widths are its silhouette's, not the whole model's: each width target is brought to the photo's "
     "over the model's there, and a leg under the coat is never shown",
     surface_carry_photo_narrowed, [{"width_m.chest": 0.9, "leg_width_m.Left.shin": 0.71, "width_m.skirt": 0.91},
                                    [False, True],
                                    {"width_m.chest": 0.36, "leg_width_m.Left.shin": 0.1}]),
    ("a photo's targets only what a front picture shows (a trunk's widths under the arms, a long one's skirt's "
     "under the hands too, never its depths or "
     "girths; a sleeve's forearm, never its upper sleeve against the trunk), and a lone width fitted with its depth "
     "kept as carried",
     surface_carry_photo_shown, [["hem_m", "sleeve_past_m.Left", "sleeve_past_m.Right", "sleeve_width_m.Left.fore",
                                  "sleeve_width_m.Right.fore", "width_m.hip", "width_m.skirt", "width_m.waist"],
                                 {"chest.width": 36.0, "chest.depth": 40.0}]),
    ("a hidden garment's neck band is what lies over the neck's skin, never its shoulders' tops over the band's floor",
     surface_carry_neck_band, [48, 0, 48]),
    ("a garment the photo hides under another fitted to its neck band and, where the photo shows it, its hem, never "
     "its hidden trunk's widths", surface_carry_hidden_hem,
     [{"gap_m": 0.02, "hem_m": 0.827}, {"gap_m": 0.02}, {"gap_m": 0.02, "hem_m": 0.886},
      {"width_m.waist": 0.03, "hem_m": 0.827, "sleeve_past_m.Left": 0.01}]),
    ("a sleeve stretched along its arm from the elbow and a hem from the waist, the arms' points kept",
     surface_carry_stretched, [4.7, 0.0, 0.75, 0.0, 0.0]),
    ("a drawn garment's points inside the skin and inside the garment under are counted, never on the feet",
     drawn_inside_counted, [{"inner": {"skin": 0}, "outer": {"skin": 2, "under inner": 5}}, {"inner": {"skin": 0}}]),
    ("a drawn garment's points inside the worn shoes are counted, against them or outside never",
     drawn_inside_shoes, [{"trousers": {"skin": 0, "shoes": 3}}, {"trousers": {"skin": 0, "shoes": 0}},
                          {"trousers": {"skin": 0}}]),
    ("a drawn point outside a shoe's convex hull is never inside it, however its nearest shoe point's normal reads",
     drawn_inside_shoe_hull, [1, 0]),
    ("a depth and an unseen thigh past the body's own and the photo's room are brought to it, a span under it never",
     surface_carry_body_bounds, {"depth_m.hip": 0.24, "leg_width_m.Left.thigh": 0.16,
                                 "sleeve_width_m.Left.upper": 0.12}),
    ("a depth a body bound carries under the body's own and its layers' room is held there, never blown out",
     surface_carry_depths_held, [{"depth_m.chest": 0.25}, {"depth_m.chest": 0.235}, {}]),
    ("a saved drawn frame's edges are measured over their drawn rest, the inside step counting them past the most",
     drawn_inside_stretched, [[1.5, 3.49, 7.99], [0, 2, 2], [0, 0, 2]]),
    ("the inside gate counts the frames a picture draws: the stills' and the film's, never the settle between",
     drawn_inside_drawn_frames, [[0, 6, 7, 8, 9, 10, 11], [7, 10]]),
    ("a drawn garment is kept out of the worn shoes, its points inside laid over them, the far ones left",
     sheet_bound_shoes_kept, [0, 4.0, 0.0]),
    ("a trouser leg inside a boot's shaft is lifted out of it as one ring, gathered, never widened round it",
     sheet_bound_shoe_ring, [0, 1.0, 0.4]),
    ("a trouser leg's lift out of a boot's shaft falls off steepened to fit under the knee, never so steep it folds",
     sheet_bound_shoe_knee, [[0, 10.0, 0], [0, 40.0, 0]]),
    ("a trouser leg's points are lifted with the leg they are on at the bind, never the shin line nearer now",
     sheet_bound_shoe_legs, [0, 1.7]),
    ("a point just under a shoe's side along the shin is pushed out over it, never lifted up the shin past its top",
     sheet_bound_shoe_front, [0, 1.23, 18.0]),
    ("a trouser leg's ring lifted into the shoe over it is read again until it is out of them all",
     sheet_bound_shoe_overhangs, [0, 1.84]),
    ("a needing point's neighbours are carried along its way, over the whole garment",
     sheet_bound_moved_one_way, [1.12, 10.0, [40.0, 70.0]]),
    ("an inside count shared over pods is joined in run order, its worst frame of all, never with a frame missing",
     drawn_inside_joined, [[0, 7, 4], {"tee": {"skin": 0}}, {"tee": {"skin": 7}}, 1, 11, True, True,
                           [[0, 6, 7], "refused"]]),
    ("a garment beside on another body part counts as passed through only where a point lies within its cloth",
     drawn_inside_beside, [5, 2, 2, 2]),
    ("a way out entering the garment under through its outer wall starts outside it, whatever the parts",
     drawn_inside_entered, [0, [5, 2, 2, 2]]),
    ("a garment worn between adds its room over the one under only where it lies between",
     sheet_bound_room_between, [4.5, 22.0, 5.0]),
    ("a point the run lays under a part of the garment under lying out over it is not inside it, nor moved out",
     drawn_inside_under_a_flap, [9, 5, 0, 5]),
    ("a point whose own sheet was cut away, under the garment under's sheet, is not inside it, nor moved out; one with "
     "its own sheet is", drawn_inside_sheet_cut_away, [6, 3, [0, 3], [0, 3]]),
    ("a point whose way out meets the garment under's hood is covered by it, not inside it, nor moved out; one meeting "
     "its body is", drawn_inside_hood_covers, [[True, True, False], None, 6, 3, 0, 3]),
    ("a drawn point is kept no lower over its sheet than bound, and out of the skin where the skin is drawn",
     sheet_bound_kept_over_and_out, [[2.0, 8.0, -3.0], [0.1, -2.0, 3.0], 0.3, 0.1, [3.0, 0.1, 1.33], [2.0, 6.0, 10.0],
     [[False, False], [False, True], [True, False], [False, True], [True, False], [False, True], [True, False],
      [True, False]]]),
    ("a drawn point is kept off the garments under it and then, last, out of the skin; a frame with none past the "
     "model's left as drawn", sheet_bound_skin_last, [0.1, 2.0]),
    ("a hem's finish points are kept out of the worn shoes", sheet_bound_finish_shod, [0]),
    ("a bound triangle counts as it still faces its point's nearest one as the sheet now lies, none folded over",
     sheet_bound_facing_now, [[0.5, 0.5], [0.667, 0.333], [1.0, 0.0]]),
    ("a far point follows its neighbours, never kept over its sheet or within its build", sheet_bound_far_left,
     [[5.0, 2.0], [6.0, 10.0]]),
    ("a point carried out of the skin beside one moved out never ends in the skin past it",
     sheet_bound_kept_out_in_rounds, [[0.1, 3.9], 0]),
    ("a point kept out of the skin ends clear of it, never laid on it where ray parity reads it either side",
     sheet_bound_kept_off_the_skin, [[0, 0], 0.1]),
    ("a point is never pushed out through a garment under it that lies over its own sheet there (a hood over a collar)",
     sheet_bound_kept_under_a_hood, [-5.0, 40.0]),
    ("a point kept out of the shin's skin into a boot's shaft is kept out of the shoe again", sheet_bound_shod_and_skinned,
     [0, 46.1, 104.0]),
    ("a bind's frames are shared over its pods and joined back in run order, its worst stretch over all of them",
     sheet_bound_frames_shared, [[[1, 5, 9], 1], [[0, 1, 2, 3], None], [0.0, 1.0, 2.0, 3.0], 2.5, 3,
                                 ["tee_bound.json", "tee_bound.npz"]]),
    ("a drawn point the inside gate counts inside a garment drawn under it is moved out past it, none else",
     sheet_bound_kept_out_of_drawn, [[3, 0], [0.5, 0.5, 0.5], 3,
                                     [["draw", "run.npz", "under=tee:jersey"], ["/a/tee_bound.npz", "/b/x.npz"]], True]),
    ("a drawn point through a garment under of several walls is moved out past them all",
     sheet_bound_kept_out_of_walls, [[3, 0], [0.5, 0.5, 0.5]]),
    ("a drawn point under forty walls of a garment under is read until it is out past them all",
     sheet_bound_kept_out_of_forty_walls, [[3, 0], [0.5, 0.5, 0.5]]),
    ("a patch under five walls is kept out by one move solved from the frame as given, never moves stacked",
     sheet_bound_kept_out_solved_once, [0, 1.12]),
    ("a scarf's ends are no open front: never turned, taped or zipped", sheet_bound_scarf_unfinished, [2, 2, 0]),
    ("an open edge lying level or tilted round the body is no front to finish along", sheet_bound_fronts_run_up,
     [0, 1, 0]),
    ("a place on the edge between hidden and drawn skin is drawn skin, whichever face the read names",
     sheet_bound_wholly_hidden, [True, False, True, False]),
    ("a drawn point is kept its room off the sheet of a garment worn under it, never past that sheet's rim",
     sheet_bound_kept_off_under, [[4.0, 4.0, 20.0, 1.0, 4.0], 9, [("tee", "jersey"), ("jeans", "denim")], [10.1, 6.0],
                                 [-1.0, 4.0, 20.0], 0.3]),
    ("a puffer's tubes rise between the photo's stitch lines, never on its collar, edges or sleeves",
     sheet_bound_quilt_risen, [[0.0, 10.0, 10.0, 0.0, 0.0, 0.0, 10.0], [0.3, 0.85]]),
    ("an open front's collar keeps the gap at its base, its cut edge on its line, finished and taped",
     sheet_bound_collar_and_edges, [[7.5, 7.5, 5.0, 5.0, 10.0], 1, 0.0, [7.6, 7.0], [-13.5, -3.5], 2, 0.0]),
    ("an open front's zip shows the library's teeth, and its slider and pull tab hang from the tape's foot",
     sheet_bound_zip_pulled, [66, [-30.0, 20.0], [-8.5, -8.5], 0.1, 4, [0.0, 1.0, 1.0]]),
    ("an open front is cut down the garment's middle as wide as the photo's gap, nothing behind or beside it",
     sheet_bound_front_opened, [71, 12.0, 12.0, 0, 0, 0]),
    ("a glossy garment's colour is read on its diffuse pixels and carried through what the render does to it",
     sheet_bound_diffuse_toned, [900, 0, 45, 13.6]),
    ("a pair of jeans' fly, button, scoops and belt loops lie where its centre front, side seams and top edge put them",
     sheet_bound_construction_placed, [242.9, [0.5, 0.45], 0.44, -1.0, [0.96, 0.96, 0.04], 5,
                                       [3.0, 2.0, 1.0, 1.5, 0.0], [5.0, 8.0, 1.0, 1.0]]),
    ("a pair of jeans' whiskers fan from beside the fly over each front panel, under its waistband, never behind",
     sheet_bound_whiskers_laid, [[0.12, 0.5], [0.12, 0.5], [-1.0, -1.0, -1.0]]),
    ("a pair of jeans' wash is laid by the wearer's legs and knees, each panel's front and back apart; it fades the "
     "thighs' fronts, never the shins, wears each seam's edge and the seat",
     sheet_bound_wash_laid, [[0.5, 0.45], [0.0, 0.45], [1.5, 2.45], [0.5, 0.45], [0.0, 0.49], True, True, True,
                             True]),
    ("a pair of jeans' front belt loops lie where her photo's do, 60 mm round from the centre front",
     sheet_bound_loops_by_photo, [0.49, 0.49, -1.0, -1.0]),
    ("the fly's lap edge over the zip is drawn: a dark crease down the centre front, a paler rubbed ridge beside it",
     fly_edge_drawn, [0.6, 0.28, 0.3, [0.3, 0.42, 0.62]]),
    ("an open front's cut is widened from the waist down by what its fronts drape in as they hang",
     sheet_bound_open_draped, [7.0, 7.9, 8.8]),
    ("an open front's cut leaves room for its drawn finish, so its zip tape's edge stands at the photo's gap",
     sheet_bound_open_finished, [[6.7, 5.85, 5.0], 5.0]),
    ("an open coat's gap is read past its lining showing between its fronts, its faced edge finished with no zip",
     sheet_bound_bare_open, [71, 12.0, [0, 0], [["open", "a.glb"], [0.6, 0.8, 0.0], 0.0055]]),
    ("a puffer's cloth is its shell, lining and down as one layered row, each layer sourced", aside(puffer_down_layered),
     [True, ["down", "lining", "shell"], True, 0.315]),
    ("an open front's photo is scaled by her height in it over the body's standing height", sheet_bound_photo_scale,
     1216.0),
    ("a raised point never stands out of its sheet past its laid height as the sheet bends", sheet_bound_raised_held,
     [7.0, 1.0, True]),
    ("a pair of jeans' whiskers are faint creases, no fade lifting the hip under them", aside(whiskers_faint), [0.037, 0.49]),
    ("a belt loop is the cloth's own denim with its thread's rows, no pale sheen along its edges", belt_loop_denim, [0.0, 0.0, [0.35, 0.24, 0.14]]),
    ("a jeans mark's thread is the photo's pale tan, its metal the library's; a seam's middle is halfway across",
     sheet_bound_thread_toned, [[0.36, 0.26, 0.15], [0.35, 0.25, 0.14], [0.47, 0.34, 0.15], 0.0]),
    ("a swinging lock hangs still in its groom under gravity, its bending the slope of its energy", swing_hangs_still,
     (True, True)),
    ("a guide keeps its length and its groom standing, and a bobbing head swings its tip a few cm", aside(swing_walks_sanely),
     (True, True, True, True)),
    ("a strand follows the guide by its root and way out, never across a parting, at its own arc length",
     swing_followed, (0, [0.0, 0.005, 0.01, 0.03])),
    ("a lock's guides move together and its strands with them; a guide across the parting keeps its own whip",
     swing_locks_held, (0.0116, 0.05, 0.0004, [0.0232, 0.0072], True)),
    ("a garment's faces are wound one way, its rims found, the longest strand of a cell its guide", swing_faces_kept,
     (True, [5, 4, 6], [1, 2])),
    ("the chin's underside is the lowest midline point just behind its most forward", body_menton, -0.112),
    ("a front hairline without a fringe is combed up and back to its parting, the side, hanging and back kept",
     strands_combed_back, [[0.707, 0.0, -0.707], [0.0, 0.0, 1.0], [0.0, 0.0, 1.0], [0.0, 0.0, 1.0]]),
    ("hair is kept a clearance off a surface from its own side, never where it lay at the start, across a fold or behind",
     swing_kept_off, [0.01, 0.004, -0.02, 0.03, -0.003]),
    ("a push off a surface moves a lock but never throws it", aside(swing_pushed_not_thrown), (True, True)),
    ("a lock folding back on itself is simulated up to its fold, a gentle curl kept whole", swing_unhooked,
     (6.0, False, 15.0)),
    ("the groom rides the Head from its bind through head_to_rig, shrunk by hair_scale, in Blender's axes",
     swing_groom_framed, [[0.5, 0.0, 0.0, 0.0], [0.0, 0.5, 0.0, 0.0], [0.0, 0.0, 0.5, 0.1], [0.0, 0.0, 0.0, 1.0]]),
    ("a lock standing up off the scalp is held as hard as one laid sideways, a hanging lock swings on its own",
     swing_held_standing, (1.0, True)),
    ("a lock groomed through a garment is laid on it from the start, its links and root kept, a clear lock untouched",
     swing_laid_on, (10.0, True, True, 0.0)),
    ("a lock groomed through a sheet whose way along it turns round past it is laid without a hairpin, its links kept",
     swing_laid_unfolded, (True, True)),
    ("the rods' contact room is three times what one collision counts, a moving body's contacts on either side, a "
     "root's and the skin's never", swing_contact_room, (21, 24, 12)),
    ("a short guide rides the head whole, frame by frame", swing_short_carried, [[5.0, 0.0, 0.0], [0.0, 5.0, 10.0]]),
    ("the menton is the chin's underside under lips and nose standing over it", body_neck_kept, -0.11),
    ("a shoulder's top over the arm joint rides the clavicle and spine; the arm's own skin stays the arm's",
     body_girdle_held, [0.0, 0.25, 0.75, 1.0]),
    ("the clips' rest is the person's own bones: played at the bind's turns every joint stands on its bind",
     body_rests_laid, [0.0, [0.0, 0.0, 0.0]]),
    ("the person's own bind is a rigid skeleton: each bone's turn the rotation nearest its posed frame, places kept",
     body_own_bind, [True, [1.0, 1.0], True, [[0.0, 0.9, 0.0], [0.5, 1.0, 0.1]]]),
    ("a person read in a camera looking down is stood head over feet both ways, on the floor, hips over the origin",
     own_body_stood, [True, True, 0.0, 0.0, 0.0, True]),
    ("the clips' hips travel is scaled to the person's hips, other keys kept, a shared accessor once",
     body_strides_scaled, [[[0.0, 0.9, 0.0], [0.09, 0.918, 0.45]], True]),
    ("SOMA's jaw and neck rings are closed loops of its edges, the jaw ring wholly over the neck ring", soma_rings,
     [True, True, True]),
    ("soma.json's marks are SOMA's mid points and its head, band, beard and scalp share none", soma_marks_written,
     [True, True]),
    ("the head model's skin target is its outer wall, wound out and smoothed, never its hair", head_target,
     [True, 0, 0, True]),
    ("SOMA's head registered onto a deeper faceted head keeps its skin, lands its marks and holds its ring",
     head_registered, [0, True, True, True, True]),
    ("the head joins its neck with no gap, normal break or colour step: one smooth move and one skin field to the tone",
     neck_joined, [True, True, True, True, [0.0, 0.0, 0.5, 1.0, 1.0], [0.0, 0.5, 1.0], [20.0, 0.0, 0.0, 0.0]]),
    ("the skin down the join continues what the head wears where the photo did not see, and a beard's paint eases in",
     join_continued, [2.0, 5.9, [0.0, 0.5, 1.0, 0.0]]),
    ("under the mouth, skin the photo did not see wears the person's own skin and lies on the smoothed head, never "
     "TRELLIS.2's paint or folds", jaw_own_skin,
     [[0.0, 0.0, 0.5, 1.0], [1.0, 0.0, 0.0], [0.39, 0.02], [20.0, 50.0, 3.0], [0.5, 0.0]]),
    ("SOMA's posed head is laid again from its mean and its folded band filled unfolded, the neck kept", head_unsheared,
     [True, 0, True, True]),
    ("a surface asked for no closest places answers none", surface_asked_nothing, [[0, 3], [0], [0, 3], [0]]),
    ("a body point under a rooted scalp reads scalp, under a rootless one skin", scalp_rooted_where_read, [1.0, 0.0]),
    ("the head model's lid opening is the ring round the eye where it shows before the head; no opening is refused",
     lid_opening_found, [True, True]),
    ("the head model's lip seam is the crease nearest the mouth followed to its corners, both lips pinned to it",
     lip_seam_followed, [True, True, True, True]),
    ("the mouth's rim spans the lips the photo shows, corner to corner", mouth_spans_photo_lips, [[-20.0, 20.0], 10.0]),
    ("the face is pulled onto the head model's own skin, the rims on their pins, the neck held, the band eased, the "
     "turned faces relaxed with the lips held", face_pulled_on_head, [True, 0.0, 0.0, 0.2, True, 0]),
    ("the fine registration lays SOMA's nostrils on the head model's and the skin round its nose's tip with the tip",
     nose_laid_by_nostrils, [14, False, 0.0, 2, [-1.0, 1.0], 160, [0.0, 0.0]]),
    ("the photo is read at the head model's place over the head's own paint (a28's face), none where the band keeps "
     "none of the face or the photo did not see, and only skin wears the skin's paint", photo_read_at_place,
     [[1.0, 0.0, 0.0], True, [1.0, 0.0, 0.5, 0.0], [True, False, False], [True, True, False]]),
    ("a bag's rim is registered with the head, its inside never", bag_rims_region, [8, False, True, False]),
    ("SOMA's head refined over its head and band carries its marks: a point between the head and the band is the band's",
     soma_head_marked, [True, True, True, True, True]),
    ("SOMA's marks become masks, the rims weigh most, the neck's ratio is read and a landmark off the head refused",
     head_marks_masked, [[False, False, False, True], [50, 50, 10, 10], 0.6, True]),
    ("the face's last pull holds the nose tip and menton with the rims, and a miss over 3 mm fails the body step",
     nose_menton_held, [[0, 1, 2, 3], True, True]),
    ("a hood, a skirt and a scarf's ends are read as their own regions", sheet_bound_ruled,
     [["hood", "left_sleeve"], ["skirt"], ["scarf_left", "scarf_right", "left_shoulder", "torso_front"],
      ["torso_back", "left_sleeve", "left_leg", "torso_front", "pelvis", "left_sleeve", "torso_front"]]),
    ("a coat's skirt is one piece across both legs", sheet_bound_skirt_whole,
     [{"left_leg + right_leg": 76}, {}, True, False]),
    ("a scarf's end never moves with the other end", sheet_bound_scarf_ends, [True, False, 1]),
    ("a top's hem is read at its skirt's lowest edge, every cloth is built whole", sheet_bound_skirt_hem,
     [0.0, True, True]),
])
def test_a_generated_head_gets_real_eyes_and_regrown_hair(case, made_value, wanted, made_aside):
    made = made_aside[made_value].result() if made_value in made_aside else made_value()
    assert made == wanted, case
