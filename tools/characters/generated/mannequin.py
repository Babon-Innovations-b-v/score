"""Garment pictures on the person's own mannequin (#223 garment foundation, step 6; the route module the job's picture
scripts became): every garment of a generated person is drawn by Nano Banana Pro worn on a grey ghost mannequin made
from that person's own body with both arms 45 degrees out from the trunk, then made into its own TRELLIS.2 model.

Pictured in the person's own A-pose (the job scripts' "holds the exact shape it has on her in her A-pose, the sleeves
at the same angle as her arms", with her masked A-pose crop as image 1), every sleeve came out lying on the side panel
14 to 20 cm below the armpit; TRELLIS.2 built that webbing, the fit cut it (the holes) and the walk crushed what was
left (the lumps). So:

1. `posed_joints` / `mannequin_skin`: the body's bind with each arm turned at its shoulder (worn.arm_posed) to POSE_DEG
   from straight down, its head left off; `framed`: a box round the part of it the garment covers (KINDS), widened to
   the nearest picture ratio Nano Banana Pro draws; `drawn`: the mannequin rendered orthographic, front and back,
   flat grey on the light grey ground, with its silhouette and its joints in pixels (`frame.json`).
2. `wording` / `request`: the mannequin is image 1, shown flat KEY magenta (`keyed_mannequin`), and the picture
   dresses it and keeps it, its pose and the framing; the garment cut out of the person's photo (`cropped`) is image
   2, for colour, cloth and detail only; the sleeves follow the mannequin's arms, each its own tube; the front is
   closed with no lining showing; trousers have no shoes. A back view also takes the chosen front picture. The
   magenta's mask is kept (`key_mask`) and taken off the cut-out (`key_removed`): asked to leave the mannequin out (a ghost
   picture), Nano Banana Pro drew a stock product shot whatever image 1 held, sleeves hanging by the side, a scarf a
   flat strip (#223 mannequin2).
3. The cut-out is laid on the mannequin by the dressed figure, its keyed parts on the mannequin and the mannequin
   covered (`registered`, `figure_misfit`). Free gates on the front cut-out, in the mannequin's frame
   (`picture_gates`): the gap between sleeve and side opens
   no more than GAP_OPEN_M below the mannequin's armpit and is at least GAP_WIDE_M wide GAP_LOW_M below the armpit;
   the sleeve stands within ANGLE_DEG of POSE_DEG; the hem and the sleeve's end lie within FIT_M of the old on-person
   model's, measured from the same body's joints (`old_measures`: the placed model in the bind), a top's hem the
   photo's own given the person's cut-out (`photo_hem_m`, `person_in_photo`), unless the photo hides
   that part under a garment worn over it (`unseen_parts`: then its old model only guessed it and it is reported
   unseen, not gated); the lit pixels' median colour is within COLOUR_DE of the photo garment's lit pixels'. The
   picture is then looked at full size beside the photo (lining, closed front) before TRELLIS.2 is paid. A picture that fails is drawn again once; a second failure is a gap on #223.
4. `model_gates`: the TRELLIS.2 model laid in the picture's frame by its front outline (`laid_model`), then measured as
   the pictures were: its sleeve split off the side no more than MODEL_FUSED_M below the armpit, under WEB_CM2 of it in
   the mannequin's arm-trunk gap (past a sleeve's own loft, WEB_CLEAR_M), its sleeve within ANGLE_DEG of POSE_DEG.

Every measure is one routine on a silhouette (`measures`), so the old models in the bind and the new pictures and
models on the mannequin are read the same way.

    python -m tools.characters.generated.mannequin draw <body.npz> <item> <out folder>
    python -m tools.characters.generated.mannequin ask <frame folder> <item> <front|back> <photo masked png> <out png>
        [--front <front png>] [--take <n>]
    python -m tools.characters.generated.mannequin cut <picture png>=<cut-out png> ...
    python -m tools.characters.generated.mannequin gate <frame folder> <item> <cut-out png> <photo masked png>
        <body.npz> <placed glb> <matrix npz> [--out <json>] [--key <ask's _key.png>]
        [--over <masked photo png of a garment worn over it> ...] [--person <person cut-out png> <photo png>]
    python -m tools.characters.generated.mannequin model <frame folder> <item> <cut-out png> <model glb>
        <body.npz> <placed glb> <matrix npz> [--out <json>] [--key <ask's _key.png>]
    python -m tools.characters.generated.mannequin place <frame folder> <item> <cut-out png> <model glb>
        <body.npz> <out matrix npz>: the matrix `worn fit` carries the model into the body's bind with
"""
import argparse
import base64
import io
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

from tools.characters.generated import worn

POSE_DEG = 45.0          # each arm this far out from straight down (CLO3D's arrangement pose; 90 folds the cap)
SIDES = ("Left", "Right")
HEAD_SHARE = 0.5         # a skin point weighted this much to the head is left off the mannequin
GROUND = (226, 226, 226)  # the picture's light grey ground
SHADE = (96.0, 196.0)    # the mannequin's grey facing away and facing the camera
LONG_PX = 2048           # the mannequin picture's longer side
MARGIN_M = 0.06          # round the covered part of the body
TOP_UNDER_HIPS_M = 0.45  # a top's picture reaches this far under the hip joint (the man's shirt-tail hem: 0.27)
LEGS_HALF_M = 0.25       # a lower garment's picture spans this either side of the hips' middle
RATIOS = {"1:1": 1.0, "3:4": 0.75, "4:3": 4 / 3, "2:3": 2 / 3, "3:2": 1.5, "4:5": 0.8, "5:4": 1.25}
KINDS = {"jacket": "top", "hoodie": "top", "puffer": "top", "tee": "top", "rollneck": "top", "scarf": "top",
         "coat": "long", "trousers": "lower", "jeans": "lower"}
SLEEVED = ("jacket", "hoodie", "puffer", "tee", "rollneck", "coat")
SHORT_SLEEVED = ("tee",)  # its sleeve ends where the photo's does; every other sleeve the fit ends at the wrist
GAP_OPEN_M = 0.03        # the sleeve parts from the side no more than this below the armpit
GAP_LOW_M = 0.06         # and this far below the armpit
GAP_WIDE_M = 0.03        # the gap is at least this wide
ANGLE_DEG = 5.0          # the sleeve within this of POSE_DEG
FIT_M = 0.03             # the hem and the sleeve's end within this of the old on-person model's
COLOUR_DE = 6.0          # the garment's median CIELAB a*b* within this of the photo's
LIT_SHARE = 0.5          # the colour is read on this brightest share of each one's pixels (shade drains a dark
                         # garment's chroma: the navy roll-neck's darkest quarter at L 2 read a*b* 1, -2, its lit 6, -13)
OVER_REACH = 0.01        # a photo garment's edge within this share of the photo's longer side of one worn over it ...
UNSEEN_SHARE = 0.5       # ... along more than this share of a part's edge hides that part (its measure is not gated)
PERSON_HELD = 250        # a person cut-out's pixel this opaque is laid on its photo (`person_in_photo`)
HEM_BAND = 0.1           # the hem's edge: each column's lowest cloth within this share of the garment's height of the
                         # lowest
MODEL_FUSED_M = 0.03     # the model's sleeve split off the side within this below the armpit
WEB_CM2 = 50.0           # the model's cloth in the arm-trunk gap, past WEB_CLEAR_M off the mannequin
WEB_CLEAR_M = 0.04       # a sleeve's or side's own loft over the gap is no webbing
SIDE_BAND_M = (0.08, 0.16)  # a garment's side is read this far under the grown armpit, clear of the underarm seam
TRUNK_BAND_M = 0.12      # a top's hem is read within this of the middle (its cuffs hang beside it)
HIPS_OVER_M = 0.10       # a model's trunk depth is read from this far over the hip joint (`depth_shift`)
SHOULDER_UNDER_M = 0.05  # ... to this far under the shoulder joints
FLOOR_HEM_M = 0.02       # an old trouser model reaching this near the floor wore its shoes: no hem to keep
SHOELESS_HEM_M = 0.06    # then the new legs end within this of the floor
SLEEVE_FROM_M = 0.10     # a sleeve is read from this far off the shoulder joint
SLEEVE_STEP_M = 0.005
RUN_LEAST_M = 0.015      # a run along the arc shorter than this is a speck (a collar's tip)
TUBE_M = 0.08            # a sleeve's cloth lies within this of the line down its middle
SLEEVE_GAP_M = 0.02      # past this with no cloth on the line the sleeve has ended
SLEEVE_JUMP_DEG = 15.0   # the sleeve's middle moving more than this between steps has left the sleeve
ARC_DEG = np.arange(3.0, 100.0, 0.5)  # the angles from straight down a sleeve is looked for at
GREY = np.array([190, 190, 190])  # the masked photo's ground (masks/photo_masked.png)
BIND_M_PX = 0.004        # the bind's silhouettes are drawn at this
SPLIT_HOLD_M = 0.006     # a split under the arm holds this far down to count
REGISTER_PX = 400        # a picture is laid on its mannequin at this longer side
EASE_M = {"puffer": 0.06, "coat": 0.04, "jeans": 0.05, "scarf": 0.05, "other": 0.025}  # a garment's ease and loft
LOWER_SHARE = 0.35       # trousers are laid by this upper share of their height (the hips and thighs)
LAID_LEAST = 0.8         # a picture lying on its mannequin overlaps it (grown by its ease) at least this much
KEY = (232, 0, 232)      # the mannequin's flat magenta in the request: no garment here comes near its hue
KEY_HUE_DEG = (270.0, 345.0)  # a picture's pixel in this hue band (the inside of a hem in shade reads 325 to 333) ...
KEY_SATURATION = 0.35    # ... at least this saturated ...
KEY_VALUE = 0.06         # ... and this bright is the mannequin's (that shade 0.11 to 0.15)
KEY_LEAST_SHARE = 0.0005  # a magenta patch smaller than this share of the picture is a reflection on the garment
KEY_FRINGE_PX = 3        # the mannequin's edge taken off this far into the garment (its magenta fringe)
KEY_HALO_PX = 12         # and the matte's soft edge round it this far out

WORN = ("Edit image 1: it shows a plain flat magenta mannequin (a headless dress form with arms and legs) on a light "
        "grey studio background; dress THIS mannequin in the garment, worn on it as a person wears it, its shoulder "
        "seams on the mannequin's shoulders, {limbs} Keep everything else of image 1 exactly as it is: the "
        "mannequin's pose, its place, its size and the picture's framing are unchanged, and every part of the "
        "mannequin the garment does not cover (the neck, the hands, the legs) stays visible in the same flat magenta. "
        "NO person, NO head, NO hair and NO other garment anywhere. Image 2 is the same garment cut out of a photo of "
        "the person wearing it: copy only its true colour, cloth, pattern and details from it, never its pose, its "
        "folds or its framing. The magenta never tints the garment: the light is neutral white. ")
SLEEVES = ("each sleeve following the mannequin's arm 45 degrees out from the body, a separate round tube with a "
           "clear wedge of the background between it and the side of the garment all the way from the underarm seam "
           "down to the cuff, the underarm seam set high and close, right in the mannequin's armpit, so the "
           "background shows from the armpit down, each cuff ending round the mannequin's wrist where its hand begins, "
           "the hand left wholly bare,")
LEGS = ("the two legs following the mannequin's legs, full and round as if worn, with a clear gap of the background "
        "between them from just under the crotch down to the hems, the hems open and level, NO feet and NO shoes,")
CLOSED = ("The front is closed all the way ({how}): no lining and no inside of the garment shows anywhere. ")
ITEMS = {
    "jacket": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the olive-brown and black plaid "
               "flannel overshirt jacket in image 2. Keep it identical: the same olive-brown base colour, the same "
               "black and dark-brown check, its stripe widths, spacing and alignment, the same brushed flannel weave, "
               "the two buttoned flap chest pockets, the pointed shirt collar, the button placket, the curved "
               "shirt-tail hem, the buttoned cuffs, the same length and the same loose fit; nothing added, nothing "
               "removed, no logo, no label. ", SLEEVES, "buttoned"),
    "hoodie": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the light heather-grey pullover hooded "
               "sweatshirt (hoodie) in image 2. Keep it identical: the same light grey melange cotton fleece knit "
               "with its fine heather speckle, the two flat white drawstrings with metal tips, the lined two-layer "
               "hood lying down on the back round the neck, the front kangaroo pocket, the ribbed knit cuffs and "
               "waistband, the set-in sleeves, the same length and the same regular fit; nothing added, no logo, no "
               "print, no label. ", SLEEVES, None),
    "trousers_man": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the black cotton twill cargo "
                     "trousers in image 2. Keep them identical: the same deep black cotton twill, the slim-straight "
                     "leg tapering a little to the hem, the waistband with belt loops and a button and zip fly, the "
                     "slanted front hand pockets, the large bellowed cargo pocket with its flap on the side of each "
                     "thigh, the back pockets, the seams and topstitching, the same length and fit; nothing added, no "
                     "logo, no label, no text. ", LEGS, None),
    "puffer": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the sage-green glossy puffer jacket in "
               "image 2. Keep it identical: the same soft sage green, the same high-shine wet-look nylon shell with "
               "its bright reflections, the horizontal quilted baffles puffed with down and the stitched channels "
               "between them on the body and the sleeves, the high stand-up funnel collar, the full-length front "
               "zip, the sleeves with their cuffs ending at the wrist, the cropped length ending at the waist, the same loose boxy "
               "fit; nothing added, nothing removed, no logo, no label. ", SLEEVES, "zipped up"),
    "tee": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the plain white cotton crew-neck t-shirt "
            "in image 2. Keep it identical: plain bright white cotton jersey, a round ribbed crew neck, short set-in "
            "sleeves covering only the top third of the upper arm, a regular length with its straight hem at the top of the hips, well above the crotch, a close but easy fit; nothing "
            "added, no print, no logo, no label. ",
            "each short sleeve standing out along the mannequin's upper arm 45 degrees out from the body, NOT "
            "hanging down beside the body, a separate tube with the background showing under it, the left and the "
            "right sleeve at exactly the same 45 degrees, mirror images of each other, each sleeve's middle line "
            "lying straight along its upper arm's middle line, neither drooping lower than its arm,", None),
    "jeans": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the light-blue wide-leg jeans in image "
              "2. Keep them identical: the same light-to-mid blue washed denim with its fading and whiskers, the high "
              "waist with belt loops, a button and zip fly, the five pockets, the wide straight legs falling full "
              "length, the same loose fit and length; nothing added, no logo, no label, no text. ", LEGS, None),
    "coat": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the long camel wool coat in image 2. "
             "Keep it identical: the same warm camel colour, the dense brushed wool melton cloth, the notched lapels "
             "and collar, single-breasted, the side pockets, the long set-in sleeves, the length ending just "
             "below the knee, the straight relaxed fit; nothing added, nothing removed, no logo, no label. ", SLEEVES,
             "buttoned, the two fronts overlapping, the lapels lying flat"),
    "scarf": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the cream chunky cable-knit wool scarf "
              "in image 2. Keep it identical: the same warm cream colour, the thick wool yarn with its raised cables "
              "running along its length and the knit between them, its width, its two ends hanging side by side "
              "straight down the front from a loop round the neck, the ends' straight edges; a SHORT scarf: each "
              "end stops at the top of the hips, a palm's length (14 cm) ABOVE the crotch, never "
              "reaching the crotch or the thighs; nothing added, no fringe, no label. ",
              "the scarf wrapped once round the mannequin's neck, the loop standing round the neck and lying on the "
              "shoulders, its two ends hanging down the front of the chest and stopping at the top of the hips, a "
              "palm's length above the crotch, full and round as worn, never laid out flat,",
              None),
    "rollneck": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the navy roll-neck sweater in image "
                 "2. Keep it identical: the same very deep navy, almost black, the fine wool knit, the folded-over roll neck standing "
                 "round the neck, the fitted sleeves with ribbed cuffs ending at the wrist, a LONG length: its ribbed hem band ends "
                 "low on the hips, just 5 cm above the crotch, well below the hip bones, a close fit; "
                 "nothing added, no logo, no label. ", SLEEVES, None),
    "trousers": ("A real studio photograph of the magenta mannequin in image 1 wearing ONE garment: EXACTLY the dark navy trousers in image 2. "
                 "Keep them identical: the same very dark navy, the smooth woven twill, the waistband, the front "
                 "pockets, slim straight legs to the ankle, the same fit; nothing added, no logo, no label. ", LEGS,
                 None)}
VIEWS = {"front": "Seen straight from the front, exactly as image 1. ",
         "back": ("Seen straight from BEHIND, exactly as image 1 (the mannequin from behind) and opposite the front "
                  "view of image 3 (the same garment): the whole back of it, nothing lying over it. ")}
FRAME = ("The picture keeps image 1's framing and its plain, even, light grey seamless studio background: no floor "
         "line, no hard shadow, no objects, no text. Soft, even, diffuse studio light; true photographic detail: real "
         "fabric weave, seams, stitching and folds. A photograph, not an illustration or a render.")


def kind_of(item):
    """The part of the body a garment covers: "top", "long" (to the knee) or "lower"."""
    return KINDS["trousers" if item == "trousers_man" else item]


def upper_arm_deg(joints, names, side):
    """The upper arm on `side` (shoulder to elbow joint) from straight down, in the front plane (degrees)."""
    shoulder, elbow = (joints[names.index(bone)][:3, 3] for bone in worn.ARM_BONES[side][:2])
    along = elbow - shoulder
    return float(np.degrees(np.arctan2(abs(along[0]), -along[1])))


def posed_joints(joints, names, degrees=POSE_DEG):
    """The bind's joint matrices with each upper arm turned out to `degrees` from straight down."""
    posed = joints
    for side in SIDES:
        posed = worn.arm_posed(posed, names, side, degrees - upper_arm_deg(joints, names, side), 0.0)
    return posed


def mannequin_skin(body, degrees=POSE_DEG):
    """The body at the mannequin pose: (points, faces without the head's, posed joints)."""
    names = [str(name) for name in body["names"]]
    joints, weights = body["joints"], body["weights"]
    posed = posed_joints(joints, names, degrees)
    points = worn.skinned(body["bind"], weights, joints, posed)
    head = weights[:, [names.index(bone) for bone in ("Head", "HeadEnd")]].sum(axis=1) >= HEAD_SHARE
    faces = body["faces"][~head[body["faces"]].any(axis=1)]
    return points, faces, posed


def ratio_for(width, height):
    """The picture ratio Nano Banana Pro draws nearest the box's (its name and width over height)."""
    name = min(RATIOS, key=lambda key: abs(np.log(width / height) - np.log(RATIOS[key])))
    return name, RATIOS[name]


def framed(points, faces, posed, names, kind):
    """The box (left, right, bottom, top in metres) round the part of the mannequin a garment of `kind` covers,
    widened to a ratio Nano Banana Pro draws, and that ratio's name."""
    height = {bone: float(posed[names.index(bone)][1, 3]) for bone in ("Head", "Hips", "LeftShin", "LeftHand")}
    floor = float(points[:, 1].min())
    top = {"lower": height["Hips"] + 0.18}.get(kind, height["Head"] + 0.06)
    bottom = {"top": min(height["Hips"] - TOP_UNDER_HIPS_M, height["LeftHand"] - 0.12),
              "long": height["LeftShin"] - 0.30, "lower": floor - 0.03}[kind]
    used = points[np.unique(faces)]
    inside = used[(used[:, 1] > bottom) & (used[:, 1] < top)]
    if kind == "lower":  # the hands beside the hips are no part of the trousers' picture
        middle = float(posed[names.index("Hips")][0, 3])
        inside = inside[np.abs(inside[:, 0] - middle) < LEGS_HALF_M]
    left, right = float(inside[:, 0].min()) - MARGIN_M, float(inside[:, 0].max()) + MARGIN_M
    name, ratio = ratio_for(right - left, top - bottom)
    if (right - left) / (top - bottom) < ratio:
        grow = ((top - bottom) * ratio - (right - left)) / 2.0
        left, right = left - grow, right + grow
    else:
        grow = ((right - left) / ratio - (top - bottom)) / 2.0
        bottom, top = bottom - grow, top + grow
    return (left, right, bottom, top), name


def size_of(box):
    """The mannequin picture's (width, height) in pixels for `box`."""
    width, height = box[1] - box[0], box[3] - box[2]
    scale = LONG_PX / max(width, height)
    return int(round(width * scale)), int(round(height * scale))


def to_pixels(points, box, size, view):
    """Points (n x 3) as (column, row) in the picture of `box` at `size`, seen from the front or from behind."""
    across = points[:, 0] if view == "front" else -points[:, 0]
    left, right = (box[0], box[1]) if view == "front" else (-box[1], -box[0])
    columns = (across - left) / (right - left) * size[0]
    rows = (box[3] - points[:, 1]) / (box[3] - box[2]) * size[1]
    return np.stack([columns, rows], axis=1)


def drawn(points, faces, box, size, view):
    """The mannequin seen orthographically from the front or behind: (its grey picture, its silhouette as bool)."""
    towards = 1.0 if view == "front" else -1.0
    corners = points[faces]
    normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    facing = towards * normals[:, 2] / np.maximum(np.linalg.norm(normals, axis=1), 1e-12)
    pixels = to_pixels(points, box, size, view)
    picture, outline = Image.new("RGB", size, GROUND), Image.new("L", size, 0)
    paint, mark = ImageDraw.Draw(picture), ImageDraw.Draw(outline)
    for face in np.argsort(towards * corners[:, :, 2].mean(axis=1)):  # far first
        grey = int(SHADE[0] + (SHADE[1] - SHADE[0]) * max(float(facing[face]), 0.0))
        polygon = [tuple(pixel) for pixel in pixels[faces[face]]]
        paint.polygon(polygon, fill=(grey, grey, grey))
        mark.polygon(polygon, fill=255)
    return picture, np.asarray(outline) > 0


def keyed_mannequin(picture, outline):
    """The grey mannequin picture with the mannequin flat KEY magenta, its shading kept (its grey over SHADE's
    brightest scales the key): Nano Banana Pro asked to draw a garment on a grey mannequin and then leave the mannequin
    out drew a stock product shot instead, the sleeves hanging down by the side whatever the mannequin's arms (#223
    mannequin2: the puffer, tee and roll-neck), so it is asked to dress this mannequin, kept in the picture, and the
    magenta is keyed out after (`key_mask`, `key_removed`)."""
    grey = np.asarray(picture.convert("L")).astype(float)
    shade = np.clip(grey / SHADE[1], 0.0, 1.0)[..., None]
    coloured = np.asarray(picture.convert("RGB")).copy()
    coloured[outline] = np.round(shade * np.array(KEY, float))[outline].astype(np.uint8)
    return Image.fromarray(coloured)


def key_mask(picture):
    """Where a picture shows the KEY mannequin (bool): the pixels in the key's hue band, saturated and bright enough,
    in patches of at least KEY_LEAST_SHARE of the picture (a smaller one is a reflection on the garment)."""
    from scipy import ndimage
    hsv = np.asarray(picture.convert("RGB").convert("HSV")).astype(float) / 255.0
    hue = hsv[..., 0] * 360.0
    found = (hue >= KEY_HUE_DEG[0]) & (hue <= KEY_HUE_DEG[1]) & (hsv[..., 1] >= KEY_SATURATION) & \
        (hsv[..., 2] >= KEY_VALUE)
    labels, count = ndimage.label(found)
    sizes = ndimage.sum(found, labels, np.arange(1, count + 1))
    return np.isin(labels, 1 + np.flatnonzero(sizes >= KEY_LEAST_SHARE * found.size))


def key_removed(cutout, key):
    """A cut-out (RGBA) with the KEY mannequin taken off: its alpha cleared over the key's mask grown KEY_FRINGE_PX
    (its magenta fringe), the matte's soft edge round it (alpha under a half within KEY_HALO_PX: the hands and legs
    drawn as faint grey outlines), and what is left in pieces smaller than KEY_LEAST_SHARE of the picture (slivers of the
    mannequin's edge) cleared too. The matte cuts the dressed mannequin whole off its ground; the key leaves the
    garment."""
    from scipy import ndimage
    rgba = np.asarray(cutout.convert("RGBA")).copy()
    grown = ndimage.binary_dilation(key, iterations=KEY_FRINGE_PX) if KEY_FRINGE_PX and key.any() else key
    rgba[grown, 3] = 0
    halo = ndimage.binary_dilation(key, iterations=KEY_HALO_PX) if key.any() else key
    rgba[halo & (rgba[..., 3] < 128), 3] = 0
    kept = rgba[..., 3] > 127
    labels, count = ndimage.label(kept)
    sizes = ndimage.sum(kept, labels, np.arange(1, count + 1))
    rgba[np.isin(labels, 1 + np.flatnonzero(sizes < KEY_LEAST_SHARE * kept.size)), 3] = 0
    return Image.fromarray(rgba)


def joints_px(posed, names, box, size, view):
    """The shoulder (upper arm) joints and the hips' middle in the picture: {"Left": [c, r], "Right": .., "centre"}."""
    bones = [worn.ARM_BONES[side][0] for side in SIDES] + ["Hips"]
    found = to_pixels(np.array([posed[names.index(bone)][:3, 3] for bone in bones]), box, size, view)
    return {"Left": found[0].tolist(), "Right": found[1].tolist(), "centre": found[2].tolist()}


def runs_of(row):
    """The runs of True in a 1-d bool array as (start, end) index pairs, end inclusive."""
    padded = np.concatenate([[False], row, [False]]).astype(np.int8)
    steps = np.flatnonzero(np.diff(padded))
    return list(zip(steps[0::2], steps[1::2] - 1))


def half_row(mask, row, centre, outward):
    """One row of `mask` from the column `centre` outward (+1 to the right, -1 to the left)."""
    return mask[row, centre:] if outward > 0 else mask[row, :centre + 1][::-1]


def split_row(mask, centre, outward, start, hold=1):
    """The first row from `start` down where the half row splits in two or more runs and stays split for `hold` rows
    more (the underarm's apex; a one-row sliver where an arm's edge meets the trunk's is none), or None."""
    split = [len(runs_of(half_row(mask, row, centre, outward))) > 1 for row in range(max(start, 0), mask.shape[0])]
    for index in range(len(split)):
        if all(split[index:index + hold + 1]):
            return max(start, 0) + index
    return None


def gap_at(mask, row, centre, outward):
    """The background's width (px) between the outermost run of a half row and the run inside it; 0 when one run."""
    if row >= mask.shape[0]:
        return 0
    found = runs_of(half_row(mask, row, centre, outward))
    return 0 if len(found) < 2 else int(found[-1][0] - found[-2][1] - 1)


def arc_hits(mask, shoulder, outward, radius_px):
    """At `radius_px` round the shoulder, which of ARC_DEG (from straight down, outward) fall on the mask."""
    angles = np.radians(ARC_DEG)
    columns = np.round(shoulder[0] + outward * radius_px * np.sin(angles)).astype(int)
    rows = np.round(shoulder[1] + radius_px * np.cos(angles)).astype(int)
    inside = (columns >= 0) & (columns < mask.shape[1]) & (rows >= 0) & (rows < mask.shape[0])
    hits = np.zeros(len(angles), bool)
    hits[inside] = mask[rows[inside], columns[inside]]
    return hits


def arc_runs(mask, shoulder, outward, radius_m, metres_px):
    """The runs of the mask along the arc at `radius_m` round the shoulder at least RUN_LEAST_M long."""
    found = runs_of(arc_hits(mask, shoulder, outward, radius_m / metres_px))
    step = np.radians(ARC_DEG[1] - ARC_DEG[0])
    return [(start, end) for start, end in found if (end - start + 1) * step * radius_m >= RUN_LEAST_M]


def sleeve_angle(mask, shoulder, outward, metres_px):
    """The sleeve's angle from straight down on one side, or None: at each radius the outermost run along the arc is
    the sleeve; near the shoulder the arc crosses the shoulder's bulk as one run, so once the sleeve stands apart (two
    runs or more) it ends where one run is left or its middle jumps. The median of its middles where it stands apart
    (else of all of them) over 40 to 90% of the reach read."""
    steps, radius, apart = [], SLEEVE_FROM_M, False
    while radius < 1.0:
        found = arc_runs(mask, shoulder, outward, radius, metres_px)
        if not found:
            break
        middle = float(ARC_DEG[found[-1][0]] + ARC_DEG[found[-1][1]]) / 2.0
        if apart and (len(found) < 2 or abs(middle - steps[-1][1]) > SLEEVE_JUMP_DEG):
            break
        apart = apart or len(found) > 1
        steps.append((radius, middle, len(found) > 1))
        radius += SLEEVE_STEP_M
    if not steps:
        return None
    reach = steps[-1][0]
    span = [step for step in steps if 0.4 * reach <= step[0] <= 0.9 * reach] or steps[-1:]
    held = [middle for _, middle, alone in span if alone] or [middle for _, middle, _ in span]
    return float(np.median(held))


def sleeve_length(mask, shoulder, outward, angle, metres_px):
    """How far from the shoulder joint the sleeve reaches along its angle (metres): the last place along that line,
    from SLEEVE_FROM_M, with the mask within TUBE_M of it, before a stretch of SLEEVE_GAP_M with none."""
    along = np.array([outward * np.sin(np.radians(angle)), np.cos(np.radians(angle))])
    across = np.array([along[1], -along[0]])
    offsets = np.arange(-TUBE_M, TUBE_M + 1e-9, SLEEVE_STEP_M)
    last, distance = 0.0, SLEEVE_FROM_M
    while distance < 1.2 and distance - max(last, SLEEVE_FROM_M) <= SLEEVE_GAP_M:
        places = np.asarray(shoulder) + (distance * along + offsets[:, None] * across) / metres_px
        columns, rows = np.round(places[:, 0]).astype(int), np.round(places[:, 1]).astype(int)
        inside = (columns >= 0) & (columns < mask.shape[1]) & (rows >= 0) & (rows < mask.shape[0])
        if mask[rows[inside], columns[inside]].any():
            last = distance
        distance += SLEEVE_STEP_M
    return float(last)


def sleeve_of(mask, shoulder, outward, metres_px):
    """The sleeve on one side: (its angle from straight down, its length from the shoulder joint); (None, 0)."""
    angle = sleeve_angle(mask, shoulder, outward, metres_px)
    return (None, 0.0) if angle is None else (angle, sleeve_length(mask, shoulder, outward, angle, metres_px))


def hem_of(mask, centre, metres_px, top_m, band_m=None):
    """The garment's lowest point (metres up), within `band_m` of the middle column when given."""
    if band_m is not None:
        reach = int(round(band_m / metres_px))
        kept = np.zeros_like(mask)
        kept[:, max(centre - reach, 0):centre + reach + 1] = mask[:, max(centre - reach, 0):centre + reach + 1]
        mask = kept
    rows = np.flatnonzero(mask.any(axis=1))
    return None if len(rows) == 0 else float(top_m - (rows[-1] + 1) * metres_px)


def webbing_cm2(garment, body, centre, outward, armpit, metres_px, side_m=0.0):
    """The garment's area (cm2) in the body's arm-trunk gap on one side more than WEB_CLEAR_M off the body and past
    `side_m` off the trunk (the garment's own side, `side_standoff`: a boxy side hanging 5 cm off the trunk is no
    web): per row from the armpit down to the body's lowest, the background between the body's outermost run (the
    arm) and the run inside it."""
    from scipy import ndimage
    if armpit is None:
        return 0.0
    clear = ndimage.distance_transform_edt(~body) * metres_px > WEB_CLEAR_M
    count = 0
    for row in range(armpit, body.shape[0]):
        found = runs_of(half_row(body, row, centre, outward))
        if len(found) < 2:
            continue
        start, end = found[-2][1] + 1 + int(round(side_m / metres_px)), found[-1][0]
        if start >= end:
            continue
        span = (slice(centre + start, centre + end) if outward > 0 else
                slice(max(centre - end + 1, 0), centre - start + 1))
        count += int((garment[row, span] & clear[row, span]).sum())
    return round(count * metres_px * metres_px * 1e4, 1)


def side_standoff(garment, grown, centre, outward, armpit, metres_px):
    """How far the garment's side stands off the trunk past the grown mannequin's (metres, at least 0): over the rows
    SIDE_BAND_M under the grown armpit where both the grown mannequin and the garment part into arm and trunk, the
    median of the garment's trunk run's outer edge less the grown mannequin's; 0 where the garment does not part
    there (a webbed garment is judged at the grown armpit)."""
    if armpit is None:
        return 0.0
    offsets = []
    for row in range(armpit + int(round(SIDE_BAND_M[0] / metres_px)),
                     min(armpit + int(round(SIDE_BAND_M[1] / metres_px)), grown.shape[0])):
        body_runs, cloth_runs = runs_of(half_row(grown, row, centre, outward)), \
            runs_of(half_row(garment, row, centre, outward))
        if len(body_runs) > 1 and len(cloth_runs) > 1:
            offsets.append(cloth_runs[-2][1] - body_runs[-2][1])
    return max(float(np.median(offsets)) * metres_px, 0.0) if len(offsets) >= 3 else 0.0


def garment_armpit(grown, centre, outward, armpit, side_m, metres_px):
    """Where the garment's own sleeve and side part: the first row from the grown armpit down where the grown
    mannequin's arm-trunk gap is wider than the side's standoff past it (`side_standoff`), or None."""
    if armpit is None:
        return None
    wide = side_m / metres_px
    for row in range(armpit, grown.shape[0]):
        if gap_at(grown, row, centre, outward) > wide:
            return row
    return None


def measures(garment, body, places, metres_px, top_m, item):
    """Every measure of one garment silhouette against its body's (both bool, one frame): per side the sleeve's
    split below the armpit, the gap's width GAP_LOW_M below the armpit, the sleeve's angle and length; the webbing in
    the arm-trunk gap; the hem's height. `places` holds the shoulder joints and the middle in pixels. The armpit is
    the body's grown by the garment's EASE_M: two surfaces eased by e meeting at 45 degrees part 2.6 e under the
    bare ones' apex, so a clean jacket, hoodie, coat and roll-neck at 2.5 cm all parted 5.6 to 7.1 cm under the bare
    mannequin's armpit (#223 step 6); then lowered to where the garment's own side, standing off the trunk past that
    ease (`side_standoff`), meets the sleeve (`garment_armpit`): the man's boxy jacket's side hung 5 cm off his trunk,
    its TRELLIS.2 model parted cleanly 3.7 cm under the 2.5 cm armpit and was read as fused (#223 r5)."""
    centre = int(round(places["centre"][0]))
    hold = max(int(round(SPLIT_HOLD_M / metres_px)), 1)
    shoulder_row = int(round(min(places["Left"][1], places["Right"][1])))
    found = {"hem_m": hem_of(garment, centre, metres_px, top_m, None if kind_of(item) == "lower" else TRUNK_BAND_M)}
    if item not in SLEEVED:
        return found
    found["webbing_cm2"] = 0.0
    from scipy import ndimage
    grown = ndimage.binary_dilation(body, iterations=max(int(round(EASE_M.get(item, EASE_M["other"]) / metres_px)), 1))
    for side in SIDES:
        outward = 1 if places[side][0] > centre else -1
        grown_armpit = split_row(grown, centre, outward, shoulder_row, hold)
        side_m = side_standoff(garment, grown, centre, outward, grown_armpit, metres_px)
        armpit = garment_armpit(grown, centre, outward, grown_armpit, side_m, metres_px)
        split = split_row(garment, centre, outward, shoulder_row, hold)
        angle, length = sleeve_of(garment, places[side], outward, metres_px)
        low = None if armpit is None else armpit + int(round(GAP_LOW_M / metres_px))
        found[side] = {"split_below_armpit_m": None if armpit is None or split is None else
                       round((split - armpit) * metres_px, 3),
                       "gap_low_m": None if low is None else round(gap_at(garment, low, centre, outward) * metres_px, 3),
                       "sleeve_deg": None if angle is None else round(angle, 1), "sleeve_m": round(length, 3),
                       "side_m": round(side_m, 3)}
        ease = EASE_M.get(item, EASE_M["other"])
        found["webbing_cm2"] = round(found["webbing_cm2"] + webbing_cm2(garment, body, centre, outward, armpit,
                                                                          metres_px, ease + side_m), 1)
    return found


def raster(points, faces, box, size, view="front"):
    """A mesh's orthographic silhouette (bool) in the picture of `box` at `size`."""
    pixels = to_pixels(points, box, size, view)
    outline = Image.new("L", size, 0)
    mark = ImageDraw.Draw(outline)
    for face in faces:
        mark.polygon([tuple(pixel) for pixel in pixels[face]], fill=255)
    return np.asarray(outline) > 0


def bind_frame(points, extra):
    """A front box round the body's bind points and `extra` points, at BIND_M_PX: (box, size)."""
    both = np.concatenate([points, extra])
    left, right = float(both[:, 0].min()) - MARGIN_M, float(both[:, 0].max()) + MARGIN_M
    bottom, top = float(both[:, 1].min()) - MARGIN_M, float(both[:, 1].max()) + MARGIN_M
    return (left, right, bottom, top), (int((right - left) / BIND_M_PX), int((top - bottom) / BIND_M_PX))


def loaded_mesh(path):
    """A glb's geometry as one mesh: (points, faces)."""
    import trimesh
    scene = trimesh.load(str(path), force="scene")
    mesh = scene.to_geometry() if hasattr(scene, "to_geometry") else scene.dump(concatenate=True)
    return np.asarray(mesh.vertices, float), np.asarray(mesh.faces)


def old_measures(body, placed, matrix, item):
    """The old on-person model (its placed glb carried into the body's bind by `matrix`) measured against the bind,
    as the pictures are against the mannequin: `measures` plus the floor's height."""
    names = [str(name) for name in body["names"]]
    points, faces = loaded_mesh(placed)
    points = points @ matrix[:3, :3].T + matrix[:3, 3]
    head = body["weights"][:, [names.index(bone) for bone in ("Head", "HeadEnd")]].sum(axis=1) >= HEAD_SHARE
    body_faces = body["faces"][~head[body["faces"]].any(axis=1)]
    box, size = bind_frame(body["bind"], points)
    places = joints_px(body["joints"], names, box, size, "front")
    found = measures(raster(points, faces, box, size), raster(body["bind"], body_faces, box, size), places,
                     BIND_M_PX, box[3], item)
    found["floor_m"] = float(body["bind"][:, 1].min())
    found["wrist_m"] = {side: round(float(np.linalg.norm(
        body["joints"][names.index(worn.ARM_BONES[side][2])][:3, 3] -
        body["joints"][names.index(worn.ARM_BONES[side][0])][:3, 3])), 3) for side in SIDES}
    return found


def mask_of(cutout, size):
    """A cut-out's alpha (over half) at the mannequin picture's size, as bool."""
    return np.asarray(Image.open(cutout).convert("RGBA").resize(size, Image.LANCZOS))[..., 3] > 127


def warped(mask, scale, shift, shape):
    """`mask` (bool) scaled by `scale` about the origin and moved by `shift` (rows, columns), at `shape`."""
    from scipy import ndimage
    return ndimage.affine_transform(mask.astype(np.float32), [1.0 / scale, 1.0 / scale],
                                    offset=-np.asarray(shift) / scale, output_shape=shape, order=1) > 0.5


def overlap_misfit(garment, body, slack_px, share=1.0):
    """One less a garment's intersection over union with the mannequin dilated by `slack_px` (its ease and loft),
    over the upper `share` of the rows the garment spans."""
    from scipy import ndimage
    rows = np.flatnonzero(garment.any(axis=1))
    if len(rows) == 0:
        return 1.0
    rows = rows[:max(int(len(rows) * share), 1)]
    grown = ndimage.binary_dilation(body[rows[0]:rows[-1] + 1], iterations=max(int(round(slack_px)), 1))
    both = garment[rows[0]:rows[-1] + 1]
    return 1.0 - float((both & grown).sum()) / max(float((both | grown).sum()), 1.0)


def figure_misfit(key, dressed, body):
    """One less how well a dressed mannequin's picture lies on the mannequin (all bool, one frame): the share of its
    keyed parts (`key_mask`) on the mannequin times the share of the mannequin the dressed figure (garment and key)
    covers. Scored as one overlap with the mannequin grown by the garment's ease instead, a figure drawn larger lies
    inside it as well as the true one (a toy scarf laid back 12% too large, its overlap with the true one 0.76)."""
    on_body = float((key & body).sum()) / max(float(key.sum()), 1.0)
    covered = float((dressed & body).sum()) / max(float(body.sum()), 1.0)
    return 1.0 - on_body * covered


def registered(mask, outline, item, metres_px, figure=None):
    """The garment's silhouette (bool, at the mannequin picture's size) laid on the mannequin's: Nano Banana Pro keeps
    the mannequin's pose but not its framing (the man's jacket came back 0.8 times as large and to one side). At
    REGISTER_PX, its middle column on the mannequin's, a grid of scales and heights, the best refined (Nelder-Mead,
    the column free too), scored by `overlap_misfit` with the mannequin grown by the garment's EASE_M. (A top's
    resting outline and its sleeves' axes were tried: along 45-degree sleeves the scale is barely held, and a loose
    sleeve's axis hangs under the arm's.) Trousers are scored over their upper LOWER_SHARE only, where they sit
    snug on the hips (scored whole, wide jeans were laid 14 cm low). Given the dressed `figure` (the garment and the
    mannequin's keyed parts, `key_mask`) the move is fitted on that whole figure against the whole mannequin, so a
    garment covering little of it (a scarf) is laid as surely as a coat. Returns (the laid silhouette, its overlap with
    the grown mannequin, the figure's when given)."""
    from scipy import optimize
    shrink = REGISTER_PX / max(mask.shape)
    small = (int(round(mask.shape[0] * shrink)), int(round(mask.shape[1] * shrink)))
    garment = warped(mask if figure is None else (mask | figure), shrink, (0.0, 0.0), small)
    body = warped(outline, shrink, (0.0, 0.0), small)
    slack = EASE_M.get(item, EASE_M["other"]) / metres_px * shrink
    share = LOWER_SHARE if kind_of(item) == "lower" else 1.0
    rows, columns = np.nonzero(garment)
    body_middle = float(np.mean(np.nonzero(body)[1]))
    key = None if figure is None else warped(figure, shrink, (0.0, 0.0), small)

    def cost(values):
        if key is not None:
            return figure_misfit(warped(key, values[0], values[1:], small),
                                 warped(garment, values[0], values[1:], small), body)
        return overlap_misfit(warped(garment, values[0], values[1:], small), body, slack, share)

    starts = []
    for scale in np.arange(0.6, 1.65, 0.05):
        column = body_middle - scale * (columns.min() + columns.max()) / 2.0
        for row in np.linspace(-0.5, 0.5, 41) * small[0]:
            starts.append((cost([scale, row, column]), [scale, row, column]))
    best = optimize.minimize(cost, min(starts, key=lambda found: found[0])[1], method="Nelder-Mead",
                             options={"xatol": 0.1, "fatol": 1e-4})
    scale, row_shift, column_shift = best.x
    return warped(mask, scale, (row_shift / shrink, column_shift / shrink), mask.shape), 1.0 - float(best.fun)


def lit_median(pixels):
    """The median CIELAB of RGB pixels' brightest LIT_SHARE (by CIELAB lightness)."""
    from skimage.color import rgb2lab
    lab = rgb2lab(pixels.reshape(1, -1, 3) / 255.0).reshape(-1, 3)
    lit = np.argsort(lab[:, 0], kind="stable")[-max(int(round(len(lab) * LIT_SHARE)), 1):]
    return np.median(lab[lit], axis=0)


def photo_cloth(path):
    """A masked photo's garment pixels (bool): everything off its GREY ground."""
    return np.abs(np.asarray(Image.open(path).convert("RGB")).astype(int) - GREY).sum(axis=2) > 6


def unseen_parts(cloth, over, item):
    """The fit measures (`fit_off`'s keys) the photo hides: the garment's own edge where that part would end lies
    against a garment worn over it (`over`, bool, the photo's frame) along more than UNSEEN_SHARE of it. The hem's edge
    is each column's lowest cloth within HEM_BAND of the garment's lowest; a sleeve's is each row's outermost cloth on
    its side (the front photo's Left on its right), where a sleeve hanging free borders the ground or the hand (a's
    tee under her open puffer, tucked into her jeans: no sleeve and no hem shows; its old model's guessed them)."""
    from scipy import ndimage
    rows, columns = np.nonzero(cloth)
    if len(rows) == 0 or not over.any():
        return []
    near = ndimage.distance_transform_edt(~over) <= OVER_REACH * max(cloth.shape)
    lowest = np.full(cloth.shape[1], -1)
    np.maximum.at(lowest, columns, rows)
    kept = np.flatnonzero(lowest >= rows.max() - HEM_BAND * (rows.max() - rows.min() + 1))
    edges = {"hem_m": (lowest[kept], kept)}
    middle = int(round(columns.mean()))
    for side, outward in zip(SIDES if item in SLEEVED else (), (1, -1)):
        half = cloth[:, middle:] if outward > 0 else cloth[:, :middle + 1][:, ::-1]
        held = np.flatnonzero(half.any(axis=1))
        reach = half.shape[1] - 1 - np.argmax(half[held, ::-1], axis=1)
        edges[f"{side}_sleeve_m"] = (held, middle + reach if outward > 0 else middle - reach)
    return [key for key, (edge_rows, edge_columns) in edges.items()
            if near[edge_rows, edge_columns].mean() > UNSEEN_SHARE]


def person_in_photo(cutout, photo):
    """The person's crown and sole rows and middle column in the photo's frame: the person's cut-out (an unscaled crop
    of the photo, its ground cleared) laid on the photo where the grey of its PERSON_HELD pixels differs least (the
    masked squared difference, by FFT). The photo's ground is no colour to cut on: c's studio grey brightens 20 levels
    toward the floor and her boots' shadow reads as person."""
    from scipy.signal import fftconvolve
    alpha = np.asarray(Image.open(cutout).convert("RGBA"))[..., 3]
    shade = np.asarray(Image.open(cutout).convert("RGB").convert("L"), float)
    grey = np.asarray(Image.open(photo).convert("L"), float)
    held = (alpha >= PERSON_HELD).astype(float)
    misfit = fftconvolve(grey ** 2, held[::-1, ::-1], mode="valid") - \
        2.0 * fftconvolve(grey, (held * shade)[::-1, ::-1], mode="valid")
    row, column = np.unravel_index(int(np.argmin(misfit)), misfit.shape)
    rows, columns = np.nonzero(alpha > 127)
    return int(rows.min() + row), int(rows.max() + row), float(columns.mean() + column)


def photo_hem_m(cloth, person, floor_m, crown_m):
    """The photo garment's hem in the body's own metres: its lowest cloth (bool, the photo's frame) within
    TRUNK_BAND_M of the person's middle (`person_in_photo`), up from her soles as her body's bind (`floor_m` to
    `crown_m`) is from its own. The target a seen hem is gated against: c's roll-neck was placed on her skin to a span
    set by eye (9 cm under the hip joint, then read 0.99 m), its photo's ribbed hem shows at 0.85 m."""
    crown, sole, middle = person
    metres_px = (crown_m - floor_m) / (sole - crown + 1)
    reach = int(round(TRUNK_BAND_M / metres_px))
    band = cloth[:, max(int(round(middle)) - reach, 0):int(round(middle)) + reach + 1]
    rows = np.flatnonzero(band.any(axis=1))
    return None if len(rows) == 0 else float(floor_m + (sole - rows[-1]) * metres_px)


def colour_off(cutout, photo):
    """The cut-out garment's median colour against the masked photo garment's: (the distance in CIELAB's a*b* plane,
    the lightness difference). The photos are shot darker than a studio picture (the old accepted pictures read 7 to 9
    dE off them by lightness alone) and the worn route tones lightness onto the photo, so only hue and chroma gate,
    each read on its lit pixels (`lit_median`): the navy roll-neck's photo, at L 4, read 9.2 off its picture over all
    its pixels and 3.7 over the lit half (#223 mannequin3)."""
    drawn_rgba = np.asarray(Image.open(cutout).convert("RGBA"))
    photo_rgb = np.asarray(Image.open(photo).convert("RGB")).astype(int)
    drawn, wanted = lit_median(drawn_rgba[..., :3][drawn_rgba[..., 3] > 127]), lit_median(photo_rgb[photo_cloth(photo)])
    return float(np.linalg.norm(drawn[1:] - wanted[1:])), float(drawn[0] - wanted[0])


def fit_off(new, old, item):
    """How far the new hem and sleeve ends lie from the old on-person model's, both measured from the same body's
    joints (metres): the photo garment's own lengths. A long sleeve (not SHORT_SLEEVED) is ended by the fit
    SLEEVE_PAST_M past the wrist whatever its drawn length (`worn.sleeves_to_wrists`), and the request asks its cuff at
    the wrist, so it is off only by how far it ends short of that goal or past the old sleeve (the photo's, to the
    knuckles: the jacket's old and new both 0.65 to 0.67 m from the shoulder joint against the wrist's 0.55): judged
    against the old sleeve alone, the hoodie's cuffs drawn 7 cm past the wrist as asked failed twice as 6.5 cm short,
    and an old sleeve hanging under the coat (the roll-neck's, read 0.50 m) asked for sleeves short of the wrist (#223
    r5). Trousers whose old model wore its shoes: their end over the floor less SHOELESS_HEM_M. An old sleeve not read
    takes its mirror's."""
    off = {}
    if kind_of(item) == "lower" and old["hem_m"] - old["floor_m"] < FLOOR_HEM_M:
        off["hem_m"] = round(max(new["hem_m"] - old["floor_m"] - SHOELESS_HEM_M, 0.0), 3)
    else:
        off["hem_m"] = round(abs(new["hem_m"] - old["hem_m"]), 3)
    for side, other in zip(SIDES if item in SLEEVED else (), SIDES[::-1]):
        kept, drawn = old[side]["sleeve_m"] or old[other]["sleeve_m"], new[side]["sleeve_m"]
        if item in SHORT_SLEEVED:
            off[f"{side}_sleeve_m"] = round(abs(drawn - kept), 3)
            continue
        goal = old["wrist_m"][side] + worn.SLEEVE_PAST_M
        off[f"{side}_sleeve_m"] = round(max(goal - drawn, drawn - max(kept, goal), 0.0), 3)
    return off


def picture_gates(new, old, colour, item, unseen=()):
    """The free gates on a front picture's measures (`measures` in the mannequin's frame): {gate: passed}. A fit
    measure the photo hides (`unseen`, from `unseen_parts`) has no gate: the old model only guessed it."""
    gates = {"colour": colour <= COLOUR_DE, "laid": new["laid_overlap"] >= LAID_LEAST}
    gates.update({f"fit_{key}": value <= FIT_M for key, value in fit_off(new, old, item).items() if key not in unseen})
    for side in SIDES if item in SLEEVED else ():
        one = new[side]
        gates[f"{side}_gap_opens"] = one["split_below_armpit_m"] is not None and \
            one["split_below_armpit_m"] <= GAP_OPEN_M
        gates[f"{side}_gap_wide"] = one["gap_low_m"] is not None and one["gap_low_m"] >= GAP_WIDE_M
        gates[f"{side}_angle"] = one["sleeve_deg"] is not None and abs(one["sleeve_deg"] - POSE_DEG) <= ANGLE_DEG
    return gates


def model_gate_of(found, item):
    """The model gate on a TRELLIS.2 model's measures in the mannequin's frame: {gate: passed}."""
    if item not in SLEEVED:
        return {}
    gates = {"webbing": found["webbing_cm2"] < WEB_CM2}
    for side in SIDES:
        one = found[side]
        gates[f"{side}_fused"] = one["split_below_armpit_m"] is not None and \
            one["split_below_armpit_m"] <= MODEL_FUSED_M
        gates[f"{side}_angle"] = one["sleeve_deg"] is not None and abs(one["sleeve_deg"] - POSE_DEG) <= ANGLE_DEG
    return gates


def laid_model(points, faces, alpha, box, size):
    """A TRELLIS.2 model (y up, its front +z) laid in the picture's frame (`laid_matrix`). Returns the points."""
    matrix = laid_matrix(points, faces, alpha, box, size)
    return points @ matrix[:3, :3].T + matrix[:3, 3]


def laid_matrix(points, faces, alpha, box, size):
    """The move laying a TRELLIS.2 model (y up, its front +z) in the picture's frame: scaled and moved so its front
    outline's box is the cut-out's, mirrored in x when that overlaps the cut-out better (4 x 4)."""
    rows, columns = np.nonzero(alpha)
    metres_px = (box[1] - box[0]) / size[0]
    height_m = (rows.max() + 1 - rows.min()) * metres_px
    middle_m = box[0] + (columns.min() + columns.max() + 1) / 2.0 * metres_px
    bottom_m = box[3] - (rows.max() + 1) * metres_px
    best = None
    for mirror in (1.0, -1.0):
        scale = height_m / float(np.ptp(points[:, 1]))
        laid = points * np.array([mirror, 1.0, 1.0]) * scale
        shift = np.array([middle_m - (laid[:, 0].min() + laid[:, 0].max()) / 2.0, bottom_m - laid[:, 1].min(), 0.0])
        laid += shift
        sample = faces[:: max(len(faces) // 60000, 1)]
        seen = raster(laid, sample, box, size)
        overlap = (seen & alpha).sum() / max((seen | alpha).sum(), 1)
        if best is None or overlap > best[0]:
            matrix = np.diag([mirror * scale, scale, scale, 1.0])
            matrix[:3, 3] = shift
            best = (overlap, matrix)
    return best[1]


def depth_shift(laid, skin, posed, names, half_m=TRUNK_BAND_M):
    """How far along z a model laid in the picture's frame (`laid_matrix`: the picture holds no depth) moves so the
    middle of its trunk's depth is the mannequin's: both read between HIPS_OVER_M over the hip joint and
    SHOULDER_UNDER_M under the lower shoulder joint, within `half_m` of the hips' middle (m)."""
    hips = posed[names.index("Hips")][:3, 3]
    top = min(float(posed[names.index(f"{side}Arm")][1, 3]) for side in SIDES) - SHOULDER_UNDER_M

    def middle(points):
        band = points[(points[:, 1] > hips[1] + HIPS_OVER_M) & (points[:, 1] < top)
                      & (np.abs(points[:, 0] - hips[0]) < half_m)]
        return float(np.percentile(band[:, 2], 2) + np.percentile(band[:, 2], 98)) / 2.0

    return middle(skin) - middle(laid)


def cropped(path):
    """The masked photo cut to its garment's box (the masked pixels are everything not GREY) with a margin."""
    picture = Image.open(path).convert("RGB")
    rows, columns = np.nonzero(np.abs(np.asarray(picture).astype(int) - GREY).sum(axis=2) > 6)
    margin = int(0.08 * max(np.ptp(rows), np.ptp(columns)))
    return picture.crop((max(columns.min() - margin, 0), max(rows.min() - margin, 0),
                         min(columns.max() + margin, picture.width), min(rows.max() + margin, picture.height)))


def wording(item, view, take=1):
    """The request's text for one garment and view."""
    what, limbs, closed = ITEMS[item]
    text = what + WORN.format(limbs=limbs) + (CLOSED.format(how=closed) if closed else "") + VIEWS[view] + FRAME
    return text + ("" if take == 1 else f" (take {take})")


def pro_module():
    """The close-up route's Nano Banana Pro helpers (tools/props/closeup/pro.py, which reads tools/cloud's modules
    off the path as its own callers put them there)."""
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "cloud"))
    from tools.props.closeup import pro
    return pro


def request(item, view, mannequin, photo, ratio, front=None, take=1):
    """The Nano Banana Pro request: the wording, the mannequin (image 1), the photo's garment (image 2) and, for a
    back view, the chosen front picture (image 3); one 2K picture back at the mannequin's ratio."""
    pro = pro_module()
    parts = [{"text": wording(item, view, take)}, pro.part(mannequin, 1600), pro.part(photo, 1600)]
    if front is not None:
        parts.append(pro.part(front, 1600))
    return {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"imageSize": "2K",
                                                                                   "aspectRatio": ratio}}}


def asked(body, out):
    """One paid Nano Banana Pro call for `body`, its picture saved at `out` (the spend ticket cleared first)."""
    pro = pro_module()
    import google_spend
    from score.adapters import compute
    from secret_store import secret
    compute.require_cleared("people garment mannequin picture")
    answer = google_spend.generate(pro.MODEL, body, secret(pro.KEY_SECRET), 300, caller="people-mannequin",
                                   cache=True)
    found = pro.pictures_in(answer)
    if not found:
        raise RuntimeError("no picture in the answer")
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.open(io.BytesIO(base64.b64decode(found[-1]))).convert("RGB").save(out)


def draw_command(arguments):
    """`draw`: the mannequin pictures, silhouettes and frame.json for one garment."""
    body = np.load(arguments.body)
    names = [str(name) for name in body["names"]]
    points, faces, posed = mannequin_skin(body)
    box, ratio = framed(points, faces, posed, names, kind_of(arguments.item))
    size = size_of(box)
    out = pathlib.Path(arguments.out)
    out.mkdir(parents=True, exist_ok=True)
    frame = {"item": arguments.item, "box": list(box), "size": list(size), "ratio": ratio, "degrees": POSE_DEG,
             "arms_from_deg": {side: round(upper_arm_deg(body["joints"], names, side), 2) for side in SIDES},
             "places": {}}
    for view in ("front", "back"):
        picture, outline = drawn(points, faces, box, size, view)
        picture.save(out / f"mannequin_{view}.png")
        Image.fromarray((outline * 255).astype(np.uint8)).save(out / f"outline_{view}.png")
        frame["places"][view] = joints_px(posed, names, box, size, view)
    (out / "frame.json").write_text(json.dumps(frame, indent=1))
    print("MANNEQUIN DONE", out, ratio, size, flush=True)


def key_path(out):
    """Where `ask` keeps the mannequin's keyed mask beside its picture at `out` (`<stem>_key.png`, its alpha)."""
    return out.with_name(out.stem + "_key.png")


def ask_command(arguments):
    """`ask`: one picture drawn on the mannequin, shown it in KEY magenta (`keyed_mannequin`), saved at `out` with
    the key's mask (`key_mask`) at `key_path`."""
    folder = pathlib.Path(arguments.frame)
    frame = json.loads((folder / "frame.json").read_text())
    front = Image.open(arguments.front) if arguments.front else None
    mannequin = keyed_mannequin(Image.open(folder / f"mannequin_{arguments.view}.png"),
                                np.asarray(Image.open(folder / f"outline_{arguments.view}.png")) > 0)
    body = request(arguments.item, arguments.view, mannequin, cropped(arguments.photo), frame["ratio"], front,
                   arguments.take)
    out = pathlib.Path(arguments.out)
    asked(body, out)
    key = key_mask(Image.open(out))
    alpha = (key * 255).astype(np.uint8)
    Image.fromarray(np.stack([alpha] * 4, axis=-1)).save(key_path(out))
    print("ASKED", out, f"key {key.mean():.3f} of the picture", flush=True)


def figure_of(arguments, size):
    """The mannequin's keyed parts (bool, at `size`) from `--key`, or None (an older picture asked without a key)."""
    return mask_of(arguments.key, size) if arguments.key else None


def cut_command(arguments):
    """`cut`: each picture cut out of its ground by the object maker's own matte (vendor image-to-3dlab's
    BiRefNet-lite through rembg, as every garment picture before); a picture asked on the KEY mannequin has the
    mannequin taken off by its key (`key_removed`)."""
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "vendor/image-to-3dlab"))
    from image_to_3dlab.matte import cut_out, new_session
    session = new_session()
    for pair in arguments.pairs:
        given, out = pair.split("=")
        cut = cut_out(Image.open(given).convert("RGB"), session)[0]
        key = key_path(pathlib.Path(given))
        if key.is_file():
            cut = key_removed(cut, np.asarray(Image.open(key).convert("RGBA"))[..., 3] > 127)
        cut.save(out)
        print("CUT", out, "keyed" if key.is_file() else "", flush=True)


def frame_parts(folder):
    """A frame folder's frame.json, the front silhouette and its metres a pixel."""
    frame = json.loads((pathlib.Path(folder) / "frame.json").read_text())
    outline = np.asarray(Image.open(pathlib.Path(folder) / "outline_front.png")) > 0
    return frame, outline, (frame["box"][1] - frame["box"][0]) / frame["size"][0]


def said(arguments, found):
    """A gate's answer as one json line, also written to `--out` when given (a cluster pod's way back)."""
    line = json.dumps(found)
    if arguments.out:
        pathlib.Path(arguments.out).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(arguments.out).write_text(line + "\n")
    print(line, flush=True)


def gate_command(arguments):
    """`gate`: the free gates on a front picture's cut-out, against the old model; one json line."""
    frame, outline, metres_px = frame_parts(arguments.frame)
    laid, fit = registered(mask_of(arguments.cutout, tuple(frame["size"])), outline, arguments.item, metres_px,
                           figure_of(arguments, tuple(frame["size"])))
    new = measures(laid, outline, frame["places"]["front"], metres_px, frame["box"][3], arguments.item)
    new["laid_overlap"] = round(fit, 3)
    Image.fromarray((np.stack([outline, laid, laid & outline], axis=-1) * 255).astype(np.uint8)).save(
        pathlib.Path(arguments.cutout).with_suffix(".laid.png"))
    body = np.load(arguments.body)
    old = old_measures(body, arguments.placed, np.load(arguments.matrix)["matrix"], arguments.item)
    colour, lightness = colour_off(arguments.cutout, arguments.photo)
    over = np.zeros_like(photo_cloth(arguments.photo))
    for path in arguments.over or ():
        over |= photo_cloth(path)
    unseen = unseen_parts(photo_cloth(arguments.photo), over, arguments.item)
    if arguments.person and kind_of(arguments.item) != "lower":
        seen = photo_hem_m(photo_cloth(arguments.photo), person_in_photo(*arguments.person),
                           float(body["bind"][:, 1].min()), float(body["bind"][:, 1].max()))
        if seen is not None:
            old["model_hem_m"], old["hem_m"] = old["hem_m"], seen
    gates = picture_gates(new, old, colour, arguments.item, unseen)
    new["lightness_off"] = round(lightness, 1)
    said(arguments, {"item": arguments.item, "passed": all(gates.values()), "gates": gates, "new": new, "old": old,
                     "colour_de": round(colour, 2), "fit_off": fit_off(new, old, arguments.item), "unseen": unseen})


def model_command(arguments):
    """`model`: the TRELLIS.2 model laid on the mannequin and measured, beside the old model in the bind; one json
    line. Its shaded front (`<model>.front.png`) and its silhouette over the mannequin's (`<model>.laid.png`) are
    saved beside it."""
    frame, outline, metres_px = frame_parts(arguments.frame)
    size, box = tuple(frame["size"]), tuple(frame["box"])
    points, faces = loaded_mesh(arguments.model)
    laid = laid_model(points, faces, registered(mask_of(arguments.cutout, size), outline, arguments.item,
                                                metres_px, figure_of(arguments, size))[0], box, size)
    silhouette = raster(laid, faces, box, size)
    found = measures(silhouette, outline, frame["places"]["front"], metres_px, box[3], arguments.item)
    drawn(laid, faces, box, size, "front")[0].save(pathlib.Path(arguments.model).with_suffix(".front.png"))
    Image.fromarray((np.stack([outline, silhouette, silhouette & outline], axis=-1) * 255).astype(np.uint8)).save(
        pathlib.Path(arguments.model).with_suffix(".laid.png"))
    old = old_measures(np.load(arguments.body), arguments.placed, np.load(arguments.matrix)["matrix"],
                       arguments.item)
    gates = model_gate_of(found, arguments.item)
    said(arguments, {"item": arguments.item, "passed": all(gates.values()), "gates": gates, "new": found, "old": old})


def place_command(arguments):
    """`place`: the matrix carrying the TRELLIS.2 model into the body's bind at the mannequin's pose (laid as `model`
    lays it, its depth set on the mannequin's trunk, `depth_shift`), the placed model's matrix for `worn fit`; one json
    line."""
    frame, outline, metres_px = frame_parts(arguments.frame)
    size, box = tuple(frame["size"]), tuple(frame["box"])
    points, faces = loaded_mesh(arguments.model)
    alpha, overlap = registered(mask_of(arguments.cutout, size), outline, arguments.item, metres_px,
                                figure_of(arguments, size))
    matrix = laid_matrix(points, faces, alpha, box, size)
    body = np.load(arguments.body)
    skin, _, posed = mannequin_skin(body)
    shift = depth_shift(points @ matrix[:3, :3].T + matrix[:3, 3], skin, posed, [str(name) for name in body["names"]])
    matrix[2, 3] += shift
    pathlib.Path(arguments.out).parent.mkdir(parents=True, exist_ok=True)
    np.savez(arguments.out, matrix=matrix)
    print(json.dumps({"item": arguments.item, "laid_overlap": round(float(overlap), 3), "depth_shift_m": round(shift, 4),
                      "matrix": matrix.round(5).tolist()}), flush=True)


def main():
    """The command line (module docstring)."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    draw = commands.add_parser("draw")
    draw.add_argument("body"), draw.add_argument("item"), draw.add_argument("out")
    ask = commands.add_parser("ask")
    for name in ("frame", "item", "view", "photo", "out"):
        ask.add_argument(name)
    ask.add_argument("--front"), ask.add_argument("--take", type=int, default=1)
    cut = commands.add_parser("cut")
    cut.add_argument("pairs", nargs="+")
    for name in ("gate", "model"):
        one = commands.add_parser(name)
        for field in ("frame", "item", "cutout") + (("photo",) if name == "gate" else ("model",)) + (
                "body", "placed", "matrix"):
            one.add_argument(field)
        one.add_argument("--out", help="also write the json line here")
        one.add_argument("--key", help="the picture's keyed mannequin (`ask`'s <stem>_key.png)")
    commands.choices["gate"].add_argument("--over", nargs="+", help="the masked photos of the garments worn over it")
    commands.choices["gate"].add_argument("--person", nargs=2, metavar=("CUTOUT", "PHOTO"),
                                          help="the person's cut-out and its photo: a top's hem target read off it")
    place = commands.add_parser("place")
    for field in ("frame", "item", "cutout", "model", "body", "out"):
        place.add_argument(field)
    place.add_argument("--key", help="the picture's keyed mannequin (`ask`'s <stem>_key.png)")
    arguments = parser.parse_args()
    {"draw": draw_command, "cut": cut_command, "ask": ask_command, "gate": gate_command, "model": model_command,
     "place": place_command}[arguments.command](arguments)


if __name__ == "__main__":
    main()
