"""A generated person's naked body as one skin (#223, the clean foundation's layer 1): SOMA's body fitted inside the
full-person TRELLIS.2 model, soft tissue added from it, and SOMA's own head and neck registered onto the route's head
model and refined, one mesh, one set of texture places and one paint. Nothing of the person's shell is drawn: it is
the reference the body is fitted into.

    python -m tools.characters.generated.body <name> <person.glb> <labels.npz> <head out> <close-up> <marks.json>
        <own.npz> <out>

<person.glb> is the A-pose full-person TRELLIS.2 model and <labels.npz> its faces' labels (the clean-scan gate 2's
SAM 3 + GeoSAM2 labeller: `face_label` per face, `label_names`); <head out> is head.py's folder (head.glb, face, eyes,
lids, skin), the route's own, made from the head close-up, and <close-up> and <marks.json> that close-up and its
MediaPipe marks (marks.py). (The bare-neck close-up's head gave a real neck but a narrower man's face, 2026-11-30;
SOMA's own neck is the neck.) <own.npz> is the person's own body and skeleton (own_body.py, read off the picture
<person.glb> was made from); person.PEOPLE's dressed body gives only the glTF its clips ride in.

The steps (plain numpy, scipy and trimesh on the processor; a few minutes, under 8 GB):
1. The skeleton is the person's own (`own_bind`: own_body.py's, SAM 3D Body's read of their picture laid on SOMA-X as
   an MHR identity, in the picture's posture, at person.PEOPLE's height): every bone and the stand are theirs, never
   a library body's (#223 body41: a and c stood on one borrowed body, 10 and 14 cm too tall, the man 3 cm short, every
   bone SOMA's mean times one scale, the neck centred in slices through hair and hoods). The dressed body's clips are
   carried onto those bones (`rests_laid`: each joint's rest place its bind's in its parent's frame; their hips'
   travel scaled by the hips' height, `strides_scaled`), and the clips' trunk, neck and head keys play as turns from
   their standing frame laid on that rest (`clips_on_rest`): the person stands as in their picture and every clip
   keeps its own motion from there. own.npz is refined against the full-person model before (own_refine.py: the
   MHR shape, the trunk's, neck's and head's turns, the model's size and place, fitted to its skin and close-fitting
   garments, bounded by the rest; #223 body43, the read's neck leant 26 to 31 degrees, the head 8 to 9 cm in front of
   the chest), and the model stands where that fit stood it (`model_placed`, own.npz's `model_matrix`).
2. The person's own SOMA mid detail (18056 points) stands on that bind as SOMA-X posed it, SOMA's own weights carried
   onto the mid points (`mid_weights`). Its shape is the refine's (a second fit of SOMA's own shape numbers on top of
   it, `shape_fitted`, is gone with the refine).
3. Soft tissue (`soft_tissue`): what the shape cannot reach, along SOMA's normals, from skin and tight garments only
   (less their EASE), smoothed over TISSUE_SMOOTH rounds, clamped to TISSUE_MOST and never past any garment less
   LEAST_CLEAR; none at the hands, feet and head or under loose cloth.
   Each shoulder's top over the upper arm's axis, short of GIRDLE_ALONG from its joint, rides the girdle
   (`girdle_held`): the arm's weight there goes to the clavicle and the spine, so it stays up as the arms come down.
4. The head model (head.glb's mended head, its eyeballs and corneas) is laid on the model's head by head_swap's
   scale-scanned two-way trimmed ICP (`head_laid`), its front (the photo's camera axis) laid level at the rest, where
   the standing clip's first frame stands (`pitch_laid`, `clips_on_rest`), and raised so its menton stands at SOMA's
   own (`menton_lift`, soma.json's menton; `neck_lift` is left as a check). Its piece is every face but its cloth's
   (`head_piece`: its hood's and collar's faces off); where the hair step has grown the head's strands (HAIR_FOLDER
   beside the head's: kept.glb and groom.npz) it is bared as the step left it (`bared_head`: the hair's faces off, the
   beard laid smooth).
5. SOMA's head is registered onto the head model's skin (`head_fit`, #223 head33; it replaced a closest-place pull
   under height bands, whose folds every later patch restated): the target is the piece's skin faces alone (never its
   hair, beard shell or the hair step's scalp patch), its outer wall wound out and Taubin-smoothed (`head_fit.
   head_target`). SOMA's posed head is first laid again from its mean (`head_fit.unsheared`: the posing crushed and
   folded the skin under the chin). Its head region (over its jaw ring, data/people/head/soma.json, `soma_marks`) is
   laid on the target by similarities on its landmarks, then by landmark-guided non-rigid ICP (`head_fit.mid_laid`:
   the lid margins on the head model's lid openings' margins, the mouth rim on its lips' seam, the nose's tip and the
   menton on its, `head_marks`; the jaw ring held on the skin under the chin, `neck.jaw_places`), and the join (the
   band between the jaw ring and the neck ring, and the head's skin just over the jaw ring) is laid as one smooth move
   off SOMA's mean laid on the neck (`neck.joined`): nothing under the
   neck ring moves. SOMA's head and neck are then refined
   (`soma_head`: HEAD_ROUNDS rounds of red-green splitting over the head and band, then the head; 4.7 mm edges to some
   1.2 mm on the face), each new point carrying the mean of its edge's ends' weights, texture places and marks, laid
   once more (`head_fit.fine_laid`, to its loose end, then pulled onto the head model's own skin as a28 did last,
   `head_fit.pulled_on`, never its jaw's underside, `head_fit.jaw_underside`), each bag carried by its rim
   (`rims_carried`), the eye bags laid on the balls (`bags_in_balls`) and the mouth bag drawn in (`mouth_drawn_in`).
   SOMA's weights stay its own: the jaw, eyes and neck move as SOMA's do. (Four rounds stitched the head model's own
   head onto SOMA at a cut, 2026-11-30: two meshes with two paints met at a toothed line, flaps and colour steps however
   the edge was laid.)
6. The paint (`painted_body`): one picture on SOMA's own texture places (its first tile, the head and neck; every
   other face on a clear texel, EMPTY_PLACE), baked along each texel's normal (`projected`: the nearest hit out or in
   within BAKE_CAGE, its closest place only where no ray meets the piece): where it meets skin (`HeadPaint.skin_on`)
   the photo's face texture at the place it meets (`PhotoRead`: by the texture's alpha and how squarely the texel
   faces the head's front) over the head model's own paint lifted, and under the mouth (`under_mouth`) over the
   person's own skin (`neck.SkinField`: continued from the photo to the tone),
   elsewhere the head model's paint (`HeadPaint.colour_on`: its hair, its scalp); where the photo saw its mirror image
   across the face's midplane better, read there (`sides_read`), a pale blot in the beard taken to
   the beard's colour round it (`beard_darkened`), the beard read in SOMA's beard zone alone; its alpha SOMA's head
   share (whole over the jaw ring, eased out across the band to none at the neck ring, `neck.share`), none
   on hair over a beardless jaw, eased in from there over KEPT_FADE (`head_kept`). (Read at each texel's closest place
   with the photo at the texel itself, the brows, lids and nose drew twice, 2026-11-30.) A second picture, the finish:
   the head's relief (how far the hit lies off the body along the normal, less its smoothed lie, `masked_smooth`) on
   its hair and beard, how much is hair and how much beard (`HeadPaint.hair_on`). The body's skin tone (sRGB) is the
   close-up's own neck (`photo_neck`): the library skin under the paint is toned to it.

Writes <out>/body.glb (the dressed skeleton and clips, the body as still_rig's OUTFIT node, its one part `suit`; every
weight in its four strongest), <out>/paint.png (the paint, RGBA), <out>/finish.png (relief, hair, beard),
<out>/body.npz (the head model's placement, the skin tone, the relief's span, the hair's roughness, the hair step's
scale (`hair_scale`, 0 when the painted hair is kept), the stride's times) and <out>/body.json (the fit's and the head
registration's measures, `head_fit.measures`).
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
from scipy.spatial import cKDTree

from tools.characters.generated import beard as beard_step
from tools.characters.generated import hands, head_fit, head_swap, neck as neck_join, own_refine, person
from tools.characters.generated.eyes import midplane, reflected

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "still_rig"))
import still_rig  # noqa: E402  (its own folder's imports: people/glb, maker/prop_rig)

SOMA = pathlib.Path.home() / ".cache/gemx-check/soma/SOMA_neutral.npz"
SOMA_RIG = SOMA.parent / "SOMA_template_rig.usda"  # SOMA's own joints and skin weights, its fingers' (hands.py)
STANDING = "standing"  # the clip whose first frame the person stands in (blender_body's standing stills and close-ups)
# The head model's front (+z) is its close-up photo's camera axis: TRELLIS.2 builds it in the photo's view and its eyes
# look straight along it, so a head laid with that axis level faces a level camera as the photo did. It is laid level
# at the rest, never where the trimmed ICP turned it (on an older woman's round bob 6.4 degrees up: her face read 5.9
# degrees up of the photo's, the chin's underside showing, and the chin 15 mm over the full model's own, a longer neck;
# face round 2, 2026-12-01), and the standing frame stands in the rest (`clips_on_rest`), so it stays level there.
# The trunk, neck and head joints the clips play as turns from their standing frame laid on the rest (`clips_on_rest`):
# the clips' own standing frame leant the trunk 3.2 to 4.5 degrees back and turned the head 4.3 up from the rest, and
# the walk leant the chest 4.3 forward and the head 7.7 up from it, so the head was laid 4.25 degrees down at the rest
# to stand level (its chin pressed 10 to 20 mm into the throat against the person's own model) and stood 2 to 3 cm
# behind the model's face (#223 post38). The hips and legs keep the clips' own keys: the feet never move.
POSTURE_JOINTS = ("Spine1", "Spine2", "Chest", "Neck1", "Neck2", "Head")
# The clips whose Head looks ahead on average, its own bob kept (`gaze_levelled`): Kimodo's library walk (12-07)
# carried the Head 16.6 degrees up of the standing frame at the median (13.4 to 18.8; the older v1 walk 3.6), so every
# person walked gazing at the sky though her photo looks ahead (#223 12-17); levelled, c's walk 0.4 (-2.6 to 2.4),
# its 10.4 degree range kept. The clips with work in front keep their own look (the bench's Head 36 degrees down).
GAZE_LEVEL = ("walking",)
# Each label's fit (own_refine.KINDS, its kind, ease and pull) and the matching's limits are the refine's: soft tissue
# reads them as the refine does.
KINDS, HAIR_LABELS, LEAST_CLEAR = own_refine.KINDS, own_refine.HAIR_LABELS, own_refine.LEAST_CLEAR
NORMAL_AGREE, MATCH_REACH = own_refine.NORMAL_AGREE, own_refine.MATCH_REACH
FREE_JOINTS = ("Hand", "Foot", "ToeBase", "ToeEnd", "Head", "HeadEnd", "Root")  # their points take no soft tissue
TISSUE_MOST = 0.02
TISSUE_SMOOTH = 25
SKIN_MATCH = 1e-5  # a painted skin triangle's middle (skin.npz's) on a head model face's within this (its units)
HEAD_ROUNDS = 2  # rounds of refinement: SOMA's 4.7 mm face to some 1.2 mm
MATCH_AGREE = 0.3  # a head face counts as a closest place where its normal and the query's agree this much (either way)
MENTON_SEARCH = (0.07, 0.15)  # the chin's underside is looked for this far under the eyes' middle: under the nose
# (its underside falls back as steeply) and over the chest
MENTON_STEP = 0.005  # m: the face's front is read on the midline level by level this far apart (SOMA's mid: 4.7 mm)
MENTON_BEHIND = 0.08  # m: the throat's front lies within this behind the eyes' middle, the nape far further (on SOMA's
# 4.7 mm mid detail a level can hold only nape points)
MIDLINE_M = 0.006  # a point this near the face's midline (either side) is on it
# SOMA's head is registered on the head model's own landmarks (`head_marks`; a28's, #223 face68, 2026-12-06: the
# ICT-FaceKit face fitted to the photo's MediaPipe points that stood in for them from face45 held its eyes wide
# (eyeWide 0.8 to 1.0) and its jaw open (jawOpen 0.56): the face 5% longer, the chin a V under the head model's U).
OPENING_HALF = 0.022  # m either side of an eyeball's middle the lid opening is looked for
OPENING_CELLS = 160
NOSE_ACROSS = 0.012  # m either side of the eyes' middle the nose's tip is looked for
NOSE_UNDER_EYES = (0.015, 0.06)  # m under the eyes' middle
SEAM_UNDER_NOSE_M = 0.045  # the lip seam is looked for down to this under the nose's tip
SEAM_STEP_M = 0.0005  # m between a profile's rays down the face
SEAM_SMOOTH = 3  # samples a profile is averaged over before its creases are read
SEAM_DEEP_M = 0.0005  # a crease at least this deep between the bulges either side of it counts
SEAM_FOLLOW_M = 0.002  # along the mouth, each column's seam is looked for within this of the one beside it
SEAM_COLUMN_M = 0.001  # m between the columns the seam is followed along
SEAM_PAST_M = 0.003  # the seam is followed this far past SOMA's mouth rim's widest point
LIP_MIDDLE_M = 0.005  # the lips' line in the photo is looked for this near the nose's column (`lips_spanned`)
# SOMA's mouth rim is pinned across the lips' line the photo shows, corner to corner (#223 face68, 2026-12-06: pinned at
# its own offsets across, a's rim ran 70 mm wide on lips 46 mm wide in her photo, and her mouth stood open as a thin
# bright slit some 11 mm out of each corner, pale where the mouth bag's rim faces wore its paint; face68
# round 4, 2026-12-06, the rims exactly on their pins and a28's paint, the slit still at both corners)
GIRDLE_ALONG = (0.02, 0.10)  # m along the upper arm from its joint: the skin over the arm's axis nearer the joint than
# the first is the shoulder girdle's (`girdle_held`), the arm's own again by the second
GIRDLE_OVER = (-0.02, 0.04)  # m over the arm's axis (toward the trunk's up): the girdle's share eases in from the first
# to the second (eased in over 0 to 2 cm, the edges round the front and back of the shoulder squashed to a fifth)
GIRDLE_SPINE = 0.5  # of the arm's weight taken off the shoulder's top, this share to the spine (Chest), the rest to the
# clavicle (Shoulder): the clip's clavicles turn 22 degrees from the pictured pose to its first frame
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
MOUTH_BACK = 0.008
EMPTY_PLACE = (1e-4, 1e-4)  # the texel every face off the paint's tile reads: clear (alpha 0), the tone alone
TEXEL_CANDIDATES = 10
PAINT_SIZE = 4096
PAINT_BLEED = 4
KEPT_FADE = 0.03  # m inside the edge of what the head's paint keeps it is whole
# Hair grows on the scalp: on a person with no beard, the head's hair paint is never kept under the mouth in front of
# the ears (a woman's hair hanging behind her jaw was baked onto its underside as torn dark streaks, 2026-12-01).
JAW_UNDER_EYES = 0.065  # m under the eyes' middle: the mouth's level
MOUTH_EASE_M = 0.01  # m under the mouth's level the jaw's share (`under_mouth`) eases in over, none at the level: eased
# in over it, a's unseen lip corner wore her own skin, a pale streak at her mouth (#223, 2026-12-16)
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
# The head model's piece SOMA is registered onto and painted from: the route's own close-up head, its cloth off. The
# bare-neck head (2026-11-30, skin1) gave a real neck but a narrower man's face; SOMA's own neck is the neck now.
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
BEARD_EDGE_M = 0.02  # m inside SOMA's beard zone over which the beard's paint eases in from its edge (`eased_in`): cut
# at the zone, its even shade stood 10 L under the skin beside it in one row under the hoodie man's chin (#223, 12-16)
BEARD_INSET_M = 0.004  # the skin under a beard set in this far where it faces away from the front (its sides and under
# the jaw): the head model's beard is a shell at the beard's outer surface, and the strands grown on it stood a beard's
# length further out, a heavy mass below the jaw (2026-12-01)
INSET_ROUNDS = 12  # rounds of neighbours' means the set-in is smoothed over (the shell's lumps turn its normals)
MOUTH_HELD_M = 0.007  # the skin this close to SOMA's mouth bag's rim (the lips and their corners) is never laid
MOUTH_FADE_M = 0.014  # smooth or set in, the hold easing out over this past it: smoothed with the beard round them,
# the hoodie man's lips parted (beard4's C, 2026-12-01); eased over 5 mm the skin moved 4.6 mm within 4 mm of the hold,
# a soft ledge ringing the lips (beard5's H), over 14 mm 1.0 mm (beard6)
BEARD_SMOOTH_ROUNDS = 150  # rounds of Taubin's smoothing the skin under a beard is laid smooth over (by its share eased
# to all of it at BEARD_FULL): the strands lie flat along the skin, and on the head model's beard lumps they went under
# at each rise and out at each hollow, dark tufts on bare patches (2026-12-01). Neighbours' means shrank the chin and
# jaw with the lumps: 150 rounds of them keep under 0.6% of a 5 cm wave, and the hoodie man's chin stood 5.2 mm
# (median) inside his head model's (#223 face, 2026-12-15); Taubin's keep a wave over 12 edges long (some 15 mm)
# whole and take one under 6 edges (the lumps)
# The face wears a28's paint (#223 face68, 2026-12-06): the skin step's face texture read at the head model's place
# each body point reads (`projected`, the texture's planar box over the head's front, `HeadPaint.photo_at`), by its
# alpha and by whether the close-up saw that place (skin.npz's front, `HeadPaint.seen_on`), over the head model's own
# paint lifted by skin.npz's paint_gain (`HeadPaint.lifted_on`). Through the camera fitted to an ICT-FaceKit face the
# photo followed a face that was not the head model's (the owner read a younger, doll-like person); read at the head's
# place but laid over the person's own skin continued from it (`neck.SkinField`) instead of the head's own paint, eased
# in from the texture's outline with its holes (the eyes' openings) filled and by how squarely the body faced the
# camera, a's ArcFace likeness to her photo fell from a28's 0.46 to 0.30 with a28's own head (the coordinator's swap,
# /tmp/diag223, 2026-12-06). The person's own skin is the paint only under the jaw ring, across the join to the neck
# (`neck.photo_kept`), and on skin the head model has no painted skin for (a bared head's leftovers).
GAIN_MOST = 1.4  # the paint's lift (skin.npz's paint_gain, up to 2.3 in a socket's baked shade) at most: the body's
# shallower inner eye corners and lip read the socket's lift and glowed near white (2026-11-30)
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


def blended(points, weights, moves):
    """Linear blend skinning of `points` by `moves`."""
    homogeneous = np.c_[points, np.ones(len(points))]
    return np.einsum("pj,jab,pb->pa", weights, moves, homogeneous)[:, :3]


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


def neighbours(faces, count):
    """The points' adjacency as a row-normalised sparse matrix (each row the mean of its neighbours)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    graph = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    graph = ((graph + graph.T) > 0).astype(float)
    return sparse.diags(1.0 / np.maximum(np.asarray(graph.sum(1)).ravel(), 1.0)) @ graph


def soft_tissue(points, faces, weights, names, reference, rounds=TISSUE_SMOOTH):
    """SOMA's points moved along their normals by what the shape left (module step 3); (points, offsets)."""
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


def head_laid(head_points, reference, height):
    """The head model placed on the full model's head (`head_placed`, module step 4), its front laid level
    (`pitch_laid`), and its chin's level there: (placement (scale, rotation, translation, rms), the chin's level, the
    head's axis (x, z))."""
    target = reference.points[np.isin(reference.kind, ("skin", "none"))
                              & (reference.points[:, 1] > height * (1 - 2 * head_swap.HEAD_SPAN))]
    placement = pitch_laid(head_points, head_placed(head_points, target, height), 0.0)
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


def head_piece(points, faces, paint, reference):
    """The head model's faces SOMA is registered onto and painted from: not cloth by their paint (`is_cloth`, never
    where the full-person model's nearest face is hair: an older woman's grey hair read as a grey hood and the piece
    lost the head's top, 2026-12-01) nor by the full-person model's labels (a face within LABEL_REACH of a garment's
    surface: a hood's dark inside, the collar at the nape), their largest piece (joined across the glTF's UV seams),
    its ragged edge worn (`edge_smoothed`). No height line: the head's border is SOMA's own jaw ring (`soma_marks`)."""
    middles = points[faces].mean(1)
    distance, nearest = reference.tree.query(middles)
    garment = reference.cloth[nearest] & (distance < LABEL_REACH)
    cloth = is_cloth(paint) & ~reference.hair[nearest]
    joined = welded(points, faces)
    return largest_piece(joined, edge_smoothed(joined, largest_piece(joined, ~cloth & ~garment)))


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
        distance. No queries find nothing (a bearded man's bare jaw asks none: #223 head34)."""
        found = [[np.zeros((0, 3))], [np.zeros(0, int)], [np.zeros((0, 3))], [np.zeros(0)]]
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


def seam_pins(rim, nose, columns, seams, frame):
    """Each SOMA mouth `rim` point's pin: the lips' seam (`columns`, its points' offsets across from the `nose` tip,
    and `seams`, its points, corner to corner) at the point's share across the rim's span, so the upper and the lower
    lip meet on it and the rim's corners on the seam's."""
    offsets = (rim - nose) @ frame[0]
    span = offsets.max() - offsets.min()
    if span > 0:
        offsets = columns.min() + (offsets - offsets.min()) / span * (columns.max() - columns.min())
    return np.column_stack([np.interp(offsets, columns, seams[:, axis]) for axis in range(3)])


def graph_laplacian(faces, count):
    """The mesh's graph Laplacian (each point's degree less its neighbours), sparse."""
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), 1), axis=0)
    adjacency = sparse.csr_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count))
    adjacency = adjacency + adjacency.T
    return sparse.diags(np.asarray(adjacency.sum(1)).ravel()) - adjacency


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


def soma_head(points, faces, places, weights, marks, rounds=HEAD_ROUNDS):
    """SOMA's head and neck refined: `rounds` rounds of `refined`, the first over every face touching a point not
    `marks["held"]` (the head region and the band, `soma_marks`), the next over the faces wholly in `marks["head"]`.
    Each new point carries its edge's ends' mean weight and each mark held by both its ends (a point between the
    neck ring and the band is the band's). (points, faces, places, weights, marks, parents: the sparse (new points,
    SOMA's points) matrix of every round)."""
    total = sparse.identity(len(points), format="csr")
    for round_ in range(rounds):
        marked = (~marks["held"][faces]).any(1) if round_ == 0 else marks["head"][faces].all(1)
        points, faces, places, parents = refined(points, faces, places, marked)
        weights = parents @ weights
        marks = {name: (parents @ mark.astype(float)) > 0.99 for name, mark in marks.items()}
        total = parents @ total
    return points, faces, places, weights / weights.sum(1, keepdims=True), marks, total


def bag_margins(faces, bag):
    """The rims of the faces wholly in `bag` (their open loops: the lid margins of SOMA's eye bags)."""
    return boundary_loops(faces[bag[faces].all(1)])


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
    """The head model's paint (its hair, beard edges and scalp; its skin faces, `painted`, wear the photo's face
    texture at their own places, `photo_at`, over the person's own skin, `neck.SkinField`) and the photo's face
    texture (skin/face.png on skin.npz's planar `box`). Only the `kept` faces (`head_piece`), in their order."""

    def __init__(self, head, head_out, kept, bare=None):
        skin = np.load(head_out / "skin/skin.npz")
        self.points, self.faces = np.asarray(head.vertices, float), np.asarray(head.faces)[kept]
        self.atlas = np.asarray(head.visual.uv, float)
        welded_at = cKDTree(skin["points"]).query(self.points)[1]
        self.thin = np.asarray(skin["thin_dark"], float)[welded_at]
        self.front = np.asarray(skin["front"], float)[welded_at]
        self.gain = np.minimum(np.asarray(skin["paint_gain"], float)[welded_at], GAIN_MOST)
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
        self.thin = np.r_[self.thin, np.zeros(added)]
        self.front = np.r_[self.front, np.zeros(added)]
        self.gain = np.r_[self.gain, np.ones((added, 3))]
        self.scalp_colour = np.r_[np.zeros((count, 3)), linear_of(np.asarray(bare["scalp_colours"], float))]

    def ears_filled(self, centre, eyes, scale):
        """The ears' folds the skin step missed made skin (EAR_BACK_M, EAR_UNDER_EYES_M): the head's faces neither
        painted skin nor scalp (its hair is off) behind the beard's room and in front of the ears' back, over their
        lobes, under the hair step's head `centre` and `eyes` (the head's units, `scale` to metres): skin, so they
        wear the skin's paint."""
        middles = self.points[self.faces].mean(1)
        forward = (middles[:, 2] - centre[2]) * scale
        over = (middles[:, 1] - np.mean(eyes, axis=0)[1]) * scale > -EAR_UNDER_EYES_M
        missed = ~self.painted & ~self.scalp & (forward < beard_step.EARS_FRONT_M) & (forward > -EAR_BACK_M) & over
        self.painted = self.painted | missed

    def spread(self, values, triangles, shares):
        """Per-point `values` at the places (`triangles`, barycentric `shares`)."""
        return np.einsum("pc,pc...->p...", shares, values[self.faces[triangles]])

    def photo_at(self, places):
        """The photo's face texture at head-model `places` (its planar box over x and y) and its alpha there (none off
        the box)."""
        x0, x1, y0, y1 = self.box
        planar = np.c_[(places[:, 0] - x0) / (x1 - x0), (places[:, 1] - y0) / (y1 - y0)]
        inside = (planar >= 0).all(1) & (planar <= 1).all(1)
        planar = np.clip(planar, 0.0, 1.0)
        return still_rig.bilinear(self.face, planar), still_rig.bilinear(self.face_share, planar)[:, 0] * inside

    def lifted_on(self, triangles, shares):
        """The head model's own paint at its places (`triangles`, barycentric `shares`) lifted by skin.npz's
        paint_gain (at most GAIN_MOST) on its painted skin: a28's skin under the photo."""
        lift = np.where(self.painted[triangles][:, None], self.spread(self.gain, triangles, shares), 1.0)
        return self.colour_on(triangles, shares) * lift

    def seen_on(self, triangles, shares):
        """How far the photo saw the head model's places (`triangles`, barycentric `shares`): skin.npz's `front`, the
        places that are the front-most surface the close-up saw; a fold's hidden side (the lids' and the lips' inner
        faces) is not, and wore the photo of the place in front of it (a28's reading, #223 face68)."""
        return self.spread(self.front, triangles, shares)

    def rootless(self, queries, reach):
        """Which `queries` (the head model's frame) have no strand's root within `reach` (its units); none without
        the hair step's roots."""
        if self.roots is None:
            return np.zeros(len(queries), bool)
        return ~np.isfinite(self.roots.query(queries, distance_upper_bound=reach)[0])

    def colour_on(self, triangles, shares):
        """The linear colour of the head model's paint at its places (`triangles`, barycentric `shares`), its scalp's
        own colour on the scalp."""
        colour = still_rig.bilinear(self.paint, self.spread(self.atlas, triangles, shares))
        return np.where(self.scalp[triangles][:, None], self.spread(self.scalp_colour, triangles, shares), colour)

    def colour_at(self, queries, normals):
        """The linear colour at the head model's closest place to each of `queries` (its own frame) whose face agrees
        with its `normals`."""
        _, triangles, shares, _ = self.surface.closest(queries, normals)
        return self.colour_on(triangles, shares)

    def hair_at(self, queries, normals):
        """How much the head model's closest place to each of `queries` (its own frame) is hair: neither the skin's
        paint (`skin_on`) nor the scalp, so none on a bared head (its leftovers by c's bob read as hair took the paint
        off her chin and cheek, the body's plain skin showing grey beside the photo, #223 face52)."""
        _, triangles, _, _ = self.surface.closest(queries, normals)
        return (~(self.skin_on(triangles) | self.scalp[triangles])).astype(float)

    def skin_on(self, triangles):
        """Which places wear the skin's paint: painted skin, and on a bared head (its strands' `roots` known) every
        face but its scalp: what the hair step left unlabelled there is skin or the beard's smoothed shell (the hoodie
        man's sideburn and the hood's edge round his neck drew TRELLIS.2's hair and collar paint in torn patches, #223
        face52)."""
        if self.roots is None:
            return self.painted[triangles]
        return ~self.scalp[triangles]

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


def bare_jaw(points, eyes, front, bearded):
    """The points no hair grows on: under the mouth (JAW_UNDER_EYES under the `eyes`' middle) in front of the ears
    (EAR_BEHIND_EYES behind it along `front`), unless the person is `bearded`."""
    middle = (np.asarray(eyes[0], float) + np.asarray(eyes[1], float)) / 2.0
    zone = (points[:, 1] < middle[1] - JAW_UNDER_EYES) & ((points - middle) @ front > -EAR_BEHIND_EYES)
    return zone & (not bearded)


def under_mouth(points, eyes, ease=MOUTH_EASE_M):
    """Each point's share of the jaw: none over the mouth's level (JAW_UNDER_EYES under the `eyes`' middle), whole
    `ease` under it, smooth between. There the close-up never saw the skin it did not see (the chin's and the jaw's
    undersides, the neck's sides under the ears): the head model's paint and shape there are TRELLIS.2's guess, lit
    from over the head and pressed by its collar and scarf (#223, 2026-12-16: c's chin and jaw)."""
    level = (np.asarray(eyes[0], float)[1] + np.asarray(eyes[1], float)[1]) / 2.0 - JAW_UNDER_EYES
    return smoothstep((level - np.asarray(points, float)[:, 1]) / ease)


def head_kept(points, faces, share, paint, placement, bare=None, fade=KEPT_FADE):
    """Each point's share of the head model's paint: `share` (whole over SOMA's jaw ring, eased out across the band
    to none at its neck ring: `neck.share`), none on the head's hair where the point is `bare` (`bare_jaw`),
    eased in from there to whole `fade` inside along the surface. The head paint's own edge is never faded both ways
    (the beard's rim, the nape's painted hair showed at half its step, 2026-11-30); its neck paint, read by a height
    line and its paint's plainness, left a faded line along the jaw where the pull's fold lay (#223 head33)."""
    scale, rotation, translation = placement
    blocked = share <= 0
    if bare is not None:
        chosen = np.flatnonzero(bare & ~blocked)
        normals = vertex_normals(points, faces)
        hair = paint.hair_at((points[chosen] - translation) @ rotation / scale, normals[chosen] @ rotation)
        blocked[chosen[hair > 0.5]] = True
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edge = np.unique(pairs[~blocked[pairs[:, 0]] & blocked[pairs[:, 1]] & (share[pairs[:, 1]] > 0), 0])
    within = pairs[~blocked[pairs[:, 0]] & ~blocked[pairs[:, 1]]]
    lengths = np.linalg.norm(points[within[:, 0]] - points[within[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (within[:, 0], within[:, 1])), shape=(len(points), len(points)))
    distance = csgraph.dijkstra(graph, directed=False, indices=edge, limit=fade, min_only=True) if len(edge) \
        else np.full(len(points), np.inf)
    return np.where(blocked, 0.0, share * smoothstep(np.nan_to_num(distance, posinf=fade) / fade))


def worn_field(points, faces, worn, kept, painted, tone):
    """The skin down the join (`neck.SkinField`) continued from the colour each point's skin wears (`worn`, linear:
    the photo where it saw, the head model's own paint lifted where it did not) by its `kept` share (the face's,
    `neck.photo_kept`, on its bare skin: never its hair, scalp or beard), to the `tone` where the paint is not drawn
    (not `painted`): the field meets the head's paint where the kept share fades out with no step (#223, 12-16: made
    from the photo alone, it stood 5 L (a) to 15 L (c, p90) off the head model's paint under the chin, where the
    photo never saw, across a fade 4 to 11 mm high: a line across the throat the owner saw on a)."""
    return neck_join.SkinField(points, faces, worn, kept, painted, tone)


def eased_in(points, faces, inside, fade):
    """Each point's share easing in from the edge of the `inside` points: none outside, whole `fade` (m) inside along
    the surface, smooth between."""
    pairs = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edge = np.unique(pairs[inside[pairs[:, 0]] & ~inside[pairs[:, 1]], 0])
    within = pairs[inside[pairs[:, 0]] & inside[pairs[:, 1]]]
    lengths = np.linalg.norm(points[within[:, 0]] - points[within[:, 1]], axis=1)
    graph = sparse.csr_matrix((lengths, (within[:, 0], within[:, 1])), shape=(len(points), len(points)))
    distance = csgraph.dijkstra(graph, directed=False, indices=edge, limit=fade, min_only=True) if len(edge) \
        else np.full(len(points), np.inf)
    return np.where(inside, smoothstep(np.nan_to_num(distance, posinf=fade) / fade), 0.0)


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


def beard_of(hair, thin, zone):
    """Each point's beard share: its hair or thin dark paint (`HeadPaint.hair_on`) in SOMA's beard `zone` (soma.json's
    `beard` mask: the face under the cheekbones and the chin's underside, never the nose, the lips' bags, the band or
    the neck)."""
    return np.maximum(hair, thin) * zone


class PhotoRead:
    """The photo's face texture worn on the body (#223 face68: a28's reading): at the head model's place each body
    point reads along its normal (`projected`, a cage of BAKE_CAGE; `HeadPaint.photo_at`), by the texture's alpha there
    and how far the photo saw that place (`HeadPaint.seen_on`); and each body point's `kept` share of the head's face
    (`neck.photo_kept`: whole over the jaw ring, none down the band), its nearest's; and its share of the `jaw`
    (`under_mouth`), its nearest's, none when not given."""

    def __init__(self, paint, mesh, placement, points, kept, jaw=None):
        self.paint, self.mesh, self.placement = paint, mesh, placement
        self.tree, self.kept = cKDTree(points), np.asarray(kept, float)
        self.jaw = np.zeros(len(self.kept)) if jaw is None else np.asarray(jaw, float)

    def at(self, places, triangles, shares):
        """(the face texture, linear, at head-model `places` (on `triangles` at barycentric `shares`); its share)."""
        colour, alpha = self.paint.photo_at(places)
        return colour, alpha * self.paint.seen_on(triangles, shares)

    def kept_at(self, points):
        """The head's face's share at body `points` (their nearest's `kept`)."""
        return self.kept[self.tree.query(points, workers=-1)[1]]

    def jaw_at(self, points):
        """The jaw's share at body `points` (their nearest's `jaw`, `under_mouth`; none when not given)."""
        return self.jaw[self.tree.query(points, workers=-1)[1]]

    def photo_on(self, points, normals):
        """`at` the places body `points` read along their `normals`, by the face's share there (`kept_at`)."""
        scale, rotation, translation = self.placement
        places, triangles, shares, _ = projected(self.paint, self.mesh, (points - translation) @ rotation / scale,
                                                 normals @ rotation, BAKE_CAGE / scale)
        colour, share = self.at(places, triangles, shares)
        return colour, share * self.kept_at(points)


def paint_read(paint, mesh, points, normals, placement, view, fill):
    """The head model's paint at body `points` along their `normals` (`projected`, a cage of BAKE_CAGE): per point its
    linear colour, how much hair, how much thin dark paint, how much the photo saw, how far the hit lies along the
    normal (m) and whether it is the bared head's scalp. Where the hit is skin (`HeadPaint.skin_on`) the colour is
    the photo's face texture at the place itself (`view`, `PhotoRead.at`) by its share over the head model's own paint
    lifted (`HeadPaint.lifted_on`; the `fill`, `neck.SkinField`, on skin the head has no painted skin for, and by the
    jaw's share, `PhotoRead.jaw_at`, under the mouth: c's chin's underside wore TRELLIS.2's pale gloss and its scarf's
    green, a pale nub at her jaw and a torn patch on her neck under the ear, #223, 2026-12-16), all of it
    by the face's kept share (`PhotoRead.kept_at`) over the `fill` (a28's face, the person's own skin down the join);
    elsewhere (hair, the scalp) the head model's own colour, and the photo counts as
    whole. A point reading the scalp with no strand's root within ROOT_REACH of the place it reads (`HeadPaint.rootless`)
    reads as skin: asked at the body point, a's temple, registered 6 to
    12 mm under the scalp (no skin target there), read as bald skin to a hard edge inside her hair (#223 head34)."""
    scale, rotation, translation = placement
    queries = (points - translation) @ rotation / scale
    places, triangles, on, lie = projected(paint, mesh, queries, normals @ rotation, BAKE_CAGE / scale)
    hair, thin = paint.hair_on(triangles, on)
    bald = paint.scalp[triangles] & paint.rootless(places, ROOT_REACH / scale)
    colour = paint.colour_on(triangles, on)
    skin = paint.skin_on(triangles) | bald
    photo, share = view.at(places, triangles, on)
    own = fill.at(points)
    lifted = paint.lifted_on(triangles, on)
    lifted = lifted + view.jaw_at(points)[:, None] * (own - lifted)
    under = np.where((paint.painted[triangles] & ~bald)[:, None], lifted, own)
    kept = view.kept_at(points)[:, None]
    face = kept * (photo * share[:, None] + under * (1.0 - share[:, None])) + (1.0 - kept) * own
    colour = np.where(skin[:, None], face, colour)
    return np.c_[colour, hair, thin, np.where(skin, share, 1.0), lie * scale, paint.scalp[triangles] & ~bald]


def mirror_share(seen, mirror_seen, gap=MIRROR_GAP):
    """How much of a place's paint comes from its mirror image: by how much better the photo saw the image
    (`mirror_seen`) than the place (`seen`), none under the `gap`'s low end, all over its high end; a place seen as
    well as its image keeps its own (a beard truly uneven where the photo saw both cheeks stays uneven)."""
    better = np.clip(mirror_seen, 0.0, 1.0) - np.clip(seen, 0.0, 1.0)
    return smoothstep((better - gap[0]) / (gap[1] - gap[0]))


def sides_read(paint, mesh, points, normals, placement, eyes, view, fill):
    """`paint_read` at `points` blended toward its reading at their mirror images across the face's midplane
    (`midplane`, `reflected`) by `mirror_share`: a face is nearly symmetric, so a cheek the photo did not see wears
    the seen cheek's beard, colour and relief, and a place seen on both sides keeps its own."""
    middle, across = midplane(eyes)
    own = paint_read(paint, mesh, points, normals, placement, view, fill)
    mirror = paint_read(paint, mesh, reflected(points, middle, across), reflected(normals, np.zeros(3), across),
                        placement, view, fill)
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


def beard_painted(colour, beard_colour, skin, share, unseen):
    """The linear `colour` `beard_darkened` toward the `beard_colour` round it and laid `under_beard` on the even
    `skin` shade, both by the beard's `share` times the `unseen` share (`beard_unseen`): where the photo's face texture
    is worn (its beard, the lips) the paint is the photo's own."""
    share = share * unseen
    return under_beard(beard_darkened(colour, beard_colour, share), skin, share)


def beard_unseen(seen):
    """How much of the beard's paint each point may wear: where the photo's face texture is not worn (`seen`, its
    share there), never where it is: the photo's own beard (skin.npz's face takes it in, `skin.photo_beard`) is the
    skin the strands lie on, as the 11-29 head wore it (ArcFace 0.484); laid in the even shade, the hoodie man's face
    read 0.21 against the photo with his strands, 0.28 on his own beard (#223 face, 2026-12-16). By the lips alone
    (`mouth_held`, 12-15), a pale patch stood under his lower lip where the photo had left the beard out."""
    return 1.0 - np.clip(seen, 0.0, 1.0)


def mouth_held(points, mouth_rim):
    """How much each of the `points` may be laid under a beard: none within MOUTH_HELD_M of the `mouth_rim` points
    (SOMA's mouth bag's rim: the lips and their corners), all MOUTH_FADE_M past that, eased between."""
    distance = cKDTree(points[mouth_rim]).query(points)[0]
    return smoothstep(np.clip((distance - MOUTH_HELD_M) / MOUTH_FADE_M, 0.0, 1.0))


def beard_inset(points, faces, share, front, held):
    """The `points` with the skin under a beard laid smooth (BEARD_SMOOTH_ROUNDS of Taubin's smoothing,
    `head_fit.smoothed`: the lumps go, the chin and jaw stay; by the beard `share` smoothed over BEARD_ROUNDS eased to
    all of it at BEARD_FULL) and set in along its normals by BEARD_INSET_M times that share and
    how far it faces away from the face's `front` (none facing it: the chin's front stays), smoothed over
    INSET_ROUNDS; both by `held` (`mouth_held`: the lips and their corners never move)."""
    eased = smoothstep(np.clip(share / BEARD_FULL, 0.0, 1.0)) * held
    mesh = trimesh.Trimesh(points, faces, process=False)
    smooth = np.asarray(head_fit.smoothed(mesh, BEARD_SMOOTH_ROUNDS).vertices)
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


def painted_body(points, faces, places, alpha, paint, placement, eyes, zone, tone, has_beard=True,
                 size=PAINT_SIZE):
    """The body's paint and finish on its texture places (module step 6), baked from the head model's kept piece
    along each texel's normal (`sides_read`: its own reading, toward its mirror image's across the face's midplane
    between the `eyes` where the photo did not see it), as two pictures: the paint (sRGB RGBA, its alpha the points'
    `alpha` there) and the finish (RGB: the head's relief, high-passed (`masked_smooth`) and kept on its hair and
    beard, RELIEF_MOST either way of 0.5; how much is hair (or the bared scalp); how much beard). The islands' edges
    bled out PAINT_BLEED texels. The beard (`beard_of` in SOMA's beard `zone`, its share and its darker half's colour
    smoothed over BEARD_ROUNDS, never past the zone) is `beard_darkened`, laid `under_beard` on the face's bare skin tone (its median), and wears the
    relief and the beard's finish (flat, a mirrored beard read as a shadow), only where the photo's face texture is not
    worn (`beard_painted` by `beard_unseen`: the photo's beard and lips keep their own paint; smoothed over BEARD_ROUNDS
    the beard's share reached across the lips and laid them in the even shade, the hoodie man's lips nearly gone, #223
    face, 2026-12-15); a person with no beard (not `has_beard`) has none (its thin dark marks drew specks under a
    woman's chin); her hairline is drawn smooth (`hairline_even`) and her hair facing down is `under_hair`. Also each
    point's beard share (smoothed over BEARD_ROUNDS), for `beard_inset`. Where the photo has no good view the skin is
    the person's own continued from it to the body's `tone` (linear) wherever the paint is not drawn
    (`neck.SkinField`)."""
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
    view = PhotoRead(paint, mesh, placement, points, neck_join.photo_kept(alpha), under_mouth(points, eyes))
    photo, seen = np.zeros((len(points), 3)), np.zeros(len(points))
    photo[near], seen[near] = view.photo_on(points[near], point_normals[near])
    bare_seen = seen * (1.0 - zone * has_beard)  # the photo's beard is no skin tone
    fill = neck_join.SkinField(points, faces, photo, bare_seen, near, tone)
    read = sides_read(paint, mesh, points[near], point_normals[near], placement, eyes, view, fill)
    point_colour, beard, point_hair = np.zeros((len(points), 3)), np.zeros(len(points)), np.zeros(len(points))
    point_scalp = np.zeros(len(points))
    point_colour[near], point_hair[near], point_scalp[near] = read[:, :3], read[:, 3], read[:, 7]
    point_seen = np.zeros(len(points))
    point_seen[near] = read[:, 5]
    beard[near] = beard_of(read[:, 3], read[:, 4], zone[near]) * has_beard
    marked = beard.copy()
    lightness = point_colour @ np.array([0.2126, 0.7152, 0.0722])
    bearded = beard > 0.5
    dark = bearded & (lightness <= np.percentile(lightness[bearded], BEARD_DARK)) if bearded.any() else bearded
    bare = near & (marked < 0.1) & (point_hair < 0.5)
    skin = np.median(point_colour[bare], axis=0) if bare.any() else np.zeros(3)
    beard_colour = masked_smooth(point_colour, dark, faces, BEARD_ROUNDS)
    beard = masked_smooth(beard, near, faces, BEARD_ROUNDS) * eased_in(points, faces, zone, BEARD_EDGE_M)
    fill = worn_field(points, faces, point_colour,
                      view.kept * (1.0 - point_hair) * (1.0 - point_scalp) * (1.0 - zone * has_beard), near, tone)
    point_lie = np.zeros(len(points))
    point_lie[near] = read[:, 6]
    low = masked_smooth(point_lie, near, faces)
    corners, shares = corners[reached], shares[reached]
    where = np.einsum("pc,pck->pk", shares, points[corners])
    toward = np.einsum("pc,pck->pk", shares, point_normals[corners])
    toward /= np.maximum(np.linalg.norm(toward, axis=1, keepdims=True), 1e-12)
    read = sides_read(paint, mesh, where, toward, placement, eyes, view, fill)
    hair, thin = read[:, 3], np.maximum(read[:, 4], np.einsum("pc,pc->p", shares, marked[corners])) * has_beard
    if has_beard and paint.roots is not None:  # a bared head's hair is its scalp: past the beard's zone none is hair
        hair, thin = (values * np.einsum("pc,pc->p", shares, zone[corners].astype(float)) for values in (hair, thin))
    scalp = read[:, 7]
    relief = np.clip(read[:, 6] - np.einsum("pc,pc->p", shares, low[corners]), -RELIEF_MOST, RELIEF_MOST) \
        * np.maximum(hair, thin)
    rows, columns = texels[reached, 0], texels[reached, 1]
    picture, finish = np.zeros((size, size, 4)), np.zeros((size, size, 3))
    finish[..., 0] = 0.5
    filled = np.zeros((size, size), bool)
    colour = beard_painted(read[:, :3], np.einsum("pc,pck->pk", shares, beard_colour[corners]), skin,
                           np.einsum("pc,pc->p", shares, beard[corners]),
                           np.einsum("pc,pc->p", shares, beard_unseen(point_seen)[corners]))
    if not has_beard:  # a beard's underside faces down too, and his short hair has no rim hanging off the skull
        kind = np.maximum(hair, scalp)
        colour, hair, relief = hairline_drawn(colour, hair, scalp, bool(paint.scalp.any()), relief, toward[:, 1],
                                              corners, shares, point_colour, point_hair, point_scalp, near, faces)
        if paint.scalp.any():  # the hairline's smoothing drew no strand's skin as hair past the roots' edge too
            read_at = where + toward * read[:, 6:7]  # the places the texels read, not the texels (`paint_read`)
            bald = paint.rootless((read_at - translation) @ rotation / scale, ROOT_REACH / scale)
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


def own_bind(own, names):
    """The person's own skeleton (own_body.py's `world`: their bones in the picture's posture) on `names`, each bone's
    turn the rotation nearest its posed frame. SOMA-X's posed frames are not pure turns (scaled up to 1.1% at the
    fingertips, 0.03% at the hands); a glTF bind holding them is not a rigid skeleton, and Blender's importer,
    whose bones cannot scale at rest, moves every point to its own rigid bind (the hands 0.03 to 0.07 mm, so
    blender_body's hand fields found none of body.npz's hand places, #223 face45)."""
    order = [list(map(str, own["names"])).index(name) for name in names]
    bind = np.asarray(own["world"], float)[order].copy()
    left, _, right = np.linalg.svd(bind[:, :3, :3])
    left[np.linalg.det(left @ right) < 0.0, :, -1] *= -1.0
    bind[:, :3, :3] = left @ right
    return bind


def rests_laid(document, names, parents, bind):
    """`document`'s joint nodes' rest translations laid at `bind`'s bones (each joint's place in its parent's frame
    there), so its clips (rotation keys over those translations) carry the person's own bones; the root keeps its
    own. The document, changed in place."""
    joints = document["skins"][0]["joints"]
    for number, parent in enumerate(parents):
        if parent >= 0:
            offset = bind[parent, :3, :3].T @ (bind[number, :3, 3] - bind[parent, :3, 3])
            document["nodes"][joints[number]]["translation"] = offset.tolist()
    return document


def strides_scaled(document, blob, names, share):
    """Every clip's Hips translation keys scaled by `share` (the person's hips' height over the clips' own), so a
    shorter leg takes a shorter stride and the feet keep their ground; the new blob. Refused for keys stored other
    than as floats."""
    hips = document["skins"][0]["joints"][names.index("Hips")]
    data, done = bytearray(blob), set()
    for animation in document["animations"]:
        for channel in animation["channels"]:
            index = animation["samplers"][channel["sampler"]]["output"]
            if channel["target"]["node"] != hips or channel["target"]["path"] != "translation" or index in done:
                continue
            done.add(index)
            accessor = document["accessors"][index]
            if accessor["componentType"] != 5126:
                raise ValueError(f"accessor {index}: translation keys not stored as floats")
            keys = still_rig.skel_usd.accessor(document, blob, index) * share
            view = document["bufferViews"][accessor["bufferView"]]
            start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            packed = keys.astype("<f4").tobytes()
            data[start:start + len(packed)] = packed
    return bytes(data)


def model_placed(model_path, own):
    """The full-person model where the refine stood it beside the person's body (own.npz's `model_matrix`: its size,
    turn and place, fitted with the body; own_refine.py)."""
    raw = trimesh.load(model_path, force="mesh", process=False)
    matrix = np.asarray(own["model_matrix"], float)
    return trimesh.Trimesh(np.asarray(raw.vertices, float) @ matrix[:3, :3].T + matrix[:3, 3], raw.faces, process=False)


def skeleton_and_model(name, model_path, own):
    """The person's own skeleton (`own`, own_body.py's) in the dressed body's glTF, its clips carried onto those bones
    and their hips' travel scaled to them, and the model stood at the person's height in their picture: (document,
    blob, names, bind, parents, the person's low SOMA points on the bind and the clips rig's weights, the stood model,
    the person's height, the dressed body's path)."""
    measures = person.PEOPLE[name]
    library = person.LIBRARY if measures.get("dressed_in") == "props" else person.DRESSED_LIBRARY
    dressed = library / measures["dressed"]
    document, blob, names, dressed_bind, parents = still_rig.skeleton_of(dressed)
    bind = own_bind(own, names)
    rests_laid(document, names, parents, bind)
    hips = names.index("Hips")
    blob = strides_scaled(document, blob, names, bind[hips, 1, 3] / dressed_bind[hips, 1, 3])
    rig = np.load(person.CLIPS)
    low_weights = still_rig.soma_on(rig, names, bind)[1]
    low = soma_model()[3]
    body_low = trimesh.Trimesh(np.asarray(own["points"], float)[low], np.asarray(rig["faces"]), process=False)
    stood = model_placed(model_path, own)
    return document, blob, names, bind, parents, body_low, low_weights, stood, float(own["height_m"]), dressed


def clips_on_rest(document, blob, names, parents, bind, joints=POSTURE_JOINTS):
    """Every clip's keys of `joints` played as turns from the standing clip's first frame laid on the rest (`POSTURE_
    JOINTS`): each key less that frame's own turn, after the joint's turn from its parent at the `bind`, so the
    standing frame stands in the bind (the person's own posture) and every clip keeps its motion from it; the new blob
    (`document`'s accessors kept). The chain's first joint (Spine1) turns from its parent as the clip stands it (the
    Hips' world turn in the standing clip's first frame, `still_rig.clip_worlds`), so the trunk stands in the world as
    at the bind whatever the clip does with the hips: from the bind's own Hips, the refined a's pelvis 11.7 degrees
    forward of the clip's leant her trunk 11.7 degrees back as she stood, her arms behind her (#223 body43). Refused
    for keys stored other than as floats."""
    from scipy.spatial.transform import Rotation
    skin = document["skins"][0]["joints"]
    nodes = {skin[names.index(name)] for name in joints}

    def rotation_outputs(animation):
        return {channel["target"]["node"]: animation["samplers"][channel["sampler"]]["output"]
                for channel in animation["channels"]
                if channel["target"]["path"] == "rotation" and channel["target"]["node"] in nodes}
    standing = next(found for found in document["animations"] if found["name"].startswith(STANDING))
    first = {node: still_rig.skel_usd.accessor(document, blob, index)[0]
             for node, index in rotation_outputs(standing).items()}
    standing_world = still_rig.clip_worlds(document, blob, standing, names, parents)[0]
    data, done = bytearray(blob), set()
    for animation in document["animations"]:
        for node, index in rotation_outputs(animation).items():
            if index in done or node not in first:
                continue
            done.add(index)
            accessor = document["accessors"][index]
            if accessor["componentType"] != 5126:
                raise ValueError(f"accessor {index}: rotation keys not stored as floats")
            joint = skin.index(node)
            parent = parents[joint]
            above = standing_world[parent] if names[parent] not in joints else bind[parent]
            rest = Rotation.from_matrix(above[:3, :3].T @ bind[joint, :3, :3])
            keys = (rest * Rotation.from_quat(first[node]).inv()
                    * Rotation.from_quat(still_rig.skel_usd.accessor(document, blob, index))).as_quat()
            for number in range(1, len(keys)):  # each key on its forerunner's side, so no key turns the long way
                if keys[number] @ keys[number - 1] < 0:
                    keys[number] = -keys[number]
            view = document["bufferViews"][accessor["bufferView"]]
            start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            packed = keys.astype("<f4").tobytes()
            data[start:start + len(packed)] = packed
    return gaze_levelled(document, bytes(data), names, parents) if "Head" in joints else bytes(data)


def head_pitches(worlds, standing_first, names, parents):
    """Each frame's Head pitch (radians, + = the face up) from the standing clip's first frame: its world turn from
    there about the left-right axis of the way the Hips face that frame; and that axis in the Head's parent's frame,
    each frame's. `worlds` and `standing_first` as `still_rig.clip_worlds` gives them."""
    from scipy.spatial.transform import Rotation
    head, hips = names.index("Head"), names.index("Hips")
    hips_turns = worlds[:, hips, :3, :3] @ standing_first[hips, :3, :3].T
    ahead = hips_turns[:, :, 2] * np.array([1.0, 0.0, 1.0])
    across = np.cross([0.0, 1.0, 0.0], ahead / np.linalg.norm(ahead, axis=1, keepdims=True))
    turns = Rotation.from_matrix(worlds[:, head, :3, :3] @ standing_first[head, :3, :3].T).as_rotvec()
    in_parent = np.einsum("fji,fj->fi", worlds[:, parents[head], :3, :3], across)
    return -np.einsum("fi,fi->f", turns, across), in_parent


def gaze_levelled(document, blob, names, parents, walks=GAZE_LEVEL):
    """Every clip named as one of `walks` with its Head's mean pitch from the standing clip's first frame taken out of
    its Head keys, its bob about that mean kept (`head_pitches`); the new blob. One turn a clip, about the left-right
    axis as the Head's parent holds it on average, so each key keeps its own time and the neck's own bob. Refused for
    keys stored other than as floats."""
    from scipy.spatial.transform import Rotation
    node = document["skins"][0]["joints"][names.index("Head")]
    standing = next(found for found in document["animations"] if found["name"].startswith(STANDING))
    standing_first = still_rig.clip_worlds(document, blob, standing, names, parents)[0]
    data, done = bytearray(blob), set()
    for animation in document["animations"]:
        outputs = [animation["samplers"][channel["sampler"]]["output"] for channel in animation["channels"]
                   if channel["target"]["node"] == node and channel["target"]["path"] == "rotation"]
        if not animation["name"].startswith(walks) or not outputs or outputs[0] in done:
            continue
        index = outputs[0]
        done.add(index)
        accessor = document["accessors"][index]
        if accessor["componentType"] != 5126:
            raise ValueError(f"accessor {index}: rotation keys not stored as floats")
        pitches, axes = head_pitches(still_rig.clip_worlds(document, blob, animation, names, parents),
                                     standing_first, names, parents)
        axis = axes.mean(0) / np.linalg.norm(axes.mean(0))
        keys = (Rotation.from_rotvec(axis * pitches.mean())
                * Rotation.from_quat(still_rig.skel_usd.accessor(document, blob, index))).as_quat()
        view = document["bufferViews"][accessor["bufferView"]]
        start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
        packed = keys.astype("<f4").tobytes()
        data[start:start + len(packed)] = packed
    return bytes(data)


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


def own_moves(own, names):
    """Each joint's move from the person's own T-pose rest onto their bind (own_body.py's `rest_world` to `world`),
    on `names`."""
    order = [list(map(str, own["names"])).index(name) for name in names]
    return np.asarray(own["world"], float)[order] @ np.linalg.inv(np.asarray(own["rest_world"], float)[order])


def soma_fitted(names, own, body_low, low_weights, reference):
    """The person's own SOMA body (own_body.py's, refined against the model: own_refine.py) on their bind, given soft
    tissue inside the model (module step 3): (points, faces, weights, record)."""
    _, _, mid_faces, low, low_faces = soma_model()
    rest = np.asarray(own["rest_points"], float)
    weights = mid_weights(rest, low, low_faces, low_weights)
    moves = own_moves(own, names)
    laying_rms = float(np.sqrt(((blended(rest, weights, moves)[low] - body_low.vertices) ** 2).sum(1).mean()))
    tissue, offsets = soft_tissue(np.asarray(own["points"], float), mid_faces, weights, names, reference)
    record = {"soma_laying_rms_m": round(laying_rms, 4), "tissue_most_m": round(float(offsets.max()), 4),
              "tissue_mean_m": round(float(offsets[offsets > 0].mean()), 4) if (offsets > 0).any() else 0.0,
              "outside_after_m": round(float(outside(reference, tissue)[0].max()), 4)}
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


def menton_lift(head, head_out, placement, soma_menton):
    """How far the head model, laid on the full model's head (`placement`), must rise for its menton (`menton_point`
    about its eyeballs' middle) to stand at SOMA's own (`soma_menton`, soma.json's): the head on SOMA's own neck.
    Laid by the full model's head, whose neck sinks into its collar, the stairwell woman's chin stood 3.3 cm under
    SOMA's own and her neck was 5.1 cm from chin to sternal notch, 0.48 of her eyes to chin, where her photo's chin to
    the tee's neckline is 0.63 (#223 head8, 2026-12-04)."""
    laid, balls = head_parts(head, head_out, placement)
    head_chin = menton_point(np.asarray(laid.vertices), (balls[0][0] + balls[1][0]) / 2.0, face_frame(placement[1]))
    return float(soma_menton[1] - head_chin[1])


def neck_lift(head, head_out, placement, tissue, eye_bag):
    """A check: how far the head model, laid (`placement`), stands under SOMA's chin as laid (`menton` of each, about
    its own eyes: the head's eyeballs, SOMA's `eye_bag` points of `tissue`); near none once SOMA's menton is
    registered onto the head's."""
    laid, balls = head_parts(head, head_out, placement)
    frame = face_frame(placement[1])
    head_chin = menton(np.asarray(laid.vertices), (balls[0][0] + balls[1][0]) / 2.0, frame)
    soma_chin = menton(tissue, tissue[eye_bag].mean(0), frame)
    return soma_chin - head_chin


def head_parts(head, head_out, placement):
    """The head model (`head`, head.glb's) and its eyes (the head step's eyes/eyes.npz: the face module's eyeballs set
    behind its painted pupils) laid on the body (`placement`): (the head's mesh as laid, each eyeball's (middle,
    radius, front))."""
    scale, rotation, translation = placement
    laid = trimesh.Trimesh(head_swap.moved(np.asarray(head.vertices, float), scale, rotation, translation), head.faces,
                           process=False)
    eyes = np.load(head_out / "eyes/eyes.npz")
    balls = eyeballs(eyes["eyes.points"], placement)
    return laid, balls


def eye_mesh(head_out, placement):
    """The head step's eyeballs and corneas (eyes/eyes.npz) as one mesh, laid on the body (`placement`)."""
    eyes = np.load(head_out / "eyes/eyes.npz")
    return trimesh.Trimesh(head_swap.moved(np.r_[eyes["eyes.points"], eyes["cornea.points"]], *placement),
                           np.r_[eyes["eyes.triangles"], eyes["cornea.triangles"] + len(eyes["eyes.points"])],
                           process=False)


def lid_openings(head_mesh, eyes_mesh, centres, frame, half=OPENING_HALF, cells=OPENING_CELLS):
    """Each eye's lid opening as the head model shows it from the front: rays along the face's back from a grid
    `half` either side of each eyeball's middle (`centres`) whose first hit is the eye (ball or cornea, `eyes_mesh`)
    and not the head; the opening's largest piece and the ring of cells round it that meet the head (the lid's
    margin). Per eye, the margin's points on the head."""
    across, up, front = frame
    steps = np.linspace(-half, half, cells)
    grid_across, grid_up = np.meshgrid(steps, steps, indexing="ij")
    openings = []
    for centre in centres:
        origins = centre + front * 0.1 + grid_across.ravel()[:, None] * across + grid_up.ravel()[:, None] * up
        directions = np.tile(-front, (len(origins), 1))
        head_reach, head_hit = np.full(len(origins), np.inf), np.zeros((len(origins), 3))
        locations, rays, _ = head_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        head_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        head_hit[rays] = locations
        eye_reach = np.full(len(origins), np.inf)
        locations, rays, _ = eyes_mesh.ray.intersects_location(origins, directions, multiple_hits=False)
        eye_reach[rays] = np.linalg.norm(locations - origins[rays], axis=1)
        opening = (eye_reach < head_reach).reshape(cells, cells)
        pieces, count = ndimage.label(opening)
        if not count:
            raise SystemExit(f"no lid opening shows the eye at {np.round(centre, 3)}")
        largest = 1 + int(np.argmax(ndimage.sum(opening, pieces, range(1, count + 1))))
        opening = pieces == largest
        ring = (ndimage.binary_dilation(opening) & ~opening).ravel() & np.isfinite(head_reach)
        openings.append(head_hit[ring])
    return openings


def nose_tip(points, eyes_middle, frame):
    """The most forward point within NOSE_ACROSS of the middle between the eyes and NOSE_UNDER_EYES under them."""
    across, up, front = frame
    relative = points - eyes_middle
    rise = relative @ up
    near = (np.abs(relative @ across) < NOSE_ACROSS) & (rise < -NOSE_UNDER_EYES[0]) & (rise > -NOSE_UNDER_EYES[1])
    if not near.any():
        raise SystemExit("no nose under the eyes")
    return points[near][np.argmax(relative[near] @ front)]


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


def lip_seam(mesh, nose, near, half_width, frame):
    """The head model's lip seam: down the column through its `nose` tip, the crease nearest `near` (the nostrils' and
    the chin's creases lie a centimetre and more either side of it) within SEAM_UNDER_NOSE_M; then followed out either
    side to `half_width` across, each column's deepest place within SEAM_FOLLOW_M of the one before (level with it
    where none lies inside that). Its points, sorted across."""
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
    return np.asarray(seams)[np.argsort(columns)]


def lips_spanned(seam, nose, paint, placement, frame):
    """The `seam` (sorted across) from corner to corner of the lips' line the photo shows (`HeadPaint.photo_at` at
    its points' places on the head model, `placement`): the run of columns darker than halfway from the darkest
    within LIP_MIDDLE_M of the `nose`'s column to the seam's 90th percentile (the cheeks it was followed onto) that
    holds that darkest column. The whole seam where the photo shows no line."""
    scale, rotation, translation = placement
    colour, _ = paint.photo_at((seam - translation) @ rotation / scale)
    light = colour @ np.array([0.2126, 0.7152, 0.0722])
    columns = (seam - nose) @ frame[0]
    middle = np.flatnonzero(np.abs(columns) <= LIP_MIDDLE_M)
    if not len(middle):
        return seam
    darkest = middle[np.argmin(light[middle])]
    dark = light < (light[darkest] + np.percentile(light, 90)) / 2.0
    runs, _ = ndimage.label(dark)
    held = np.flatnonzero(runs == runs[darkest]) if dark[darkest] else np.arange(len(seam))
    return seam[held.min():held.max() + 1]


def head_marks(laid_head, eyes_mesh, balls, frame, soma_points, record, paint, placement):
    """The head model's own landmarks, laid on the body, that SOMA's head is registered on (`head_fit.face_marks`):
    {margins (each eye's lid margin, `lid_openings`), seam (the lips' meeting line, `lip_seam`), nose (`nose_tip`),
    menton (`menton_point`)}. The seam is looked for where SOMA's own mouth lies under its nose for its eyes' height
    over its nose (`soma_points`, its `record`'s marks), as wide as SOMA's mouth rim plus SEAM_PAST_M, and kept from
    corner to corner of the lips' line the photo shows (`lips_spanned`, the head's `paint` laid by `placement`)."""
    across, up, _ = frame
    points = np.asarray(laid_head.vertices)
    eyes_middle = (balls[0][0] + balls[1][0]) / 2.0
    nose = nose_tip(points, eyes_middle, frame)
    soma_eyes = np.mean([soma_points[loop].mean(0) for loop in record["eye_rims"]], axis=0)
    soma_nose, soma_mouth = soma_points[record["landmarks"]["nose_tip"]], soma_points[record["mouth_rim"]]
    share = ((soma_mouth.mean(0) - soma_nose) @ up) / ((soma_nose - soma_eyes) @ up)
    near = nose + up * share * ((nose - eyes_middle) @ up)
    scale = ((nose - eyes_middle) @ up) / ((soma_nose - soma_eyes) @ up)
    half_width = float(np.abs((soma_mouth - soma_mouth.mean(0)) @ across).max()) * scale + SEAM_PAST_M
    return {"margins": lid_openings(laid_head, eyes_mesh, [ball[0] for ball in balls], frame),
            "seam": lips_spanned(lip_seam(laid_head, nose, near, half_width, frame), nose, paint, placement, frame),
            "nose": nose,
            "menton": menton_point(points, eyes_middle, frame)}


def made(name, model_path, labels_path, head_out, photo, marks, own_path, out):
    """The body as one skin into `out` (module docstring); the record."""
    out.mkdir(parents=True, exist_ok=True)
    own = np.load(own_path)
    document, blob, names, bind, parents, body_low, low_weights, stood, height, dressed = \
        skeleton_and_model(name, model_path, own)
    labels = np.load(labels_path)
    reference = Reference(stood, labels["face_label"].astype(int), labels["label_names"])
    head = trimesh.load(head_out / "head.glb", process=False).geometry["head"]
    blob = clips_on_rest(document, blob, names, parents, bind)
    (scale, rotation, translation, rms), chin, _ = head_laid(np.asarray(head.vertices, float), reference, height)
    tissue, mid_faces, weights, fit_record = soma_fitted(names, own, body_low, low_weights, reference)
    weights = girdle_held(tissue, weights, bind, names)
    template_points, joint_places, hand_weights = hands.template(SOMA_RIG)
    tissue, hand_joints, hand_moves = hands.relaxed(tissue, template_points, joint_places, hand_weights)

    model = np.load(SOMA)
    bags = np.zeros((len(tissue), 2), bool)
    bags[model["segment_eye_bags"], 0] = True
    bags[model["segment_mouth_bag"], 1] = True
    soma = head_fit.soma_record()
    lifted = menton_lift(head, head_out, (scale, rotation, translation), tissue[soma["landmarks"]["menton"]])
    translation, chin = translation + np.array([0.0, lifted, 0.0]), chin + lifted
    placement = (scale, rotation, translation)
    frame = face_frame(rotation)
    laid_head, balls = head_parts(head, head_out, placement)
    kept = head_piece(laid_head.vertices, laid_head.faces, paint_of(head), reference)
    laid_head = trimesh.Trimesh(laid_head.vertices, laid_head.faces[kept], process=False)
    folder = groom_of(head_out)
    bare = None if folder is None else bared_head(head_out / "head.glb", head.vertices, head.faces, folder)
    paint = HeadPaint(head, head_out, kept, bare)
    skin_points = laid_head.vertices if bare is None else head_swap.moved(bare["points"], *placement)
    skin = paint.painted if bare is None else ~bare["hair"][kept]
    target = head_fit.head_target(np.asarray(skin_points), np.asarray(laid_head.faces), skin, balls, frame)
    own_skin = head_fit.head_target(np.asarray(skin_points), np.asarray(laid_head.faces), skin, balls, frame, 0)
    masks = head_fit.masks_of(soma, bags)
    mean = np.asarray(own["rest_points"], float)
    clean, reference = head_fit.unsheared(tissue, mean, mid_faces, masks, soma)
    face = head_marks(laid_head, eye_mesh(head_out, placement), balls, frame, clean, soma, paint, placement)
    face["menton"] = head_fit.menton_smoothed(target, face["menton"])
    laid, ids, pins, pulls = head_fit.mid_laid(clean, mid_faces, masks, soma, target, face, balls, frame, reference)
    points, faces, places, point_weights, masks, refining = soma_head(laid, mid_faces, corner_places(model), weights,
                                                                      masks)
    rest = refining @ clean
    points = head_fit.fine_laid(rest, points, faces, masks, target, own_skin, ids, pins, pulls, balls, frame,
                                refining @ reference)
    rims = sum(len(loop) for loop in soma["eye_rims"]) + len(soma["mouth_rim"])
    eyes = (balls[0][0], balls[1][0])
    pull_record = {**head_fit.measures(rest, points, faces, masks, target, own_skin, ids, pins, rims,
                                       refining @ mean),
                   "neck_ratio": round(head_fit.neck_ratio(points, soma, (eyes[0] + eyes[1]) / 2.0), 3),
                   "neck_lift_check_m": round(neck_lift(head, head_out, placement, points, masks["eye"]), 4),
                   "join_turns_deg_p50_p90": neck_join.join_turns(points, faces, masks),
                   "join_turns_rest_deg_p50_p90": neck_join.join_turns(rest, faces, masks)}
    head_fit.nose_menton_checked(pull_record)
    head_share = neck_join.share(points, faces, masks)
    bearded = "beard" in {str(label) for label in labels["label_names"]}
    alpha = head_kept(points, faces, head_share, paint, placement, bare_jaw(points, eyes, frame[2], bearded))
    tone = photo_neck(photo, marks)
    mouth_rim = np.concatenate([loop for loop in bag_margins(faces, masks["mouth"]) if len(loop) > 8])
    held = mouth_held(points, mouth_rim)
    picture, finish, beard_share = painted_body(points, faces, places, alpha, paint, placement, eyes, masks["beard"],
                                                linear_of(tone), bearded)
    points = beard_inset(points, faces, beard_share, frame[2], held)
    padded = {joint: np.r_[share, np.zeros(len(points) - len(share))] for joint, share in hand_weights.items()}
    hand_points, hand_first, hand_second = hands.fields(points, padded, hand_joints, hand_moves)
    places = placed_on_tile(places)
    Image.fromarray(picture, "RGBA").save(out / "paint.png")
    Image.fromarray(finish, "RGB").save(out / "finish.png")

    mapping, split_faces, split_places = split_by_places(faces, places)
    laid = {"points": points, "faces": faces, "weights": point_weights, "normals": vertex_normals(points, faces),
            "mapping": mapping, "places": split_places, "split_faces": split_faces,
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
    record = {"person": name, "model": str(model_path), "own": str(own_path), "dressed": str(dressed),
              "height_m": round(height, 4), "model_height_m": round(float(own["model_height_m"]), 4),
              "refine": json.loads(str(own["refine"]))["rounds"][-1], **fit_record,
              "head": {"scale": round(float(scale), 4), "rms_m": round(float(rms), 4), "chin_m": round(chin, 4),
                       "menton_lift_m": round(float(lifted), 4),
                       "piece_faces": int(kept.sum()), "target_faces": int(len(target.faces)),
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
    parser.add_argument("own", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    options = parser.parse_args()
    record = made(options.name, options.model, options.labels, options.head, options.photo, options.marks,
                  options.own, options.out)
    print(f"body: height {record['height_m']} m, head rms "
          f"{record['head']['rms_m']} m, pull {record['head']}, skin {record['skin']}; {options.out / 'body.json'}",
          flush=True)


if __name__ == "__main__":
    main()
