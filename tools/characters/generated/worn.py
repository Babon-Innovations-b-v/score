"""A generated person's ready-made garments worn as cloth (#223 foundation step 2e): each garment's own TRELLIS.2 model,
as placed on the full-person model (foundation step 2: complete, fitted, its pockets, flaps, buttons, collar and hood
in the model), carried onto the one-skin body (`body.py`) and simulated whole in Newton, its full-detail model drawn
bound to the cloth. No pattern is sewn: the worn shape is the garment.

1. `carried`: the placed model in the body's frame by the similarity body.py's stand applies to the full-person model
   (step 2b's target.py found it from the model's own points before and after: a residual of 4e-14 m).
2. `sim_mesh`: one layer of cloth from the model's shell, made so it cannot have a slit. TRELLIS.2 draws a garment as a
   thin solid, two walls 2 to 5 mm apart, torn by slits where its walls run into each other; a wall taken off it
   straight was full of slits whose strips drifted apart in the run and tore the drawn model bound to them (round 3,
   2026-11-30). So the shell is closed first (`closed_shell`: the level SHELL_REACH_M off its surface on a
   SHELL_VOXEL_M grid, by marching cubes: one watertight surface, slits under twice the reach shut), its outer side
   kept (`outer_side`: faces looking the way the skin's normal does, averaged over neighbours, every patch of either
   side under SIDE_LEAST_M2 given to the other, judged against the body at its bind or as the sleeves hold it,
   whichever parts the sides along the shorter openings), so it is open only where the garment is: the front, the
   hem, the cuffs, the neck and the hood's edge. Remeshed even (`cloth_mesh.remeshed`) and laid back onto the
   model's own surface (`onto_model`: no thickness added), its faces wound to look out (`outward`).
3. `unposed`: a sleeve the model holds at another angle than the body's arm (the hoodie's own picture holds its
   arms lower than the person's) is carried onto the arm as skinning carries it: the arm's turn at the shoulder that
   sets the body's arm inside the sleeve is found, the garment takes the posed body's weights and is moved back to
   the bind, and where TRELLIS.2 fused a sleeve to the trunk's side the faces that move stretches are cut.
   (`sleeves_slimmed`, the photo's sleeve width set round the arm, went: it put 288 to 3,945 crossings into every
   sheet it touched, #223 clean step, 2026-12-02; a sleeve's width is its model's, `layered.py`.) `sleeves_to_wrists`: each sleeve shortened
   along its arm to end SLEEVE_PAST_M past the wrist (the body's SOMA arm is some 11 cm shorter than the full-person
   model's: the jacket's cuffs covered half the hand), an under-garment's UNDER_PAST_M, inside the outer cuff.
4. The labels: a hood lying out over the garment worn over it (`lying_over`, its `over` points) and that garment's
   collar turned down under it (`collar_turned`, a warm start); each garment's whole model carried by its sheet's
   own moves (`wall_carried`).
5. `sheets_fitted` (#223 garment foundation step 8): every sheet fitted at rest in one solve on pieces of MOTOR's
   solver (`../garments/inside/fitting`): onto its model's outer wall, CLEAR_M plus its standoff off the body and the
   drawn shoes, RUN_GAP_M plus both standoffs over the garment under it (a hood's `over` points over it), never
   adding a crossing; a fit that leaves one is refused. Its standoff (`standoff_of`): half its fabric's cloth.json
   thickness, a puffer's loft over it. Nothing is cut or hidden: every face of each model is drawn.
6. `held`: each garment's hold (its skinned place and tether); an inner garment under the outer one held by the
   outer one's weights there (`under_hold`), so the two skinned places move by one blend and never cross.
7. `drawing_of`: the render model's own fitted rest and skin weights, read off its sim mesh as carried (step 2): the
   drawing moves each of its points by its own skinning plus the run's cloth offset off its skinned place, smoothed
   (`blender_worn.py`), so the fit and the run carry its full detail and paint with no surface deform.

    python -m tools.characters.generated.worn fit <body.npz> <out folder> <name>=<placed glb>=<matrix npz> ... --fabrics <name>=<cloth.json row>,... [--person <full-person glb>=<its matrix npz>: the model the trousers' hem is read off,
        `hem_target`; needed when a garment has no sleeves] [--every: each
        garment kept under every one worn over it] [--sleeved <name,...>: garments with sleeves whatever covers_arms
        reads] [--hold-reach <m>: an inner garment held by the outer one only where it lies this near, `under_hold`]
        [--centre-legs: each trouser leg moved onto the body's leg, `legs_centred`] [--as-placed <name,...>: the arm
        pose looked for within AS_PLACED_DEG] [--weld <name,...>: the sim's slits closed, `slits_welded`]
        [--by-sleeve <name,...>: the arm pose read off the sleeve alone, `arm_pose_by_sleeve`] [--inputs-only: stop
        at <out>/fit_inputs.npz, the fit run elsewhere: `fitting`'s module on a card pod]
        (innermost first): <out>/<name>_render.glb (the model in the body's frame), <out>/<name>_sim0.npz (the sim
        mesh as made), <out>/<name>_carried.npz (as carried, on the cloth's own points and faces: the render model's
        binding), <out>/<name>_drawn.glb (the model moved out by its drawn depth, `drawn_out`: the one drawn),
        <out>/<name>_sim.npz (fitted: the run's start and rest, `over`, its points lying out over the garment worn
        over it: a hood, `thickness`, its drawn depth, and `standoff`), <out>/fit_inputs.npz and fit_solved.npz (the
        fit's arrays), <out>/fit.json; exits refused when the fit leaves a crossing.
    python -m tools.characters.generated.worn piece <person glb> <labels npz> <label[,label...]> <out glb>: a
        garment cut out of the full-person model by its labels, its faces painted as another garment left out
        (`piece_of`).
    python -m tools.characters.generated.worn job <body.npz> <fit folder> <job.json> <name>=<cloth.json row> ...
        [--frames n]: the Newton job (tools/characters/garments/inside/worn.py), the cloth values the rows' own
        (`people_cloth.material_of`), the solver's and contact's the garments drape's (`garments.DRAPE`).
    python -m tools.characters.generated.worn draw <body.npz> <body.json> <fit folder> <run.npz> <out folder>
        <name>=<photo>=<photo mask>=<fabric folder>=<sheen> ... [--shoes <shoes.py folder>=<photo>=<photo mask>=
        <fabric folder>=<sheen>]: blender_worn.py's folder (worn.json, frames.npz, each model, its drawing and its
        paint flattened and toned to the photo garment; the shoes and their skin weights, `shoes_drawn`)
        [--arms-in <degrees>: the arms drawn this much further in than the run turned them out, `drawn_frames`]
        [--contrast <most>: the paint's lightness spread widened at most this much, for every garment (by default
        `contrast_most`'s)] [--separate <name,...>: those garments drawn without their faces across a sleeve's cut
        in the sim, `across_cut`].
    python -m tools.characters.generated.worn sheet <drawn folder> <body.npz> <body.json> <run.npz> <out folder>
        <name>=<thickness m> ...: blender_worn.py's folder drawing those garments as the run's own sheet, solidified about
        it at that thickness and subdivided, in a flat colour, the body in the run's own pose (`sheet_folder`).
    python -m tools.characters.generated.worn pattern <body.npz> <body.json> <drape.npz> <out folder>
        <name>=<pattern record npz>=<library fabric folder>=<sheen>=<thickness m>[=<r,g,b sRGB>] ... [--shoes ...]
        [--contrast <most>] [--details <outfit.json>=<score_lib folder>]: blender_worn.py's folder drawing a pattern
        route's run (`../garments/inside/drape.py`;
        <body.npz> the body frames it ran on) as its own sheets in the library fabrics, a grey fabric tinted to the
        colour given, each tile laid on its panels' flat places, and with --details each garment's construction marks
        its outfit entry names (`pattern_folder`); [--quilt <name>=<quilt json>=<score_lib folder>]: that garment drawn
        lofted between the photo's stitch lines with its zips (`quilted_written`; the json: `shares` as `sheet_bound
        quilt` writes them, `quilted` and `zipped` its panels' names).
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy.sparse import coo_matrix, diags
from scipy.spatial import cKDTree

from tools.characters.generated import cloth_mesh

FACING_LEAST = 0.0  # an averaged facing above this is the outer wall
FACING_ROUNDS = 6  # rounds the facing is averaged over neighbouring faces
MAIN_LEAST_M2 = 0.05  # a sim mesh piece under this is a detail riding the cloth, not cloth of its own
THIN_FACES = 40000  # the outer wall's faces before remeshing (some 8 mm edges, under the sim mesh's)
ORIENT_ROUNDS = 20
SHELL_VOXEL_M = 0.004  # the closed shell's grid
SHELL_REACH_M = 0.007  # the closed shell stands this far off the model's surface: a slit under twice this is closed
SIDE_LEAST_M2 = 0.02  # a patch of the closed shell's outer or inner side under this is the other side's (a slit's
# lip, a near-edge-on turn): only the garment's real openings part the two sides
SLIVER_EDGE_M = 0.002  # an edge this short in the thinned wall is collapsed before remeshing
TETHER_M = {"jacket": 0.03, "hoodie": 0.015, "trousers": 0.03,  # the most a point may leave its skinned place (at 5 and 3 cm the jacket hung
# 3.3 cm off its place on the median and sagged through the hoodie at 1500 points, 2026-11-30;
# the hoodie has the jacket's room round it only)
            "puffer": 0.03, "coat": 0.03, "jeans": 0.03, "tee": 0.015, "rollneck": 0.015, "scarf": 0.03}  # the women's
# (#223 wdress): an outer garment as the jacket, one under another as the hoodie
TETHER_LEAST_M = 0.015  # and the least, at the yoke: no point is pinned
YOKE_BONES = ("Spine2", "Chest", "Neck1", "Neck2", "LeftShoulder", "RightShoulder")
YOKE_UNDER_M = 0.06  # the yoke: trunk-weighted cloth over this far under the shoulder joints
WAIST_BAND_M = 0.05  # a garment reaching no shoulder (trousers) hangs from its own top this deep: its waistband
ARM_COVER_M = 0.05  # arm skin this near a garment is in its sleeve
ARM_COVER_SHARE = 0.2  # a garment with this share of the arm's skin in it has sleeves (unposed, drawn to the wrists)
LEG_BONES = {"Left": ("LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase"),
             "Right": ("RightLeg", "RightShin", "RightFoot", "RightToeBase")}
LEGS_APART_M = 0.015  # a centred trouser leg's inner side kept this far off the middle between the legs (`legs_centred`)
LEG_BAND_M = 0.02  # a trouser leg is moved onto the body's leg a slice this tall at a time (`legs_centred`)
LEG_ROUND_BAND_M = 0.01  # a trouser leg's slices this tall when its folds are filled out (`legs_rounded`)
LEG_FOLD_M = 0.006  # ... a point deeper than this inside its slice's outline is in a fold (its walls 2 to 5 mm apart)
LEG_ROUND_REACH_M = 0.005  # ... its move averaged over the points this near
HEM_KEPT_OVER_KNEE_M = 0.10  # a trouser leg's length changes only from the hip down to this far over its knee: the
# slack over the knee and the hem's break over the shoe are the model's own (`legs_lengthened`; #223 garment foundation)
SETTLE_SECONDS = 1.0  # the cloth hangs this long on the still body at its bind before it turns
EDGE_M = 0.008  # the sheet's edge (#223 garment foundation step 8: the sheet is the cloth and the drawn garment, so
# its folds need it finer than the run's 12 mm alone did)
POSE_OUT_DEG = tuple(np.arange(-40.0, 20.1, 2.5))  # the arm turns out (negative: down) tried for a sleeve's pose
SLIT_M = 0.04  # a sim slit's sides this near each other are merged (`slits_welded`, a garment named `--weld`)
SLIT_APART = 12  # ... when they lie more than this many rim steps apart
AS_PLACED_DEG = 10.0  # a garment `as_placed`: its arm pose looked for this near its placing (`sleeves_pose`)
POSE_FORWARD_DEG = tuple(np.arange(-15.0, 15.1, 5.0))  # and forward
ARMPIT_M = 0.12  # arm skin this near its shoulder joint is the armpit's fold, not in a sleeve's fit
POSE_GAIN_M = 0.002  # a found pose is taken only when it sets the arm this much nearer the sleeve on the mean
WEIGHT_ROUNDS = 10  # rounds the carried weights are averaged over the garment's neighbours
PIECE_COLOUR_OFF = 10.0  # a cut-out piece's face this far off its median colour (CIELAB a, b) is not its own
ARM_JUMP = 0.5  # a drawn face whose points' arm shares on the sim differ this much spans a sleeve's cut (`across_cut`)
STRETCH_MOST = 1.3  # a face whose edge carrying the sleeves onto the arms stretches past this many times is cut
SLEEVE_PAST_M = 0.025  # a sleeve ends this far past the wrist joint (the photo's cuffs over the wrist, the hands
# out; at 1 cm the run settled the cuff's rim 0.2 to 0.8 cm short of the joint, its near side 2.5 cm, and the walk
# showed a bare wrist; at 2.5 cm it lies 0.3 to 1.9 cm past through the walk; at 3.5 cm the hoodie's armpit tore in
# the run's turn, #223 step 2i)
UNDER_PAST_M = -0.06  # an under-garment's sleeve ends this far past the wrist joint, inside the outer cuff (its
# ends past the jacket's cuffs were cut, and the drawn cloth bound to them left undrawn, 2026-11-30; ending 2 cm short
# with its drawn depth kept under the jacket's slim cuff, it crossed it at 113 points, at 6 cm 14, step 2g)
SHORT_SLEEVE_SHARE = 0.75  # a sleeve ending short of this share of the shoulder to wrist is a short sleeve (a tee's)
# and is never drawn to the wrist (#223 wdress: drawn in along the arm by a negative share it would be stretched there)
CUFF_M = 0.07  # a sleeve's last this much along the arm is its cuff: shortening moves it whole
UNDER_HOLD_ROUNDS = 4  # rounds the share of an inner point's hold taken from the outer cloth is eased over its cloth
ARMHOLE_M = 0.08  # a sleeve is shortened only from this far down the arm from the shoulder joint
CLEAR_M = 0.004  # the cloth's least room off the skin
DEPTH_MOST_M = 0.015  # a drawn wall this far under the sim surface is still the garment's own (its lining at 7 to 10 mm)
DEPTH_BUMP_M = 0.003  # the most a point's drawn depth stands out of its neighbours' mean
DEPTH_ROUNDS = 4  # rounds a point's drawn depth is averaged over its neighbours
RUN_GAP_M = 0.004  # the run keeps the drawn layers this far apart (at 9 mm between sim surfaces its projection fought
# the tethers: 1200 crossing points, stretch to 3 times, and the cloth blew up at the walk's end, step 2f round 2)
COVER_REACH_M = 0.06  # a body point is under a garment when a ray out along its skin's normal meets one this near (at
# 4 cm the loose sides under the arms, 3 to 5 cm off the chest, kept the skin there drawn and it showed in the walk)
BARE_KEEP_M = 0.04  # ... and drawn still this near the bare skin (a cuff, hem or neckline riding up shows skin)
LAYER_REACH_M = 0.15  # an inner point is under the outer cloth when a ray out from its skin place meets it this near
HUE_KEPT_LEAST = 0.5  # a paint's hue spread is narrowed only when the photo's is under this share of it (`toned_paint`)
CHROMA_LEAST = 2.0  # a paint whose median chroma is under this is grey: toned by a shift (`toned_paint`)
CONTRAST_MOST = 2.0  # the paint's lightness spread is widened toward the photo's at most this many times
PROJECTED_CONTRAST_MOST = 1.0  # ... a paint laid from the garment's own pictures (projected.py) not widened: it holds
# their light and dark already, and at 2 their fold shade read as dark smears on the jacket's sleeves (step2i)
PHOTO_INSET_PX = 25  # the photo garment's mask is read this far in from its edge (the hoodie's took the jacket's edge)
HOOD_UNDER_M = 0.10  # the hood's band reaches this far under the shoulder joints: past the drape's foot (b's 1.40 m,
# 5.5 cm under them; cut at 2 cm, the drape was laid out over his jacket above the cut and inside it under, and his
# sheets crossed 30 times along it). Its own back is never the hood however low the band reaches (`over_own`; read as
# the hood at 15 cm, it crossed the jacket all round the band's edge)
HOOD_HALF_M = 0.20  # and this far either side of the neck
HOOD_FRONT_M = 0.0  # and up to this far in front of the neck's base
OVER_LEAST_M = 0.004  # an inner point in the hood band this far out over the outer cloth as worn lies on it
OVER_ROUNDS = 8
OWN_WALLS = 2  # a hooded garment's point with this many walls of its own model under it (a whole layer, TRELLIS.2's
# two walls) lies over its own body: its hood, never the body under it (`over_own`)
OWN_START_M = 0.0005  # ... counted from this far in from the point (its own faces never met)
FOLD_STEP_DEG = 5.0  # the hood's fold over the collar is read at every this many degrees round the neck
FOLD_SPAN_DEG = 10.0  # from the hood's points within this angle
FOLD_LOW = 0.1  # its low edge: this share of them lie lower
FOLD_MARGIN_DEG = 20.0  # the collar's turn eases to none this far past the hood's side
FOLD_UNDER_M = 0.02  # the collar is turned this far under the hood's fold (the gap and the jacket's drawn depth)
FOLD_BAND_M = 0.01  # the turning line is read off the collar within this much of the cap's height
FOLD_OUT_M = 0.003  # a turned collar lies this far out over the cloth it comes down on (2 cm stood it out as a shelf)
COLLAR_FLARE_M = 0.04  # the collar: the cloth no farther from the neck's axis than its top edge and this; past it the
# shoulder lies flat and is never turned (b's collar flares 3.5 cm from its top edge to the neck joint behind)
SPREAD_NEED = 10.0  # a point's pull toward its own move (`spread`)
SPREAD_ANCHOR = 1.0  # every point's pull toward not moving
ONTO_STEPS = 4  # a point's way to its model read at so many even steps for the skin under it (`onto_model`)
FIT_ROUNDS = 4  # rounds the fit's move carried onto the drawn model is averaged over its welded neighbours
WEIGHT_DRAWN_ROUNDS = 10  # and its carried skin weights
FOLLOW_ROUNDS = 20  # rounds the drawing averages the cloth's offset off its skinned place over the sim mesh (some 5
# cm at its 12 mm edges): the drawn model takes the cloth's swing and sag, never its small crumples
FLAT_SIGMA_M = 0.04  # the paint's broad light and dark is its luminance blurred this far over the garment (the
# check's squares some 6 cm, its lines under 1 cm)
FLAT_VOXEL_M = 0.01
FLAT_RANGE = (0.5, 2.0)  # the most a texel is darkened or lightened by the flattening
SPECK_M = 0.02  # a dark speck or blotch shorter than this every way is dirt and lifted (the check's lines run on)
SPECK_TURNS = 8  # the directions a line is laid in to tell a line from a speck
SPECK_LIFT_MOST = 3.0  # the most a speck's texel is lightened
FOLLOW_OUTER_NEAR_M = 0.02  # an inner sim point this near the outer garment's sim is drawn with its offset
FOLLOW_OUTER_FAR_M = 0.05  # and one this far or more with its own
CLEAR_ROUNDS = 8
SHOE_DOWN = -0.5  # a drawn shoe's face looking further down than this (its sole) is never one a hem is pushed out of
HEM_ROUND_OVER_M = 0.015  # a trouser leg's cloth round it is read this far over its hem's highest point (`hems_over_shoes`)
SHOE_GIRTH_STEP_M = 0.005  # a drawn shoe's girth is read every this far down from its top (`hems_over_shoes`)
CLEAR_SLACK_M = 0.0005
SKIN_LOOKUPS = {}
TRUST_REACH_M = 0.03  # an inner sheet point this near the outer sheet is read against it (`wall_trusted`; the fit's
# layer barrier reaches as far, fitting.CONTACT_REACH_M)
BORN_KEPT = 0.5  # the share of a sheet's own height over the skin its fit starts at (`born_apart`)
FIT_CARD_GB = 4.0  # the fit's card share (`sheets_fitted`)
PUFFER_LOFT_M = 0.002  # a puffer shell's loft over its own thickness kept off what it lies on (`standoff_of`: the
# puffer sits 4.4 mm over the tee at the 1st percentile of its model as placed, step 5)
ARM_BONES = {"Left": ("LeftArm", "LeftForeArm", "LeftHand"), "Right": ("RightArm", "RightForeArm", "RightHand")}
LOFT_LEVELS = 2  # a quilted sheet's triangles cut in four this many times before its loft is laid (`quilted_sheet`:
# the run's 15 mm edges to 4 mm; its tubes round over 2.7 cm from their stitch lines, steepest in the first few mm)
QUILT_RISE_SHARE = 0.054  # a puffer's tube stands this share of its channel out over its stitch lines (#223 wire62,
# read off a's photo, 1.279 px a mm: her sleeves' silhouettes sink 6.0 and 8.1 mm at their stitch line by the elbow and
# 5.5 and 4.8 mm at the next, each between channels some 112 mm apart on average; her body's sides are behind her arms)
QUILT_ROUND_SHARE = 0.18  # ... rising as a quarter round over this share of its channel (the same notches reach their
# crests some 20 mm off the line)
QUILT_FRONT_M = 0.05  # a quilt's shares read on the garment's front within this of the body's middle (as a28's front
# line, sheet_bound.FRONT_REACH_M)
ZIP_UP = 0.7  # an open edge is a zip's line where its flat way lies this near its panel's up (a front's edge, a collar's
# front end; never a hem or a collar's top)
ZIP_PULL_LIFT_M = 0.0003  # the zip's slider and pull laid this far over its teeth


def carried(scene, matrix):
    """The placed garment model (a trimesh scene or mesh) in the body's frame: one textured trimesh."""
    mesh = scene.to_geometry() if hasattr(scene, "to_geometry") else scene
    mesh = mesh.copy()
    mesh.apply_transform(np.asarray(matrix, float))
    return mesh


def adjacency(faces, count):
    """The points' neighbour matrix (row-normalised, sparse) of a triangle mesh."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = np.concatenate([edges, edges[:, ::-1]])
    matrix = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count)).tocsr()
    matrix.data[:] = 1.0
    sums = np.asarray(matrix.sum(axis=1)).ravel()
    return diags(1.0 / np.maximum(sums, 1.0)) @ matrix


def face_adjacency(faces):
    """The faces' neighbour matrix (through a shared edge, row-normalised with the face itself)."""
    mesh = trimesh.Trimesh(np.zeros((faces.max() + 1, 3)), faces, process=False)
    pairs = mesh.face_adjacency
    pairs = np.concatenate([pairs, pairs[:, ::-1], np.repeat(np.arange(len(faces))[:, None], 2, axis=1)])
    matrix = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(faces),) * 2).tocsr()
    sums = np.asarray(matrix.sum(axis=1)).ravel()
    return diags(1.0 / sums) @ matrix


def skin_normals(skin, skin_faces):
    """The skin's point normals (area-weighted)."""
    return np.asarray(trimesh.Trimesh(skin, skin_faces, process=False).vertex_normals)


def facing(points, faces, skin, normals):
    """Each face's normal against the skin's normal at the skin point nearest its centre (cosine)."""
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    face_normals /= np.maximum(np.linalg.norm(face_normals, axis=1, keepdims=True), 1e-20)
    nearest = cKDTree(skin).query(corners.mean(axis=1))[1]
    return np.einsum("ij,ij->i", face_normals, normals[nearest])


def smoothed_facing(values, faces, rounds=FACING_ROUNDS):
    """`values` per face averaged over its neighbours `rounds` times."""
    matrix = face_adjacency(faces)
    for _ in range(rounds):
        values = matrix @ values
    return values


def outward(points, faces, skin, normals):
    """Each piece's faces wound so most of its area looks the skin's way."""
    pieces = cloth_mesh.pieces_of(faces, len(points))
    look = facing(points, faces, skin, normals) * cloth_mesh.areas(points, faces)
    faces = faces.copy()
    for piece in np.unique(pieces):
        mine = pieces == piece
        if look[mine].sum() < 0:
            faces[mine] = faces[mine][:, ::-1]
    return faces


def unoriented(faces):
    """The faces on an edge that two faces share wound the same way (each piece's winding settled first)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    owner = np.tile(np.arange(len(faces)), 3)
    _, inverse, counts = np.unique(edges, axis=0, return_inverse=True, return_counts=True)
    twice = counts[inverse.ravel()] > 1
    return np.unique(owner[twice])


def orientable(points, faces, rounds=ORIENT_ROUNDS):
    """The outer wall cut where it cannot be wound one way (a strip where the outer wall runs on into the inner one
    round a rim makes a piece one-sided): faces left wound against a neighbour after settling are dropped, again
    until none are (gpytoolbox's remesher crashed or ran out of memory on such pieces): (points, faces)."""
    for _ in range(rounds):
        points, faces = cloth_mesh.tidy(points, faces)
        wrong = unoriented(faces)
        if not len(wrong):
            return points, faces
        faces = cloth_mesh.manifold_edges(points, np.delete(faces, wrong, axis=0))
    raise ValueError(f"the outer wall is still not one-sided after {rounds} rounds")


def main_cloth(points, faces, least=MAIN_LEAST_M2):
    """The sim mesh's pieces of at least `least` square metres, renumbered: a drawstring, a flap or a button as its
    own small piece hangs on nothing in the run and fell away (its drawn detail rides the cloth it lies on)."""
    pieces = cloth_mesh.pieces_of(faces, len(points))
    area = np.bincount(pieces, weights=cloth_mesh.areas(points, faces))
    faces = faces[area[pieces] >= least]
    used = np.unique(faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return points[used], number[faces]


def thinned(points, faces, count=THIN_FACES):
    """The outer wall cut down to `count` faces by quadric decimation, its rims kept, then made manifold again and
    the holes that opens closed (`cloth_mesh.holes_closed`: the decimation's degenerate faces and faces on an edge
    shared by three dropped, c's coat's thinned wall had 3 holes where its closed wall had none, and one stayed through
    the remesh into her sheet, #223 12-16) (the remesher took over ten minutes on the 3.5 mm wall's 220k faces and
    was killed at its memory cap)."""
    if len(faces) <= count:
        return points, faces
    mesh = trimesh.Trimesh(points, faces, process=False).simplify_quadric_decimation(face_count=count)
    cleaned = cloth_mesh.tidy(*cloth_mesh_cleaned_faces(np.asarray(mesh.vertices), np.asarray(mesh.faces)))
    return cloth_mesh.tidy(*cloth_mesh_cleaned_faces(*cloth_mesh.holes_closed(*cleaned)))


def cloth_mesh_cleaned_faces(points, faces):
    """Faces with degenerate and duplicate ones dropped and no edge shared by three: (points, faces)."""
    faces = faces[cloth_mesh.areas(points, faces) > cloth_mesh.AREA_LEAST]
    return points, cloth_mesh.manifold_edges(points, faces)


def remeshed(points, faces, edge=EDGE_M):
    """`cloth_mesh.remeshed` a piece at a time, each piece one-sided after its rims are resampled (the whole jacket
    crashed gpytoolbox's remesher while each of its pieces remeshed alone), any face it turned over laid back
    (`cloth_mesh.unfolded`), any corner within the self contact margin of its face's edge across flipped off it
    (`cloth_mesh.caps_flipped`), a corner that near a rim edge cleared off it (`cloth_mesh.rim_caps_cleared`): (points,
    faces)."""
    import subprocess
    import tempfile
    points, faces = orientable(*cloth_mesh.rims_merged(*cloth_mesh.rims_split(points, faces, edge), edge))
    pieces = cloth_mesh.pieces_of(faces, len(points))
    made_points, made_faces, count = [], [], 0
    with tempfile.TemporaryDirectory() as folder:
        given, made = pathlib.Path(folder) / "in.npz", pathlib.Path(folder) / "out.npz"
        for piece in np.unique(pieces):
            mine = faces[pieces == piece]
            if cloth_mesh.areas(points, mine).sum() < cloth_mesh.PIECE_LEAST_M2:
                continue
            used = np.unique(mine)
            number = np.full(len(points), -1)
            number[used] = np.arange(len(used))
            np.savez(given, points=points[used], faces=number[mine])
            subprocess.run([*cloth_mesh.REMESH, str(cloth_mesh.HERE / "cloth_remesh.py"), str(given), str(made),
                            json.dumps({"edge": edge, "rounds": cloth_mesh.REMESH_ROUNDS})], check=True,
                           capture_output=True, timeout=cloth_mesh.REMESH_SECONDS, preexec_fn=cloth_mesh.memory_capped)
            found = np.load(made)
            made_points.append(found["points"].astype(float))
            made_faces.append(found["faces"].astype(int) + count)
            count += len(found["points"])
    made_faces = np.concatenate(made_faces)
    laid = cloth_mesh.unfolded(np.concatenate(made_points), made_faces)
    return cloth_mesh.rim_caps_cleared(*cloth_mesh.caps_flipped(*cloth_mesh.slivers_collapsed(laid, made_faces)))


def closed_shell(points, faces, voxel=SHELL_VOXEL_M, reach=SHELL_REACH_M, closing=0.0, parted=None):
    """One watertight surface round the model's shell: the level `reach` off its surface (its points and faces'
    middles) on a `voxel` grid, by marching cubes, wound outward, with every gap and crease narrower than twice
    `closing` filled (`closed_field`), and left open wherever `parted` (places -> bool, or None) says, closing or not
    (layered.legs_parted: the room between a pair of trousers' legs). TRELLIS.2's shell is torn by slits and its two
    walls run into each other, so a layer taken off it straight was full of slits and its strips drifted apart in the
    run (2026-11-30); the closed surface has none: (points, faces)."""
    from skimage.measure import marching_cubes
    samples = np.concatenate([points, points[faces].mean(axis=1)])
    margin = reach + closing + 3 * voxel
    low = samples.min(axis=0) - margin
    shape = np.ceil((samples.max(axis=0) + margin - low) / voxel).astype(int) + 1
    grid = np.stack(np.meshgrid(*[np.arange(count) for count in shape], indexing="ij"), axis=-1).reshape(-1, 3)
    cap = 3 * reach + closing
    distance = cKDTree(samples).query(low + grid * voxel, distance_upper_bound=cap, workers=-1)[0]
    field = np.minimum(distance, cap).reshape(*shape)
    if closing:
        field = closed_field(field, reach, closing, voxel)
    if parted is not None:
        field = np.where(parted(low + grid * voxel).reshape(*shape), cap, field)
    made, made_faces, _, _ = marching_cubes(field, level=reach, spacing=(voxel,) * 3)
    mesh = trimesh.Trimesh(made + low, made_faces, process=True)
    if mesh.volume < 0:
        mesh.invert()
    return np.asarray(mesh.vertices), np.asarray(mesh.faces)


def closed_field(field, level, closing, voxel):
    """The solid under `field`'s `level` closed by a ball of `closing` (grown by it, then shrunk by it: a gap, slot or
    crease narrower than twice `closing` filled, a bump kept), as a field whose `level` is the closed surface: inside
    the grown solid `level + closing` less the distance to its outside, outside it more, smoothed over one voxel (#223
    clean step: the cloth's remesh folded at the necks a drawstring's gap or a pocket's corner left in the kept side,
    narrower than the cloth's own edge can show)."""
    from scipy.ndimage import distance_transform_edt, gaussian_filter
    grown = field <= level + closing
    inward = distance_transform_edt(grown) * voxel
    outward = distance_transform_edt(~grown) * voxel
    return gaussian_filter(np.where(grown, level + closing - inward, level + closing + outward), 1.0)


def sides_settled(outer, faces, points, least=SIDE_LEAST_M2, rounds=3):
    """The closed shell's outer side (`outer`, per face) with each patch of either side under `least` square metres
    given to the other side, so the two sides meet only along the garment's real openings: the front, the hem, the
    cuffs, the neck and the hood's edge."""
    from scipy.sparse.csgraph import connected_components
    area = cloth_mesh.areas(points, faces)
    pairs = face_adjacency_pairs(faces)
    for _ in range(rounds):
        same = outer[pairs[:, 0]] == outer[pairs[:, 1]]
        joined = pairs[same]
        graph = coo_matrix((np.ones(len(joined)), (joined[:, 0], joined[:, 1])), shape=(len(faces),) * 2)
        patch = connected_components(graph, directed=False)[1]
        small = np.bincount(patch, weights=area)[patch] < least
        if not small.any():
            break
        outer = np.where(small, ~outer, outer)
    return outer


def face_adjacency_pairs(faces):
    """The pairs of faces sharing an edge."""
    return trimesh.Trimesh(np.zeros((faces.max() + 1, 3)), faces, process=False).face_adjacency


def onto_model(points, faces, model, model_faces, reach=SHELL_REACH_M, stiffness=1.0, skin=None, clear=0.0):
    """The outer side laid back onto the model's own surface (the closed shell stands `reach` off it): each point's
    move to the model's nearest surface point (its points and faces' middles), the moves spread over the cloth so a
    slit the shell closed is bridged smoothly, never folded (`stiffness`: spread's, higher keeps the cloth's own edge
    lengths over the model's folds). With the body's `skin` (points, faces), a point whose way to its nearest model
    point passes less than `clear` off it (`signed_off` at ONTO_STEPS steps along it: the model drawn inside the body,
    or round the far side of a foot) is not moved there but carried by the cloth round it: points."""
    samples = np.concatenate([model, model[model_faces].mean(axis=1)])
    nearest = cKDTree(samples).query(points, workers=-1)[1]
    moves = samples[nearest] - points
    need = np.ones(len(points), bool)
    for share in np.linspace(0.0, 1.0, ONTO_STEPS + 1)[1:] if skin is not None else ():
        need &= signed_off(points + share * moves, *skin)[0] >= clear
    return points + spread(moves, need, faces, stiffness=stiffness)


def sides_between(outer, faces, points):
    """The length of the closed shell's edges between its outer and inner sides (m): the garment's openings."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    pairs, edges = mesh.face_adjacency, mesh.face_adjacency_edges
    parted = outer[pairs[:, 0]] != outer[pairs[:, 1]]
    return float(np.linalg.norm(points[edges[parted, 0]] - points[edges[parted, 1]], axis=1).sum())


def outer_side(points, faces, skins, skin_faces):
    """The closed shell's outer side (per face): its faces looking the way the skin's normal does (`facing`, averaged
    over neighbouring faces, `sides_settled`), judged against whichever of `skins` (the body at its bind, and as the
    garment's sleeves hold it) parts the two sides along the shortest openings. At the bind alone the hoodie's
    sleeves (held 7.5 degrees lower than its arms) were cut in strips; posed alone, the jacket's forearm (its sleeve on
    the bind's arm already) was; judged face by face against the nearer of the two, both: (outer mask, {"openings_m":
    per skin})."""
    found = []
    for skin in skins:
        outer = sides_settled(smoothed_facing(facing(points, faces, skin, skin_normals(skin, skin_faces)), faces)
                              > FACING_LEAST, faces, points)
        found.append((sides_between(outer, faces, points), outer))
    return min(found, key=lambda item: item[0])[1], {"openings_m": [round(length, 2) for length, _ in found]}


def side_cloth(shell, side_faces, edge=EDGE_M, closed=None):
    """One side of a closed shell (its faces `side_faces`) made into even cloth: small holes closed, its main pieces,
    thinned, slivers collapsed, any rims `closed` asks for closed there (a callable (points, faces) -> (points,
    faces), on the thinned cloth: closed at the shell's scale, its strip's slivers tore open in the thinning) and
    remeshed at `edge`: (points, faces)."""
    points, faces = main_cloth(*cloth_mesh.holes_closed(*cloth_mesh.tidy(shell, side_faces)))
    points, faces = orientable(*thinned(points, faces))
    points, faces = orientable(*cloth_mesh.slivers_collapsed(points, faces, shortest=SLIVER_EDGE_M, rounds=10))
    if closed is not None:
        points, faces = orientable(*closed(points, faces))
    return remeshed(points, faces, edge)


def sim_mesh(points, faces, skins, skin_faces, edge=EDGE_M):
    """One layer of cloth over the model's shell (module docstring step 2), its sides judged against `skins` (the
    body at its bind and as the garment holds it, `outer_side`): (points, faces)."""
    shell, shell_faces = closed_shell(points, faces)
    outer, _ = outer_side(shell, shell_faces, skins, skin_faces)
    remeshed_points, remeshed_faces = side_cloth(shell, shell_faces[outer], edge)
    remeshed_points = onto_model(remeshed_points, remeshed_faces, points, faces)
    return remeshed_points, outward(remeshed_points, remeshed_faces, skins[0], skin_normals(skins[0], skin_faces))


def drawn_depth(points, faces, model, model_faces, most=DEPTH_MOST_M, rounds=DEPTH_ROUNDS):
    """How deep the drawn model's innermost wall lies under the sim surface at each sim point (m): rays in along the
    point's normal from `most` out, the deepest wall met within `most` under it (TRELLIS.2 draws a garment as two
    walls 2 to 5 mm apart, a lined jacket a second shell 7 to 10 mm in; the sim surface lies on the outer wall,
    `onto_model`), averaged over the point's neighbours, a point whose ray met nothing taking theirs. The drawing
    binds the model this much further out (`fitted`'s binding), so its inner wall lies on the sim surface and the
    layers' gap is a real gap (#223 step 2g: the drawn jacket's walls under its sim took up the run's 4 mm)."""
    normals = np.asarray(trimesh.Trimesh(points, faces, process=False).vertex_normals)
    start = points + most * normals
    mesh = trimesh.Trimesh(model, model_faces, process=False)
    located, ray, _ = mesh.ray.intersects_location(start, -normals, multiple_hits=True)
    under = np.einsum("ij,ij->i", located - start[ray], -normals[ray]) - most
    near = (under > -most) & (under < most)
    depth = np.full(len(points), -np.inf)
    np.maximum.at(depth, ray[near], under[near])
    met = np.isfinite(depth)
    raw = np.where(met, np.maximum(depth, 0.0), 0.0)
    depth, neighbours = raw.copy(), adjacency(faces, len(points))
    for _ in range(rounds):  # a miss takes its neighbours' mean, a met point keeps a share of its own
        share = neighbours @ met.astype(float)
        mean = (neighbours @ (depth * met)) / np.maximum(share, 1e-9)
        depth = np.where(met, 0.5 * depth + 0.5 * np.where(share > 0, mean, depth), np.where(share > 0, mean, 0.0))
        met = met | (share > 0)
    # its own where deeper, by at most DEPTH_BUMP_M: averaged alone, the lining's deep spots stayed 3 mm under the sim;
    # its own alone, a fold met deep pushed a point 1 cm out of its neighbours
    return np.maximum(depth, np.minimum(raw, depth + DEPTH_BUMP_M))


def bound_to(points, faces, model):
    """Each model point's place on the sim surface: the corners of its nearest sim triangle and its shares of them
    (barycentric, clipped onto the triangle)."""
    sim = trimesh.Trimesh(points, faces, process=False)
    _, _, face = trimesh.proximity.closest_point(sim, model)
    corners = faces[face]
    shares = np.clip(trimesh.triangles.points_to_barycentric(points[corners], model), 0.0, None)
    return corners, shares / np.maximum(shares.sum(axis=1, keepdims=True), 1e-12)


def welded_neighbours(model, faces):
    """The model's points welded where they share a place (glTF splits them at texture seams): (each point's welded
    index, the welded points' row-normalised neighbour matrix)."""
    _, inverse = np.unique(np.round(np.asarray(model, float), 6), axis=0, return_inverse=True)
    inverse = inverse.ravel()
    return inverse, adjacency(inverse[np.asarray(faces)], int(inverse.max()) + 1)


def averaged(values, welded, rounds):
    """`values` (points x k) averaged over the model's welded neighbours (`welded_neighbours`) `rounds` times, each
    round half its own and half its neighbours' mean."""
    inverse, neighbours = welded
    count = np.bincount(inverse, minlength=neighbours.shape[0])[:, None]
    merged = np.zeros((neighbours.shape[0], values.shape[1]))
    np.add.at(merged, inverse, values)
    merged /= np.maximum(count, 1)
    for _ in range(rounds):
        merged = 0.5 * merged + 0.5 * (neighbours @ merged)
    return merged[inverse]


def drawing_of(model, model_faces, carried, fitted, faces, weights):
    """How the drawn model follows its cloth with no surface deform (#223 step 2h: Blender's surface deform bound the
    detailed model onto the sim mesh in spikes, shards, ruffled fronts or a pole off the shoulder, however it was
    bound): each model point's place on the sim as carried (`bound_to`), its fitted rest (the model moved by the fit's
    move there, averaged over its welded neighbours FIT_ROUNDS times, so a thin piece rides with what it lies on and
    the turned collar keeps its own shape) and its own skin weights (the sim's, carried and averaged WEIGHT_DRAWN_ROUNDS
    times). The drawing then moves each point by its own skinning plus the cloth's smoothed offset off its skinned
    place (blender_worn.py): (rest, weights, corners, shares)."""
    corners, shares = bound_to(carried, faces, model)
    welded = welded_neighbours(model, model_faces)
    move = np.einsum("pk,pka->pa", shares, (fitted - carried)[corners])
    rest = model + averaged(move, welded, FIT_ROUNDS)
    skin = averaged(np.einsum("pk,pkj->pj", shares, weights[corners]), welded, WEIGHT_DRAWN_ROUNDS)
    skin = np.clip(skin, 0.0, None)
    return rest, skin / np.maximum(skin.sum(axis=1, keepdims=True), 1e-12), corners, shares


def across_cut(model_faces, corners, shares, weights, names, jump=ARM_JUMP):
    """The drawn model's faces that span a cut in its sim mesh between a sleeve and the trunk (a mask): a face whose
    points' arm shares, read off the sim as carried (`drawing_of`'s binding, never averaged), differ by more than
    `jump` (#223 wdress2: `unposed` cut the stairwell woman's puffer sleeves off the webbing TRELLIS.2 fused under her
    arms, but the drawn webbing, its points bound some to the sleeve and some to the side, stretched between them and
    crumpled into a lump at her side and back as she walked). A sim with no cut is smoothed over its cloth
    (`held`'s weights) and has no such face."""
    carried = np.einsum("pk,pkj->pj", shares, weights[corners])
    spans = np.zeros(len(model_faces), bool)
    for bones in ARM_BONES.values():
        arm = carried[:, [names.index(bone) for bone in bones]].sum(axis=1)[model_faces]
        spans |= arm.max(axis=1) - arm.min(axis=1) > jump
    return spans


def outer_followed(inner, outer, outer_faces, near=FOLLOW_OUTER_NEAR_M, far=FOLLOW_OUTER_FAR_M):
    """Each inner sim point's place on the outer garment's sim (as fitted) and how much of the outer cloth's offset
    it takes in the drawing: all within `near` of it, none past `far` (#223 step 2h: each smoothed on its own, the
    drawn hoodie came through the jacket's front in the walk where the run had kept them apart): (corners, shares,
    share)."""
    corners, shares = bound_to(outer, outer_faces, inner)
    distance = np.linalg.norm(np.einsum("pk,pka->pa", shares, outer[corners]) - inner, axis=1)
    return corners, shares, np.clip((far - distance) / (far - near), 0.0, 1.0)


def drawn_out(model, points, faces, depth):
    """The drawn model's points moved out by the sim's drawn depth (`drawn_depth`) along its normal, both read at the
    nearest place on the sim surface (as carried, the model's binding), so the model's inner wall lies on the sim
    surface. Moving the binding in instead, the surface deform drew the cloth in spikes (#223 step 2g round 1)."""
    sim = trimesh.Trimesh(points, faces, process=False)
    corners, shares = bound_to(points, faces, model)
    normals = np.einsum("pk,pka->pa", shares, np.asarray(sim.vertex_normals)[corners])
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    return model + normals * np.einsum("pk,pk->p", shares, depth[corners])[:, None]


def spread(moves, need, faces, stiffness):
    """Moves (points x 3) the `need` points must make, carried over the cloth smoothly: the moves d that keep
    SPREAD_NEED * sum over `need` |d - move|^2 + SPREAD_ANCHOR * sum |d|^2 + stiffness * sum over edges |d_i - d_j|^2
    least (a sparse solve a coordinate), so a region moves together (`onto_model`: a slit the shell closed bridged,
    never folded). No longer the fit's push smoother: the fit is one solve, `sheets_fitted`."""
    from scipy.sparse.linalg import factorized
    count = len(moves)
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)
    weights = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count)).tocsr()
    weights = weights + weights.T
    laplacian = diags(np.asarray(weights.sum(axis=1)).ravel()) - weights
    held = SPREAD_NEED * need.astype(float) + SPREAD_ANCHOR
    solve = factorized((diags(held) + stiffness * laplacian).tocsc())
    return np.column_stack([solve(SPREAD_NEED * need * moves[:, axis]) for axis in range(3)])


def skin_lookup(skin, skin_faces):
    """The skin's points' tree and normals, made once a skin (the fit asks thousands of times)."""
    key = (id(skin), len(skin), len(skin_faces))
    if SKIN_LOOKUPS.get("key") != key:
        SKIN_LOOKUPS.update(key=key, tree=cKDTree(skin), normals=skin_normals(skin, skin_faces))
    return SKIN_LOOKUPS["tree"], SKIN_LOOKUPS["normals"]


def signed_off(points, skin, skin_faces):
    """Each point's height off the skin along the skin's normal at its nearest skin point (m, negative inside), that
    point and its normal: the skin's points lie some 5 mm apart, so this is the distance to within about a millimetre
    (trimesh's exact signed distance took most of a ten-minute fit)."""
    tree, normals = skin_lookup(skin, skin_faces)
    nearest = tree.query(points)[1]
    return np.einsum("ij,ij->i", points - skin[nearest], normals[nearest]), skin[nearest], normals[nearest]


def turned_about(axis, degrees):
    """The rotation (3 x 3) by `degrees` about the unit `axis`."""
    from scipy.spatial.transform import Rotation
    return Rotation.from_rotvec(np.radians(degrees) * np.asarray(axis, float)).as_matrix()


def arm_posed(joints, names, side, out_deg, forward_deg):
    """The bind's joint matrices (joints x 4 x 4) with the arm on `side` turned at its shoulder `out_deg` away from
    the trunk (about the body's forward axis, z) and `forward_deg` forward (about x)."""
    shoulder = joints[names.index(ARM_BONES[side][0])][:3, 3]
    sign = 1.0 if shoulder[0] > 0 else -1.0  # the arm on +x turns out by a turn about +z
    turn = turned_about([1.0, 0.0, 0.0], -forward_deg) @ turned_about([0.0, 0.0, 1.0], sign * out_deg)
    move = np.eye(4)
    move[:3, :3], move[:3, 3] = turn, shoulder - turn @ shoulder
    posed = joints.copy()
    for bone in ARM_BONES[side]:
        posed[names.index(bone)] = move @ joints[names.index(bone)]
    return posed


def skinned(skin, weights, joints, posed):
    """The skin (points x 3) at the bind moved to `posed` (joints x 4 x 4) by its weights."""
    moves = posed @ np.linalg.inv(joints)
    placed = np.einsum("jab,pb->pja", moves[:, :3, :3], skin) + moves[None, :, :3, 3]
    return np.einsum("pj,pja->pa", weights, placed)


def arm_pose_of(points, skin, weights, joints, names, side, outs=POSE_OUT_DEG, forwards=POSE_FORWARD_DEG,
                bones=None):
    """The turn of the arm on `side` (out, forward degrees) that sets the body's arm inside the garment's sleeve: the
    one whose arm skin (past the shoulder's fold; on `bones`, the whole arm's by default) lies nearest the garment's
    points on the mean."""
    tree = cKDTree(points)
    bones = [names.index(bone) for bone in (ARM_BONES[side] if bones is None else bones)]
    shoulder = joints[bones[0]][:3, 3]
    arm = (weights[:, bones].sum(axis=1) > 0.9) & (np.linalg.norm(skin - shoulder, axis=1) > ARMPIT_M)
    found = []
    for out in outs:
        for forward in forwards:
            posed = arm_posed(joints, names, side, out, forward)
            moved = skinned(skin[arm], weights[arm], joints, posed)
            found.append((float(tree.query(moved)[0].mean()), out, forward))
    return min(found)


def sleeve_alone(points, faces, joints, names, side):
    """The garment's sleeve on `side` (a mask over its points): those reached over the cloth from its cuff (the rim
    whose middle lies nearest the hand joint) within the arm's length, shoulder to hand, and past ARMPIT_M from the
    shoulder joint (#223 wdress2: a long coat's wide side panels, hanging by the hand, are no sleeve)."""
    from scipy.sparse.csgraph import dijkstra
    bones = ARM_BONES[side]
    shoulder, hand = (joints[names.index(bones[index])][:3, 3] for index in (0, 2))
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    lengths = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1)
    graph = coo_matrix((lengths, (edges[:, 0], edges[:, 1])), shape=(len(points), len(points))).tocsr()
    cuff = min(cloth_mesh.rims(faces), key=lambda loop: float(np.linalg.norm(points[loop].mean(axis=0) - hand)))
    arm = float(np.linalg.norm(hand - shoulder))
    reached = dijkstra(graph, indices=cuff, min_only=True, limit=arm)
    return (reached < arm) & (np.linalg.norm(points - shoulder, axis=1) > ARMPIT_M)


def to_bone(points, start, end):
    """Each point's distance to the bone from `start` to `end` (a segment)."""
    along = end - start
    share = np.clip((points - start) @ along / max(float(along @ along), 1e-12), 0.0, 1.0)
    return np.linalg.norm(points - (start + share[:, None] * along), axis=1)


def arm_pose_by_sleeve(sleeve, joints, names, side, outs=POSE_OUT_DEG, forwards=POSE_FORWARD_DEG):
    """The turn of the arm on `side` (out, forward degrees) that sets its bones down the middle of the `sleeve`'s
    points (`sleeve_alone`): the one whose upper arm and forearm the sleeve's points lie nearest on the mean, so the
    arm runs inside the tube rather than along its wall (#223 wdress2: scored by the arm skin's distance to every coat
    point, the older woman's arm was turned 25 degrees down onto the coat's side panels; scored by the skin's distance
    to the sleeve alone, it lay on the sleeve's wall and her forearm came out through it): (mean m, out, forward)."""
    found = []
    for out in outs:
        for forward in forwards:
            posed = arm_posed(joints, names, side, out, forward)
            at = [posed[names.index(bone)][:3, 3] for bone in ARM_BONES[side]]
            found.append((float(np.minimum(to_bone(sleeve, at[0], at[1]), to_bone(sleeve, at[1], at[2])).mean()),
                          out, forward))
    return min(found)


def covers_arms(points, skin, weights, names, joints):
    """Whether the garment has sleeves: ARM_COVER_SHARE or more of the arms' skin past the armpit within
    ARM_COVER_M of it (trousers have none, and their arm pose found, the arms turned down onto the thighs, carried
    the trousers back with the hands' weights)."""
    tree = cKDTree(points)
    found = []
    for bones in ARM_BONES.values():
        shoulder = joints[names.index(bones[0])][:3, 3]
        arm = (weights[:, [names.index(bone) for bone in bones]].sum(axis=1) > 0.9) & (
            np.linalg.norm(skin - shoulder, axis=1) > ARMPIT_M)
        found.append(np.mean(tree.query(skin[arm])[0] < ARM_COVER_M))
    return min(found) >= ARM_COVER_SHARE


def legs_centred(points, skin, weights, joints, names, band=LEG_BAND_M, apart=LEGS_APART_M):
    """Each trouser leg moved across (x and z) onto the body's leg: the full-person model the garment was placed on
    stands with its feet wider apart than the body's SOMA legs (#223 wdress: the stairwell woman's wide jeans stood 10
    cm out of her shins, each shin through the leg's inner side). A leg's points (its side of the hip joints' middle)
    in each `band` of height take the move from their slice's middle to the body leg's skin's middle there, never so
    far in that the slice's inner side comes nearer the middle than `apart` (#223 wdress2: centred on legs 20 cm
    apart, her wide legs' inner sides met, the closed shell joined them and the walk stretched them 22 times), eased
    in from none at the hip joint to all at the knee: (points, {side: the most a point moved, m})."""
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    moved, found = points.copy(), {}
    for side, bones in LEG_BONES.items():
        hip, knee = (float(joints[names.index(bone)][1, 3]) for bone in bones[:2])
        sign = np.sign(joints[names.index(bones[0])][0, 3] - middle)
        leg_skin = skin[(weights[:, [names.index(bone) for bone in bones]].sum(axis=1) > 0.5)]
        mine = (sign * (points[:, 0] - middle) > 0) & (points[:, 1] < hip)
        if not mine.any() or not len(leg_skin):
            continue
        shift = np.zeros((len(points), 3))
        for low in np.arange(points[mine, 1].min(), hip, band):
            here = mine & (points[:, 1] >= low) & (points[:, 1] < low + band)
            near = (leg_skin[:, 1] >= low - band) & (leg_skin[:, 1] < low + 2 * band)
            if not here.any() or not near.any():
                continue
            cloth = 0.5 * (points[here].min(axis=0) + points[here].max(axis=0))
            body = 0.5 * (leg_skin[near].min(axis=0) + leg_skin[near].max(axis=0))
            across = body[0] - cloth[0]
            inner = float((sign * (points[here, 0] + across - middle)).min())
            across += sign * max(apart - inner, 0.0)  # the legs kept apart at the middle
            shift[here, 0], shift[here, 2] = across, body[2] - cloth[2]
        share = np.clip((hip - points[:, 1]) / max(hip - knee, 1e-6), 0.0, 1.0)[:, None]
        moved += share * shift
        found[side] = round(float(np.linalg.norm(share * shift, axis=1).max()), 3)
    return moved, found


def legs_rounded(points, joints, names, band=LEG_ROUND_BAND_M, fold=LEG_FOLD_M, reach=LEG_ROUND_REACH_M):
    """Each trouser leg under the knee filled out where it folds deeper than `fold` into itself: a leg's points (its
    side of the hip joints' middle) in each `band` of height lying deeper than `fold` inside the convex outline of
    their slice (x and z) moved out from the slice's middle by the excess, averaged over the points within `reach`
    (so a fold's two walls move together). #223 wdress2: TRELLIS.2 made the stairwell woman's wide jeans with each
    inner hem folded 5 cm in behind its front panel, drawn as a slit up the inner hem however its sim was closed:
    (points, {side: the most a point moved, m})."""
    from scipy.spatial import ConvexHull
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    shift, found = np.zeros_like(points), {}
    for side, bones in LEG_BONES.items():
        knee = float(joints[names.index(bones[1])][1, 3])
        sign = np.sign(joints[names.index(bones[0])][0, 3] - middle)
        mine = (sign * (points[:, 0] - middle) > 0) & (points[:, 1] < knee)
        if not mine.any():
            continue
        for low in np.arange(points[mine, 1].min(), knee, band):
            here = np.flatnonzero(mine & (points[:, 1] >= low) & (points[:, 1] < low + band))
            if len(here) < 8:
                continue
            flat = points[here][:, [0, 2]]
            hull = ConvexHull(flat)
            depth = -(flat @ hull.equations[:, :2].T + hull.equations[:, 2]).max(axis=1)  # inside the outline, m
            outward = flat - flat.mean(axis=0)
            outward /= np.maximum(np.linalg.norm(outward, axis=1, keepdims=True), 1e-9)
            excess = np.maximum(depth - fold, 0.0)
            shift[here[:, None], [0, 2]] = outward * excess[:, None]
        moving = np.flatnonzero(mine)
        if len(moving):
            tree = cKDTree(points[moving])
            near = tree.query_ball_point(points[moving], reach)
            averaged_shift = np.array([shift[moving[group]].mean(axis=0) for group in near])
            shift[moving] = averaged_shift
            found[side] = round(float(np.linalg.norm(averaged_shift, axis=1).max()), 3)
    return points + shift, found


def hem_target(person, garment, skin, joints, names):
    """Each trouser leg's hem over the floor as the TRELLIS.2 model wears it (#223 garment foundation step 7: the photo's
    hem read off the shoe mask took the hem for the boot's top wherever the trousers cover the shoe, so her hems, worn
    over the boots in her photo, came out ending at the boots' top): the garment model's lowest point on the leg's side
    (`garment`, points in the body's frame) over the full-person model's lowest there (`person`, its shoe's sole),
    scaled by the leg's length over the floor (the hip joint's height over the skin's lowest, the shod body's sole)
    against the same hip's height over the model's sole: {side: m over the floor}."""
    floor = float(skin[:, 1].min())
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    found = {}
    for side, bones in LEG_BONES.items():
        hip = joints[names.index(bones[0])][:3, 3]
        sign = np.sign(hip[0] - middle)
        leg, sole = garment[sign * (garment[:, 0] - middle) > 0], person[sign * (person[:, 0] - middle) > 0]
        if not len(leg) or not len(sole):
            continue
        model_floor = float(sole[:, 1].min())
        found[side] = float(leg[:, 1].min() - model_floor) * (hip[1] - floor) / (hip[1] - model_floor)
    return found


def legs_lengthened(points, skin, weights, joints, names, targets, kept=HEM_KEPT_OVER_KNEE_M):
    """Each trouser leg shortened (or let out) so its lowest point stands its `targets` side's height over the floor
    (the skin's lowest, the shod body's: the shoes' soles; `hem_target`): the length comes out evenly over the leg
    from its hip joint down to `kept` over its knee, and everything under that moves up whole, so the slack over the
    knee and the hem's shape are the model's own and its spare length breaks on the shoe in the run (#223 garment
    foundation: drawn in under the knee, or the bottom 8 cm laid flat, the older woman's trousers had no slack left
    over the knee, stretched to 4 times it as the knee bent, and rolled and tore at the ankle): (points, {side:
    [lowest over the floor before, after, m]})."""
    tree = cKDTree(skin)
    floor = float(skin[:, 1].min())
    moved, found = points.copy(), {}
    for side, bones in LEG_BONES.items():
        if side not in targets:
            continue
        hip = float(joints[names.index(bones[0])][1, 3])
        low_end = float(joints[names.index(bones[1])][1, 3]) + kept
        leg = (weights[tree.query(points)[1]][:, [names.index(bone) for bone in bones]].sum(axis=1) > 0.5) & (
            points[:, 1] < hip)
        if not leg.any():
            continue
        lowest = float(points[leg, 1].min())
        raise_by = floor + targets[side] - lowest
        share = (hip - low_end - raise_by) / (hip - low_end)
        band, under = leg & (points[:, 1] >= low_end), leg & (points[:, 1] < low_end)
        moved[band, 1] = hip - (hip - points[band, 1]) * share
        moved[under, 1] = points[under, 1] + raise_by
        found[side] = [round(lowest - floor, 3), round(float(moved[leg, 1].min()) - floor, 3)]
    return moved, found


def off_shoes(points, body, clear=CLEAR_M, down=SHOE_DOWN):
    """Every point inside a drawn shoe (`shoes.in_body`'s `shoe/bind` and `shoe/faces`; none without them) moved out to
    `clear` off it the shorter way of two, never down: out through its nearest face where that face looks less down than
    `down` (its normal's height), or straight up through the shoe's top; each point moved alone (the fit's shape term,
`sheets_fitted`, then carries its neighbours with it). #223 garment foundation step
    7: the older woman's trousers, worn over her boots as the model wears them, ran up to 2.6 cm into the boots'
    fronts; pushed out of the shod skin (the hidden skin moved out, 2 cm between its points) along its nearest point's
    normal, they went down through the soles and stood 1.3 cm under the floor: (points, how many points had to
    move)."""
    if "shoe/bind" not in body:
        return points, 0
    shoe = trimesh.Trimesh(np.asarray(body["shoe/bind"], float), np.asarray(body["shoe/faces"]), process=False)
    count = 0
    for _ in range(CLEAR_ROUNDS):
        near = np.flatnonzero(((points >= shoe.bounds[0]) & (points <= shoe.bounds[1])).all(axis=1))
        if not len(near):
            break
        hits, rays, _ = shoe.ray.intersects_location(points[near], np.tile([0.0, 1.0, 0.0], (len(near), 1)),
                                                     multiple_hits=True)
        above = hits[:, 1] > points[near][rays, 1]
        crossings = np.bincount(rays[above], minlength=len(near))
        inside = crossings % 2 == 1
        if not inside.any():
            break
        exit_y = np.full(len(near), np.inf)
        np.minimum.at(exit_y, rays[above], hits[above, 1])
        closest, _, triangles = trimesh.proximity.closest_point(shoe, points[near])
        normals = shoe.face_normals[triangles]
        through = np.linalg.norm(points[near] - closest, axis=1) + clear
        lift = exit_y - points[near][:, 1] + clear
        sideways = (normals[:, 1] > down) & (through < lift)
        moves = np.zeros_like(points)
        moved = near[inside]
        moves[moved] = np.where(sideways[inside][:, None], normals[inside] * through[inside][:, None],
                                np.c_[np.zeros(len(moved)), lift[inside], np.zeros(len(moved))])
        count = max(count, int(inside.sum()))
        points = points + moves
    return points, count


def legs_ended(points, faces, skin, joints, names):
    """Each trouser leg's sim mesh ended over its holes under the knee (#223 garment foundation, the older woman: her
    trousers' model reaches 1.5 cm over the floor, round her boots, and the sim mesh laid over the body lays nothing
    from the feet (`cloth_mesh.UNLAID`), so each leg held two or three holes round the ankle (rims 17 to 39 cm, 9 to
    10 cm over the floor) over a band hung on a few faces; in the walk the band tore and the boot showed through it).
    A leg with a rim under its knee besides its hem (the lowest) loses its faces with a point under the highest such
    rim's top, and pieces left go (`main_cloth`): (points, faces, {side: the cut's height over the floor})."""
    floor = float(skin[:, 1].min())
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    loops = [np.asarray(loop) for loop in cloth_mesh.rims(faces)]
    side_of_face = np.sign(points[faces, 0].mean(axis=1) - middle)
    dropped, found = np.zeros(len(faces), bool), {}
    for side, bones in LEG_BONES.items():
        sign = np.sign(joints[names.index(bones[0])][0, 3] - middle)
        knee = float(joints[names.index(bones[1])][1, 3])
        under = sorted((loop for loop in loops if np.sign(points[loop, 0].mean() - middle) == sign
                        and points[loop, 1].max() < knee), key=lambda loop: points[loop, 1].mean())
        if len(under) < 2:
            continue
        cut = max(float(points[loop, 1].max()) for loop in under[1:])
        dropped |= (side_of_face == sign) & (points[faces, 1].min(axis=1) < cut)
        found[side] = round(cut - floor, 3)
    if not found:
        return points, faces, found
    points, faces = main_cloth(points, faces[~dropped])
    return points, faces, found


def shoe_girth(shoe, height):
    """A drawn shoe's girth at `height`: the length round the convex hull of its cut there, seen from above (0 where
    the plane misses it)."""
    from scipy.spatial import ConvexHull
    cut = trimesh.intersections.mesh_plane(shoe, [0.0, 1.0, 0.0], [0.0, height, 0.0]).reshape(-1, 3)[:, [0, 2]]
    if len(np.unique(cut, axis=0)) < 3:
        return 0.0
    return float(ConvexHull(cut, qhull_options="QJ").area)  # QJ: a cut along a line still gives its hull


def cloth_round(points, faces, height):
    """The length of a sim mesh's cut at `height` (a trouser leg's cloth round it there, its folds included)."""
    cut = trimesh.intersections.mesh_plane(trimesh.Trimesh(points, faces, process=False), [0.0, 1.0, 0.0],
                                           [0.0, height, 0.0])
    return float(np.linalg.norm(cut[:, 0] - cut[:, 1], axis=1).sum())


def hems_over_shoes(targets, points, faces, body, names, over=HEM_ROUND_OVER_M, step=SHOE_GIRTH_STEP_M,
                    clear=CLEAR_M, hull=False):
    """Each trouser leg's hem target (`hem_target`, its lowest point's m over the floor) raised to where the leg goes
    over the drawn shoe (`shoes.in_body`'s `shoe/bind`, `shoe/faces`): the lowest height, going down from the shoe's
    top in `step`s, at which the leg moved down whole still holds the shoe at every level, the shoe's girth there
    (`shoe_girth`) and the cloth's room off it (2 pi `clear`) within the leg's own length round it: its hem's (the
    leg's lowest rim, at its middle height) and its cloth's round it (`cloth_round`) from `over` over the hem's
    highest point up a shoe's height. #223 garment foundation: the older woman's trousers, 39 cm round, were laid
    1.5 cm over the floor round boots 69 cm round at the instep; pushed out of them they wrapped the foot, stretched to
    1.6 and rode up the shaft as she walked. With `hull` (a drawn model, `layered.legs_let_down`: two walls and stray
    rims, c's cut legs two rims each, b's left one of 292 points, a's right a 4-point hole taken for its hem) the leg's
    round is its cut's convex girth (`shoe_girth`) from `over` over its lowest point up a shoe's height: read by length
    both walls count, b's left leg read as going round his shoe 4 mm over the floor and a's right not at all (raised
    to the shoe's top). ({side: target}, {side: the least height}); unchanged without drawn shoes."""
    if "shoe/bind" not in body:
        return targets, {}
    shoe = trimesh.Trimesh(np.asarray(body["shoe/bind"], float), np.asarray(body["shoe/faces"]), process=False)
    joints = body["joints"]
    floor = float(np.asarray(body["bind"])[:, 1].min())
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    loops = [np.asarray(loop) for loop in cloth_mesh.rims(faces)]
    raised, least = dict(targets), {}
    for side, bones in LEG_BONES.items():
        sign = np.sign(joints[names.index(bones[0])][0, 3] - middle)
        own = np.sign(shoe.triangles_center[:, 0] - middle) == sign
        leg_faces = faces[np.sign(points[faces, 0].mean(axis=1) - middle) == sign]
        hems = [loop for loop in loops if np.sign(points[loop, 0].mean() - middle) == sign]
        if side not in targets or not own.any() or not len(leg_faces) or not (hems or hull):
            continue
        mine = trimesh.Trimesh(shoe.vertices, shoe.faces[own], process=False)
        top = float(mine.vertices[np.unique(mine.faces), 1].max())
        heights = np.arange(floor, top + step, step)
        girths = np.array([shoe_girth(mine, height) for height in heights]) + 2.0 * np.pi * clear
        lowest = float(points[np.unique(leg_faces), 1].min())
        if hull:
            leg = trimesh.Trimesh(points, leg_faces, process=False)
            levels = np.arange(lowest + over, lowest + over + top - floor, step)
            rounds = np.array([shoe_girth(leg, level) for level in levels])
        else:
            hem = min(hems, key=lambda loop: points[loop, 1].mean())
            levels = np.arange(points[hem, 1].max() + over, points[hem, 1].max() + over + top - floor, step)
            rounds = np.r_[np.linalg.norm(points[hem] - np.roll(points[hem], -1, axis=0), axis=1).sum(),
                           [cloth_round(points, leg_faces, level) for level in levels]]
            levels = np.r_[points[hem, 1].mean(), levels]
        height = top - floor
        while height - step > 0 and (np.interp(levels - (lowest - floor - height + step), heights, girths,
                                               left=0.0, right=0.0) <= rounds).all():
            height -= step
        least[side] = round(height, 4)
        raised[side] = max(targets[side], height)
    return raised, least


def shoe_tops(body, names):
    """Each drawn shoe's top over the floor (the skin's lowest), the hem's check (`shoes.in_body`'s `shoe/bind` in the
    shod body; none without it): {side: m}."""
    if "shoe/bind" not in body:
        return {}
    shoe, joints = np.asarray(body["shoe/bind"], float), body["joints"]
    floor = float(body["bind"][:, 1].min())
    middle = 0.5 * (joints[names.index(LEG_BONES["Left"][0])][0, 3] + joints[names.index(LEG_BONES["Right"][0])][0, 3])
    return {side: round(float(shoe[np.sign(shoe[:, 0] - middle) == np.sign(
        joints[names.index(bones[0])][0, 3] - middle), 1].max()) - floor, 4) for side, bones in LEG_BONES.items()}


def sleeves_pose(points, skin, weights, joints, names, most=None, faces=None):
    """The bind's joints with each arm turned as the garment's sleeve holds it (`arm_pose_of`, or with the cloth's
    `faces` given `arm_pose_by_sleeve` on `sleeve_alone`; kept at the bind unless the turn sets the arm POSE_GAIN_M
    nearer): (joints x 4 x 4, {side: [out, forward, mean miss m]})."""
    posed, pose = joints.copy(), {}
    for side in ARM_BONES:
        outs, forwards = ((POSE_OUT_DEG, POSE_FORWARD_DEG) if most is None else
                          ([turn for turn in POSE_OUT_DEG if abs(turn) <= most],
                           [turn for turn in POSE_FORWARD_DEG if abs(turn) <= most]))
        if faces is not None:
            sleeve = points[sleeve_alone(points, faces, joints, names, side)]
            miss, out, forward = arm_pose_by_sleeve(sleeve, joints, names, side, outs, forwards)
            kept_miss = arm_pose_by_sleeve(sleeve, joints, names, side, (0.0,), (0.0,))[0]
        else:
            miss, out, forward = arm_pose_of(points, skin, weights, joints, names, side, outs, forwards)
            kept_miss = arm_pose_of(points, skin, weights, joints, names, side, (0.0,), (0.0,))[0]
        if kept_miss - miss < POSE_GAIN_M:  # the sleeve already holds the arm's own pose
            miss, out, forward = kept_miss, 0.0, 0.0
        pose[side] = [float(out), float(forward), round(miss, 4)]
        side_posed = arm_posed(joints, names, side, out, forward)
        for bone in ARM_BONES[side]:
            posed[names.index(bone)] = side_posed[names.index(bone)]
    return posed, pose


def unposed(points, faces, skin, weights, joints, names, most=None, by_sleeve=False):
    """The garment's sleeves carried onto the body's arms (module docstring step 3): the arms' pose the garment's
    sleeves hold found (`arm_pose_of`; `by_sleeve`, `arm_pose_by_sleeve` on the sleeve alone), each garment point
    given the weights of the posed body's nearest skin point and moved back to the bind with them, then the faces that
    moving stretched past STRETCH_MOST cut (a sleeve TRELLIS.2 fused to the trunk's side under the arm): (the kept
    points as given, as moved, their faces, {side: [out, forward, mean miss m]})."""
    posed, pose = sleeves_pose(points, skin, weights, joints, names, most, faces if by_sleeve else None)
    posed_skin = skinned(skin, weights, joints, posed)
    if all(pose[side][:2] == [0.0, 0.0] for side in ARM_BONES):
        pose["cut_faces"] = 0
        return points, points, faces, pose
    moved = pose_carried(points, faces, posed_skin, weights, posed, joints)
    before, after = cloth_mesh.edge_lengths(points, faces), cloth_mesh.edge_lengths(moved, faces)
    kept = (after / np.maximum(before, 1e-9)).max(axis=1) < STRETCH_MOST
    pose["cut_faces"] = int((~kept).sum())
    kept_faces = faces[kept]
    pieces = cloth_mesh.pieces_of(kept_faces, len(points))
    area = np.bincount(pieces, weights=cloth_mesh.areas(moved, kept_faces))
    kept_faces = kept_faces[area[pieces] >= cloth_mesh.PIECE_LEAST_M2]
    used = np.unique(kept_faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return points[used], moved[used], number[kept_faces], pose


def pose_carried(points, faces, posed_skin, weights, posed, target, rounds=WEIGHT_ROUNDS):
    """The garment's points (on the body posed at `posed`, its skin `posed_skin`) moved to the pose `target` (joints x
    4 x 4): each given the weights of the posed skin's nearest point, smoothed over the cloth `rounds` times."""
    carried_weights = weights[cKDTree(posed_skin).query(points)[1]]
    neighbours = adjacency(faces, len(points))
    for _ in range(rounds):  # a garment point's weights smoothed over its cloth, so neighbours move alike
        carried_weights = neighbours @ carried_weights
    back = target @ np.linalg.inv(posed)
    moved = np.einsum("jab,pb->pja", back[:, :3, :3], points) + back[None, :, :3, 3]
    return np.einsum("pj,pja->pa", carried_weights, moved)


def first_hits(origins, directions, points, faces, reach=LAYER_REACH_M):
    """Where rays from `origins` along `directions` first meet the mesh (points, faces): (distance m, inf where none
    within `reach`; the face met)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    located, ray, face = mesh.ray.intersects_location(origins, directions, multiple_hits=True)
    distance = np.full(len(origins), np.inf)
    met = np.full(len(origins), -1)
    if len(ray):
        along = np.einsum("ij,ij->i", located - origins[ray], directions[ray])
        order = np.lexsort((along, ray))
        ray, along, face = ray[order], along[order], face[order]
        first = np.r_[True, ray[1:] != ray[:-1]]
        ray, along, face = ray[first], along[first], face[first]
        near = along < reach
        distance[ray[near]], met[ray[near]] = along[near], face[near]
    return distance, met


def skin_covered(skin, skin_faces, models, reach=COVER_REACH_M, keep=BARE_KEEP_M):
    """Which of the body's skin points (at the bind) lie under the garments (`models`: each drawn model's points and
    faces at the bind) away from the bare skin: a ray out along the skin's normal meets one within `reach`, and no
    skin point met by none lies within `keep`. That skin is never seen and is left undrawn (`blender_worn.body_hidden`):
    drawn, the body's skinning bulged it a few millimetres through the drawn jacket and hoodie at the shoulder, under
    the arm and at the waist in the walk (#223 step 2i). Beside the bare skin (the wrists, the neck, the ankles) it
    stays, so a cuff or hem riding up shows skin, never a hole; read against the sim's rims instead, the hoodie's armpit
    cuts (its sleeves' stretched faces, `unposed`) kept the skin under the arm drawn."""
    from scipy.spatial import cKDTree
    normal = trimesh.Trimesh(skin, skin_faces, process=False).vertex_normals
    covered = np.zeros(len(skin), bool)
    for points, faces in models:
        covered |= np.isfinite(first_hits(skin + normal * 1e-4, normal, points, faces, reach)[0])
    if covered.all() or not covered.any():
        return covered
    near_bare = cKDTree(skin[~covered]).query(skin[covered], distance_upper_bound=keep)[0] <= keep
    covered[np.flatnonzero(covered)[near_bare]] = False
    return covered


def sleeves_to_wrists(points, skin, skin_faces, weights, joints, names, past=SLEEVE_PAST_M, armhole=ARMHOLE_M,
                      faces=None, cuff=CUFF_M):
    """Each sleeve shortened along its arm so it ends `past` the wrist joint: the body's arm (SOMA's, step 1) is
    shorter than the full-person model's that the garment was placed on, and its sleeves covered half the hand
    (10.8 cm past the wrist). The sleeve's points past `armhole` along the arm from the shoulder joint are drawn in
    along the arm's line by one share, their offset round it kept, eased in by the arm's weight on the cloth (smoothed
    over `faces` when given) from a quarter to three quarters; the last `cuff` (the cuff's band, an outer garment's:
    an under-sleeve's, hidden in it, moved whole beside the outer one pressed crossed it at 120 points) moved whole
    with the end, never pressed (drawn in by the sleeve's share, the drawn cuff crumpled into a dark lump, step 2f): (points,
    {side: [sleeve end past the wrist before, after, m]})."""
    tree, _ = skin_lookup(skin, skin_faces)
    places = joints[:, :3, 3]
    neighbours = adjacency(faces, len(points)) if faces is not None else None
    moved, found = points.copy(), {}
    for side, bones in ARM_BONES.items():
        shoulder, wrist = places[names.index(bones[0])], places[names.index(bones[2])]
        axis = (wrist - shoulder) / np.linalg.norm(wrist - shoulder)
        arm = weights[tree.query(points)[1]][:, [names.index(bone) for bone in bones]].sum(axis=1)
        for _ in range(WEIGHT_ROUNDS if neighbours is not None else 0):  # a share, eased over the cloth: cut at a
            arm = neighbours @ arm  # half, the jacket's side beside its sleeve was folded through it at the armpit
        along = (points - shoulder) @ axis
        sleeve = (arm > 0.5) & (along > armhole)
        if not sleeve.any():
            continue
        length, goal = float(along[sleeve].max()), float(np.linalg.norm(wrist - shoulder) + past)
        if length < SHORT_SLEEVE_SHARE * float(np.linalg.norm(wrist - shoulder)):  # a short sleeve stays as it is
            found[side] = [round(length - goal + past, 3), "short"]
            continue
        cuff = min(cuff, 0.5 * (length - armhole))  # the cuff's band moved whole, the sleeve above it drawn in
        drawn = np.clip((along - armhole) / (length - cuff - armhole), 0.0, 1.0) * (length - goal) \
            * np.clip(2.0 * arm - 0.5, 0.0, 1.0)
        moved -= drawn[:, None] * axis
        found[side] = [round(length - goal + past, 3), past]
    return moved, found


def under_hold(inner, inner_faces, inner_weights, lying, outer, outer_faces, outer_weights, skin, skin_faces,
               rounds=UNDER_HOLD_ROUNDS, reach=LAYER_REACH_M):
    """The inner garment's hold weights (`held`'s) where the outer cloth covers it taken from the outer cloth at the
    point the skin's normal meets it (its face's blend), eased over UNDER_HOLD_ROUNDS of the uncovered cloth into its
    own: both garments' skinned places are then moved by one blend of the joints there and keep the gap they were fitted
    with. Each with its own weights, the hoodie's skinned places crossed the jacket's at 407 points in the walk before
    any cloth moved (2026-11-30). Only outer cloth within `reach` of the skin covers (#223 wdress: a tee's sides took
    the hold of a puffer's sleeve 11 cm out and tore 8 times their length as the arms came down): (weights, share taken
    from the outer cloth)."""
    _, place, normal = signed_off(inner, skin, skin_faces)
    distance, _ = first_hits(place + normal * 1e-4, normal, outer, outer_faces, reach)
    covered = np.isfinite(distance) & ~lying
    taken = inner_weights.copy()
    if covered.any():
        met = place[covered] + normal[covered] * distance[covered][:, None]
        taken[covered] = cloth_mesh.blended(outer_weights.astype(float), outer, outer_faces, met)
    share = covered.astype(float)
    neighbours = adjacency(inner_faces, len(inner))
    for _ in range(rounds):  # eased out from the covered cloth into the uncovered, every covered point held in full
        share = np.maximum(neighbours @ share, covered)
    made = share[:, None] * taken + (1.0 - share[:, None]) * inner_weights
    return (made / made.sum(axis=1, keepdims=True)).astype(np.float32), share


def hood_band(points, joints, names):
    """The points where a hood may lie out over the outer garment: over HOOD_UNDER_M under the shoulder joints,
    behind the neck's base and within HOOD_HALF_M of the middle (everywhere else the inner garment is under it: the
    hoodie's full sleeves stood out past the jacket's at the back of the arms)."""
    shoulder = min(joints[names.index(side[0])][1, 3] for side in ARM_BONES.values())
    neck = joints[names.index("Neck1")][:3, 3]
    return ((points[:, 1] > shoulder - HOOD_UNDER_M) & (points[:, 2] < neck[2] + HOOD_FRONT_M)
            & (np.abs(points[:, 0] - neck[0]) < HOOD_HALF_M))


def over_own(points, faces, skin, skin_faces, which):
    """Which of the points `which` lie over their garment's own body: a ray from each in toward the skin (along the
    skin's normal at its nearest skin point) meets OWN_WALLS walls of the garment's own model before the skin, settled
    by a vote of their neighbours (OVER_ROUNDS). A hood lies out over the garment worn over it as a layer over its
    own body; the body under it stays under that garment however far out it stands as carried (#223 sheets, 12-16: b's
    hoodie's back and shoulder tops, made alone on the mannequin, stood past his jacket's upper back, read as his hood
    and were laid out over it inside the hood's band, so the hoodie went through the jacket all along the band's edge
    and its sheet crossed the jacket's at 136 places)."""
    height, _, normal = signed_off(points[which], skin, skin_faces)
    origins = points[which] - normal * OWN_START_M
    met, ray, _ = trimesh.Trimesh(points, faces, process=False).ray.intersects_location(
        origins, -normal, multiple_hits=True)
    before = np.einsum("ij,ij->i", met - origins[ray], -normal[ray]) < height[ray] - OWN_START_M
    walls = np.zeros(len(points))
    np.add.at(walls, np.flatnonzero(which)[ray[before]], 1.0)
    share = (walls >= OWN_WALLS).astype(float)
    neighbours = adjacency(faces, len(points))
    for _ in range(OVER_ROUNDS):
        share = neighbours @ share
    return which & (share > 0.5)


def lying_over(inner, inner_faces, outer, outer_faces, skin, skin_faces, hood, neck):
    """The inner points that lie out over the outer cloth: over it on the skin's ray as worn, settled by a vote of
    their neighbours (OVER_ROUNDS; a point whose ray meets no outer cloth takes its neighbours' vote, never a no) so
    the hood is one piece over and the neckline under (read point by point every round, the hood was a patchwork
    through the collar); of those the hood's band's (`hood`, where a hood may lie), with every point of the band over
    the skin they lie over: the wall under the hood too (#223 layer, 12-16: a ray off his neck's front side passing the
    jacket collar's edge read no, and the hood's side there was pulled 34 mm in through the collar). Never past the
    band: taken as every piece joined to it, b's hoodie standing past his jacket over his shoulders as carried read as
    lying, and it was laid out over the jacket to 36 cm from his middle (on 82% of the skin his photo shows the
    jacket's body over past 15 cm from it; his photo's hood reaches 16.5). Of those only the points over the outer
    garment's top edge round the `neck` joint (`over_collar`)."""
    height, place, normal = signed_off(inner, skin, skin_faces)
    outer_height, _ = first_hits(place + normal * 1e-4, normal, outer, outer_faces)
    read = np.isfinite(outer_height)
    over, read = (read & (height > outer_height + OVER_LEAST_M)).astype(float), read.astype(float)
    neighbours = adjacency(inner_faces, len(inner))
    for _ in range(OVER_ROUNDS):
        over, read = neighbours @ over, neighbours @ read
    lying = hood & (over > 0.5 * read)
    feet = skin_lookup(skin, skin_faces)[0].query(inner, workers=-1)[1]
    return over_collar(inner, hood & np.isin(feet, feet[lying]), outer, neck)


def over_collar(points, lying, outer, neck):
    """Which of the points `lying` out over the outer garment lie over its top edge round the `neck` joint as it
    stands with its collar turned under them (`collar_turned`): at each FOLD_STEP_DEG round the neck the highest of
    its cloth within HOOD_HALF_M of the neck's axis there and a step either side. A hood under a jacket comes up out
    of its collar and folds over the collar's top: its part under that edge lies inside the jacket like the body, so
    it crosses the collar's top edge, never the jacket's back or shoulders (#223 sheets, 12-16: b's hoodie's hood,
    made alone on the mannequin, joins its back 8 cm under the neck joint; laid out over his jacket down to there, his
    sheets crossed 393 times along that join, 1.43 m behind and 1.56 m over his shoulders)."""
    if not lying.any():
        return lying
    return lying & (around_neck(points, neck)[1] > top_edge(collar_turned(outer, points[lying], neck)[0], points, neck))


def top_edge(outer, points, neck):
    """The outer garment's (`outer`, its points) top edge round the `neck` joint at each of `points`' angle round it:
    the height over the joint of the highest of its cloth within HOOD_HALF_M of the neck's axis at that angle (in
    FOLD_STEP_DEG steps) and a step either side."""
    count = int(round(360.0 / FOLD_STEP_DEG))
    angle, height, radius = around_neck(outer, neck)
    near = radius < HOOD_HALF_M
    top = np.full(count, -np.inf)
    np.maximum.at(top, np.round((angle[near] + 180.0) / FOLD_STEP_DEG).astype(int) % count, height[near])
    top = np.max([np.roll(top, shift) for shift in (-1, 0, 1)], axis=0)
    return top[np.round((around_neck(points, neck)[0] + 180.0) / FOLD_STEP_DEG).astype(int) % count]


def around_neck(points, neck):
    """Each point's angle round the neck's upright axis (degrees, 0 behind, positive to the body's left), height over
    the neck joint and distance off the axis."""
    offset = points - neck
    return np.degrees(np.arctan2(offset[:, 0], -offset[:, 2])), offset[:, 1], np.hypot(offset[:, 0], offset[:, 2])


def fold_line(lying_points, neck, angles):
    """The hood's fold over the collar at each of `angles` (degrees round the neck): the low edge (FOLD_LOW share) of
    the points lying out over the outer cloth within FOLD_SPAN_DEG of it and over the neck joint, its height over the
    neck joint, and how far each angle lies inside the hood's reach (1 inside, falling to 0 FOLD_MARGIN_DEG past its
    last point): (heights, shares). The hood folds over the collar from the neck's base; under the joint it is the
    drape hanging down the back (#223, 12-16: with the band reaching the drape's foot, b's fold read 6.5 cm under the
    joint behind and his jacket's whole upper back, 26043 points from 1.41 m up, was turned down to 1.16 m)."""
    angle, height, _ = around_neck(lying_points, neck)
    angle, height = angle[height >= 0.0], height[height >= 0.0]
    heights = np.full(len(angles), np.nan)
    for number, at in enumerate(angles):
        near = np.abs((angle - at + 180.0) % 360.0 - 180.0) < FOLD_SPAN_DEG
        if near.sum() >= 3:
            heights[number] = np.quantile(height[near], FOLD_LOW)
    found = np.isfinite(heights)
    if not found.any():
        return heights, np.zeros(len(angles))
    gap = np.array([np.abs((angles[found] - at + 180.0) % 360.0 - 180.0).min() for at in angles])
    nearest = np.array([np.flatnonzero(found)[np.argmin(np.abs((angles[found] - at + 180.0) % 360.0 - 180.0))]
                        for at in angles])
    return heights[nearest], np.clip(1.0 - gap / FOLD_MARGIN_DEG, 0.0, 1.0)


def collar_of(height, radius, slot, count):
    """The outer cloth's collar round the neck: within HOOD_HALF_M of its axis and no farther from it than the collar's
    top edge at its angle (the radius of the cloth within FOLD_BAND_M of the highest there, `slot` of `count` round the
    neck) and COLLAR_FLARE_M; the cloth past it is the shoulder lying flat (#223, 12-16: turned with the collar, b's
    shoulder tops 13 to 20 cm off the neck's axis, 4557 points, were pulled down 6.7 cm at the median, 13 at most)."""
    band = radius < HOOD_HALF_M
    reach = np.full(count, -np.inf)
    for number in np.unique(slot[band]):
        near = band & (np.abs(slot - number) % count <= 1)
        reach[number] = np.median(radius[near & (height > height[near].max() - FOLD_BAND_M)]) + COLLAR_FLARE_M
    return band & (radius <= reach[slot])


def collar_turned(outer, lying_points, neck, under=FOLD_UNDER_M):
    """The outer garment's collar turned down outward under the hood (#223 step 2g, his photo: the hood lies over the
    jacket's collar and back): the hoodie leaves the jacket's neck inside the collar, so it can lie out over the collar
    only above the collar's top; TRELLIS.2's hood folds out 2.5 cm over the neck joint, half way up the jacket's 8 cm
    collar, and crossed it there at some 200 points. In the hood's reach round the neck (`fold_line`), the outer
    cloth's collar (`collar_of`) over the fold less `under` is turned down outward at the line where
    it meets that height, as a shirt collar turns, each point as far down as it stood up and laid FOLD_OUT_M over the
    outermost cloth there (eased back to the collar as it stands past the hood's side; turned about its line alone,
    the collar's top, leaning in to the neck, stood out 4 cm as a shelf): (outer points, how many were turned)."""
    angles = np.arange(-180.0, 180.0, FOLD_STEP_DEG)
    heights, shares = fold_line(lying_points, neck, angles)
    angle, height, radius = around_neck(outer, neck)
    slot = np.round((angle + 180.0) / FOLD_STEP_DEG).astype(int) % len(angles)
    band = collar_of(height, radius, slot, len(angles))
    cap = heights[slot] - under
    turned = band & (shares[slot] > 0) & np.isfinite(cap) & (height > cap)
    if not turned.any():
        return outer, 0
    stays = band & ~turned
    pivot = radius.copy()
    for number in np.unique(slot[turned]):  # each angle's turning line: where its cloth meets the cap's height
        near = stays & (np.abs(slot - number) % len(angles) <= 1) & (np.abs(height - cap) < FOLD_BAND_M)
        pivot[turned & (slot == number)] = np.median(radius[near]) if near.any() else \
            np.median(radius[turned & (slot == number)])
    length = np.hypot(radius - pivot, height - cap)  # how far up the collar from its turning line
    laid_height, laid_radius = cap - length, pivot + FOLD_OUT_M
    below = ~turned  # the cloth it comes down on: laid FOLD_OUT_M over the outermost there
    tree = cKDTree(np.column_stack([angle[below] / FOLD_STEP_DEG * FOLD_BAND_M, height[below]]))
    for index in np.flatnonzero(turned):
        near = tree.query_ball_point([angle[index] / FOLD_STEP_DEG * FOLD_BAND_M, laid_height[index]], FOLD_BAND_M)
        if near:
            laid_radius[index] = float(radius[below][near].max()) + FOLD_OUT_M
    share = shares[slot]  # past the hood's side eased back to the collar as it stands
    new_radius = radius + share * (laid_radius - radius)
    new_height = height + share * (laid_height - height)
    made = outer.copy()
    direction = np.column_stack([np.sin(np.radians(angle)), np.zeros(len(angle)), -np.cos(np.radians(angle))])
    made[turned] = neck + direction[turned] * new_radius[turned, None]
    made[turned, 1] = neck[1] + new_height[turned]
    return made, int(turned.sum())


def standoff_of(row, count, table=None):
    """Each point's standoff (m) for the run's `Layer` and the fit: half its fabric's thickness (cloth.json's
    `thickness_m`, `garments.fabric_thickness`), a puffer shell's PUFFER_LOFT_M over it (#223 garment foundation steps
    4, 5 and 8)."""
    from tools.characters import garments
    half = 0.5 * (garments.fabric_thickness(row) if table is None else garments.fabric_thickness(row, table))
    return np.full(count, half + (PUFFER_LOFT_M if row == "puffer_shell" else 0.0))


def born_apart(skin, skin_faces, sheets, kept=BORN_KEPT, gap=RUN_GAP_M, clear=CLEAR_M):
    """Where each sheet's fit starts (`sheets_fitted`), apart from the skin and from each other: each point laid out
    along the skin's normal at its nearest skin point, at its layer's base plus `kept` of its own height there (the
    heights over the sheet's 99.5th percentile held at it), the layers' bases stacked innermost first, each `gap` over
    the one under it at its thickest; a sheet's `over` points (a hood) laid over every layer. The fit cannot undo a
    crossing (`fitting`'s barriers keep a start free of crossings, never untangle one), and TRELLIS.2's guessed hidden
    sides cross: the hoodie man's sheets as carried started at 5,666 crossings and ended at 1,934 (#223 garment
    foundation step 8, 2026-12-01). `sheets` innermost first, each {"points", "standoff" (per point)}; the rest stays
    the sheet as given. A point is laid from its closest point on the skin's surface along its own way off it
    (`skin_footing`): laid from its nearest skin point along that point's normal, the hoodie man's 32,420 sheet points
    stood on 7,470 places and 45% of their edges had no length (born crossings 1,941, and the fit refused every step,
    gf/sheet/born/man, 2026-12-01). [start points per sheet]."""
    laid, base = [], clear
    for sheet in sheets:
        footing, outward, height = skin_footing(skin, skin_faces, sheet["points"])
        top = float(np.percentile(height, 99.5)) if len(height) else 0.0
        laid.append((footing, outward, base + np.asarray(sheet["standoff"], float) + kept * np.minimum(height, top)))
        base += 2.0 * float(np.max(sheet["standoff"])) + kept * top + gap
    starts = []
    for sheet, (footing, outward, height) in zip(sheets, laid):
        over = np.asarray(sheet.get("over", np.zeros(len(height), bool)), bool)
        height = np.where(over, base + height, height)
        starts.append(footing + outward * height[:, None])
    return starts


def skin_footing(skin, skin_faces, points):
    """Each point's closest point on the skin's surface, its way out from there (unit: toward the point when it lies
    outside, else the skin's normal there, the point normals mixed by the triangle's shares) and its height over it
    (0 inside): (footings, ways out, heights)."""
    surface = trimesh.Trimesh(skin, skin_faces, process=False)
    footing, distance, triangle = surface.nearest.on_surface(np.asarray(points, float))
    shares = trimesh.triangles.points_to_barycentric(surface.triangles[triangle], footing)
    normal = np.einsum("pk,pki->pi", shares, np.asarray(surface.vertex_normals)[skin_faces[triangle]])
    normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-20)
    away = np.asarray(points, float) - footing
    outside = (np.einsum("ij,ij->i", away, normal) > 0.0) & (distance > 1e-9)
    outward = np.where(outside[:, None], away / np.maximum(distance, 1e-20)[:, None], normal)
    return footing, outward, np.where(outside, distance, 0.0)


def wall_carried(model, model_faces, carried, points, faces):
    """A garment's whole model carried by its sheet's own moves since it was laid on it (`drawing_of`'s binding: the
    sleeves' pose, their width and length, the hems, a collar turned), welded: the fit's wall in the sheet's frame
    (points, faces)."""
    rest = drawing_of(model, model_faces, carried, points, faces, np.ones((len(points), 1)))[0]
    welded = trimesh.Trimesh(rest, model_faces, process=True)
    return np.asarray(welded.vertices), np.asarray(welded.faces)


def wall_trusted(made, pairs, reach=TRUST_REACH_M):
    """Per garment, whether the fit may pull each sheet point onto its own model's wall (`sheets_fitted`'s data
    term): not where an inner garment's sheet, born on its model, lies out through a garment worn over it or within
    RUN_GAP_M under it (read along the outer sheet's outward normal at its nearest point within `reach`), unless it
    lies `over` it (a hood). TRELLIS.2 guesses a garment's hidden side: the hoodie man's hoodie and jacket models, as
    carried, cross at some 99,000 edges, and fitted onto both walls at once the sheets stayed crossed at 5,661 edges
    (motorfit proof, 2026-12-01); there the garment over it holds the shape and the barriers lay the inner sheet
    under it: {name: bool per point}."""
    trusted = {garment["name"]: np.ones(len(garment["points"]), bool) for garment in made}
    for inner, outer in pairs:
        outer_normals = np.asarray(trimesh.Trimesh(outer["points"], outer["faces"], process=False).vertex_normals)
        distance, nearest = cKDTree(outer["points"]).query(inner["points"])
        height = np.einsum("ij,ij->i", inner["points"] - outer["points"][nearest], outer_normals[nearest])
        through = (distance < reach) & (height > -RUN_GAP_M) & ~inner.get("over", np.zeros(len(height), bool))
        trusted[inner["name"]] &= ~through
    return trusted


def fit_body(body):
    """The fit's body: the skin and the drawn shoes (`shoes.in_body`; none without them) as one surface (points, faces)."""
    skin, skin_faces = np.asarray(body["bind"], float), np.asarray(body["faces"], np.int64)
    if "shoe/bind" in body:
        skin_faces = np.concatenate([skin_faces, np.asarray(body["shoe/faces"], np.int64) + len(skin)])
        skin = np.concatenate([skin, np.asarray(body["shoe/bind"], float)])
    return skin, skin_faces


def fit_inputs(body, made):
    """The fit's arrays (`../garments/inside/fitting/__main__.py`): the body (`fit_body`) and each garment's sheet wound
    outward, `over`, its wall's trusted points (`wall_trusted`), its standoff doubled into its thickness, its wall
    (`wall_carried`) and, given one, its `start` (`born_apart`), innermost first."""
    skin, skin_faces = fit_body(body)
    inputs = {"body_points": skin, "body_faces": skin_faces}
    for garment in made:
        name = garment["name"]
        inputs.update({f"{name}_points": garment["points"], f"{name}_faces": garment["faces"],
                       f"{name}_over": garment.get("over", np.zeros(len(garment["points"]), bool)),
                       f"{name}_data": garment["trusted"],
                       f"{name}_thickness_m": 2.0 * float(np.median(garment["standoff"])),
                       f"{name}_wall_points": garment["wall"][0], f"{name}_wall_faces": garment["wall"][1]})
        if "start" in garment:
            inputs[f"{name}_start"] = garment["start"]
    return inputs


def sheets_fitted(out, body, made, device="cuda:0"):
    """Every garment's sheet fitted at rest in one solve (#223 garment foundation step 8; owner, 2026-12-01: "cant u
    use a part of our solver for the fitting step?"): `../garments/inside/fitting`, pieces of MOTOR's solver, onto each
    model's outer wall, off the body and in layer order, never adding a crossing; run in Newton's Python through this
    PC's card queue as the drape is. It replaces the pushes that cleared the cloth off the skin and laid layer under
    layer (spread neighbour to neighbour, they folded the jacket through itself at 3112 points and left the hoodie
    crossing it at 1,118 edges after the settle): (fitted points per garment, the fit's record)."""
    import subprocess
    from tools.characters import garments
    np.savez(out / "fit_inputs.npz", **fit_inputs(body, made))
    garments.environment(garments.NEWTON_SCRIPT, garments.NEWTON_ENV)
    subprocess.run(["python3", str(garments.CARD_QUEUE), "run", "--job", "garment-fit", "--card-gb", str(FIT_CARD_GB),
                    "--priority", "other", "--", str(garments.NEWTON_ENV / "bin/python"), "-m",
                    "tools.characters.garments.inside.fitting", str(out / "fit_inputs.npz"), str(out / "fit_solved.npz"),
                    *[garment["name"] for garment in made], "--device", device], check=True, cwd=garments.REPO)
    solved = np.load(out / "fit_solved.npz")
    return [solved[f"{garment['name']}_points"] for garment in made], json.loads(str(solved["record"]))


def held(points, faces, skin, skin_faces, weights, joints, names, name):
    """How the run holds the cloth, as the cloth code's tether does (`cloth_tether`, game cloth's max distance): each
    point's skin weights (its nearest skin point's, smoothed over the cloth: its skinned place each frame is its
    target) and its tether (`cloth_tether.tethers`: SLOPE over the surface from the yoke, the cloth over the shoulders
    and round the neck, at least TETHER_LEAST_M and at most the garment's TETHER_M), so nothing is pinned: with no
    hold the hoodie's sleeves slid down the sloping arms out of the jacket's cuffs as it settled (2026-11-30)."""
    from scipy.sparse.csgraph import dijkstra
    from tools.characters.generated import cloth_tether
    tree, _ = skin_lookup(skin, skin_faces)
    carried = weights[tree.query(points)[1]]
    neighbours = adjacency(faces, len(points))
    for _ in range(WEIGHT_ROUNDS):
        carried = neighbours @ carried
    carried = carried / carried.sum(axis=1, keepdims=True)
    shoulders = min(joints[names.index(side[0])][1, 3] for side in ARM_BONES.values())
    trunk = carried[:, [names.index(bone) for bone in YOKE_BONES if bone in names]].sum(axis=1) > 0.5
    yoke = trunk & (points[:, 1] > shoulders - YOKE_UNDER_M)
    if not yoke.any():  # trousers: held at their waistband
        yoke = points[:, 1] > points[:, 1].max() - WAIST_BAND_M
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)
    lengths = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1)
    graph = coo_matrix((lengths, (edges[:, 0], edges[:, 1])), shape=(len(points),) * 2)
    from_yoke = dijkstra(graph, directed=False, indices=np.flatnonzero(yoke), min_only=True) if yoke.any() else \
        np.full(len(points), np.inf)
    longest = TETHER_M.get(name, cloth_tether.TETHER_M["jacket"])
    tether = np.maximum(TETHER_LEAST_M, cloth_tether.tethers(longest, np.where(np.isfinite(from_yoke), from_yoke,
                                                                                np.inf)))
    return carried.astype(np.float32), tether.astype(np.float32)


def used_texels(uv, faces, shape):
    """The paint's texels some triangle's texture places cover (a mask of the paint's `shape`, rows by columns: a
    wound scarf's is 2048 by 128; glTF's v runs down the picture)."""
    from PIL import Image, ImageDraw
    rows, columns = shape
    picture = Image.new("L", (columns, rows), 0)
    draw = ImageDraw.Draw(picture)
    corners = uv[faces] * [columns, rows]
    corners[..., 1] = rows - corners[..., 1]
    for triangle in corners:
        draw.polygon([tuple(corner) for corner in triangle], fill=255)
    return np.asarray(picture) > 0


def face_texels(uv, faces, size):
    """Each texel's triangle (a size x size array of face numbers, -1 where none covers it; rasterised as
    `used_texels`, glTF's v running down the picture)."""
    from PIL import Image, ImageDraw
    picture = Image.new("RGB", (size, size), (0, 0, 0))
    draw = ImageDraw.Draw(picture)
    corners = uv[faces] * [size, size]
    corners[..., 1] = size - corners[..., 1]
    for number, triangle in enumerate(corners, start=1):
        draw.polygon([tuple(corner) for corner in triangle], fill=(number & 255, (number >> 8) & 255, number >> 16))
    codes = np.asarray(picture).astype(np.int64)
    return codes[..., 0] + (codes[..., 1] << 8) + (codes[..., 2] << 16) - 1


def specks_lifted(luminance, used, length, turns=SPECK_TURNS):
    """Each texel's luminance with the dark specks and blotches shorter than `length` texels lifted to the cloth round
    them, lines longer than it kept: the least over `turns` directions of a grey closing along a line `length` long
    (a dark line survives the closing along itself; a blotch shorter than the line in every direction is filled).
    Texels no face covers take their nearest covered texel's first, so an island's edge reads no gutter."""
    from scipy.ndimage import distance_transform_edt, grey_closing
    filled = luminance[tuple(distance_transform_edt(~used, return_distances=False, return_indices=True))]
    middle = length // 2
    lifted = None
    for angle in np.radians(np.arange(turns) * 180.0 / turns):
        line = np.zeros((2 * middle + 1, 2 * middle + 1), bool)
        steps = np.linspace(-middle, middle, 4 * length)
        line[np.round(middle + steps * np.sin(angle)).astype(int), np.round(middle + steps * np.cos(angle)).astype(int)] = True
        closed = grey_closing(filled, footprint=line)
        lifted = closed if lifted is None else np.minimum(lifted, closed)
    return lifted


def shading_flattened(paint, uv, points, faces, sigma=FLAT_SIGMA_M, voxel=FLAT_VOXEL_M):
    """The paint (sRGB 0..1, size x size x 3) with its broad light and dark divided out (#223 step 2h: TRELLIS.2 bakes
    dirt and shading into its paint, and the jacket read blotchy and dirty against the clean check in his photo): its
    dark specks shorter than SPECK_M every way lifted first (`specks_lifted`), then each face's luminance (linear,
    its texels' mean) blurred over the garment's surface in space (a Gaussian of `sigma`
    on a `voxel` grid, weighed by the faces' areas), and every texel's colour scaled by the paint's median over that
    blur at its face, between FLAT_RANGE; what is smaller than the blur (the check's lines, seams, folds) is kept. A
    texel no face covers takes its nearest covered texel's scale: (sRGB, the scales' 5th and 95th percentiles)."""
    from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates
    owner = face_texels(uv, faces, paint.shape[0])
    linear = np.where(paint <= 0.04045, paint / 12.92, ((paint + 0.055) / 1.055) ** 2.4)
    luminance = linear @ np.array([0.2126, 0.7152, 0.0722])
    seen = owner >= 0
    texels = int(round(SPECK_M * paint.shape[0] / metres_per_uv(np.asarray(points), faces, uv)))
    lifted = specks_lifted(luminance, seen, texels) if texels >= 3 else luminance
    linear = np.clip(linear * np.clip(lifted / np.maximum(luminance, 1e-6), 1.0, SPECK_LIFT_MOST)[..., None], 0.0, 1.0)
    luminance = linear @ np.array([0.2126, 0.7152, 0.0722])
    count = np.bincount(owner[seen], minlength=len(faces))
    face_light = np.bincount(owner[seen], weights=luminance[seen], minlength=len(faces)) / np.maximum(count, 1)
    middles = np.asarray(points)[faces].mean(axis=1)
    areas = cloth_mesh.areas(np.asarray(points), faces) * (count > 0)
    low = middles.min(axis=0) - 4.0 * sigma
    cells = np.floor((middles - low) / voxel).astype(int)
    shape = tuple(cells.max(axis=0) + int(np.ceil(4.0 * sigma / voxel)) + 1)
    weighed, weight = np.zeros(shape), np.zeros(shape)
    np.add.at(weighed, tuple(cells.T), areas * face_light)
    np.add.at(weight, tuple(cells.T), areas)
    places = ((middles - low) / voxel - 0.5).T
    blurred = map_coordinates(gaussian_filter(weighed, sigma / voxel), places, order=1) \
        / np.maximum(map_coordinates(gaussian_filter(weight, sigma / voxel), places, order=1), 1e-12)
    level = float(np.median(face_light[count > 0]))
    face_scale = np.clip(level / np.maximum(blurred, 1e-6), *FLAT_RANGE)
    scale = np.where(seen, face_scale[np.maximum(owner, 0)], np.nan)
    nearest = distance_transform_edt(~seen, return_distances=False, return_indices=True)
    scale = scale[tuple(nearest)]
    flat = np.clip(linear * scale[..., None], 0.0, 1.0)
    srgb = np.where(flat <= 0.0031308, flat * 12.92, 1.055 * flat ** (1.0 / 2.4) - 0.055)
    return srgb, [round(float(value), 2) for value in np.percentile(face_scale[count > 0], [5, 95])]


def narrowing(paint_values, photo_values):
    """How far the paint's values off their median are kept so their spread (the middle half) is never wider than the
    photo garment's: the photo's spread over the paint's, at most 1 (#223 wdress2: TRELLIS.2 painted the older
    woman's chestnut boots in brown and crimson patches; scaled as one, the crimson's chroma came out at 60 against the
    photo's even 20 to 25 and the boots read red)."""
    spread = lambda values: float(np.subtract(*np.percentile(values, [75, 25])))  # noqa: E731
    if len(paint_values) < 2 or len(photo_values) < 2:
        return 1.0
    return float(np.clip(spread(photo_values) / max(spread(paint_values), 1e-6), 0.0, 1.0))


def toned_paint(paint, used, photo, most=CONTRAST_MOST):
    """The paint (sRGB 0..1, texels x 3) with its used texels' median lightness, chroma and hue moved onto the photo
    garment's (`photo`: its pixels, sRGB 0..1), its own light and dark and its pattern kept (step 2b's one CIELAB
    move), its lightness spread round the median widened toward the photo's (its middle half), at most `most`
    times (the photo's spread holds its own light's shading too; the jacket's plaid read 22 to 30 L drawn against the
    photo's 12 to 31, a muddy brown). A paint greyer than CHROMA_LEAST is moved by one shift in a and b instead (#223
    wdress: scaled 7 times and turned 100 degrees, a cream scarf's few bluish texels came out bright green); a coloured
    paint's chroma spread round the photo's median never wider than the photo's, and its hue spread narrowed to the
    photo's where it is over 1 / HUE_KEPT_LEAST times as wide (`narrowing`: patches the photo has none of; a plaid's
    hues, the hoodie man's jacket's 0.9 of its photo's, kept): (sRGB, {"photo": L C hue, "paint": L C hue,
    "contrast", "chroma_kept", "hue_kept"})."""
    from skimage.color import lab2rgb, rgb2lab
    lab = rgb2lab(paint[None])[0]
    target = rgb2lab(photo[None])[0]

    def medians(values):
        return np.array([np.median(values[:, 0]), np.median(np.hypot(values[:, 1], values[:, 2])),
                         np.arctan2(np.median(values[:, 2]), np.median(values[:, 1]))])

    goal, have = medians(target), medians(lab[used])
    spread_of = lambda values: float(np.subtract(*np.percentile(values, [75, 25])))  # noqa: E731
    contrast = float(np.clip(spread_of(target[:, 0]) / max(spread_of(lab[used, 0]), 1e-6), 1.0, most))
    lab[:, 0] = goal[0] + (lab[:, 0] - have[0]) * contrast
    if have[1] < CHROMA_LEAST:  # a grey paint: its colour moved by one shift, never scaled and turned
        shift = goal[1] * np.array([np.cos(goal[2]), np.sin(goal[2])]) - np.median(lab[used, 1:], axis=0)
        lab[:, 1:] += shift
    else:
        chroma = np.hypot(lab[:, 1], lab[:, 2]) * goal[1] / max(have[1], 1e-6)
        photo_chroma = np.hypot(target[:, 1], target[:, 2])
        kept_chroma = narrowing(chroma[used], photo_chroma)
        chroma = goal[1] + (chroma - goal[1]) * kept_chroma
        turned = np.angle(np.exp(1j * (np.arctan2(lab[:, 2], lab[:, 1]) - have[2])))  # off the paint's median hue
        coloured, photo_coloured = used & (chroma > CHROMA_LEAST), photo_chroma > CHROMA_LEAST
        kept_hue = narrowing(turned[coloured], np.angle(np.exp(1j * (np.arctan2(
            target[photo_coloured, 2], target[photo_coloured, 1]) - goal[2]))))
        kept_hue = 1.0 if kept_hue > HUE_KEPT_LEAST else kept_hue  # a pattern's own hues (a plaid) kept
        hue = goal[2] + turned * kept_hue
        lab[:, 1], lab[:, 2] = np.maximum(chroma, 0.0) * np.cos(hue), np.maximum(chroma, 0.0) * np.sin(hue)
    record = {key: [round(float(value[0]), 1), round(float(value[1]), 1), round(float(np.degrees(value[2])), 1)]
              for key, value in (("photo", goal), ("paint", have))}
    record["contrast"] = round(contrast, 2)
    if have[1] >= CHROMA_LEAST:
        record["chroma_kept"], record["hue_kept"] = round(kept_chroma, 2), round(kept_hue, 2)
    return np.clip(lab2rgb(lab[None])[0], 0.0, 1.0), record


def metres_per_uv(points, faces, uv):
    """The model's metres per texture unit: the square root of its surface over its atlas' area (medians of the
    faces' own ratios, so a few stretched charts do not count)."""
    surface = cloth_mesh.areas(points, faces)
    flat = cloth_mesh.areas(np.column_stack([uv, np.zeros(len(uv))]), faces)
    kept = flat > 1e-12
    return float(np.sqrt(np.median(surface[kept] / flat[kept])))


def arms_turned(worlds, names, parents, degrees):
    """Joint worlds (frames x joints x 4 x 4) with each arm (its Arm joint and every joint under it) turned `degrees`
    out about the body's forward axis (glTF z) round its shoulder, as the body's frames turned it (negative: in)."""
    turned = np.array(worlds, float)
    for side in ("Left", "Right"):
        arm = names.index(ARM_BONES[side][0])
        chain = [arm]
        for child, parent in enumerate(parents):
            if parent in chain and child not in chain:
                chain.append(child)
        sign = 1.0 if worlds[0, arm, 0, 3] > worlds[0, names.index("Hips"), 0, 3] else -1.0
        move = np.repeat(np.eye(4)[None], len(worlds), axis=0)
        turn = turned_about([0.0, 0.0, 1.0], sign * degrees)
        pivot = turned[:, arm, :3, 3]
        move[:, :3, :3] = turn
        move[:, :3, 3] = pivot - pivot @ turn.T
        turned[:, chain] = move[:, None] @ turned[:, chain]
    return turned


def drawn_frames(drape, names, body, stride, rate=30.0, arms_in=0.0):
    """The run's cloth at the keys blender_body.py draws (blender_garment's frames.npz): the standing rest's last
    frame, the stride's three points on the last walk that reaches each and every frame of the walks after the first as the film, each
    with its time in its clip, the joints' moves from the bind the run's cloth was skinned by (`cloth_skinning`) and
    those the drawing poses (`skinning`: the arms turned `arms_in` degrees back in from the run's turn out, #223 step
    2h), and the arms' and the legs' turns out left (the legs' kept as the run had them, `person/frames.py`)."""
    count = min(len(drape[names[0]]), len(body["clip"]))
    clip, seconds, cycle = body["clip"][:count], body["seconds"][:count], body["cycle"][:count]
    frames = {}
    unbound = np.linalg.inv(np.asarray(body["joints"], float))
    start = int(body["clip_start"])
    body_names = [str(name) for name in body["names"]]

    def put(key, indices, times):
        frames[f"{key}/time"] = np.asarray(times, float)
        # each joint's move from the bind at the frame (the run's frame i is the body's clip_start + i)
        worlds = np.asarray(body["worlds"])[start + np.asarray(indices, int)]
        frames[f"{key}/cloth_skinning"] = (worlds @ unbound).astype(np.float32)
        drawn = arms_turned(worlds, body_names, list(body["parents"]), -arms_in) if arms_in else worlds
        frames[f"{key}/skinning"] = (drawn @ unbound).astype(np.float32)
        for name in names:
            frames[f"{key}/{name}"] = drape[name][indices]

    rest = np.flatnonzero(clip == "standing")
    put("standing/standing", [rest[-1]], [0.0])
    for point in ("left_ahead", "passing", "right_ahead"):  # on the last walk that reaches it (a run cut short)
        wanted = round(stride[point] * rate) / rate
        chosen = np.flatnonzero((clip == "walking") & (np.abs(seconds - wanted) < 1e-6))
        if not chosen.size:
            raise ValueError(f"the run never reaches the stride's {point} ({wanted:.3f} s into the walk)")
        put(f"walking/{point}", chosen[cycle[chosen] == cycle[chosen].max()][:1], [wanted])
    film = np.flatnonzero((clip == "walking") & (cycle >= 1))
    put("walking/film", film, seconds[film])
    frames["arms_out_deg"] = np.array([float(body["arms_out_deg"]) - arms_in])
    frames["legs_out_deg"] = np.array([float(body["legs_out_deg"]) if "legs_out_deg" in body else 0.0])
    return frames


SHEET_KEYS = ("sim_rest", "sim_weights", "sim_faces", "rounds")  # a drawing's keys the sheet drawing reads


def sheet_colour(lab):
    """A photo garment's median CIELAB (`look_written`'s tone record) as linear RGB, Blender's base colour: the sheet's
    flat paint until its maps are baked (#223 foundation step 3)."""
    from skimage.color import lab2rgb
    encoded = np.clip(lab2rgb(np.asarray(lab, float)[None, None])[0, 0], 0.0, 1.0)
    return np.where(encoded <= 0.04045, encoded / 12.92, ((encoded + 0.055) / 1.055) ** 2.4)


def sheet_listing(listing, thickness):
    """worn.json's entries with each garment named in `thickness` (name: metres) drawn as the run's own sheet
    (`sheet`: its thickness and flat colour, `drawing` its sheet npz); the shoes and the rest kept."""
    return [{**entry, "drawing": f"{entry['name']}_sheet.npz",
             "sheet": {"thickness_m": float(thickness[entry["name"]]),
                       "colour": sheet_colour(entry["tone"]["photo"]).round(5).tolist()}}
            if entry["name"] in thickness else entry for entry in listing]


def sheet_folder(drawn, body, stride, run, out, thickness):
    """blender_worn.py's folder drawing each garment named in `thickness` as the run's own single-layer sheet (#223
    foundation step 3, the decisive free test of drawing what the run solved): from a drawn folder (`drawn_folder`'s)
    its shoes, hidden skin and fabrics, each garment's sim keys (`SHEET_KEYS`, and whom it lies under), and the run's
    frames with the body posed as the run had it (no arms turned in: the sheet is where the run left it)."""
    import shutil
    out.mkdir(parents=True, exist_ok=True)
    listing = json.loads((drawn / "worn.json").read_text())
    for entry in listing:
        if "skin" in entry:  # a shoe: its model, paint and skin as drawn
            for key in ("render", "paint", "skin"):
                shutil.copy(drawn / entry[key], out / entry[key])
        elif entry["name"] in thickness:
            drawing = np.load(drawn / entry["drawing"])
            kept = [key for key in drawing.files if key in SHEET_KEYS or key.startswith(("outer", "more"))]
            np.savez(out / f"{entry['name']}_sheet.npz", **{key: drawing[key] for key in kept})
        if entry.get("hide_body"):
            shutil.copy(drawn / entry["hide_body"], out / entry["hide_body"])
        shutil.copytree(drawn / entry["fabric"], out / entry["fabric"], dirs_exist_ok=True)
    (out / "worn.json").write_text(json.dumps(sheet_listing(listing, thickness), indent=1))
    names = [entry["name"] for entry in listing if "drawing" in entry]
    np.savez_compressed(out / "frames.npz", **drawn_frames(run, names, body, stride))


def pattern_sheet(drape, record, name, body):
    """A pattern route's garment (`../garments/inside/drape.py`'s run `drape`, its pattern's box mesh `record`) as
    blender_worn's sheet drawing: the run's sewn sheet at the bind as `sim_rest`, its faces, each point the skin
    weights of the body's nearest bind point (`sim_weights`, for the drawing's offsets; the sheet is drawn at the run's
    points), no smoothing, and each face corner's flat place on its panel in metres (`fabric_flat_m`, faces x 3 x 2:
    the library fabric's grain and scale)."""
    from tools.characters.generated.patterned import GARMENTCODE_UNIT_M
    box, copies = np.asarray(record["box"]), np.asarray(record["faces"])
    faces = np.asarray(drape[f"{name}/faces"])
    if faces.shape != copies.shape or not np.array_equal(box[copies], faces):
        raise ValueError(f"{name}: the run's faces are not its pattern record's (another pattern's run)")
    sewn = np.asarray(drape[f"{name}/sewn"], np.float64)
    nearest = cKDTree(np.asarray(body["bind"], np.float64)).query(sewn)[1]
    flat = np.asarray(record["flat"], np.float64) * GARMENTCODE_UNIT_M
    return {"sim_rest": sewn.astype(np.float32), "sim_faces": faces.astype(np.int32),
            "sim_weights": np.asarray(body["weights"], np.float32)[nearest], "rounds": np.array(0),
            "fabric_flat_m": flat[copies].astype(np.float32)}


def pattern_marks(record, garment, library, sewn, drawn, bind, thickness):
    """A pattern route's garment's construction marks (`../garments/details.py`: its outfit entry's `details`, each
    a score_lib decal) laid on its sheet at the keys drawn (`drawn`: {key: frames x sheet points x 3}): (the marks'
    triangles, each corner's st, each triangle's surface index, the surfaces, {key: frames x mark points x 3}), or
    None when it has none. They are laid a hair outside the drawn cloth's outer face (the sheet is solidified about
    its middle, so half its `thickness` out), facing away from the body as the run was sewn on it (`sewn` over the
    bind's skin, `bind`)."""
    from tools.characters.garments import details
    keys = sorted(drawn)
    counts = [len(drawn[key]) for key in keys]
    stacked = np.concatenate([np.asarray(sewn, np.float64)[None]] + [np.asarray(drawn[key], np.float64)
                                                                      for key in keys])
    made = details.laid(record, garment, library, stacked, bind, thickness / 2.0)
    if made is None:
        return None
    points, triangles, st, finish, surfaces = made
    ends = np.cumsum([1] + counts)
    return (triangles, st, finish, surfaces,
            {key: points[start:end].astype(np.float32) for key, start, end in zip(keys, ends[:-1], ends[1:])})


def marks_written(out, name, marks, library):
    """`pattern_marks`' marks of garment `name` into blender_worn's folder `out`: <name>_marks.npz (faces, st per
    corner, each face's surface index), each surface's library folder copied in as mark_<surface>; their worn.json
    entry."""
    import shutil
    triangles, st, finish, surfaces, _ = marks
    folders = []
    for surface in surfaces:
        kind, rest = surface["address"].split("/", 1)
        mark, version = rest.split("@")
        shutil.copytree(pathlib.Path(library) / kind / mark / version, out / f"mark_{mark}", dirs_exist_ok=True)
        folders.append(f"mark_{mark}")
    np.savez(out / f"{name}_marks.npz", faces=np.asarray(triangles, np.int32), st=np.asarray(st, np.float32),
             finish=np.asarray(finish, np.int32))
    return {"drawing": f"{name}_marks.npz", "surfaces": folders}


def loop_rows(faces, count):
    """One Loop subdivision step's weights on `faces` (on `count` points): (sparse (count + edges) x count: each point
    moved by Loop's rule (an inner point (1 - n b) itself plus b each of its n neighbours, b 3/16 for 3 and 3/(8n)
    past; a point on an open or non-manifold edge 3/4 itself and 1/8 each of its two such neighbours, kept where it
    has other than two), then each edge's new point (3/8 its ends and 1/8 the two far corners where two faces share
    it, else its middle); each face's three edges' new point numbers, count on)."""
    from scipy.sparse import vstack
    faces = np.asarray(faces, np.int64)
    sides = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    far = faces[:, [2, 0, 1]].ravel()
    unique, inverse, uses = np.unique(sides, axis=0, return_inverse=True, return_counts=True)
    inverse = inverse.ravel()
    inner = uses == 2
    rows = [np.repeat(np.arange(len(unique)), 2)]
    columns = [unique.ravel()]
    values = [np.repeat(np.where(inner, 0.375, 0.5), 2)]
    shared = inner[inverse]
    rows.append(inverse[shared])
    columns.append(far[shared])
    values.append(np.full(int(shared.sum()), 0.125))
    edge_rows = coo_matrix((np.concatenate(values), (np.concatenate(rows), np.concatenate(columns))),
                           shape=(len(unique), count)).tocsr()
    open_sides = unique[~inner]
    open_count = np.bincount(open_sides.ravel(), minlength=count)
    neighbours = np.bincount(unique.ravel(), minlength=count)
    beta = np.where(neighbours > 3, 3.0 / (8.0 * np.maximum(neighbours, 1)), 3.0 / 16.0)
    on_rim = open_count > 0
    rimmed = open_count == 2
    ends = np.concatenate([unique, unique[:, ::-1]])
    inner_pair = ~on_rim[ends[:, 0]]
    rim_pair = np.concatenate([~inner, ~inner]) & rimmed[ends[:, 0]]
    point_rows = [ends[inner_pair, 0], ends[rim_pair, 0], np.arange(count)]
    point_columns = [ends[inner_pair, 1], ends[rim_pair, 1], np.arange(count)]
    own = np.where(on_rim, np.where(rimmed, 0.75, 1.0), 1.0 - neighbours * beta)
    point_values = [beta[ends[inner_pair, 0]], np.full(int(rim_pair.sum()), 0.125), own]
    point_rows_matrix = coo_matrix((np.concatenate(point_values),
                                    (np.concatenate(point_rows), np.concatenate(point_columns))),
                                   shape=(count, count)).tocsr()
    return vstack([point_rows_matrix, edge_rows]).tocsr(), count + inverse.reshape(-1, 3)


def subdivided(faces, count, levels):
    """`faces` (on `count` points) each cut in four `levels` times by Loop's rule, the new points shared along shared
    edges (#223 wire62: cut at its edges' middles, a's puffer's fine points lay on the drape's flat 15 mm triangles,
    8 degrees apart at the median and 36 at the 90th percentile, and its highlights broke into the triangles' facets):
    (the fine faces, each fine point's weights over the points (sparse, fine points x `count`; a smooth surface over
    them), each fine face's parent face, each fine face corner's barycentric place in its parent (the flat places
    read linearly): fine faces x 3 x 3)."""
    from scipy.sparse import identity
    fine = np.asarray(faces, np.int64)
    weights = identity(count, format="csr")
    parent = np.arange(len(fine))
    bary = np.tile(np.eye(3), (len(fine), 1, 1))
    for _ in range(levels):
        step, middle = loop_rows(fine, weights.shape[0])
        weights = (step @ weights).tocsr()
        first, second, third = fine.T
        one_two, two_three, three_one = middle.T
        fine = np.concatenate([np.stack(corners, axis=1) for corners in
                               ((first, one_two, three_one), (one_two, second, two_three),
                                (three_one, two_three, third), (one_two, two_three, three_one))])
        place_one, place_two, place_three = bary[:, 0], bary[:, 1], bary[:, 2]
        half_12, half_23, half_31 = (place_one + place_two) / 2, (place_two + place_three) / 2, \
            (place_three + place_one) / 2
        bary = np.concatenate([np.stack(corners, axis=1) for corners in
                               ((place_one, half_12, half_31), (half_12, place_two, half_23),
                                (half_31, half_23, place_three), (half_12, half_23, half_31))])
        parent = np.tile(parent, 4)
    return fine, weights, parent, bary


def quilt_heights(sewn, skin, shares, reach=QUILT_FRONT_M):
    """A quilt's stitch lines as heights on the sewn garment (a28's `sheet_bound.quilted`, read on the pattern's
    sheet): `shares` of the way from its top to its hem on its front within `reach` of the body's middle (`skin`'s
    middle across, its points' middle front to back)."""
    sewn, skin = np.asarray(sewn, float), np.asarray(skin, float)
    front = (np.abs(sewn[:, 0] - np.median(skin[:, 0])) < reach) & (sewn[:, 2] > np.median(skin[:, 2]))
    top, hem = sewn[front, 1].max(), sewn[front, 1].min()
    return top - np.asarray(shares, float) * (top - hem)


def quilt_channel(sewn, skin, shares):
    """A quilt's channel (m): the median gap between its stitch lines, its front's top and its hem down the front
    (`quilt_heights`), the width its tubes' rise and round are shares of (QUILT_RISE_SHARE, QUILT_ROUND_SHARE)."""
    top, hem = quilt_heights(sewn, skin, [0.0, 1.0])
    return float(np.median(np.diff(np.sort(np.r_[0.0, np.asarray(shares, float), 1.0])))) * (top - hem)


def segments_away(points, starts, ends):
    """Each 2D point's distance to the nearest of the segments `starts` to `ends` (inf with none)."""
    if not len(starts):
        return np.full(len(points), np.inf)
    along = ends - starts
    length = np.einsum("ij,ij->i", along, along)
    offsets = points[:, None, :] - starts[None]
    share = np.clip(np.einsum("pij,ij->pi", offsets, along) / np.where(length > 0.0, length, 1.0), 0.0, 1.0)
    return np.linalg.norm(offsets - share[:, :, None] * along[None], axis=2).min(axis=1)


def quilt_panels(record, sewn, skin, quilt):
    """Each panel's quilt (a28's tubes carried onto the pattern, `lofts_at`): {panel: {"rim": its open edges (garment
    edges: hem, front, collar top, cuffs) and "ease": those and its seams to panels the quilt leaves flat, each as
    (starts, ends) on its flat panel in cm; for a panel `quilt["quilted"]` names, "fit" its flat place's map to its
    sewn height (m), "lines" the stitch lines' heights (`quilt_heights`) and "channel" their spacing
    (`quilt_channel`)}}. The lines are straight on each panel
    along its own grain, at the photo's heights where the panel was sewn."""
    from tools.characters.garments import details
    flat, box, panel_of = (np.asarray(record[key]) for key in ("flat", "box", "panel"))
    flat = flat.astype(float)
    names = [str(name) for name in record["panel_names"]]
    quilted = {names.index(name) for name in quilt["quilted"]}
    lines = quilt_heights(sewn, skin, quilt["shares"])
    channel = quilt_channel(sewn, skin, quilt["shares"])
    found = {}
    for panel, groups in details.classified(record, details.panel_edges(record)).items():
        rim = [side for group in ("edge", "neck") for side in groups.get(group, [])]
        ease = rim + [side for group, sides in groups.items() if group.startswith("seam:")
                      and int(group.split(":")[1]) not in quilted for side in sides]
        own = {"rim": tuple(flat[np.asarray(rim, np.int64).reshape(-1, 2)[:, column]] for column in (0, 1)),
               "ease": tuple(flat[np.asarray(ease, np.int64).reshape(-1, 2)[:, column]] for column in (0, 1))}
        if panel in quilted:
            mine = panel_of == panel
            design = np.c_[flat[mine], np.ones(mine.sum())]
            own["fit"] = np.linalg.lstsq(design, np.asarray(sewn, float)[box[mine], 1], rcond=None)[0]
            own["lines"], own["channel"] = lines, channel
        found[panel] = own
    return found


def lofts_at(panels, panel_of, flat_cm):
    """Each flat point's loft over its cloth (m), as a28 drew a puffer (sheet_bound `quilt_rise` and `stack_lift`):
    on a quilted panel QUILT_RISE_SHARE of its channel, a quarter round over QUILT_ROUND_SHARE of it (both read off
    the photo) from its nearest stitch line and from the panel's eased edges (`quilt_panels`), and on every panel its bound open edges standing the puffer's stacked edge
    (`hem_turn`: FABRIC nylon's stack over its cloth, across its hem turn), the higher of the two."""
    from tools.characters.generated import sheet_bound
    nylon = sheet_bound.FABRIC["nylon"]
    flat_cm = np.asarray(flat_cm, float)
    lofts = np.zeros(len(flat_cm))
    for panel in np.unique(panel_of):
        mine = panel_of == panel
        own, here = panels[int(panel)], flat_cm[mine]
        rim = segments_away(here, *own["rim"]) * 0.01
        band = np.where(np.isfinite(rim), sheet_bound.hem_turn(np.where(np.isfinite(rim), rim, 1.0),
                                                               lift=nylon["stack"] - nylon["cloth"],
                                                               turn=nylon["hem_turn"]), 0.0)
        rise = np.zeros(len(here))
        if "fit" in own:
            fitted = np.c_[here, np.ones(len(here))] @ own["fit"]
            line = np.abs(fitted[:, None] - own["lines"][None]).min(axis=1) / np.linalg.norm(own["fit"][:2]) * 0.01
            ease = segments_away(here, *own["ease"]) * 0.01
            round_m = QUILT_ROUND_SHARE * own["channel"]
            ease = np.where(np.isfinite(ease), ease, round_m)
            rise = QUILT_RISE_SHARE * own["channel"] * sheet_bound.quarter_round(line, round_m) \
                * sheet_bound.quarter_round(ease, round_m)
        lofts[mine] = np.maximum(band, rise)
    return lofts


def lofted_frames(weights, frames, faces, sign, inner, outer):
    """A lofted sheet's walls at each frame (`frames`: frames x sheet points x 3): its fine points (`weights` over the
    sheet's), the outer wall `outer` (per fine point, m) out along the sheet's normal (`sign` turning it away from
    the body) and the inner wall `inner` under it: frames x (outer points, then inner) x 3. It rides the sheet's own
    surface, so nothing swims over it."""
    from tools.characters.garments import details
    frames = np.asarray(frames, float)
    normals = details.vertex_normals(frames, faces)
    drawn = []
    for frame, normal in zip(frames, normals):
        points, along = weights @ frame, weights @ normal
        along = sign * along / np.maximum(np.linalg.norm(along, axis=1, keepdims=True), 1e-12)
        drawn.append(np.concatenate([points + along * outer[:, None], points - along * inner]))
    return np.asarray(drawn, np.float32)


def quilted_sheet(record, sewn, drawn, skin, thickness, quilt, levels=LOFT_LEVELS):
    """A puffer's sheet drawn with its loft (#223 wire60: a's pattern route drew her puffer a flat shirt jacket; a28's
    bound route stood its tubes out between the photo's stitch lines): the run's sheet cut finer (`subdivided`), each
    fine point's loft read on its panel (`lofts_at`, the least of its corners' across a seam) and its outer wall laid
    that far past half the cloth's `thickness` out along the sheet's normal, its inner wall half the thickness under,
    the two joined round the sheet's open edges, at the sewn rest and at every key drawn (`drawn`: {key: frames x
    sheet points x 3}). The run's drape is untouched. Returns (the drawing: `faces`, `flat_m` per face corner (the
    library tile's place), `material` per face, 0 the face and its rim, 1 its back; {key: frames x points x 3}; the
    lofts' p50, p90 and most in mm)."""
    from tools.characters.garments import details
    box, copies, panel_of = (np.asarray(record[key]) for key in ("box", "faces", "panel"))
    flat = np.asarray(record["flat"], float)
    sheet_faces = box[copies]
    fine, weights, parent, bary = subdivided(sheet_faces, len(sewn), levels)
    corner_flat = np.einsum("fcp,fpx->fcx", bary, flat[copies[parent]])
    corner_panel = np.repeat(panel_of[copies[parent, 0]], 3)
    corner_loft = lofts_at(quilt_panels(record, sewn, skin, quilt), corner_panel, corner_flat.reshape(-1, 2))
    loft = np.full(weights.shape[0], np.inf)
    np.minimum.at(loft, fine.ravel(), corner_loft)
    loft = np.where(np.isfinite(loft), loft, 0.0)
    sewn = np.asarray(sewn, float)
    sign = details.outward_sign(sewn, details.vertex_normals(sewn[None], sheet_faces)[0], np.asarray(skin, float))
    outer = fine if sign > 0 else fine[:, ::-1]
    count = weights.shape[0]
    corner_m = (corner_flat if sign > 0 else corner_flat[:, ::-1]) * 0.01
    sides = outer[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2)
    keyed = sides.min(axis=1) * count + sides.max(axis=1)
    _, inverse, counts = np.unique(keyed, return_inverse=True, return_counts=True)
    once = counts[inverse] == 1
    rim, rim_flat = sides[once], corner_m[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2, 2)[once]
    starts, ends = rim[:, 0], rim[:, 1]
    rim_faces = np.concatenate([np.stack([ends, starts, starts + count], axis=1),
                                np.stack([ends, starts + count, ends + count], axis=1)])
    rim_m = np.concatenate([rim_flat[:, [1, 0, 0]], rim_flat[:, [1, 0, 1]]])
    faces = np.concatenate([outer, outer[:, ::-1] + count, rim_faces])
    flat_m = np.concatenate([corner_m, corner_m[:, ::-1], rim_m])
    material = np.r_[np.zeros(len(outer)), np.ones(len(outer)), np.zeros(len(rim_faces))].astype(np.int32)
    half = thickness / 2.0
    points = {key: lofted_frames(weights, frames, sheet_faces, sign, half, half + loft)
              for key, frames in drawn.items()}
    lofted = loft[loft > 1e-6]
    measure = [round(float(value) * 1000, 2) for value in np.quantile(lofted, [0.5, 0.9, 1.0])] if len(lofted) else []
    return ({"faces": faces.astype(np.int32), "flat_m": flat_m.astype(np.float32), "material": material}, points,
            measure)


def zip_lines(record, zipped, up_share=ZIP_UP):
    """The open edges a zip runs along (a28's open front's tapes, `sheet_bound.finished`): on each panel
    `zipped` names, its open edge sides whose flat way lies within `up_share` of the panel's up (its front's edge, a
    collar's front end; never its hem or a collar's top), chained: [(panel, copy indices along the edge)]."""
    from tools.characters.garments import details
    flat = np.asarray(record["flat"], float)
    names = [str(name) for name in record["panel_names"]]
    found = []
    for panel, groups in details.classified(record, details.panel_edges(record)).items():
        if names[panel] not in zipped:
            continue
        up = details.panel_axes(record, panel)[0]
        sides = [side for group in ("edge", "neck") for side in groups.get(group, [])]
        way = [flat[second] - flat[first] for first, second in sides]
        upright = [side for side, step in zip(sides, way) if abs(step @ up) > up_share * np.linalg.norm(step)]
        found += [(panel, line) for line in details.chained(upright)]
    return found


def zip_pieces(record, sewn, lines, teeth_m, pull_m, pull_on_m):
    """The zip's strips and its pull as flat pieces: along each line (`zip_lines`) the library teeth strip
    (`teeth_m`: its repeat along and its width across, m) from its width inside the panel (v 0, the tape's stitch
    row) to the edge (v 1, the teeth's tips); and at the lowest foot of a line on her left (+x of the garment's
    middle, as a28's) the pull (`pull_m` across and down) centred across that tape, its top `pull_on_m` up it and
    the rest hanging past the hem: [(surface 0 teeth or 1 pull, panel, flat points cm, quads, st, the pull's foot's
    flat place or None)]."""
    from tools.characters.garments import details
    flat, box = np.asarray(record["flat"], float), np.asarray(record["box"])
    sewn = np.asarray(sewn, float)
    width, period = teeth_m[1] * 100.0, teeth_m[0] * 100.0
    pieces, feet = [], []
    for panel, copies in lines:
        line, along = details.resampled(flat[copies], details.STEP_CM)
        inward = details.inward(record, panel, line)
        points = np.concatenate([line + inward * width, line + inward * details.INSIDE_CM])
        rows = len(line)
        quads = np.asarray([[index, index + 1, rows + index + 1, rows + index] for index in range(rows - 1)])
        st = np.concatenate([np.c_[along / period, np.zeros(rows)], np.c_[along / period, np.ones(rows)]])
        pieces.append((0, panel, points, quads, st, None))
        heights = sewn[box[copies], 1]
        low = 0 if heights[0] < heights[-1] else -1
        feet.append((float(sewn[box[copies], 0].mean()), float(heights[low]), panel, line, inward, low))
    middle = float(np.median(sewn[:, 0]))
    left = [foot for foot in feet if foot[0] > middle]
    if left:
        _, _, panel, line, inward, low = min(left, key=lambda foot: foot[1])
        foot, up = line[low], line[1 if low == 0 else -2] - line[low]
        up /= np.linalg.norm(up)
        centre = foot + inward[low] * width / 2.0
        across = inward[low]
        u_values, v_values = np.meshgrid(np.linspace(0.0, 1.0, 3), np.linspace(0.0, 1.0, 11))
        st = np.c_[u_values.ravel(), v_values.ravel()]
        points = centre + np.outer(st[:, 0] - 0.5, across * pull_m[0] * 100.0) \
            + np.outer(pull_on_m * 100.0 - pull_m[1] * 100.0 * (1.0 - st[:, 1]), up)
        quads = np.asarray([[row * 3 + column, row * 3 + column + 1, (row + 1) * 3 + column + 1, (row + 1) * 3 + column]
                            for row in range(10) for column in range(2)])
        pieces.append((1, panel, points, quads, st, centre))
    return pieces


def pattern_zips(record, sewn, drawn, skin, thickness, quilt, surfaces, library):
    """A puffer's open zips (a28's: the library's moulded teeth along both fronts' edges and the collar's front ends,
    the slider and pull at her left front's foot), as `pattern_marks` gives a garment's marks: (triangles, st per
    corner, surface index per triangle, the `surfaces` ({"name", "address"}: the teeth strip, then the pull), {key:
    frames x mark points x 3}), or None with no zipped edge. Each piece rides its panel's triangles (`details.located`)
    a hair over the cloth's outer wall there, its loft included (`lofts_at`; the pull at its foot's), along the
    sheet's normal."""
    from tools.characters.garments import details
    from tools.characters.generated import sheet_bound
    lines = zip_lines(record, quilt["zipped"])
    if not lines:
        return None
    sizes = [details.mark_record(library, surface)["size_m"] for surface in surfaces]
    panels = quilt_panels(record, sewn, skin, quilt)
    sheet_faces = np.asarray(record["box"])[np.asarray(record["faces"])]
    keys = sorted(drawn)
    counts = [len(drawn[key]) for key in keys]
    frames = np.concatenate([np.asarray(sewn, float)[None]] + [np.asarray(drawn[key], float) for key in keys])
    normals = details.vertex_normals(frames, sheet_faces)
    sign = details.outward_sign(frames[0], normals[0], np.asarray(skin, float))
    triangles, corners_st, finish, laid = [], [], [], []
    offset = 0
    for surface, panel, flat_points, quads, st, foot in zip_pieces(record, sewn, lines, sizes[0], sizes[1],
                                                                   sheet_bound.PULL_ON_M):
        at = flat_points if foot is None else np.asarray([foot])
        loft = lofts_at(panels, np.full(len(at), panel), at)
        lift = thickness / 2.0 + details.CLEAR_M + loft + (ZIP_PULL_LIFT_M if surface else 0.0)
        corners, weights = details.located(record, panel, flat_points)
        carried = np.einsum("fpcx,pc->fpx", frames[:, corners], weights)
        normal = np.einsum("fpcx,pc->fpx", normals[:, corners], weights)
        normal /= np.maximum(np.linalg.norm(normal, axis=-1, keepdims=True), 1e-12)
        laid.append(carried + normal * sign * lift[None, :, None])
        for quad in quads:
            for triangle in ((quad[0], quad[1], quad[2]), (quad[0], quad[2], quad[3])):
                triangles.append([offset + corner for corner in triangle])
                corners_st.append(st[list(triangle)])
                finish.append(surface)
        offset += len(flat_points)
    points = np.concatenate(laid, axis=1)
    ends = np.cumsum([1] + counts)
    return (np.asarray(triangles), np.asarray(corners_st), np.asarray(finish), list(surfaces),
            {key: points[start:end].astype(np.float32) for key, start, end in zip(keys, ends[:-1], ends[1:])})


def marks_joined(first, second):
    """Two garments' marks (`pattern_marks`' form, either None) as one: the second's points, triangles and surfaces
    after the first's."""
    if first is None or second is None:
        return first if second is None else second
    count = next(iter(first[4].values())).shape[1]
    return (np.concatenate([first[0], np.asarray(second[0]) + count]), np.concatenate([first[1], second[1]]),
            np.concatenate([first[2], np.asarray(second[2]) + len(first[3])]), list(first[3]) + list(second[3]),
            {key: np.concatenate([first[4][key], second[4][key]], axis=1) for key in first[4]})


def quilted_written(out, name, record, sewn, frames, skin, thickness, colour, quilt, library):
    """A quilted garment's loft and zips into blender_worn's folder `out` (`quilted_sheet`, `pattern_zips`):
    <name>_loft.npz and its frames as `<key>/<name>_loft`; the zips joined to its marks, dyed to its colour (the zip
    marks' own grey over fabrics.ZIP_GREY times `colour`, linear; as a28's render dyed them): (the worn.json entry's
    `loft`, the zips' marks or None, the dye per mark folder)."""
    from tools.characters.garments import fabrics
    from tools.characters.generated import sheet_bound
    drawn = {key[:-len(name) - 1]: frames[key] for key in list(frames) if key.endswith(f"/{name}")}
    drawing, points, measure = quilted_sheet(record, sewn, drawn, skin, thickness, quilt)
    np.savez(out / f"{name}_loft.npz", **drawing)
    frames.update({f"{key}/{name}_loft": value for key, value in points.items()})
    print(f"{name}: lofted, {len(drawing['faces'])} triangles, loft p50/p90/most {measure} mm", flush=True)
    surfaces = [{"name": mark, "address": f"surface/{mark}@1"} for mark in sheet_bound.ZIP_MARKS]
    zips = pattern_zips(record, sewn, drawn, skin, thickness, quilt, surfaces, library)
    dye = {} if colour is None else {f"mark_{mark}": (np.asarray(colour, float) / fabrics.ZIP_GREY[0]).round(5).tolist()
                                     for mark in sheet_bound.ZIP_MARKS}
    return {"drawing": f"{name}_loft.npz"}, zips, dye


def pattern_folder(run, body, stride, out, looks, shoes=None, contrast=None, details=None, quilts=None):
    """blender_worn.py's folder drawing a pattern route's run (#223 wire58: the drape had no link to the full-look
    body): each garment the run's own sheet (`pattern_sheet`) in its library fabric, `looks` innermost first, each
    (name, its pattern record npz, the fabric folder, its sheen, the cloth's thickness in m, its colour as sRGB 0-255
    or None for the fabric tile's own); the body's skin under the sheets left undrawn (`skin_covered`), the shoes as
    `drawn_folder`'s (`shoes_drawn`), and the run's frames with the body posed as the run had it. Given `details`
    (an outfit's garments by name and the score_lib folder their marks are fetched into), a garment whose outfit entry
    names `details` also carries its construction marks (`pattern_marks`: seams, hems, pockets, fly, loops, rivets
    and wear fades on its panels), drawn on the sheet as `<name>_marks` (#223 wire59: a's jeans drew no seam). Given
    `quilts` ({name: (its quilt: the photo's stitch line `shares`, the `quilted` and `zipped` panels' names; the
    score_lib folder its zip marks are fetched into)}), that garment is drawn lofted with its zips
    (`quilted_written`, #223 wire60)."""
    import shutil
    from tools.characters.whole import twin
    out.mkdir(parents=True, exist_ok=True)
    listing, sheets, records = [], [], {}
    for name, record, fabric, sheen, thickness, colour in looks:
        records[name] = dict(np.load(record))
        sheet = pattern_sheet(run, records[name], name, body)
        np.savez(out / f"{name}_sheet.npz", **sheet)
        shutil.copytree(fabric, out / f"fabric_{name}", dirs_exist_ok=True)
        linear = None if colour is None else twin.to_linear(np.asarray(colour, np.float64)).round(5).tolist()
        listing.append({"name": name, "drawing": f"{name}_sheet.npz", "fabric": f"fabric_{name}",
                        "sheen": float(sheen), "hide_body": "body_hidden.npz",
                        "sheet": {"thickness_m": float(thickness), "colour": linear}})
        sheets.append((sheet["sim_rest"].astype(np.float64), sheet["sim_faces"]))
    skin = np.asarray(body["bind"], np.float64)
    hidden = skin_covered(skin, np.asarray(body["faces"]), sheets)
    np.savez(out / "body_hidden.npz", points=skin[hidden])
    print(f"body: {int(hidden.sum())} of {len(skin)} skin points under the sheets left undrawn", flush=True)
    if shoes is not None:
        listing += shoes_drawn(pathlib.Path(shoes[0]), out, shoes[1:], contrast)
    names = [look[0] for look in looks]
    frames = drawn_frames(run, names, body, stride)
    garments, library = details if details is not None else ({}, None)
    quilts = quilts or {}
    for name, _, _, _, thickness, _ in looks:
        entry = next(entry for entry in listing if entry["name"] == name)
        sewn = np.asarray(run[f"{name}/sewn"])
        drawn = {key[:-len(name) - 1]: frames[key] for key in frames if key.endswith(f"/{name}")}
        marks = pattern_marks(records[name], garments[name], library, sewn, drawn, skin, thickness) \
            if garments.get(name, {}).get("details") else None
        dye = {}
        if name in quilts:
            entry["loft"], zips, dye = quilted_written(out, name, records[name], sewn, frames, skin, thickness,
                                                       entry["sheet"]["colour"], *quilts[name])
            marks = marks_joined(marks, zips)
        if marks is None:
            continue
        entry["marks"] = marks_written(out, name, marks, quilts[name][1] if name in quilts else library)
        if dye:
            entry["marks"]["dyed"] = dye
        frames.update({f"{key}/{name}_marks": points for key, points in marks[4].items()})
        print(f"{name}: {len(marks[0])} mark triangles ({', '.join(item['name'] for item in marks[3])})", flush=True)
    (out / "worn.json").write_text(json.dumps(listing, indent=1))
    np.savez_compressed(out / "frames.npz", **frames)


def crossing_points(points, faces, other, other_faces):
    """Which points of one mesh lie on an edge passing through the other's triangles (a mask; the candidates looked
    for round each triangle, as a few stretched edges made the edge-wise search's reach take all memory)."""
    from tools.characters.garments.inside import laying
    edges = laying.edges_of(faces)
    segment, _ = laying.through(points, edges, other, other_faces, edge_wise=False)
    found = np.zeros(len(points), bool)
    found[edges[segment].ravel()] = True
    return found


def job_of(body_path, fit, rows, frames=None):
    """The Newton job for the fitted garments (`rows`: [(name, cloth.json row)], innermost first)."""
    from score.stages.people_cloth import material_of
    from tools.characters import garments
    table = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]
    listed = []
    for name, row in rows:
        sim = np.load(fit / f"{name}_sim.npz")
        listed.append({"name": name, "sim": str(fit / f"{name}_sim.npz"),
                       "material": material_of(table[row], sim["points"], sim["faces"], garments.THICKNESS_M)})
    drape = garments.DRAPE
    job = {key: drape[key] for key in ("device", "rate", "substeps", "iterations", "gravity", "contact")}
    job.update({"settle_seconds": SETTLE_SECONDS, "still_seconds": drape["still_seconds"], "body": str(body_path),
                "garments": listed, "self": {**drape["self"], "on": False}, "layer_gap": RUN_GAP_M})
    if json.loads((fit / "fit.json").read_text()).get("layers") == "every":  # each under every one over it
        job["layers"] = "every"
    if frames:
        job["frames"] = int(frames)
    return job


def contrast_most(model):
    """How far a model's paint may be widened toward its photo garment's (`toned_paint`): PROJECTED_CONTRAST_MOST for
    a paint laid from its own pictures (its material named by projected.py), CONTRAST_MOST for any other."""
    from tools.characters.generated import projected
    named = getattr(model.visual.material, "name", None)
    return PROJECTED_CONTRAST_MOST if named == projected.PAINT_NAME else CONTRAST_MOST


def photo_garment(photo, mask):
    """The photo garment's pixels (sRGB 0..1) its `mask` holds, read PHOTO_INSET_PX in from its edge."""
    from PIL import Image
    from scipy.ndimage import binary_erosion
    pixels = np.asarray(Image.open(photo).convert("RGB"), float) / 255.0
    return pixels[binary_erosion(np.asarray(Image.open(mask).convert("L")) > 127, iterations=PHOTO_INSET_PX)]


def model_paint_toned(model, photo, mask):
    """The model's own paint (its base colour picture) toned onto its photo garment (`toned_paint` on the texels its
    faces cover, `photo_garment`, widened as `contrast_most` allows): (the toned picture, the toning's record)."""
    from PIL import Image
    paint = np.asarray(model.visual.material.baseColorTexture.convert("RGB"), float) / 255.0
    used = used_texels(np.asarray(model.visual.uv, float), np.asarray(model.faces), paint.shape[:2])
    toned, record = toned_paint(paint.reshape(-1, 3), used.ravel(), photo_garment(photo, mask), contrast_most(model))
    return Image.fromarray((toned.reshape(paint.shape) * 255 + 0.5).astype(np.uint8)), record


def look_written(out, name, model, photo, mask, fabric, sheen, flat=False, contrast=None):
    """A drawn model's paint (its broad shading divided out first when `flat`, `shading_flattened`) toned onto its
    photo garment and its fabric copied into blender_worn.py's folder: its worn.json entry (render and drawing to be
    named by the caller)."""
    import shutil
    from PIL import Image
    uv = np.asarray(model.visual.uv, float)
    picture = model.visual.material.baseColorTexture.convert("RGB")
    paint = np.asarray(picture, float) / 255.0
    used = used_texels(uv, np.asarray(model.faces), paint.shape[:2])
    scales = None
    if flat:
        paint, scales = shading_flattened(paint, uv, np.asarray(model.vertices), np.asarray(model.faces))
    toned, record = toned_paint(paint.reshape(-1, 3), used.ravel(), photo_garment(photo, mask),
                                contrast_most(model) if contrast is None else contrast)
    Image.fromarray((toned.reshape(paint.shape) * 255 + 0.5).astype(np.uint8)).save(out / f"{name}_paint.png")
    shutil.copytree(fabric, out / f"fabric_{name}", dirs_exist_ok=True)
    if scales is not None:
        record["flattened"] = scales
    return {"name": name, "paint": f"{name}_paint.png", "fabric": f"fabric_{name}", "sheen": float(sheen),
            "metres_per_uv": metres_per_uv(np.asarray(model.vertices), np.asarray(model.faces), uv), "tone": record}


def shoes_drawn(shoes, out, look, contrast=None):
    """The shoes (`shoes.py`'s folder) in blender_worn.py's folder beside the cloth: each shoe's drawn model at the
    bind and its skin weights (`skin`: the drawing skins it to the body's armature), the skin under the shoes' tops
    left undrawn (`hide_body`): its worn.json entries."""
    import shutil
    photo, mask, fabric, sheen = look
    shutil.copy(shoes / "hidden.npz", out / "shoes_hidden.npz")
    listing = []
    for side in ("left", "right"):
        name = f"shoe_{side}"
        model = trimesh.load(shoes / f"{name}_render.glb", force="mesh")
        for suffix in ("_render.glb", "_skin.npz"):
            shutil.copy(shoes / f"{name}{suffix}", out / f"{name}{suffix}")
        listing.append({**look_written(out, name, model, photo, mask, fabric, sheen, contrast=contrast),
                        "render": f"{name}_render.glb",
                        "skin": f"{name}_skin.npz", "hide_body": "shoes_hidden.npz"})
        print(name, json.dumps(listing[-1]), flush=True)
    return listing


def drawing_written(path, drawn, carried, sim, body, render, outer=None, further=(), separate=False):
    """A garment's drawing (`drawing_of`) for blender_worn.py: the model's own points as its file holds them
    (`points`, glTF's frame: Blender's points are matched to them), its fitted `rest`, `weights`, `corners` and
    `shares` on the sim, the
    sim's fitted rest (`sim_rest`), `sim_weights` and `sim_faces`, and with `outer` its name and each sim point's place
    on it (`outer_followed`), and the same for each garment worn `further` over it (`more_outer`, `more<k>_*`; #223
    wdress: a roll-neck's sleeves under a coat's with a scarf between them on the chest). The model is written to
    `render`, with `separate` without its faces across a sleeve's cut (`across_cut`) and its drawing on the points
    left: {how many faces were cut, how many sim points follow the outer garment}. (The drawn points laid under the
    outer sim and the webbing laid on the sim went with the fit's pushes, #223 garment foundation step 8: the fit keeps
    the sheets apart, and the drawn garment is the run's own sheet, step 3.)"""
    import shutil
    model = trimesh.load(drawn, force="mesh", process=False)
    points, model_faces = np.asarray(model.vertices, float), np.asarray(model.faces)
    rest, weights, corners, shares = drawing_of(points, model_faces, carried["points"], sim["points"], sim["faces"],
                                                sim["weights"])
    spans = across_cut(model_faces, corners, shares, sim["weights"], [str(name) for name in body["names"]]) \
        if separate else np.zeros(len(model_faces), bool)
    if spans.any():
        model.update_faces(~spans)
        used = np.zeros(len(points), bool)
        used[np.asarray(model.faces).ravel()] = True
        model.remove_unreferenced_vertices()
        model.export(render)
        points, rest, weights, corners, shares = (values[used] for values in (points, rest, weights, corners, shares))
    else:
        shutil.copy(drawn, render)
    made = {"points": points.astype(np.float32), "weights": weights.astype(np.float32),
            "corners": corners.astype(np.int32), "shares": shares.astype(np.float32),
            "sim_rest": sim["points"].astype(np.float32), "sim_weights": sim["weights"].astype(np.float32),
            "sim_faces": sim["faces"].astype(np.int32), "rounds": np.array(FOLLOW_ROUNDS)}
    record = {"cut_across": int(spans.sum())}
    for number, (name, outer_sim) in enumerate(further):  # farther ones first, the next one over it last
        corners_more, shares_more, share_more = outer_followed(sim["points"], outer_sim["points"], outer_sim["faces"])
        made.update({f"more{number}_corners": corners_more.astype(np.int32),
                     f"more{number}_shares": shares_more.astype(np.float32),
                     f"more{number}_share": share_more.astype(np.float32)})
    if further:
        made["more_outer"] = np.array([name for name, _ in further])
    if outer is not None:
        name, outer_sim = outer
        outer_corners, outer_shares, share = outer_followed(sim["points"], outer_sim["points"], outer_sim["faces"])
        made.update(outer=np.array(name), outer_corners=outer_corners.astype(np.int32),
                    outer_shares=outer_shares.astype(np.float32), outer_share=share.astype(np.float32))
        record["following_outer"] = int((share > 0.5).sum())
    np.savez(path, rest=rest.astype(np.float32), **made)
    return record


def drawn_folder(body, stride, fit, run, out, looks, shoes=None, arms_in=0.0, contrast=None, separate=()):
    """blender_worn.py's folder (module docstring, `draw`): each garment's model, its drawing (`drawing_written`; a
    garment named in `separate` without its faces across a sleeve's cut), toned paint and fabric, and the run's
    frames."""
    out.mkdir(parents=True, exist_ok=True)
    listing = []
    names = [look[0] for look in looks]
    for number, (name, photo, mask, fabric, sheen) in enumerate(looks):
        drawn = fit / f"{name}_drawn.glb" if (fit / f"{name}_drawn.glb").exists() else fit / f"{name}_render.glb"
        outer = (names[number + 1], np.load(fit / f"{names[number + 1]}_sim.npz")) if number + 1 < len(names) \
            else None
        every = json.loads((fit / "fit.json").read_text()).get("layers") == "every"
        further = [(names[later], np.load(fit / f"{names[later]}_sim.npz"))
                   for later in range(len(names) - 1, number + 1, -1)] if every else []
        drawing = drawing_written(out / f"{name}_drawing.npz", drawn, np.load(fit / f"{name}_carried.npz"),
                                  np.load(fit / f"{name}_sim.npz"), body, out / f"{name}_render.glb", outer, further,
                                  name in separate)
        model = trimesh.load(out / f"{name}_render.glb", force="mesh")
        listing.append({**look_written(out, name, model, photo, mask, fabric, sheen, flat=True, contrast=contrast),
                        "render": f"{name}_render.glb", "drawing": f"{name}_drawing.npz", "drawn": drawing,
                        "hide_body": "body_hidden.npz"})
        print(name, json.dumps(listing[-1]), flush=True)
    skin = np.asarray(body["bind"], float)
    models = [(np.load(out / f"{name}_drawing.npz")["rest"].astype(float),  # each model at its fitted rest
               np.asarray(trimesh.load(out / f"{name}_render.glb", force="mesh", process=False).faces))
              for name in names]
    hidden = skin_covered(skin, np.asarray(body["faces"]), models)
    np.savez(out / "body_hidden.npz", points=skin[hidden])
    print(f"body: {int(hidden.sum())} of {len(skin)} skin points under the garments left undrawn", flush=True)
    if shoes is not None:
        listing += shoes_drawn(pathlib.Path(shoes[0]), out, shoes[1:], contrast)
    (out / "worn.json").write_text(json.dumps(listing, indent=1))
    np.savez_compressed(out / "frames.npz", **drawn_frames(run, names, body, stride, arms_in=arms_in))


def pattern_look(item):
    """`pattern`'s look argument <name>=<record npz>=<fabric folder>=<sheen>=<thickness m>[=<r,g,b sRGB>] as
    `pattern_folder` takes it."""
    name, record, fabric, sheen, thickness, *colour = item.split("=")
    return (name, pathlib.Path(record), pathlib.Path(fabric), float(sheen), float(thickness),
            [float(value) for value in colour[0].split(",")] if colour else None)


def command():
    """The subcommand's arguments run (module docstring)."""
    given = sys.argv[1:]
    if given[0] == "job":
        frames = given[given.index("--frames") + 1] if "--frames" in given else None
        rows = [tuple(item.split("=")) for item in given[4:] if "=" in item]
        job = job_of(pathlib.Path(given[1]), pathlib.Path(given[2]), rows, frames)
        pathlib.Path(given[3]).write_text(json.dumps(job, indent=1))
        print(json.dumps({garment["name"]: garment["material"] for garment in job["garments"]}))
    elif given[0] == "piece":
        labels = np.load(given[2])
        ids = {str(name): int(number) for name, number in zip(labels["label_names"], labels["label_ids"])}
        piece, left = piece_of(trimesh.load(given[1], force="mesh", process=False), labels["face_label"], ids,
                               given[3].split(","))
        piece.export(given[4])
        print(json.dumps({"faces": len(piece.faces), "left_out": left}))
        print("PIECE DONE")
    elif given[0] == "draw":
        body = np.load(given[1])
        stride = json.loads(pathlib.Path(given[2]).read_text())["stride"]
        shoes_given = given[given.index("--shoes") + 1] if "--shoes" in given else "--"
        shoes = shoes_given.split("=") if "--shoes" in given else None
        arms_in = float(given[given.index("--arms-in") + 1]) if "--arms-in" in given else 0.0
        contrast = float(given[given.index("--contrast") + 1]) if "--contrast" in given else None
        separate = tuple(given[given.index("--separate") + 1].split(",")) if "--separate" in given else ()
        looks = [item.split("=") for item in given[6:] if item.count("=") == 4 and not item.startswith(shoes_given)]
        drawn_folder(body, stride, pathlib.Path(given[3]), dict(np.load(given[4])), pathlib.Path(given[5]), looks,
                     shoes, arms_in, contrast, separate)
        print("WORN DRAW DONE")
    elif given[0] == "sheet":
        thickness = {name: float(value) for name, value in (item.split("=") for item in given[6:])}
        sheet_folder(pathlib.Path(given[1]), np.load(given[2]), json.loads(pathlib.Path(given[3]).read_text())["stride"],
                     dict(np.load(given[4])), pathlib.Path(given[5]), thickness)
        print("WORN SHEET DONE")
    elif given[0] == "pattern":
        shoes_given = given[given.index("--shoes") + 1] if "--shoes" in given else "--"
        shoes = shoes_given.split("=") if "--shoes" in given else None
        contrast = float(given[given.index("--contrast") + 1]) if "--contrast" in given else None
        details_given = given[given.index("--details") + 1] if "--details" in given else "--"
        details = None
        if "--details" in given:
            outfit, library = details_given.split("=")
            garments = json.loads(pathlib.Path(outfit).read_text())["garments"]
            details = ({garment["name"]: garment for garment in garments}, pathlib.Path(library))
        quilt_given = given[given.index("--quilt") + 1] if "--quilt" in given else "--"
        quilts = None
        if "--quilt" in given:
            name, quilt, library = quilt_given.split("=")
            quilts = {name: (json.loads(pathlib.Path(quilt).read_text()), pathlib.Path(library))}
        looks = [pattern_look(item) for item in given[5:]
                 if "=" in item and item not in (shoes_given, details_given, quilt_given)]
        pattern_folder(dict(np.load(given[3])), np.load(given[1]),
                       json.loads(pathlib.Path(given[2]).read_text())["stride"], pathlib.Path(given[4]), looks,
                       shoes, contrast, details, quilts)
        print("WORN PATTERN DONE")
    else:
        person = tuple(given[given.index("--person") + 1].split("=")) if "--person" in given else None
        every, centre, inputs_only = "--every" in given, "--centre-legs" in given, "--inputs-only" in given
        sleeved = tuple(given[given.index("--sleeved") + 1].split(",")) if "--sleeved" in given else ()
        reach = float(given[given.index("--hold-reach") + 1]) if "--hold-reach" in given else LAYER_REACH_M
        placed = tuple(given[given.index("--as-placed") + 1].split(",")) if "--as-placed" in given else ()
        weld = tuple(given[given.index("--weld") + 1].split(",")) if "--weld" in given else ()
        by_sleeve = tuple(given[given.index("--by-sleeve") + 1].split(",")) if "--by-sleeve" in given else ()
        fabrics = dict(item.split("=") for item in given[given.index("--fabrics") + 1].split(",")) \
            if "--fabrics" in given else {}
        given = [item for number, item in enumerate(given) if not {"--person", "--sleeved", "--hold-reach",
                                                                    "--as-placed", "--weld", "--by-sleeve",
                                                                    "--fabrics"} & set(
            given[max(number - 1, 0):number + 1]) and item not in ("--every", "--centre-legs", "--inputs-only")]
        fitted(*given[1:3], given[3:], fabrics, person, every, sleeved, reach, centre, placed, weld, by_sleeve,
               inputs_only) \
            if given[0] == "fit" else fitted(*given[0:2], given[2:], fabrics, person, every, sleeved, reach, centre,
                                             placed, weld, by_sleeve, inputs_only)


def slits_welded(points, faces, reach=SLIT_M, apart=SLIT_APART):
    """A slit the sim mesh opened where the model is whole closed: each rim point and its nearest rim point across
    (more than `apart` steps along its rim, within `reach`), when each is the other's nearest, merged at their middle
    (#223 wdress: the wide jeans' sim split 15 to 30 cm up each leg's inner side, the model whole there within 2 mm of
    the middles, and the drawn legs opened at the hem): (points, faces, how many pairs were merged)."""
    rim_points, position = [], {}
    for number, loop in enumerate(cloth_mesh.rims(faces)):
        for step, point in enumerate(loop):
            position[int(point)] = (number, step, len(loop))
            rim_points.append(int(point))
    if not rim_points:
        return points, faces, 0
    rim_points = np.array(rim_points)
    tree = cKDTree(points[rim_points])

    def across(first, second):
        loop_one, step_one, size = position[first]
        loop_two, step_two, _ = position[second]
        gap = abs(step_one - step_two)
        return loop_one != loop_two or min(gap, size - gap) > apart

    partner = {}
    for index, point in enumerate(rim_points):
        for distance, other in zip(*tree.query(points[point], k=min(16, len(rim_points)), distance_upper_bound=reach)):
            if np.isfinite(distance) and other != index and across(point, int(rim_points[other])):
                partner[int(point)] = int(rim_points[other])
                break
    keep = np.arange(len(points))
    moved = points.copy()
    merged = 0
    for point, other in partner.items():
        if partner.get(other) == point and point < other:
            moved[point] = 0.5 * (points[point] + points[other])
            keep[other] = point
            merged += 1
    faces = keep[faces]
    faces = faces[(faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])]
    used = np.unique(faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return moved[used], number[faces], merged


def face_paint(model):
    """Each face's paint (CIELAB) read at its middle's texture place."""
    from skimage.color import rgb2lab
    picture = np.asarray(model.visual.material.baseColorTexture.convert("RGB"), float) / 255.0
    places = np.asarray(model.visual.uv, float)[np.asarray(model.faces)].mean(axis=1)
    rows = np.clip(((1.0 - places[:, 1]) * picture.shape[0]).astype(int), 0, picture.shape[0] - 1)
    columns = np.clip((places[:, 0] * picture.shape[1]).astype(int), 0, picture.shape[1] - 1)
    return rgb2lab(picture[rows, columns][None])[0]


def piece_of(person, face_label, ids, wanted, off=PIECE_COLOUR_OFF):
    """A garment cut out of the full-person model by its labels (`wanted` of `ids`, {name: label id}), in that
    model's frame with its own paint, for a garment whose own TRELLIS.2 model cannot be worn (#223 wdress: the scarf's
    own model made its loop a flat ring in the picture's plane). A labelled face whose paint lies more than `off` from
    the piece's median colour (CIELAB a and b) is another garment's under the labels' edge and is left out (#223
    wdress2: the coat's paint on 5600 of the scarf's faces drew as orange flakes at its edge): (piece, faces left
    out)."""
    labelled = np.flatnonzero(np.isin(face_label, [ids[name] for name in wanted]))
    paint = face_paint(person)[labelled]
    unlike = np.linalg.norm(paint[:, 1:] - np.median(paint[:, 1:], axis=0), axis=1) > off
    piece = person.submesh([labelled[~unlike]], append=True)
    piece.remove_unreferenced_vertices()
    return piece, int(unlike.sum())


def hooded(name):
    """Whether a garment has a hood that may lie out over the garment worn over it (`hood_band`): a hoodie's. A
    scarf at the back of the neck lies under a coat's collar, never out over it (#223 wdress)."""
    return name.startswith("hood")


def layer_pairs(made, every=False):
    """(inner, outer) garments kept in order, innermost first: each under the next, and with `every` under every one
    worn over it, nearest first (#223 wdress: a roll-neck under a scarf under a coat, the coat's sleeves over the
    roll-neck's with no scarf between)."""
    pairs = list(zip(made[:-1], made[1:]))
    if every:
        pairs += [(made[low], made[low + step]) for step in range(2, len(made)) for low in range(len(made) - step)]
    return pairs


def fitted(body_path, out, garments_given, fabrics, person=None, every=False, sleeved=(), hold_reach=LAYER_REACH_M,
           centre_legs=False, as_placed=(), weld=(), by_sleeve=(), inputs_only=False):
    """The fit (module docstring steps 1 to 6) of each `name=placed glb=matrix npz`, innermost
    first, each of its fabric's cloth.json row
    in `fabrics` {name: row} (its standoff, `standoff_of`); with `every`, each garment kept
    under every one worn over it (`layer_pairs`); a garment named in `sleeved` has sleeves whatever `covers_arms`
    reads (#223 wdress: a puffer's fat sleeves, held lower than the body's arms, lie past ARM_COVER_M of 70% of them);
    an inner garment takes the outer one's hold only where it lies within `hold_reach` of the skin (`under_hold`);
    a garment with no sleeves (trousers) has its hem laid where the full-person model wears it (`person`: its glb and
    the matrix npz carrying it onto the body; `hem_target`, `legs_lengthened`); with `centre_legs` each trouser leg is
    moved onto the body's leg (`legs_centred`, before its sim mesh is read); a garment named in `as_placed`
    has its arm pose looked for within AS_PLACED_DEG of where it was placed (#223 wdress: the older woman's coat
    sleeves lay near her arms as placed, and the arm pose found turned her arm 25 degrees down into the coat's wide
    side and raised the sleeves level with her shoulders; kept as placed, they ran 10 degrees steeper than her arms and
    her forearm came out through them); a garment named in `by_sleeve` has its arm pose read off its sleeve alone
    (`arm_pose_by_sleeve`); a garment named in `weld` has its sim's slits closed (`slits_welded`); with `inputs_only`
    it stops at the fit's arrays (<out>/fit_inputs.npz and fit.json), the fit left to a card pod where this PC's card
    queue is not. Refused (after writing every file, for a look) when the fit leaves a crossing: that sheet's build is
    at fault."""
    missing = [given.split("=")[0] for given in garments_given if given.split("=")[0] not in fabrics]
    if missing:
        raise SystemExit(f"{', '.join(missing)}: no fabric row given (--fabrics name=row,...): its thickness keeps it "
                         f"off the body and the layers")
    body_path, out = pathlib.Path(body_path), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    body = np.load(body_path)
    skin, skin_faces = body["bind"].astype(float), body["faces"].astype(np.int64)
    names = [str(name) for name in body["names"]]
    record, made = {}, []
    for layer, given in enumerate(garments_given):
        name, placed, matrix = given.split("=")
        if (out / f"{name}_sim0.npz").exists():  # made before in this folder: the sim mesh as carried is reused
            made_before = np.load(out / f"{name}_sim0.npz")
            points, faces = made_before["points"], made_before["faces"]
        else:
            render = carried(trimesh.load(placed), np.load(matrix)["matrix"])
            has_sleeves = name in sleeved or covers_arms(np.asarray(render.vertices)[::50], skin, body["weights"],
                                                         names, body["joints"])
            if centre_legs and not has_sleeves:  # the legs on the body's before the shell is read (#223 wdress2: read
                # 10 cm off her shins, the shins stood through each leg's inner side and its outer side was taken
                # inside out there: a 17 to 23 cm slit up each inner hem, open in the drawing however it was welded)
                moved, centred = legs_centred(np.asarray(render.vertices), skin, body["weights"], body["joints"],
                                              names)
                moved, centred["rounded"] = legs_rounded(moved, body["joints"], names)
                render.vertices = moved
                print(name, "legs centred before the sim mesh", json.dumps(centred), flush=True)
            render.export(out / f"{name}_render.glb")
            welded = trimesh.Trimesh(render.vertices, render.faces, process=True)
            model = np.asarray(welded.vertices)
            held_by = skinned(skin, body["weights"], body["joints"],
                              sleeves_pose(model[::50], skin, body["weights"], body["joints"], names)[0]) \
                if has_sleeves else skin
            points, faces = sim_mesh(model, np.asarray(welded.faces), [skin, held_by], skin_faces)
            np.savez(out / f"{name}_sim0.npz", points=points, faces=faces)
        points, faces = main_cloth(points, faces)
        if name in weld:
            points, faces, welds = slits_welded(points, faces)
        drawn = trimesh.load(out / f"{name}_render.glb", force="mesh")
        if name in sleeved or covers_arms(points, skin, body["weights"], names, body["joints"]):
            carried_points, points, faces, turns = unposed(points, faces, skin, body["weights"], body["joints"], names,
                                                           AS_PLACED_DEG if name in as_placed else None,
                                                           name in by_sleeve)
            depth = drawn_depth(carried_points, faces, np.asarray(drawn.vertices), np.asarray(drawn.faces))
            outermost = layer == len(garments_given) - 1
            past = SLEEVE_PAST_M if outermost else UNDER_PAST_M  # under-sleeves in the cuffs
            points, turns["sleeves"] = sleeves_to_wrists(points, skin, skin_faces, body["weights"], body["joints"],
                                                         names, past=past, faces=faces, cuff=CUFF_M if outermost else 0.0)
        else:  # no sleeves: trousers, their legs brought to the shoes
            points, faces, ended = legs_ended(points, faces, skin, body["joints"], names)
            carried_points, turns = points, {"legs_ended_m": ended}
            depth = drawn_depth(carried_points, faces, np.asarray(drawn.vertices), np.asarray(drawn.faces))
            if centre_legs:
                points, turns["legs"] = legs_centred(points, skin, body["weights"], body["joints"], names)
            if person is None:
                raise SystemExit(f"{name} has no sleeves: its hem is read off the full-person model, give --person")
            targets = hem_target(np.asarray(carried(trimesh.load(person[0]), np.load(person[1])["matrix"]).vertices),
                                 np.asarray(drawn.vertices), skin, body["joints"], names)
            targets, turns["hem_over_shoe_m"] = hems_over_shoes(targets, points, faces, body, names)
            points, turns["hems"] = legs_lengthened(points, skin, body["weights"], body["joints"], names, targets)
            turns["hem_target_m"] = {side: round(value, 4) for side, value in targets.items()}
            turns["shoe_top_m"] = shoe_tops(body, names)
            points, turns["off_shoes"] = off_shoes(points, body)  # a hem laid onto the drawn shoe it ran into
        record[name] = {"sim_points": len(points), "sim_faces": len(faces), "welded": welds if name in weld else 0,
                        "pieces": int(len(np.unique(cloth_mesh.pieces_of(faces, len(points))))),
                        "rims_m": sorted((round(float(np.linalg.norm(points[loop] - np.roll(points[loop], -1, 0),
                                                                     axis=1).sum()), 2)
                                          for loop in cloth_mesh.rims(faces)), reverse=True)[:8],
                        "arm_pose": turns,
                        "drawn_depth_m": [round(float(value), 4) for value in np.percentile(depth, [5, 50, 95])]}
        made.append({"name": name, "points": points, "faces": faces, "carried": carried_points, "depth": depth,
                     "model": (np.asarray(drawn.vertices, float), np.asarray(drawn.faces)),
                     "standoff": standoff_of(fabrics[name], len(points))})
        print(name, json.dumps(record[name]), flush=True)
    neck = body["joints"][names.index("Neck1")][:3, 3]
    for inner, outer in layer_pairs(made, every):  # a hood lying out over the garment worn next over it: its labels
        band = hood_band(inner["points"], body["joints"], names) if hooded(inner["name"]) else \
            np.zeros(len(inner["points"]), bool)
        lying = lying_over(inner["points"], inner["faces"], outer["points"], outer["faces"], skin, skin_faces, band,
                           neck)
        turned = 0
        if lying.any():  # `over` is read before the collar is turned down under the hood (read after, none lay over)
            outer["points"], turned = collar_turned(outer["points"], inner["points"][lying], neck)
        inner.setdefault("over", lying)  # the garment worn next over it is the first it is laid under
        record[f"{inner['name']} under {outer['name']}"] = {"over": int(lying.sum()), "collar_turned": turned}
    for garment in made:  # each wall carried by its own sheet's moves, the collar's turn too
        garment["wall"] = wall_carried(*garment["model"], garment["carried"], garment["points"], garment["faces"])
    for name, trusted in wall_trusted(made, layer_pairs(made, every)).items():
        next(garment for garment in made if garment["name"] == name)["trusted"] = trusted
    for garment, start in zip(made, born_apart(*fit_body(body), made)):  # the sheets as carried cross: the fit
        garment["start"] = start  # starts from them laid apart, its rest the sheets as carried
    if inputs_only:
        np.savez(out / "fit_inputs.npz", **fit_inputs(body, made))
        for garment in made:  # the render model's binding, so a bake can carry the painted model as its wall
            np.savez(out / f"{garment['name']}_carried.npz", points=garment["carried"], fitted=garment["points"],
                     faces=garment["faces"])
        (out / "fit.json").write_text(json.dumps(record, indent=1))
        print(json.dumps(record))
        print("WORN FIT INPUTS DONE")
        return
    fits, fit = sheets_fitted(out, body, made)
    for garment, points in zip(made, fits):
        garment["points"] = points
    record["fit"] = {"start": fit["start"]["crossings"], "end": fit["end"]["crossings"], "refused": fit["refused"],
                     "short_m": fit["end"]["short m"], "seconds": fit["seconds"], "weights": fit["weights"],
                     "rounds": [stage["rounds kept"] for stage in fit["stages"]]}
    for inner, outer in layer_pairs(made, every):
        record[f"{inner['name']} under {outer['name']}"]["crossings"] = int(
            crossing_points(inner["points"], inner["faces"], outer["points"], outer["faces"]).sum())
    for garment in made:
        garment["weights"], garment["tether"] = held(garment["points"], garment["faces"], skin, skin_faces,
                                                     body["weights"], body["joints"], names, garment["name"])
    for inner, outer in zip(made[-2::-1], made[:0:-1]):  # outermost pair first: a hold taken passes inward
        inner["weights"], share = under_hold(inner["points"], inner["faces"], inner["weights"], inner["over"],
                                             outer["points"], outer["faces"], outer["weights"], skin, skin_faces,
                                             reach=hold_reach)
        record[f"{inner['name']} under {outer['name']}"]["held_as_outer"] = int((share > 0.999).sum())
    for garment in made:
        name, points, faces = garment["name"], garment["points"], garment["faces"]
        off, _, _ = signed_off(points, skin, skin_faces)
        record[name]["inside_skin"] = int((off < 0).sum())
        record[name]["tether_m"] = [round(float(garment["tether"].min()), 3), round(float(garment["tether"].max()), 3)]
        np.savez(out / f"{name}_sim.npz", points=points, faces=faces, weights=garment["weights"],
                 tether=garment["tether"], over=garment.get("over", np.zeros(len(points), bool)),
                 thickness=garment["depth"], standoff=garment["standoff"])
        np.savez(out / f"{name}_carried.npz", points=garment["carried"], faces=faces)  # the render model's binding
        drawn = trimesh.load(out / f"{name}_render.glb", force="mesh", process=False)
        drawn.vertices = drawn_out(np.asarray(drawn.vertices), garment["carried"], faces, garment["depth"])
        drawn.export(out / f"{name}_drawn.glb")  # the model as drawn: its inner wall on the sim surface
    record["layers"] = "every" if every else "next"
    (out / "fit.json").write_text(json.dumps(record, indent=1))
    print(json.dumps(record))
    if fit["refused"]:
        raise SystemExit(f"WORN FIT REFUSED: {fit['end']['crossings']} crossings left (from {fit['start']['crossings']}"
                         f"): the sheets were built crossed, {out / 'fit.json'}")
    print("WORN FIT DONE")


if __name__ == "__main__":
    command()
