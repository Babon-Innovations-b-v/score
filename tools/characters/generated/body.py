"""A generated person's naked body as one skin (#223, the clean foundation's layer 1): SOMA's body fitted inside the
full-person TRELLIS.2 model, soft tissue added from it, and SOMA's own head and neck refined and pulled onto the
route's head model, one mesh, one set of texture places and one paint. Nothing of the person's shell is drawn: it is
the reference the body is fitted into.

    python -m tools.characters.generated.body <name> <person.glb> <labels.npz> <head out> <close-up> <marks.json> <out>

<person.glb> is the A-pose full-person TRELLIS.2 model and <labels.npz> its faces' labels (the clean-scan gate 2's
SAM 3 + GeoSAM2 labeller: `face_label` per face, `label_names`); <head out> is head.py's folder (head.glb, eyes,
lids, skin), the route's own, made from the head close-up, and <close-up> and <marks.json> that close-up and its
MediaPipe marks (marks.py). (The bare-neck close-up's head gave a real neck but a narrower man's face, 2026-11-30;
SOMA's own neck is the neck.) The person's dressed skeleton is person.PEOPLE's.

The steps (plain numpy, scipy and trimesh on the processor; a few minutes, under 8 GB):
1. The skeleton is the dressed body's (`still_rig.skeleton_of`), each arm turned into the model's sleeve
   (`still_rig.arms_turned`); the model is stood at the body's height over its hips (`still_rig.stood_at`).
2. SOMA's mid detail (SOMA_neutral.npz: 18056 points, its 128 shape directions) is laid on that bind: each clips-rig
   joint's rigid move from SOMA's T-pose mean (its low detail points are the clips rig's) found by Procrustes on the
   points it holds most (`joint_moves`), blended by SOMA's own weights carried onto the mid points (`mid_weights`).
3. Its shape (`shape_fitted`): the first SHAPES shape numbers (in standard deviations) by ICP and linear least
   squares. Skin pulls the body onto it, a garment pulls it to its fabric's EASE under it with a weight by how tight
   it is (KINDS), and every garment bounds it from outside (a body point past a garment less LEAST_CLEAR is pushed
   in); the hands, feet and head pull nothing. The joints' rings keep their middles (`joint_rings`: a shape number
   that would lengthen a bone off the skeleton is held), and a prior holds each number near SOMA's mean.
4. Soft tissue (`soft_tissue`): what the shape numbers cannot reach, along SOMA's normals, from skin and tight
   garments only (less their EASE), smoothed over TISSUE_SMOOTH rounds, clamped to TISSUE_MOST and never past any
   garment less LEAST_CLEAR; none at the hands, feet and head or under loose cloth.
   Each shoulder's top over the upper arm's axis, short of GIRDLE_ALONG from its joint, rides the girdle
   (`girdle_held`): the arm's weight there goes to the clavicle and the spine, so it stays up as the arms come down.
5. The head model (head.glb's mended head, its eyeballs and corneas) is laid on the model's head by head_swap's
   scale-scanned two-way trimmed ICP (`head_laid`), its front (the photo's camera axis) laid level in the standing
   clip's first frame (`pitch_laid`, `standing_lift`); only its piece over the jaw and beard line counts (`head_piece`:
   CUT_UNDER_CHIN under its chin, rising CUT_RISE to the sides and back by `line_rise`, its hood's and collar's
   faces off: its neck is the hood's, torn and two-walled). SOMA's head and neck are refined (`soma_head`: HEAD_ROUNDS
   rounds of red-green splitting, 4.7 mm edges to some 1.2 mm on the face), each new point carrying the mean of its
   edge's ends' weights and texture places.
6. The pull (`head_pulled`): the rims of SOMA's eye bags (its lid margins) are matched to the head model's lid
   openings' rims (`lid_openings`: where rays from the front meet the eye before the head), point by point at their
   turn round the opening; an affine fit on those, the nose's tip, the head's back and top (`head_box`,
   `affine_fit`: the head model is deeper than SOMA's) and its lip seam (`lip_seam`: the crease between its lips
   down the nose's column, followed along the mouth) brings the head over, eased out over THROAT_BAND under SOMA's
   own chin (`own_chin`), so its throat keeps its place; then rounds of a smooth move (`pulled`: the graph
   Laplacian's, each round firmer, never exact) draw every skin point over the jaw and beard line to its closest place
   on the head's piece (`on_head`); SOMA's neck under the line takes the smoothest move between the head's and its
   shoulders held from TURN_BAND under the chin (`neck_carried`), so it keeps its own shape with no edge, each of
   its levels under the chin shifted across as one (`rings_kept`), so its section keeps its round.
   SOMA's mouth rim (its lips' inner edge, a mouth-bag point the pull never matches) is pinned to the head's lip seam
   as the lid margins are to the lids (`seam_pins`), both lips to one line: left to the smooth move it stood open
   as a dark slit wherever SOMA's seam missed the head's (face4, 2026-12-01). The margins and the rim are laid on
   their pins by one smooth move before the pull (`landmarks_laid`, held under the head's chin): matched from where
   the fit left them, the lips were pulled a lip low and folded (lip28, 2026-12-05). Each bag is carried whole by its rim's move (`rims_carried`), the faces the pull turned over are
   relaxed (`untangled`), the head's hair and beard rims eased into slopes (`ledges_eased`), the eye bags laid on the
   balls (`bags_in_balls`) and the mouth bag drawn in (`mouth_drawn_in`). Where the hair step has grown the head's
   strands (its folder beside the head's, HAIR_FOLDER: kept.glb and groom.npz), a skin point whose closest place is
   the head's hair is pulled onto the bared head instead (`bared_head`, `on_bared`: the hair's faces off, the scalp
   and neck tube added), so the strands root on the body's own skin (#223 layer 3). SOMA's weights stay its own: the jaw, eyes
   and neck move as SOMA's do. (Four rounds stitched the head model's own head onto SOMA at a cut, 2026-11-30: two
   meshes with two paints met at a toothed line, flaps and colour steps however the edge was laid.)
7. The paint (`painted_body`): one picture on SOMA's own texture places (its first tile, the head and neck; every
   other face on a clear texel, EMPTY_PLACE), baked along each texel's normal (`projected`: the nearest hit out or in
   within BAKE_CAGE, its closest place only where no ray meets the piece): the head model's colour there as its render
   drew it (`HeadPaint.colour_on`: the photo's face texture read at that place over its paint; where the photo saw
   its mirror image across the face's midplane better, read there, `sides_read`), a pale blot in the beard taken to the beard's colour round it (`beard_darkened`), its alpha none under the jaw and beard line and on
   the head's plain neck paint, eased in from there over KEPT_FADE (`head_kept`). (Read at each texel's closest place
   with the photo at the texel itself, the brows, lids and nose drew twice, 2026-11-30.) A second picture, the finish:
   the head's relief (how far the hit lies off the body along the normal, less its smoothed lie, `masked_smooth`) on
   its hair and beard, how much is hair and how much beard (`HeadPaint.hair_on`). The body's skin tone (sRGB) is the
   close-up's own neck (`photo_neck`): the library skin under the paint is toned to it.

Writes <out>/body.glb (the dressed skeleton and clips, the body as still_rig's OUTFIT node, its one part `suit`; every
weight in its four strongest), <out>/paint.png (the paint, RGBA), <out>/finish.png (relief, hair, beard),
<out>/body.npz (the head model's placement, the skin tone, the relief's span, the hair's roughness, the hair step's
scale (`hair_scale`, 0 when the painted hair is kept), the stride's times) and <out>/body.json (the fit's and the pull's measures).
"""
import argparse
import json
import pathlib
import sys

import numpy as np
import trimesh
from PIL import Image
from scipy import ndimage, signal, sparse
from scipy.sparse import csgraph
from scipy.sparse import linalg as splinalg
from scipy.spatial import cKDTree

from tools.characters.generated import beard as beard_step
from tools.characters.generated import hands, head_swap, person
from tools.characters.generated.eyes import midplane, reflected

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "still_rig"))
import still_rig  # noqa: E402  (its own folder's imports: people/glb, maker/prop_rig)

SOMA = pathlib.Path.home() / ".cache/gemx-check/soma/SOMA_neutral.npz"
SOMA_RIG = SOMA.parent / "SOMA_template_rig.usda"  # SOMA's own joints and skin weights, its fingers' (hands.py)
# A woman's shape over SOMA's mean (sex_field.py: Anny's female body less its neutral one, on SOMA's topology), added
# to the mean before a woman's fit (person.PEOPLE's "sex"): the SOMA mean is both sexes' and none of its directions is
# a sex, so a woman in a puffer or a long coat was fitted a man's flat chest and narrow hips (women round 1, 2026-12-01)
FEMALE_FIELD = SOMA.parent / "SOMA_female_field.npz"
FEMALE_FIELD_MADE = ("uv run --no-project -p 3.12 --with anny==0.6.2 --with numpy python -m "
                     "tools.characters.generated.sex_field " + str(SOMA) + " " + str(FEMALE_FIELD))
BUST_START = 0.7  # the share of sex_field's bust (Anny's largest cup less its average, 32 mm of breast over the
# sternum) a woman's fit starts from, and BUST_STEP of it a shape number's standard deviation: the bust is fitted as the
# last shape number (a tee between a puffer's fronts shows it; under a coat and a scarf it stays at the start). Anny's
# average-cup woman stands 9.4 mm of breast over her sternum, a man's 10.7; at 0.35 the women's fitted breasts stood
# 12.5 and 5 mm and read flat (women round 2, 2026-12-01); 0.7 is some 30 mm
BUST_STEP = 0.2
STANDING = "standing"  # the clip whose first frame the person stands in (blender_body's standing stills and close-ups)
# The head model's front (+z) is its close-up photo's camera axis: TRELLIS.2 builds it in the photo's view and its eyes
# look straight along it, so a head laid with that axis level faces a level camera as the photo did. It is laid level
# in the standing pose, never where the trimmed ICP turned it (on an older woman's round bob 6.4 degrees up, held at
# 3; the standing clip lifts the Head joint 4.25 more: her face read 5.9 degrees up of the photo's, the chin's
# underside showing, and the chin 15 mm over the full model's own, a longer neck; face round 2, 2026-12-01)
SHAPES = 24  # shape numbers fitted (standard deviations), the first by their eigenvalues
PRIOR = 0.004  # each shape number's pull to the mean (m of residual per standard deviation)
SHAPE_MOST = 3.0  # standard deviations
FIT_ROUNDS = 8
# Each label's fit: (its kind, the fabric's ease under its surface in m, its pull's weight). Skin pulls fully;
# a garment pulls to its ease with a weight by how close it lies (a loose overshirt little, a fleece more); hands,
# feet's shoes, hair and the beard pull nothing. Every garment bounds the body.
KINDS = {"head and neck": ("skin", 0.002, 1.0), "hands": ("none", 0.0, 0.0), "hair": ("none", 0.0, 0.0),
         "beard": ("none", 0.0, 0.0), "hoodie": ("tight", 0.012, 0.5), "hood": ("loose", 0.03, 0.0),
         "jacket body": ("loose", 0.03, 0.15), "left sleeve": ("loose", 0.025, 0.15),
         "right sleeve": ("loose", 0.025, 0.15), "trousers": ("loose", 0.015, 0.3), "shoes": ("shoe", 0.006, 0.0),
         # the women's (2026-12-01): a down puffer stands well off the body, a roll-neck lies on it, a tee's folds
         # (tight, they grew lumps over the collarbones) only near it, jeans
         # closer than cargo trousers; a coat's collar, a puffer's collar and a scarf say nothing of the neck under them
         "puffer collar": ("loose", 0.04, 0.0), "puffer body": ("loose", 0.05, 0.1), "tee": ("loose", 0.01, 0.3),
         "jeans": ("loose", 0.01, 0.4), "coat collar and lapels": ("loose", 0.03, 0.0), "coat body": ("loose", 0.03, 0.1),
         "scarf": ("loose", 0.03, 0.0), "roll-neck": ("tight", 0.006, 0.5)}
# A label KINDS does not name is refused: read as nothing, a woman's puffer, tee and jeans pulled and bounded nothing
# and the fit came back as SOMA's mean body (2026-12-01).
HAIR_LABELS = ("hair", "beard")
LEAST_CLEAR = 0.004  # a body point at least this far inside any garment
# The bound is a weighted term, not a wall: made harder each round (to 9000), it drove every shape number to its limit
# to pull the shins and shoulders in, which stand out of the trousers and the overshirt by where the skeleton puts
# them (the legs 2 cm off the trousers' middles, the arms turned into the sleeves), not by the body's shape.
BOUND_WEIGHT = 4.0
RING_REACH = 0.07  # a joint's ring: SOMA points this near the joint, held by both bones' weights
RING_WEIGHT = 3.0
FREE_JOINTS = ("Hand", "Foot", "ToeBase", "ToeEnd", "Head", "HeadEnd", "Root")  # their points pull nothing
ARM_JOINTS = ("Arm", "ForeArm")  # nor do the arms': a loose sleeve says nothing of the arm in it (round 1: pulled and
# bounded by the overshirt's sleeves, the fit grew a lump over each elbow)
UNRINGED = ("Head", "HeadEnd", "Root", "ToeBase", "ToeEnd")  # joints whose ring holds nothing (the head is the head
# model's; held, a toe's small ring outweighed the body and held every shape number near the mean)
NORMAL_AGREE = 0.3  # a match counts only where the body's and the model's normals agree this much
MATCH_REACH = 0.08
TISSUE_MOST = 0.02
TISSUE_SMOOTH = 25
SKIN_MATCH = 1e-5  # a painted skin triangle's middle (skin.npz's) on a head model face's within this (its units)
HEAD_ROUNDS = 2  # rounds of refinement: SOMA's 4.7 mm face to some 1.2 mm
FINE_UNDER_CHIN = 0.04  # the second round refines from this under the chin up
PULL_FULL_UNDER_CHIN = 0.0  # the pull's refinement reaches from PULL_BAND under this under the chin up
TURN_BAND = 0.15  # the neck from the jaw and beard line down to this under the chin takes the smoothest move between
# the head's pull and the shoulders held under it (`neck_carried`): eased over the pull's own band, the fit's 4.6 cm
# move sheared the nape into a 4 cm notch (2026-11-30); the fit itself carried down by height drew the throat 5 cm
# forward and the shoulders down (#223 neck, 2026-12-01)
MENTON_SEARCH = (0.07, 0.15)  # the chin's underside is looked for this far under the eyes' middle: under the nose
# (its underside falls back as steeply) and over the chest
MENTON_STEP = 0.005  # m: the face's front is read on the midline level by level this far apart (SOMA's mid: 4.7 mm)
MENTON_BEHIND = 0.08  # m: the throat's front lies within this behind the eyes' middle, the nape far further (on SOMA's
# 4.7 mm mid detail a level can hold only nape points)
MIDLINE_M = 0.006  # a point this near the face's midline (either side) is on it
THROAT_BAND = 0.01  # the fit bringing SOMA's head onto the model's is eased out over this under SOMA's own chin
# (`own_chin`): the throat under it keeps its place and is laid on the head's chin's underside from there
RING_BAND = 0.005  # m: the neck's levels whose points share one move across (`rings_kept`),
RING_EASE = 0.01  # eased in from the chin down over this
PULL_BAND = 0.05  # and not at all this far under that (smoothstep): several cm of neck, never an edge
MATCH_MOST = 0.045  # a skin point is pulled to its closest place on the head within this,
MATCH_AGREE = 0.3  # where its normal and the head's face agree this much (either way round)
PULL_WEIGHTS = (0.02, 0.2, 2.0)  # each round's pull against the move's smoothness (the Laplacian's)
PIN_WEIGHT = 1e5  # the points the pull never reaches stay where they are
GIRDLE_ALONG = (0.02, 0.10)  # m along the upper arm from its joint: the skin over the arm's axis nearer the joint than
# the first is the shoulder girdle's (`girdle_held`), the arm's own again by the second
GIRDLE_OVER = (-0.02, 0.04)  # m over the arm's axis (toward the trunk's up): the girdle's share eases in from the first
# to the second (eased in over 0 to 2 cm, the edges round the front and back of the shoulder squashed to a fifth)
GIRDLE_SPINE = 0.5  # of the arm's weight taken off the shoulder's top, this share to the spine (Chest), the rest to the
# clavicle (Shoulder): the clip's clavicles turn 22 degrees from the pictured pose to its first frame
OPENING_HALF = 0.022  # m either side of an eyeball's middle the lid opening is looked for
OPENING_CELLS = 160
NOSE_ACROSS = 0.012
NOSE_UNDER_EYES = (0.015, 0.06)
NOSE_HOLD = 20  # the nose's tip (and each of the head's back and top) counts as this many margin points in the fit
# The mouth (face4, 2026-12-01): with no point under the nose in the fit, SOMA's mouth landed wherever the eyes, nose
# and the head's back put it; laid at the photo's pitch the fit's stretch up went from 0.95 to 1.06 and SOMA's lip
# seam lay under the head's (the stairwell woman's across her lower lip), where its rim, a mouth-bag point the pull
# never matches, stood open as a dark slit. The head's own lip seam (`lip_seam`) is in the fit and SOMA's mouth rim is
# pinned to it, its upper and lower lip to the same line, so the mouth is closed where the head's is.
MOUTH_HOLD = 20  # the head's lip seam's middle counts as this many margin points in the fit
MOUTH_MIDDLE_M = 0.004  # SOMA's rim points within this of its middle across are its seam's middle
SEAM_UNDER_NOSE_M = 0.045  # the lip seam is looked for down to this under the nose's tip
SEAM_STEP_M = 0.0005  # m between a profile's rays down the face
SEAM_SMOOTH = 3  # samples a profile is averaged over before its creases are read
SEAM_DEEP_M = 0.0005  # a crease at least this deep between the bulges either side of it counts
SEAM_FOLLOW_M = 0.002  # along the mouth, each column's seam is looked for within this of the one beside it
SEAM_COLUMN_M = 0.001  # m between the columns the seam is followed along
SEAM_PAST_M = 0.003  # the seam is followed this far past SOMA's rim's widest point
BOX_LEVELS = (-0.04, 0.0, 0.04, 0.08)  # m over the eyes: the back of the head is matched there too, so the fit takes
# the head model's depth (a similarity on the face alone set SOMA's nape 4 cm inside the head model's: a step all round
# the nape where the pull began, 2026-11-30)
BOX_BAND = 0.01
EYE_INSIDE = 0.97
MOUTH_SHRINK = 0.3
HAIRLINE_ROUNDS = 40  # rounds the hair's share is smoothed over the skin (some 9 mm) before the hairline is drawn at
# its half: read face by face off the head model, a woman's painted cap met her forehead in torn notches and skin-coloured
# strips (women round 1, 2026-12-01)
ROOT_REACH = 0.003  # m: a body point that reads the bared head's scalp but has no strand's root this near it is skin
# the photo did not see, never the hair's (the roots stand some 0.5 mm apart, 1.1 mm at the 90th percentile under her
# hair). At her left temple the head model's skin shell lies over the hair step's scalp for some 1 cm: the body, laid
# on the shell 3 to 9 mm off the scalp, read the scalp along its normals and was drawn as hair, in the scalp's
# root-darkened colour and the hair's finish, 7 mm (median) from any root: a bare, sharp-edged patch no strand covers
# (#223 face26, 2026-12-05)
UNSEEN_REACH = 0.02  # m along the skin from a bared head's scalp: skin the photo did not see this near it (the temple
# under the photo's hair) wears the seen skin's colour, eased out to none here. The head model's own paint there was lit
# by its hair shell's shade and edged in its hair's brown: a pale, shard-edged patch at her left temple (#223 face26)
PIN_PULL = 10.0  # the lid margins' pull to their pins, over the skin's to the head: at the skin's
# own the stairwell woman's openings came out 15 mm tall against the head's 12 (women round 2, 2026-12-01)
LAY_WEIGHT = 2.0  # the one round laying the lid margins and the mouth rim on their pins before the pull (at PIN_PULL:
# within 0.3 mm). Left to the pull, SOMA's open mouth (its rims 8 mm apart, the fit's mouth 7.9 mm under the head's
# seam) was matched a lip low: its lower lip on the head's lower lip and chin crease, its rim dragged 13 to 16 mm up
# across it, folded into a kink at the stairwell woman's left lower lip (#223 lip28, 2026-12-05)
MOUTH_BACK = 0.008
UNTANGLE_ROUNDS = 60
LEDGE_ROUNDS = 120  # (30 left a crease round the nape where the pull began over the deeper head, 2026-11-30)
LEDGE_OVER_CHIN = 0.02  # the ledges are eased from the chin (whole LEDGE_BAND under it, none at it) where the skin
# faces the front, from this over it where it faces back: the chin's own underside, read by SOMA's heights, stands up
# to 2 cm over the head's chin once the head is lifted onto SOMA's neck (`neck_lift`, 2.25 cm on the stairwell woman),
# and eased with the throat it was rounded 3 to 5 mm off the head model, its underside 13 to 20 mm short at the
# midline (#223 face26, 2026-12-05)
LEDGE_UNDER_CHIN = 0.07  # down to this under it
LEDGE_NAPE_RISE = 0.05  # and up to this higher at the back (the hair shell's rim over the nape: a ledge, 2026-11-30)
LEDGE_BAND = 0.02
NECK_REACH = 0.015  # m in front of the neck's front (at LEDGE_BAND under the chin, column by column) the head's underside
# is eased from LEDGE_OVER_CHIN over the chin, whole at that front and behind it: the head model's underside reaches
# back to its own, slimmer throat, 13 to 15 mm behind SOMA's neck at the midline, and kept there it met the neck in an
# upward-facing shelf (72 to 78 degrees up, 41 to 55 eased) under the chin: a pale, sharp-edged band at her throat
# under the canopy (#223 face26, 2026-12-05)
NECK_COLUMN = 0.004  # m: the neck's front is read in columns this wide across the face
EMPTY_PLACE = (1e-4, 1e-4)  # the texel every face off the paint's tile reads: clear (alpha 0), the tone alone
TEXEL_CANDIDATES = 10
PAINT_SIZE = 4096
PAINT_BLEED = 4
GAIN_MOST = 1.4  # the paint's lift (skin.npz's paint_gain, up to 2.3 in a socket's baked shade) at most: the body's
# shallower inner eye corners and lip read the socket's lift and glowed near white (2026-11-30)
KEPT_FADE = 0.03  # m inside the edge of what the head's paint keeps it is whole
# Hair grows on the scalp: on a person with no beard, the head's hair paint is never kept under the mouth in front of
# the ears (a woman's hair hanging behind her jaw was baked onto its underside as torn dark streaks, 2026-12-01).
JAW_UNDER_EYES = 0.065  # m under the eyes' middle: the mouth's level
EAR_BEHIND_EYES = 0.10  # m behind the eyes' middle: behind the ears (at 0.06, the jaw's angle, the hair hanging
# under the ears still left dark streaks down the neck's sides)
# The ears' folds the skin step did not take for skin (TRELLIS.2's dark crease along the lobe and the notch, joined to
# the beard at the jaw's corner) wear the ear's skin round them (`HeadPaint.ears_filled`): read as their own paint and
# as hair, the body's ear, never the head model's shape, laid the lobe a flat dark brown (#223 ears, 2026-12-01: 215
# such faces under the hoodie man's ears). The ears lie behind the beard's room (`beard.EARS_FRONT_M`) and
EAR_BACK_M = 0.045  # m in front of this behind the head's middle (his ears' faces to 2.3 cm behind it),
EAR_UNDER_EYES_M = 0.09  # and over this under the eyes (his lobes 8 cm under them; the neck under them is the neck's)
# A bob's or long hair's underside, where the skin turns under the hair's rim, wears TRELLIS.2's paint of the hair's
# inside: torn dark-brown patches (2026-12-01). On a person with no beard, hair facing down takes the hair's own colour (its upward-facing
# median) shaded by HAIR_UNDER_SHADE, eased in from level to HAIR_UNDER_FACING down, its relief eased out alike.
HAIR_UNDER_FACING = 0.5
HAIR_UNDER_SHADE = 0.6
KEPT_UNDER_HAIRLINE = 0.05  # m over the chin: the head's plain neck paint is looked for under this
PHOTO_MOST = 97  # percentile of the face texture's colour it is pressed to
NECK_UNDER_EYES = (2.4, 2.9)  # the photo's neck, in pupils' distances under the eyes
NECK_ACROSS = 0.3
# Only the patch's skin counts: a woman's white tee and an older woman's navy roll-neck under the chin would tone the
# body (2026-12-01). Skin is the cheek's hue within NECK_HUE degrees and at least NECK_CHROMA of its chroma (never
# lightness: the chin's shadow is skin); a patch under NECK_LEAST skin takes the cheek's own colour.
CHEEK_UNDER_EYES = (0.5, 0.9)  # pupils' distances under each eye, NECK_ACROSS / 2 either side of it
NECK_HUE = 15.0
NECK_CHROMA = 0.5
NECK_LEAST = 0.25
# The head model's piece SOMA is pulled onto and painted from: the route's own close-up head, whose neck is the hood's
# (torn, two-walled, standing off the neck), so only its faces over the jaw and beard line count. The bare-neck head
# (2026-11-30, skin1) gave a real neck but a narrower man's face; SOMA's own neck is the neck now.
CUT_UNDER_CHIN = 0.003  # m under the head's chin (its beard's underside)
CUT_RISE = 0.05  # the line rises this much (smoothstep) to the sides and back: under the ears and at the nape the
CUT_FRONT_DEGREES = 45.0  # head model's neck is the hood's; level within this of the face's way, risen by twice it
CLOTH_CHROMA = 8.0  # a head face whose paint is this colourless and lighter than CLOTH_LIGHT is cloth (a hood)
CLOTH_LIGHT = 40.0
LABEL_REACH = 0.015  # a head face this near a garment of the full-person model's (and nearer it than any other) is it
EDGE_ROUNDS = 10
BAKE_CAGE = 0.012  # m: a texel takes the head's colour where its normal, out or in, first meets the head within this
# (its closest place folded the lids', brows' and nose's paint over each other: the doubled brow, 2026-11-30)
RELIEF_SMOOTH = 12  # rounds of neighbours' means: the pulled surface's own lie off the head, taken off the relief
RELIEF_MOST = 0.004  # m either way the relief is clipped to (and finish.png's red channel spans)
HAIR_FOLDER = "hair"  # the hair step's folder (`__main__`: groom.npz, kept.glb) beside the head's
HAIR_ROUGHNESS = 0.75  # the hair's gloss (the head model's own 0.5 over the relief's bump read wet, 2026-11-30)
BEARD_ROUNDS = 80  # rounds of neighbours' means: the beard's own colour and its share round each point. Read off
# TRELLIS.2's paint where the photo does not see (the beard's underside, its rim) it drew as pale blots in a torn dark
# rim (2026-11-30): a beard point is never lighter than the beard round it, its share easing out past its edge
BEARD_DARK = 50  # percentile: the beard's colour round a point is its points' darker than this (the pale blots,
# half the beard's underside, lifted its mean so far that they stayed, 2026-11-30)
BEARD_SKIN_SHADE = 0.75  # the skin under a beard's strands: the face's own skin tone, even, darkened to this share
# (linear), the shade under the hair; the head model's speckled beard paint showed through as blotches, and at 0.5 a
# trimmed beard's cheeks drew a dark mass, not skin with hair (2026-12-01)
BEARD_FULL = 0.5  # a beard share (smoothed) from which the skin under it is all that shade, easing in under it
BEARD_INSET_M = 0.004  # the skin under a beard set in this far where it faces away from the front (its sides and under
# the jaw): the head model's beard is a shell at the beard's outer surface, and the strands grown on it stood a beard's
# length further out, a heavy mass below the jaw (2026-12-01)
INSET_ROUNDS = 12  # rounds of neighbours' means the set-in is smoothed over (the shell's lumps turn its normals)
MOUTH_HELD_M = 0.007  # the skin this close to SOMA's mouth bag's rim (the lips and their corners) is never laid
MOUTH_FADE_M = 0.014  # smooth or set in, the hold easing out over this past it: smoothed with the beard round them,
# the hoodie man's lips parted (beard4's C, 2026-12-01); eased over 5 mm the skin moved 4.6 mm within 4 mm of the hold,
# a soft ledge ringing the lips (beard5's H), over 14 mm 1.0 mm (beard6)
BEARD_SMOOTH_ROUNDS = 150  # rounds of neighbours' means the skin under a beard is laid smooth over (by its share eased
# to all of it at BEARD_FULL): the strands lie flat along the skin, and on the head model's beard lumps they went under
# at each rise and out at each hollow, dark tufts on bare patches (2026-12-01)
BEARD_UNDER_EYES = 0.03  # m: the beard is looked for under the eyes,
BEARD_BEHIND_EYES = 0.06  # and in front of this behind them (the nape's hair is no beard)
MIRROR_GAP = (0.1, 0.5)  # how much better the photo saw a place's mirror image across the face's midplane than the
# place (its share, or hair) before it takes some of that image, and then all: the thin dark mark is read off the photo,
# so past its front the hoodie man's left cheek behind the beard line carried none and drew bald while his right, seen,
# was full beard; spread from the seen beard round it, it stayed faint and pale (2026-11-30, #223). Taken wherever a
# place was seen under a fixed share, the face's own brows and lids took their mirror's and blurred (2026-11-30)


def soma_model(path=SOMA):
    """SOMA's neutral model in metres: (mean mid points at its T-pose, shape directions per standard deviation
    (shapes, points, 3), mid triangles, the low detail's mid point numbers, low triangles)."""
    model = np.load(path)
    mean = model["mean"].astype(float) / 100.0
    deviations = np.sqrt(model["eigenvalues"].astype(float))
    directions = model["shapedirs"].astype(float).reshape(len(deviations), -1, 3) * deviations[:, None, None] / 100.0
    return mean, directions, model["triangles"].astype(np.int64), model["lod_mid_to_low"].astype(np.int64), \
        model["triangles_low"].astype(np.int64)


def mid_weights(mean, low, low_faces, low_weights):
    """SOMA's weights on its mid points: each mid point's nearest place on the low surface (both at the mean's
    T-pose), the low triangle's corners' weights by its barycentric place."""
    surface = trimesh.Trimesh(mean[low], low_faces, process=False)
    places, _, triangles = trimesh.proximity.closest_point(surface, mean)
    shares = trimesh.triangles.points_to_barycentric(surface.triangles[triangles], places)
    shares = np.clip(shares, 0.0, None)
    shares /= shares.sum(1, keepdims=True)
    return np.einsum("pc,pcj->pj", shares, low_weights[low_faces[triangles]])


def rigid_fit(source, target):
    """The rotation and shift taking `source` onto `target` (least squares, no scale): a 4x4."""
    rotation = np.eye(3)
    if len(source) >= 3:
        _, rotation, _ = head_swap.similarity(source, target, scale=1.0)
    move = np.eye(4)
    move[:3, :3] = rotation
    move[:3, 3] = target.mean(0) - rotation @ source.mean(0)
    return move


def joint_moves(mean_low, posed_low, weights, parents, held=0.5):
    """Each joint's rigid move from SOMA's T-pose mean onto the posed low points: Procrustes on the points it holds
    over `held` (a joint holding too few takes its parent's), the mean first scaled to the posed body's height."""
    scale = np.ptp(posed_low[:, 1]) / np.ptp(mean_low[:, 1])
    moves = np.zeros((weights.shape[1], 4, 4))
    for joint in range(weights.shape[1]):
        mine = weights[:, joint] > held
        if mine.sum() >= 12:
            moves[joint] = rigid_fit(mean_low[mine] * scale, posed_low[mine])
        else:
            moves[joint] = np.nan
    for joint in range(weights.shape[1]):
        walk = joint
        while np.isnan(moves[joint]).any():
            walk = parents[walk]
            moves[joint] = moves[walk] if walk >= 0 else np.eye(4)
    scaled = np.diag([scale, scale, scale, 1.0])
    return moves @ scaled


def blended(points, weights, moves):
    """Linear blend skinning of `points` by `moves`."""
    homogeneous = np.c_[points, np.ones(len(points))]
    return np.einsum("pj,jab,pb->pa", weights, moves, homogeneous)[:, :3]


def turned(directions, weights, moves):
    """Shape directions (shapes, points, 3) turned as the skinning turns each point (its moves' blended 3x3)."""
    linear = np.einsum("pj,jab->pab", weights, moves[:, :3, :3])
    return np.einsum("pab,spb->spa", linear, directions)


def joint_rings(points, weights, bind, names, reach=RING_REACH):
    """Each kept joint's ring: the points within `reach` of it that it or its child holds (a list of index arrays,
    one per joint in `names`; empty for the free ones)."""
    rings = []
    for number, name in enumerate(names):
        near = np.linalg.norm(points - bind[number, :3, 3], axis=1) < reach
        held = weights[:, number] > 0.2
        free = any(name.endswith(part) for part in UNRINGED)
        rings.append(np.flatnonzero(near & held) if not free else np.zeros(0, int))
    return rings


def vertex_normals(points, faces):
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    found = np.zeros_like(points)
    for corner in range(3):
        np.add.at(found, faces[:, corner], face_normals)
    return found / np.maximum(np.linalg.norm(found, axis=1, keepdims=True), 1e-12)


class Reference:
    """The full-person model's surface where it pulls or bounds: points spread on its faces, each with its face's
    normal (turned outward from the body's middle: the shell is wound either way), its kind, ease and weight."""

    def __init__(self, mesh, labels, names, count=400000, seed=0):
        points, faces = trimesh.sample.sample_surface_even(mesh, count, seed=seed)
        label = labels[faces]
        normals = mesh.face_normals[faces]
        middle = points.mean(0)
        outward = (points - middle) * np.array([1.0, 0.0, 1.0])
        normals = np.where((np.einsum("ij,ij->i", normals, outward) < 0)[:, None], -normals, normals)
        unknown = sorted({str(name) for name in names} - set(KINDS))
        if unknown:
            raise SystemExit(f"labels body.KINDS does not name: {unknown}")
        kinds = np.array([KINDS[str(names[value - 1])] if value > 0 else ("none", 0.0, 0.0)
                          for value in range(int(label.max()) + 1)], dtype=object)
        self.points, self.normals = points, normals
        self.kind = np.array([kinds[value][0] for value in label])
        self.ease = np.array([float(kinds[value][1]) for value in label])
        self.weight = np.array([float(kinds[value][2]) for value in label])
        self.cloth = np.isin(self.kind, ("tight", "loose", "shoe"))
        hair = [number + 1 for number, name in enumerate(names) if str(name) in HAIR_LABELS]
        self.hair = np.isin(label, hair)
        self.tree = cKDTree(points)


def matches(reference, points, normals, pulling):
    """Each pulling body point's target on the reference (its nearest point there, moved its ease in along that
    point's normal), its normal and weight; only where the normals agree and within MATCH_REACH."""
    distance, nearest = reference.tree.query(points)
    agree = np.einsum("ij,ij->i", normals, reference.normals[nearest]) > NORMAL_AGREE
    weight = reference.weight[nearest] * (pulling & agree & (distance < MATCH_REACH))
    target = reference.points[nearest] - reference.normals[nearest] * reference.ease[nearest, None]
    return target, reference.normals[nearest], weight


def outside(reference, points):
    """How far each body point stands outside the garment over it less LEAST_CLEAR (positive: too far out; a point
    whose nearest place on the model is not a garment's, a hand or a face, is never outside), and that garment
    point's normal."""
    _, nearest = reference.tree.query(points)
    depth = np.einsum("ij,ij->i", points - reference.points[nearest], reference.normals[nearest]) + LEAST_CLEAR
    return np.where(reference.cloth[nearest], depth, -np.inf), reference.normals[nearest]


def shape_fitted(base, directions, faces, weights, names, bind, reference, rounds=FIT_ROUNDS):
    """The shape numbers (standard deviations) whose body (base + directions . numbers) lies in the reference as the
    module's step 3 says, by rounds of matching and linear least squares; (numbers, points, record)."""
    free = np.isin(np.array(names)[weights.argmax(1)], [side + joint for side in ("", "Left", "Right")
                                                         for joint in FREE_JOINTS + ARM_JOINTS])
    rings = [ring for ring in joint_rings(base, weights, bind, names) if len(ring)]
    numbers = np.zeros(len(directions))
    points = base.copy()
    record = []
    for _ in range(rounds):
        normals = vertex_normals(points, faces)
        target, target_normals, weight = matches(reference, points, normals, ~free)
        depth, cloth_normals = outside(reference, points)
        depth[free] = -np.inf
        rows, values = [], []
        pulled = np.flatnonzero(weight > 0)
        # point to plane: n . (base + D c - target) = 0
        rows.append(np.sqrt(weight[pulled])[:, None] * np.einsum("pk,spk->ps", target_normals[pulled],
                                                                  directions[:, pulled]))
        values.append(-np.sqrt(weight[pulled]) * np.einsum("pk,pk->p", target_normals[pulled],
                                                            base[pulled] - target[pulled]))
        past = np.flatnonzero(depth > 0)
        bound = np.sqrt(BOUND_WEIGHT)
        rows.append(bound * np.einsum("pk,spk->ps", cloth_normals[past], directions[:, past]))
        values.append(-bound * (np.einsum("pk,pk->p", cloth_normals[past], base[past] - points[past]) + depth[past]))
        for ring in rings:
            rows.append(np.sqrt(RING_WEIGHT * len(ring)) * directions[:, ring].mean(1).T)
            values.append(np.zeros(3))
        rows.append(PRIOR * np.eye(len(numbers)) * np.sqrt(len(pulled)))
        values.append(np.zeros(len(numbers)))
        numbers = np.clip(np.linalg.lstsq(np.vstack(rows), np.concatenate(values), rcond=None)[0],
                          -SHAPE_MOST, SHAPE_MOST)
        points = base + np.einsum("s,spk->pk", numbers, directions)
        record.append({"pulled": int(len(pulled)), "past": int(len(past)),
                       "past_most_m": round(float(depth.max()), 4)})
    return numbers, points, record


def neighbours(faces, count):
    """The points' adjacency as a row-normalised sparse matrix (each row the mean of its neighbours)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    graph = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    graph = ((graph + graph.T) > 0).astype(float)
    return sparse.diags(1.0 / np.maximum(np.asarray(graph.sum(1)).ravel(), 1.0)) @ graph


def soft_tissue(points, faces, weights, names, reference, rounds=TISSUE_SMOOTH):
    """SOMA's points moved along their normals by what the shape numbers left (module step 4); (points, offsets)."""
    normals = vertex_normals(points, faces)
    free = np.isin(np.array(names)[weights.argmax(1)], [side + joint for side in ("", "Left", "Right")
                                                         for joint in FREE_JOINTS])
    target, target_normals, weight = matches(reference, points, normals, ~free)
    distance, nearest = reference.tree.query(points)
    tissue = np.isin(reference.kind[nearest], ("skin", "tight")) & (weight > 0)
    offsets = np.where(tissue, np.einsum("ij,ij->i", target - points, normals), 0.0)
    offsets = np.clip(offsets, 0.0, TISSUE_MOST)
    average = neighbours(faces, len(points))
    for _ in range(rounds):
        offsets = np.where(free, 0.0, average @ offsets)
    depth, _ = outside(reference, points + normals * offsets[:, None])
    offsets = offsets - np.clip(depth, 0.0, offsets)  # never past a garment: the tissue taken back, never more
    return points + normals * offsets[:, None], offsets


def nearest_function(points):
    tree = cKDTree(points)
    return lambda queries: tree.query(queries)[1]


def head_placed(head_points, target, height, scales=np.arange(0.30, 0.58, 0.01), seed=0):
    """head_swap's placement (`fitted`) on numpy: at each scale the head model stood crown on crown and centred, then a
    rigid two-way trimmed ICP of its part over the chin onto `target` (the model's head, hair and all); the least
    miss's scale fitted once more. (scale, rotation, translation, rms)."""
    rng = np.random.default_rng(seed)
    crown = float(target[:, 1].max())
    chin = crown - head_swap.HEAD_SPAN * height
    target = target[target[:, 1] > chin]
    target = target[rng.choice(len(target), min(head_swap.FIT_POINTS, len(target)), replace=False)]
    source = head_points[rng.choice(len(head_points), min(5 * head_swap.FIT_POINTS, len(head_points)), replace=False)]
    head_crown = float(head_points[:, 1].max())
    middle = np.median(target, axis=0)

    def held_of(placed):
        held = np.zeros(len(placed), bool)
        held[rng.permutation(np.flatnonzero(placed[:, 1] > chin))[:head_swap.FIT_POINTS]] = True
        return held

    def fit_at(scale, rounds):
        upper = source[source[:, 1] > head_crown - head_swap.HEAD_SPAN * height / scale]
        shift = np.array([middle[0] - scale * np.median(upper[:, 0]), crown - scale * head_crown,
                          middle[2] - scale * np.median(upper[:, 2])])
        return head_swap.trimmed_icp(source, target, (scale, np.eye(3), shift), nearest_function, held_of, rounds,
                                     free_scale=False)

    misses = np.array([fit_at(scale, head_swap.SCAN_ROUNDS)[3] for scale in scales])
    return fit_at(head_swap.lowest(scales, misses), head_swap.ICP_ROUNDS)


def lift_of(turned, bind):
    """The degrees a joint posed at `turned` (its world 3x3) turns a front laid level (+z) at its `bind` up."""
    front = turned @ np.linalg.inv(bind) @ np.array([0.0, 0.0, 1.0])
    return float(np.degrees(np.arcsin(np.clip(front[1], -1.0, 1.0))))


def standing_lift(document, blob, names, parents, bind):
    """The degrees the STANDING clip's first frame turns the Head joint's level front up from the bind."""
    animation = next(found for found in document["animations"] if found["name"].startswith(STANDING))
    worlds = still_rig.clip_worlds(document, blob, animation, names, parents)
    head = names.index("Head")
    return lift_of(worlds[0, head, :3, :3], bind[head, :3, :3])


def pitch_laid(head_points, placement, up):
    """The placement (scale, rotation, translation, rms) with the head model's front (its +z) turned to `up` degrees
    over level, about the placed head's middle round the level line across the face (its way across kept)."""
    scale, rotation, translation, rms = placement
    front = rotation @ np.array([0.0, 0.0, 1.0])
    pitch = np.degrees(np.arcsin(np.clip(front[1], -1.0, 1.0)))
    across = np.cross(front, [0.0, 1.0, 0.0])
    across /= np.linalg.norm(across)
    turn = trimesh.transformations.rotation_matrix(np.radians(up - pitch), across)[:3, :3]
    middle = head_swap.moved(head_points, scale, rotation, translation).mean(0)
    return scale, turn @ rotation, middle + turn @ (translation - middle), rms


def head_laid(head_points, reference, height, up):
    """The head model placed on the full model's head (`head_placed`, module step 5), its front laid `up` degrees
    over level (`pitch_laid`), and its chin's level there: (placement (scale, rotation, translation, rms), the chin's
    level, the head's axis (x, z))."""
    target = reference.points[np.isin(reference.kind, ("skin", "none"))
                              & (reference.points[:, 1] > height * (1 - 2 * head_swap.HEAD_SPAN))]
    placement = pitch_laid(head_points, head_placed(head_points, target, height), up)
    placed = head_swap.moved(head_points, *placement[:3])
    crown = float(placed[:, 1].max())
    axis = np.median(target[target[:, 1] > crown - head_swap.HEAD_SPAN * height][:, [0, 2]], axis=0)
    depth, _ = head_swap.chin_under_crown((crown - placed[:, 1]) / height, (placed[:, 2] - axis[1]) / height,
                                          (placed[:, 0] - axis[0]) / height)
    return placement, crown - depth * height, axis


def paint_of(mesh):
    """Each face's paint (sRGB 0 to 1) at its middle's texture place."""
    picture = np.asarray(mesh.visual.material.baseColorTexture.convert("RGB"), float) / 255.0
    return still_rig.bilinear(picture, mesh.visual.uv[mesh.faces].mean(1))


def is_cloth(paint):
    """Which paints are cloth: colourless and light (a grey hood), never skin, hair or a beard."""
    lab = head_swap.lab_of(paint)
    return (np.hypot(lab[:, 1], lab[:, 2]) < CLOTH_CHROMA) & (lab[:, 0] > CLOTH_LIGHT)


def welded(points, faces, reach=1e-7):
    """Points this close made one: the faces on the welded points (glTF splits points at its UV seams)."""
    keys = np.round(points / max(reach, 1e-12)).astype(np.int64)
    _, number = np.unique(keys, axis=0, return_inverse=True)
    return number.ravel()[faces]


def largest_piece(faces, kept):
    """`kept` (faces) reduced to its largest edge-connected piece."""
    chosen = np.flatnonzero(kept)
    mesh = trimesh.Trimesh(vertices=np.zeros((faces.max() + 1, 3)), faces=faces[chosen], process=False)
    pieces = trimesh.graph.connected_components(mesh.face_adjacency, nodes=np.arange(len(chosen)))
    found = np.zeros(len(faces), bool)
    found[chosen[max(pieces, key=len)]] = True
    return found


def edge_smoothed(faces, kept, rounds=EDGE_ROUNDS):
    """`kept` (faces) with its ragged edge worn down: `rounds` times, every kept face with two or more open edges
    (a tooth, a one-face strip) let go."""
    kept = kept.copy()
    for _ in range(rounds):
        chosen = np.flatnonzero(kept)
        sides = np.sort(np.concatenate([faces[chosen][:, [0, 1]], faces[chosen][:, [1, 2]],
                                        faces[chosen][:, [2, 0]]]), 1)
        _, inverse, counts = np.unique(sides, axis=0, return_inverse=True, return_counts=True)
        open_sides = (counts[inverse.ravel()] == 1).reshape(3, -1).sum(0)
        if not (open_sides >= 2).any():
            break
        kept[chosen[open_sides >= 2]] = False
    return kept


def line_rise(points, axis, front, rise=CUT_RISE, degrees=CUT_FRONT_DEGREES):
    """How far the jaw and beard line stands over its level at each point: none within `degrees` of the face's way
    round the head's `axis` (x, z), risen `rise` (smoothstep) by twice that to the sides and back (step 1, round 3:
    cut level, the head model's hood stood as flaps behind the ears and a torn edge across the nape)."""
    offset = points[:, [0, 2]] - axis
    facing = np.array([front[0], front[2]]) / max(float(np.hypot(front[0], front[2])), 1e-12)
    turn = np.degrees(np.abs(np.arctan2(offset[:, 0] * facing[1] - offset[:, 1] * facing[0], offset @ facing)))
    return rise * smoothstep((turn - degrees) / degrees)


def head_piece(points, faces, paint, level, axis, front, reference):
    """The head model's faces SOMA is pulled onto and painted from: over the jaw and beard line (`level` plus
    `line_rise`), not cloth by their paint (`is_cloth`, never where the full-person model's nearest face is hair:
    an older woman's grey hair read as a grey hood and the piece lost the head's top, 2026-12-01) nor by the
    full-person model's labels (a face within LABEL_REACH of a garment's surface: a hood's dark inside, the collar at
    the nape), their largest piece (joined across the glTF's UV seams), its ragged edge worn (`edge_smoothed`)."""
    middles = points[faces].mean(1)
    distance, nearest = reference.tree.query(middles)
    garment = reference.cloth[nearest] & (distance < LABEL_REACH)
    cloth = is_cloth(paint) & ~reference.hair[nearest]
    over = middles[:, 1] > level + line_rise(middles, axis, front)
    joined = welded(points, faces)
    return largest_piece(joined, edge_smoothed(joined, largest_piece(joined, over & ~cloth & ~garment)))


def corner_places(model):
    """SOMA's texture places (its `st` map, u over its tiles) per triangle corner: each triangle is half of its quad,
    its corners found among the quad's (the quad's face-varying places)."""
    quads = model["face_vert_indices"].reshape(-1, 4)
    places = model["uv_coord_st"][model["uv_indices_st"].reshape(-1, 4)].astype(float)
    triangles = model["triangles"]
    quad = np.arange(len(triangles)) // 2
    corner = np.argmax(quads[quad][:, None, :] == triangles[:, :, None], axis=2)
    return places[quad[:, None], corner]


def smoothstep(share):
    share = np.clip(share, 0.0, 1.0)
    return share * share * (3.0 - 2.0 * share)


def share_down(heights, top, band):
    """1 from `top` up, easing (smoothstep) to 0 `band` under it."""
    return smoothstep((np.asarray(heights, float) - (top - band)) / band)


def refined(points, faces, places, marked):
    """One round of red-green refinement: the `marked` faces split in four at their edges' middles (and every face
    two of whose edges are split, closed over until none is left), a face with one split edge halved; its corners'
    texture places split alike. (points, faces, places, parents: a sparse (new points, old points) matrix each new
    point's row averaging its edge's two ends, each old point its own)."""
    marked = marked.copy()
    keys = np.sort(np.stack([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]], 1), 2).reshape(-1, 2)
    edges, edge_of = np.unique(keys, axis=0, return_inverse=True)
    edge_of = edge_of.reshape(-1, 3)
    while True:
        split = np.zeros(len(edges), bool)
        split[edge_of[marked].ravel()] = True
        count = split[edge_of].sum(1)
        grow = ~marked & (count >= 2)
        if not grow.any():
            break
        marked |= grow
    chosen = np.flatnonzero(split)
    number = np.full(len(edges), -1)
    number[chosen] = len(points) + np.arange(len(chosen))
    rows = np.r_[np.arange(len(points)), np.repeat(number[chosen], 2)]
    columns = np.r_[np.arange(len(points)), edges[chosen].ravel()]
    shares = np.r_[np.ones(len(points)), np.full(2 * len(chosen), 0.5)]
    parents = sparse.csr_matrix((shares, (rows, columns)), shape=(len(points) + len(chosen), len(points)))
    middles = number[edge_of]  # (faces, 3): the middle of the edge from corner k to k + 1
    middle_places = (places + places[:, [1, 2, 0]]) / 2.0
    out_faces, out_places = [faces[count == 0]], [places[count == 0]]
    red = np.flatnonzero(marked)
    a, b, c = faces[red, 0], faces[red, 1], faces[red, 2]
    ab, bc, ca = middles[red, 0], middles[red, 1], middles[red, 2]
    pa, pb, pc = places[red, 0], places[red, 1], places[red, 2]
    qab, qbc, qca = middle_places[red, 0], middle_places[red, 1], middle_places[red, 2]
    out_faces += [np.c_[a, ab, ca], np.c_[ab, b, bc], np.c_[ca, bc, c], np.c_[ab, bc, ca]]
    out_places += [np.stack(corners, 1) for corners in ((pa, qab, qca), (qab, pb, qbc), (qca, qbc, pc),
                                                        (qab, qbc, qca))]
    green = np.flatnonzero(~marked & (count == 1))
    side = np.argmax(split[edge_of[green]], axis=1)
    turn = (side[:, None] + np.arange(3)) % 3
    corners = faces[green[:, None], turn]
    corner_places_ = places[green[:, None], turn]
    middle = middles[green, side]
    middle_place = middle_places[green, side]
    out_faces += [np.c_[corners[:, 0], middle, corners[:, 2]], np.c_[middle, corners[:, 1], corners[:, 2]]]
    out_places += [np.stack([corner_places_[:, 0], middle_place, corner_places_[:, 2]], 1),
                   np.stack([middle_place, corner_places_[:, 1], corner_places_[:, 2]], 1)]
    return parents @ points, np.concatenate(out_faces), np.concatenate(out_places), parents


def closest_on_triangles(points, first, second, third):
    """The closest point on each triangle (`first`, `second`, `third` its corners, row by row) to each point and its
    barycentric shares (Ericson's regions)."""
    def dot(left, right):
        return np.einsum("ij,ij->i", left, right)
    ab, ac = second - first, third - first
    ap, bp, cp = points - first, points - second, points - third
    d1, d2, d3, d4, d5, d6 = dot(ab, ap), dot(ac, ap), dot(ab, bp), dot(ac, bp), dot(ab, cp), dot(ac, cp)
    va, vb, vc = d3 * d6 - d5 * d4, d5 * d2 - d1 * d6, d1 * d4 - d3 * d2
    with np.errstate(divide="ignore", invalid="ignore"):
        total = va + vb + vc
        v, w = vb / np.where(total == 0, 1.0, total), vc / np.where(total == 0, 1.0, total)
        shares = np.c_[1.0 - v - w, v, w]
        cases = [(va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0),
                 (vb <= 0) & (d2 >= 0) & (d6 <= 0),
                 d6 >= 0,
                 (vc <= 0) & (d1 >= 0) & (d3 <= 0),
                 (d3 >= 0) & (d4 <= d3),
                 (d1 <= 0) & (d2 <= 0)]
        along_bc = (d4 - d3) / np.where((d4 - d3) + (d5 - d6) == 0, 1.0, (d4 - d3) + (d5 - d6))
        along_ac = d2 / np.where(d2 - d6 == 0, 1.0, d2 - d6)
        along_ab = d1 / np.where(d1 - d3 == 0, 1.0, d1 - d3)
        zero = np.zeros(len(points))
        values = [np.c_[zero, 1.0 - along_bc, along_bc], np.c_[1.0 - along_ac, zero, along_ac],
                  np.c_[zero, zero, zero + 1.0], np.c_[1.0 - along_ab, along_ab, zero],
                  np.c_[zero, zero + 1.0, zero], np.c_[zero + 1.0, zero, zero]]
    for case, value in zip(cases[:2], values[:2]):
        shares = np.where(case[:, None], value, shares)
    shares = np.where((cases[2] & (d5 <= d6))[:, None], values[2], shares)
    for case, value in zip(cases[3:], values[3:]):
        shares = np.where(case[:, None], value, shares)
    return shares[:, :1] * first + shares[:, 1:2] * second + shares[:, 2:] * third, shares


class Surface:
    """A triangle mesh's closest points, its triangles found among the CANDIDATES nearest middles (WIDER for a query
    none of them agrees with)."""
    CANDIDATES = 8
    WIDER = 64

    def __init__(self, points, faces):
        self.points, self.faces = points, faces
        self.tree = cKDTree(points[faces].mean(1))
        normals = np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
        self.normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-20)

    def closest(self, queries, normals=None, chunk=100000):
        """(places, triangles, barycentric shares, distances) of `queries` on the surface; with `normals` (one per
        query) only on triangles that agree with them by MATCH_AGREE either way round (a texel by the inner corner of
        the eye read the socket's inner wall behind it, lit up by its paint's gain: a glowing spot on the nose's
        bridge, 2026-11-30), looked for among WIDER candidates where none of the nearest agrees, and the closest of
        any way where none of those does either. A query left without a triangle read the first triangle with no
        share of any corner: black paint, or the first face's, in the ears' folds (#223 ears, 2026-12-01)."""
        places, triangles, shares, best = self.among(queries, normals, self.CANDIDATES, chunk)
        lost = ~np.isfinite(best)
        if normals is not None and lost.any():
            wider = self.among(queries[lost], normals[lost], self.WIDER, chunk)
            for into, value in zip((places, triangles, shares, best), wider):
                into[lost] = value
            lost = ~np.isfinite(best)
            if lost.any():
                anyway = self.among(queries[lost], None, self.CANDIDATES, chunk)
                for into, value in zip((places, triangles, shares, best), anyway):
                    into[lost] = value
        return places, triangles, shares, best

    def among(self, queries, normals, count, chunk):
        """`closest` over the `count` nearest middles alone: a query none of them agrees with keeps an infinite
        distance."""
        found = [[], [], [], []]
        count = min(count, len(self.faces))
        for start in range(0, len(queries), chunk):
            part = queries[start:start + chunk]
            candidates = self.tree.query(part, count)[1].reshape(len(part), count)
            best = np.full(len(part), np.inf)
            places, triangles, shares = np.zeros_like(part), np.zeros(len(part), int), np.zeros((len(part), 3))
            for column in range(count):
                corners = self.points[self.faces[candidates[:, column]]]
                place, share = closest_on_triangles(part, corners[:, 0], corners[:, 1], corners[:, 2])
                distance = np.linalg.norm(part - place, axis=1)
                if normals is not None:
                    agree = np.abs(np.einsum("ij,ij->i", normals[start:start + chunk],
                                             self.normals[candidates[:, column]])) > MATCH_AGREE
                    distance = np.where(agree, distance, np.inf)
                nearer = distance < best
                best[nearer], places[nearer] = distance[nearer], place[nearer]
                triangles[nearer], shares[nearer] = candidates[nearer, column], share[nearer]
            for into, value in zip(found, (places, triangles, shares, best)):
                into.append(value)
        return tuple(np.concatenate(value) for value in found)


def face_frame(rotation):
    """The head model's across, up and front (its glTF x, y, z) as laid (`rotation`): rows of a 3x3."""
    return rotation.T.copy()


def lid_openings(head_mesh, eye_mesh, centres, frame, half=OPENING_HALF, cells=OPENING_CELLS):
    """Each eye's lid opening as the head model shows it from the front: rays along the face's back from a grid
    `half` either side of each eyeball's middle (`centres`) whose first hit is the eye (ball or cornea) and not the
    head; the opening's largest piece, and the ring of cells round it that meet the head (the lid's margin). Per eye
    (the margin's points on the head, their places in the face's plane)."""
    across, up, front = frame
    steps = np.linspace(-half, half, cells)
    grid_across, grid_up = np.meshgrid(steps, steps, indexing="ij")
    openings = []
    for centre in centres:
        origins = (centre + front * 0.1 + grid_across.ravel()[:, None] * across + grid_up.ravel()[:, None] * up)
        directions = np.tile(-front, (len(origins), 1))
        head_reach, head_hit = np.full(len(origins), np.inf), np.zeros((len(origins), 3))
        locations, rays, _ = head_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        head_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        head_hit[rays] = locations
        eye_reach = np.full(len(origins), np.inf)
        locations, rays, _ = eye_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        eye_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        opening = (eye_reach < head_reach).reshape(cells, cells)
        pieces, count = ndimage.label(opening)
        if not count:
            raise SystemExit(f"no lid opening shows the eye at {np.round(centre, 3)}")
        largest = 1 + int(np.argmax(ndimage.sum(opening, pieces, range(1, count + 1))))
        opening = pieces == largest
        ring = (ndimage.binary_dilation(opening) & ~opening).ravel() & np.isfinite(head_reach)
        openings.append((head_hit[ring], np.c_[grid_across.ravel()[ring], grid_up.ravel()[ring]]))
    return openings


def turns_round(flat):
    """Each point's turn round its loop's middle in the face's plane, the loop scaled to a unit circle (its spread
    across and up)."""
    scaled = (flat - flat.mean(0)) / np.maximum(flat.std(0), 1e-9)
    return np.arctan2(scaled[:, 1], scaled[:, 0])


def margin_targets(margin_flat, ring_points, ring_flat):
    """Each SOMA lid-margin point's place on the head's lid margin: the ring point at its turn round the opening
    (`turns_round`, both in the face's plane)."""
    gap = turns_round(margin_flat)[:, None] - turns_round(ring_flat)[None]
    return ring_points[np.argmin(np.abs((gap + np.pi) % (2 * np.pi) - np.pi), axis=1)]


def nose_tip(points, eyes_middle, frame):
    """The most forward point within NOSE_ACROSS of the middle between the eyes and NOSE_UNDER_EYES under them."""
    across, up, front = frame
    relative = points - eyes_middle
    rise = relative @ up
    near = (np.abs(relative @ across) < NOSE_ACROSS) & (rise < -NOSE_UNDER_EYES[0]) & (rise > -NOSE_UNDER_EYES[1])
    if not near.any():
        raise SystemExit("no nose under the eyes")
    return points[near][np.argmax(relative[near] @ front)]


def head_box(points, eyes_middle, frame, levels=BOX_LEVELS, band=BOX_BAND):
    """The head's back and top on its middle line (within `band` of the face's middle across): its backmost point at
    each of `levels` over the eyes (within `band`), and its highest point."""
    across, up, front = frame
    relative = points - eyes_middle
    middle = np.abs(relative @ across) < band
    found = []
    for level in levels:
        near = middle & (np.abs(relative @ up - level) < band)
        if not near.any():
            raise SystemExit(f"no back of the head {level} m over the eyes")
        found.append(points[near][np.argmin(relative[near] @ front)])
    found.append(points[middle][np.argmax(relative[middle] @ up)])
    return np.array(found)


def depth_profile(mesh, start, heights, frame):
    """The head `mesh` met down a column: rays along the face's back from in front of `start` moved each of `heights`
    up. (each ray's hit, nan where it meets nothing; its depth along the face's front, nan there too)."""
    _, up, front = frame
    origins = start + front * 0.1 + np.asarray(heights)[:, None] * up
    hits = np.full((len(origins), 3), np.nan)
    locations, rays, _ = mesh.ray.intersects_location(origins, np.tile(-front, (len(origins), 1)),
                                                      multiple_hits=False)
    hits[rays] = locations
    return hits, hits @ front


def creases(forward, deep=SEAM_DEEP_M):
    """The indices of a depth profile's creases: its smoothed depth's local minima at least `deep` under the lower of
    the bulges either side (a ray meeting nothing counts as the deepest)."""
    filled = np.where(np.isfinite(forward), forward, np.nanmin(forward) if np.isfinite(forward).any() else 0.0)
    smooth = ndimage.uniform_filter1d(filled, SEAM_SMOOTH, mode="nearest")
    found, _ = signal.find_peaks(-smooth, prominence=deep)
    return found


def mouth_middle(rim, frame):
    """SOMA's lip seam's middle: the mean of its mouth `rim` points within MOUTH_MIDDLE_M of the rim's middle across
    (the upper and the lower lip's)."""
    offsets = (rim - rim.mean(0)) @ frame[0]
    return rim[np.abs(offsets - np.median(offsets)) < MOUTH_MIDDLE_M].mean(0)


def lip_seam(mesh, nose, near, half_width, frame):
    """The head model's lip seam: down the column through its `nose` tip, the crease nearest `near` (SOMA's mouth's
    middle as first fitted; the nostrils' and the chin's creases lie a centimetre and more either side of it) within
    SEAM_UNDER_NOSE_M; then followed out either side to `half_width` across, each column's deepest place within
    SEAM_FOLLOW_M of the one before (level with it where none lies inside that). (each column's offset across from the
    nose, its seam point: sorted across)."""
    across, up, _ = frame
    heights = -np.arange(0.0, SEAM_UNDER_NOSE_M, SEAM_STEP_M)
    hits, forward = depth_profile(mesh, nose, heights, frame)
    found = [index for index in creases(forward) if np.isfinite(hits[index]).all()]
    if not found:
        raise SystemExit(f"no lip seam under the nose's tip at {np.round(nose, 3)}")
    middle = min(found, key=lambda index: abs(heights[index] - (near - nose) @ up))
    columns, seams = [0.0], [hits[middle]]
    window = np.arange(-SEAM_FOLLOW_M, SEAM_FOLLOW_M + 1e-9, SEAM_STEP_M)
    for side in (-1.0, 1.0):
        height = heights[middle]
        for step in range(1, int(np.ceil(half_width / SEAM_COLUMN_M)) + 1):
            offset = side * step * SEAM_COLUMN_M
            column_hits, column_forward = depth_profile(mesh, nose + offset * across, height + window, frame)
            if not np.isfinite(column_forward).any():
                continue
            smooth = ndimage.uniform_filter1d(np.where(np.isfinite(column_forward), column_forward, np.inf),
                                              SEAM_SMOOTH, mode="nearest")
            deepest = int(np.argmin(smooth))
            if deepest in (0, len(window) - 1):  # no crease in reach: the line runs on level, never off down a slope
                deepest = len(window) // 2
            if not np.isfinite(column_hits[deepest]).all():
                continue
            height = height + window[deepest]
            columns.append(offset)
            seams.append(column_hits[deepest])
    order = np.argsort(columns)
    return np.asarray(columns)[order], np.asarray(seams)[order]


def seam_pins(rim, nose, columns, seams, frame):
    """Each SOMA mouth `rim` point's pin: the head's lip seam (`lip_seam`'s `columns` and `seams`) at the point's own
    offset across from the `nose` tip, so the upper and the lower lip meet on it."""
    offsets = (rim - nose) @ frame[0]
    return np.column_stack([np.interp(offsets, columns, seams[:, axis]) for axis in range(3)])


def affine_fit(source, target):
    """The least-squares affine move taking `source` onto `target` (rows): (3x3, shift)."""
    solved = np.linalg.lstsq(np.c_[source, np.ones(len(source))], target, rcond=None)[0]
    return solved[:3].T, solved[3]


def graph_laplacian(faces, count):
    """The mesh's graph Laplacian (each point's degree less its neighbours), sparse."""
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), 1), axis=0)
    adjacency = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    adjacency = adjacency + adjacency.T
    return sparse.diags(np.asarray(adjacency.sum(1)).ravel()) - adjacency


def pulled(points, faces, fixed, matched_of, weights=PULL_WEIGHTS):
    """The points moved toward their targets by rounds of a smooth move: each round the move that is smooth over the
    mesh (its graph Laplacian) and reaches each matched point's target (`matched_of(points)`: targets and which are
    matched) by the round's weight, the `fixed` points held where they are. Never pulled harder than the last weight:
    laid exactly on the head model, the lids' corners, the nostrils and the lips' corners folded (2026-11-30)."""
    laplacian = graph_laplacian(faces, len(points))
    current = points.copy()
    for weight in weights:
        targets, matched = matched_of(current)
        strength = weight * np.asarray(matched, float)
        goal = np.where(strength[:, None] > 0, targets - current, 0.0)
        strength[fixed], goal[fixed] = PIN_WEIGHT, 0.0
        solve = splinalg.factorized((laplacian + sparse.diags(strength)).tocsc())
        current = current + np.column_stack([solve(strength * goal[:, axis]) for axis in range(3)])
    return current


def on_head(surface, matchable, faces, reach=None, agree=MATCH_AGREE):
    """`pulled`'s matcher: each `matchable` point's closest place on the head's `surface`, matched within `reach`
    where the point's normal and the head's face there agree (either way round: the head's faces are wound either
    way)."""
    def matched_of(current):
        places, triangles, _, distance = surface.closest(current)
        agreeing = np.abs(np.einsum("ij,ij->i", vertex_normals(current, faces), surface.normals[triangles])) > agree
        return places, matchable & (distance < (MATCH_MOST if reach is None else reach)) & agreeing
    return matched_of


def on_bared(haired, hair, bared, matchable, faces, reach=MATCH_MOST, agree=MATCH_AGREE):
    """`pulled`'s matcher for a head whose hair is regrown as strands (#223 layer 3): each `matchable` point's closest
    place on the `haired` piece as `on_head` finds it, unless that place is on a `hair` face: then its closest place
    on the `bared` head (the hair step's scalp and neck tube). Matched on the bared head alone, the scalp patch closing
    a bob runs inside the jaw and drew the chin 1.3 cm in, opening the mouth (2026-12-01)."""
    def matched(current):
        normals = vertex_normals(current, faces)
        places, triangles, _, distance = haired.closest(current)
        agreeing = np.abs(np.einsum("ij,ij->i", normals, haired.normals[triangles])) > agree
        hairy = np.flatnonzero(hair[triangles])
        bare_places, bare_triangles, _, bare_distance = bared.closest(current[hairy])
        places, distance = places.copy(), distance.copy()
        places[hairy], distance[hairy] = bare_places, bare_distance
        agreeing[hairy] = np.abs(np.einsum("ij,ij->i", normals[hairy], bared.normals[bare_triangles])) > agree
        return places, matchable & (distance < reach) & agreeing
    return matched


def pinned_to(matched_of, kept, pins, pull=PIN_PULL):
    """`pulled`'s matcher with the `kept` points matched to their `pins` `pull` times as hard (SOMA's lid margins to
    the head's lid margins), every other point as `matched_of` says. The margins are eye-bag points, never skin, so
    the pull matched none of them and they rode the lids' skin onto the head's lids: the stairwell woman's openings
    20 mm tall against the head's 12, a stare (women round 1, 2026-12-01)."""
    def matched(current):
        targets, matching = matched_of(current)
        targets, matching = targets.copy(), np.asarray(matching, float).copy()
        targets[kept], matching[kept] = pins, pull
        return targets, matching
    return matched


def unmatched(current):
    """`pulled`'s matcher matching nothing: each point its own place, none matched."""
    return current, np.zeros(len(current), bool)


def landmarks_laid(points, faces, fixed, kept, pins, weight=LAY_WEIGHT):
    """The `points` moved by the smooth move (`pulled`'s graph Laplacian, one round of `weight`) taking the `kept`
    points onto their `pins` (`pinned_to`), the `fixed` points held: the lid margins and the mouth rim laid on the
    head's before any skin point is matched to its closest place, so the lips meet the head's lips."""
    return pulled(points, faces, fixed, pinned_to(unmatched, kept, pins), (weight,))


def rims_carried(before, after, faces, bags):
    """Each bag (the two eye bags apart, the mouth bag) carried whole by the similarity its rim took in the pull: a
    bag left to the smooth move alone was dragged out through the nose's bridge (2026-11-30)."""
    moved = after.copy()
    for column in range(bags.shape[1]):
        own = faces[bags[:, column][faces].all(1)]
        graph = sparse.csr_matrix((np.ones(own.size), (own.ravel(), own[:, [1, 2, 0]].ravel())),
                                  shape=(len(before), len(before)))
        pieces = csgraph.connected_components(graph, directed=False)[1]
        for loop in [found for found in boundary_loops(own) if len(found) > 8]:
            mine = bags[:, column] & (pieces == pieces[loop[0]])
            mine[loop] = False
            moved[mine] = head_swap.moved(before[mine], *head_swap.similarity(before[loop], after[loop]))
    return moved


def turned_over(before, after, faces, kept):
    """How many of the `kept` faces the pull turned over (their normal now against their own before it)."""
    def normals(points):
        return np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    return int((np.einsum("ij,ij->i", normals(before), normals(after)) < 0)[kept].sum())


def untangled(before, after, faces, movable, rounds=UNTANGLE_ROUNDS):
    """The pulled surface with its turned faces relaxed: each round the `movable` corners of every face turned over
    (against its own normal before the pull) and their neighbours moved halfway to their neighbours' middle, until
    none is turned or the rounds run out. Laid on the head, the hollows' rims (the nostrils', the lids' corners, the
    lips' corners) crossed the skin round them and their insides showed, 2026-11-30."""
    average = neighbours(faces, len(after))
    adjacency = (average > 0).astype(float)
    current = after.copy()

    def turned(points):
        def normals(of):
            return np.cross(of[faces[:, 1]] - of[faces[:, 0]], of[faces[:, 2]] - of[faces[:, 0]])
        return np.einsum("ij,ij->i", normals(before), normals(points)) < 0
    for _ in range(rounds):
        over = turned(current)
        if not over.any():
            break
        corners = np.zeros(len(current))
        corners[faces[over].ravel()] = 1.0
        moving = ((adjacency @ corners + corners) > 0) & movable
        current[moving] += 0.5 * (average @ current - current)[moving]
    return current


def over_neck(laid, frame, chin):
    """How far each `laid` point lies over the neck, in the face's `frame` (across, up, ahead): whole at the neck's
    front (the frontmost laid point of its NECK_COLUMN across, LEDGE_BAND under the `chin`) and behind it, none
    NECK_REACH in front of it or past the neck's sides."""
    across, _, ahead = frame
    ring = np.abs(laid[:, 1] - (chin - LEDGE_BAND)) < NECK_COLUMN / 2.0
    if not ring.any():
        return np.zeros(len(laid))
    columns = np.floor(laid[ring] @ across / NECK_COLUMN).astype(int)
    found = np.unique(columns)
    fronts = np.array([(laid[ring][columns == column] @ ahead).max() for column in found])
    front = np.interp(laid @ across / NECK_COLUMN, found + 0.5, fronts, left=-np.inf, right=-np.inf)
    return smoothstep(np.clip((front + NECK_REACH - laid @ ahead) / NECK_REACH, 0.0, 1.0))


def ledge_band(points, laid, faces, frame, chin):
    """Each of SOMA's `points`' share of the ledges' easing: whole from LEDGE_BAND under the head's `chin` height
    (where the skin faces the `frame`'s ahead; LEDGE_OVER_CHIN over it where it is `laid` over the neck, `over_neck`,
    and LEDGE_NAPE_RISE more where it faces back) down to LEDGE_UNDER_CHIN under the chin, none at the chin where it
    faces the front in front of the neck, so the chin's own underside keeps its shape and the head's underside over
    the neck meets it without a shelf."""
    backward = np.clip(-(vertex_normals(points, faces) @ frame[2]), 0.0, 1.0)
    top = chin + LEDGE_OVER_CHIN * np.maximum(backward, over_neck(laid, frame, chin)) + LEDGE_NAPE_RISE * backward
    return (1.0 - share_down(points[:, 1], top, LEDGE_BAND)) * share_down(points[:, 1], chin - LEDGE_UNDER_CHIN,
                                                                         LEDGE_BAND)


def ledges_eased(start, laid, faces, band, rounds=LEDGE_ROUNDS):
    """The pull's move smoothed over the mesh `rounds` times within `band` (eased in by it): the head model's hair and
    beard are shells standing off its skin, and laid on them the nape and the throat took their lower rims as a
    ledge, a line all round (2026-11-30)."""
    move = laid - start
    average = neighbours(faces, len(start))
    for _ in range(rounds):
        move = move + band[:, None] * (average @ move - move)
    return start + move


def bags_in_balls(points, interior, balls):
    """The eye bags' `interior` points (all but their rims, the lid margins) laid on the nearest eyeball, EYE_INSIDE
    of its radius: the socket hugs the ball behind the opening. Left where the pull put them, a bag lay a few mm under
    the nose's bridge and the light under the skin came through it from the eye's opening as a green glow
    (2026-11-30). `balls`: (middle, radius, front) per eye."""
    moved = points.copy()
    middles = np.array([ball[0] for ball in balls])
    nearest = np.argmin(np.linalg.norm(points[:, None] - middles[None], axis=2), axis=1)
    for number, (middle, radius, _) in enumerate(balls):
        mine = interior & (nearest == number)
        offset = moved[mine] - middle
        moved[mine] = middle + offset / np.maximum(np.linalg.norm(offset, axis=1, keepdims=True), 1e-9) * radius \
            * EYE_INSIDE
    return moved


def mouth_drawn_in(points, interior, rim, front):
    """The mouth bag's `interior` points drawn MOUTH_SHRINK toward its `rim`'s middle and MOUTH_BACK behind it: a bag
    as deep as SOMA's lay under the lower lip and chin, its light under the skin a green glow (2026-11-30)."""
    moved = points.copy()
    middle = points[rim].mean(0)
    moved[interior] = middle + (points[interior] - middle) * MOUTH_SHRINK - front * MOUTH_BACK
    return moved


def eyeballs(eye_points, placement):
    """Each eyeball's (middle, radius, front) as laid: eyes.npz's ball points split at their middle across."""
    scale, rotation, translation = placement
    across, _, front = face_frame(rotation)
    laid = head_swap.moved(eye_points, scale, rotation, translation)
    side = (laid - laid.mean(0)) @ across > 0
    balls = []
    for half in (side, ~side):
        middle = laid[half].mean(0)
        balls.append((middle, float(np.median(np.linalg.norm(laid[half] - middle, axis=1))), front))
    return balls


def soma_head(points, faces, places, weights, bags, chin):
    """SOMA's head and neck refined (module step 5): HEAD_ROUNDS rounds of `refined`, the first over every face the
    pull reaches, the next from FINE_UNDER_CHIN under the `chin` up. (points, faces, places, weights, bags: each
    point's (eye bag, mouth bag) as SOMA's, a new point in a bag when both its ends are)."""
    reach = share_down(points[:, 1], chin - PULL_FULL_UNDER_CHIN, PULL_BAND) > 0
    for round_ in range(HEAD_ROUNDS):
        heights = points[faces][:, :, 1]
        marked = reach[faces].any(1) if round_ == 0 else (heights > chin - FINE_UNDER_CHIN).all(1)
        points, faces, places, parents = refined(points, faces, places, marked)
        weights = parents @ weights
        bags = (parents @ bags.astype(float)) > 0.99
        reach = (parents @ reach.astype(float)) > 0.99
    return points, faces, places, weights / weights.sum(1, keepdims=True), bags


def bag_margins(faces, bag):
    """The rims of the faces wholly in `bag` (their open loops: the lid margins of SOMA's eye bags)."""
    return boundary_loops(faces[bag[faces].all(1)])


def head_pulled(points, faces, bags, head_mesh, eye_balls, eye_mesh, placement, chin, axis, bared=None):
    """SOMA's refined head pulled onto the head model's piece (module step 6): its lid margins onto the head's lid
    openings' rims, a similarity on those and the nose's tip, then `pulled` onto the head's surface (where it is hair
    and the head is `bared`, (`bared_laid`'s mesh, which of the piece's faces are hair), onto the bared head instead:
    `on_bared`) over the jaw and
    beard line (`line_rise` over the cut's level), SOMA's neck under it moved only as the smooth move carries it and
    held from PULL_BAND under it, all eased in by the pull's share (`share_down`). (points, the pull's record)."""
    frame = face_frame(placement[1])
    across, up, _ = frame
    line = chin - CUT_UNDER_CHIN + line_rise(points, axis, frame[2])
    share = share_down(points[:, 1], line, PULL_BAND)
    openings = lid_openings(head_mesh, eye_mesh, [ball[0] for ball in eye_balls], frame)
    loops = [loop for loop in bag_margins(faces, bags[:, 0]) if len(loop) > 8]
    if len(loops) != 2:
        raise SystemExit(f"SOMA's eye bags have {len(loops)} rims, not two")
    margin, pins = [], []
    for ball, (ring_points, ring_flat) in zip(eye_balls, openings):
        loop = min(loops, key=lambda found: np.linalg.norm(points[found].mean(0) - ball[0]))
        flat = np.c_[(points[loop] - ball[0]) @ across, (points[loop] - ball[0]) @ up]
        margin.append(loop)
        pins.append(margin_targets(flat, ring_points, ring_flat))
    margin, pins = np.concatenate(margin), np.concatenate(pins)
    skin = ~bags.any(1)
    eyes_middle = (eye_balls[0][0] + eye_balls[1][0]) / 2.0
    soma_nose = nose_tip(points[skin & (share > 0.99)], points[margin].mean(0), frame)
    head_nose = nose_tip(head_mesh.vertices, eyes_middle, frame)
    held = head_mesh.vertices[np.unique(head_mesh.faces)]
    source = np.r_[points[margin], np.repeat(np.r_[soma_nose[None], head_box(points[skin & (share > 0.99)],
                                                                              points[margin].mean(0), frame)],
                                             NOSE_HOLD, 0)]
    target = np.r_[pins, np.repeat(np.r_[head_nose[None], head_box(held, eyes_middle, frame)], NOSE_HOLD, 0)]
    linear, shift = affine_fit(source, target)
    mouth_rim = np.concatenate([loop for loop in bag_margins(faces, bags[:, 1]) if len(loop) > 8])
    first_rim = points[mouth_rim] @ linear.T + shift
    half_width = float(np.abs((first_rim - head_nose) @ across).max()) + SEAM_PAST_M
    columns, seams = lip_seam(head_mesh, head_nose, mouth_middle(first_rim, frame), half_width, frame)
    seam_middle = seams[np.argmin(np.abs(columns))]
    soma_mouth = mouth_middle(points[mouth_rim], frame)
    linear, shift = affine_fit(np.r_[source, np.repeat(soma_mouth[None], MOUTH_HOLD, 0)],
                               np.r_[target, np.repeat(seam_middle[None], MOUTH_HOLD, 0)])
    turned = points @ linear.T + shift
    soma_chin = own_chin(linear, shift, head_nose, chin)
    start = points + share_down(points[:, 1], soma_chin, THROAT_BAND)[:, None] * (turned - points)
    mouth_pins = seam_pins(start[mouth_rim], head_nose, columns, seams, frame)
    fit_mouth_miss = float(np.linalg.norm(mouth_middle(start[mouth_rim], frame) - seam_middle))
    start = landmarks_laid(start, faces, (share <= 0) | (start[:, 1] < chin), np.r_[margin, mouth_rim],
                           np.r_[pins, mouth_pins])
    surface = Surface(np.asarray(head_mesh.vertices), np.asarray(head_mesh.faces))
    matchable = skin & (points[:, 1] > line)
    matcher = on_head(surface, matchable, faces)
    if bared is not None:
        matcher = on_bared(surface, bared[1], Surface(np.asarray(bared[0].vertices), np.asarray(bared[0].faces)),
                           matchable, faces)
        surface = Surface(np.asarray(bared[0].vertices), np.asarray(bared[0].faces))
    whole = pulled(start, faces, share <= 0, pinned_to(matcher, np.r_[margin, mouth_rim], np.r_[pins, mouth_pins]))
    laid = rims_carried(points, start + share[:, None] * (whole - start), faces, bags)
    held = share_down(points[:, 1], chin, TURN_BAND) <= 0.0
    laid = neck_carried(points, laid, faces, share >= 1.0, held)
    laid = rings_kept(points, laid, ~(share >= 1.0) & ~held, chin)
    lips = np.zeros(len(points), bool)
    lips[mouth_rim] = True
    laid = untangled(points, laid, faces, (share > 0) & ~lips)
    laid = ledges_eased(points, laid, faces, ledge_band(points, laid, faces, frame, chin))
    laid = untangled(points, laid, faces, (share > 0) & ~lips)
    eye_rims = np.zeros(len(points), bool)
    eye_rims[np.concatenate(bag_margins(faces, bags[:, 0]))] = True
    laid = bags_in_balls(laid, bags[:, 0] & ~eye_rims, eye_balls)
    mouth_interior = bags[:, 1].copy()
    mouth_interior[mouth_rim] = False
    laid = mouth_drawn_in(laid, mouth_interior, mouth_rim, frame[2])
    _, _, _, distance = surface.closest(laid[skin & (share > 0.99)])
    record = {"margin_points": int(len(margin)), "soma_chin_m": round(soma_chin, 4),
              "turned_over_faces": turned_over(points, laid, faces, (share[faces] > 0).all(1)),
              "nose_moved_m": round(float(np.linalg.norm(soma_nose - head_nose)), 4),
              "fit_stretch": np.round(np.linalg.svd(linear, compute_uv=False), 3).tolist(),
              "mouth_fit_miss_m": round(fit_mouth_miss, 4),
              "mouth_seam_columns": int(len(columns)),
              "mouth_rim_off_pin_m": round(float(np.linalg.norm(laid[mouth_rim] - mouth_pins, axis=1).max()), 4),
              "off_head_median_m": round(float(np.median(distance)), 5),
              "off_head_95_m": round(float(np.percentile(distance, 95)), 5)}
    return laid, record


def own_chin(linear, shift, head_nose, chin):
    """SOMA's own chin's level before the fit (`linear`, `shift`) brings its head over: the place under the head's
    nose at the head's `chin` level, taken back through the fit. SOMA's face is shallower than the head model's (the
    stairwell woman's chin 7.5 cm in front of her throat, SOMA's 2 cm): turned with the face, SOMA's throat stood 5 cm
    in front of the head's own and the chin's underside was never laid (#223 neck, 2026-12-01)."""
    return float(np.linalg.solve(linear, np.array([head_nose[0], chin, head_nose[2]]) - shift)[1])


def neck_carried(points, laid, faces, moved, held):
    """`laid` with the move of every point neither `moved` (over the jaw and beard line: the head's pull) nor `held`
    (under TURN_BAND: the shoulders and chest, kept where they are) made the smoothest one between theirs (harmonic
    over the mesh's graph Laplacian). The head's fit is an affine on the head model, deeper and taller than SOMA's
    head (stretched to 1.30 on the stairwell woman); carried down the neck by height it was extrapolated there and
    drew her throat 5 cm forward and down and her shoulders 2 to 3 cm down, the neck long and slanted (#223 neck,
    2026-12-01)."""
    laplacian = graph_laplacian(faces, len(points)).tocsr()
    move = laid - points
    move[held] = 0.0
    free = ~moved & ~held
    known = np.flatnonzero(~free)
    free = np.flatnonzero(free)
    solve = splinalg.factorized(laplacian[free][:, free].tocsc())
    across = laplacian[free][:, known]
    carried = laid.copy()
    carried[held] = points[held]
    for axis in range(3):
        carried[free, axis] = points[free, axis] + solve(-(across @ move[known, axis]))
    return carried


def rings_kept(points, carried, free, chin, band=RING_BAND, ease=RING_EASE):
    """`carried` with each `free` point under the `chin` moved across (x, z) by the mean move across of the free points
    at its level (within `band`), eased in over `ease` under the chin: the neck's section shifts whole and keeps its
    round. (The smoothest move alone took the head's move at its nape and none at its throat, the throat kept in place
    under the chin and the nape drawn onto the head model's 3 cm in front of SOMA's: the stairwell woman's neck 8.4 cm
    front to back for 11.1 across, SOMA's own 10.6 for 11.5; #223 neck, 2026-12-04.)"""
    move = carried - points
    levels = np.floor(points[:, 1] / band).astype(int)
    chosen = np.flatnonzero(free & (points[:, 1] < chin))
    keys, of = np.unique(levels[chosen], return_inverse=True)
    sums = np.zeros((len(keys), 2))
    np.add.at(sums, of, move[chosen][:, [0, 2]])
    means = sums / np.bincount(of, minlength=len(keys))[:, None]
    weight = smoothstep((chin - points[chosen, 1]) / ease)[:, None]
    kept = carried.copy()
    kept[chosen[:, None], [0, 2]] = points[chosen][:, [0, 2]] + (1.0 - weight) * move[chosen][:, [0, 2]] \
        + weight * means[of]
    return kept


def split_by_places(faces, places):
    """The points split where their corners' texture places differ (glTF's): (each split point's own point, split
    faces, each split point's place)."""
    corner_points = faces.ravel()
    corner_places = places.reshape(-1, 2)
    keys = np.c_[corner_points, np.round(corner_places * 1e6)].astype(np.int64)
    _, first, number = np.unique(keys, axis=0, return_index=True, return_inverse=True)
    return corner_points[first], number.ravel().reshape(-1, 3), corner_places[first]


def placed_on_tile(places):
    """The texture places on the paint's tile (SOMA's first: the head and neck) kept, every other corner's set on
    EMPTY_PLACE, a texel the paint leaves clear."""
    off = (places[..., 0] >= 1.0).any(-1)
    return np.where(off[:, None, None], EMPTY_PLACE, places)


def texels_on(places, size):
    """Each texel of a `size` picture inside a face of `places` (per face corner, the tile's u and v): (its row and
    column, its face, its barycentric shares)."""
    middles = places.mean(1)
    reach = np.linalg.norm(places - middles[:, None], axis=2).max()
    tree = cKDTree(middles)
    columns, rows = np.meshgrid(np.arange(size), np.arange(size))
    centres = np.c_[(columns.ravel() + 0.5) / size, 1.0 - (rows.ravel() + 0.5) / size]
    near, _ = tree.query(centres, distance_upper_bound=reach)
    candidates = np.flatnonzero(np.isfinite(near))
    count = min(TEXEL_CANDIDATES, len(places))
    _, nearest = tree.query(centres[candidates], count)
    nearest = nearest.reshape(len(candidates), count)
    best = np.full(len(candidates), -np.inf)
    face_of, shares_of = np.zeros(len(candidates), int), np.zeros((len(candidates), 3))
    for column in range(count):
        shares = barycentric_2d(centres[candidates], places[nearest[:, column]])
        least = shares.min(1)
        better = least > best
        best[better], face_of[better], shares_of[better] = least[better], nearest[better, column], shares[better]
    inside = best >= -1e-6
    texels = candidates[inside]
    return np.c_[texels // size, texels % size], face_of[inside], np.clip(shares_of[inside], 0.0, 1.0)


def barycentric_2d(points, corners):
    """Barycentric shares of 2D `points` in the triangles `corners` (rows of three 2D corners)."""
    first, second, third = corners[:, 0], corners[:, 1], corners[:, 2]
    v0, v1, v2 = second - first, third - first, points - first
    denominator = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    denominator = np.where(np.abs(denominator) < 1e-20, 1e-20, denominator)
    v = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / denominator
    w = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / denominator
    return np.c_[1.0 - v - w, v, w]


def linear_of(srgb):
    return np.where(srgb > 0.04045, ((srgb + 0.055) / 1.055) ** 2.4, srgb / 12.92)


def srgb_of_linear(linear):
    linear = np.clip(linear, 0.0, 1.0)
    return np.where(linear > 0.0031308, 1.055 * linear ** (1 / 2.4) - 0.055, linear * 12.92)


class HeadPaint:
    """The head model's colour as its render drew it (blender_skin.skin_material): on its painted skin faces the
    photo's face texture (skin.npz's planar `box`) over its own paint lifted by `paint_gain`, by the photo's share
    there (the texture's alpha times `front`); its other faces (hair, beard edges) its own paint. Only the `kept`
    faces (`head_piece`), in their order."""

    def __init__(self, head, head_out, kept, bare=None):
        skin = np.load(head_out / "skin/skin.npz")
        self.points, self.faces = np.asarray(head.vertices, float), np.asarray(head.faces)[kept]
        self.atlas = np.asarray(head.visual.uv, float)
        welded_at = cKDTree(skin["points"]).query(self.points)[1]
        self.gain = np.minimum(np.asarray(skin["paint_gain"], float)[welded_at], GAIN_MOST)
        self.front = np.asarray(skin["front"], float)[welded_at]
        self.thin = np.asarray(skin["thin_dark"], float)[welded_at]
        self.box = np.asarray(skin["box"], float)
        self.painted = painted_faces(np.asarray(head.vertices, float)[np.asarray(head.faces)].mean(1),
                                     skin["skin_centres"])[kept]
        self.scalp = np.zeros(len(self.faces), bool)
        self.roots = None
        self.scalp_colour = np.zeros((len(self.points), 3))
        if bare is not None:
            self.bared(bare, kept)
        self.paint = linear_of(np.asarray(Image.open(head_out / "skin/paint.png").convert("RGB"), float) / 255.0)
        face = np.asarray(Image.open(head_out / "skin/face.png").convert("RGBA"), float) / 255.0
        self.face, self.face_share = linear_of(face[..., :3]), face[..., 3:]
        # the photo's own highlights left in the face texture (white on the nose's bridge and under the lip) drew
        # near white under the skin's light and glowed green from the park (2026-11-30): pressed to its PHOTO_MOST
        self.face = np.minimum(self.face, np.percentile(self.face[self.face_share[..., 0] > 0.9], PHOTO_MOST, axis=0))
        self.filled, self.fill = np.zeros(len(self.faces), bool), np.zeros((len(self.points), 3))
        if bare is not None:
            self.ears_filled(bare["centre"], bare["eyes"], bare["scale"])
        self.surface = Surface(self.points, self.faces)

    def bared(self, bare, kept):
        """The head as the hair step left it (`bared_head`'s `bare`): its hair's faces off, its beard laid smooth and
        its scalp added, painted the scalp's own colour (the skin darkened toward the hair where the roots are full),
        never hair and always kept (#223 layer 3: the strands grow on it); its strands' `roots` (a tree, the head's
        units)."""
        hair = bare["hair"][kept]
        count = len(self.points)
        # the head's own places (the pull lays the skin on them but where the hair was): read where the step laid
        # the beard smooth, its paint drew in dark blots under the strands and pale radial streaks (2026-12-01)
        self.points = np.r_[self.points, bare["scalp_points"]]
        self.faces = np.r_[self.faces[~hair], bare["scalp_triangles"] + count]
        self.painted = np.r_[self.painted[~hair], np.zeros(len(bare["scalp_triangles"]), bool)]
        self.scalp = np.r_[np.zeros((~hair).sum(), bool), np.ones(len(bare["scalp_triangles"]), bool)]
        self.roots = cKDTree(bare["roots"])
        added = len(bare["scalp_points"])
        self.atlas = np.r_[self.atlas, np.zeros((added, 2))]
        self.gain, self.front, self.thin = (np.r_[values, np.full((added,) + values.shape[1:], fill)]
                                            for values, fill in ((self.gain, 1.0), (self.front, 0.0), (self.thin, 0.0)))
        self.scalp_colour = np.r_[np.zeros((count, 3)), linear_of(np.asarray(bare["scalp_colours"], float))]

    def ears_filled(self, centre, eyes, scale):
        """The ears' folds the skin step missed made skin (EAR_BACK_M, EAR_UNDER_EYES_M): the head's faces neither
        painted skin nor scalp (its hair is off) behind the beard's room and in front of the ears' back, over their
        lobes, under the hair step's head `centre` and `eyes` (the head's units, `scale` to metres), wear the colour
        of the painted skin closest to each of their corners (`fill`), so a corner on the fold's rim keeps its skin's
        own."""
        middles = self.points[self.faces].mean(1)
        forward = (middles[:, 2] - centre[2]) * scale
        over = (middles[:, 1] - np.mean(eyes, axis=0)[1]) * scale > -EAR_UNDER_EYES_M
        missed = ~self.painted & ~self.scalp & (forward < beard_step.EARS_FRONT_M) & (forward > -EAR_BACK_M) & over
        skin = np.flatnonzero(self.painted & ~self.scalp)
        if not missed.any() or not len(skin):
            return
        corners = np.unique(self.faces[missed])
        _, triangles, shares, _ = Surface(self.points, self.faces[skin]).closest(self.points[corners])
        self.fill[corners] = self.colour_on(skin[triangles], shares)
        self.filled = missed
        self.painted = self.painted | missed

    def spread(self, values, triangles, shares):
        """Per-point `values` at the places (`triangles`, barycentric `shares`)."""
        return np.einsum("pc,pc...->p...", shares, values[self.faces[triangles]])

    def photo_at(self, places):
        """The photo's face texture and its share at head-model `places` (its planar box over x and y)."""
        x0, x1, y0, y1 = self.box
        planar = np.c_[(places[:, 0] - x0) / (x1 - x0), (places[:, 1] - y0) / (y1 - y0)]
        inside = (planar >= 0).all(1) & (planar <= 1).all(1)
        planar = np.clip(planar, 0.0, 1.0)
        return still_rig.bilinear(self.face, planar), still_rig.bilinear(self.face_share, planar)[:, 0] * inside

    def kept_at(self, queries, normals):
        """How much of the head model's paint each query keeps: the photo's share on painted skin (the face, the
        beard), all of it on the rest (the hair), none where the head is plain paint (its neck, its cropped
        shoulders: TRELLIS.2's own neck paint, mottled and stepped, 2026-11-30)."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        return self.seen_on(triangles, shares)

    def seen_on(self, triangles, shares):
        """How much the photo saw the head model's places (`triangles`, barycentric `shares`): its share times its
        front on painted skin, whole on the rest (the hair, read off the paint itself)."""
        _, photo = self.photo_at(self.spread(self.points, triangles, shares))
        photo = photo * self.spread(self.front, triangles, shares)
        return np.where(self.painted[triangles] & ~self.scalp[triangles], photo, 1.0)

    def rootless(self, queries, reach):
        """Which `queries` (the head model's frame) have no strand's root within `reach` (its units); none without
        the hair step's roots."""
        if self.roots is None:
            return np.zeros(len(queries), bool)
        return ~np.isfinite(self.roots.query(queries, distance_upper_bound=reach)[0])

    def colour_on(self, triangles, shares):
        """The linear colour at the head model's places (`triangles`, barycentric `shares`), the photo read at the
        place itself: read at the query off the surface, the photo and the paint stood apart and the brows, lids and
        nose drew twice (2026-11-30)."""
        own = still_rig.bilinear(self.paint, self.spread(self.atlas, triangles, shares))
        photo, share = self.photo_at(self.spread(self.points, triangles, shares))
        skin = self.painted[triangles]
        lifted = own * np.where(skin[:, None], self.spread(self.gain, triangles, shares), 1.0)
        share = np.where(skin, share * self.spread(self.front, triangles, shares), 0.0)[:, None]
        colour = lifted * (1.0 - share) + photo * share
        colour = np.where(self.filled[triangles][:, None], self.spread(self.fill, triangles, shares), colour)
        return np.where(self.scalp[triangles][:, None], self.spread(self.scalp_colour, triangles, shares), colour)

    def colour_at(self, queries, normals):
        """The linear colour at the head model's closest place to each of `queries` (its own frame) whose face agrees
        with its `normals`."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        return self.colour_on(triangles, shares)

    def hair_at(self, queries, normals):
        """How much the head model's closest place to each of `queries` (its own frame) is hair (`hair_on`)."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        return self.hair_on(triangles, shares)[0]

    def hair_on(self, triangles, shares):
        """(how much each place is hair: the head's unpainted faces; how much thin dark paint: the beard's hairs)."""
        skin = self.painted[triangles]
        bare = skin | self.scalp[triangles]
        return np.where(bare, 0.0, 1.0), np.where(skin, self.spread(self.thin, triangles, shares), 0.0)


def groom_of(head_out):
    """The hair step's folder beside `head_out` (HAIR_FOLDER) when it holds a groom (groom.npz and kept.glb), else
    None: the body then keeps the head model's painted hair."""
    folder = pathlib.Path(head_out).parent / HAIR_FOLDER
    return folder if (folder / "groom.npz").exists() and (folder / "kept.glb").exists() else None


def head_start(whole, head_points):
    """Where the head's points begin among `whole` (head.glb read as one mesh, its eyes and corneas too, as the hair
    step reads it); refused when they are not there in their order."""
    starts = np.flatnonzero((whole == head_points[0]).all(1))
    for start in starts:
        if start + len(head_points) <= len(whole) and np.array_equal(whole[start:start + len(head_points)],
                                                                      head_points):
            return int(start)
    raise SystemExit("head.glb's head is not in the hair step's model: the groom was made from another head")


def face_keys(faces, count):
    """One integer per triangle (its corners in order)."""
    faces = np.asarray(faces, np.int64)
    return (faces[:, 0] * count + faces[:, 1]) * count + faces[:, 2]


def bared_head(head_glb, head_points, head_faces, folder):
    """The head model as the hair step left it (#223 layer 3, `__main__`'s kept.glb and groom.npz in `folder`, made in
    the model's units times the hair's scale: the groom's height over head.glb's): {"points": the head's points, its
    beard laid smooth; "faces": `head_faces`; "hair": which of `head_faces` the step took off as hair;
    "scalp_points", "scalp_triangles": the scalp closing the hole and the step's neck tube closing the jaw's corners
    under the hair (without it the pull drew the chin 1 cm toward the cheeks and opened the mouth, 2026-12-01), in
    the head's units; "scalp_colours": their sRGB (the tube the skin's); "roots": the strands' roots, in the head's
    units; "scale": the hair's scale; "centre", "eyes": the hair step's head middle and eyes, in the head's units}."""
    whole = np.asarray(trimesh.load(str(head_glb), force="mesh", process=False).vertices, float)
    kept = trimesh.load(str(folder / "kept.glb"), force="mesh", process=False)
    groom = np.load(folder / "groom.npz")
    if len(kept.vertices) != len(whole):
        raise SystemExit(f"kept.glb has {len(kept.vertices)} points, head.glb {len(whole)}: not the hair's model")
    scale = float(groom["height"]) / float(np.ptp(whole[:, 1]))
    head_points = np.asarray(head_points, float)
    start, count = head_start(whole, head_points), len(head_points)
    faces = np.asarray(kept.faces, np.int64)
    own = ((faces >= start) & (faces < start + count)).all(1)
    hair = ~np.isin(face_keys(head_faces, count), face_keys(faces[own] - start, count))
    neck = np.asarray(groom["neck_points"], float)
    roots = np.asarray(groom["points"], float)[np.r_[0, np.cumsum(groom["counts"])[:-1]]] if len(groom["counts"]) \
        else np.zeros((0, 3))
    return {"points": np.asarray(kept.vertices, float)[start:start + count] / scale, "hair": hair,
            "faces": np.asarray(head_faces, np.int64),
            "scalp_points": np.r_[np.asarray(groom["scalp_points"], float), neck] / scale,
            "scalp_triangles": np.r_[np.asarray(groom["scalp_triangles"], np.int64),
                                     np.asarray(groom["neck_triangles"], np.int64) + len(groom["scalp_points"])],
            "scalp_colours": np.r_[np.asarray(groom["scalp_colours"], float),
                                   np.tile(np.asarray(groom["skin_colour"], float), (len(neck), 1))],
            "roots": roots / scale, "scale": scale,
            "centre": np.asarray(groom["centre"], float) / scale, "eyes": np.asarray(groom["eyes"], float) / scale}


def bared_laid(bare, kept, placement):
    """The head's piece (`kept` faces) as the hair step left it (`bared_head`), laid on the body (`placement`): its
    faces but the hair's, and the scalp. The pull lays the skin on this, so the scalp under the strands is the
    body's own skin (laid on the hair's shell it drew as a painted helmet, 2026-11-30)."""
    faces = np.asarray(bare["faces"])[kept & ~bare["hair"]]
    points = np.r_[bare["points"], bare["scalp_points"]]
    faces = np.r_[faces, bare["scalp_triangles"] + len(bare["points"])]
    return trimesh.Trimesh(head_swap.moved(points, *placement), faces, process=False)


def bare_jaw(points, eyes, front, bearded):
    """The points no hair grows on: under the mouth (JAW_UNDER_EYES under the `eyes`' middle) in front of the ears
    (EAR_BEHIND_EYES behind it along `front`), unless the person is `bearded`."""
    middle = (np.asarray(eyes[0], float) + np.asarray(eyes[1], float)) / 2.0
    zone = (points[:, 1] < middle[1] - JAW_UNDER_EYES) & ((points - middle) @ front > -EAR_BEHIND_EYES)
    return zone & (not bearded)


def head_kept(points, faces, reach, paint, placement, low, eyes, bare=None, fade=KEPT_FADE):
    """Each point's share of the head model's paint: none out of its `reach` (under the jaw and beard line), on the
    head's hair where the point is `bare` (`bare_jaw`) nor on the
    head's plain neck paint (where `HeadPaint.kept_at` keeps under a half, in one piece with the body, the `low`
    points only: under the nape's hairline; toward its mirror image's across the face's midplane between the `eyes` by
    `mirror_share`, as the paint is read: a jaw the photo did not see was taken for neck paint and drew the library's
    skin under a mirrored beard, 2026-11-30), all of it
    elsewhere, eased in from that edge to whole `fade` inside along the surface. Faded both ways round its edge, the
    head paint's own edge (the beard's rim, the nape's painted hair against its neck paint) showed at half its step;
    taken off the forehead and temples too, the hairline blurred into skin (2026-11-30)."""
    scale, rotation, translation = placement
    kept = np.zeros(len(points))
    chosen = np.flatnonzero(reach)
    normals = vertex_normals(points, faces)
    own = paint.kept_at((points[chosen] - translation) @ rotation / scale, normals[chosen] @ rotation)
    middle, across = midplane(eyes)
    mirror = paint.kept_at((reflected(points[chosen], middle, across) - translation) @ rotation / scale,
                           reflected(normals[chosen], np.zeros(3), across) @ rotation)
    kept[chosen] = own + mirror_share(own, mirror) * (mirror - own)
    if bare is not None:
        hair = np.zeros(len(points))
        hair[chosen] = paint.hair_at((points[chosen] - translation) @ rotation / scale, normals[chosen] @ rotation)
        reach = reach & ~(bare & (hair > 0.5))
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    plain = (kept <= 0.5) & low
    apart = pairs[plain[pairs[:, 0]] & plain[pairs[:, 1]]]
    pieces = csgraph.connected_components(sparse.csr_matrix(
        (np.ones(len(apart)), (apart[:, 0], apart[:, 1])), shape=(len(points), len(points))), directed=False)[1]
    blocked = (plain & np.isin(pieces, np.unique(pieces[plain & ~reach]))) | ~reach
    edge = np.unique(pairs[~blocked[pairs[:, 0]] & blocked[pairs[:, 1]], 0])
    within = pairs[~blocked[pairs[:, 0]] & ~blocked[pairs[:, 1]]]
    lengths = np.linalg.norm(points[within[:, 0]] - points[within[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (within[:, 0], within[:, 1])), shape=(len(points), len(points)))
    distance = csgraph.dijkstra(graph, directed=False, indices=edge, limit=fade, min_only=True) if len(edge) \
        else np.full(len(points), np.inf)
    return np.where(blocked, 0.0, smoothstep(np.nan_to_num(distance, posinf=fade) / fade))


def along_normals(mesh, points, normals, reach):
    """Each point's nearest place on `mesh` along its normal, out or in, within `reach` (a bake's cage): (places,
    triangles, found)."""
    best = np.full(len(points), np.inf)
    places, triangles = points.copy(), np.zeros(len(points), int)
    for sign in (1.0, -1.0):
        hits, rays, hit_faces = mesh.ray.intersects_location(points, sign * normals, multiple_hits=False)
        distance = np.linalg.norm(hits - points[rays], axis=1)
        nearer = distance < best[rays]
        chosen = rays[nearer]
        best[chosen], places[chosen], triangles[chosen] = distance[nearer], hits[nearer], hit_faces[nearer]
    return places, triangles, best < reach


def projected(paint, mesh, queries, normals, reach):
    """`queries` (the head model's frame, unit `normals`) projected onto its kept piece along their normals
    (`along_normals`), by their closest place where no ray meets it within `reach`: (places, triangles, barycentric
    shares, each place's lie along the normal)."""
    places, triangles, found = along_normals(mesh, queries, normals, reach)
    shares = np.zeros((len(queries), 3))
    if found.any():
        shares[found] = trimesh.triangles.points_to_barycentric(
            paint.points[paint.faces[triangles[found]]], places[found])
    if (~found).any():
        places[~found], triangles[~found], shares[~found], _ = paint.surface.closest(queries[~found], normals[~found])
    shares = np.clip(shares, 0.0, None)
    shares /= np.maximum(shares.sum(1, keepdims=True), 1e-12)
    return places, triangles, shares, np.einsum("ij,ij->i", places - queries, normals)


def masked_smooth(values, mask, faces, rounds=RELIEF_SMOOTH):
    """`values` (one or more per point) averaged over the mesh's neighbours `rounds` times, only the `mask` points
    counting."""
    average = neighbours(faces, len(values))
    weight = mask.astype(float).reshape((-1,) + (1,) * (values.ndim - 1))
    total = values * weight
    for _ in range(rounds):
        total, weight = average @ total, average @ weight
    return np.where(weight > 1e-9, total / np.maximum(weight, 1e-9), 0.0)


def bled(picture, filled, reach=PAINT_BLEED):
    """`picture` with its `filled` texels' values bled out `reach` texels over the empty ones."""
    distance, (rows, columns) = ndimage.distance_transform_edt(~filled, return_indices=True)
    out = picture.copy()
    reached = (distance <= reach) & ~filled
    out[reached] = picture[rows[reached], columns[reached]]
    return (np.clip(out, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)


def beard_of(points, hair, thin, eyes_middle, front):
    """Each point's beard share: its hair or thin dark paint (`HeadPaint.hair_on`) under the eyes and in front of the
    ears (BEARD_UNDER_EYES, BEARD_BEHIND_EYES)."""
    relative = points - eyes_middle
    face = (relative[:, 1] < -BEARD_UNDER_EYES) & (relative @ front > -BEARD_BEHIND_EYES)
    return np.maximum(hair, thin) * face


def paint_read(paint, mesh, points, normals, placement):
    """The head model's paint at body `points` along their `normals` (`projected`, a cage of BAKE_CAGE): per point its
    linear colour, how much hair, how much thin dark paint, how much the photo saw (`HeadPaint.seen_on`), how far
    the hit lies along the normal (m) and whether it is the bared head's scalp; a point reading the scalp with no
    strand's root within ROOT_REACH of it (`HeadPaint.rootless`) reads as skin the photo did not see."""
    scale, rotation, translation = placement
    queries = (points - translation) @ rotation / scale
    _, triangles, on, lie = projected(paint, mesh, queries, normals @ rotation, BAKE_CAGE / scale)
    hair, thin = paint.hair_on(triangles, on)
    bald = paint.scalp[triangles] & paint.rootless(queries, ROOT_REACH / scale)
    return np.c_[paint.colour_on(triangles, on), hair, thin, np.where(bald, 0.0, paint.seen_on(triangles, on)),
                 lie * scale, paint.scalp[triangles] & ~bald]


def mirror_share(seen, mirror_seen, gap=MIRROR_GAP):
    """How much of a place's paint comes from its mirror image: by how much better the photo saw the image
    (`mirror_seen`) than the place (`seen`), none under the `gap`'s low end, all over its high end; a place seen as
    well as its image keeps its own (a beard truly uneven where the photo saw both cheeks stays uneven)."""
    better = np.clip(mirror_seen, 0.0, 1.0) - np.clip(seen, 0.0, 1.0)
    return smoothstep((better - gap[0]) / (gap[1] - gap[0]))


def sides_read(paint, mesh, points, normals, placement, eyes):
    """`paint_read` at `points` blended toward its reading at their mirror images across the face's midplane
    (`midplane`, `reflected`) by `mirror_share`: a face is nearly symmetric, so a cheek the photo did not see wears
    the seen cheek's beard, colour and relief, and a place seen on both sides keeps its own."""
    middle, across = midplane(eyes)
    own = paint_read(paint, mesh, points, normals, placement)
    mirror = paint_read(paint, mesh, reflected(points, middle, across), reflected(normals, np.zeros(3), across),
                        placement)
    share = mirror_share(own[:, 5], mirror[:, 5])
    return own + share[:, None] * (mirror - own)


def beard_darkened(colour, beard_colour, share):
    """`colour` never lighter than the `beard_colour` round it (channel by channel), by the beard's `share`."""
    return colour + share[:, None] * (np.minimum(colour, beard_colour) - colour)


def under_beard(colour, skin, share):
    """The linear `colour` taken to the even `skin` tone darkened to BEARD_SKIN_SHADE by the beard's `share` eased
    to all of it at BEARD_FULL: the strands lie on an even shade, never on the paint's speckle."""
    taken = smoothstep(np.clip(share / BEARD_FULL, 0.0, 1.0))
    return colour + taken[:, None] * (np.asarray(skin) * BEARD_SKIN_SHADE - colour)


def mouth_held(points, mouth_rim):
    """How much each of the `points` may be laid under a beard: none within MOUTH_HELD_M of the `mouth_rim` points
    (SOMA's mouth bag's rim: the lips and their corners), all MOUTH_FADE_M past that, eased between."""
    distance = cKDTree(points[mouth_rim]).query(points)[0]
    return smoothstep(np.clip((distance - MOUTH_HELD_M) / MOUTH_FADE_M, 0.0, 1.0))


def beard_inset(points, faces, share, front, held):
    """The `points` with the skin under a beard laid smooth (BEARD_SMOOTH_ROUNDS, by the beard `share` smoothed over
    BEARD_ROUNDS eased to all of it at BEARD_FULL) and set in along its normals by BEARD_INSET_M times that share and
    how far it faces away from the face's `front` (none facing it: the chin's front stays), smoothed over
    INSET_ROUNDS; both by `held` (`mouth_held`: the lips and their corners never move)."""
    eased = smoothstep(np.clip(share / BEARD_FULL, 0.0, 1.0)) * held
    smooth = masked_smooth(points, np.ones(len(points), bool), faces, BEARD_SMOOTH_ROUNDS)
    points = points + eased[:, None] * (smooth - points)
    normals = vertex_normals(points, faces)
    depth = BEARD_INSET_M * eased * np.clip(1.0 - normals @ front, 0.0, 1.0)
    depth = masked_smooth(depth, share > 0, faces, INSET_ROUNDS) * (share > 0) * held
    return points - normals * depth[:, None]


def hairline_even(colour, hair, corners, shares, point_colour, point_hair, near, faces, rounds=HAIRLINE_ROUNDS,
                  point_kind=None):
    """The texels' `colour` and `hair` with the hairline drawn where the points' hair share, smoothed over `rounds`,
    crosses a half: a texel on the hair's side wears the hair's colour smoothed round it, one on the skin's side the
    skin's (each read only off the `near` points of its own kind: `point_kind`'s, how much each point's colour was
    read off hair, `point_hair` when not given); (colour, hair 0 or 1)."""
    point_kind = point_hair if point_kind is None else point_kind
    even = masked_smooth(point_hair, near, faces, rounds)
    hairy = np.einsum("pc,pc->p", shares, even[corners]) >= 0.5
    hair_colour = masked_smooth(point_colour, near & (point_kind > 0.5), faces, rounds)
    skin_colour = masked_smooth(point_colour, near & (point_kind <= 0.5), faces, rounds)
    crossed = hairy != (hair > 0.5)
    fill = np.einsum("pc,pck->pk", shares, np.where(hairy[:, None, None], hair_colour[corners], skin_colour[corners]))
    return np.where(crossed[:, None], fill, colour), hairy.astype(float)


def hairline_drawn(colour, hair, scalp, bared, relief, facing, corners, shares, point_colour, point_hair,
                   point_scalp, near, faces, rounds=HAIRLINE_ROUNDS):
    """A beardless head's texels laid by its one smoothed hairline (`hairline_even`, then `under_hair`): (colour, hair
    0 or 1, relief kept on the hair's side alone). The line is drawn through the points' hair (`point_hair`,
    `point_scalp`): on a `bared` head the scalp alone (the hair step took the hair's faces off, so what is left
    unlabelled, a nostril's dark inside or a hair-brown triangle at the temple, is skin), else either; a texel whose
    read (its `hair` or `scalp`) lies across the line wears its side's colour, smoothed off points read as that kind.
    The scalp the hair step adds crosses the skin's shell along the hairline, and a texel's normal met whichever lay
    first, so the scalp's colour, the strands' finish and the shell's relief came through on the skin's side triangle
    by triangle, and the leftover faces wore the hair's finish: a shard-edged patch at her left temple, hair's finish
    in her nostrils (#223 face10, 2026-12-04)."""
    point_kind = np.maximum(point_hair, point_scalp)
    colour, hair = hairline_even(colour, np.maximum(hair, scalp), corners, shares, point_colour,
                                 point_scalp if bared else point_kind, near, faces, rounds, point_kind)
    colour, under = under_hair(colour, hair, facing)
    return colour, hair, relief * hair * (1.0 - under)


def scalp_reach(points, faces, scalp, reach=UNSEEN_REACH):
    """Each point's closeness to the `scalp` points along the mesh's edges: 1 on the scalp, easing (smoothstep) to 0
    `reach` away and beyond."""
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    lengths = np.linalg.norm(points[pairs[:, 0]] - points[pairs[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (pairs[:, 0], pairs[:, 1])), shape=(len(points), len(points)))
    sources = np.flatnonzero(scalp)
    if not len(sources):
        return np.zeros(len(points))
    distance = csgraph.dijkstra(graph, directed=False, indices=sources, limit=reach, min_only=True)
    return 1.0 - smoothstep(np.nan_to_num(distance, posinf=reach) / reach)


def unseen_toned(colour, hair, kind, seen, corners, shares, points, point_colour, point_kind, point_seen, point_scalp,
                 near, faces, rounds=HAIRLINE_ROUNDS):
    """A bared head's skin texels (`hair`, the hairline's side, under a half) taken toward the colour of the skin the
    photo saw round them (smoothed over `rounds` off the `near` points read as skin and seen over a half) by how
    little the photo saw them (`seen`; none where the texel was read off hair or scalp, `kind`) and how near the
    scalp they lie (`scalp_reach` of the `point_scalp` points): the skin between the photo's face and the hair
    step's scalp (her temple under the photo's hair) wears the face's own skin, never the head model's paint there,
    shaded by its hair shell and edged in its hair's brown (#223 face26, 2026-12-05)."""
    sources = near & (point_kind <= 0.5) & (point_seen > 0.5)
    if not sources.any():
        return colour
    toned = masked_smooth(point_colour, sources, faces, rounds)
    reached = masked_smooth(sources.astype(float), near, faces, rounds) > 0
    closeness = scalp_reach(points, faces, near & (point_scalp > 0.5)) * reached
    seen = np.where(kind > 0.5, 0.0, np.clip(seen, 0.0, 1.0))
    weight = (1.0 - seen) * (hair <= 0.5) * np.einsum("pc,pc->p", shares, closeness[corners])
    target = np.einsum("pc,pck->pk", shares, toned[corners])
    return colour + weight[:, None] * (target - colour)


def under_hair(colour, hair, facing):
    """The linear `colour` of `hair` texels facing down (`facing`: their normal's rise) taken toward the hair's
    upward-facing median shaded by HAIR_UNDER_SHADE; (colour, each texel's share taken)."""
    under = smoothstep(-facing / HAIR_UNDER_FACING) * (hair > 0.5)
    above = (hair > 0.5) & (facing > HAIR_UNDER_FACING)
    if not above.any():
        return colour, np.zeros(len(colour))
    shade = np.median(colour[above], axis=0) * HAIR_UNDER_SHADE
    return colour + under[:, None] * (shade - colour), under


def painted_body(points, faces, places, alpha, paint, placement, eyes, has_beard=True, size=PAINT_SIZE):
    """The body's paint and finish on its texture places (module step 7), baked from the head model's kept piece
    along each texel's normal (`sides_read`: its own reading, toward its mirror image's across the face's midplane
    between the `eyes` where the photo did not see it), as two pictures: the paint (sRGB RGBA, its alpha the points'
    `alpha` there) and the finish (RGB: the head's relief, high-passed (`masked_smooth`) and kept on its hair and
    beard, RELIEF_MOST either way of 0.5; how much is hair (or the bared scalp); how much beard). The islands' edges
    bled out PAINT_BLEED texels. The beard (`beard_of`, its share and its darker half's colour smoothed over
    BEARD_ROUNDS) is `beard_darkened`, laid `under_beard` on the face's bare skin tone (its median), and wears the
    relief and the beard's finish (flat, a mirrored beard read as a shadow); a person with no beard (not `has_beard`) has none (its thin dark marks drew specks under a woman's chin); her
    hairline is drawn smooth (`hairline_even`) and her hair facing down is `under_hair`. Also each point's beard
    share (smoothed over BEARD_ROUNDS), for `beard_inset`."""
    scale, rotation, translation = placement
    on_tile = (places[..., 0] < 1.0).all(1)
    tile_faces = np.flatnonzero(on_tile)
    texels, face_of, shares = texels_on(places[tile_faces], size)
    corners = faces[tile_faces[face_of]]
    share = np.einsum("pc,pc->p", shares, alpha[corners])
    reached = share > 0
    mesh = trimesh.Trimesh(paint.points, paint.faces, process=False)
    point_normals = vertex_normals(points, faces)
    near = alpha > 0
    read = sides_read(paint, mesh, points[near], point_normals[near], placement, eyes)
    point_colour, beard, point_hair = np.zeros((len(points), 3)), np.zeros(len(points)), np.zeros(len(points))
    point_scalp = np.zeros(len(points))
    point_colour[near], point_hair[near], point_scalp[near] = read[:, :3], read[:, 3], read[:, 7]
    point_seen = np.zeros(len(points))
    point_seen[near] = read[:, 5]
    beard[near] = beard_of(points[near], read[:, 3], read[:, 4], midplane(eyes)[0], rotation[:, 2]) * has_beard
    marked = beard.copy()
    lightness = point_colour @ np.array([0.2126, 0.7152, 0.0722])
    bearded = beard > 0.5
    dark = bearded & (lightness <= np.percentile(lightness[bearded], BEARD_DARK)) if bearded.any() else bearded
    bare = near & (marked < 0.1) & (point_hair < 0.5)
    skin = np.median(point_colour[bare], axis=0) if bare.any() else np.zeros(3)
    beard_colour = masked_smooth(point_colour, dark, faces, BEARD_ROUNDS)
    beard = masked_smooth(beard, near, faces, BEARD_ROUNDS)
    point_lie = np.zeros(len(points))
    point_lie[near] = read[:, 6]
    low = masked_smooth(point_lie, near, faces)
    corners, shares = corners[reached], shares[reached]
    where = np.einsum("pc,pck->pk", shares, points[corners])
    toward = np.einsum("pc,pck->pk", shares, point_normals[corners])
    toward /= np.maximum(np.linalg.norm(toward, axis=1, keepdims=True), 1e-12)
    read = sides_read(paint, mesh, where, toward, placement, eyes)
    hair, thin = read[:, 3], np.maximum(read[:, 4], np.einsum("pc,pc->p", shares, marked[corners])) * has_beard
    scalp = read[:, 7]
    relief = np.clip(read[:, 6] - np.einsum("pc,pc->p", shares, low[corners]), -RELIEF_MOST, RELIEF_MOST) \
        * np.maximum(hair, thin)
    rows, columns = texels[reached, 0], texels[reached, 1]
    picture, finish = np.zeros((size, size, 4)), np.zeros((size, size, 3))
    finish[..., 0] = 0.5
    filled = np.zeros((size, size), bool)
    beard_share = np.einsum("pc,pc->p", shares, beard[corners])
    colour = under_beard(beard_darkened(read[:, :3], np.einsum("pc,pck->pk", shares, beard_colour[corners]),
                                        beard_share), skin, beard_share)
    if not has_beard:  # a beard's underside faces down too, and his short hair has no rim hanging off the skull
        kind = np.maximum(hair, scalp)
        colour, hair, relief = hairline_drawn(colour, hair, scalp, bool(paint.scalp.any()), relief, toward[:, 1],
                                              corners, shares, point_colour, point_hair, point_scalp, near, faces)
        if paint.scalp.any():  # the hairline's smoothing drew no strand's skin as hair past the roots' edge too
            bald = paint.rootless((where - translation) @ rotation / scale, ROOT_REACH / scale)
            hair, relief = np.where(bald, 0.0, hair), np.where(bald, 0.0, relief)
            colour = unseen_toned(colour, hair, kind, read[:, 5], corners, shares, points, point_colour,
                                  np.maximum(point_hair, point_scalp), point_seen, point_scalp, near, faces)
        scalp = hair
    picture[rows, columns, :3] = srgb_of_linear(colour)
    picture[texels[:, 0], texels[:, 1], 3] = share
    # the scalp under the strands wears the hair's finish (no oil, no light under the skin): in the skin's, a white
    # bob's crown showed red lines between its locks (2026-12-01)
    finish[rows, columns] = np.c_[0.5 + relief / (2.0 * RELIEF_MOST), np.maximum(hair, scalp), thin]
    filled[texels[:, 0], texels[:, 1]] = True
    return bled(picture, filled), bled(finish, filled), beard


def photo_neck(photo_path, marks_path):
    """The photo's neck skin (sRGB): the close-up's median in CIELAB over NECK_UNDER_EYES (in the pupils' distance
    under their middle, MediaPipe's lid marks) and NECK_ACROSS either side, of its skin only (`skin_like` the
    cheeks'); the cheeks' own where the patch shows under NECK_LEAST skin (a roll-neck, a scarf). The body's library
    skin is toned to it; the head paint's own neck (TRELLIS.2's, mottled yellow-green) made a pink mannequin of the
    body (2026-11-30)."""
    marks = json.loads(pathlib.Path(marks_path).read_text())
    eyes = [np.array(eye["upper"] + eye["lower"], float).mean(0) for eye in marks["eyes"]]
    middle, apart = (eyes[0] + eyes[1]) / 2.0, float(np.linalg.norm(eyes[0] - eyes[1]))
    photo = np.asarray(Image.open(photo_path).convert("RGB"), float) / 255.0
    rows = slice(int(middle[1] + NECK_UNDER_EYES[0] * apart), int(middle[1] + NECK_UNDER_EYES[1] * apart))
    columns = slice(int(middle[0] - NECK_ACROSS * apart), int(middle[0] + NECK_ACROSS * apart))
    patch = head_swap.lab_of(photo[rows, columns].reshape(-1, 3))
    if not len(patch):
        raise SystemExit("the close-up shows no neck under the eyes")
    cheeks = head_swap.lab_of(np.concatenate([photo[slice(int(eye[1] + CHEEK_UNDER_EYES[0] * apart),
                                                          int(eye[1] + CHEEK_UNDER_EYES[1] * apart)),
                                                    slice(int(eye[0] - NECK_ACROSS / 2 * apart),
                                                          int(eye[0] + NECK_ACROSS / 2 * apart))].reshape(-1, 3)
                                              for eye in eyes]))
    cheek = np.median(cheeks, axis=0)
    skin = skin_like(patch, cheek)
    found = np.median(patch[skin], axis=0) if skin.mean() >= NECK_LEAST else cheek
    return np.clip(head_swap.srgb_of(found), 0.0, 1.0)


def skin_like(lab, cheek):
    """Which CIELAB colours are skin like the `cheek`'s: its hue within NECK_HUE degrees and at least NECK_CHROMA of
    its chroma."""
    hue = np.degrees(np.arctan2(lab[:, 2], lab[:, 1]) - np.arctan2(cheek[2], cheek[1]))
    turned = np.abs((hue + 180.0) % 360.0 - 180.0)
    return (turned < NECK_HUE) & (np.hypot(lab[:, 1], lab[:, 2]) >= NECK_CHROMA * np.hypot(cheek[1], cheek[2]))


def painted_faces(head_middles, centres, reach=SKIN_MATCH):
    """Which of the head model's faces (their `head_middles`) are painted skin (`centres`, skin.npz's middles). Refused
    when a centre lies on no face of the model (skin.npz made from another head)."""
    distance, nearest = cKDTree(head_middles).query(centres)
    if distance.max() > reach:
        raise SystemExit(f"a painted skin triangle lies {distance.max():.2g} off the head model: skin.npz is another "
                         "head's")
    painted = np.zeros(len(head_middles), bool)
    painted[nearest] = True
    return painted


def boundary_loops(faces):
    """Each open loop of `faces` as an ordered point list (edges used by one face, head to tail)."""
    directed = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    undirected = np.sort(directed, 1)
    _, inverse, counts = np.unique(undirected, axis=0, return_inverse=True, return_counts=True)
    following = {}
    for tail, head in directed[counts[inverse.ravel()] == 1]:
        following.setdefault(int(tail), []).append(int(head))
    loops, used = [], set()
    for start in list(following):
        for first in following[start]:
            if (start, first) in used:
                continue
            loop, tail, head = [start], start, first
            while (tail, head) not in used:
                used.add((tail, head))
                if head == start:
                    break
                loop.append(head)
                choices = [step for step in following.get(head, []) if (head, step) not in used]
                if not choices:
                    break
                tail, head = head, choices[0]
            loops.append(np.array(loop))
    return loops


def stride_times(document, blob, names, parents):
    """The walking clip's seconds at the stride's three points: left foot ahead, passing, right foot ahead (the feet's
    forward gap largest, smallest, least), read off its Foot joints."""
    animation = next(found for found in document["animations"] if found["name"].startswith("walking"))
    worlds = still_rig.clip_worlds(document, blob, animation, names, parents)
    gap = worlds[:, names.index("LeftFoot"), 2, 3] - worlds[:, names.index("RightFoot"), 2, 3]
    sampler = animation["samplers"][animation["channels"][0]["sampler"]]
    seconds = still_rig.skel_usd.accessor(document, blob, sampler["input"]).ravel()
    seconds = np.linspace(seconds.min(), seconds.max(), len(gap))
    return {"left_ahead": float(seconds[np.argmax(gap)]), "passing": float(seconds[np.argmin(np.abs(gap))]),
            "right_ahead": float(seconds[np.argmin(gap)])}


def skeleton_and_model(name, model_path):
    """The dressed skeleton with its arms turned into the model's sleeves and the model stood on it: (document, blob,
    names, bind, parents, the clips rig's low SOMA points on the bind and their weights, the stood model and its
    height, the arm turns, the dressed body's path)."""
    measures = person.PEOPLE[name]
    library = person.LIBRARY if measures.get("dressed_in") == "props" else person.DRESSED_LIBRARY
    dressed = library / measures["dressed"]
    document, blob, names, dressed_bind, parents = still_rig.skeleton_of(dressed)
    rig = np.load(person.CLIPS)
    body_low, _ = still_rig.soma_on(rig, names, dressed_bind)
    height = round(float(np.ptp(body_low.vertices[:, 1])), 2)
    raw = trimesh.load(model_path, force="mesh", process=False)
    stood = still_rig.stood_at(trimesh.Trimesh(raw.vertices, raw.faces, process=False), height, body_low, names,
                               dressed_bind)
    bind, arm_turns = still_rig.arms_turned(dressed_bind, names, parents, body_low, still_rig.sampled_as(stood, stood))
    body_low, low_weights = still_rig.soma_on(rig, names, bind)
    return document, blob, names, bind, parents, body_low, low_weights, stood, height, arm_turns, dressed


def female_field(path=FEMALE_FIELD):
    """sex_field.py's woman's shape over SOMA's mean and her bust (each points, 3), refused with the command that
    makes them when missing."""
    if not path.exists():
        raise SystemExit(f"{path} missing: make it with {FEMALE_FIELD_MADE}")
    made = np.load(path)
    if "bust" not in made.files:
        raise SystemExit(f"{path} has no bust: make it again with {FEMALE_FIELD_MADE}")
    return made["field"].astype(float), made["bust"].astype(float)


def bones_kept(field, weights):
    """The field less each joint's own shift (its points' weighted mean move), blended back by the weights: the
    shape it gives the surface kept, the bones' lengths and places left to the skeleton (Anny's woman is shorter, her
    limbs too)."""
    shifts = (weights.T @ field) / np.maximum(weights.sum(0), 1e-9)[:, None]
    return field - weights @ shifts


def off_head(field, weights, names):
    """The field faded out by each point's weight on the head (Head, HeadEnd): the head is the head model's, and
    Anny's woman's face moved SOMA's mouth bag under the pull (a's lower lip flattened, a slit at its corner)."""
    head = [number for number, name in enumerate(names) if name in ("Head", "HeadEnd")]
    return field * (1.0 - weights[:, head].sum(1))[:, None]


def girdle_held(points, weights, bind, names, along=GIRDLE_ALONG, over=GIRDLE_OVER, spine=GIRDLE_SPINE):
    """`weights` with the arm's share on each shoulder's top moved to the girdle: on the skin over the upper arm's axis
    (toward the trunk's up, eased in from `over`'s first to its second) and short of `along` from its joint along the
    arm (eased out from the first to the second), the arm's weight goes to the spine (`spine` of it, Chest) and the
    clavicle (Shoulder). SOMA's weights gave the skin standing 3 to 5 cm over the arm joint 14 to 22 cm out from the
    neck 0.3 to 0.6 to the arm: lowered from the photo's pose to her sides, that cap rolled down with the arm, the
    stairwell woman's shoulder line 9 cm steep over 6 cm (4 on the r2 body, whose shoulders the head's fit had pulled
    2 to 3 cm down) and her puffer's yoke slid off (#223 shoulders, 2026-12-04). A real shoulder's top rides the
    girdle, not the arm."""
    held = np.array(weights, float)
    chest = names.index("Chest")
    for side in ("Left", "Right"):
        arm, clavicle, elbow = (names.index(side + joint) for joint in ("Arm", "Shoulder", "ForeArm"))
        joint = bind[arm][:3, 3]
        down_arm = bind[elbow][:3, 3] - joint
        down_arm /= np.linalg.norm(down_arm)
        up_arm = np.array([0.0, 1.0, 0.0]) - down_arm[1] * down_arm
        up_arm /= np.linalg.norm(up_arm)
        offsets = points - joint
        share = smoothstep((offsets @ up_arm - over[0]) / (over[1] - over[0])) \
            * (1.0 - smoothstep((offsets @ down_arm - along[0]) / (along[1] - along[0])))
        moved = share * held[:, arm]
        held[:, arm] -= moved
        held[:, chest] += spine * moved
        held[:, clavicle] += (1.0 - spine) * moved
    return held


def soma_fitted(names, bind, parents, body_low, low_weights, reference, sex=None):
    """SOMA's mid body laid on the bind, shaped and given soft tissue (module steps 2 to 4), from a woman's mean for
    `sex` "female": (points, faces, weights, record)."""
    mean, directions, mid_faces, low, low_faces = soma_model()
    weights = mid_weights(mean, low, low_faces, low_weights)
    directions = directions[:SHAPES]
    if sex == "female":
        field, bust = female_field()
        mean = mean + off_head(bones_kept(field + BUST_START * bust, weights), weights, names)
        directions = np.concatenate([directions, off_head(bones_kept(BUST_STEP * bust, weights), weights, names)[None]])
    elif sex is not None:
        raise SystemExit(f"sex {sex!r}: only 'female' has a field (none is SOMA's mean)")
    moves = joint_moves(mean[low], body_low.vertices, low_weights, parents)
    base = blended(mean, weights, moves)
    posed_directions = turned(directions, weights, moves)
    laying_rms = float(np.sqrt(((base[low] - body_low.vertices) ** 2).sum(1).mean()))
    numbers, shaped, rounds = shape_fitted(base, posed_directions, mid_faces, weights, names, bind, reference)
    tissue, offsets = soft_tissue(shaped, mid_faces, weights, names, reference)
    record = {"soma_laying_rms_m": round(laying_rms, 4), "shape_numbers": np.round(numbers, 3).tolist(),
              "fit_rounds": rounds, "tissue_most_m": round(float(offsets.max()), 4),
              "tissue_mean_m": round(float(offsets[offsets > 0].mean()), 4) if (offsets > 0).any() else 0.0,
              "outside_after_m": round(float(outside(reference, tissue)[0].max()), 4)}
    if sex == "female":
        record["bust_share"] = round(float(BUST_START + BUST_STEP * numbers[-1]), 3)
    return tissue, mid_faces, weights, record




def menton(points, eyes_middle, frame):
    """The chin's underside's level (`menton_point`'s height)."""
    return float(menton_point(points, eyes_middle, frame)[1])


def menton_point(points, eyes_middle, frame):
    """The chin's underside (the menton): on the face's midline (`frame`: across, up, front) MENTON_SEARCH
    under `eyes_middle`, the face's front read level by level (MENTON_STEP apart, the most forward point of each, never
    MENTON_BEHIND behind the eyes),
    the menton the lowest point of the level whose front falls back fastest to the next one down: where the chin's
    underside turns in to the throat. (The lowest point a hand's breadth behind the most forward one took the lower
    lip's level wherever the lips stand over the chin, and the head's nose's underside as its most forward point: on
    the stairwell woman's head model 3.7 cm over its chin, on SOMA's 2.4 cm, so `neck_lift` raised her head 0.5 cm
    for some 2; #223 neck, 2026-12-04.)"""
    across, up, front = frame
    offsets = points - eyes_middle
    under, ahead = -(offsets @ up), offsets @ front
    found = np.flatnonzero((np.abs(offsets @ across) < MIDLINE_M) & (under > MENTON_SEARCH[0])
                           & (under < MENTON_SEARCH[1]) & (ahead > -MENTON_BEHIND))
    level = np.floor((under[found] - MENTON_SEARCH[0]) / MENTON_STEP).astype(int)
    order = np.lexsort((-ahead[found], level))
    fronts = found[order][np.r_[True, np.diff(level[order]) > 0]]
    falls = (ahead[fronts[:-1]] - ahead[fronts[1:]]) / np.maximum(under[fronts[1:]] - under[fronts[:-1]], 1e-9)
    return np.asarray(points[fronts[int(np.argmax(falls))]], float)


def neck_lift(head, head_out, placement, tissue, eye_bag):
    """How far the head model, laid on the full model's head (`placement`), must rise for its chin's underside to stand
    where SOMA's own does (`menton` of each, about its own eyes: the head's eyeballs, SOMA's `eye_bag` points of
    `tissue`): the head on SOMA's own neck. Laid by the full model's head, whose neck sinks into its collar, the
    stairwell woman's chin stood 3.3 cm under SOMA's own and her neck was 5.1 cm from chin to sternal notch, 0.48 of
    her eyes to chin, where her photo's chin to the tee's neckline is 0.63 (#223 head8, 2026-12-04); pulling the
    shoulders down to the head instead (before 33acdad0a) made it 9.2 cm and slanted."""
    laid, balls, _ = head_parts(head, head_out, placement)
    frame = face_frame(placement[1])
    head_chin = menton(np.asarray(laid.vertices), (balls[0][0] + balls[1][0]) / 2.0, frame)
    soma_chin = menton(tissue, tissue[eye_bag].mean(0), frame)
    print(f"neck lift: the head's chin at {head_chin:.4f} m, SOMA's at {soma_chin:.4f} m", flush=True)
    return soma_chin - head_chin


def head_parts(head, head_out, placement):
    """The head model (`head`, head.glb's) and its eyes laid on the body (`placement`): (the head's mesh as laid,
    each eyeball's (middle, radius, front), the balls and corneas as one mesh)."""
    scale, rotation, translation = placement
    laid = trimesh.Trimesh(head_swap.moved(np.asarray(head.vertices, float), scale, rotation, translation), head.faces,
                           process=False)
    eyes = np.load(head_out / "eyes/eyes.npz")
    balls = eyeballs(eyes["eyes.points"], placement)
    eye_mesh = trimesh.Trimesh(head_swap.moved(np.r_[eyes["eyes.points"], eyes["cornea.points"]], *placement),
                               np.r_[eyes["eyes.triangles"], eyes["cornea.triangles"] + len(eyes["eyes.points"])],
                               process=False)
    return laid, balls, eye_mesh


def made(name, model_path, labels_path, head_out, photo, marks, out):
    """The body as one skin into `out` (module docstring); the record."""
    out.mkdir(parents=True, exist_ok=True)
    document, blob, names, bind, parents, body_low, low_weights, stood, height, arm_turns, dressed = \
        skeleton_and_model(name, model_path)
    labels = np.load(labels_path)
    reference = Reference(stood, labels["face_label"].astype(int), labels["label_names"])
    tissue, mid_faces, weights, fit_record = soma_fitted(names, bind, parents, body_low, low_weights, reference,
                                                         person.PEOPLE[name].get("sex"))
    weights = girdle_held(tissue, weights, bind, names)
    template_points, joint_places, hand_weights = hands.template(SOMA_RIG)
    tissue, hand_joints, hand_moves = hands.relaxed(tissue, template_points, joint_places, hand_weights)

    head = trimesh.load(head_out / "head.glb", process=False).geometry["head"]
    lift = standing_lift(document, blob, names, parents, bind)
    (scale, rotation, translation, rms), chin, axis = head_laid(np.asarray(head.vertices, float), reference, height,
                                                                -lift)
    model = np.load(SOMA)
    bags = np.zeros((len(tissue), 2), bool)
    bags[model["segment_eye_bags"], 0] = True
    bags[model["segment_mouth_bag"], 1] = True
    lifted = neck_lift(head, head_out, (scale, rotation, translation), tissue, bags[:, 0])
    translation, chin = translation + np.array([0.0, lifted, 0.0]), chin + lifted
    placement = (scale, rotation, translation)
    front = face_frame(rotation)[2]
    laid_head, balls, eye_mesh = head_parts(head, head_out, placement)
    kept = head_piece(laid_head.vertices, laid_head.faces, paint_of(head), chin - CUT_UNDER_CHIN, axis, front,
                      reference)
    laid_head = trimesh.Trimesh(laid_head.vertices, laid_head.faces[kept], process=False)
    folder = groom_of(head_out)
    bare = None if folder is None else bared_head(head_out / "head.glb", head.vertices, head.faces, folder)
    pulled_onto = laid_head if bare is None else bared_laid(bare, kept, placement)
    points, faces, places, point_weights, bags = soma_head(tissue, mid_faces, corner_places(model), weights, bags,
                                                           chin)
    points, pull_record = head_pulled(points, faces, bags, laid_head, balls, eye_mesh, placement, chin, axis,
                                      None if bare is None else (pulled_onto, bare["hair"][kept]))
    paint = HeadPaint(head, head_out, kept, bare)
    over = points[:, 1] > chin - CUT_UNDER_CHIN + line_rise(points, axis, front)
    low = points[:, 1] < chin + KEPT_UNDER_HAIRLINE
    eyes = (balls[0][0], balls[1][0])
    bearded = "beard" in {str(label) for label in labels["label_names"]}
    alpha = head_kept(points, faces, over, paint, placement, low, eyes, bare_jaw(points, eyes, front, bearded))
    picture, finish, beard_share = painted_body(points, faces, places, alpha, paint, placement, eyes, bearded)
    mouth_rim = np.concatenate([loop for loop in bag_margins(faces, bags[:, 1]) if len(loop) > 8])
    points = beard_inset(points, faces, beard_share, front, mouth_held(points, mouth_rim))
    tone = photo_neck(photo, marks)
    padded = {joint: np.r_[share, np.zeros(len(points) - len(share))] for joint, share in hand_weights.items()}
    hand_points, hand_first, hand_second = hands.fields(points, padded, hand_joints, hand_moves)
    places = placed_on_tile(places)
    Image.fromarray(picture, "RGBA").save(out / "paint.png")
    Image.fromarray(finish, "RGB").save(out / "finish.png")

    own, split_faces, split_places = split_by_places(faces, places)
    laid = {"points": points, "faces": faces, "weights": point_weights, "normals": vertex_normals(points, faces),
            "mapping": own, "places": split_places, "split_faces": split_faces,
            "part_of": np.full(len(faces), still_rig.PARTS.index("suit"))}
    sizes = still_rig.written(out / "body.glb", document, blob, bind, laid,
                              {"base_color": np.full((4, 4, 3), 178, np.uint8)})
    to_rig = np.eye(4)
    to_rig[:3, :3], to_rig[:3, 3] = scale * rotation, translation
    times = stride_times(document, blob, names, parents)
    np.savez_compressed(out / "body.npz", head_to_rig=to_rig, chin_level=chin, height=height, skin_srgb=tone,
                        relief_most=RELIEF_MOST, hair_roughness=HAIR_ROUGHNESS,
                        hair_scale=bare["scale"] if bare is not None else 0.0,
                        hands_points=points[hand_points], hands_first=hand_first, hands_second=hand_second,
                        **{f"walking/{point}": seconds for point, seconds in times.items()})
    lengths = np.linalg.norm(points[faces] - points[np.roll(faces, 1, axis=1)], axis=2)
    record = {"person": name, "model": str(model_path), "dressed": str(dressed), "height_m": height,
              "arm_turns_degrees": arm_turns, **fit_record,
              "head": {"scale": round(float(scale), 4), "rms_m": round(float(rms), 4), "chin_m": round(chin, 4),
                       "standing_lift_degrees": round(lift, 2), "neck_lift_m": round(float(lifted), 4),
                       "piece_faces": int(kept.sum()),
                       **pull_record},
              "skin": {"points": int(len(points)), "faces": int(len(faces)),
                       "longest_edge_m": round(float(lengths.max()), 4),
                       "open_edges": still_rig.open_edges(trimesh.Trimesh(points, faces, process=False)),
                       "tone_srgb": np.round(tone, 3).tolist()},
              "stride": times, **sizes}
    (out / "body.json").write_text(json.dumps(record, indent=1))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("name")
    parser.add_argument("model", type=pathlib.Path)
    parser.add_argument("labels", type=pathlib.Path)
    parser.add_argument("head", type=pathlib.Path)
    parser.add_argument("photo", type=pathlib.Path)
    parser.add_argument("marks", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    options = parser.parse_args()
    record = made(options.name, options.model, options.labels, options.head, options.photo, options.marks,
                  options.out)
    print(f"body: shape {record['shape_numbers'][:4]}..., tissue most {record['tissue_most_m']} m, head rms "
          f"{record['head']['rms_m']} m, pull {record['head']}, skin {record['skin']}; {options.out / 'body.json'}",
          flush=True)


if __name__ == "__main__":
    main()
