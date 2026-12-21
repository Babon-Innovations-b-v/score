"""A generated person's garment sheets, clean as made (#223 clean step, 2026-12-02; owner: "dont starting layering
patches on patches"): each garment one single-layer cloth sheet on the body in the pose its model was made on, no
self-crossing, open only at its real openings, each outer sheet made outside the sheets under it, so the solver's own
contact keeps them apart from a clean start and nothing is pushed, turned, slimmed or untangled after it is made.

Measured on the worn route (gf/clean/causes.txt): the closed shell is clean on every garment; the crossings came from
the outer-side split judged against a body whose arms are not in the sleeves (the arms-out hoodie's sleeves slit
lengthwise, two 1.2 to 1.4 m rims each), the sleeve turn's skinning with no collision (400 crossings on every arms-out
model) and the slimming (288 to 3,945). And laid over the hoodie, the jacket started some 4,300 crossings: each model
was made alone on the bare mannequin, so the two take the same room. So:

1. `pictured_pose`: the body as the garment pictures held it, each upper arm mannequin.POSE_DEG out (the arms-out
   TRELLIS.2 models are made on it), so every sleeve has its arm inside it.
2. `sheet_of`: the innermost garment's closed shell (worn.closed_shell) round its model and the skin the model lies
   under (`covered_skin`: the trousers' waist drawn inside the skin), so it starts outside the body as an outer
   sheet starts outside the one under it, and its outer side judged against that body alone, made into cloth
   (worn.side_cloth); no sleeve turn, no slimming, no shortening: the model was made on this body's own arm.
3. `over_sheet`: an outer garment's sheet is the closed shell round its model and every sheet under it together
   (worn.closed_shell's level SHELL_REACH_M off both), its outermost outer side (`outermost`: where the sheet under
   it bulges past the outer model, the bulge's face, never the outer model's under it) with its model under it
   (`over_model`: met before the body, or the body there is skin the model is drawn inside, `covered_skin`, so it
   ends at its own hem, cuffs, neck and front opening): it can only lie
   outside the sheets under it, so the pair starts with no crossing. A garment reaching round both sides of the neck
   is closed behind it where its model leaves it open (`behind_neck`: c's scarf, over the coat's collar), its rest
   laid on those faces, never under a hood lying out over it; under that hood it ends under the hood's foot, its
   collar standing inside the hood (`in_hood`). A hood is its hoodie's own sheet: laid out over the
   garment worn over it by the carry (`surface_carry.layered_in`), its faces lying over that one's model are no layer
   under its sheet (`body_under`), so that sheet is made over the hoodie's body alone.
   Each sheet is the run's start; its rest is the start laid onto its own model (worn.onto_model), never inside the
   body (`rest_of`: where the model is drawn inside the skin, on the skin plus the cloth's thickness), so the solver
   brings it from the clean start to the model's own size, its contact keeping every layer whole and apart
   (`../garments/inside/worn.py`'s `start`). A sheet given its cloth (`sheet_bound.FABRIC`) has its rest laid that
   cloth's drawn build under its model (`laid_under`, `sheet_bound.drawn_build`): the drawn model is laid out over its
   sheet by that build (`sheet_bound.laid_out`), so on a rest laid onto the model the drawn garment came out its build
   wider than its own model all round (a's puffer's forearm 15.7 cm across drawn at rest, its model 13.2, its sheet
   14.1, #223 sleeve28).
   The innermost lower garment (trousers, a skirt: `lower`) is held at its waist through the run as GarmentCode holds
   its waistband (`waist_held`: its top opening kept by worn.py's `Tether` near its rest place on the moving skin),
   and the outermost top over others (a jacket, a puffer, a coat) at its shoulders' tops, as it hangs from them
   (`shoulder_held`), unless it is held otherwise; every hold's held points ride the trunk alone (`trunk_held`), a
   yoke's moved with the shoulders' tops off their trunk-carried place, along the ground and down, never up
   (`yoke_sinks`).
   A top's model (no lower garment's) is first laid out of the torso's convex hull (`torso_hull`, `hung`), so it
   hangs from the bust down and bridges the navel and the small of the back as cloth does, and is never drawn inside
   the body there: a's tee, drawn by TRELLIS.2 on the photo's person, lay 5 to 12 cm inside her bust, its sheet was
   cut open over both breasts and its rest followed her skin into the hollow under them (#223 tee29). Its detail is
   bound from that same hung model (`top_hung`, `sheet_bound.model_rest`; #223 tee30).
4. A sheet crossing itself or any sheet under it is refused (`crossings_of`, `refused`), and no run is made of it:
   nothing repairs it.
5. `led_in`: the body for the run starts in the pictured pose and turns to its bind over LEAD_FRAMES before the
   clip's own turn, so the solver's contact lowers the sleeves with the arms.
6. Dressed in order (`dressed`, #223 12-16): the garments under the outermost are run alone through the lead-in
   (the person route's `under` run), each worn in as it stood when the lead-in ended, carried back onto
   the pictured pose by the body's own skinning, averaged over the cloth's own neighbours (`carried_back`), as its
   start and its rest (its drawn model still bound on the rest it was made on, `made_rest`), and the outermost's sheet
   is made over them as they settled (`worn_in`). Made over them as drawn, b's jacket stood on his hood's foot, 59 mm
   out behind his neck, which collapsed to 27 mm in the lead-in and took the jacket 2.2 cm down with it, and the
   run's settle swelled the foot back to its drawn rest (43 to 72 mm).

    python -m tools.characters.generated.layered sheets <body.npz> <out> <name>=<placed glb>=<matrix npz | ->[=<cloth>]
        ... [--closing m] [--wrapped <name>,...] [--banded <name>,...] (innermost first; CLOSING_M by default; a
        `sheet_bound.FABRIC` cloth lays its rest that cloth's drawn build under its model, step 3; a hooded garment's
        hood lying out over the model over it is no layer under that one's sheet, `body_under`; a wrapped one is held
        at its wrap round the neck, `neck_held`, a banded one at its hem, `hem_held`, the outermost top over others at
        its shoulders, `shoulder_held`): <out>/<name>_sim.npz (points: its rest, start, faces; a held one's also
        weights and tether, its waist's, its wrap's, its hem's or its shoulders' hold, a yoke's `sinks` too),
        <out>/led_in.npz (the body
        for the run), <out>/sheets.json (each start's self-crossings, its crossings with every start under it, its rims,
        pieces and edge lengths; its rest's distance to its model both ways and girths against the model's; and the
        garments refused: a start crossing itself or one under it).
    python -m tools.characters.generated.layered dressed <body.npz> <out> <under run.npz> <under led_in.npz>
        <name>=<placed glb>=<matrix npz | ->[=<cloth>] ... [--closing m] [--wrapped <name>,...] [--banded <name>,...]:
        `sheets`, each
        garment of the under run worn in as it settled there (step 6).
    python -m tools.characters.generated.layered job <out> <job.json> <name>=<cloth.json row> ... [--frames n]: the
        Newton job (`../garments/inside/worn.py`) with self contact on and no layer projection; refused when
        sheets.json refused a garment.
    python -m tools.characters.generated.layered rest <run.npz> <out.json> <name> ...: each garment's crossings with
        itself and each one under it at the run's standing rest and settled frames.
    python -m tools.characters.generated.layered walk <run.npz> <out.json> <name> ... (innermost first): each
        garment's self-crossings, crossings with each one under it and stretch over its rest at every clip frame, and
        how far its top and lowest parts sink under their place at the clip's start (`stays_on`: the top within
        TOP_DROP_M) and its top from where it settled to the clip's start (`lead_drops`, `lead_stays_on`), the
        crossings read only when every garment stays on [--body <led_in.npz>: less the skin's own sinking under them,
        the walk's bob] [--hems <inner>:<outer>,...: how far each inner's drawn hem stands over its outer's, settled to
        clip's end, each moved from its sheet's by its model's `drawn_hem_drop` (--drawn <name>=<model glb>, each)].
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy.spatial import ConvexHull, cKDTree

from tools.characters.garments import measure
from tools.characters.generated import cloth_mesh, mannequin, worn
from tools.characters.maker import pokes

LEAD_FRAMES = 30  # the frames the run's body takes from the pictured pose to its bind (1 s at 30 frames a second)
CARRY_ROUNDS = 40  # a worn-in cloth's skin weights are averaged with its own neighbours' this many rounds before it
# is carried back (`carried_back`; b's hoodie clean at 10, 40 and 160, crossed at 0, #223 12-18)
OUTERMOST_REACH_M = 0.05  # a shell face with the shell over it within this (along its normal) is under a layer
OUTERMOST_START_M = 0.002  # read from this far off the face (its own neighbours never counted)
SHEET_RAY_M = 0.10  # a shell face covers the limb its inward ray meets within this (`covered_limbs`)
OPENING_M = 0.20  # a rim at least this long is an opening (neck, hem, cuff, front); a shorter one is a hole, unless a
# bone passes through it (`round_bone`: a cuff round a wrist; c's roll-neck's, held inside her seated coat's cuff to end
# at her 16 cm wrist, ran 19.4 cm round and failed the sheets gate as a hole, #223 12-19)
CLOSING_M = worn.EDGE_M  # a gap or crease in a sheet's shell narrower than twice this is filled (`worn.closed_field`):
# the cloth's edge cannot show it, and the remesh folded at the necks such gaps leave in the kept side (the hoodie's
# drawstring top, its pocket corner: 5 to 11 crossings however it was thinned)
COVER_DEPTH_M = 0.05  # skin with its garment's model this far under it, along the skin's inward normal, is covered
COVER_TIE_M = 1e-6  # a ray meeting the covered skin this little past the body met it where the body is (`over_model`)
COVER_ALONG = 0.5  # ... where the model's face met lies along the skin (|cos| of the two normals over this): a hem
# met end-on from the sole under it is not over the foot
BAND_SLACK_M = 0.005  # a lower garment's waist rim may leave its skinned rest place by its start's own distance from
# it and this much (`waist_held`: never drawn in at once, so its first substep makes no jump)
SHOULDER_BONES = ("LeftShoulder", "RightShoulder")  # an outer top's yoke: its points over the skin these bones carry
# most (`shoulder_held`)
SHOULDER_UP = 0.5  # ... where that skin faces up this much or more (the shoulders' tops, never the neck's sides,
# which are the clavicles' skin too: b's jacket 1,398 points, 6 to 17 mm off their rest, against 2,746 by the bones
# alone)
WRAP_REACH_M = 0.18  # a wrapped garment's wrap: its points over the neck's foot and this near the neck's line (c's
# scarf: 666 points, at most 0.165 m from it; `neck_held`)
LOWER_ARM_SHARE = 0.02  # a garment whose sheet has less than this share of its points nearest an arm's skin is a lower
# garment (trousers, a skirt), held at its waist (`waist_held`)
REST_STIFFNESS = 1000.0  # a sheet's rest laid on its model with its moves spread this stiffly (`rest_of`, worn.spread):
# the man's trousers' start over rest p99 2.22 at 1, 1.22 at 100, 1.09 at 1000 (max 1.18), the rest 5 mm off the model
# at its median, 15 mm at its 95th centile (#223 fixcloth2)
LIFT_ROUNDS = 4  # a rest under the skin is lifted out in so many spread rounds (`rest_of`; the man's trousers: 4886
# points short after one, 1444 after four, the rest topped up along their own normals)
APART_ROUNDS = 24  # a rest's own near pairs are laid apart in at most so many spread rounds (`rest_apart`; a's
# 12-15 puffer kept one point 2.87 mm off its own face after 12, none after 24)
APART_STIFFNESS = 1.0  # their moves spread this stiffly: at the rest's own REST_STIFFNESS a's 12-12 puffer's
# 52 near points kept 50 (the move carried over the whole sheet, 0.2 mm at most); at 1, none, 377 points moved up to
# 3.7 mm (`rest_apart`)
APART_EASE = 1.25  # each such pair laid this times the run's self contact distance apart, so a spread that carries its
# neighbours a little back still leaves it clear (`rest_apart`)
SHOE_LIFT_ROUNDS = 32  # a sheet inside a shoe's hull is lifted out in so many spread rounds (`out_of_shoes`; a's
# jeans: 2 of 64 points still short after 32, by under a millimetre)
SHOE_LIFT_STIFFNESS = 100.0  # ... spread this stiffly: at 1000 13 points were still 8 mm short after 32 rounds, at 10
# the hem's edges came out 0.17 to 1.30 times their length against 0.31 to 1.15 (#223 r25)
UNDER_ROUNDS = 8  # a rest laid under its model (`laid_under`) is spread toward it so many times: a stiff spread holds a
# thin tube's turning moves back (a's puffer's forearm, laid 9.5 mm under its model, 13.1 cm across after one round,
# 11.8 after four, 11.3 after eight against 11.3 asked; its chest 1.285, 1.266, 1.266 m round)
TOP_UP_ROUNDS = 4  # a rest point still short after the lifts is topped up away from its closest skin point so many
# times at most (`topped_up`)
NECK_REACH_M = 0.15  # a shell face this near the neck's axis, across it, is round the neck (`behind_neck`)
NECK_STEP_DEG = 10.0  # a garment's kept faces behind the neck read in steps of this round it: a step with none is open
PART_SHARE = 0.10  # a garment's top and lowest parts: this share of its rest points, highest and lowest (`drops`)
TOP_DROP_M = 0.03  # a garment whose top part sinks more than this under where it stood at the clip's start slid off
SUPPORT_REACH_M = 0.03  # a top point's support: what lies under it within this of it (`support`)
SUPPORT_GAP_M = 0.01  # ... a top point with something this little under it is supported
LEGS_PARTED_M = 0.006  # a pair of trousers' closed shell is left open this far either side of the middle between
# the two legs' skins (`legs_parted`): closed across the 2.7 cm between the man's thighs, his trousers' two legs were one
# tube from 0.63 m up, 16 cm under his crotch (0.79 m; the model's legs part at 0.77), a web the stride stretched
# front to back: the walk's stretch p99 1.15, its edges over 1.15 between the legs; parted, they part at 0.71, where
# his thighs begin to touch (#223 rise)
SHOE_READ_STEP_M = 0.01  # a hull's plane distance is read this far apart up a point's upright line to tell which
# shoe it lies nearest across (`under_hems`; c's boots' sides upright to 1 cm)
HOOD_PART_FROM_M = worn.SHELL_REACH_M + worn.SHELL_VOXEL_M  # a hood is parted from its own back this far off the
# back's model points, a grid step past the back's shell (`hood_parted`)
HOOD_PART_WIDTH_M = 2 * worn.SHELL_VOXEL_M  # ... by a layer this thick: two grid steps, so every grid line through it
# meets it
HOOD_PART_TOP_M = 0.04  # ... up to this over the Neck1 joint: b's hoodie's neckline stands 3 cm over it, its groove to
# the hood open from 3 cm under it
HOOD_PART_REACH_M = 0.02  # ... within this of the hood's points
HOOD_FRONT_REACH_M = 0.02  # a hood's front crossing is held this far round its face opening's rim in front of the
# neck under the Neck1 joint (`hood_front`): b's hoodie's V, 307 points, its hood's tip and the chest beside it
HEM_BAND_M = 0.05  # a garment's hems are its model's points this far over its lowest (`legs_parted`)
HEM_FLOOR_M = 0.04  # the innermost sheet keeps no face within this of the floor (`clear_of_floor`): c's trousers,
# cut round her boots' hulls, lay down the boots' sides to 5 mm over the floor; their front rim's edges, resting 2.4
# to 2.7 cm up, were held on the floor under the rolling boot, stretched to twice their length and crossed 29 frames
# of her walk (#223)
CROTCH_SLOT_M = 0.04  # a pair of trousers' rim whose every point lies within this of the middle between the legs is
# the slot its outer side leaves under the crotch (`crotch_closed`): the man's, 3 cm across and 17 cm front to back
# under his crotch (0.75 to 0.80 m), its two lips the legs' inner walls; open, the stride dragged one lip 9 cm down
# onto the other thigh, through the cloth, at frames 171 to 178 and 239 of his walk (#223 legs)
HEMS_APART_M = 0.008  # ... a pair of trousers' hems lie this far or more off the middle between the legs (a skirt's
# hem crosses it, 0.5 mm off; a's jeans' hems lie 1.2 cm off it over her shoes, so at 2 cm her jeans were read as no
# pair of trousers and never parted, #223 legs)
TORSO_BONES = ("Spine1", "Spine2", "Chest")  # the skin a top hangs over (`torso_hull`): its points these bones carry
# most. Never the neck's, which a collar fits; never the hips', where a top is tucked under what lies over it (a's
# hips and buttocks in, her tee's back stood 3 to 5 cm off her lumbar, #223 tee29)
HANG_SLOPE = 0.5  # a top's move out of the torso's hull changes by at most this a metre between neighbours (`hung`)
HANG_NEIGHBOURS = 12  # ... read over each point's this many nearest model points
HANG_ROOM_M = 0.005  # ... and its girth at each height kept within the model's (never under the torso skin's) plus
# this round (a layer's room, surface_carry.LAYER_ROOM_M; `girth_capped`): hung free, c's roll-neck's waist stood 25.1
# cm deep against its fitted model's 20.2 and her body's 21.6, and her coat's sheet was made out over it (#223 12-19)
HANG_SLAB_M = 0.02  # ... read in level slabs this high
HANG_SHARE_STEPS = 12  # ... each slab's share of the move found by halving this many times
ENVELOPE_TOLERANCE_M = 1e-6  # ... spread until no point's move changes by more than this
SPINE_BONES = ("Hips", "Spine1", "Spine2", "Chest", "Neck1")  # the torso's axis a top is hung out from (`hung`)
NECK_BONES = ("Neck1", "Neck2")  # a top's point inside the skin these bones carry most is inside the neck
# (`neck_cut`): TRELLIS.2's fill across a tee's neck opening, a's 5,514 points 3.5 cm (median) inside her throat
NECK_CUT_SEAT_M = 0.003  # ... the cut's edge laid this far out of the neck's skin (`neck_cut`)
GIRTH_BONES = ("Spine2", "Chest", "LeftArm", "LeftForeArm", "RightArm", "RightForeArm")
GIRTH_SLAB_M = 0.006  # a girth is read off the points within this much of the plane across the bone's middle
GIRTH_REACH_M = 0.25  # and within this far of the bone's middle


def pictured_pose(body):
    """The body's skin with each upper arm turned to mannequin.POSE_DEG (the pose the garment's model was made on):
    (points, posed joints)."""
    names = [str(name) for name in body["names"]]
    posed = mannequin.posed_joints(body["joints"], names)
    return worn.skinned(body["bind"], body["weights"], body["joints"], posed), posed


def placed_model(glb, matrix):
    """The garment's model carried into the body's frame by its matrix npz (`-`: placed in it already), welded:
    (points, faces)."""
    render = worn.carried(trimesh.load(glb), np.eye(4) if matrix == "-" else np.load(matrix)["matrix"])
    welded = trimesh.Trimesh(render.vertices, render.faces, process=True)
    return np.asarray(welded.vertices), np.asarray(welded.faces)


def sheet_of(model, model_faces, skin, skin_faces, limbs, closing=CLOSING_M, shoes=()):
    """The innermost garment's sheet: the closed shell round its model and the skin its model lies under together
    (`covered_skin`), as an outer sheet's is round the sheet under it, so it starts outside the body, its faces inside
    that skin left out (`outside`); its outer side judged against the body as pictured alone, and outermost
    (`outermost`: a wall inside the garment's own, c's coat's back lining 1.5 to 5 cm under its back, faces out too
    and was kept as a second piece, 2026-12-02), made into cloth (worn.closed_shell, worn.outer_side,
    worn.side_cloth), its outer side opened at the cloth's scale (`kept_opened`) before the cut against the skin, its
    faces in a drawn shoe's hull (`shoes`, `shoe_planes`) or near the floor (`clear_of_floor`) left out, a pair of
    trousers' slot under the crotch closed (`crotch_closed`), the skin patch ending at its legs' hems (`over_hems`):
    (points, faces)."""
    covered = covered_skin(model, model_faces, *skin_near(model, model_faces, skin, skin_faces), shoes=shoes)
    covered = over_hems(covered, model, skin, limbs)
    parted = legs_parted(model, skin, skin_faces, limbs)
    shell, shell_faces = worn.closed_shell(*joined([(model, model_faces), covered]), closing=closing, parted=parted)
    outer, _ = worn.outer_side(shell, shell_faces, [skin], skin_faces)
    layer = None if parted is None else outer
    kept = worn.sides_settled(outer & outermost(shell, shell_faces, skin, skin_faces, limbs, layer), shell_faces,
                              shell)
    kept = kept_opened(kept, shell, shell_faces, closing) & outside(shell, shell_faces, skin, skin_faces, covered[0])
    middle = None if parted is None else legs_middle(skin, skin_faces, limbs)
    clear = clear_of_shoes(shell, shell_faces, shoes, closing) & clear_of_floor(shell, shell_faces,
                                                                                 float(skin[:, 1].min()), closing=closing)
    return worn.side_cloth(shell, shell_faces[kept & clear],
                           closed=None if middle is None else lambda points, faces: crotch_closed(points, faces, middle))


def clear_of_shoes(points, faces, planes, closing=CLOSING_M, clear=None):
    """Which faces lie clear of every shoe hull (`planes`, `shoe_planes`: each corner `clear` or more over one of its
    faces, garments.THICKNESS_M by default), opened at the cloth's scale (`kept_opened`). A pair of trousers worn over
    boots is drawn on the boot (c's sheet: 53 points inside the drawn boots, 0.6 mm at the median) but inside its
    hull, which fills the instep and the hollow over the heel (686 points); kept and lifted out (`out_of_shoes`), its
    hems were drawn up the hulls' sides to their tops, 6 to 17 cm, and crossed themselves 180 times (#223 route). Left
    out, the hem rests on the hull and the run's contact breaks it there."""
    if clear is None:
        from tools.characters import garments
        clear = garments.THICKNESS_M
    short = np.zeros(len(points), bool)
    for equations in planes:
        short |= (points @ equations[:, :3].T + equations[:, 3]).max(axis=1) < clear
    return kept_opened(~short[faces].any(axis=1), points, faces, closing)


def clear_of_floor(points, faces, floor, *, height=HEM_FLOOR_M, closing=CLOSING_M):
    """Which faces lie wholly `height` or more over the `floor` (the skin's lowest, the shoes' soles), opened at the
    cloth's scale (`kept_opened`), as `clear_of_shoes`: a hem the run lays on the floor is held there by the floor's
    friction and the shoe rolling over it while the leg walks on, and folds through itself."""
    return kept_opened((points[faces, 1] >= floor + height).all(axis=1), points, faces, closing)


def hemmed_on_shoes(points, faces, planes, floor, clear=None, height=HEM_FLOOR_M):
    """Which faces a lower garment's model keeps over the drawn shoes (`planes`, `shoe_planes`), the one model its
    sheet is made from (`sheets_made`) and its detail drawn from (`sheet_bound.draw`): each leg ended level where it
    first meets its shoe (`under_hems`), every corner `clear` or more over a hull (`in_shoes`) and `height` over the
    `floor` (as `clear_of_shoes`, `clear_of_floor`), and of the pieces that leaves the largest and those the cut did
    not touch (`untouched`). TRELLIS.2 drew c's trousers on the photo's boots: under 8 cm each leg steps some 6 cm
    forward into a short tube round her forefoot, 0 to 7 cm up and wholly inside the boot (23,322 points inside a
    hull or within 3 mm of it), and the leg's front wall over it lies inside the boot's shaft and the hull's instep up
    to the boot's top (17.5 cm). Cut only from her sheet, the shell round the model and that tube lost an 80 to 110
    degree notch in front of each leg from 4 to 16 cm while its sides hung beside the boot to 4 cm, the drawn tube and
    front wall stayed inside the boots with no sheet to carry them, and the boots showed through ragged hems (#223).
    Cut here the leg comes straight down over the shaft to a level hem resting on the boot's top, as her photo wears
    it (her hems 17.0 to 18.1 cm over the floor all round, rims 0.40 and 0.42 m; 0.78 and 0.80 m notched): (bool per
    face)."""
    if not len(planes):
        return np.ones(len(faces), bool)
    inside = in_shoes(points, planes, clear)
    short = inside.any(axis=1) | (points[:, 1] < floor + height) | under_hems(points, planes, inside, floor)
    return untouched(~short[faces].any(axis=1), faces, len(points))


def in_shoes(points, planes, clear=None):
    """Which points lie inside each shoe hull or within `clear` of it (garments.THICKNESS_M by default): (points x
    hulls bool)."""
    if clear is None:
        from tools.characters import garments
        clear = garments.THICKNESS_M
    return np.stack([(points @ equations[:, :3].T + equations[:, 3]).max(axis=1) < clear for equations in planes],
                    axis=1).reshape(len(points), len(planes))


def under_hems(points, planes, inside, floor, step=SHOE_READ_STEP_M):
    """Which points lie under their leg's hem: each shoe's hem the highest point `inside` it (`in_shoes`), each point
    under the highest hem going to the shoe it lies nearest across (each hull's plane distance read at its x and z
    every `step` from the `floor` up to that hem, the least of them). A leg cut only where it lies in the hull kept
    its sides and back hanging beside the boot (c's 4 to 10 cm under a front cut at 17)."""
    hems = np.max(np.where(inside, points[:, 1:2], -np.inf), axis=0, initial=-np.inf)
    low = np.flatnonzero(points[:, 1] < hems.max()) if np.isfinite(hems.max()) else np.zeros(0, int)
    across = np.full((len(low), len(planes)), np.inf)
    for height in np.arange(floor, hems.max(), step) if len(low) else ():
        probes = np.c_[points[low, 0], np.full(len(low), height), points[low, 2]]
        across = np.minimum(across, np.stack([(probes @ equations[:, :3].T + equations[:, 3]).max(axis=1)
                                              for equations in planes], axis=1))
    under = np.zeros(len(points), bool)
    under[low] = points[low, 1] < hems[np.argmin(across, axis=1)]
    return under


def untouched(kept, faces, count):
    """`kept` (per face) less the pieces it leaves (edge-joined, `cloth_mesh.pieces_of`) that met a dropped face, the
    largest piece kept whatever: a strip cut off by a hull or a hem (c's forefoot tube's outer wall past the toe)
    hangs on nothing."""
    if kept.all():
        return kept
    pieces = np.full(len(faces), -1)
    pieces[kept] = cloth_mesh.pieces_of(faces[kept], count)
    cut = np.zeros(count, bool)
    cut[faces[~kept]] = True
    touched = np.unique(pieces[kept & cut[faces].any(axis=1)])
    largest = np.argmax(np.bincount(pieces[kept]))
    return kept & ~(np.isin(pieces, touched) & (pieces != largest))


def kept_part(points, faces, kept):
    """The mesh's `kept` faces on their own points: (points, faces, each kept point's index in `points`)."""
    used, local = np.unique(faces[kept], return_inverse=True)
    return points[used], local.reshape(-1, 3), used


def legs_let_down(points, faces, whole, body, skin, joints, names):
    """A lower garment's model hemmed on the shoes (`points`, `faces`: `hemmed_on_shoes`' kept part) with each leg let
    down to where its uncut model (`whole`) wears its hem (worn.hem_target, the shod skin its sole) raised to where the
    leg goes round its drawn shoe (worn.hems_over_shoes on the leg's convex girth), the length put in evenly from the
    hip to over the knee and everything under moved down whole (worn.legs_lengthened, as the fit's sim): the same on
    the model the sheet is made from (`sheets_made`) and the one drawn (`sheet_bound.draw`). Cut level at the boots'
    top (17.6 and 18.1 cm), c's trousers had no cloth over the shaft and no spare length: as the knee bent in the walk
    the run carried each hem 6.2 and 6.7 cm up the shin and her skin showed over the boot in 225 and 190 of 299 frames
    (#223 12-17); let down, the hems stand at 12.0 and 12.4 cm round the shafts. (points, {"hem_target_m", "least_m",
    "hems": {side: [lowest over the floor before, after]}}); unchanged without drawn shoes."""
    targets = worn.hem_target(skin, whole, skin, joints, names)
    raised, least = worn.hems_over_shoes(targets, points, faces, body, names, hull=True)
    if not least:
        return points, {}
    moved, hems = worn.legs_lengthened(points, skin, body["weights"], joints, names, raised)
    return moved, {"hem_target_m": {side: round(float(value), 4) for side, value in raised.items()}, "least_m": least,
                   "hems": hems}


def legs_parted(model, skin, skin_faces, limbs, half=LEGS_PARTED_M, edge=worn.SHELL_VOXEL_M):
    """Which places lie between the legs of a pair of trousers (places -> bool, for worn.closed_shell's `parted`):
    within `half` of the middle between the two legs' skins, where the nearest skin of all is a leg's, under the
    lowest place the legs come nearer each other than twice `half` and `edge` (where the thighs touch, the man's from
    10 cm under his crotch: parted there, the walls lay inside the skin, were cut off with it (`outside`) and opened
    the crotch's front and back); None on a body without two legs or a model that is no pair of trousers (its hems,
    HEM_BAND_M over its lowest point, within HEMS_APART_M of that middle: a skirt's or a coat's hem crosses it). The
    skin is read split to `edge` (the thighs' faces are some 1.5 cm across, the gap between them 2.7 cm). A pair of
    trousers' legs lie side by side between the thighs, each round its own leg; the shell's closing joins any two
    walls nearer than twice its reach and closing, and so joined them."""
    read = legs_middle(skin, skin_faces, limbs, edge)
    if read is None:
        return None
    apart, legs, places = read
    whole = cKDTree(places)
    hems = model[model[:, 1] < model[:, 1].min() + HEM_BAND_M]
    if apart(hems)[0].min() < 2 * HEMS_APART_M:
        return None
    touching = cKDTree(legs[1]).query(legs[0], distance_upper_bound=2 * (half + edge), workers=-1)[0] < np.inf
    crotch = legs[0][touching, 1].min() if touching.any() else np.inf

    def parted(at):
        off, leg = apart(at)
        return (off < 2 * half) & (at[:, 1] < crotch) & (leg <= whole.query(at, workers=-1)[0] + 1e-9)
    return parted


def hood_parted(model, model_faces, skin, skin_faces, skin_weights, posed, names, start=HOOD_PART_FROM_M,
                width=HOOD_PART_WIDTH_M, top=HOOD_PART_TOP_M, reach=HOOD_PART_REACH_M):
    """Which places part a hooded garment's hood from its own back and shoulders (places -> bool, for
    worn.closed_shell's `parted`), its hood (per model point) and the shoulder cloth laid under it (`hood_mantle`):
    a layer `start` to `start` and `width` off the model's points that are not its hood (the hood: worn.hood_band's
    points lying over the garment's own body, worn.over_own), on their outer side (further off the skin than the
    nearest of them), within `reach` of the hood's points, and as far over the mantle's skin as over the mantle,
    under `top` over the Neck1 joint (the neckline's seam); None on a model with no hood. TRELLIS.2 fuses the hood's
    foot onto the back 3 to 10 mm over it, so the shell closed round both was one solid from the neck out to the
    hood's outside: b's hoodie's sheet held no cloth nearer his neck's axis than 11.4 to 17.5 cm, his jacket's 13.3
    to 20.1 (#223 12-17). Parted there (as `legs_parted` parts a pair of trousers' legs), the back's outer face runs
    up to the neckline and the hood hangs over it as a free lip; the hood's points nearer the back than `start` lie on
    the back. Parted from the model's own back alone, his back's cloth came to 7.9 cm off the axis, but over his
    shoulders the hood's foot lies on the skin with no cloth of the model under it, and his hoodie stood 16 to 17 cm
    off the axis there, his jacket 19 to 20 (#223 12-18): the shoulder cloth under the hood is the mantle's, parted
    from the hood by the skin's height over it (parted by the distance to the model's points alone, which lie 0 to
    3 cm off the skin in the fused foot, the gap over the mantle came in patches, each its own small outer side,
    and was given to the inner side). Over the mantle a place parts only `start` or more off the model's own points
    that are not its hood: parted by the skin's height alone, the parting ran through b's hoodie's own shoulder top,
    which stands 2.7 cm off his bare skin at his right (the mantle laid at 1.8 cm), and his sheet held a 12 cm hole
    and 6 self-crossings there (#223 12-18)."""
    band = worn.hood_band(model, posed, names)
    hood = worn.over_own(model, model_faces, skin, skin_faces, band) if band.any() else band
    if not hood.any() or hood.all():
        return None
    neck = posed[names.index("Neck1")][:3, 3]
    mantle, room, laid_on = hood_mantle(model, hood, skin, skin_faces, skin_weights, posed, names, top)
    back = model[~hood]
    to_hood, to_back = cKDTree(model[hood]), cKDTree(back)
    back_off = worn.signed_off(back, skin, skin_faces)[0]
    tree, normals = worn.skin_lookup(skin, skin_faces)

    def parted(at):
        found = np.zeros(len(at), bool)
        low = np.flatnonzero(at[:, 1] < neck[1] + top)
        near = low[np.isfinite(to_hood.query(at[low], distance_upper_bound=reach, workers=-1)[0])]
        off, nearest = to_back.query(at[near], distance_upper_bound=start + width, workers=-1)
        layer = (off >= start) & np.isfinite(off)
        near, nearest = near[layer], nearest[layer]
        found[near] = worn.signed_off(at[near], skin, skin_faces)[0] > back_off[nearest]
        foot = tree.query(at[low], workers=-1)[1]
        height = np.einsum("ij,ij->i", at[low] - skin[foot], normals[foot]) - room
        clear = to_back.query(at[low], distance_upper_bound=start, workers=-1)[0] >= start
        found[low] |= laid_on[foot] & (height >= start) & (height <= start + width) & clear
        return found
    return parted, hood, mantle


def hood_mantle(model, hood, skin, skin_faces, skin_weights, posed, names, top=HOOD_PART_TOP_M,
                reach=HOOD_PART_REACH_M, edge=worn.SHELL_VOXEL_M):
    """The shoulder cloth a hooded garment's model leaves out under its hood, as a layer of its own: the yoke's skin
    (`skin_weights` on worn.YOKE_BONES over half) in the hood's band (worn.hood_band) under `top` over the Neck1
    joint with the hood (`hood`, per model point) within the garment's room and `reach` over it, or no model point
    within its room and a shell's reach, split to `edge` and laid out along the skin's normals by that room (the
    median height off the skin of the model's other points in the band, at least worn.CLEAR_M): ((points, faces),
    room, which skin points it lies on). A hoodie's back and shoulders run up under its hood to the neckline;
    TRELLIS.2 draws the hood's foot down onto b's shoulders in their place, its wall under the hood 13 mm inside the
    skin to 10 mm out, and leaves his neck's sides bare 4 to 5 cm out (#223 12-18), so the shell closed round his model
    had no cloth there but the hood's outside. The yoke, not the trunk: the sides of his neck are his shoulder bones'
    (at 75 to 90 degrees round it)."""
    own = ~hood & worn.hood_band(model, posed, names)
    room = max(float(np.median(worn.signed_off(model[own], skin, skin_faces)[0])) if own.any() else 0.0, worn.CLEAR_M)
    neck = posed[names.index("Neck1")][:3, 3]
    bare = cKDTree(model).query(skin, distance_upper_bound=room + worn.SHELL_REACH_M, workers=-1)[0] > (
        room + worn.SHELL_REACH_M)
    hooded = np.isfinite(cKDTree(model[hood]).query(skin, distance_upper_bound=room + reach, workers=-1)[0])
    yoke = skin_weights[:, [names.index(bone) for bone in worn.YOKE_BONES if bone in names]].sum(axis=1) > 0.5
    laid_on = (worn.hood_band(skin, posed, names) & (skin[:, 1] < neck[1] + top) & yoke & (bare | hooded))
    used, local = np.unique(skin_faces[laid_on[skin_faces].all(axis=1)], return_inverse=True)
    if not len(used):
        return (np.zeros((0, 3)), np.zeros((0, 3), np.int64)), room, laid_on
    laid = skin[used] + worn.skin_normals(skin, skin_faces)[used] * room
    points, faces = trimesh.remesh.subdivide_to_size(laid, local.reshape(-1, 3), edge)
    return (points, faces), room, laid_on


def legs_middle(skin, skin_faces, limbs, edge=worn.SHELL_VOXEL_M):
    """The middle between the body's two legs, read on its skin split to `edge`: (apart, legs, places), `apart`
    giving each place's distance to that middle twice over (its two legs' distances' difference) and its nearer leg's
    distance, `legs` the two legs' skin places, `places` all of them; None on a body without two legs."""
    places, _ = trimesh.remesh.subdivide_to_size(skin, skin_faces, edge)
    kinds = limbs[cKDTree(skin).query(places, workers=-1)[1]]
    legs = [places[kinds == f"{side}leg"] for side in ("Left", "Right")]
    if not all(len(leg) for leg in legs):
        return None
    trees = [cKDTree(leg) for leg in legs]

    def apart(at):
        """Each place's distance to the middle between the legs, twice over, and its nearer leg's distance."""
        to_left, to_right = (tree.query(at, workers=-1)[0] for tree in trees)
        return np.abs(to_left - to_right), np.minimum(to_left, to_right)
    return apart, legs, places


def crotch_closed(points, faces, middle, reach=CROTCH_SLOT_M):
    """A pair of trousers' outer side (thinned cloth wound one way, worn.side_cloth's `closed`) with each rim lying wholly within `reach` of
    the middle between the legs (`middle`, legs_middle's read) closed by a strip zipped between its two lips
    (`zipped`): the slot the outer side leaves under the crotch, where the shell's wall over the crotch faces the
    thighs' inner sides and is read as its inner side. Trousers are closed there (their crotch seam); a waist rim
    runs round the body and the hems lie off the middle, so neither is touched: (points, faces)."""
    if middle is None:
        return points, faces
    apart = middle[0]
    added = [zipped(points, loop) for loop in cloth_mesh.rims(faces)
             if len(loop) >= 4 and (apart(points[loop])[0] / 2.0 < reach).all()]
    added = [strip for strip in added if len(strip)]
    if not added:
        return points, faces
    return points, np.concatenate([faces, *added])


def zipped(points, loop):
    """Faces closing a long, narrow rim (`loop`, walked as its faces wind) by a strip between its two lips: the loop
    split at its two ends along its longest spread, each step taking the shorter of the two next diagonals, each face
    wound against the rim's own faces (as cloth_mesh.holes_closed's fan): (faces x 3)."""
    ring = points[loop]
    axis = np.linalg.svd(ring - ring.mean(axis=0), full_matrices=False)[2][0]
    along = (ring - ring.mean(axis=0)) @ axis
    first, last = int(np.argmin(along)), int(np.argmax(along))
    order = np.roll(np.asarray(loop), -first)
    split = (last - first) % len(loop)
    one, other = order[:split + 1], np.concatenate([order[split:], order[:1]])[::-1]
    made, here, there = [], 0, 0
    while here < len(one) - 1 or there < len(other) - 1:
        ahead = here < len(one) - 1 and (there == len(other) - 1 or np.linalg.norm(
            points[one[here + 1]] - points[other[there]]) <= np.linalg.norm(points[one[here]] - points[other[there + 1]]))
        if ahead:
            made.append([one[here + 1], one[here], other[there]])
            here += 1
        else:
            made.append([other[there], other[there + 1], one[here]])
            there += 1
    made = np.asarray(made, int).reshape(-1, 3)
    return made[(made[:, 0] != made[:, 1]) & (made[:, 1] != made[:, 2]) & (made[:, 0] != made[:, 2])]


def skin_near(model, model_faces, skin, skin_faces, depth=COVER_DEPTH_M, edge=worn.SHELL_VOXEL_M):
    """The skin's faces within `depth` of the garment's model, split to `edge` (the shell's grid): the body's faces at
    the waist are some 1.5 cm across, and read whole the covered skin's edge stepped by a face, the sheet's waist rim
    toothed 6 cm up and down (1.29 m round a 0.93 m waist, 2026-12-02): (points, faces)."""
    samples = np.concatenate([model, model[model_faces].mean(axis=1)])
    centres = skin[skin_faces].mean(axis=1)
    near = cKDTree(samples).query(centres, distance_upper_bound=depth, workers=-1)[0] <= depth
    return trimesh.remesh.subdivide_to_size(skin, skin_faces[near], edge)


def covered_skin(model, model_faces, skin, skin_faces, depth=COVER_DEPTH_M, along=COVER_ALONG, shoes=()):
    """The skin the garment's model lies under (each skin face whose inward ray meets the model within `depth`, the
    model's face there lying along it, `along`), as its own (points, faces); none inside a drawn shoe's hull (`shoes`,
    `shoe_planes`: each corner garments.THICKNESS_M over one), which the shoe covers, never the garment (c's shod feet
    under her trousers: their closed shell was made round the boots' insides and cut off there, `clear_of_shoes`,
    #223). TRELLIS.2 draws a garment on the photo's
    person, whose flesh it presses in: the man's trousers' waist lay 13 mm (median, to 35 mm) inside the rigid body's
    skin, out of reach of the run's contact (3 mm margin), so the waistband had nothing under it and fell through the
    pelvis past the hips to the floor (gf/clean c008, 2026-12-02)."""
    mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    centres, normals = mesh.triangles_center, mesh.face_normals
    garment = trimesh.Trimesh(model, model_faces, process=False)
    places, rays, met = garment.ray.intersects_location(centres, -normals, multiple_hits=False)
    close = np.linalg.norm(places - centres[rays], axis=1) <= depth
    lying = np.abs(np.einsum("ij,ij->i", garment.face_normals[met], normals[rays])) > along
    shod = (in_shoes(skin, shoes).any(axis=1)[skin_faces[rays]].any(axis=1) if len(shoes)
            else np.zeros(len(rays), bool))
    used, local = np.unique(skin_faces[rays[close & lying & ~shod]], return_inverse=True)
    return skin[used], local.reshape(-1, 3)


def over_hems(patch, model, skin, limbs):
    """The covered skin (`patch`, `covered_skin`'s) less its faces with a point under its leg's hem (the lowest model
    point whose nearest skin is that leg's; `limbs` each skin point's). b's trousers, hemmed level on his shoes at
    14.2 cm (`hemmed_on_shoes`), lie inside his ankles, and their patch reached on to 13.7 cm: the shell round it
    wrapped under the hem and up inside the leg, its sheet a 4 cm flap with its rim inside the left leg (0.73 m round
    against the right's 0.43; under the hem cut off, 0.45)."""
    points, faces = patch
    if not len(points):
        return patch
    model_limbs = limbs[cKDTree(skin).query(model, workers=-1)[1]]
    patch_limbs = limbs[cKDTree(skin).query(points, workers=-1)[1]]
    under = np.zeros(len(points), bool)
    for leg in ("Leftleg", "Rightleg"):
        if (model_limbs == leg).any():
            under |= (patch_limbs == leg) & (points[:, 1] < model[model_limbs == leg, 1].min())
    used, local = np.unique(faces[~under[faces].any(axis=1)], return_inverse=True)
    return points[used], local.reshape(-1, 3)


def outside(points, faces, skin, skin_faces, patch, reach=COVER_DEPTH_M):
    """Which faces lie outside the skin (each corner on the outer side of the whole skin at its nearest point) or
    further than `reach` from the covered `patch` (its points): the closed shell round a model drawn inside the skin
    and the room over it ends across that room, and kept, its rim curled back into the body (a waistband drawn 15 mm
    in, a quarter of the sheet's points inside the skin). Judged against the patch's own edge normals, the shell
    beside the calves' patches was taken for inside and cut into holes (2026-12-02)."""
    if not len(patch):
        return np.ones(len(faces), bool)
    nearest = cKDTree(skin).query(points, workers=-1)[1]
    side = np.einsum("ij,ij->i", points - skin[nearest], worn.skin_normals(skin, skin_faces)[nearest])
    far = cKDTree(patch).query(points, distance_upper_bound=reach, workers=-1)[0] > reach
    return ((side > 0.0) | far)[faces].all(axis=1)


def joined(meshes):
    """Meshes as one (points, faces), numbered one after the other."""
    points, faces, count = [], [], 0
    for mesh_points, mesh_faces in meshes:
        points.append(mesh_points)
        faces.append(mesh_faces + count)
        count += len(mesh_points)
    return np.concatenate(points), np.concatenate(faces)


def over_model(shell, shell_faces, model, model_faces, skin, skin_faces, covered=None):
    """Which shell faces the outer garment's model lies under: a ray in toward the body (against the skin's normal at
    the skin point nearest the face) meets the model before the body (the shell round its own wall, or round a sheet
    under it bulging past it; past its hem, cuffs and neck, across its front opening and round a cord hanging in it,
    the ray meets only the sheets under it and the body), or meets the `covered` skin (points, faces: the skin the
    model is drawn inside, `covered_skin`) as soon as the body: TRELLIS.2 drew a's jeans' crotch inside her body
    (99.6% of its 9965 crotch points, 5 to 24 mm in), every ray there met the body first, and the sheet was left open
    across the crotch (a 1.9 m opening from the fly to the seat; #223 bind round 4)."""
    centres = trimesh.Trimesh(shell, shell_faces, process=False).triangles_center
    inward = -worn.skin_normals(skin, skin_faces)[cKDTree(skin).query(centres, workers=-1)[1]]
    first = []
    meshes = [(model, model_faces), (skin, skin_faces)] + ([covered] if covered is not None and len(covered[0]) else [])
    for points, faces in meshes:
        places, rays, _ = trimesh.Trimesh(points, faces, process=False).ray.intersects_location(
            centres, inward, multiple_hits=False)
        found = np.full(len(shell_faces), np.inf)
        found[rays] = np.linalg.norm(places - centres[rays], axis=1)
        first.append(found)
    over = first[0] < first[1]
    if len(first) > 2:  # the covered skin is the body's own surface split finer: met where the body is
        over |= np.isfinite(first[2]) & (first[2] <= first[1] + COVER_TIE_M)
    return over


def covered_limbs(centres, inward, skin, skin_faces, skin_limbs, reach=SHEET_RAY_M):
    """The limb each face covers: the limb of the skin its inward ray (`inward`) meets within `reach`, its nearest
    skin point's where it meets none. A sleeve's underside beside the trunk is nearer the trunk than its own arm."""
    limbs = skin_limbs[cKDTree(skin).query(centres, workers=-1)[1]]
    places, rays, triangles = trimesh.Trimesh(skin, skin_faces, process=False).ray.intersects_location(
        centres, inward, multiple_hits=False)
    near = np.linalg.norm(places - centres[rays], axis=1) <= reach
    limbs[rays[near]] = skin_limbs[skin_faces[triangles[near], 0]]
    return limbs


def outermost(shell, shell_faces, skin, skin_faces, skin_limbs, layer=None, reach=OUTERMOST_REACH_M,
              start=OUTERMOST_START_M):
    """Which shell faces nothing of the shell lies over: a ray out along each face's normal from `start` off it meets
    no face of the `layer` faces (every face when None) over the same limb (`covered_limbs`) within `reach` (the shell
    round an outer garment and the sheet bulging past it has a face on the outer model under the bulge; a sleeve over
    the trunk's side is no layer over it). A shell parted between the legs (`legs_parted`) gives its outer side
    (worn.outer_side) alone as `layer`: inside the other leg its inner side faces the thigh, its inward ray crosses
    the legs' gap and reads the leg it faces as its limb, so a pair of trousers' inner walls were each read as under
    the other leg's skin (#223 rise). Every other shell gives none: read against its outer side alone, the inner side
    of the man's hoodie's cuff was no layer over the sleeve under it, 2102 more faces were kept there and his hoodie's
    sheet crossed itself twice with a hole (#223 legs)."""
    mesh = trimesh.Trimesh(shell, shell_faces, process=False)
    centres, normals = mesh.triangles_center, mesh.face_normals
    limbs = covered_limbs(centres, -normals, skin, skin_faces, skin_limbs)
    under = np.zeros(len(shell_faces), bool)
    for limb in np.unique(limbs):
        mine = np.flatnonzero(limbs == limb)
        part = trimesh.Trimesh(shell, shell_faces[mine if layer is None else mine[layer[mine]]], process=False)
        origins = centres[mine] + start * normals[mine]
        places, rays, _ = part.ray.intersects_location(origins, normals[mine], multiple_hits=False)
        near = np.linalg.norm(places - origins[rays], axis=1) <= reach - start
        under[mine[rays[near]]] = True
    return ~under


def outer_kept(model, model_faces, under, skin, skin_faces, limbs, closing=CLOSING_M, neck=None, lying=None,
               hood=None):
    """The closed shell round an outer garment's model and every sheet `under` it together (a list of (points,
    faces)), and its faces kept: its outer side against the body as pictured, outermost (`outermost`: where the sheet
    under it bulges past the outer model, never the outer model's face under the bulge), with the outer model under
    it (`over_model`; the rest is the shell round the sheets under it alone, past the outer garment's hem, cuffs and
    neck and across its front opening; a pair of trousers' shell (`legs_parted`) made round the skin its model is
    drawn inside too, `covered_skin`, and kept there outside it, `outside`, as the innermost sheet is: a's jeans'
    crotch, drawn inside her body, was left open; made so round a's puffer, the skin its cuff and collar are drawn
    inside closed its left cuff and the top of its front) or closing it behind the `neck` (its axis's two ends,
    `behind_neck`, never at the turns round it a hood `lying` out over it holds, `under_hood`), small patches given
    to their surroundings (worn.sides_settled), opened at the cloth's scale (`kept_opened`): (shell
    points, kept faces, the faces closing it behind the neck). Every outer garment's model drawn inside the skin is
    over it (`over_model` given the `covered_skin`), the shell made round that skin only for a pair of trousers: a's
    puffer, placed on her new body (#223 puff10: its shoulders 3 to 4.6 cm higher at 12 to 16 cm from her middle),
    lay up to 25 mm inside them under her tee, every ray there met the body first, and its sheet was cut from the
    collar's base out across both shoulders (its front rim 3.78 m for the 3.11 on her earlier body); its yoke slid
    off her shoulders in the lead-in, its top 25 cm down before the walk began. A hooded garment's shell is made round
    its shoulder cloth under the hood too and parted between its hood and its back (`hood`: `hood_parted`'s (parted,
    hood, mantle)), the mantle is model under it for `over_model` and its hood's faces are no layer over its back
    (`hood_faces`), so the back and shoulders are kept under the hood as their own outer face. A parting that opens
    no lip, its inner wall a small patch looking into the body with the kept side all round it (`pockets`), parts
    nothing there (`unpocketed`) and the shell is made again: given to the kept side, b's hoodie's pocket behind his
    neck (908 faces, 50 cm2, its walls 3 to 10 mm apart) folded his sheet onto itself and its remesh crossed itself 5
    times there; left out, his sheet held two holes (#223 12-19)."""
    shell, shell_faces, side, kept = outer_verdict(model, model_faces, under, skin, skin_faces, limbs, closing, hood)
    if hood is not None:
        pocket = pockets(kept, shell, shell_faces, skin, skin_faces)
        if pocket.any():
            hood = (unpocketed(hood[0], shell[shell_faces[pocket]].mean(axis=1)), *hood[1:])
            shell, shell_faces, side, kept = outer_verdict(model, model_faces, under, skin, skin_faces, limbs,
                                                           closing, hood)
    band = np.zeros(len(shell_faces), bool) if neck is None else behind_neck(kept, side, shell, shell_faces, model,
                                                                              *neck)
    if neck is not None and lying is not None and len(lying):
        hooded = under_hood(shell, shell_faces, lying, *neck)
        band &= ~hooded
        kept &= ~(hooded & over_top(shell, shell_faces, model, neck[0]))
        kept &= ~in_hood(shell, shell_faces, lying, neck[0])
    kept = kept_opened(worn.sides_settled(kept | band, shell_faces, shell), shell, shell_faces, closing)
    return shell, shell_faces[kept], shell_faces[band & kept]


def outer_verdict(model, model_faces, under, skin, skin_faces, limbs, closing=CLOSING_M, hood=None):
    """`outer_kept`'s closed shell and its verdict before the neck: (shell points, shell faces, its outer side's
    outermost faces, the kept faces among them)."""
    parted = legs_parted(model, skin, skin_faces, limbs)
    drawn_in = covered_skin(model, model_faces, *skin_near(model, model_faces, skin, skin_faces))
    covered = (np.zeros((0, 3)), np.zeros((0, 3), np.int64)) if parted is None else drawn_in
    mantle = [] if hood is None else [hood[2]]
    shell, shell_faces = worn.closed_shell(*joined([(model, model_faces), *under, covered, *mantle]), closing=closing,
                                           parted=parted if hood is None else hood[0])
    outer, _ = worn.outer_side(shell, shell_faces, [skin], skin_faces)
    layer = None if parted is None else outer
    if hood is not None:
        layer = ~hood_faces(shell, shell_faces, np.concatenate([model, hood[2][0]]),
                            np.concatenate([hood[1], np.zeros(len(hood[2][0]), bool)]))
    side = outer & outermost(shell, shell_faces, skin, skin_faces, limbs, layer)
    kept = side & over_model(shell, shell_faces, *joined([(model, model_faces), *mantle]), skin, skin_faces,
                             drawn_in) & outside(
        shell, shell_faces, skin, skin_faces, covered[0])
    return shell, shell_faces, side, kept


def pockets(kept, shell, shell_faces, skin, skin_faces, least=worn.SIDE_LEAST_M2):
    """Which faces of the closed shell are a pocket's inner wall: a patch of the faces not `kept` under `least`
    (worn.sides_settled gives it to the kept side) whose area looks into the body (worn.facing against the skin's
    normals, summed over it)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    pairs = worn.face_adjacency_pairs(shell_faces)
    alike = pairs[kept[pairs[:, 0]] == kept[pairs[:, 1]]]
    graph = coo_matrix((np.ones(len(alike)), (alike[:, 0], alike[:, 1])), shape=(len(shell_faces),) * 2)
    patch = connected_components(graph, directed=False)[1]
    area = cloth_mesh.areas(shell, shell_faces)
    look = worn.facing(shell, shell_faces, skin, worn.skin_normals(skin, skin_faces)) * area
    small = np.bincount(patch, weights=area) < least
    inward = np.bincount(patch, weights=look) < 0.0
    return ~kept & small[patch] & inward[patch]


def unpocketed(parted, walls, reach=HOOD_PART_FROM_M):
    """`parted` (places -> bool) withheld within `reach` of a pocket's inner wall (`walls`, its faces' middles): the
    shell stands HOOD_PART_FROM_M off the parting layer, so the layer under the wall lies within it."""
    tree = cKDTree(walls)

    def withheld(at):
        return parted(at) & ~np.isfinite(tree.query(at, distance_upper_bound=reach, workers=-1)[0])
    return withheld


def hood_faces(shell, shell_faces, model, hood):
    """Which shell faces are a hood's: their middle's nearest model point is the hood's (`hood`, per model point,
    `hood_parted`)."""
    return hood[cKDTree(model).query(shell[shell_faces].mean(axis=1), workers=-1)[1]]


def round_neck(points, low, high):
    """Each point's place round the neck's axis (`low` to `high`, carried on past either end, read level): its
    distance from it across, its turn round it (degrees from +x toward +z) and whether it lies behind it (-z, the
    body's back)."""
    share = (points[:, 1] - low[1]) / (high[1] - low[1])
    off = points - (low + share[:, None] * (high - low))
    return np.hypot(off[:, 0], off[:, 2]), np.degrees(np.arctan2(off[:, 2], off[:, 0])), off[:, 2] < 0.0


def behind_neck(kept, side, shell, shell_faces, model, low, high, reach=NECK_REACH_M, step=NECK_STEP_DEG):
    """Which shell faces close an outer garment behind the neck (its axis `low` to `high`) where it is open: when its
    model reaches round the neck on both sides behind it (within `reach` of the axis) and its `kept` faces there
    leave a `step` round the neck with none, the outer side's outermost faces (`side`) behind the neck within `reach`
    at the heights its model holds there. A garment round the neck is never open behind it, but TRELLIS.2 leaves
    c's scarf so (#223 scarf): its model behind her neck a sliver 4 cm tall, none of it over 60 degrees and the rest
    drawn in the coat collar's room, so its sheet held nothing behind the neck, hung from the collar's top over both
    shoulders and slid forward off her whole in every walk (its neck part from 1.31 m to 0.01 to 0.77 m)."""
    across, turn, back = round_neck(model, low, high)
    mine = back & (across <= reach)
    if not ((model[mine, 0] < low[0]).any() and (model[mine, 0] > low[0]).any()):
        return np.zeros(len(shell_faces), bool)
    centres = shell[shell_faces].mean(axis=1)
    around, turns, behind = round_neck(centres, low, high)
    there = behind & (around <= reach)
    held = np.unique(np.floor((turns[kept & there] + 180.0) / step).astype(int))
    if len(held) >= int(np.ceil(180.0 / step)):
        return np.zeros(len(shell_faces), bool)
    heights = model[mine, 1]
    return side & there & (centres[:, 1] >= heights.min()) & (centres[:, 1] <= heights.max())


def under_hood(shell, shell_faces, lying, low, high, step=NECK_STEP_DEG):
    """Which shell faces lie behind the neck (its axis `low` to `high`) at a turn round it (in `step`s) that a hood's
    points `lying` out over the garment hold: there the hood is the outermost cloth, and a garment closed behind the
    neck under it would be made over it."""
    _, turns, behind = round_neck(lying, low, high)
    held = np.unique(np.floor((turns[behind] + 180.0) / step).astype(int))
    _, face_turns, face_behind = round_neck(shell[shell_faces].mean(axis=1), low, high)
    return face_behind & np.isin(np.floor((face_turns + 180.0) / step).astype(int), held)


def over_top(shell, shell_faces, model, neck, under=worn.SHELL_VOXEL_M):
    """Which shell faces stand over the outer garment's top edge round the `neck` joint (worn.top_edge of its
    `model`, its collar as the model stands it) less `under`, within worn.HOOD_HALF_M of the neck's axis: the sheet under it rising out
    of its collar there (a hood coming up out of a jacket's collar to fold over it), never the outer garment, which
    ends at its top edge (#223 sheets, 12-16: made over b's hood's foot standing past his jacket's top, his jacket's
    sheet climbed over it to where the hood lies out over the jacket and crossed his hoodie's sheet 312 times along
    that line; ended at the top edge, 156 times where the shell rounds over the hood's foot within its grid step
    under it, at the shell's own rise over it 7 mm and a step, 312; a grid step under it, none)."""
    centres = shell[shell_faces].mean(axis=1)
    _, height, radius = worn.around_neck(centres, neck)
    return (radius < worn.HOOD_HALF_M) & (height > worn.top_edge(model, centres, neck) - under)


def in_hood(shell, shell_faces, lying, neck, under=worn.SHELL_VOXEL_M):
    """Which shell faces lie in the room of a hood's points `lying` out over the garment: at a turn round the `neck`
    joint (worn.FOLD_STEP_DEG steps and a step either side) where they lie, over the lowest of them (the hood's foot)
    less `under` and no farther off the neck's axis than the farthest. The hood comes up out of the garment and lies
    out over it from its foot, so the garment ends under it there and its collar stands inside the hood, never
    through it (#223 12-18: with b's jacket's collar standing to 12 cm over the joint, its sheet ended at the
    collar's top, `over_top`, and his hood laid out from its fold less 2 cm crossed it 462 times round its foot, at
    -1 to 1 cm behind his neck and 2 to 7 cm at its sides)."""
    count = int(round(360.0 / worn.FOLD_STEP_DEG))
    angle, height, radius = worn.around_neck(lying, neck)
    slot = np.round((angle + 180.0) / worn.FOLD_STEP_DEG).astype(int) % count
    foot, reach = np.full(count, np.inf), np.full(count, -np.inf)
    np.minimum.at(foot, slot, height)
    np.maximum.at(reach, slot, radius)
    foot = np.min([np.roll(foot, shift) for shift in (-1, 0, 1)], axis=0)
    reach = np.max([np.roll(reach, shift) for shift in (-1, 0, 1)], axis=0)
    angle, height, radius = worn.around_neck(shell[shell_faces].mean(axis=1), neck)
    slot = np.round((angle + 180.0) / worn.FOLD_STEP_DEG).astype(int) % count
    return (height > foot[slot] - under) & (radius <= reach[slot])


def body_under(under, model, model_faces, skin, skin_faces, hoods, neck, overs=None):
    """The sheets `under` an outer garment (their (points, faces)) less the faces of a hood lying out over its
    `model` (each sheet's hood band in `hoods`, None for a garment with no hood; worn.lying_over, its neighbours'
    vote, over the hood's own fold round the `neck` joint, worn.over_collar): the hood is its hoodie's own sheet, lying
    over this garment, whose sheet is made over the hoodie's body alone (#223 layer, 12-16: made over the hood the
    man's jacket's sheet stood 7 to 11 cm off his shoulders where its model stands 2.4 to 3.3 cm): ([(points, faces)],
    the lying points and every corner of a face left out with them; `overs`, `hoods_lying`'s, read when not given).
    The sheet is made over none of the faces left out, so the hood's room (`in_hood`) reaches every corner of them, never only the lying points: b's hood, worn in
    from an under run whose holds rode his trunk, lay out over his jacket to 20.3 cm off his neck's axis behind it
    while the faces joining it to his hoodie's back under its foot reached 21.3 cm, and his jacket's sheet, kept from
    20.6 cm out, crossed them 3 times 2 cm under his neck joint (#223 12-18 b7)."""
    kept, lying = [], [np.zeros((0, 3))]
    if overs is None:
        overs = hoods_lying(under, model, model_faces, skin, skin_faces, hoods, neck)
    for (points, faces), over in zip(under, overs):
        left_out = over[faces].any(axis=1)
        used, local = np.unique(faces[~left_out], return_inverse=True)
        kept.append((points[used], local.reshape(-1, 3)))
        lying.append(points[np.unique(faces[left_out])])
    return kept, np.concatenate(lying)


def hoods_lying(under, model, model_faces, skin, skin_faces, hoods, neck):
    """Each sheet `under` an outer garment's `model` (their (points, faces)): which of its points lie out over that
    model as its hood (worn.lying_over of its hood band in `hoods` round the `neck` joint; none for a garment with no
    hood, None in `hoods`)."""
    return [np.zeros(len(points), bool) if hood is None
            else worn.lying_over(points, faces, model, model_faces, skin, skin_faces, hood, neck)
            for (points, faces), hood in zip(under, hoods)]


def hood_held(held, start, rest, lying, skin, skin_weights, names, parents):
    """A hooded garment's hold (`held`: its (weights, tether[, sinks]) or None) with its hood's points `lying` out over
    the garment worn over it held too, as that garment holds the hood out in life: as `waist_held`, each kept within
    its start's distance from its rest place and BAND_SLACK_M of that place as the body moves, carried by the trunk
    alone (`trunk_held`). The garments under the outermost run through the lead-in without it (route's under run): b's
    hood, laid out over his jacket's model 52 mm (median) by the carry and 53 mm on his undressed sheet, held at its
    hem alone fell in the settle (its top 1.65 to 1.56 m, 37% of it inside the jacket model's inner wall), was worn in
    at 1.8 mm under that model's outer wall, read as lying over it at 29 points of 2004, and his jacket's sheet was made
    over it, 27 mm out (#223 12-20)."""
    nearest = np.asarray(skin_weights, np.float32)[cKDTree(skin).query(rest, workers=-1)[1]]
    weights, tether = ((nearest, np.full(len(rest), np.inf, np.float32)) if held is None
                       else (np.array(held[0], np.float32), np.array(held[1], np.float32)))
    tether[lying] = np.linalg.norm(start[lying] - rest[lying], axis=1) + BAND_SLACK_M
    weights[lying] = trunk_held(nearest, lying, names, parents)[lying]
    return (weights, tether) if held is None else (weights, tether, *held[2:])


def hood_front(points, faces, joints, names, reach=HOOD_FRONT_REACH_M):
    """Which points of a hooded garment's sheet (`points`, `faces`) lie at its hood's front crossing: within `reach` of
    its top opening's rim (`top_opening`, the hood's face opening) in front of the neck's base (worn.HOOD_FRONT_M) and
    under the Neck1 joint, the V where the hood's front edges cross over the chest. A pullover's crossing is stitched
    to its neckline; the sheet is open down the V, the hood's tip on one side and the chest on the other, and its
    drawn model is one surface across it. Held at its hem and its hood's back alone, b's hoodie's tip fell in the
    under run, its points 147 mm (median) from their rest, and the drawing bound across the V tore (its stretch p99.9
    5.1 to 5.4 against the gate's 4.0, #223 12-20)."""
    neck = joints[names.index("Neck1")][:3, 3]
    rim = top_opening(points, faces)
    rim = rim[(points[rim, 2] > neck[2] + worn.HOOD_FRONT_M) & (points[rim, 1] < neck[1])]
    if not len(rim):
        return np.zeros(len(points), bool)
    return np.isfinite(cKDTree(points[rim]).query(points, distance_upper_bound=reach, workers=-1)[0])


def hoods_held(made, overs, skin, skin_weights, names, parents):
    """The sheets `made` so far ([(name, start, rest, faces, held)]) with each one's hood lying out over the garment
    made next (`overs`, `hoods_lying`'s, per sheet) held where it lies (`hood_held`), made here or worn in: run
    without the garment over it it has nothing else to lie on, and run under it the garment does not hold it out.
    b's hood, worn in left free (#223 12-20), stood 13 cm over his jacket's collar at the back and sank down the
    jacket's back through the walk: its top part 3.8 cm (the run's slid stop 3 cm), its lying points 5.2 cm, the
    under-garment's back under the jacket 1.2 cm; nothing of the jacket lies under the hood above its collar."""
    return [(name, start, rest, faces, hood_held(held, start, rest, over, skin, skin_weights, names, parents))
            if over.any() else (name, start, rest, faces, held)
            for (name, start, rest, faces, held), over in zip(made, overs)]


def kept_opened(kept, points, faces, closing=CLOSING_M):
    """The kept faces (`kept`, per face of the closed shell) opened by `closing` along the shell (as worn.closed_field
    closes the shell, at the cloth's scale): a kept face within `closing` of a dropped one, walked over the kept faces
    alone, is dropped, then a dropped kept face within `closing` and a grid step (worn.SHELL_VOXEL_M) of what is left
    given back, so a kept strip narrower than twice `closing` goes and every wider edge stays where it was. The
    remesh folds such a strip: c's coat's kept side held one 3 to 6 mm wide in the crease where its fronts lap, its
    faces' rays out escaping under the top front's edge and those beside them meeting it (5 crossings, #223 r9).
    Only the outer side's own verdict is opened, never the cut against the skin (`sheet_of`'s `outside`): opened
    after it, c's trousers lost 1286 faces of their hems round the shoes and the remesh crossed one at a heel (#223
    r10)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    every = worn.face_adjacency_pairs(faces)
    pairs = every[kept[every[:, 0]] & kept[every[:, 1]]]
    centres = points[faces].mean(axis=1)
    lengths = np.linalg.norm(centres[pairs[:, 0]] - centres[pairs[:, 1]], axis=1)
    graph = coo_matrix((lengths, (pairs[:, 0], pairs[:, 1])), shape=(len(faces),) * 2).tocsr()
    rim = np.zeros(len(faces), bool)
    rim[every[kept[every[:, 0]] & ~kept[every[:, 1]], 0]] = True
    rim[every[kept[every[:, 1]] & ~kept[every[:, 0]], 1]] = True
    if not rim.any():
        return kept
    core = kept & (dijkstra(graph, directed=False, indices=np.flatnonzero(rim), limit=closing, min_only=True)
                   >= closing)
    if not core.any():
        return core
    reach = closing + worn.SHELL_VOXEL_M
    return kept & (dijkstra(graph, directed=False, indices=np.flatnonzero(core), limit=reach, min_only=True)
                   <= reach)


def over_sheet(model, model_faces, under, skin, skin_faces, limbs, closing=CLOSING_M, neck=None, lying=None,
               hood=None):
    """An outer garment's sheet over the sheets `under` it (a hood `lying` out over it left out, `body_under`; its
    model's collar standing as the model stands it, never turned under the hood: worn.over_collar): `outer_kept` made
    into cloth (`worn.side_cloth`), and its model with the faces closing it behind the neck and a hood's mantle
    (`hood`, `hood_parted`) added (its rest lies on them, never on the model drawn inside the sheets under it there,
    nor on the hood over its shoulders): ((points, faces), (model points, model faces))."""
    shell, kept, band = outer_kept(model, model_faces, under, skin, skin_faces, limbs, closing, neck, lying, hood)
    used, local = np.unique(band, return_inverse=True)
    mantle = [] if hood is None else [hood[2]]
    return worn.side_cloth(shell, kept), joined([(model, model_faces), (shell[used], local.reshape(-1, 3)), *mantle])


def crossings_of(sheet, under):
    """A sheet's crossings with itself, and with each sheet under it (edges of either through the other's
    triangles): (self, [with each])."""
    own = pokes.self_crossings(*sheet)
    between = []
    for lower in under:
        both = pokes.self_crossings(*joined([sheet, lower]))
        between.append(both - own - pokes.self_crossings(*lower))
    return own, between


def rims_of(points, faces, bones=()):
    """The sheet's rims: their lengths at least OPENING_M or a bone passing through them (`bones`, `round_bone`: a
    cuff round a wrist) (its openings, longest first), the other ones' count (its holes) and its pieces."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    keys, counts = np.unique(edges, axis=0, return_counts=True)
    single = keys[counts == 1]
    graph = coo_matrix((np.ones(len(single)), (single[:, 0], single[:, 1])), shape=(len(points),) * 2)
    label = connected_components(graph, directed=False)[1][single[:, 0]]
    lengths = np.bincount(label, weights=np.linalg.norm(points[single[:, 0]] - points[single[:, 1]], axis=1))
    loops = np.unique(label)
    lengths = lengths[loops]
    opening = np.array([length >= OPENING_M or round_bone(points, single[label == loop], bones)
                        for loop, length in zip(loops, lengths)], bool)
    return {"openings_m": sorted(np.round(lengths[opening], 2).tolist(), reverse=True),
            "holes": int((~opening).sum()), "pieces": int(len(np.unique(cloth_mesh.pieces_of(
                faces, len(points))))), "nonmanifold_edges": int((counts > 2).sum())}


def round_bone(points, edges, bones):
    """Whether a rim (its `edges`, point index pairs into `points`) goes round a bone: one of the `bones` ((head, tail)
    pairs, `bone_segments`) passes through the fan its edges make with its middle. A hole in the cloth lies over the
    body, every bone under it; a cuff's rim goes round the forearm."""
    if not len(bones):
        return False
    middle = points[np.unique(edges)].mean(axis=0)
    fan = np.concatenate([np.repeat(middle[None], len(edges), axis=0)[:, None], points[edges]], axis=1)
    mesh = trimesh.Trimesh(fan.reshape(-1, 3), np.arange(3 * len(edges)).reshape(-1, 3), process=False)
    heads, tails = (np.asarray([bone[end] for bone in bones], float) for end in (0, 1))
    reach = np.linalg.norm(tails - heads, axis=1)
    heads, tails, reach = heads[reach > 0.0], tails[reach > 0.0], reach[reach > 0.0]
    hits, rays, _ = mesh.ray.intersects_location(heads, (tails - heads) / reach[:, None])
    return bool(len(hits)) and bool((np.linalg.norm(hits - heads[rays], axis=1) <= reach[rays]).any())


def bone_segments(posed, parents, skin, weights):
    """Each bone of the `posed` joints as its (parent joint's place, joint's place) pair (`parents`: each joint's
    parent's index, under 0 for a root), and each end joint's own (a hand's): from it on along its parent's bone to
    the farthest of the `skin` its `weights` give it most. Ended at the wrist joint, c's roll-neck's cuff a few mm past
    it read as going round no bone."""
    segments, owner = [], np.argmax(weights, axis=1)
    for index, parent in enumerate(parents):
        if parent < 0:
            continue
        head, tail = posed[parent][:3, 3], posed[index][:3, 3]
        segments.append((head, tail))
        own = skin[owner == index]
        if index not in parents and len(own) and np.linalg.norm(tail - head) > 0.0:
            way = (tail - head) / np.linalg.norm(tail - head)
            segments.append((tail, tail + max(float(((own - tail) @ way).max()), 0.0) * way))
    return segments


def openings_of(points, faces):
    """The sheet's openings: its rims at least OPENING_M long, each its point indices."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    keys, counts = np.unique(edges, axis=0, return_counts=True)
    single = keys[counts == 1]
    graph = coo_matrix((np.ones(len(single)), (single[:, 0], single[:, 1])), shape=(len(points),) * 2)
    label = connected_components(graph, directed=False)[1]
    lengths = np.bincount(label[single[:, 0]], weights=np.linalg.norm(points[single[:, 0]] - points[single[:, 1]],
                                                                      axis=1), minlength=len(points))
    on_rim = np.unique(single)
    return [on_rim[label[on_rim] == loop] for loop in np.unique(label[on_rim]) if lengths[loop] >= OPENING_M]


def top_opening(points, faces):
    """The sheet's top opening: of its openings (`openings_of`), the one whose points stand highest on average (a pair
    of trousers' waist, never a hem): its point indices."""
    openings = openings_of(points, faces)
    if not openings:
        return np.zeros(0, int)
    return max(openings, key=lambda loop: points[loop, 1].mean())


def hem_opening(points, faces, limbs):
    """A top's hem: of its openings (`openings_of`) whose points lie over the arms' skin for under half of them
    (`limbs`: each point's nearest skin's, cloth_mesh.limbs_of; a cuff's lie over the arm), the one whose points stand
    lowest on average: its point indices."""
    openings = [loop for loop in openings_of(points, faces) if np.char.endswith(limbs[loop].astype(str), "arm").mean()
                < 0.5]
    if not openings:
        return np.zeros(0, int)
    return min(openings, key=lambda loop: points[loop, 1].mean())


def waist_held(start, rest, faces, skin, skin_weights):
    """A lower garment's hold, as GarmentCode's own drape holds a pair of trousers' or a skirt's waistband to the
    body's waist (its `lower_interface` attachment): every point given its nearest skin point's weights (the skin as
    the sheet was made on), its top opening's points (`top_opening`) each kept within its start's distance from its
    rest place and BAND_SLACK_M of that place as the body moves (worn.py's `Tether`), every other point free (an
    endless tether). Unheld, the man's trousers slid off his hips to the floor as they settled (#223 fixrest2:
    0.952 m to 0.149 m): (weights, tether)."""
    weights = np.asarray(skin_weights, np.float32)[cKDTree(skin).query(rest, workers=-1)[1]]
    tether = np.full(len(rest), np.inf, np.float32)
    band = top_opening(rest, faces)
    tether[band] = np.linalg.norm(start[band] - rest[band], axis=1) + BAND_SLACK_M
    return weights, tether


def hem_held(start, rest, faces, skin, skin_weights, limbs):
    """A banded top's hold, as its rib hem grips the hips in life: as `waist_held`, its hem's points (`hem_opening`,
    `limbs` the skin's) each kept within its start's distance from its rest place and BAND_SLACK_M of that place as
    the body moves, every other point free. Hung from its neckline alone, the man's hoodie crept down his body as he
    turned into the walk, 1.0 to 1.8 cm in every band under his chest (0.82 to 1.35 m) with its edges unstretched
    (median 1.000 to 1.003) and its top band held (0.1 cm), while the jacket over it held (0.3 to 0.8 cm), and its hem
    went under the jacket's (#223 12-18): (weights, tether)."""
    weights = np.asarray(skin_weights, np.float32)[cKDTree(skin).query(rest, workers=-1)[1]]
    tether = np.full(len(rest), np.inf, np.float32)
    band = hem_opening(rest, faces, np.asarray(limbs)[cKDTree(skin).query(rest, workers=-1)[1]])
    tether[band] = np.linalg.norm(start[band] - rest[band], axis=1) + BAND_SLACK_M
    return weights, tether


def held_drop(tether, sinks=None, slack=BAND_SLACK_M):
    """How far each point of a hold (its `tether`, `waist_held` and the others: endless where free) may stand under
    its skinned place in the run (inside/worn.py's `tethered`): a held point the band's `slack`, a free one endlessly,
    and a yoke's point (one with sinking weights in `sinks`, `yoke_sinks`) endlessly too, its tether alone its room
    to come down onto what is under it: a yoke rests on the garment under it, its rest laid on its own model a
    layer's room and both builds over that garment. Held at the slack, b's jacket's yoke rest stood 10.5 mm (median,
    29 mm p95) over his hoodie as it settled, 10 to 20% of the yoke hung on the slack through the walk and rose with
    his shoulders' tops from the standing start (their sink under the Chest 3.0 to 1.0 cm), the jacket's hem 2.4 cm
    up against his hips, and his hidden hoodie's hem came to 1.1 mm under it (#223 12-20).
    A hold's tether is its start's distance from its rest and the slack, room for the cloth to come in from where its
    sheet starts to its rest, and the run let a held waistband sink by the whole of it: a's jeans' band (tether 1.6 to
    2.7 cm) 1.7 cm under its rest in the under run, b's and c's trousers' (0.7 to 1.5, 0.6 to 1.8 cm) 1.0 and 0.8 cm;
    worn in, the sink was their rest, a's waist sat 2.7 cm lower on her body at the clip's start and her hems
    reached the floor (#223 12-20)."""
    drop = np.where(np.isfinite(tether), slack, np.inf)
    if sinks is not None:
        drop = np.where(np.asarray(sinks).any(axis=1), np.inf, drop)
    return drop.astype(np.float32)


def wrap_of(points, neck):
    """A wrapped garment's wrap round the neck: its points over the neck's foot (`neck`: the Neck1 and Head joints'
    places) and within WRAP_REACH_M of the neck's line across, at their own height."""
    low, high = (np.asarray(place, float) for place in neck)
    along = np.clip((points[:, 1] - low[1]) / (high[1] - low[1]), 0.0, 1.0)
    axis = low + along[:, None] * (high - low)
    return np.flatnonzero((points[:, 1] >= low[1]) &
                          (np.hypot(points[:, 0] - axis[:, 0], points[:, 2] - axis[:, 2]) <= WRAP_REACH_M))


def neck_held(start, rest, faces, skin, skin_weights, neck):
    """A wrapped garment's hold (a scarf wound round the neck), as its wrap's own grip holds it in life: as
    `waist_held`, its wrap's points (`wrap_of`) each kept within its start's distance from its rest place and
    BAND_SLACK_M of that place as the body moves, every other point (its hanging ends) free, hanging from the wrap.
    Unheld, c's scarf slid 7 cm down her neck over the 299-frame walk, its hanging ends pulling the wrap down (#223).
    Its ends were tied to the body while her cloth ran undamped (12-14: left free, they were whipped from the wrap,
    1.8 m/s and up over her shoulder), and tied they clung to her: within 4 cm they rode her chest, slacked by their
    hang they still moved with it (12-18, 'the scarf looks stuck to her'); with every fabric damped by its own
    measured swing (route.newton_set) they hang from the wrap alone (12-19): (weights, tether)."""
    weights = np.asarray(skin_weights, np.float32)[cKDTree(skin).query(rest, workers=-1)[1]]
    tether = np.full(len(rest), np.inf, np.float32)
    band = wrap_of(rest, neck)
    tether[band] = np.linalg.norm(start[band] - rest[band], axis=1) + BAND_SLACK_M
    return weights, tether


def yoke_of(rest, skin, skin_faces, skin_weights, names, bones=SHOULDER_BONES, up=SHOULDER_UP):
    """An outer top's yoke: its `rest` points whose nearest skin point the shoulder `bones` carry most and whose skin
    faces up at least `up` (the skin as the sheet was made on): a bool per point."""
    nearest = cKDTree(skin).query(rest, workers=-1)[1]
    names = [str(name) for name in names]
    carried = np.asarray(skin_weights, float)[:, [names.index(bone) for bone in bones if bone in names]].sum(axis=1)
    return (carried[nearest] > 0.5) & (worn.skin_normals(skin, skin_faces)[nearest, 1] >= up)


def shoulder_held(start, rest, faces, skin, skin_faces, skin_weights, names):
    """An outer top's hold, as a coat or jacket hangs from the shoulders in life: as `waist_held`, its yoke's points
    (`yoke_of`) each kept within its start's distance from its rest place (its room over what is under it) and
    BAND_SLACK_M of that place as the body moves, every other point free. Hung from nothing, b's jacket rode down
    his hoodie as his arms came down into the walk: its top sank 3.6 to 3.8 cm from where it settled to the clip's
    start in both runs, the hood lying over its collar (#223 12-18): (weights, tether)."""
    weights = np.asarray(skin_weights, np.float32)[cKDTree(skin).query(rest, workers=-1)[1]]
    tether = np.full(len(rest), np.inf, np.float32)
    band = yoke_of(rest, skin, skin_faces, skin_weights, names)
    tether[band] = np.linalg.norm(start[band] - rest[band], axis=1) + BAND_SLACK_M
    return weights, tether


def trunk_held(weights, held, names, parents):
    """A hold's skinning on the trunk: each `held` point's (bool per point) weights of a limb's bones (`names`,
    cloth_mesh.limbs_of) folded into the trunk bone its limb hangs from (`parents`: a leg's into the Hips, a shoulder's
    and arm's into the Chest), every other point's as they were (a sleeve still reads its arm). A rib hem or a
    waistband grips the pelvis and the thigh slides under it; a jacket rests on the shoulders' tops and is not lifted
    as they shrug. Carried by its nearest skin's weights whole, b's held hoodie hem took 0.68 of them off the thighs
    (0.88 at its right side) and its target behind a flexed thigh sank 5 cm, the hem with it, 2.3 cm in all, while
    the jacket's yoke, 0.72 on the shoulder bones, rose 1.9 cm with them: his hoodie hem 3.3 cm under his jacket's at
    clip frame 111 (#223 12-18 w1)."""
    limbs = cloth_mesh.limbs_of([str(name) for name in names])
    hung = np.arange(len(names))
    for bone in range(len(names)):
        while limbs[hung[bone]] != "trunk" and parents[hung[bone]] >= 0:
            hung[bone] = parents[hung[bone]]
    folded = np.zeros((len(names), len(names)), np.float32)
    folded[np.arange(len(names)), hung] = 1.0
    weights = np.asarray(weights, np.float32).copy()
    weights[held] = weights[held] @ folded
    return weights


def yoke_sinks(weights, held):
    """A yoke's sinking weights: each `held` point's (bool per point) own skin weights (`shoulder_held`'s, before
    `trunk_held` folds them into the Chest), none for any other point. The run moves each held point's place as far as
    its skin carried by these lies off it carried by the trunk, along the ground and down, never up
    (`laying.held_shift`): the shoulder joints drop 3.5 to 3.9 cm against the Chest as b's arms come down from the bind
    to the standing clip, so his yoke, carried by the Chest alone, held his jacket 4.5 cm high on its tethers, lifted
    off his hoodie (his hoodie's drawn hem 1.5 cm under the jacket's at clip frame 198, #223 12-19); a's and c's skin
    tops sink 0.9 to 1.9 and 0.2 to 1.1 cm under their Chest-carried place through their walks."""
    sinks = np.zeros_like(np.asarray(weights, np.float32))
    sinks[held] = np.asarray(weights, np.float32)[held]
    return sinks


def torso_hull(skin, weights, names, joints, bones=TORSO_BONES):
    """The convex hull of the torso's skin (its points `bones` carry most, `TORSO_BONES`): its face planes (faces x 4:
    unit outward normal, offset; positive outside), which skin points are the torso's, and its axis (the spine's
    joints from the hips to the neck in `joints`, posed, as (heights, x, z) to read across between them). A top hangs
    over it: from the bust down, across between the breasts, over the navel and the small of the back."""
    names = list(names)
    torso = np.isin(np.asarray(names)[np.argmax(weights, axis=1)], bones)
    spine = np.array([joints[names.index(bone)][:3, 3] for bone in SPINE_BONES])
    order = np.argsort(spine[:, 1])
    return ConvexHull(skin[torso]).equations, torso, spine[order]


def hung(model, skin, hull, clear=None, slope=HANG_SLOPE, neighbours=HANG_NEIGHBOURS):
    """A top's `model` laid out of the torso's hull (`torso_hull`'s `hull`: its planes, torso points and spine) to
    `clear` over it (garments.THICKNESS_M by default), each point straight out from the spine, level: (points, how many
    moved). Each point's need is how far out it must go to leave the hull grown by `clear` (a convex hull is left once
    along any way out); its move is the least field over the model's points that meets every need and changes by at
    most `slope` a metre between neighbours (`envelope`, over each point's `neighbours` nearest in space, so the
    cloth's two walls take one move and keep their order). Moved by its own need alone (laid onto the hull), and only
    where its nearest skin was the torso's, a's tee carried onto her own body (#223 garm70) tore where the moved points
    met the unmoved ones (the hull's grazing edge over her upper chest, the shoulders and the hips): 2,727 faces
    turned over, edges to 109 times their length and the two walls crossed, drawn as two diagonal crack lines down
    her chest; enveloped, 689 and 25 times (none of them on the chest). Moved out along the hull's face each lay
    nearest under, a's tee's front deep in her bust went partly forward and partly to her sides, and its sheet stayed
    open at the bust's outer sides; level from the spine, neighbours stay neighbours. TRELLIS.2 drew a's tee on the
    photo's person: on her body it lies 7 to 15 mm inside the skin down her middle and 5 to 12 cm inside her bust, so
    her tee's sheet was cut open over both breasts (two openings, 0.50 and 0.37 m round) and its rest lifted point by
    point onto her skin, which it followed into the hollow under the bust and her navel: drawn, it clung there (11 mm
    off her skin under her right breast, 14 mm at her navel, where her photo's tee hangs straight down from the bust,
    #223 tee29). Laid on the hull, the model bridges the bust down as the model's own flat front does on the person
    it was drawn on, its girth at each height never past the model's (or the torso skin's) by more than a layer's room
    round (`girth_capped`): hung free, c's roll-neck's waist stood 4.9 cm deeper than its fitted model's, its coat's
    sheet made out over it (#223 12-19)."""
    if clear is None:
        from tools.characters import garments
        clear = garments.THICKNESS_M
    planes, _, spine = hull
    points = np.array(model, float)
    heights = points @ planes[:, :3].T + planes[:, 3]
    axis = np.column_stack([np.interp(points[:, 1], spine[:, 1], spine[:, 0]), points[:, 1],
                            np.interp(points[:, 1], spine[:, 1], spine[:, 2])])
    out = points - axis
    across = np.linalg.norm(out, axis=1)
    way = out / np.maximum(across, 1e-9)[:, None]
    facing = way @ planes[:, :3].T
    reach = np.where(facing > 1e-9, (clear - heights) / np.maximum(facing, 1e-9), np.inf).min(axis=1)
    need = np.where((heights.max(axis=1) < clear) & np.isfinite(reach) & (across > 1e-9), np.maximum(reach, 0.0), 0.0)
    if not need.any():
        return points, 0
    move = envelope(points, need, slope, neighbours)
    move = girth_capped(points, move, way, skin[hull[1]], clear, slope, neighbours)
    points += move[:, None] * way
    return points, int((move > 0.0).sum())


def perimeter(points):
    """The perimeter (m) of `points`' convex hull across (x, z); 0 with too few to span it."""
    flat = np.asarray(points, float)[:, [0, 2]]
    if len(flat) < 3 or np.linalg.matrix_rank(flat - flat.mean(axis=0)) < 2:
        return 0.0
    return float(ConvexHull(flat).area)  # a hull's 'area' in two dimensions is its perimeter


def girth_capped(points, move, way, torso, clear, slope=HANG_SLOPE, neighbours=HANG_NEIGHBOURS, room=HANG_ROOM_M,
                 slab=HANG_SLAB_M, steps=HANG_SHARE_STEPS):
    """The hang's `move` (each point's, along its level `way` out from the spine) kept to the girth it may add: each
    point always leaves its level slab's `torso` skin (that slab's hull across grown by `clear`, the least of those
    needs enveloped as the hang is, `slab_needs`, never past its own move: so a bust's bridge holds within the hang's
    slope of it, #223 tee29), and of the rest a slab (`slab` high) takes
    the most share (halved `steps` times) that keeps its points' girth across (`perimeter`) within its girth before the
    hang, never under the torso skin's there, plus 2 pi `room`; each point's share read between the slabs' middles by
    its height, then the most under that changing by at most `slope` a metre between twice its `neighbours` (over the
    hang's own, a move eased between two slabs stepped 0.54 a metre along a row's diagonal edge). Scaled whole, a
    slab's back was drawn back inside the skin."""
    least = np.minimum(envelope(points, slab_needs(points, way, torso, clear, slab), slope, neighbours), move)
    heights, middles, shares = points[:, 1], [], []
    for low in np.arange(heights.min(), heights.max() + slab, slab):
        inside = (heights >= low) & (heights < low + slab)
        if not (move[inside] > least[inside]).any():
            continue
        lying = torso[(torso[:, 1] >= low) & (torso[:, 1] < low + slab)]
        allowed = max(perimeter(points[inside]), perimeter(lying)) + 2.0 * np.pi * room
        spare = (move[inside] - least[inside])[:, None] * way[inside]
        start = points[inside] + least[inside, None] * way[inside]
        low_share, high_share = 0.0, 1.0
        if perimeter(start + spare) > allowed:
            for _ in range(steps):
                middle = (low_share + high_share) / 2.0
                fits = perimeter(start + middle * spare) <= allowed
                low_share, high_share = (middle, high_share) if fits else (low_share, middle)
        else:
            low_share = 1.0
        middles.append(low + slab / 2.0)
        shares.append(low_share)
    share = np.interp(heights, middles, shares) if middles else np.ones(len(points))
    return -envelope(points, -(least + share * (move - least)), slope, 2 * neighbours)  # the most under it as smooth


def slab_needs(points, way, torso, clear, slab=HANG_SLAB_M):
    """Each point's need (m) along its level `way` to leave the hull across of the `torso` skin in its level slab
    (`slab` high) grown by `clear` (none where that slab holds no torso, or it lies out of it)."""
    need = np.zeros(len(points))
    for low in np.arange(points[:, 1].min(), points[:, 1].max() + slab, slab):
        inside = np.flatnonzero((points[:, 1] >= low) & (points[:, 1] < low + slab))
        flat = torso[(torso[:, 1] >= low) & (torso[:, 1] < low + slab)][:, [0, 2]]
        if not len(inside) or len(flat) < 3 or np.linalg.matrix_rank(flat - flat.mean(axis=0)) < 2:
            continue
        planes = ConvexHull(flat).equations
        heights = points[inside][:, [0, 2]] @ planes[:, :2].T + planes[:, 2]
        facing = way[inside][:, [0, 2]] @ planes[:, :2].T
        reach = np.where(facing > 1e-9, (clear - heights) / np.maximum(facing, 1e-9), np.inf).min(axis=1)
        need[inside] = np.where((heights.max(axis=1) < clear) & np.isfinite(reach), np.maximum(reach, 0.0), 0.0)
    return need


def envelope(points, need, slope=HANG_SLOPE, neighbours=HANG_NEIGHBOURS):
    """The least value per point at or over its `need` that changes by at most `slope` times the way between each
    point and its `neighbours` nearest (each point the most of its need and its neighbours' values less the slope
    over their way, until nothing changes)."""
    count = min(neighbours + 1, len(points))
    distance, index = cKDTree(points).query(points, k=count, workers=-1)
    falls = slope * distance[:, 1:]
    index = index[:, 1:]
    value = np.array(need, float)
    while True:
        raised = np.maximum(need, (value[index] - falls).max(axis=1))
        if np.abs(raised - value).max() < ENVELOPE_TOLERANCE_M:
            return raised
        value = raised


def top_hung(model, skin, weights, names, joints):
    """`model` hung over the torso's hull (`torso_hull`, `hung`) when it is a top's (not `lower`), as it is otherwise:
    the one model a top's sheet is made from (`sheets_made`) and its detail drawn from (`sheet_bound.model_rest`):
    (points, how many moved)."""
    limbs = cloth_mesh.limbs_of(names)[np.argmax(weights, axis=1)]
    if lower(model, skin, limbs):
        return np.array(model, float), 0
    return hung(model, skin, torso_hull(skin, weights, names, joints))


def neck_inside(points, skin, skin_faces, weights, names, bones=NECK_BONES):
    """Which `points` lie inside the neck: inside the skin, their nearest skin point one `bones` carry most."""
    carried = np.isin(np.asarray(names)[np.argmax(weights, axis=1)], bones)
    inside = np.zeros(len(points), bool)
    if not carried.any():
        return inside
    near = carried[cKDTree(skin).query(points, workers=-1)[1]]
    inside[near] = trimesh.Trimesh(skin, skin_faces, process=False).contains(points[near])
    return inside


def neck_cut(points, faces, skin, skin_faces, weights, names):
    """A top's model (not a `lower` garment's) with what lies inside the neck cut off (`neck_inside`: every face
    with a corner there), its cut's edge (the kept faces' corners on a cut face) laid on a clean line,
    NECK_CUT_SEAT_M out of the skin's nearest place, as `sheet_bound.cut_snapped` lays an open front's: (points,
    faces, each kept point's index in `points`, how many points were cut, which kept points lie on the cut's edge).
    TRELLIS.2 fills a tee's neck opening, where no tee is: a's tee's back collar ran forward across the inside of
    her neck, 5,514 points 35 to 45 mm deep (median, p90) at 1.42 to 1.44 m, above its front neckline (1.408). Hung
    out level from the spine onto the torso's hull, where it spans the front of her neck's foot, it drew as a ribbon
    across her throat over bare skin (#223 12-17 film); folded down inside her instead, the bind laid it on the
    sheet's neck rim as white shards and, on a sheet made after the fold, as a crumpled wedge up her right side of
    the neck. The cut's edge is finished as a neckline (`sheet_bound.neck_loops`)."""
    limbs = cloth_mesh.limbs_of(names)[np.argmax(weights, axis=1)]
    everything = np.arange(len(points))
    if lower(points, skin, limbs):
        return np.array(points, float), faces, everything, 0, np.zeros(len(points), bool)
    inside = neck_inside(points, skin, skin_faces, weights, names)
    if not inside.any():
        return np.array(points, float), faces, everything, 0, np.zeros(len(points), bool)
    keep = ~inside[faces].any(axis=1)
    edge = np.zeros(len(points), bool)
    edge[faces[keep].ravel()] = True
    on_cut = np.zeros(len(points), bool)
    on_cut[faces[~keep].ravel()] = True
    edge &= on_cut
    snapped = np.array(points, float)
    mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    place, _, triangle = trimesh.proximity.closest_point(mesh, snapped[edge])
    snapped[edge] = place + NECK_CUT_SEAT_M * mesh.face_normals[triangle]
    kept, kept_faces, used = kept_part(snapped, faces, keep)
    return kept, kept_faces, used, int(inside.sum()), edge[used]


def lower(points, skin, limbs):
    """Whether a sheet is a lower garment's: less than LOWER_ARM_SHARE of its points nearest an arm's skin."""
    nearest = cKDTree(skin).query(points, workers=-1)[1]
    return bool(np.char.endswith(limbs[nearest].astype(str), "arm").mean() < LOWER_ARM_SHARE)


def apart(points, faces, model, model_faces):
    """The sheet's distance to its model's surface and back (m): each way's 95th centile and most."""
    sheet = np.concatenate([points, points[faces].mean(axis=1)])
    made = np.concatenate([model, model[model_faces].mean(axis=1)])
    to_model = cKDTree(made).query(sheet, workers=-1)[0]
    to_sheet = cKDTree(sheet).query(made, workers=-1)[0]
    return {way: [round(float(np.quantile(found, 0.95)), 4), round(float(found.max()), 4)]
            for way, found in (("sheet_to_model_m", to_model), ("model_to_sheet_m", to_sheet))}


def girth(points, start, end):
    """The girth round a bone's middle (m): the convex outline of the points within GIRTH_SLAB_M of the plane across
    it and GIRTH_REACH_M of its middle, 0 when too few lie there."""
    axis = (end - start) / np.linalg.norm(end - start)
    middle = 0.5 * (start + end)
    offset = points - middle
    near = (np.abs(offset @ axis) < GIRTH_SLAB_M) & (np.linalg.norm(offset, axis=1) < GIRTH_REACH_M)
    if near.sum() < 8:
        return 0.0
    across = np.cross(axis, [0.0, 0.0, 1.0] if abs(axis[2]) < 0.9 else [1.0, 0.0, 0.0])
    across /= np.linalg.norm(across)
    flat = np.column_stack([offset[near] @ across, offset[near] @ np.cross(axis, across)])
    return float(ConvexHull(flat).area)


def girths(points, model, posed, names, parents):
    """Each GIRTH_BONES bone's girth on the sheet and on its model (m), where the model has one."""
    found = {}
    for bone in GIRTH_BONES:
        index = names.index(bone)
        child = int(np.flatnonzero(parents == index)[0])
        start, end = posed[index][:3, 3], posed[child][:3, 3]
        made = girth(model, start, end)
        if made:
            found[bone] = {"sheet": round(girth(points, start, end), 3), "model": round(made, 3)}
    return found


def edge_lengths(points, faces):
    """The sheet's edge lengths' 5th, 50th and 95th centiles (m)."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    lengths = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1)
    return [round(float(np.quantile(lengths, share)), 4) for share in (0.05, 0.5, 0.95)]


def arms_at(joints, names, share):
    """The bind's joints with each upper arm turned `share` of the way from mannequin.POSE_DEG back to its own."""
    turned = joints
    for side in mannequin.SIDES:
        own = mannequin.upper_arm_deg(joints, names, side)
        turned = worn.arm_posed(turned, names, side, (1.0 - share) * (mannequin.POSE_DEG - own), 0.0)
    return turned


def led_in(body, frames=LEAD_FRAMES):
    """The body for the run with `frames` frames before its own, each arm turning from the pictured pose to the bind
    by equal steps, its clip start moved on as many (the shoes stand still)."""
    names = [str(name) for name in body["names"]]
    steps = np.array([arms_at(body["joints"], names, share)
                      for share in np.linspace(0.0, 1.0, frames, endpoint=False)])
    lead = np.array([worn.skinned(body["bind"], body["weights"], body["joints"], step) for step in steps])
    out = {key: body[key] for key in body.files}
    out["frames"] = np.concatenate([lead, body["frames"]]).astype(np.float32)  # the run reads them as float32
    out["worlds"] = np.concatenate([steps, body["worlds"]])
    out["clip_start"] = np.array(int(body["clip_start"]) + frames)
    if "shoe/frames" in body.files:
        shoe = body["shoe/frames"]
        out["shoe/frames"] = np.concatenate([np.repeat(shoe[:1], frames, axis=0), shoe])
    return out


def laid_under(rest, faces, model, model_faces, depth, rounds=UNDER_ROUNDS):
    """A rest laid `depth` under its model's surface: each point's target its nearest model point (its points and
    faces' middles) `depth` in along the rest's own outward normal (its faces wound out), the moves spread over the
    cloth at REST_STIFFNESS `rounds` times toward the same targets: points."""
    samples = np.concatenate([model, model[model_faces].mean(axis=1)])
    normals = np.asarray(trimesh.Trimesh(rest, faces, process=False).vertex_normals)
    target = samples[cKDTree(samples).query(rest, workers=-1)[1]] - depth * normals
    every = np.ones(len(rest), bool)
    for _ in range(rounds):
        rest = rest + worn.spread(target - rest, every, faces, stiffness=REST_STIFFNESS)
    return rest


def rest_of(start, faces, model, model_faces, skin, skin_faces, thickness=None, depth=0.0):
    """A sheet's rest: its start laid onto its own model (worn.onto_model: the garment's ease where the model stands off
    the skin), the moves spread at REST_STIFFNESS so its edges keep the start's lengths over the model's drawn folds,
    but never inside the body: a point whose model point lies under the skin plus the cloth's `thickness`
    (garments.THICKNESS_M by default) is never laid there, only carried by the cloth round it, and a point still under
    it is lifted out along the skin's normal (worn.signed_off) to it, the lifts spread over the cloth (worn.spread,
    LIFT_ROUNDS times) and any point still short topped up away from its closest skin point (`topped_up`). Laid onto the
    model everywhere first, c's trouser hems, drawn up to 6 cm inside her feet, were lifted out along normals that turn
    half round from one point to the next there and crossed themselves 9 times at rest (the start 0; #223 rest223).
    Rested on a waist TRELLIS.2 drew 1.6 cm inside the skin, the man's trousers squeezed the body and slid to the floor
    with no gravity at all (#223, fixwaist2: 1826 of the waist's 2136 rest points inside); snapped to their nearest skin
    point instead of lifted, 4818 points fell on 539 places and 8369 triangles had no area (#223 fixrest); laid with the
    shell's own spread (stiffness 1), the model's folds left its edges up to 7.6 times shorter than the start's (p99
    2.2), read as stretch the cloth could never undo (#223 fixband). Given a `depth`, the rest is laid that far under
    the model first (`laid_under`), then lifted out of the body as here: points."""
    if thickness is None:
        from tools.characters import garments
        thickness = garments.THICKNESS_M
    rest = worn.onto_model(start, faces, model, model_faces, stiffness=REST_STIFFNESS, skin=(skin, skin_faces),
                           clear=thickness)
    if depth:
        rest = laid_under(rest, faces, model, model_faces, depth)
    for _ in range(LIFT_ROUNDS):
        height, _, normals = worn.signed_off(rest, skin, skin_faces)
        under = height < thickness
        if not under.any():
            return rest
        moves = np.where(under[:, None], normals * (thickness - height)[:, None], 0.0)
        rest = rest + worn.spread(moves, under, faces, stiffness=REST_STIFFNESS)
    return topped_up(rest, skin, skin_faces, thickness)


def contact_distance():
    """The run's self contact distance (`job`'s `self`, garments.DRAPE's): the larger of its margin and gap (m)."""
    from tools.characters import garments
    return float(max(garments.DRAPE["self"]["margin"], garments.DRAPE["self"]["gap"]))


def own_near(points, faces, distance):
    """Each point of a sheet nearer than `distance` to a triangle of the same sheet it is no corner of, as the run's self
    contact reads it (laying.self_contact: no pair is left out for lying near at rest): (point numbers, triangle
    numbers, the closest places on those triangles), one row a pair."""
    points, faces = np.asarray(points, float), np.asarray(faces)
    corners = points[faces]
    centres = corners.mean(axis=1)
    reach = float(np.linalg.norm(corners - centres[:, None], axis=2).max()) + distance
    found = cKDTree(points).query_ball_point(centres, reach)
    triangle = np.repeat(np.arange(len(faces)), [len(near) for near in found])
    point = np.fromiter((index for near in found for index in near), int, len(triangle))
    apart = ~(faces[triangle] == point[:, None]).any(axis=1)
    triangle, point = triangle[apart], point[apart]
    closest = trimesh.triangles.closest_point(corners[triangle], points[point]) if len(point) else np.zeros((0, 3))
    near = np.linalg.norm(points[point] - closest, axis=1) < distance
    return point[near], triangle[near], closest[near]


def rest_apart(rest, faces, distance, rounds=APART_ROUNDS, ease=APART_EASE, stiffness=APART_STIFFNESS):
    """A sheet's rest with its own pairs nearer than the run's self contact `distance` laid `ease` times it apart (the
    point moved off the triangle's closest place, along the triangle's normal where it touches it, the moves spread
    over the cloth at `stiffness`, `rounds` times at most): (rest, the near points before, the near points left).
    Both sides of a pair move, the point half the way off and the triangle's corners half the way back: moved alone,
    a fold's tip near a triangle of its own neighbours (c's seated coat's cuff, 2.95 mm off two such triangles) took
    them with it in the spread, and 24 rounds left it there (#223 12-16).
    Kept in self contact (laying.self_contact, for b's lapel and c's waistband), such a pair is parted at the first
    substep while the rest pulls it back together every step after: a's 12-12 sheets held 140 such points (the puffer
    52, the tee 28, the jeans 60, nearly all on their rims, some 0.5 mm off their own face) and her puffer's top sank
    46.7 cm over the walk, 1.9 cm with them left out of contact (#223 asplit2, 2026-12-15); left out, b's and c's went
    through themselves. Laid apart at rest, contact and rest agree."""
    rest = np.asarray(rest, float).copy()
    before = len(np.unique(own_near(rest, faces, distance)[0]))
    for _ in range(rounds):
        point, triangle, closest = own_near(rest, faces, distance)
        if not len(point):
            return rest, before, 0
        normals = trimesh.Trimesh(rest, faces, process=False).face_normals[triangle]
        away = rest[point] - closest
        length = np.linalg.norm(away, axis=1)
        side = np.where(np.einsum("ij,ij->i", away, normals) < 0, -1.0, 1.0)
        way = np.where((length > 1e-9)[:, None], away / np.maximum(length, 1e-12)[:, None], normals * side[:, None])
        half = way * (0.5 * (ease * distance - length))[:, None]
        corners = faces[triangle]
        moves = np.zeros_like(rest)
        np.add.at(moves, point, half)
        np.add.at(moves, corners.ravel(), -np.repeat(half, 3, axis=0))
        counts = np.bincount(np.concatenate([point, corners.ravel()]), minlength=len(rest))
        need = counts > 0
        moves[need] /= counts[need, None]
        rest = rest + worn.spread(moves, need, faces, stiffness=stiffness)
    return rest, before, len(np.unique(own_near(rest, faces, distance)[0]))


def shoe_planes(body):
    """Each drawn shoe's outward hull as the run's contact meets it (`laying.collision_shapes` on
    `laying.shoes_joined`, the shoes standing still at their bind): a list of its face planes (faces x 4: unit outward
    normal, offset; positive outside), none for a body without shoes."""
    from tools.characters.garments.inside import laying
    joined = laying.shoes_joined(body)
    if "skin_count" not in joined:
        return []
    points = np.asarray(joined["bind"], float)
    return [ConvexHull(points[np.unique(faces)]).equations for faces in laying.collision_shapes(joined)[1:]]


def out_of_shoes(points, faces, planes, clear=None, rounds=SHOE_LIFT_ROUNDS, shorter=False):
    """`points` (a sheet's start or rest) lifted out of every shoe hull (`shoe_planes`) to `clear` over it
    (garments.THICKNESS_M by default), as `rest_of` lifts them out of the skin: each point inside or short of it
    lifted straight up to where it leaves the hull (never down through the sole, as worn.off_shoes), or with `shorter`
    (the innermost garment, cut clear of the hulls and lying on the boot itself: `clear_of_shoes`) moved the shorter way
    of that and out through the hull face it lies least under where that face looks less down than worn.SHOE_DOWN (a
    point of c's trousers a few mm inside a boot hull's upright side went straight up 6 to 17 cm to its top, and its
    rest crossed itself 290 times; with the cut but lifted straight up, 6 to 10 times, #223 route), the lifts spread
    over the cloth (worn.spread at SHOE_LIFT_STIFFNESS) `rounds` times, then any still short lifted alone. Made against
    the skin alone, a's jeans' hems, drawn by TRELLIS.2 dipping into her shoes' openings in front of the ankles,
    started 64 points up to 33 mm inside the hulls the run collides with; the first settle threw the left hem out and
    tore one edge through its neighbour, a crossing the whole clip kept (#223 r25). Pushed out through each point's
    nearest hull face instead, neighbours went out through different faces and the hem's edges came out 0.2 to 4.5
    times their length: points."""
    if clear is None:
        from tools.characters import garments
        clear = garments.THICKNESS_M
    points = np.array(points, float)

    def lifts():
        moves, short = np.zeros_like(points), np.zeros(len(points), bool)
        for equations in planes:
            heights = points @ equations[:, :3].T + equations[:, 3]
            mine = heights.max(axis=1) < clear
            if not mine.any():
                continue
            up = equations[:, 1] > 0.0
            lift = ((clear - heights[mine][:, up]) / equations[up, 1]).min(axis=1)
            sides = np.where(equations[:, 1] > worn.SHOE_DOWN, heights[mine], -np.inf)
            face = sides.argmax(axis=1)
            through = clear - sides[np.arange(len(face)), face]
            moves[mine] = np.where(((through < lift) & shorter)[:, None], equations[face, :3] * through[:, None],
                                   np.c_[np.zeros(len(lift)), lift, np.zeros(len(lift))])
            short |= mine
        return moves, short

    for _ in range(rounds):
        moves, short = lifts()
        if not short.any():
            return points
        points = points + worn.spread(moves, short, faces, stiffness=SHOE_LIFT_STIFFNESS)
    moves, short = lifts()
    return points + moves


def topped_up(points, skin, skin_faces, thickness, rounds=TOP_UP_ROUNDS):
    """`points` each lifted to `thickness` off the skin where it lies nearer, straight away from its closest skin point
    (trimesh's exact closest point; inside or out read off the skin's normal there, interpolated over its face), up to
    `rounds` times (a point lifted off one face may come near another): points. Topped up along the nearest skin
    vertex's normal instead, c's trouser hems read up to 3 cm inside the creases of her feet where they lay outside,
    those points jumped as far, and her trousers started their walk stretched (the start over the rest p99 1.064, the
    walk 1.174 against 1.161); along the closest face's normal, a point by a face's edge read that face's side, the
    man's ankle points met and an edge of his trousers' rest came out 33 times shorter than the start's (#223
    rest223). A closed skin says inside or out itself (`trimesh.Trimesh.contains`), the normal only an open one: read
    off the normal, a's jeans' hem point 24 mm off her inner ankle, its closest skin point a vertex in a hollow whose
    normal faced away from it, read 24 mm inside and was thrown through the ankle to 3 mm under its far side, alone; its
    six rest edges 2 to 3.5 times their start's, the walk folded the hem through itself there at 2 frames (#223 r25)."""
    mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    normals = np.asarray(mesh.vertex_normals)
    points = np.array(points, float)
    for _ in range(rounds):
        closest, distance, triangles = trimesh.proximity.closest_point(mesh, points)
        weights = trimesh.triangles.points_to_barycentric(mesh.triangles[triangles], closest)
        smooth = np.einsum("ij,ijk->ik", weights, normals[np.asarray(skin_faces)[triangles]])
        away = points - closest
        inside = mesh.contains(points) if mesh.is_watertight else np.einsum("ij,ij->i", away, smooth) < 0.0
        side = np.where(inside, -1.0, 1.0)
        out = np.where((distance > 1e-9)[:, None], side[:, None] * away / np.maximum(distance, 1e-9)[:, None],
                       smooth / np.linalg.norm(smooth, axis=1)[:, None])
        short = side * distance < thickness
        if not short.any():
            break
        points[short] += out[short] * (thickness - side[short] * distance[short])[:, None]
    return points


def carried_back(points, faces, body, frame, rounds=CARRY_ROUNDS):
    """Cloth `points` (its `faces`) worn on the led-in `body` at `frame` carried onto its frame 0 (the pictured pose
    the sheets are made in) by the skinning of the skin point nearest each, those weights averaged with the cloth's
    own neighbours' `rounds` times (half its own, half their mean): every joint's move from that frame back to frame
    0, blended by those weights: points. Carried by each point's nearest skin point's weights alone, neighbours on
    the cloth took the moves of skin far apart on the body (arm and trunk under the arm, the shoulder's top): b's
    hoodie, clean as the under run left it, crossed itself twice on his left shoulder when carried back, and his
    jacket's sheet made over it crossed it 16 times under his left arm (#223 12-18)."""
    points = np.asarray(points, float)
    nearest = cKDTree(np.asarray(body["frames"][frame], float)).query(points)[1]
    weights = np.asarray(body["weights"], float)[nearest]
    neighbours = worn.adjacency(np.asarray(faces, np.int64), len(points))
    for _ in range(rounds):
        weights = 0.5 * weights + 0.5 * (neighbours @ weights)
    worlds = np.asarray(body["worlds"], float)
    moves = np.einsum("jab,jbc->jac", worlds[0], np.linalg.inv(worlds[frame]))
    blended = np.einsum("pj,jab->pab", weights, moves)
    return np.einsum("pab,pb->pa", blended[:, :3, :3], points) + blended[:, :3, 3]


def worn_in(run, body, lead=LEAD_FRAMES):
    """Each garment of the under `run` as it stood when the lead-in ended (the turn's first kept frame from `lead` on:
    the arms down to the bind, nothing else moved), carried back onto the led-in `body`'s pictured pose
    (`carried_back`), and the rest its drawn model was laid on (`made_rest`), a corner the run brought within the self
    contact margin of its own rim edge cleared off it in both (`cloth_mesh.rim_caps_cleared`: c's rollneck's left cuff
    stood 3.0 mm over its 18.2 mm rim edge, worn in): {name: (points, faces, made)}; refused
    when the run blew up or slid before it. Carried back from the clip's start instead, b's trousers crossed themselves
    243 times and his hoodie 273: the body's own frames after the lead-in stand him for the clip (hips 86 mm, legs 8 to
    12 degrees), and a carry by each point's nearest skin folds the cloth between the legs and at the sides; from the
    lead-in's end, none (#223 12-16)."""
    if int(run["blown_at"]) != -1:
        raise SystemExit(f"the under run stopped at frame {int(run['blown_at'])} ({run['blown_stage']}): nothing to wear in")
    kept = [int(frame) for frame in run["turn_frames"]]
    at = next(index for index, frame in enumerate(kept) if frame >= lead)
    return {key[:-len("/faces")]: cloth_mesh.rim_caps_cleared(
        carried_back(run[key[:-len("/faces")] + "/turn"][at], run[key], body, kept[at]),
        np.asarray(run[key], np.int64), along=[made_rest(run, key[:-len("/faces")])])
        for key in run if key.endswith("/faces")}


def made_rest(run, name):
    """The sheet `name`'s drawn model was laid on in `run`: its `made` rest where the run carries one (a garment worn
    in, `worn_in`: its rest is the shape it settled to), else its rest. Bound on the worn-in rest, a's jeans' model
    lay 51 mm (median) off its sheet against 14 mm on the drawn one, its hems 70 mm (they settled onto her shoes in
    the under run), and the bind drew her shins crumpled and her hems split (#223 12-17)."""
    key = f"{name}/made" if f"{name}/made" in run else f"{name}/rest"
    return np.asarray(run[key], float)


def sheets_made(body, given, closing=CLOSING_M, wrapped=(), worn_on=None, banded=()):
    """Every garment's sheet (`given`: [(name, points, faces, depth)] of the placed models, innermost first), each
    outer one over the ones before it, as its start (made clean, wound out) and its rest (the start laid onto its own
    model, worn.onto_model, and `depth` under it: the size the solver brings it to; a corner it brought within the
    self contact margin of its own rim edge cleared off it in both, `cloth_mesh.rim_caps_cleared`; its own pairs
    nearer than the run's self contact laid apart, `rest_apart`), and its record (the start's
    `crossings_of`, `rims_of` and `edge_lengths`; the rest's `apart` and `girths` against the model, and how far the
    start stands off the rest), each lifted out of the drawn shoes' hulls (`out_of_shoes`), a lower garment's model
    hemmed on them first (`hemmed_on_shoes`), the innermost lower
    garment held at its waist (`lower`, `waist_held`; none else); a top's model (no `lower` one's) cut where it lies
    inside the neck (`neck_cut`, the record's `neck_cut_points`) and laid out of the
    torso's hull before its sheet is made (`hung`, its points moved as the record's `model_hung_points`), a hooded
    garment's hood lying out over a model worn over it no layer under that one's sheet (worn.hooded, `body_under`, the
    record's `hood_over_points`; that one's collar standing as its model stands it, `over_sheet`; that hood held where it
    lies, made here or worn in, `hoods_held`, the record's `hood_held`; its front crossing held too, `hood_front`, the
    record's `hood_front_held`), a `wrapped` one held at its wrap round the neck (`neck_held`), a `banded` one at its
    hem (`hem_held`), else the outermost top over others at its shoulders (`shoulder_held`), its held points carried
    by the trunk alone (`trunk_held`), a yoke with its sinking weights (`yoke_sinks`); a garment in `worn_on`
    ({name: (points, faces)}, `worn_in`) is no sheet made but that cloth as worn, its start and its rest:
    ([(name, start, rest, faces, (weights, tether[, sinks]) or None)], {name: record})."""
    names = [str(name) for name in body["names"]]
    skin, posed = pictured_pose(body)
    skin_faces = body["faces"]
    limbs = cloth_mesh.limbs_of(names)[np.argmax(body["weights"], axis=1)]
    neck = tuple(posed[names.index(bone)][:3, 3] for bone in ("Neck1", "Head"))
    shoes = shoe_planes(body)
    made, records = [], {}
    cut_models = [neck_cut(model, model_faces, skin, skin_faces, body["weights"], names)
                  for _, model, model_faces, _ in given]
    hung_models = [top_hung(model, skin, body["weights"], names, posed) for model, *_ in cut_models]
    for index, (name, _, _, depth) in enumerate(given):
        under = [(start, faces) for _, start, _, faces, _ in made]
        model, hung_count = hung_models[index]
        model_faces, cut_count = cut_models[index][1], cut_models[index][3]
        let_down = {}
        if lower(model, skin, limbs):  # its hems on the drawn shoes before its sheet is made (`hemmed_on_shoes`),
            # each leg let down round its shoe (`legs_let_down`)
            whole = model
            model, model_faces, _ = kept_part(model, model_faces, hemmed_on_shoes(model, model_faces, shoes,
                                                                                   float(skin[:, 1].min())))
            model, let_down = legs_let_down(model, model_faces, whole, body, skin, posed, names)
        laid, lying, hood = (model, model_faces), np.zeros((0, 3)), None
        if worn_on and name in worn_on:
            start, faces = (np.asarray(part) for part in worn_on[name][:2])
        elif under:
            hoods = [worn.hood_band(start, posed, names) if worn.hooded(low) else None for low, start, *_ in made]
            overs = hoods_lying(under, model, model_faces, skin, skin_faces, hoods, neck[0])
            body_of, lying = body_under(under, model, model_faces, skin, skin_faces, hoods, neck[0], overs)
            made = hoods_held(made, overs, skin, body["weights"], names, body["parents"])
            for (low_name, *_), over in zip(made, overs):
                if over.any():
                    records[low_name]["hood_held"] = {"points": int(over.sum())}
            hood = (hood_parted(model, model_faces, skin, skin_faces, body["weights"], posed, names)
                    if worn.hooded(name) else None)
            (start, faces), laid = over_sheet(model, model_faces, body_of, skin, skin_faces, limbs, closing, neck,
                                              lying, hood)
        else:
            start, faces = sheet_of(model, model_faces, skin, skin_faces, limbs, closing, shoes)
        if worn_on and name in worn_on:
            rest = start.copy()
        else:
            faces = worn.outward(start, faces, skin, worn.skin_normals(skin, skin_faces))
            start = out_of_shoes(start, faces, shoes, shorter=not under)
            rest = out_of_shoes(rest_of(start, faces, *laid, skin, skin_faces, depth=depth), faces, shoes,
                                shorter=not under)
            rest, faces, start = cloth_mesh.rim_caps_cleared(rest, faces, along=[start])  # laid onto its model, a
            # corner came within the self contact margin of its own rim edge (c's rollneck cuff, 2.25 mm, #223 12-17)
        rest, near_before, near_left = rest_apart(rest, faces, contact_distance())
        own, between = crossings_of((start, faces), under)
        off = np.linalg.norm(start - rest, axis=1)
        records[name] = {"self_crossings": own, "crossings_with_under": dict(zip([low for low, *_ in made], between)),
                         **rims_of(start, faces, bone_segments(posed, body["parents"], skin, body["weights"])), "edge_m": edge_lengths(start, faces),
                         "rest": {**apart(rest, faces, model, model_faces), "edge_m": edge_lengths(rest, faces),
                                  "girths_m": girths(rest, model, posed, names, body["parents"])},
                         "start_off_rest_m": [round(float(np.quantile(off, q)), 4) for q in (0.5, 0.95, 1.0)],
                         "rest_under_model_m": round(depth, 4), "model_hung_points": hung_count,
                         "neck_cut_points": cut_count, "legs_let_down": let_down,
                         "rest_near_own_points": {"before": near_before, "left": near_left},
                         "support": support(start, rest, [skin, *(low for low, _ in under)]),
                         "hood_over_points": int(len(lying)),
                         "faces": int(len(faces))}
        if hood is not None:
            records[name]["hood_mantle_faces"] = int(len(hood[2][1]))
        held = None
        if not any(hold is not None for *_, hold in made) and lower(start, skin, limbs):
            held = waist_held(start, rest, faces, skin, body["weights"])
            band = np.isfinite(held[1])
            records[name]["waist_held"] = {"points": int(band.sum()), "tether_m": [
                round(float(held[1][band].min()), 4), round(float(held[1][band].max()), 4)] if band.any() else []}
        elif name in wrapped:
            held = neck_held(start, rest, faces, skin, body["weights"], neck)
            band = np.isfinite(held[1])
            records[name]["neck_held"] = {"points": int(band.sum()), "tether_m": [
                round(float(held[1][band].min()), 4), round(float(held[1][band].max()), 4)] if band.any() else []}
        elif name in banded:
            held = hem_held(start, rest, faces, skin, body["weights"], limbs)
            band = np.isfinite(held[1])
            records[name]["hem_held"] = {"points": int(band.sum()), "tether_m": [
                round(float(held[1][band].min()), 4), round(float(held[1][band].max()), 4)] if band.any() else []}
        elif under and index == len(given) - 1 and not lower(start, skin, limbs):  # the outermost top
            held = shoulder_held(start, rest, faces, skin, skin_faces, body["weights"], names)
            band = np.isfinite(held[1])
            records[name]["shoulder_held"] = {"points": int(band.sum()), "tether_m": [
                round(float(held[1][band].min()), 4), round(float(held[1][band].max()), 4)] if band.any() else []}
        if held is not None:  # its held points carried by the trunk alone (`trunk_held`), a yoke's sinking with the
            # shoulders' tops (`yoke_sinks`)
            folded = trunk_held(held[0], np.isfinite(held[1]), names, body["parents"])
            held = (folded, held[1], *((yoke_sinks(held[0], np.isfinite(held[1])),)
                                       if "shoulder_held" in records[name] else ()))
        front = hood_front(start, faces, posed, names) if worn.hooded(name) else np.zeros(len(start), bool)
        if front.any():  # its hood's front crossing held where it lies, as its hood's back (`hood_front`)
            held = hood_held(held, start, rest, front, skin, body["weights"], names, body["parents"])
            records[name]["hood_front_held"] = {"points": int(front.sum())}
        print(name, json.dumps(records[name]), flush=True)
        made.append((name, start, rest, faces, held))
    return made, records


def support(start, rest, under, share=PART_SHARE, reach=SUPPORT_REACH_M, gap=SUPPORT_GAP_M):
    """How a sheet's top part (`share` of its `rest` points, highest) is held up as it starts, a recorded measure and
    no gate (#223: a's puffer, whose top slid 24 cm in the walk, stood a median 24.2 mm off what is under it with 49%
    supported; b's jacket 8.6 mm and 87%): {"top_gap_median_m": each top point's distance to the nearest point
    `under` it (the skin and every sheet under it), "top_supported_share": the share with a point of those within
    `reach` of it lying no more than `gap` below it}."""
    start, below = np.asarray(start, float), np.concatenate([np.asarray(points, float) for points in under])
    order = np.argsort(np.asarray(rest, float)[:, 1])
    top = start[order[-max(1, int(round(share * len(order)))):]]
    tree = cKDTree(below)
    near = tree.query_ball_point(top, reach, workers=-1)
    owners = np.repeat(np.arange(len(top)), [len(each) for each in near])
    drop = top[owners, 1] - below[np.concatenate([np.asarray(each, int) for each in near]), 1]
    supported = np.zeros(len(top), bool)
    supported[owners[(drop > 0.0) & (drop <= gap)]] = True
    return {"top_gap_median_m": round(float(np.median(tree.query(top, workers=-1)[0])), 4),
            "top_supported_share": round(float(supported.mean()), 3)}


def refused(records):
    """The garments whose sheet crosses itself or a sheet under it."""
    return [name for name, record in records.items()
            if record["self_crossings"] or any(record["crossings_with_under"].values())]


def under_model(cloth=None):
    """How far a sheet's rest is laid under its model (m): its `cloth`'s drawn build (`sheet_bound.drawn_build`),
    none without one."""
    if cloth is None:
        return 0.0
    from tools.characters.generated import sheet_bound
    return sheet_bound.drawn_build(cloth)


def sheets(body_path, out, rows, closing=CLOSING_M, wrapped=(), worn_on=None, banded=()):
    """`sheets` (module docstring): writes each sheet (a garment in `worn_on` as worn there, `sheets_made`), the led-in
    body and sheets.json; exits refused on a crossing."""
    body = np.load(body_path)
    given = []
    for row in rows:
        name, glb, matrix, *cloth = row.split("=")
        given.append((name, *placed_model(glb, matrix), under_model(*cloth)))
    made, records = sheets_made(body, given, closing, wrapped, worn_on, banded)
    out.mkdir(parents=True, exist_ok=True)
    for name, start, rest, faces, held in made:
        hold = {} if held is None else {"weights": held[0], "tether": held[1], "drop": held_drop(*held[1:3]),
                                        **({"sinks": held[2]} if len(held) > 2 else {})}
        if worn_on and name in worn_on:  # the rest its drawn model is bound on (`made_rest`)
            hold["made"] = worn_on[name][2]
        np.savez(out / f"{name}_sim.npz", points=rest, start=start, faces=faces, **hold)
    np.savez_compressed(out / "led_in.npz", **led_in(body))
    (out / "sheets.json").write_text(json.dumps({"garments": records, "refused": refused(records)}, indent=1))


def job(out, job_path, rows, frames=None):
    """`job` (module docstring): worn.job_of's job on the led-in body with self contact on and no layer projection
    (the sheets start apart; the solver's contact keeps them so)."""
    from tools.characters import garments
    bad = json.loads((out / "sheets.json").read_text())["refused"]
    if bad:
        raise SystemExit(f"refused: the sheets of {', '.join(bad)} cross")
    (out / "fit.json").write_text(json.dumps({}))
    made = worn.job_of(out / "led_in.npz", out, [row.split("=") for row in rows], frames)
    made["self"] = {**garments.DRAPE["self"], "on": True}
    made.pop("layer_gap")
    made["slid_m"], made["part_share"] = TOP_DROP_M, PART_SHARE  # the run stops on a slide (inside/worn.py's `slid`)
    job_path.write_text(json.dumps(made, indent=1))


def rest(run_path, out_path, names):
    """`rest` (module docstring): each garment's crossings with itself and with each garment before it, at the
    settled frame and the standing rest (the clip's first frame)."""
    run = np.load(run_path)
    found = {}
    for stage, key in (("settled", "{}/settled"), ("rest", "{}")):
        sheets_now = []
        for name in names:
            points = run[key.format(name)]
            points = points[0] if points.ndim == 3 else points
            sheet = (np.asarray(points, float), run[f"{name}/faces"].astype(np.int64))
            own, between = crossings_of(sheet, [low for _, low in sheets_now])
            found[f"{stage}/{name}"] = {"self_crossings": own, "crossings_with_under": dict(zip(
                [low for low, _ in sheets_now], between)), "finite": bool(np.isfinite(sheet[0]).all())}
            sheets_now.append((name, sheet))
    found["blown_at"] = int(run["blown_at"])
    pathlib.Path(out_path).write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)


def stretch(points, rest_points, faces):
    """The sheet's edges' lengths over their rest lengths: 99th centile and most."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    ratio = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1) / np.maximum(
        np.linalg.norm(rest_points[edges[:, 0]] - rest_points[edges[:, 1]], axis=1), 1e-9)
    return [round(float(np.quantile(ratio, 0.99)), 3), round(float(ratio.max()), 3)]


def drops(frames, rest_points, skin=None, share=PART_SHARE):
    """How far a garment's top and lowest parts (`share` of its rest points, highest and lowest) sink under where
    they stood at the clip's first frame, at every frame (their mean heights; m, rising negative), less what the skin
    nearest them at that frame sank (`skin`: the body's points at the same frames; none: heights alone), so a walk's
    own bob is no slide: (top, lowest)."""
    frames = np.asarray(frames, float)
    order = np.argsort(rest_points[:, 1])
    count = max(1, int(round(share * len(order))))
    found = []
    for part in (order[-count:], order[:count]):
        heights = frames[:, part, 1].mean(axis=1)
        sunk = heights[0] - heights
        if skin is not None:
            under = np.asarray(skin, float)[:, cKDTree(skin[0]).query(frames[0, part], workers=-1)[1], 1].mean(axis=1)
            sunk = sunk - (under[0] - under)
        found.append([round(float(depth), 4) for depth in sunk])
    return found


def lead_drops(run, name, lead=None):
    """How far a garment's top part sinks from where it settled, through the turn's kept frames (`<name>/turn` at
    `turn_frames`, a run made before 2026-12-15 has none), to the clip's first frame (`drops` from the settled
    points), less the skin's own sinking under it (`lead`: the body's frames from the bind to the clip's start; none:
    heights alone): per frame, or None for a run with no settled points. The clip's own drops start where it
    stands, so a top that slid 9 cm in the turn passed (#223)."""
    if f"{name}/settled" not in run:
        return None
    settled = np.asarray(run[f"{name}/settled"], float)
    turned = np.asarray(run[f"{name}/turn"], float) if f"{name}/turn" in run else np.zeros((0, *settled.shape))
    at = [int(frame) for frame in run["turn_frames"]] if "turn_frames" in run and len(turned) else []
    frames = np.concatenate([settled[None], turned, np.asarray(run[name], float)[:1]])
    skin = None if lead is None else np.asarray(lead, float)[[0, *at, len(lead) - 1]]
    return drops(frames, np.asarray(run[f"{name}/rest"], float), skin)[0]


def hems(run, name, trunk=None):
    """A garment's hem (garments.measure.hem_height over 0, of its `trunk` points: all when None) where it settled,
    at the turn's kept frames (a run with none: left out) and at every clip frame (m). Never at its rest: no film
    draws the rest, and the cloth leaves it at the first substep (b's hoodie's rest hung 1 cm under his jacket's,
    where both settled it stood 2.5 to 2.7 cm over it at every frame read, #223 12-16)."""
    shape = np.asarray(run[f"{name}/rest"], float).shape
    trunk = np.ones(shape[0], bool) if trunk is None else trunk
    frames = [np.asarray(run[key], float).reshape(-1, *shape) for key in (f"{name}/settled", f"{name}/turn")
              if key in run]
    return [round(measure.hem_height(frame[trunk, 1], 0.0), 4)
            for frame in np.concatenate([*frames, np.asarray(run[name], float)])]


def waists(run, name, trunk=None):
    """A garment's top (the HEM_CENTILE highest of its `trunk` points' heights: all when None) at the frames `hems`
    reads (m)."""
    shape = np.asarray(run[f"{name}/rest"], float).shape
    trunk = np.ones(shape[0], bool) if trunk is None else trunk
    frames = [np.asarray(run[key], float).reshape(-1, *shape) for key in (f"{name}/settled", f"{name}/turn")
              if key in run]
    return [round(float(np.percentile(frame[trunk, 1], 100.0 - measure.HEM_CENTILE)), 4)
            for frame in np.concatenate([*frames, np.asarray(run[name], float)])]


def tucked(hem, between, room):
    """Whether a hidden garment's drawn `hem` (m) lies inside a garment worn between it and the one over it: one of
    `between` ((its hem, its top) at the same frame) reaching from `room` under the hem to `room` over it. a's tee's
    hem lies 9 cm under her jeans' top, worn over it: it can never show under her puffer's hem, however near (#223
    12-21, the new walk's gate refused her tee 3 mm over her puffer's at 3 of 310 frames)."""
    return any(low < hem - room and top > hem + room for low, top in between)


def trunk_of(rest, body):
    """Which of a sheet's `rest` points lie on the trunk (their nearest skin point, the `body` in its pictured pose,
    on no arm's bone), as the fit reads a hem (surface_carry.worn_measures)."""
    names = [str(name) for name in body["names"]]
    skin, _ = pictured_pose(body)
    limbs = cloth_mesh.limbs_of(names)[np.argmax(body["weights"], axis=1)]
    return ~np.char.endswith(limbs[cKDTree(skin).query(rest, workers=-1)[1]].astype(str), "arm")


def drawn_hem_drop(rest, model, rest_trunk=None, model_trunk=None):
    """How far a garment's drawn hem hangs under its sheet's (m, under 0 when it stands over it): the hem
    (garments.measure.hem_height) of its sheet's `rest` less that of the `model` the bind lays on that rest (the
    drawn garment's own hem; sheet_bound lays the sheet its drawn build under the model, so the build and hem stacks
    are in it, never typed again), each read on its trunk points (all when None). a's tee's model hem stands 6.9 mm over
    its sheet's, her puffer's 8.8 mm under it (#223 12-16): the sheets' hems alone are not what the film shows."""
    rest, model = np.asarray(rest, float), np.asarray(model, float)
    rest_trunk = np.ones(len(rest), bool) if rest_trunk is None else rest_trunk
    model_trunk = np.ones(len(model), bool) if model_trunk is None else model_trunk
    return round(measure.hem_height(rest[rest_trunk, 1], 0.0) - measure.hem_height(model[model_trunk, 1], 0.0), 4)


def hem_pairs(text):
    """`--hems`' pairs, `<inner>:<outer>,...`: [(inner, outer)]."""
    return [tuple(pair.split(":")) for pair in text.split(",")]


def walked(run, names, skin=None, lead=None, hemmed=(), trunks=None):
    """Each garment's self-crossings, its crossings with every garment under it and its `stretch` at every clip frame
    of the run (its frames after the standing still), and whether it stays on (`drops`: its top part never more than
    TOP_DROP_M under its place at the clip's start, less the `skin`'s own sinking under it; `lead_drops`: nor from
    where it settled to the clip's start, against the `lead` body), the drops read first and the crossings only when
    every garment stays on (the crossings took 34 to 60 minutes on a run whose top had slid, #223), and for each
    (inner, outer[, inner drop, outer drop]) pair `hemmed` how far the inner's drawn hem stands over the outer's
    (`hems`, each of its `trunks`' points by name, all when none, each sheet's hem moved down by its garment's
    `drawn_hem_drop`, none when None: the film shows the drawn hems, #223 12-16) from where it settled through the clip (None at a
    frame whose inner hem lies `tucked` in a garment worn between them)
    (the man's hoodie hung 3 to 5.5 cm under his jacket, #223 layer): {name: {"self", "with <under>": per frame,
    "stretch_p99": per frame, "stretch_most", "top_drop_m",
    "low_drop_m": per frame, "top_drop_most_m", "low_drop_most_m", "stays_on", "lead_drop_m": per lead frame,
    "lead_drop_most_m", "lead_stays_on", "crossings_read", "hem_over_m": {outer: per frame}}}."""
    found = {name: {"self": [], **{f"with {low}": [] for low in names[:names.index(name)]}, "stretch_p99": [],
                    "stretch_most": 0.0} for name in names}
    for name in names:
        top, low = drops(run[name], np.asarray(run[f"{name}/rest"], float), skin)
        found[name].update({"top_drop_m": top, "low_drop_m": low, "top_drop_most_m": max(top),
                            "low_drop_most_m": max(low), "stays_on": bool(max(top) <= TOP_DROP_M)})
        lead_top = lead_drops(run, name, lead)
        if lead_top is not None:
            found[name].update({"lead_drop_m": lead_top, "lead_drop_most_m": max(lead_top),
                                "lead_stays_on": bool(max(lead_top) <= TOP_DROP_M)})
    from tools.characters.generated.surface_carry import LAYER_ROOM_M
    trunks = trunks or {}
    for inner, outer, *dropped in hemmed:
        inner_drop, outer_drop = (*dropped, None, None)[:2]
        drawn = (outer_drop or 0.0) - (inner_drop or 0.0)
        between = [list(zip(hems(run, name, trunks.get(name)), waists(run, name, trunks.get(name))))
                   for name in names[names.index(inner) + 1:names.index(outer)]]
        found[inner].setdefault("hem_over_m", {})[outer] = [
            None if tucked(low - (inner_drop or 0.0), [garment[frame] for garment in between], LAYER_ROOM_M)
            else round(low - high + drawn, 4)
            for frame, (low, high) in enumerate(zip(hems(run, inner, trunks.get(inner)),
                                                    hems(run, outer, trunks.get(outer))))]
    held = all(record["stays_on"] and record.get("lead_stays_on", True) for record in found.values())
    for name in names:
        found[name]["crossings_read"] = held
    for frame in range(len(run[names[0]]) if held else 0):
        sheets_now = []
        for name in names:
            sheet = (np.asarray(run[name][frame], float), run[f"{name}/faces"].astype(np.int64))
            own, between = crossings_of(sheet, [low for _, low in sheets_now])
            record = found[name]
            record["self"].append(own)
            for (low, _), count in zip(sheets_now, between):
                record[f"with {low}"].append(count)
            p99, most = stretch(sheet[0], np.asarray(run[f"{name}/rest"], float), sheet[1])
            record["stretch_p99"].append(p99)
            record["stretch_most"] = max(record["stretch_most"], most)
            sheets_now.append((name, sheet))
    return found


def walk(run_path, out_path, names, body_path=None, hemmed=(), models=None):
    """`walk` (module docstring): `walked` written to `out_path`, with the run's blow-up frame; its drops read against
    the led-in body's skin at the run's frames (`body_path`, its clip start the run's first frame), its hems on the
    trunk (`trunk_of`) when given, and each hemmed garment's model (`models`, by name: the glb the bind lays on its
    sheet) read for its `drawn_hem_drop`."""
    run = np.load(run_path)
    skin = lead = body = None
    trunks = {}
    if body_path is not None:
        body = np.load(body_path)
        start = int(body["clip_start"])
        skin = body["frames"][start:start + len(run[names[0]])]
        lead = body["frames"][:start + 1]
        trunks = {name: trunk_of(made_rest(run, name), body) for pair in hemmed for name in pair[:2]}
    models = models or {}
    hemmed = [(inner, outer, *(model_drop(run, name, models.get(name), trunks.get(name), body)
                               for name in (inner, outer))) for inner, outer in hemmed]
    found = {"garments": walked(run, names, skin, lead, hemmed, trunks), "blown_at": int(run["blown_at"])}
    if "blown_stage" in run:
        found["blown_stage"] = str(run["blown_stage"])
    pathlib.Path(out_path).write_text(json.dumps(found))
    print(json.dumps({name: {key: (max(value, default=None) if isinstance(value, list) else
                                   {low: min((each for each in over if each is not None), default=None)  # None: tucked
                                    for low, over in value.items()} if key == "hem_over_m" else value)
                             for key, value in record.items()}
                      for name, record in found["garments"].items()}), flush=True)


def model_drop(run, name, model, trunk=None, body=None):
    """A garment's `drawn_hem_drop` off the rest the run's sheet binds its model on (`made_rest`) and its `model` glb (on the trunk when the `body` is
    given), None when no model is named."""
    if model is None:
        return None
    points = np.asarray(trimesh.load(model, force="mesh", process=False).vertices, float)
    return drawn_hem_drop(made_rest(run, name), points, trunk, None if body is None else trunk_of(points, body))


def main():
    given = sys.argv[1:]
    if len(given) >= 4 and given[0] == "sheets":
        closing, wrapped, banded = CLOSING_M, (), ()
        if "--wrapped" in given:
            at = given.index("--wrapped")
            wrapped, given = tuple(given[at + 1].split(",")), given[:at] + given[at + 2:]
        if "--banded" in given:
            at = given.index("--banded")
            banded, given = tuple(given[at + 1].split(",")), given[:at] + given[at + 2:]
        if "--closing" in given:
            at = given.index("--closing")
            closing, given = float(given[at + 1]), given[:at] + given[at + 2:]
        return sheets(pathlib.Path(given[1]), pathlib.Path(given[2]), given[3:], closing, wrapped, banded=banded)
    if len(given) >= 6 and given[0] == "dressed":
        closing, wrapped, banded = CLOSING_M, (), ()
        if "--wrapped" in given:
            at = given.index("--wrapped")
            wrapped, given = tuple(given[at + 1].split(",")), given[:at] + given[at + 2:]
        if "--banded" in given:
            at = given.index("--banded")
            banded, given = tuple(given[at + 1].split(",")), given[:at] + given[at + 2:]
        if "--closing" in given:
            at = given.index("--closing")
            closing, given = float(given[at + 1]), given[:at] + given[at + 2:]
        worn_on = worn_in(np.load(given[3]), np.load(given[4]))
        return sheets(pathlib.Path(given[1]), pathlib.Path(given[2]), given[5:], closing, wrapped, worn_on, banded)
    if len(given) >= 4 and given[0] == "job":
        frames = None
        if "--frames" in given:
            at = given.index("--frames")
            frames, given = int(given[at + 1]), given[:at] + given[at + 2:]
        return job(pathlib.Path(given[1]), pathlib.Path(given[2]), given[3:], frames)
    if len(given) >= 4 and given[0] == "rest":
        return rest(given[1], given[2], given[3:])
    if len(given) >= 4 and given[0] == "walk":
        body, hemmed, models = None, (), {}
        while "--drawn" in given:
            at = given.index("--drawn")
            name, model = given[at + 1].split("=", 1)
            models[name], given = model, given[:at] + given[at + 2:]
        if "--body" in given:
            at = given.index("--body")
            body, given = given[at + 1], given[:at] + given[at + 2:]
        if "--hems" in given:
            at = given.index("--hems")
            hemmed = hem_pairs(given[at + 1])
            given = given[:at] + given[at + 2:]
        return walk(given[1], given[2], given[3:], body, hemmed, models)
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
