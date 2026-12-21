"""A garment's detailed TRELLIS.2 model carried on its clean sheet through a run (#223 garment foundation, 2026-12-03):
the clean single-layer sheet (`layered.py`) moves cleanly and keeps no detail; the model keeps the look and tears when
moved by itself. Every earlier tie of the model to a moving mesh (nearest-triangle barycentric, Blender's surface
deform, skinning plus a smoothed offset) bound a point to whatever lay nearest: across the two legs, onto the inner
wall. So, as cloth proxies are carried in practice (Houdini's Point Deform, Chaos Cloth's ProxyDeformer with its
selection sets):

1. `labelled`: both meshes split by body region (each leg, pelvis, the torso's front and back, each shoulder, each
   sleeve) by the dominant bone of their nearest skin point at the bind (`REGIONS`; the torso's bones' points by
   which side of their bone's skin's middle they lie).
2. `bound`: each model point bound to its K nearest sheet triangles of its own region or one beside it (`BESIDE`: the
   two legs are never beside each other, nor the two sleeves, and a sleeve is beside only its shoulder, so a sleeve
   hanging by her side is never carried by the torso's side), its nearest one's facing (`FACING_MOST`), within SPAN_M
   past its nearest: the closest point's barycentric place on each and the offset in that triangle's own frame (its
   interpolated normal, its first edge across it), weighted by a smooth fall off over SPAN_M.
3. `drawn`: each frame, the model's points rebuilt from the run's sheet; a point farther than FAR_M off the sheet
   (the model's inside at the waist, which no sheet covers; the way counted only outside the body, `far_of`: a point
   drawn inside the skin is the garment's outside pressed into the flesh), or bound more than PAST_M past the sheet's
   rim (a hem hanging below its sheet), takes the smoothest move of its own mesh between the bound points round it
   (`fill_of`, `filled`), never a far triangle's turn: read off the rim's curling triangles a's jeans' hem drew
   ragged, and laid on the rim (`laid_on_sheet`, as far under it) its patches were pulled up to it, tearing it (#223).
4. `laid_out`: no point is carried under the sheet. The sheet is the cloth's outside and the run keeps it off the
   body, never the model under it: a's jeans lay wholly under their sheet (225303 bound points, 99.96% under it,
   median 6.2 mm, the inner wall to 13 mm), and as the sheet came within a few mm of the legs in the walk 15% of the
   drawn points went inside the skin (the sheet's own 0.2%) and the skin showed through in pale patches. Each point is
   lifted by the smooth field that brings its outer wall's top to RELIEF_M + CLEAR_M off the sheet (`outer_lift`: the
   highest bound point within WALL_REACH_M, averaged over the same ball, so both walls take one lift and keep their
   order), and what still lies under that is eased onto CLEAR_M (`kept_out`: identity over it, an exponential under
   it), so the outer wall's relief stays and nothing is under the sheet.
5. The cloth has its thickness (#223 bind, owner on a's jeans: "way to thin", "not jean material"): laid onto one
   floor, the two walls lay 0.35 mm apart (median) and drew as one sheet cut at the hem. The outer wall (`outer_wall`:
   within WALL_GAP_M under the highest point round it) is laid onto CLEAR_M + CLOTH_M and the inner wall CLOTH_M under
   the lowest of its nearest outer points (`walls_apart`), so the model's own rims close the cloth's edges. Where the
   cloth is folded and sewn it stands its layers thick (owner on round 3: "still way to thin"; drawn one more cloth
   out, the hem read as a single sheet's cut edge): the outer wall within HEM_TURN_M of a trouser leg's lowest edge
   and WAIST_BAND_M under the garment's top edge lies STACK_M off the inner wall, its fold a quarter round
   (`hem_places`, `waist_places`, `hem_turn`), and within SEAM_HALF_M of a seam line SEAM_STACK_M (`seam_places`:
   each leg's inseam and side seam, the pelvis's side seams and rise; `seam_rise`, `stack_lift`, `stacked`). The
   paint keeps only its broad light and dark (`broad_shade`); the cloth is the library denim at the person's fitted
   settings (`denim`, denim_fit.py), laid in metres on the bind.
6. Denim, not clay (round 5, owner on round 4: "closer, and cleaner, but still feels more like clay then denim"): the
   model's own soft bumps a few cm across are taken off the outer wall's offset from its sheet (`band_cut` between
   RELIEF_BAND_M's scales) and off the sheet itself at every frame (`sheet_banded`: laid on the model, the sheet
   carries most of them), and the model's own points are smoothed over MODEL_SMOOTH_M before they are bound (its
   surface folded over itself under a few mm drew dark specks); the run's folds and the stacks' relief stay, the
   denim's normal carries the fine scale;
   the drawn surface's mean curvature reported before and after (`curvature_measure`), and each point carries where a
   worn pair fades (`worn_of`: a fold's top lighter, a crease darker, cloth rubbing the skin lighter), read off the
   drawn rest, for the render to tone in place of TRELLIS.2's paint shade.
   Round 6 (owner's faults on round 5's jeans at full size): the walls are told apart by what covers them
   (`seen_out`; told by height, the front panel near each inner leg was laid a cloth under its neighbours and drew as
   black nicks), a crease is only a fold's narrow valley and a whisker its narrow top (`worn_of` over 5 mm and 2 cm,
   past its 90th centile; broad hollows drew as stains), each seam's ridge is worn lighter and its signed way across
   and height go to the npz for the render's topstitch (`seam`), and the denim's far tile keeps its floats' salt and
   pepper fitted to the photo's fine texture (`far_written`).
   Round 7 (round 6's fit, one gain under 2 mm, raised the tile's own round slubs into a granite as long across as
   up, 1.06 of the photo's 1.47): each thigh's front carries where a pair of jeans' wash fades it (`washed_of`; the
   legs drew one flat shade, the photo's thighs 4.8 L lighter in their middle than their lighter side).
   Jeans9 (owner on a19's waist beside the photo: the speck "coarse and even, like glitter"; the photo's denim a fine
   diagonal twill with slubby vertical streaks): round 7 fitted the far tile's spectrum to the photo's frequency by
   frequency, and gained up to 8 times what a 0.4 mm blur had left at the photo's own pixel it drew a granite 1.5 to
   2 mm across. The far tile is now the tile as a pixel there holds it (`far_tile`, FAR_BOX_M: the twill's diagonal
   and the library denim's slub streaks up each end kept), its fine texture raised to the photo's by one gain
   (`fine_gained`, gone with denim35), so its shapes stay the cloth's own.
   Denim29 (a28's waist beside the photo: the grain too coarse, a salt and pepper, no soft heather; the photo's jeans
   Lanczos-up to the waist's 17.7 px/cm against the render there: its 0.5 mm band 2.79 L drawn 3.37, its 1 mm band 2.67
   drawn 2.13, its 2 mm band 1.29 drawn 1.50): fitted to a photo, the far tile is averaged over the photo's own pixel,
   the scale its fit reads, and the gain raises only the band finer than 1 mm that its fit measures, not the
   library denim's 2 to 6 mm mottle and slub streaks.
   Denim35 (owner on a's jeans: colour, seams, zip and stitching wrong; "a foundational method instead of a stack of
   patches"): the tone, the gain and a scratch rescale each undid the last's side effects (a29's shins against the
   photo: the 2 mm band 1.37 L to 1.18, b's spread 2.26 to 1.29, the twill's lines' coherence 0.09 to 0.21). The
   library recipe's settings are now fitted to the photo's statistics in one solve (denim_fit.py) and the tile is
   drawn from them; the far tile is that tile over the photo's pixel, nothing raised.
7. Tops (#223 bind tops, a's puffer and tee): each cloth draws its own build (`FABRIC`: its thickness, its stacked
   edges, how its relief is kept): a top's stacked edges are its hems, the body's lowest edge and each sleeve's cuff
   read along its arm (`top_places`, `sleeve_up`), and its neckline (`edges_of`; a pair of trousers is told by most
   of its points lying on the legs, `trousers`); jersey is built as denim is, at its own thickness; a thin top's two
   walls are told apart by the way they face (`facing_out`), not by height; a puffer's quilting is its own relief, so
   its channels are never band-stopped (only its lumps under QUILT_SMOOTH_M) and its lift is read over a channel's
   width.
   Sheet faces joining regions not beside each other are reported (`regions_bridged`).
8. An open front (#223 bind puffer, a's puffer: TRELLIS.2 made it zipped, her photo's hangs open, the tee showing
   neck to waist): the model is cut down its centre front (the body's middle line, on the body's front), from its
   collar's top to its hem there, as wide at each height as the photo's gap between the two fronts (`photo_gap`, read
   row by row down the garment's mask round its pixels' middle; `opened_front`), and its sheet made by `layered` on the
   cut model, which ends at its front opening; the two fronts are free edges, nothing ties them. Over its collar's base
   (the skin's shoulders' top) the cut keeps the gap read there (`cut_half`: the photo's collar halves flare out, and
   cut as wide as their tops the collar lost its whole front half and lay folded), from the waist down it is widened
   by what the fronts drape in as they hang (OPEN_DRAPE), and the cut's edge points are moved
   across onto its line (`cut_snapped`: cut face by face its edge ran in a saw). Drawn, each open edge (`open_edges`,
   a boundary loop of the model) is turned as a hem is (`edge_away` into `stack_lift`) and finished (`finished`,
   `edge_finish`): a turned edge round its rims and the zip's tape past it, bound to the sheet as the model is, its
   kind and way along in the npz's `trim` for the render (#223 bind puffer edges, round 11's fronts drew torn); a
   front with no zip (`bare`, a coat's faced edge: c's coat hangs open, #223 12-16) the turned edge alone. Her
   left front's tape (+x) also carries the zip's slider and pull tab, a thin plate from the tape's foot hanging past
   the hem (`pull_plate`); the render lays the library's zip marks (`trims`: the teeth along each tape, the slider and
   pull on the plate, its shape cut by the decal's transparency) on them (#223 zip9: her photo's tapes carry teeth and
   a pull, round 19's were plain strips).
9. A glossy garment's colour (`tone`, GLOSSY): read on the photo's diffuse pixels alone (`diffuse`: its highlights are
   the light's colour), and given the render that drew the last tone, carried through what that render did to it
   (`through_render`: a's puffer, toned to its photo at chroma 8.2, drew 5.2 at L 59 under the park sky, its gloss
   laying the sky's grey over the whole shell).
10. A puffer's quilting (#223 bind puffer edges: her photo's body is three tubes, the TRELLIS.2 model's body none, its
   relief off itself under 1 mm, its paint flat): the stitch lines across the body are read off the photo (`quilt`,
   `photo_stitches`: rows dark across both front panels) as heights on the model's front, and the outer wall stands
   QUILT_RISE_M out between them, a quarter round over QUILT_ROUND_M from each line, edge, the collar's base and the
   sleeves (`quilt_rise`); its lumps are smoothed along its channels only (`channels_across`, `surface_laplacian`'s
   `across`). A cloth bound far under its sheet (a's tee's chest, 5 cm inside her body) is bound from its place raised
   toward the sheet (`bound_raised`, `raised_deep`, FABRIC's `deep`).
11. Fit (#223 puffer fit, owner on round 13): a deep point is moved onto its sheet's place (`raised_deep`), never
   raised along the normal past its own depth; a top's neckline is made round and never inside the neck before its
   sheet is made (`neck`, `neck_rounded`); where a puffer's tubes are drawn its own channels and lumps under
   QUILT_OWN_M are taken off (`relief_flattened`). A raised point is drawn every frame no farther out of its sheet
   than its laid height (`drawn_held`: its offsets across its triangles turned outward as the sheet turned, 8 to 14 mm,
   #223 run 21).

11. A pair of jeans' construction (#223 jeans round 8, owner on round 13's jeans: "you kind of missed the exact color
   now, and it misses its edges, seams ... It needs the zipper. It needs like the different stitching at the buckle"):
   the TRELLIS.2 model has its waistband, front belt loops, button, a fly placket and the front pockets' openings in
   its relief and paint, but its relief under 5 cm is band-stopped (module docstring 6) and its paint replaced by the
   denim, and it has no coin pocket, rivets or J-stitch. So the library's jeans marks (fabrics.MARKS: the fly's
   J-stitch and the lap's edge over the zip, the front scoop and coin pocket, the belt loop, the tack button, the
   rivet, a worn pair's whiskers) are laid from the pattern's landmarks (`construction_places`): the garment's top
   edge, its centre front (the body's middle line, `body_middle_x`) and its side seams, each point's way round its
   slice (`front_arcs`); the scoop's start read off her model (SCOOP_FROM_FRONT_M), the front loops and the whiskers
   off her photo (LOOPS_M, WHISKERS_M). The library's wash (fabrics.wash_mark, #223 wash31: her photo's thighs'
   fronts and knees faded, the seams' edges worn, the chroma flat across, where the tone's `wash` share lit the
   cloth lighter and raised its chroma with it) is laid on each panel by the wearer's legs (`wash_places`: a front
   and a back patch, u round from the inseam or the rise to the side seam, v by her own knee, `knees_of`), drawn
   before the construction over it; a render drawing it sets the tone's `wash` to 0. Each point carries its (u, v) share of each mark's
   patch to the npz (`mark/<surface>`) for the render; the loops, the button's dome and the fly's placket stand out
   of the cloth (`construction_lift`), and the waistband's own two seams take the topstitch, its rows under the top
   edge and over its lower seam, the rise's taken off inside the fly (`waistband_stitched`, the npz's `seam`).
   The denim's colour is fitted through what the last render did to the tile it drew (denim_fit's `render_carry`:
   round 13 drew the photo's mid-blue darker and navier under the park light).

12. What the sheet cannot carry (#223 garm70, owner: "cloth still sitting slightly inside the skin", fixed "fully at
   the foundation"): a model point far under its sheet (FAR_M, bound under it: a waistband's inside, a top's armpit
   under the sheet bridging it) was filled from its neighbours' moves off its own place, and a point past the sheet's
   rim was carried off the rim's triangles across the gap; both stayed where TRELLIS.2 drew them, inside her (a's
   drawn tee 549 points under her left arm, her jeans' waistband's inside 84 in her back and 505 under the tucked
   tee, every one of them filled; her puffer's cuffs 381 in her hands, every one past the sheet's cuff). Each is laid
   on its nearest sheet place, FACING_M out of it, under the inner wall (`uncarried_of`, `laid_on_sheet`): a facing
   lies on the cloth's inside. A point far over its sheet is still filled. At every frame each drawn point is kept no
   lower over its bound triangles than it is bound (`kept_over_sheet`: where the sheet bends in, its triangles' frames
   turn toward each other and the weighted place sinks under it) and out of the skin where the skin is drawn
   (`kept_out_of_skin`: at a cuff or hem the sheet's rim curls in and its triangles turn across her). The drawn rest
   and frame 0 report how many front rays first meet a face turned over from the model as made (`front_folded`: a
   crack line on the chest).
13. The man's and c's garments (#223 bind man and c): a garment's own region rules (`RULES`, `ruled`, named on the
   command line, the same rules on the model and its sheet). A top's skirt (`skirt`: what of a hoodie, jacket, coat
   or roll-neck hangs off the hips onto the legs) is one region across both legs, beside only the pelvis, never a
   leg's or a sleeve's (read as the two legs, c's coat's sheet had 218 faces joining them, its front cut down the
   middle; none as one), and its hem is read at the skirt's lowest edge. A scarf's two ends hanging down her front (`scarf`: in front, under the shoulder joints) are each its
   own side's, beside only the ring round the neck and the shoulder above it, never each other nor an arm (c's
   scarf's sheet joins its two ends at their bottoms, 30 faces, reported). A hood (`hood`: the trunk's points in the
   hood's band behind the neck, `worn.hood_band`) is one region over the back of the neck; on the man's hoodie it
   changes no measure (its points were the back's already) and its band reaches the shoulders' seams (70 sheet
   faces join it to a sleeve, reported). New cloths (`FABRIC`): fleece (the hoodie's), flannel (the overshirt's),
   cotton and wool twill (trousers), melton (the coat's), a chunky knit (the scarf's) and a rib knit (the
   roll-neck's).

Both walls of the model are carried (each lies a few mm off the single sheet, on its own side), so nothing is cut.

    python -m tools.characters.generated.sheet_bound draw <run.npz> <name> <glb> <body npz> <out> [<cloth> [<matrix
        npz | -> [<quilt json>]]] [under=<name>:<cloth> ...] [--rules <rule>,...] [bare] [shoes=<worn shoes folder>]:
        the model (carried into the
        body's frame by the matrix npz's `matrix` when given) built
        as <cloth> (`FABRIC`, denim when none; its regions read with its own `RULES`, module docstring 13; a puffer's tubes between the quilt json's lines, module docstring 10;
        kept off the sheet of each garment worn under it, in its cloth, by its drawn build and stack, `kept_off_under`;
        an open edge finished, module docstring 8, `bare` with no zip, and the npz's `trim`: kind, way along, share
        across); the body's
        skin read in the pose the sheets were made on (`layered.pictured_pose`); writes <out>/<name>_bound.npz
        (frames: the drawn model's welded points at every run frame, rest (laid out on the sheet at rest), faces,
        corner_uv, hem: each point's way round its leg and height over its hem, m; worn: raised and rubbed,
        `worn_of`, and washed, `washed_of`;
        seam: each point's signed way across to its seam line and its height at rest (the waistband's: its way
        round), m, 1 across off the seams; a pair of trousers' mark/<surface>: each point's u and v shares in that
        library mark's patch, -1 off it, module docstring 11),
        <out>/<name>_paint.png
        (the model's own paint), <out>/<name>_shade.png (its broad light and dark, half the factor) and
        <out>/<name>_bound.json (points per region, points bound across regions, the drawn mesh's stretch over the walk
        against its rest and the sheet's beside it, the drawn thickness, the sheet faces joining the two legs, the
        points laid on the sheet, the faces the hang turned over and the front rays on turned faces, `front_folded`).
    python -m tools.characters.generated.sheet_bound denim <fitted json> <out>: fabrics.py's denim tile, jeans hem
        mark, topstitch and construction marks (MARK_MM) under <out>, <out>/denim_toned (the library denim drawn at the
        person's settings fitted by denim_fit.py, data/people/fabrics/<person>.json) and its colour_far.png (that tile
        over the photo's pixel, `far_written`).
    python -m tools.characters.generated.sheet_bound tone <photo> <garment mask> <out> <library fabric> <name>
        [<render> <render's garment mask> <the tone folder it drew>]: the fabric's tile (`TONED`) under <out>/<library
        fabric> and <out>/<name>, its colour toned onto the photo's garment in CIELAB (module docstring 9).
    python -m tools.characters.generated.sheet_bound open <glb> <matrix npz> <body npz> <photo's garment mask> <photo's
        person cut-out> <out glb> [drape=<from share>,<to share>,<m>] [bare=<fabric>]: the model cut open down its
        front as the photo's garment hangs (module docstring 8), its own frame, paint and UV kept, and <out>.json (the
        gap read, the faces cut, the photo's scale); the photo's pixels a metre are her height in it (the cut-out's
        rows, a crop of the photo at its own pixels) over the body's standing height (`photo_scale`). `drape=` the
        garment's own drape allowance (OPEN_DRAPE without it); `bare=` a front with no zip, finished in that fabric's
        turned edge alone (`open_finish`).
    python -m tools.characters.generated.sheet_bound trims <out>: the library's zip marks (ZIP_MARKS: one half's teeth
        along a tape, the slider and pull tab) drawn by fabrics.py under <out>/<mark> for the render (module docstring
        8).
    python -m tools.characters.generated.sheet_bound quilt <glb> <matrix npz> <body npz> <photo> <photo's garment
        mask> <out json>: the photo's stitch lines across the body as heights on the whole model's front (module
        docstring 10).
    python -m tools.characters.generated.sheet_bound neck <glb> <body npz> <out glb>: the top's neckline made round
        and seated on the neck (module docstring 11), its frame, paint and UV kept, and <out>.json (its jumps and
        reach inside the neck before and after).
    python -m tools.characters.generated.sheet_bound seat <glb> <matrix npz> <body npz> <out glb> [gathered]: an
        outer garment's model lifted straight up the least way that leaves none of its shoulders' tops (over skin
        facing up, SEAT_UP) inside the wearer's skin (`seat_lift`), eased out down its sleeves (`seat_moved`), so a
        model placed on another body rests on this one's shoulders, each sleeve's end drawn in to CUFF_PAST_M past the
        wrist (`cuffs_drawn_in`) and, given `gathered`, its cuff gathered round the wrist (`cuffs_gathered`); written
        in its own frame (the same matrix places it), and <out>.json (the lift, the sleeves' ends before, the cuffs'
        edges before). The open cut and the quilt lines then take <out glb> as the model.
"""
import json
import os
import pathlib
import sys

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse import csgraph
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

from tools.characters.generated import body as generated_body
from tools.characters.generated import cloth_mesh, cloth_tether, drawn_inside, layered, worn
from tools.characters.person import record

# The wearer's garments' own values (her photo's and her models' reads: the jeans' construction and wash, the puffer's
# open front, pull and quilt) are her record's (../person/record.py), not this binder's: these garments are a's, the
# only person dressed this way yet (#223; the garment step of the rewrite passes the wearer in).
WEARER = "a_stairwell_woman"
JEANS = record.garment(record.read(WEARER), "jeans")["construction"]
PUFFER = record.garment(record.read(WEARER), "puffer")["front"]
REGIONS = ("left_leg", "right_leg", "pelvis", "torso_front", "torso_back", "left_shoulder", "right_shoulder",
           "left_sleeve", "right_sleeve", "hood", "skirt", "scarf_left", "scarf_right")  # the last four by `RULES`
BONE_REGION = {"Root": "pelvis", "Hips": "pelvis", "Spine1": "pelvis", "Spine2": "torso", "Chest": "torso",
               "Neck1": "torso", "Neck2": "torso", "Head": "torso", "HeadEnd": "torso", "LeftShoulder": "left_shoulder",
               "RightShoulder": "right_shoulder", "LeftArm": "left_sleeve", "LeftForeArm": "left_sleeve",
               "LeftHand": "left_sleeve", "RightArm": "right_sleeve", "RightForeArm": "right_sleeve",
               "RightHand": "right_sleeve"}  # a leg's bones (Left*/Right* below the hips) are its leg's; "torso" is
# parted into its front and back (`labelled`)
FORWARD = np.array([0.0, 0.0, 1.0])  # the body's front in the bind (her toes and nose lie at +z)
BESIDE = {"left_leg": {"pelvis"}, "right_leg": {"pelvis"},
          "pelvis": {"left_leg", "right_leg", "torso_front", "torso_back", "skirt"},
          "torso_front": {"pelvis", "torso_back", "left_shoulder", "right_shoulder", "hood", "scarf_left",
                          "scarf_right"},
          "torso_back": {"pelvis", "torso_front", "left_shoulder", "right_shoulder", "hood", "scarf_left",
                         "scarf_right"},
          "left_shoulder": {"torso_front", "torso_back", "left_sleeve", "hood", "scarf_left"},
          "right_shoulder": {"torso_front", "torso_back", "right_sleeve", "hood", "scarf_right"},
          "left_sleeve": {"left_shoulder"}, "right_sleeve": {"right_shoulder"},
          "hood": {"torso_front", "torso_back", "left_shoulder", "right_shoulder"}, "skirt": {"pelvis"},
          "scarf_left": {"torso_front", "torso_back", "left_shoulder"},
          "scarf_right": {"torso_front", "torso_back", "right_shoulder"}}  # a sleeve meets the body only at its
# shoulder: a sleeve hanging by the torso's side is never carried by the side's sheet, nor the two sleeves by each other
K = 12  # sheet triangles per model point (a's jeans' knee over the walk, edge stretch p99.9 / most: one 3.9 / 15.4,
# six 3.7 / 9.6, twelve 3.1 / 7.6)
CANDIDATES = 36  # nearest triangle centres read per point before the exact closest points
SPAN_M = 0.02  # a triangle this much farther than the point's nearest one weighs nothing (smooth fall off)
FACING_MOST = 0.5  # a triangle whose normal turns past this cosine from the nearest one's is the far wall of a tube
CHUNK = 20000  # points bound at once
FAR_M = 0.015  # a model point farther than this off its sheet follows its own mesh's neighbours (`fill_of`): a's
# jeans hold 10303 points 3 to 12 cm off the sheet inside the waist and crotch, and bound there their edges stretched
# up to 341 times; filled from 1.5 cm 25, from 2 cm 35, from 3 cm 53
RAISE_SMOOTH_M = 0.03  # a deep point's raise (`raised_deep`) smoothed over the model's surface over this (a's tee,
# frame 0's chest, points over 1 cm off their neighbours' middle: 49 over 1 cm, 38 over 2 cm, 27 over 3 cm, 40 over 5)
RAISE_ROUNDS = 10  # ... bound again and raised again at most this many times (a raise smoothed falls short where the
# depth changes fast: a's tee's bust, 63 mm under its sheet, still lay 10 mm under it after 4 rounds and drew 17 mm out
# over it, p90; after 10, 4.4 mm under and drawn 2.4 mm out, p90; #223 puffer fit)
CLEAR_M = 0.0005  # the least a drawn point lies outward of its sheet
BALL_CHUNK = 512  # `moved_together` reads its needing points' balls this many at a time (b's hoodie: 3.8 GB at 512, 15.8 at 4096)
RIM_SIDEWAYS, RIM_SIDEWAYS_M = 0.25, 0.0001  # a point over a sheet's rim triangle whose nearest place on it lies
# sideways of it more than this share of its height and these metres is past the rim, not over it (`off_rim`)
PAST_M = 0.005  # a model point bound farther than this past its sheet's rim follows its own mesh's neighbours
# (`fill_of`), laid on the sheet only near it inside the skin (`uncarried_of`: a cuff run into the hand): a's jeans' hem
# hangs up to 52 mm past the sheet's bottom rim (p90 24 mm, 6457 points past 5 mm); her tee's points past its rim lie
# within 9.4 mm (6 past 5 mm)
FRONT_RAY_M = 0.001  # the front's rays this far apart (`front_folded`)
FACING_M = CLEAR_M / 2.0  # a part of the model its sheet cannot carry is laid this far out of it (`laid_on_sheet`)
RELIEF_M = 0.001  # the outer wall's top lies this much over its floor; under it the relief eases onto the floor
WALL_REACH_M = 0.015  # the outer wall is read within this of a point (a's jeans: both walls 3 to 13 mm under the sheet)
WALL_NEIGHBOURS = 128  # points read within WALL_REACH_M
CLOTH_M = 0.001  # the cloth's thickness the two walls are drawn apart by (a 12 oz denim's some 0.8 to 1 mm): laid out
# onto one floor a's jeans' walls lay 0.35 mm apart at their median (0.16 to 0.57 mm, its middle half) and drew as one
# sheet with a cut edge at the hem (#223 bind, owner: "way to thin")
WALL_GAP_M = 0.0025  # a point this far or less under the highest bound point round it is the outer wall's (the
# walls lie 3 to 13 mm apart under the sheet)
WALL_SEEN_M = 0.03  # a point with nothing of the model within this out along its sheet's outward way is the outer
# wall's (`seen_out`; #223 bind round 6: told by height, the jeans' front panel near each leg's inner side lay 4 to 8
# mm under the side wall round it, was taken for the inner wall and laid a cloth under its neighbours, and the step
# drew as black nicks along the inner legs)
SEEN_START_M = 0.00005  # ... the ray starting this far out of the point (the walls lie 0.16 to 0.57 mm apart)
WALL_UNDER = 8  # an inner wall point lies CLOTH_M under the lowest of this many nearest outer wall points
HEM_TURN_M = 0.02  # a trouser leg's hem is turned up this far over its lowest edge
STACK_M = 0.0035  # a double-folded edge's drawn thickness, its hem and waistband (owner on a's jeans, round 3: "way to
# thin"; a jeans hem turned twice is three layers of 0.7 to 1 mm denim and its fold, 3 to 4 mm; drawn one more cloth
# out, 2 mm, it read as a single sheet's cut edge)
SEAM_STACK_M = 0.003  # a seam's drawn thickness (the inseam's flat-felled seam is four layers, the side seam's pressed
# allowance three)
SEAM_HALF_M = 0.004  # a seam's raised band this far either side of its line (a flat-felled seam some 8 mm wide)
SEAM_BIN_M = 0.02  # a region's middle read in slices this tall, up its height
WAIST_BAND_M = 0.038  # a waistband this tall under the garment's top edge (1.5 inches)
MARK_MM = {"fly_jeans_gold": (45.0, 190.0), "pocket_front_jeans_gold": (110.0, 90.0),
           "belt_loop_jeans_gold": (18.0, 50.0), "button_jeans_brass": (22.0, 22.0),
           "rivet_copper": (12.0, 12.0), "whiskers_denim_fade": (170.0, 100.0),
           "wash_denim_front": (280.0, 1200.0), "wash_denim_back": (280.0, 1200.0)}  # the library's jeans construction
# marks laid on a pair of trousers' front (fabrics.MARKS, each patch's width along the waist and height, mm, as
# fabrics.py draws it; #223 jeans round 8, owner on round 13: "It needs the zipper. It needs like the different
# stitching at the buckle"; the whiskers, jeans9)
THREAD = tuple(JEANS["thread_linear"])  # the jeans marks' thread, linear: her photo's (the record's `thread_why`)
FLY_SIDE = JEANS["fly_side"]  # the fly's J-stitch's side (+1: her left, +x)
SCOOP_FROM_FRONT_M = JEANS["scoop_from_front_m"]  # the front scoop's opening starts this far round from the centre
# front, the library's scoop scaled to reach from there to the side seam
LOOPS_M = tuple(JEANS["loops_m"])  # a belt loop this far round from the centre front and this far behind each side
# seam; one more at the centre back
WHISKERS_M = tuple(JEANS["whiskers_m"])  # the library's whiskers laid on each front panel from this far round from
# the centre front, their patch's top this far under the top edge
WASH_KNEE_M = 0.55  # the wash marks' knee this far up their patch (fabrics.WASH_KNEE_MM): each patch laid by its
# wearer's knee (`wash_places`; #223 wash31: her photo's jeans faded over the thighs' fronts and knees, the shins flat)
RIVETS_MM = tuple(tuple(rivet) for rivet in JEANS["rivets_mm"])  # the scoop's rivets in its patch (u from 100 mm
# in, v up)
LOOP_M = 0.002  # a belt loop stands this far over the waistband (a folded strip, three layers of 0.7 mm)
BUTTON_M = 0.003  # the tack button's dome over the waistband
FLY_LIFT_M = CLOTH_M  # the fly's placket (its facing under the front) one cloth over the panel inside its J-stitch
FLY_ROLL_M = (STACK_M - 2.0 * CLOTH_M, 0.003)  # ... and its folded edge down the centre front rolled this much more,
# over this far (a quarter round of the fold's two layers, as a hem's): the lap's edge over the other front, its fine
# shadow line the photo's placket edge (#223 jeans round 8b, coordinator: with the rise's stitch off the fly no line
# was left down the centre front, the placket edge gone)
ARC_SLICE_M = 0.01  # a pair of trousers' way round read in slices this tall (`front_arcs`)
ARC_BINS = 72  # ... each slice's outline in this many turns
HEM_ROUND_M = 0.0015  # the turn's fold rounded over this much from the edge (a quarter round)
HEM_EDGE_M = 0.002  # the turned layer's top edge eased out over this
HEM_BINS = 36  # each leg's lowest edge read in this many turns round its axis
HEM_AXIS_M = 0.1  # a leg's axis is the middle of its points this far over its lowest
RELIEF_BAND_M = (0.0, 0.05)  # the model's own relief between these scales is taken off the outer wall's offset from
# its sheet (`band_cut`): TRELLIS.2's soft bumps a few cm across read as kneaded clay (#223 bind round 4, owner: "more
# like clay then denim"); finer is the denim's normal's, coarser the run's folds
SHEET_BAND_M = 0.02  # the sheet's own bumps finer than this are taken off along its normal at every frame
# (`sheet_banded`): the sheet is laid on the model at rest and carries its bumps (a's jeans' drawn rest |H| p50 at 1
# cm 5.77 /m, the sheet's own 5.74; cut off the offset alone, 5.65), and the run adds more (frame 0's sheet 7.41);
# over 2 cm the sheet's frame 0 went to 5.35 at 1 cm and kept its folds (4 cm 3.60 to 3.79), moving p99 3 mm
MODEL_SMOOTH_M = 0.003  # the model's own points smoothed over this before they are bound: TRELLIS.2 folds its surface
# over itself under a few mm (a's jeans: 3759 face pairs past 90 degrees at the knees, drawn as dark specks and lines)
SETTLED_STRAIN_MOST = 1.5  # a sheet point an edge of which the run settled more than this times its made length is
# taken at its settled shape (`made_as_settled`): a's tee's sheet settled into her armpits 127 edges 1.5 to 6.9 times
# their made length (7.9 mm made, 21.7 settled, median), kept so through the walk (the run's frames at most 1.41 times
# its settled rest); bound on the made sheet, her drawn tee's armpits stood 4.1 to 4.7 times their drawn rest at every
# part of the walk, 4.74 at frame 93; bound on it so, 3.68 there (#223 cbulk 12-18)
FOLD_NEAR_M = 0.045  # two points of the made sheet this near in space (`folds_opened`) ...
FOLD_WAY_M = 0.08  # ... but farther than this apart along it lie on two layers of a fold ...
FOLD_OPEN_M = 0.03  # ... and the run opened it when its settled rest holds them this much farther apart (b's hoodie's
# hood lip at his throat, 12-19: 292 points within 4.5 cm, his drawn frame 0's p99.9 8.13 to 3.82; read beside a
# one-layer binding that moved it by 0.01 and was left out, 35 within 2 cm gave 8.02, 118 within 3 cm 4.33, 432 within
# 6 cm 3.85)
FOLD_SOURCES = 512  # `folds_opened` reads its ways along the sheet from this many points at a time
EDGE_LEAST_M = 0.0005  # an edge counts at least this long in the surface Laplacian (the welded model's slivers)
WORN_SCALE_M = (0.005, 0.02)  # a fold's top or crease read as the curvature smoothed over the first less the second,
# kept only past its WORN_SHARE centile (#223 bind round 6, owner on round 5's knees: dark patches that read as stains;
# over 3 and 12 cm, every concave place darkened: 12% of a's outer wall, pieces 44 mm wide at the area's median and
# 89 at its 90th centile, the largest 136 cm2; a crease is a fold's narrow valley, a whisker its top: here 3%, 9 and
# 10 mm wide, the largest 6 cm2; over 0.8 and 3 cm past the 80th centile, 12 and 20 mm, 21 cm2)
WORN_SHARE = 0.9
SEAM_WORN_M = 0.003  # a seam's ridge worn lighter over this either side of its line (the photo's outseam: a pale line
# some 5 mm wide down the stitch line)
RUB_M = (0.004, 0.025)  # cloth this near the skin is rubbed fully, this far not at all (a thigh's front, a knee)
WASH_TURN = JEANS["wash_turn"]  # a pair of jeans' wash fade down each leg's front: its share falls as a Gaussian
# over this many radians of the way the cloth faces off her front
WASH_HEIGHT_M = tuple(JEANS["wash_height_m"])  # ... none under the first height over the garment's lowest point,
# all over the second (smoothstep)
CURVE_SCALE_M = (0.01, 0.04)  # the drawn surface's mean curvature reported smoothed over each of these
SHADE_SIGMA_PX = 4.0  # the paint's light and dark kept blurred over this many texels (of its 2048)
SHADE_RANGE = (0.4, 1.8)  # ... and at most this far from its median
QUILT_SMOOTH_M = 0.015  # a puffer's outer wall's offset smoothed over this along its channels only (its lumps; its
# channels kept: smoothed over it every way, a 10 cm quilt's channels lost a third of their depth, 2.6 to 1.8 mm)
QUILT_ACROSS = 0.1  # ... across its channels at this share of the smoothing along them (`surface_laplacian`'s `across`)
QUILT_RISE_M = PUFFER["quilt_rise_m"]  # a puffer's tube stands this far out over its stitch lines (the
# TRELLIS.2 model's body has none: its relief off itself smoothed over 4 cm under 1 mm up its front, its paint flat)
QUILT_ROUND_M = 0.04  # ... rising as a quarter round over this from each line and from the garment's edges
QUILT_LINE_SHARE = 0.6  # a photo row is a stitch line where this share of a front panel's columns is darkest there
QUILT_PANEL_PX = (10, 90)  # a front panel read this many pixels to this many beyond its front's edge
QUILT_ROWS_PX = 6  # the two panels' lines agree within this many rows
QUILT_SPACING_PX = 20  # ... and lines lie at least this many rows apart
QUILT_HIGH_PX = 12  # a row's darkness read against its column blurred over this many rows
NECK_LOOP_SHARE = 0.5  # an open edge with more than this share of its points on the neck's cut is a neckline
# (`neck_loops`)
OPEN_EDGE_M = 0.1  # a model's boundary loop longer than this is an open edge (its front cut open; a whole model has
# none)
EDGE_BIN_M = 0.003  # an open edge's centre line read in slices this tall
EDGE_SMOOTH = 3  # ... smoothed over this many slices
EDGE_ROUND = 10  # an open edge's finish and zip tape drawn round this many points of their section
TAPE_M = (0.01, 0.0025)  # a zip tape's width and thickness (each half of an open zip: its tape and teeth, a few mm
# proud of the front, her photo's), past the front's turned edge
ZIP_MARKS = ("zip_moulded_grey", "zip_pull_grey")  # the library's zip marks (fabrics.MARKS) an open front's tape and its
# pull take (`trims`)
PULL_ON_M = PUFFER["pull_on_m"]  # a zip's slider lies on its tape's last this much, its pull tab hanging under it
# past the hem
PULL_THICK_M = 0.002  # the slider and pull's plate's thickness, laid on the tape's face
PULL_GRID = (3, 11)  # ... its points across and down
QUILT_SHEET_M = 0.01  # ... and its sheet's own bumps finer than this taken off at every frame
FAR_BOX_M = 0.0006  # the denim's far tile, its twill seen from where a pixel is wider than it: its linear colour
# averaged over squares this wide (the render's footprint past which only the far tile is drawn, render_bound's
# FOOTPRINT_M), so it holds what a camera's pixel holds there: the twill's diagonal and each end's slub streaks up the
# cloth, finer than a pixel no longer (#223 jeans9: blurred over 0.4 mm the twill was 90% gone, and the photo's fine
# texture fitted back into that blur frequency by frequency, gained up to 8 times at the photo's own pixel, drew a
# coarse even speck 1.5 to 2 mm across, owner on a19's waist: "like glitter"); fitted to a photo, the squares are the
# photo's own pixel instead (`far_written`, #223 denim29: over 0.6 mm the gain fitted at the photo's 0.86 mm pixel
# raised what lay between the two, and a28's waist at 17.7 px/cm drew its 0.5 mm band 1.20 times the photo's there and
# its 1 mm band 0.80 times: a salt and pepper speck over a missing heather)
FINE_ERODE_M = 0.006  # the photo's garment read this far in from its mask's edge (denim_fit.picture_read)
TONED = ("jersey_heather_grey", "nylon_taffeta_grey", "denim_indigo_twill", "flannel_cotton_twill",
         "twill_cotton_grey", "melton_wool_grey", "knit_chunky_grey")  # library fabrics `tone` lays on a photo
GAP_JUMP = 1.5  # a photo row whose gap between the fronts is past this times the median so far is under the hem
FRONT_LEAST = 0.2  # a part of the photo's garment mask under this share of its largest is no front (`fronts_of`)
FRONT_REACH_M = 0.05  # the body's middle front to back read off the skin within this of its middle line; the model's
# centre front's top and hem read within it too
GLOSSY = ("nylon_taffeta_grey",)  # fabrics `tone` reads on the photo's diffuse pixels alone (`diffuse`)
DIFFUSE_TOP = 85  # a glossy garment's pixels over this lightness centile are its highlights
HIGHLIGHT_GREY = 0.5  # ... and its bright ones (over the median lightness) greyer than this share of its median chroma
OPEN_DRAPE = tuple(PUFFER["open_drape"])  # the open front's cut widened by this much (m) from the first share of
# the front's height down, fully by the second, to the hem: the fronts drape in toward each other as they hang
HEADLESS = 0.05  # skin with this much of its weight on the head is the head's (`headless`; a's jaw's underside, up to
# half its weight on Neck2, set her neck's middle at 1.50 m 2.6 cm forward at 0.5)
FRONT_PAST = 0.05  # the open front's cut reaches this share of the front's height past its top and hem (the collar's
# and the hem's turned edges)
QUILT_OWN_M = 0.06  # a puffer's own relief finer than this taken off its body where the photo's tubes are drawn
# (`relief_flattened`): TRELLIS.2's own channels (a's: 8 to 15 cm apart, none at the photo's lines) drew beside the
# photo's three tubes as extra creases and lopsided bulges (#223 puffer fit, owner: "the seams are a bit weird")
SEAT_STEP_M = 0.002  # an outer garment's model lifted onto its wearer's shoulders in steps of this (`seat_lift`)
SEAT_PAST_M = 0.08  # ... read on its shoulders past this across from the body's middle line (a's neck 11 cm across)
SEAT_UP = 0.7  # ... and only over skin facing up at least this much (its normal's upward share: slopes under 45
# degrees), the shoulders' tops a yoke rests on: read on the arm's side as well, 25 points of a's puffer 1 to 2 cm inside
# her deltoid's side (its normal 0.1 to 0.4 up) set a 4.6 cm lift where her shoulders' tops asked 1.2 (median) to 3.0,
# so her yoke stood padded up and dropped back through the walk, dragging her sleeves down her arms (#223 sil26); read
# from 0.5 up, a few points 4.8 mm inside the steep outer slope of each shoulder (0.53 to 0.59 up: lifted straight up, a
# point there asks nearly twice its depth) set a 10 mm lift where her tops asked 4, her puffer stood 16 and 18 mm over
# her shoulders' tops and slid off them on the walk (#223 seat). A point on a slope is left to the sheets, which
# clear the skin along its normal; b's jacket's tops ask its 10 mm either way
SEAT_SLEEVE_FADE_M = 0.10  # ... the lift eased out down each sleeve over this from its armhole (`seat_moved`)
SEAT_MOST_M = 0.10  # ... never more than this (past it the model is refused: it is not this body's garment)
CUFF_PAST_M = 0.01  # an outer garment's sleeve ends this far past the wrist joint (`cuffs_drawn_in`; her photo's cuffs
# end at the wrist)
CUFF_EASE_M = 0.08  # ... its last this much before that end pressed evenly to take up the rest
CUFF_GATHER_M = 0.06  # a gathered cuff (`cuffs_gathered`) is drawn in toward the forearm over this much up from the
# wrist, fading to nothing above it (her photo's puffer cuffs gather round her wrists, their sleeves puffed over them)
CUFF_ROOM_M = 0.012  # ... its outer edge (radius's 90th percentile) at most this much beyond the wrist's skin: the
# puffer's wall round the wrist
NECK_BINS = 36  # a neckline read in this many turns round the neck (`neckline_of`)
NECK_WAVES = 2  # ... and kept to this many waves round it (`low_passed`: a crew neck's oval, lower in front than behind)
NECK_FADE_M = 0.05  # the neckline's move eased out over this way off it (`neck_rounded`)
NECK_SHIFT_FADE_M = 0.15  # ... its mean move eased out over this (a's neckline sits 3 cm behind her neck's middle)
NECK_SEAT_M = 0.003  # the neckline's top laid this far off the neck's skin (the band's two walls lie inside it)
NECK_LINE_OVER_M = 0.004  # a top's point more than this over its neckline's line (`neck_line`), near the neck,
# is cut off (`neck_line_cut`) ...
NECK_LINE_REACH_M = 0.03  # ... near: within this of the neck's skin (`on_neck`)
NECK_ON_M = 0.02  # a point within this of the skin, its nearest skin point the neck's, lies on the neck (`on_neck`)
NECK_ROUNDS = 3  # ... read and moved again this many times (moved once, a's tee's rim's highest point per turn was a
# point the fade had moved only part way: 6.7 mm between turns where the rounded rim holds none)
RAISED_LEAST_M = 1e-4  # a point `raised_deep` moved more than this is held to its sheet's side (`drawn_held`)
SKIN_READ_M = 0.01  # a drawn point this near a skin point is read for lying in the skin (`kept_out_of_skin`)
SKIN_ROUNDS = 8  # ... read again at most this many times (`kept_out_of_skin`: a neighbour carried out can meet the skin past it;
# c's trousers' hem points, filled past the sheet's rim 19 to 55 mm off it, lay 2 to 14 mm in her shins and feet after 3
# reads at 36 walk frames and cleared in 4 to 6, #223)
SKIN_ROOM_M = 0.0001  # ... and moved this far past its closest place (`kept_out_of_skin`): laid on the skin, ray
# parity reads a point either side, so one read in asked no move and the rounds ran out with it (122 of c's trousers'
# points at walk frame 196), and one on a long triangle (her right shin's by her boot top, edges 42 to 84 mm) flipped in
# when its frame was saved in float32 (3e-8 m off), where the inside gate's closest read (`body.Surface`, the 8 nearest
# triangles' middles) missed that triangle and read it 2.8 to 6.1 mm deep: 1 point at walk frames 95, 196 and 230
# (#223 cinside, 12-20)
UNDER_READ_M = 0.01  # a drawn point this near the sheet of a garment under it is read for lying in it (`kept_off_under`)
DRAWN_ROOM_M = CLEAR_M  # a drawn point counted inside a garment drawn under it is moved this far past it (`kept_out_of_drawn`)
SHOE_ROOM_M = 0.002  # a drawn point inside a worn shoe is moved this far out over its surface (`kept_out_of_shoes`: the
# inside gate's CONTACT_M, so a point laid on the shoe never counts in it)
SHOE_PUSH_MOST_M = 0.005  # a point inside a worn shoe that this move along the shoe's normal sets out of it, or one
# a leg's lift carried into it, ...
SHOE_PUSH_LIFT_M = 0.02  # ... whose whole lift up its shin line, read again, comes to more than this is pushed out
# along that normal, its neighbours carried, never lifted more (`kept_out_of_shoes`): a's jeans' hem lay 0.2 to 0.8 mm
# under her shoes (the pitched foot's toe box, the standing foot's instep) at walk frame 216 (#223 n19, 12-19); lifted,
# each read carried the hem's neighbours further in along the shoe, the lifts read again took the leg's ring 188 mm up
# her shin into her calf, and the skin's keep-out tore the leg (5,350 edges past twice their drawn rest, its p99.9 8.78;
# its sheet's 1.72); a lift as short as this keeps the leg's cloth moving as one ring
SHOE_ROUNDS = 32  # ... read again at most this many times (a neighbour carried out along its own line can meet the shoe;
# the ring lifts a leg's points past the shoe's surface into it where the shin leans over the shoe: b's trousers' hem
# points 7 to 20 mm outside his shoes went 5 to 14 mm into them at walk frames 54, 72, 114 and 117 and were left there
# after 8 reads, cleared in 10 to 15, #223 cbulk 12-18)
SHIN_BONES = (("LeftLeg", "LeftFoot"), ("RightLeg", "RightFoot"))  # each leg's knee and ankle (`shins_at`)
SHOE_PASSES = 3  # `kept_out_of_shoes` reads a whole pass again from its result at most this many times
SHOD_ROUNDS = 3  # `kept_out_of_shoes_and_skin` keeps out of the shoes, then the skin, at most this many times
SHOE_SLOPE = 0.1  # a leg's ring lift out of its shoe changes by at most this a metre up the leg and round it
# (`ring_moves`: a 4 cm lift falls off over 40 cm), more where it would reach the knee (SHOE_KNEE_CLEAR_M) ...
SHOE_SLOPE_MOST = 0.5  # ... but never more: a lift falling off faster than the cloth it rides up over would fold the
# leg's cloth over on itself (each point's height after keeps its order up the leg while the slope stays under one)
SHOE_KNEE_CLEAR_M = 0.08  # ... and is gone this far under the knee (eased off over 60 cm, c's trousers' 5.6 to 7.4 cm
# moves out of her boots reached her bent knee and tore it, edges 0.12 to 0.56 m up; #223 cbulk 12-18)
SHOE_LIFT_STEP_M = 0.002  # a point's way out of its shoe read up its shin line this far a step (`shoe_lifts`) ...
SHOE_LIFT_MOST_M = 0.3  # ... up to this (a shoe's top, a boot's shaft's included, under it)
SHOE_RING_ROW_M = 0.005  # the ring grid's rows this high (`ring_moves`) ...
SHOE_RING_COLUMNS = 72  # ... and this many round the leg
SHOE_RING_NEIGHBOURS = 8  # ... each cell's move read against this many nearest cells (`layered.envelope`)
SHOE_RING_LEAST_M = 0.03  # the ring's radius for its turn's way round is at least this (a shin's cloth, never its line)
DRAWN_ROUNDS = 64  # ... read again at most this many times (each read moves a point just past the first wall met, and a
# garment under is two walls or more: c's coat's underlap, filled past its sheet's front rim 3 to 4 cm under it, lay 12 to
# 29 mm in her trousers' leg in stride, 6 points left after 3 reads at walk frame 231, cleared in 4 to 5 at 14 frames, #223;
# b's jacket's lapels over his hoodie's open hood front, its folds several walls deep, kept 25 points in at walk frame 20
# and some at 74 frames after 8 reads, cleared in 2 to 8 more; reads stop once none is left, 2026-12-12; at 32 his
# jacket's right sleeve, carried out of his hoodie's sleeve standing 5 to 9 cm off his forearm, its neighbours drawn into
# the read's reach one read after another, kept 117 points 4 to 30 mm in at walk frame 230 and 4 to 8 at frames 40, 211,
# 226 and 277: cleared in 35 to 45 reads, #223 12-14)
FABRIC = {  # each cloth's drawn build (module docstring 7)
    "denim": {"cloth": CLOTH_M, "stack": STACK_M, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "seen",
              "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": HEM_TURN_M, "neck_band": None,
              "deep": None, "channels": False},
    # a 160 g/m2 single jersey 0.5 to 0.7 mm; its hems turned once and coverstitched (two layers and the stitch) some
    # 2 cm, its crew neck a 1.3 to 1.5 cm rib folded double; TRELLIS.2's few-cm bumps read as clay as the jeans' did.
    # Its walls are told apart by which way they face (`facing_out`): a's tee's walls lie 1.2 mm apart (median, to
    # the nearest point facing the other way) and 1 to 6 mm under the top within WALL_REACH_M (p10, p90), so by
    # height half its walls read as the other's and the cloth drew 0.21 mm thick (median, of 0.6). It is bound from its
    # place raised to `deep` under its sheet (`raised_deep`, #223 bind puffer edges): her tee's chest lay 5 cm inside
    # her body, 52 mm under its sheet (median of the points that drew spikes), and bound from there its K triangles'
    # frames turned across that depth: 1098 points of its drawn rest stood over 1 cm off their neighbours' middle, to
    # 70 mm, drawn as white spikes and a torn hole once the open puffer showed it (raised to 4 mm: 75, frame 0's chest
    # 361 to 27; to 8 mm: 171 and 60). Denim and nylon are not (their walls' heights are their build)
    "jersey": {"cloth": 0.0006, "stack": 0.002, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "facing",
               "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.02, "neck_band": 0.015,
               "deep": 0.004, "channels": False},
    # a puffer: its shell and lining pressed together at a sewn edge some 3 mm (a's model's walls 2.95 mm apart, median,
    # to the nearest point facing the other way), its bound hem, cuffs and collar edge 7 mm over 1.5 and 1 cm; its
    # quilting is its own relief, channels 5 to 12 mm deep every 8 to 15 cm (its relief off itself smoothed over 2 and
    # 4 cm, p5 to p95, -5.2 to 5.3 and -11.7 to 12.0 mm; its sheet's -1.9 to 4.2 and -2.2 to 12.0), so its channels are
    # never band-stopped, its lift reads its top over a channel's width and eases what lies under it over a channel's depth
    # (`outer_lift` over 4 cm, `kept_out` over 6 mm: over 1.5 cm and 1 mm the channels were laid flat on the sheet), and
    # its walls are told apart by the way they face (by height within 2.5 mm of the top over 4 cm, a channel's floor
    # read as the lining and the walls drew 1.8 mm apart of 4; its points lie 0.7 to 9 mm under that top, p10 to p90)
    # Its own small lumps are taken off though (#223 bind puffer, round 9 judged at full size: the gloss drew TRELLIS.2's
    # lumps a cm or two across as wobbly broken highlights where the photo's run in long streaks down each channel):
    # the outer wall's offset smoothed over QUILT_SMOOTH_M and the sheet over QUILT_SHEET_M (a's puffer's drawn rest
    # |H| p50 at 1 cm 7.83 to 5.54 /m, at 4 cm 2.83 to 2.99: the channels kept; over 2 and 2.5 cm 4.86 and 4.44, the
    # channels' own depth halved on a 10 cm quilt)
    "nylon": {"cloth": 0.003, "stack": 0.007, "relief": 0.006, "wall_reach": 0.04, "walls": "facing",
              "band": (0.0, QUILT_SMOOTH_M), "sheet_band": QUILT_SHEET_M, "hem_turn": 0.015, "neck_band": 0.01,
              "deep": None, "channels": True},
    # The man's and c's (#223 bind man and c). Their models' walls lie 2.2 to 3.5 mm apart (median, to the nearest
    # point facing the other way; trousers 2.2, the hoodie 2.7, the jacket 3.1, the coat 3.5, the scarf 3.0, the
    # roll-neck 0.7). Told apart by facing, the lined jacket and coat drew thin (median 1.02 of 1 mm, its p10 0.47;
    # 0.69 of 2.5: their linings face out too), by height 1.01 (p10 0.98) and 2.53 (p10 2.38); the hoodie and the
    # scarf by facing 1.47 of 1.5 and 6.7 of 6. The roll-neck's walls lie too close for either (facing 0.36 of 1,
    # height 0.19): open on #223. None is bound raised (`deep` None: no raised bind measured on them) and none has a
    # puffer's channels (`channels` False: the chunky knit's cables are its own relief through `band` None, never read
    # across, and its build is kept under what is worn over it, as the scarf lies under c's coat).
    # A 300 g/m2 cotton fleece some 1.5 mm, its hem and cuffs a 1x1 rib folded double some 6 cm tall; its hood is sewn
    # on, so no neckband (a band read under the hood's top would be laid on its crown).
    "fleece": {"cloth": 0.0015, "stack": 0.003, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "facing",
               "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.06, "neck_band": None,
               "deep": None, "channels": False},
    # an overshirt's brushed cotton flannel some 1 mm (the library's FLANNEL), its shirt hem and cuffs turned twice
    # (three layers, 1.5 cm); the collar's stand is no band read off a top edge on an open front
    "flannel": {"cloth": 0.001, "stack": 0.003, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "height",
                "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.015, "neck_band": None,
                "deep": None, "channels": False},
    # a cargo trousers' 8 oz cotton twill some 0.7 mm, its hem turned twice 2 cm; its pockets' flaps and edges are its
    # own sharp relief (under 8 mm), so only the soft few-cm bumps are band-stopped (denim's band starts at 0)
    "cotton_twill": {"cloth": 0.0007, "stack": 0.0025, "relief": RELIEF_M, "wall_reach": WALL_REACH_M,
                     "walls": "height", "band": (0.008, 0.05), "sheet_band": SHEET_BAND_M, "hem_turn": 0.02,
                     "neck_band": None, "deep": None, "channels": False},
    # a wool trousers' suiting twill some 0.5 mm, its hem turned once 4 cm and blind stitched (two layers); its walls
    # told by facing (by height, patches of c's outer wall were read as inner and both laid at one height: 2.9% of her
    # trousers' front showed back faces in 575 specks at rest, by facing 0.01%, the drawn thickness kept, #223 12-14)
    "wool_twill": {"cloth": 0.0005, "stack": 0.0012, "relief": RELIEF_M, "wall_reach": WALL_REACH_M,
                   "walls": "facing", "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.04,
                   "neck_band": None, "deep": None, "channels": False},
    # a coat's wool melton some 2.5 mm with its lining (a fulled felt: smooth, so its few-cm bumps are clay as the
    # jeans' were), its hem turned 4.5 cm over the lining (two layers and the lining), its cuffs the same
    "melton": {"cloth": 0.0025, "stack": 0.0055, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "height",
               "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.045, "neck_band": None,
               "deep": None, "channels": False},
    # a chunky hand knit some 6 mm, its cables its own relief (5 to 8 mm proud), so nothing of it is band-stopped and
    # its lift reads over a cable's width (as the puffer's channels); its ribbed ends are not folded (no stack)
    "chunky_knit": {"cloth": 0.006, "stack": 0.006, "relief": 0.005, "wall_reach": 0.03, "walls": "facing",
                    "band": None, "sheet_band": None, "hem_turn": 0.0, "neck_band": None,
                    "deep": None, "channels": False},
    # a fine 1x1 rib knit some 1 mm, its welts not folded; its roll collar is folded double some 6 cm tall
    "rib": {"cloth": 0.001, "stack": 0.002, "relief": RELIEF_M, "wall_reach": WALL_REACH_M, "walls": "facing",
            "band": RELIEF_BAND_M, "sheet_band": SHEET_BAND_M, "hem_turn": 0.0, "neck_band": 0.06,
            "deep": None, "channels": False},
}
def open_finish(stack, zipped=True, tape=TAPE_M):
    """An open front's finish drawn past its cut's line, each side (m): its turned edge up to its fabric's `stack`
    and, `zipped`, the zip's `tape` past it (`edge_finish`)."""
    return stack + (tape[0] if zipped else 0.0)


OPEN_FINISH_M = open_finish(FABRIC["nylon"]["stack"])  # an open front's cut widened by this each side: its finish is
# drawn past the cut's line into the gap (`edge_finish`: the turned edge up to its fabric's stack, the zip's tape past
# it), and the photo's gap is read between its tapes; cut as wide as the gap, a's drawn rest's fronts stood 1.5 to 1.7
# cm each side past their cut (her chest opening 11.4 cm cut, 8.2 drawn at 1.35 m; the photo's 11.5; #223 sil26)
OPEN_FINISH_EASE_M = 0.05  # ... eased out over this under the collar's base: the collar keeps its cut (cut as wide as
# the photo's flared collar tops it lost its front half and lay folded, #223 bind puffer edges)
RULES = ("hood", "skirt", "scarf")  # a garment's own region rules (module docstring 13)


def region_of_bone(name):
    """The body region a bone's skin belongs to (REGIONS)."""
    if name in BONE_REGION:
        return BONE_REGION[name]
    for side in ("Left", "Right"):
        if name.startswith(side):
            return f"{side.lower()}_leg"
    raise ValueError(f"no region for bone {name}")


def labelled(points, skin, weights, names):
    """Each point's region (index into REGIONS): its nearest skin point's dominant bone's; a torso bone's points parted
    into its front and back by which side of that bone's skin's middle they lie along FORWARD."""
    bones = [region_of_bone(str(name)) for name in names]
    nearest = cKDTree(skin).query(points)[1]
    dominant = np.argmax(weights, axis=1)
    bone = dominant[nearest]
    regions = np.array([REGIONS.index(bones[index]) if bones[index] != "torso" else -1 for index in bone])
    for index in np.unique(bone[regions < 0]):
        mine = (regions < 0) & (bone == index)
        middle = skin[dominant == index].mean(axis=0)
        regions[mine] = np.where((points[mine] - middle) @ FORWARD >= 0.0, REGIONS.index("torso_front"),
                                 REGIONS.index("torso_back"))
    return regions


def ruled(points, regions, rules, posed, names):
    """The regions with a garment's `rules` laid over them (module docstring 13; `posed` the joints the regions were
    read in): "hood" the torso's and shoulders' points in the hood's band (`worn.hood_band`; a sleeve's stay its
    own), "skirt" a leg's points, "scarf" the points of the torso's front and the pelvis under the shoulder joints each
    its side's of the neck (and a sleeve's its shoulder's; the ring behind the neck stays one piece)."""
    regions = regions.copy()
    index = REGIONS.index
    if "hood" in rules:
        trunk = np.isin(regions, [index(name) for name in ("torso_front", "torso_back", "left_shoulder",
                                                            "right_shoulder")])
        regions[worn.hood_band(points, posed, names) & trunk] = index("hood")
    if "skirt" in rules:
        regions[np.isin(regions, [index("left_leg"), index("right_leg")])] = index("skirt")
    if "scarf" in rules:
        for side in ("left", "right"):
            regions[regions == index(f"{side}_sleeve")] = index(f"{side}_shoulder")
        shoulder = min(posed[names.index(bone)][1, 3] for bone in ("LeftArm", "RightArm"))
        neck = posed[names.index("Neck1")][0, 3]
        hanging = np.isin(regions, [index("pelvis"), index("torso_front")]) & (points[:, 1] < shoulder)
        regions[hanging] = np.where(points[hanging, 0] >= neck, index("scarf_left"), index("scarf_right"))
    return regions


def triangle_regions(faces, point_regions):
    """Each triangle's region: the one most of its corners have (its first corner's when all differ)."""
    corners = point_regions[faces]
    agree = (corners[:, 1] == corners[:, 2]) & (corners[:, 0] != corners[:, 1])
    return np.where(agree, corners[:, 1], corners[:, 0])


def frames_at(points, faces, normals, triangles, bary):
    """The place and frame on each given triangle at its barycentric `bary`: (origin, across, along, normal), each
    (..., 3): the normal the corners' normals interpolated, the first axis the triangle's first edge across it."""
    corners = points[faces[triangles]]
    origin = np.einsum("...k,...kd->...d", bary, corners)
    normal = np.einsum("...k,...kd->...d", bary, normals[faces[triangles]])
    normal /= np.maximum(np.linalg.norm(normal, axis=-1, keepdims=True), 1e-12)
    edge = corners[..., 1, :] - corners[..., 0, :]
    across = edge - np.sum(edge * normal, axis=-1, keepdims=True) * normal
    across /= np.maximum(np.linalg.norm(across, axis=-1, keepdims=True), 1e-12)
    along = np.cross(normal, across)
    return origin, across, along, normal


def closest_on(points, corners):
    """The closest point on each triangle (corners ... x 3 x 3) to each point (... x 3) as barycentric weights."""
    flat_corners = corners.reshape(-1, 3, 3)
    flat_points = np.broadcast_to(points, corners.shape[:-1][:-1] + (3,)).reshape(-1, 3)
    closest = trimesh.triangles.closest_point(flat_corners, flat_points)
    bary = trimesh.triangles.points_to_barycentric(flat_corners, closest)
    bary = np.clip(bary, 0.0, 1.0)
    bary /= np.maximum(bary.sum(axis=1, keepdims=True), 1e-12)
    return bary.reshape(corners.shape[:-1])


def falloff(distance, nearest, span=SPAN_M):
    """A smooth weight from 1 at the nearest distance to 0 at `span` past it."""
    share = np.clip((distance - nearest[..., None]) / span, 0.0, 1.0)
    return (1.0 - share ** 2) ** 2


def bound_group(points, sheet, faces, normals, allowed, k, span):
    """`bound` for points that may take only the `allowed` triangles: (triangles, bary, offsets, weights)."""
    centres = sheet[faces[allowed]].mean(axis=1)
    count = min(CANDIDATES, len(allowed))
    near = cKDTree(centres).query(points, k=count)[1].reshape(len(points), count)
    candidates = allowed[near]
    bary = closest_on(points[:, None, :], sheet[faces[candidates]])
    origin, across, along, normal = frames_at(sheet, faces, normals, candidates, bary)
    offset = points[:, None, :] - origin
    distance = np.linalg.norm(offset, axis=-1)
    nearest = np.argmin(distance, axis=1)
    rows = np.arange(len(points))
    facing = np.sum(normal * normal[rows, nearest][:, None, :], axis=-1) >= FACING_MOST
    weight = np.where(facing, falloff(distance, distance[rows, nearest], span), 0.0)
    weight[rows, nearest] = 1.0
    order = np.argsort(-weight, axis=1, kind="stable")
    best = order[:, :k]
    past = np.take_along_axis(weight, order[:, k:k + 1], axis=1) if weight.shape[1] > k else 0.0
    weight = np.maximum(np.take_along_axis(weight, best, axis=1) - past, 0.0)
    weight[:, 0] = np.maximum(weight[:, 0], 1e-6)
    pick = (rows[:, None], best)
    local = np.stack([np.sum(offset * axis, axis=-1) for axis in (across, along, normal)], axis=-1)
    return candidates[pick], bary[pick], local[pick], weight / weight.sum(axis=1, keepdims=True)


def bound(points, point_regions, sheet, faces, sheet_regions, k=K, span=SPAN_M):
    """Each point bound to its `k` nearest sheet triangles of its own region or one BESIDE it (module docstring 2):
    {"triangles", "bary", "offsets", "weights"} (points x k ...), the sheet at its rest."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    face_regions = triangle_regions(faces, sheet_regions)
    found = {"triangles": np.zeros((len(points), k), np.int64), "bary": np.zeros((len(points), k, 3)),
             "offsets": np.zeros((len(points), k, 3)), "weights": np.zeros((len(points), k))}
    for region in np.unique(point_regions):
        names = {REGIONS[region]} | BESIDE[REGIONS[region]]
        allowed = np.flatnonzero(np.isin(face_regions, [REGIONS.index(name) for name in names]))
        if not len(allowed):
            raise ValueError(f"the sheet has no triangle for the model's {REGIONS[region]} points")
        mine = np.flatnonzero(point_regions == region)
        for start in range(0, len(mine), CHUNK):
            chunk = mine[start:start + CHUNK]
            for key, value in zip(("triangles", "bary", "offsets", "weights"),
                                  bound_group(points[chunk], sheet, faces, normals, allowed, k, span)):
                found[key][chunk] = value
    return found


def made_as_settled(made, rest, faces, most=SETTLED_STRAIN_MOST):
    """The `made` sheet the model is bound on (`layered.made_rest`), taken at the run's settled `rest` shape wherever
    the run strained it: each point an edge of which the settled rest holds more than `most` times its made length
    takes the rest's own shape there, carried onto `made` by the turn and move of the made points round it (`fill_of`,
    `filled`); the rest of the sheet is `made` as it was. Bound on the made sheet, the model's points there spread with
    its triangles as the run first stretched them and stayed spread all walk (SETTLED_STRAIN_MOST). So too where the
    rest opened a fold of the made sheet (`folds_opened`), unstretched."""
    if made.shape != rest.shape:
        return made
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    ratios = (np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
              / np.maximum(np.linalg.norm(made[edges[:, 0]] - made[edges[:, 1]], axis=1), 1e-9))
    strained = np.zeros(len(made), bool)
    strained[edges[ratios > most].ravel()] = True
    strained |= folds_opened(made, rest, faces)
    if not strained.any() or strained.all():
        return made
    return filled(made, rest, fill_of(faces, len(made), strained))


def folds_opened(made, rest, faces, near=FOLD_NEAR_M, way=FOLD_WAY_M, opened=FOLD_OPEN_M):
    """Which points of the `made` sheet lie on a fold its settled `rest` opened: a pair within `near` of each other,
    farther than `way` apart along the made sheet, held more than `opened` farther apart in the rest. The run swings
    such a fold's layer away unstretched, and a model point between them, bound on the made sheet to both, is torn
    between them in every frame: b's hoodie's hood lip lay folded at his throat 5 mm over the band under it, 9 to 17 cm
    away along the sheet; worn in, it hung up to 20 cm lower (its edges at most 1.23 times their made length), and its
    drawn throat stood 8.1 times its drawn rest at frame 0; bound on the opened rest there, 3.82 at frames 0 and 115,
    and his jacket kept off it 3.93 at frame 0 and 3.72 at 198, its worst (5.05) (#223 12-19)."""
    pairs = cKDTree(made).query_pairs(near, output_type="ndarray")
    pairs = pairs[np.linalg.norm(rest[pairs[:, 0]] - rest[pairs[:, 1]], axis=1)
                  - np.linalg.norm(made[pairs[:, 0]] - made[pairs[:, 1]], axis=1) > opened]
    found = np.zeros(len(made), bool)
    if not len(pairs):
        return found
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    lengths = np.linalg.norm(made[edges[:, 0]] - made[edges[:, 1]], axis=1)
    graph = sparse.csr_matrix((np.r_[lengths, lengths], (np.r_[edges[:, 0], edges[:, 1]],
                                                         np.r_[edges[:, 1], edges[:, 0]])), shape=(len(made),) * 2)
    sources = np.unique(pairs[:, 0])
    for start in range(0, len(sources), FOLD_SOURCES):
        chunk = sources[start:start + FOLD_SOURCES]
        ways = csgraph.dijkstra(graph, indices=chunk, limit=way)
        mine = pairs[np.isin(pairs[:, 0], chunk)]
        apart = ~np.isfinite(ways[np.searchsorted(chunk, mine[:, 0]), mine[:, 1]])
        found[mine[apart].ravel()] = True
    return found


def drawn(binding, sheet, faces):
    """The bound points rebuilt on the sheet as it now lies."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    origin, across, along, normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])
    offsets = binding["offsets"]
    placed = origin + offsets[..., :1] * across + offsets[..., 1:2] * along + offsets[..., 2:] * normal
    return np.einsum("pk,pkd->pd", binding["weights"], placed)


def drawn_build(cloth):
    """How far a `cloth`'s (`FABRIC`) drawn outer wall's top stands over its sheet (m): `laid_out` lifts it to its
    relief over the floor, CLEAR_M plus the cloth (`layered.under_model`: the sheet's rest laid this far under its
    model, so the drawn garment is its model's own size)."""
    return FABRIC[cloth]["relief"] + CLEAR_M + FABRIC[cloth]["cloth"]


def heights_of(binding):
    """Each point's bound offset along its sheet's normal (outward positive), weighted over its triangles."""
    return np.einsum("pk,pk->p", binding["weights"], binding["offsets"][..., 2])


def wall_ball(points, near, reach=WALL_REACH_M):
    """Each point's `near` points within `reach` (at most WALL_NEIGHBOURS; past WALL_REACH_M every n-th, n the reach
    over WALL_REACH_M squared, so they still span it):
    (the near points' indices, each point's members as indices into them, len(near points) where none, and which
    members are real)."""
    held = np.flatnonzero(near)[::max(int(np.ceil((reach / WALL_REACH_M) ** 2)), 1)]
    count = min(WALL_NEIGHBOURS, len(held))
    distance, index = cKDTree(points[held]).query(points, k=count, distance_upper_bound=reach)
    inside = np.isfinite(distance).reshape(len(points), count)
    return held, np.where(inside, index.reshape(len(points), count), len(held)), inside


def wall_top(heights, ball):
    """Each point's highest near height in its ball (-inf where it holds none)."""
    held, index, _ = ball
    return np.r_[heights[held], -np.inf][index].max(axis=1)


def raised_deep(points, faces, binding, far, sheet, sheet_faces, deep, sigma=RAISE_SMOOTH_M):
    """The model's `points` with every point not `far` lying more than `deep` under its sheet (its bound height,
    `heights_of`) moved onto its sheet's place `deep` under it (each of its triangles' closest place less `deep`
    along that triangle's normal, weighted as its binding), the move smoothed over the model's surface over `sigma`
    (`smoothed`): a point inside the body far under its sheet, bound from there, takes triangles whose frames turn
    across its whole depth and draws off its neighbours. Raised along its sheet's normal instead, a point beside its
    triangles (her tee's bust 6 cm inside her, the sheet curving round the breast) kept its 2 to 3 cm off them
    across, lay 21 mm inside the sheet with its bound height only 8 mm under, and laid out onto that height it drew
    22 mm outside the sheet, through the puffer (#223 puffer fit): (points, raise per point, m)."""
    depth = np.where(far, 0.0, np.maximum(-heights_of(binding) - deep, 0.0))
    if not depth.any():
        return points, depth
    offsets = np.zeros_like(binding["offsets"])
    offsets[..., 2] = -deep
    place = drawn({**binding, "offsets": offsets}, sheet, sheet_faces)
    move = smoothed(np.where((depth > 0.0)[:, None], place - points, 0.0), surface_laplacian(points, faces), sigma)
    outward = outward_of(binding, sheet, sheet_faces)
    move -= np.maximum(np.sum(move * outward, axis=1) - depth, 0.0)[:, None] * outward  # never raised past `deep`
    return points + move, np.linalg.norm(move, axis=1)


def drawn_held(binding, sheet, faces, held):
    """The bound points rebuilt on the sheet as it now lies (`drawn`), each `held` point (one `raised_deep` moved)
    never farther out of its sheet than its own laid height (`heights_of`, at least CLEAR_M: the cloth's build) along
    the outward normal of its nearest sheet point as the sheet now lies. Bound beside its triangles, a raised point
    keeps cm of offset across them, and as the sheet turns and slides in the walk those cm stand out of it: a's raised
    tee points under her left front's edge stood 8 to 14 mm out of the tee's sheet, a white lump through the puffer's
    edge (#223 run 21, film frame 36)."""
    placed = drawn(binding, sheet, faces)
    if not held.any():
        return placed
    normals = cloth_tether.vertex_normals(sheet, faces)
    nearest = cKDTree(sheet).query(placed[held])[1]
    out = np.sum((placed[held] - sheet[nearest]) * normals[nearest], axis=1)
    over = np.maximum(out - np.maximum(heights_of(binding)[held], CLEAR_M), 0.0)
    placed[held] -= over[:, None] * normals[nearest]
    return placed


def bound_heights(placed, binding, sheet, faces):
    """Each drawn point's height over its bound triangles as the `sheet` now lies (along each one's normal at its bound
    place, weighted as bound) and that way out, the normals weighted: (heights, ways)."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    origin, _, _, normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])
    heights = np.einsum("pk,pk->p", binding["weights"], np.sum((placed[:, None, :] - origin) * normal, axis=-1))
    ways = np.einsum("pk,pkd->pd", binding["weights"], normal)
    return heights, ways / np.maximum(np.linalg.norm(ways, axis=1, keepdims=True), 1e-12)


def moved_together(placed, need, ways, slope=layered.HANG_SLOPE):
    """`placed` moved by at least each point's `need` (m) along its own `ways`, its neighbours carried with it by the
    least move that changes by `slope` a metre between neighbours (`layered.envelope` over the points within reach of a
    needing one): one point moved alone passed through its cloth's other wall 0.6 mm off (garm71's tee's chest, its
    skin's contact moved alone: 314 faces turned over at frame 0). Every point moves along one blended way, its needing
    neighbours' ways weighed by what each asks of it (`carried_ways`), never its own way alone: carried along each
    point's own way (the under sheet's normals at its closest place, a shoe point's), neighbours a few mm apart
    took ways tens of degrees apart and moves of cm, and the bind tore the drawn cloth (#223 cbulk, 12-18, edges over
    twice their drawn rest: c's coat at walk frame 180 1,642 to 4,645 by `kept_off_unders`, b's jacket at frame 3
    6,723 to 29,389 by `kept_off_drawn`, a's jeans at frame 105 180 to 16,630 by the shoes' keep-out). A needing point
    whose blended way leaves its need short is moved the rest along its own way."""
    needing = need > 0.0
    if not needing.any():
        return placed
    blend, within = carried_ways(placed, need, ways, slope)
    near = np.flatnonzero(within)
    spread = layered.envelope(placed[near], need[near], slope) if len(near) > 1 else need[near]
    length = np.linalg.norm(blend[near], axis=1, keepdims=True)
    way = np.where(length > 1e-12, blend[near] / np.maximum(length, 1e-12), ways[near])
    move = spread[:, None] * way
    short = np.maximum(need[near] - np.einsum("pa,pa->p", move, ways[near]), 0.0)
    moved = placed.copy()
    moved[near] += move + short[:, None] * ways[near]
    return moved


def carried_ways(placed, need, ways, slope):
    """(each point's blended way, unnormalised: the sum of its needing neighbours' `ways` each weighed by its `need`
    less `slope` times their distance; whether a needing point reaches it) over the balls of `need` over `slope` round
    each needing point, read BALL_CHUNK needing points at a time."""
    tree = cKDTree(placed)
    index = np.flatnonzero(need > 0.0)
    reach = need[index] / slope  # each its own: one reach of the most need held every point's ball (a's jeans, 37 GB)
    within = np.zeros(len(placed), bool)
    blend = np.zeros((len(placed), 3))
    for start in range(0, len(index), BALL_CHUNK):  # every ball at once held 31 GB and more (b's hoodie, 151 203 needing)
        chunk = index[start:start + BALL_CHUNK]
        balls = tree.query_ball_point(placed[chunk], reach[start:start + BALL_CHUNK], workers=-1)
        members = np.concatenate([np.asarray(ball, np.int64) for ball in balls])
        owners = np.repeat(chunk, [len(ball) for ball in balls])
        within[members] = True
        weight = np.maximum(need[owners] - slope * np.linalg.norm(placed[members] - placed[owners], axis=1), 0.0)
        for axis in range(3):
            blend[:, axis] += np.bincount(members, weights=weight * ways[owners, axis], minlength=len(placed))
    return blend, within


def kept_over_sheet(placed, binding, sheet, faces, far):
    """`placed` (`drawn` on the `sheet`) with no point lower over its triangles than it is bound (`heights_of`): where
    the sheet bends in, a point's triangles' frames turn toward each other and their weighted place sinks under it
    (garm70's puffer, laid 5 to 9 mm over its sheet, drew 2 to 5 mm under it standing at her hips and forearm, 69
    points within her jeans; 105 at walk frame 49); each is moved out along its triangles' normals to its height. A
    point bound past its sheet's rim (`past_rim`) has no height over it and is left: its rim triangles' normals turn as
    the rim curls, so read along them it sank up to 31 mm, and moved out 21 mm a point, it and its neighbours tore her
    jeans' hem at her right shoe (#223: 914 edges over 3 times their rest at walk frame 0, 47 times at most). A `far`
    point (bool, `fill_of`'s) is left too: it follows its near neighbours (`filled`), and bound cm over the sheet it was
    moved out by up to 18 cm and its neighbours with it (b's hood over his hoodie's back, frame 0: 46,461 edges over 3
    times their rest, #223)."""
    heights, ways = bound_heights(placed, binding, sheet, faces)
    need = np.where(past_rim(binding, faces, 0.0) | far, 0.0, np.maximum(heights_of(binding) - heights, 0.0))
    return moved_together(placed, need, ways)


def whole_need(count, near, need, ways):
    """(need, ways) over all `count` points from those read on the `near` ones, none elsewhere: `moved_together` carries
    the neighbours of a needing point over the whole garment, never only over the points read (moved among them alone,
    a point needing 5 cm over a garment under it left its neighbours just past the read where they were, #223 cbulk)."""
    whole = np.zeros(count)
    whole[near] = need
    every = np.zeros((count, 3))
    every[near] = ways
    return whole, every


def wholly_hidden(triangles, shares, faces, hidden, least=1e-6):
    """Whether each closest place (on `triangles` of the skin's `faces`, at barycentric `shares`) lies on hidden skin
    alone (`hidden` faces: inside the shoes): its triangle hidden and no drawn face holding its corner or edge (the
    corners its shares over `least` name). A place on the edge between a hidden and a drawn face is as near both, and
    which one the closest read names flips with the point's last bits: c's trousers' hem points 2 to 4 mm in her foot
    on that edge were left by the keep-out on the hidden face and counted by the inside gate on the drawn one, its
    float32 frame 3e-8 m off (5 points at walk frames 29, 118, 157 and 190; #223)."""
    held = shares > least
    drawn = faces[~hidden]
    on_drawn_point = np.zeros(faces.max() + 1, bool)
    on_drawn_point[drawn.ravel()] = True
    count = len(on_drawn_point)
    edges = np.sort(drawn[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    drawn_edges = np.unique(edges[:, 0] * count + edges[:, 1])
    corners = faces[triangles]
    alone = hidden[triangles].copy()
    single = held.sum(axis=1) == 1
    alone[single] &= ~on_drawn_point[corners[single][held[single]]]
    double = held.sum(axis=1) == 2
    pairs = np.sort(corners[double][held[double]].reshape(-1, 2), axis=1)
    alone[double] &= ~np.isin(pairs[:, 0] * count + pairs[:, 1], drawn_edges)
    return alone


def kept_out_of_skin(placed, skin, skin_faces, hidden, read=SKIN_READ_M, rounds=SKIN_ROUNDS, room=SKIN_ROOM_M):
    """`placed` with no point in the `skin` where it is drawn (its closest place on none of the `hidden` faces): one
    under it (read within `read` and the skin's longest edge of a skin point: between her thighs a jeans point 2.1 mm
    in her lay 10.9 mm from the nearest, garm72 walk frame 86; inside the closed skin by ray parity: read by the
    normals alone, 393 of the jeans' points beside an edge were moved in)
    moved out `room` past its closest place, its neighbours with it (`moved_together`); never by its height along the
    normals there (a point by her ankle, where the skin turns sharply at the shoe's top, lay 11 mm inside her with its
    height over the blended normal positive, left in: a's jeans at walk frames 62, 63 and 233, #223 garm82); and its
    neighbours carried along the same line out, never the blended normals (garm83: at that turn they pointed into her,
    and two neighbours carried with the jeans' hem at frame 63 went in). A point over its sheet still lies in her where the
    sheet's rim curls in at a cuff or a hem and its triangles turn across her: garm70's puffer cuffs drew 24 points 2
    to 3.6 mm in her right hand at walk frame 49 off a sheet 4.5 mm over it, turned 75 degrees from her skin, and her
    jeans' 7 at frame 78. Read again at most `rounds` times: a neighbour carried out along its own line can meet the
    skin past it (#223 route80: at walk frame 68, 288 of her jeans' hem points turned with their ring into her left
    ankle were moved out, and 11 beside them, 1.6 mm off her skin behind the ankle, carried 6.6 mm out into her heel,
    8 mm in)."""
    longest = np.linalg.norm(skin[skin_faces] - skin[np.roll(skin_faces, 1, axis=1)], axis=2).max()
    whole = trimesh.Trimesh(skin, skin_faces, process=False)
    surface = generated_body.Surface(skin, skin_faces)
    vertex_normals = cloth_tether.vertex_normals(skin, skin_faces)
    for _ in range(rounds):
        near = np.flatnonzero(cKDTree(skin).query(placed, distance_upper_bound=read + longest)[0] < np.inf)
        if not len(near):
            return placed
        places, triangles, shares, _ = surface.closest(placed[near])
        normals = np.einsum("pk,pka->pa", shares, vertex_normals[skin_faces[triangles]])
        normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
        inside = whole.contains(placed[near])
        under = inside & ~wholly_hidden(triangles, shares, skin_faces, hidden)
        if not under.any():
            break
        away = placed[near] - places  # every point moves on the line from its closest place: out of the skin
        distance = np.linalg.norm(away, axis=1)
        out = np.where(inside, -1.0, 1.0)[:, None] * away / np.maximum(distance, 1e-12)[:, None]
        ways = np.where((distance > 1e-9)[:, None], out, normals)
        placed = moved_together(placed, *whole_need(len(placed), near, np.where(under, distance + room, 0.0), ways))
    return placed


def kept_off_under(placed, sheet, faces, room, read=UNDER_READ_M, own=None):
    """`placed` kept `room` out over the `sheet` of a garment worn under it (as it now lies; `room` its drawn build,
    `drawn_build`, and stack: how far its drawn model stands over it): a point within `read` of it, over it (never
    past its rim: over a rim triangle a point whose nearest place lies sideways of it, more than RIM_SIDEWAYS of its
    height and RIM_SIDEWAYS_M, is past it), under that moved out along its normals there, its neighbours with it
    (`moved_together`). Every point over a rim triangle was left (garm80: on the arm-swinging walk the jeans'
    waistband drew through the tucked tee's hem and the puffer's hem through the jeans' waistband, 98 points over 20
    walk frames, all by the under garment's rim). The sim keeps
    the sheets a contact apart, a few mm, not the under one's drawn build: garm71's puffer's sleeve hanging against her
    hip lay 0.6 to 2.4 mm over the jeans' sheet and 32 of its points within the jeans' drawn cloth standing, and its
    hem 1.5 mm under it at walk frame 61 (71). Given its `own` sheet (points, faces) as it now lies, a point whose own
    sheet's closest place lies under the under garment's sheet is left: the under garment lies over it there (b's hood
    out over his jacket's collar), and pushed out the jacket's collar points 1 cm under the hood went through it, its
    edges torn at the back of his neck (8,837 past twice their rest at frame 0, the drawn p99.9 4.30; #223 12-20).
    So is a point with no own sheet near it under the under garment's sheet (`drawn_inside.hidden_under`, as the gate
    reads it): its own sheet was cut away there. `room` one for every point, or each point's own (`rooms_over`). No
    points, none moved (a's jeans' bind on the cluster, a region's chunk with no finish points, #223 12-21)."""
    if not len(placed):
        return placed
    rooms = np.broadcast_to(np.asarray(room, float), (len(placed),))
    near = np.flatnonzero(cKDTree(sheet).query(placed, distance_upper_bound=float(rooms.max()) + read)[0] < np.inf)
    if not len(near):
        return placed
    room = rooms[near]
    places, triangles, shares, _ = generated_body.Surface(sheet, faces).closest(placed[near])
    normals = np.einsum("pk,pka->pa", shares, cloth_tether.vertex_normals(sheet, faces)[faces[triangles]])
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    heights = np.einsum("pa,pa->p", placed[near] - places, normals)
    past = off_rim(placed[near], places, normals, heights, faces, triangles)
    inside = (heights > -read) & (heights < room) & ~past
    if own is not None:
        own_places = generated_body.Surface(*own).closest(placed[near])[0]
        inside &= np.einsum("pa,pa->p", own_places - places, normals) >= 0.0  # its own sheet over the under one's
        inside &= ~drawn_inside.hidden_under(placed[near], normals, own_places, (sheet, faces))  # its sheet cut away
    return moved_together(placed, *whole_need(len(placed), near, np.where(inside, room - heights, 0.0), normals))


def finish_kept(saved, count, skins, skin_faces, hidden, unders, own=None, shoes=None):
    """`saved`'s frames with the open edges' finish points (those past the model's `count`, drawn on the sheet alone by
    `finished`) kept off the garments under (`kept_off_unders`), out of the worn shoes and, last, out of the skin
    (`kept_out_of_shoes_and_skin`, or `kept_out_of_skin` with no shoes, as `drawn_kept`): garm72's puffer's hem finish
    lay 0.5 to 2 mm under the jeans' sheet at walk frames 45 to 82, 22 points, the model's own points all clear; c's
    trousers' hem finish, 2 points in her shoe at walk frame 250, failed her inside gate (#223 12-22). `skins`,
    `unders`' sheets and `shoes` (each frame's posed shoes and shin lines, `kept_out_of_shoes`' arguments after the
    points, or None) one per frame, `own` (its own sheet's frames, its faces) as `kept_off_under` reads it."""
    frames = np.array(saved["frames"])
    for number in range(len(frames)):
        kept = kept_off_unders(frames[number, count:].astype(float), [(np.asarray(sheets[number], float), faces, room)
                                                                       for sheets, faces, room in unders],
                               None if own is None else (np.asarray(own[0][number], float), own[1]))
        shod = None if shoes is None else shoes[number]
        frames[number, count:] = (kept_out_of_skin(kept, skins[number], skin_faces, hidden) if shod is None else
                                  kept_out_of_shoes_and_skin(kept, shod, skins[number], skin_faces, hidden))
    return {**saved, "frames": frames}


def kept_out_of_shoes(placed, shoes, shins, legs=None, room=SHOE_ROOM_M, rounds=SHOE_ROUNDS,
                      push_most=SHOE_PUSH_MOST_M, push_lift=SHOE_PUSH_LIFT_M, passes=SHOE_PASSES):
    """`shoes_pass` read again from its own result while a point is left in the shoes, at most `passes` times: one
    pass left 1 or 2 of a's jeans' points 5 to 10 mm in her shoes at 9 film frames (deeper than `push_most`, their
    lift under `push_lift`), and a pass from that result cleared every one of them, moving them 1.5 to 18 mm (#223
    12-20, read on a pod off her saved frames). A frame with nothing in them (by the pass's own read: any depth, not the
    gate's contact) is read once and kept."""
    legs = legs_of(placed, shins) if legs is None else legs
    for _ in range(passes):
        if not (drawn_inside.shoe_depths(placed, shoes)[0] > 0.0).any():  # the pass's own read, not the gate's
            break
        placed = shoes_pass(placed, shoes, shins, legs, room, rounds, push_most, push_lift)
    return placed


def shoes_pass(placed, shoes, shins, legs=None, room=SHOE_ROOM_M, rounds=SHOE_ROUNDS,
               push_most=SHOE_PUSH_MOST_M, push_lift=SHOE_PUSH_LIFT_M):
    """`placed` with no point inside the worn `shoes` (`drawn_inside.shoes_posed` at this frame: their points,
    outward normals and hulls): each leg's cloth round its shin (`shins`, `shins_at`; a point's leg its `legs`, read at the bind
    by `draw`, else its nearer shin line now: read in the walk, where the legs pass, a's jeans' calf points went to the
    other leg's ring and were lifted apart from their neighbours, edges 3.7 to 40 mm at walk frame 138, 12-18 night) lifted
    up its shin line as one ring (`ring_moves`), a point the inside gate reads under a shoe (`drawn_inside.shoe_depths`)
    by its way out up that line (`shoe_lifts`), the ring gone SHOE_KNEE_CLEAR_M under the knee: the hem rides up over
    the shoe's top and gathers, never widened round it; read again at most `rounds` times, each read adding to what
    each point asks of the frame as given (`asked_again`), never a move on top of the last. The skin under the shoes
    is never drawn, so nothing kept the cloth out of them: c's trousers drew into her boots' shafts at 94 of 100 walk
    frames read, up to 84 points 22.5 mm deep, a's jeans at all 100 (588), b's at 13 of 41 (#223 cbulk, 12-18). Moved
    point by point along the shoe's normals (its rim's turned up and in), the hem round a boot's shaft was pulled 4 to
    9 cm apart and tore: c's trousers at walk frame 294 to an edge p99.9 of 8.1 times its drawn rest. Moved out of the
    shin line as one ring, the hem was widened round the shoe 7 to 15 cm at a 5 to 8 cm radius and tore again: a's
    jeans at frame 105 to 12.8, c's trousers at frame 57 to 8.7, b's at frame 120 to 6.3 (12-18 night). The same read
    off a shoe point 3 to 5 cm away counted 1041 of c's points outside her boots' hulls (`drawn_inside`), and her
    coat, a skirt over both legs' rings, tore along the line between them (234 and 240 of its 240 hem edges across
    it past 4 times their drawn rest at walk frames 244 and 261, its p99.9 to 4.94; its sheet's there 3.1 at most;
    #223 n19, 12-19): a point outside every hull is never read under a shoe (`drawn_inside.hulls_off`). A point
    set out of the shoe by SHOE_PUSH_MOST_M along its normal, or carried into it by the lift, is pushed out along that
    normal once its whole lift read again passes SHOE_PUSH_LIFT_M, its neighbours carried (`moved_together`), each
    read's push kept over the lifts after it; what is left at most SHOE_PUSH_MOST_M in is pushed out last
    (`pushed_out_of_shoes`). Lifted alone, a's jeans' hem 0.2 to 0.8 mm under her shoes at walk frame 216 carried its
    neighbours further in along the shoe at each read, the ring rose 188 mm into her calf and the skin's keep-out
    tore the leg (#223 n19, 12-19)."""
    given = placed
    legs = legs_of(given, shins) if legs is None else legs
    asked, pushed = np.zeros(len(given)), np.zeros((len(given), 3))
    outside = drawn_inside.shoe_depths(given, shoes)[0] <= 0.0  # in the shoe only where a lift carried it
    for _ in range(rounds):
        depths, normals = drawn_inside.shoe_depths(placed, shoes)
        inside = depths > 0.0
        if not inside.any():
            break
        moved, pushing = given.copy(), np.zeros(len(given), bool)
        for leg, (ankle, up, length) in enumerate(shins):
            own = np.flatnonzero(legs == leg)
            heights, _, turns = shin_frame(given[own], ankle, up)
            ups = np.tile(up, (len(own), 1))
            need = np.zeros(len(own))
            need[inside[own]] = shoe_lifts(placed[own[inside[own]]], up, shoes, room)
            lift = np.einsum("pa,pa->p", placed[own] - given[own], ups) + need  # its whole lift up the shin
            pushing[own] = inside[own] & ((depths[own] + room <= push_most) | outside[own]) & (lift > push_lift)
            need[pushing[own]] = 0.0
            mine = asked_again(placed[own] - given[own], asked[own], ups, need, ups)[0]
            asked[own] = mine
            lying = mine > 0.0
            if not lying.any():
                continue
            radii = np.linalg.norm(given[own] - ankle - np.outer(heights, up), axis=1)
            top = length - SHOE_KNEE_CLEAR_M  # the ring gone under the knee: its slope steepened to fit under it
            slope = float(np.clip(float(mine.max()) / max(top - float(heights[lying].max()), SHOE_RING_ROW_M),
                                  SHOE_SLOPE, SHOE_SLOPE_MOST))
            ring = ring_moves(heights, turns, mine, max(float(np.median(radii[lying])), SHOE_RING_LEAST_M), slope)
            beyond = np.maximum(radii - radii[lying].max(), 0.0)  # out past the ring it eases off at the most slope
            moved[own] += np.maximum(ring - SHOE_SLOPE_MOST * beyond, 0.0)[:, None] * up
        pushed += moved_together(placed, np.where(pushing, depths + room, 0.0), normals) - placed
        placed = moved + pushed
    return pushed_out_of_shoes(placed, shoes, room, push_most, rounds)


def pushed_out_of_shoes(placed, shoes, room=SHOE_ROOM_M, most=SHOE_PUSH_MOST_M, rounds=SHOE_ROUNDS):
    """`placed` with each point still at most `most` inside the `shoes` (`drawn_inside.shoe_depths`) pushed `room` out
    along the shoe's normal, its neighbours carried (`moved_together`), read again at most `rounds` times: what the
    ring's lift asked of it and never gave (its ring read back between its cells' asks)."""
    for _ in range(rounds):
        depths, normals = drawn_inside.shoe_depths(placed, shoes)
        shallow = (depths > 0.0) & (depths <= most)
        if not shallow.any():
            break
        placed = moved_together(placed, np.where(shallow, depths + room, 0.0), normals)
    return placed


def shoe_lifts(points, up, shoes, room, step=SHOE_LIFT_STEP_M, most=SHOE_LIFT_MOST_M):
    """How far each of `points` (inside the `shoes`) is lifted along `up` to lie `room` out of them
    (`drawn_inside.shoe_depths`), read `step` by `step` up to `most`."""
    lifts = np.full(len(points), most)
    left = np.arange(len(points))
    for count in range(int(round(most / step)) + 1):
        depths, normals = drawn_inside.shoe_depths(points[left] + count * step * up, shoes)
        out = (depths + room <= 0.0) | ~normals.any(axis=1)  # out past it, or past its reach
        lifts[left[out]] = count * step
        left = left[~out]
        if not len(left):
            break
    return lifts


def shins_at(world, names):
    """Each leg's shin line at one frame (`world`: the joints' world matrices; `names` the bones'): (its ankle's place,
    the unit way up to its knee, the knee's height over the ankle) per SHIN_BONES pair."""
    places = np.asarray(world, float)[:, :3, 3]
    shins = []
    for knee, ankle in SHIN_BONES:
        low, high = places[names.index(ankle)], places[names.index(knee)]
        length = max(float(np.linalg.norm(high - low)), 1e-9)
        shins.append((low, (high - low) / length, length))
    return shins


def legs_of(points, shins):
    """Each point's leg: the index of the shin line (`shins_at`) it lies nearer."""
    distances = [np.linalg.norm(np.cross(points - ankle, up), axis=1) for ankle, up, _ in shins]
    return np.argmin(np.stack(distances), axis=0)


def shin_frame(points, ankle, up):
    """Each point's height up its shin line (over the `ankle`, along `up`), its unit way straight out of that line
    and its turn round it (radians): (heights, ways, turns)."""
    heights = (points - ankle) @ up
    out = points - ankle - np.outer(heights, up)
    across = np.cross(up, [1.0, 0.0, 0.0] if abs(up[0]) < 0.9 else [0.0, 0.0, 1.0])
    across /= np.linalg.norm(across)
    second = np.cross(up, across)
    length = np.linalg.norm(out, axis=1, keepdims=True)
    ways = np.where(length > 1e-9, out / np.maximum(length, 1e-9), across)
    return heights, ways, np.arctan2(ways @ second, ways @ across)


def ring_moves(heights, turns, need, radius, slope=SHOE_SLOPE, row=SHOE_RING_ROW_M, columns=SHOE_RING_COLUMNS):
    """Each point's move out of its shin line: the least that meets every point's `need` and changes by at most `slope`
    a metre up the leg and round it (`layered.envelope` over a ring grid `row` high and `columns` round a cylinder of
    `radius`, read back bilinearly at each point's height and turn). One move to a ring, never a point's alone: a 4 cm
    move falls off over 40 cm of leg."""
    if not (need > 0.0).any():
        return np.zeros(len(need))
    reach = float(need.max()) / slope
    base = float(heights[need > 0.0].min()) - reach - row
    rows = int(np.ceil((float(heights[need > 0.0].max()) + reach + row - base) / row)) + 1
    spot = (heights - base) / row
    turn = np.mod(turns, 2.0 * np.pi) / (2.0 * np.pi) * columns
    seeds = np.zeros((rows, columns))
    lying = need > 0.0
    np.maximum.at(seeds, (np.clip(np.rint(spot[lying]).astype(int), 0, rows - 1),
                          np.rint(turn[lying]).astype(int) % columns), need[lying])
    angle = np.arange(columns) / columns * 2.0 * np.pi
    grid = np.stack([np.repeat(np.arange(rows) * row, columns), np.tile(radius * np.cos(angle), rows),
                     np.tile(radius * np.sin(angle), rows)], axis=1)
    field = layered.envelope(grid, seeds.ravel(), slope, SHOE_RING_NEIGHBOURS).reshape(rows, columns)
    low = np.floor(spot).astype(int)
    inside = (low >= 0) & (low < rows - 1)
    low = np.clip(low, 0, rows - 2)
    up_share = np.clip(spot - low, 0.0, 1.0)
    left = np.floor(turn).astype(int) % columns
    right = (left + 1) % columns
    side_share = turn - np.floor(turn)
    value = ((1 - up_share) * ((1 - side_share) * field[low, left] + side_share * field[low, right])
             + up_share * ((1 - side_share) * field[low + 1, left] + side_share * field[low + 1, right]))
    return np.where(inside, value, 0.0)


def kept_off_unders(placed, unders, own=None):
    """`placed` kept off each garment worn under it in turn (`kept_off_under`, its `own` sheet given, each point's
    room `rooms_over`), `unders` (sheet, faces, room) each, innermost first."""
    for number, (sheet, faces, _) in enumerate(unders):
        placed = kept_off_under(placed, sheet, faces, rooms_over(placed, unders[number:]), own=own)
    return placed


def rooms_over(placed, unders, read=UNDER_READ_M):
    """Each point's room over the first of `unders` ((sheet, faces, room) each, innermost first, each room its build
    and stack and those of every one after it, `unders_of`), less the build and stack of each one after it that lies
    nowhere between there: no point of its sheet within its own room and `read` of the point. Kept the scarf's 17.5
    mm over her roll-neck everywhere, c's coat's sleeves were pushed 2 cm off the roll-neck's sides at her armpits, 13
    cm from her scarf, their neighbours not: her coat's drawn edges' p99.9 4.4 at walk frame 0 and 5.7 at frame 103,
    2,299 and 2,684 edges past twice their rest (#223 12-20; her roll-neck's hem 9 cm lower and creeping)."""
    rooms = np.full(len(placed), float(unders[0][2]))
    for number in range(1, len(unders)):
        sheet, _, room = unders[number]
        build = room - (unders[number + 1][2] if number + 1 < len(unders) else 0.0)
        rooms[cKDTree(sheet).query(placed, distance_upper_bound=room + read)[0] == np.inf] -= build
    return rooms


def kept_within_build(placed, sheet, faces, top, far):
    """`placed` with no point farther out over its `sheet` (its closest place, along the sheet's normals there) than
    `top` (its cloth's drawn build and stack, as a garment worn over it keeps off it: `unders_of`), each moved in with
    its neighbours (`moved_together`). Where the sheet bends sharply in the walk a point's bound triangles turn apart
    and draw it out of the sheet: a's jeans stood up to 15 mm over their banded sheet at her hip at walk frames 165 to
    172 (their room 6 mm), and her puffer, kept 6 mm off that sheet, drew inside them (#223 garm82). A point past the
    sheet's rim (`off_rim`) has no height over it and is left: her jeans' hem, hanging past the sheet's bottom rim,
    was pulled onto the rim's curled edge (#223: 74 edges over 3 times their rest at her standing frame, 55 left). A
    `far` point (bool) stands off its sheet by what it is (b's hood lying out over his hoodie's back, a lining's inside)
    and is left: pulled in, b's hood tore at frame 0 (34,354 edges over 3 times their rest, #223); it follows its near
    neighbours after (`drawn_kept`)."""
    tree = cKDTree(sheet)
    reach = tree.query(placed)[0]
    near = np.flatnonzero((reach > top) & ~far)  # a point within `top` of a sheet point stands no higher than `top` over it
    if not len(near):
        return placed
    places, triangles, shares, _ = generated_body.Surface(sheet, faces).closest(placed[near])
    normals = np.einsum("pk,pka->pa", shares, cloth_tether.vertex_normals(sheet, faces)[faces[triangles]])
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    heights = np.einsum("pa,pa->p", placed[near] - places, normals)
    past = off_rim(placed[near], places, normals, heights, faces, triangles)
    return moved_together(placed, *whole_need(len(placed), near, np.where(past, 0.0, np.maximum(heights - top, 0.0)),
                                              -normals))


def far_split(far, past, uncarried):
    """(the points filled from their neighbours, the points laid on the sheet) of a model's points: `far` off the sheet,
    `past` its rim more than PAST_M (`past_rim`), and `uncarried` (`uncarried_of`, asked of the far points not past the
    rim): a point far or past the rim is filled unless it is laid; a far point past the rim is never laid (a's jeans'
    hem, pulled up onto the rim, tore), a point near the sheet past its rim inside the skin is (a cuff run into the
    hand, as before)."""
    laid = uncarried & ~(far & past)
    return (far | past) & ~laid, laid


def off_rim(points, places, normals, heights, faces, triangles):
    """Which `points` lie past their sheet's rim, not over it: their closest `places` on the sheet (on `triangles` of
    its `faces`, `normals` and `heights` there) on a rim triangle (`rim_edges`) and sideways of them more than
    RIM_SIDEWAYS of their height and RIM_SIDEWAYS_M."""
    rim = np.zeros(faces.max() + 1, bool)
    rim[rim_edges(faces).ravel()] = True
    sideways = np.linalg.norm(points - places - heights[:, None] * normals, axis=1)
    return rim[faces[triangles]].any(axis=1) & (sideways > RIM_SIDEWAYS * np.abs(heights) + RIM_SIDEWAYS_M)


def drawn_kept(binding, sheet, faces, held, fill, rest, skin, skin_faces, hidden, unders, top=None, shoes=None):
    """One frame drawn: `drawn_held`, kept over its sheet (`kept_over_sheet`), with `top` kept within its build over the
    sheet (`kept_within_build`), its far points then `filled` from the `rest` (they follow where those steps left their
    near neighbours: filled before the build, b's hoodie drew 1052 more edges over 3 times their rest at frame 0), kept
    off the garments `unders` (`kept_off_unders`), out of the worn `shoes` posed at the frame and its shin lines
    (`kept_out_of_shoes`) and,
    last, out of the skin (`kept_out_of_skin`; with the shoes, the two read again while a point is in the shoes,
    `kept_out_of_shoes_and_skin`): kept off the roll-neck's collar after the skin, 28 points of c's scarf
    went back 7 mm into her throat at walk frame 245 (#223)."""
    far = np.zeros(len(rest), bool)
    far[fill["far"]] = True
    binding = facing_now(binding, sheet, faces)
    placed = kept_over_sheet(drawn_held(binding, sheet, faces, held), binding, sheet, faces, far)
    if top is not None:
        placed = kept_within_build(placed, sheet, faces, top, far)
    placed = kept_off_unders(filled(placed, rest, fill), unders, (sheet, faces))
    if shoes is not None:
        return kept_out_of_shoes_and_skin(placed, shoes, skin, skin_faces, hidden)
    return kept_out_of_skin(placed, skin, skin_faces, hidden)


def kept_out_of_shoes_and_skin(placed, shoes, skin, skin_faces, hidden, rounds=SHOD_ROUNDS):
    """`placed` kept out of the worn `shoes` (`kept_out_of_shoes`'s arguments after the points) and then out of the
    skin (`kept_out_of_skin`), again from that result while a point lies in the shoes, at most `rounds` times: moved
    out of the shin's skin by the shaft's collar, b's trousers' points went 2.3 to 3.9 mm into his shoes at 7 film
    frames after the shoes were kept (one or two points each), and a second round cleared every one (#223 12-20, read on a
    pod off his saved frames)."""
    for _ in range(rounds):
        placed = kept_out_of_skin(kept_out_of_shoes(placed, *shoes), skin, skin_faces, hidden)
        if not (drawn_inside.shoe_depths(placed, shoes[0])[0] > 0.0).any():
            break
    return placed


def facing_now(binding, sheet, faces):
    """The `binding` weighed as the `sheet` now lies: each bound triangle by how far its normal at its bound place
    still faces its point's nearest one's (the first), whole to FACING_MOST as `bound_group` binds, eased to nothing
    square to it, the nearest whole. A sheet folded over in the walk otherwise mixed triangles facing either way: b's
    hood folded at his nape at walk frame 162 (the torn points' worst bound triangle at cosine -0.29, 0.88 at frame 0),
    their heights and ways out averaged across the fold and `kept_over_sheet` moved them 11 to 14 cm (#223)."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])[3]
    share = np.clip(np.sum(normal * normal[:, :1], axis=-1) / FACING_MOST, 0.0, 1.0)
    weights = binding["weights"] * share * share * (3.0 - 2.0 * share)
    return {**binding, "weights": weights / np.maximum(weights.sum(axis=1, keepdims=True), 1e-12)}


def bound_raised(points, faces, regions, sheet, sheet_faces, sheet_regions, far_of_binding, deep,
                 rounds=RAISE_ROUNDS):
    """The model's `points` bound to the sheet (`bound`), and with `deep` given raised (`raised_deep`) and bound again,
    at most `rounds` times while any point lies deeper; `far_of_binding(binding, points)` tells the far points:
    (points, binding, far, each point's whole raise, m)."""
    binding = bound(points, regions, sheet, sheet_faces, sheet_regions)
    far = far_of_binding(binding, points)
    whole = np.zeros(len(points))
    for _ in range(rounds if deep is not None else 0):
        points, raise_by = raised_deep(points, faces, binding, far, sheet, sheet_faces, deep)
        if not raise_by.any():
            break
        whole += raise_by
        binding = bound(points, regions, sheet, sheet_faces, sheet_regions)
        far = far_of_binding(binding, points)
    return points, binding, far, whole


def outer_lift(heights, ball, floor=CLEAR_M, relief=RELIEF_M):
    """The lift each point takes along the sheet's normal so its outer wall's top lies `relief` + `floor` off the
    sheet: the highest near point's height in its `ball` (`wall_ball`), averaged over the same ball (none where it
    lies higher already)."""
    held, index, inside = ball
    top = wall_top(heights, ball)
    tops = np.r_[top[held], 0.0][index]
    smooth = np.where(inside, tops, 0.0).sum(axis=1) / np.maximum(inside.sum(axis=1), 1)
    return np.where(inside.any(axis=1), np.maximum(relief + floor - smooth, 0.0), 0.0)


def facing_out(normals, outward, heights):
    """Which points are the outer wall's by the way they face: their model normal along their sheet's `outward`, or
    against it when the model is wound inside out (the points facing out lie lower on the whole)."""
    out = np.sum(normals * outward, axis=1) > 0.0
    if out.all() or not out.any():
        return out
    return out if heights[out].mean() >= heights[~out].mean() else ~out


def seen_out(points, faces, outward, reach=WALL_SEEN_M, start=SEEN_START_M):
    """Which points are the outer wall's by what covers them: nothing of the model (`points`, `faces`) within `reach`
    out along their `outward` way, the ray starting `start` off the point (embree)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    hit, ray, _ = mesh.ray.intersects_location(points + outward * start, outward, multiple_hits=False)
    covered = np.zeros(len(points), bool)
    covered[ray] = np.einsum("pd,pd->p", hit - points[ray], outward[ray]) < reach
    return ~covered


def outer_wall(heights, ball, gap=WALL_GAP_M):
    """Which points are the outer wall's: within `gap` under the highest near point round them (a point with no near
    point round it counts as outer: it is laid as the outer wall is)."""
    return heights >= wall_top(heights, ball) - gap


def kept_out(heights, floor=CLEAR_M, relief=RELIEF_M):
    """Heights eased onto `floor`: unchanged from `relief` + `floor` up, under it `floor` plus `relief` times the
    exponential of how far under it they lie (smooth, in order, never under `floor`)."""
    under = heights - (relief + floor)
    return np.where(under >= 0.0, heights, floor + relief * np.exp(np.minimum(under, 0.0) / relief))


def walls_apart(points, laid, outer, inner, cloth=CLOTH_M):
    """The `inner` points' heights: `cloth` under the lowest laid height of the WALL_UNDER nearest `outer` points, never
    under CLEAR_M (the walls a cloth's thickness apart; under the outer wall's relief its tops stand further out)."""
    held = np.flatnonzero(outer)
    count = min(WALL_UNDER, len(held))
    index = cKDTree(points[held]).query(points[inner], k=count)[1].reshape(-1, count)
    return np.maximum(laid[held][index].min(axis=1) - cloth, CLEAR_M)


def surface_laplacian(points, faces, kept=None, across=None, share=QUILT_ACROSS):
    """The surface's Laplacian on its points (sparse, 1/m2): each point's differences to its neighbours over their
    edges' lengths squared (at least EDGE_LEAST_M), times 4 over its neighbour count (a flat ring's Laplace-Beltrami);
    with `kept`, only edges between kept points; with `across` (a way per point), each edge weighed by how little it
    runs along that way (its square sine to it, at least `share`): smoothing then runs across it, along a quilt's
    channels."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    if kept is not None:
        edges = edges[kept[edges].all(axis=1)]
    way = points[edges[:, 1]] - points[edges[:, 0]]
    weight = 1.0 / np.maximum(np.linalg.norm(way, axis=1), EDGE_LEAST_M) ** 2
    if across is not None:
        axis = across[edges[:, 0]] + across[edges[:, 1]]
        axis /= np.maximum(np.linalg.norm(axis, axis=1, keepdims=True), 1e-12)
        along = np.sum(way * axis, axis=1) ** 2 / np.maximum(np.sum(way * way, axis=1), 1e-24)
        weight *= np.maximum(1.0 - along, share)
    count = len(points)
    rows, columns = np.r_[edges[:, 0], edges[:, 1]], np.r_[edges[:, 1], edges[:, 0]]
    joined = sparse.coo_matrix((np.r_[weight, weight], (rows, columns)), shape=(count, count)).tocsr()
    neighbours = np.bincount(edges.reshape(-1), minlength=count)
    degree = sparse.diags(np.asarray(joined.sum(axis=1)).ravel())
    return sparse.diags(4.0 / np.maximum(neighbours, 1)) @ (joined - degree)


def smoothed(values, laplacian, sigma):
    """`values` (points or points x n) smoothed over about `sigma` (m): one implicit step of the heat flow to time
    sigma^2 / 2."""
    return splu((sparse.identity(laplacian.shape[0]) - 0.5 * sigma * sigma * laplacian).tocsc()).solve(values)


def band_cut(heights, laplacian, band=RELIEF_BAND_M):
    """`heights` with what lies between the `band`'s two scales taken off (smoothed over the first less smoothed
    over the second): what is finer and what is coarser stay."""
    return heights - (smoothed(heights, laplacian, band[0]) - smoothed(heights, laplacian, band[1]))


def relief_flattened(binding, points, faces, kept, sigma, floor):
    """The binding with its `kept` points' height off the sheet (`heights_of`) smoothed over `sigma` along the model's
    surface between kept points (`surface_laplacian`, `smoothed`), never under `floor`: a puffer's own channels and
    lumps under `sigma` taken off where its tubes are drawn (QUILT_OWN_M)."""
    heights = heights_of(binding)
    cut = np.where(kept, smoothed(heights, surface_laplacian(points, faces, kept), sigma) - heights, 0.0)
    offsets = binding["offsets"].copy()
    offsets[..., 2] = np.where(kept[:, None], np.maximum(offsets[..., 2] + cut[:, None], floor), offsets[..., 2])
    return {**binding, "offsets": offsets}


def sheet_banded(frames, rest, faces, sigma=SHEET_BAND_M):
    """Each of the sheet's `frames` with its relief finer than `sigma` taken off along its normal: the frame less
    itself smoothed over `sigma` (`smoothed` on the rest's Laplacian), less what that smoothing shrinks a curved
    surface by (read as a second smoothing's move, so a leg's round stays), taken along the smoothed frame's normals
    (a hem's edge is not drawn in along the cloth)."""
    solve = splu((sparse.identity(len(rest)) - 0.5 * sigma * sigma * surface_laplacian(rest, faces)).tocsc()).solve
    banded = []
    for frame in frames:
        frame = np.asarray(frame, float)
        smooth = solve(frame)
        fine = frame - 2.0 * smooth + solve(smooth)
        normals = cloth_tether.vertex_normals(smooth, faces)
        banded.append(frame - np.sum(fine * normals, axis=1, keepdims=True) * normals)
    return banded


def mean_curvature(points, laplacian, normals, sigma):
    """Each point's mean curvature (1/m, positive where the surface bulges along `normals`) on the surface smoothed
    over `sigma`."""
    return -0.5 * np.sum((laplacian @ smoothed(points, laplacian, sigma)) * normals, axis=1)


def curvature_measure(points, faces, kept):
    """The drawn surface's mean curvature over the `kept` points smoothed over each CURVE_SCALE_M: {"<cm>": its |H|
    p50 and p90, 1/m}."""
    laplacian = surface_laplacian(points, faces, kept)
    normals = cloth_tether.vertex_normals(points, faces)
    return {f"{sigma * 100:g}cm": [round(float(value), 2) for value in np.quantile(
        np.abs(mean_curvature(points, laplacian, normals, sigma)[kept]), [0.5, 0.9])] for sigma in CURVE_SCALE_M}


def worn_of(points, laplacian, outward, skin_height, seams=None, scale=WORN_SCALE_M, rub=RUB_M, kept=WORN_SHARE):
    """Where a worn pair fades: (raised, rubbed) per point. Raised, -1 to 1: a fold's top (a whisker, lighter) over a
    crease (darker), the mean curvature along `outward` smoothed over the first `scale` less over the second, only
    what passes its `kept` centile's size (a narrow line along a fold's valley or top, never a broad hollow), as far
    past it again as that size, the seams' worn ridge added (`seams`: each point's way across to its seam line,
    SEAM_WORN_M). Rubbed, 0 to 1: the cloth's `skin_height` from `rub`'s far end (none) down to its near end (all),
    smoothstep."""
    fold = (mean_curvature(points, laplacian, outward, scale[0]) - mean_curvature(points, laplacian, outward, scale[1]))
    size = max(float(np.quantile(np.abs(fold), kept)), 1e-9)
    raised = np.sign(fold) * np.clip(np.abs(fold) / size - 1.0, 0.0, 1.0)
    if seams is not None:
        ridge = np.exp(-(np.where(np.isfinite(seams), seams, 1.0) / SEAM_WORN_M) ** 2)
        raised = np.clip(raised + ridge, -1.0, 1.0)
    share = np.clip((rub[1] - skin_height) / (rub[1] - rub[0]), 0.0, 1.0)
    return raised, share * share * (3.0 - 2.0 * share)


def washed_of(points, outward, legs, turn=WASH_TURN, height=WASH_HEIGHT_M):
    """Where a pair of trousers' wash fades it, 0 to 1 (none when not `legs`): each thigh's front, the cloth facing
    FORWARD round +y by its `outward` way's turn (a Gaussian over `turn`) and by how level that way is, over the
    garment's lowest point by `height` (smoothstep; round 6 had no fade and the legs drew one flat shade)."""
    if not legs:
        return np.zeros(len(points))
    facing = np.arctan2(outward[:, 0], outward[:, 2])
    level = np.hypot(outward[:, 0], outward[:, 2])
    share = np.clip((points[:, 1] - points[:, 1].min() - height[0]) / (height[1] - height[0]), 0.0, 1.0)
    return np.exp(-0.5 * (facing / turn) ** 2) * level * share * share * (3.0 - 2.0 * share)


def outward_of(binding, sheet, faces):
    """Each bound point's outward way: its triangles' interpolated sheet normals, weighted."""
    normals = cloth_tether.vertex_normals(sheet, faces)
    normal = frames_at(sheet, faces, normals, binding["triangles"], binding["bary"])[3]
    way = np.einsum("pk,pkd->pd", binding["weights"], normal)
    return way / np.maximum(np.linalg.norm(way, axis=1, keepdims=True), 1e-12)


def laid_out(binding, points, far, cloth=CLOTH_M, faces=None, band=RELIEF_BAND_M, relief=RELIEF_M,
             wall_reach=WALL_REACH_M, facing=None, across=None):
    """The binding with every point's offset along each triangle's normal set so no point is carried under the sheet
    and the two walls lie a `cloth` apart (module docstring 4): the outer wall (`facing` when given, `facing_out`; else
    `outer_wall`, within WALL_GAP_M under the top within `wall_reach`) lifted by `outer_lift` (its top read within
    `wall_reach`) and eased by `kept_out` over `relief` onto CLEAR_M + `cloth`, with the model's `faces` its relief
    between the `band`'s scales taken off (`band_cut`, never under that floor; none when `band` is None; with
    `across`, a way per point, only along the channels across it: `surface_laplacian`), the inner
    wall laid `cloth` under it (`walls_apart`), both read off the points not `far`: (binding, which points are the
    outer wall's)."""
    heights = heights_of(binding)
    floor = CLEAR_M + cloth
    ball = wall_ball(points, ~far, wall_reach)
    outer = (outer_wall(heights, ball) if facing is None else facing) | far
    offsets = binding["offsets"].copy()
    offsets[..., 2] = kept_out(offsets[..., 2] + outer_lift(heights, ball, floor, relief)[:, None], floor, relief)
    laid = np.einsum("pk,pk->p", binding["weights"], offsets[..., 2])
    if faces is not None and band is not None:
        wall = outer & ~far
        cut = np.where(wall, band_cut(laid, surface_laplacian(points, faces, wall, across), band) - laid, 0.0)
        offsets[..., 2] = np.maximum(offsets[..., 2] + cut[:, None], floor)
        laid = np.einsum("pk,pk->p", binding["weights"], offsets[..., 2])
    inner = ~outer
    if inner.any() and (outer & ~far).any():
        offsets[inner, :, 2] = walls_apart(points, laid, outer & ~far, inner, cloth)[:, None]
    return {**binding, "offsets": offsets}, outer


def edge_over(place, top=False, up=None):
    """Each point's height along `up` (+y when None) over the lowest edge of `place` (under the highest with `top`) at
    its turn round its axis (read in HEM_BINS turns, each the median of it and its neighbours, interpolated between
    their middles; the axis the middle of the points within HEM_AXIS_M of that edge): (heights, turns, offsets from the
    axis across)."""
    if up is None:
        level, across = place[:, 1], place[:, [0, 2]]
    else:
        up = np.asarray(up, float) / np.linalg.norm(up)
        first = np.cross(up, [0.0, 0.0, 1.0] if abs(up[2]) < 0.9 else [1.0, 0.0, 0.0])
        first /= np.linalg.norm(first)
        level, across = place @ up, np.stack([place @ first, place @ np.cross(up, first)], axis=1)
    level = -level if top else level
    axis = across[level < level.min() + HEM_AXIS_M].mean(axis=0)
    off = across - axis
    turn = np.arctan2(off[:, 1], off[:, 0])
    bins = np.minimum(((turn + np.pi) / (2 * np.pi) * HEM_BINS).astype(int), HEM_BINS - 1)
    lowest = np.full(HEM_BINS, np.inf)
    np.minimum.at(lowest, bins, level)
    lowest = np.where(np.isfinite(lowest), lowest, level.min())
    lowest = np.median(np.stack([np.roll(lowest, step) for step in (-1, 0, 1)]), axis=0)  # one bin's outlier
    middles = (np.arange(HEM_BINS) + 0.5) / HEM_BINS * 2 * np.pi - np.pi
    return level - np.interp(turn, middles, lowest, period=2 * np.pi), turn, off  # no step between turns


def hem_places(points, regions):
    """Each point's height over its trouser leg's lowest edge (`edge_over`) and its way round the leg (m of arc at the
    hem's mean radius): (heights, arcs), inf and 0 off the legs."""
    over, arc = np.full(len(points), np.inf), np.zeros(len(points))
    for leg in ("left_leg", "right_leg"):
        mine = np.flatnonzero(regions == REGIONS.index(leg))
        if not len(mine):
            continue
        over[mine], turn, off = edge_over(points[mine])
        radius = np.median(np.linalg.norm(off[over[mine] < HEM_TURN_M], axis=1)) if (over[mine] < HEM_TURN_M).any() \
            else np.median(np.linalg.norm(off, axis=1))
        arc[mine] = (turn + np.pi) * radius
    return over, arc


def waist_places(points, regions):
    """Each pelvis point's depth under the garment's top edge (`edge_over` from the top), inf elsewhere."""
    under = np.full(len(points), np.inf)
    mine = np.flatnonzero(regions == REGIONS.index("pelvis"))
    if len(mine):
        under[mine] = edge_over(points[mine], top=True)[0]
    return under


def sleeve_up(skin, skin_regions, region):
    """A sleeve's way up its arm, cuff to shoulder: its arm's skin's longest axis (shoulder to hand), turned toward the
    body's middle."""
    arm = skin[skin_regions == region]
    middle = arm.mean(axis=0)
    axis = np.linalg.svd(arm - middle, full_matrices=False)[2][0]
    return axis if np.dot(axis, skin.mean(axis=0) - middle) > 0.0 else -axis


def top_places(points, regions, skin, skin_regions):
    """A top's (anything but a pair of trousers) edges: each point's height over its nearest hem, the body's lowest
    edge for the body's points and its sleeve's cuff along its arm (`sleeve_up`) for a sleeve's, and each body point's
    depth under the neckline (the body's top edge): (heights, depths), inf where a point has none."""
    over, under = np.full(len(points), np.inf), np.full(len(points), np.inf)
    body = np.flatnonzero(np.isin(regions, [REGIONS.index(name) for name in ("pelvis", "torso_front", "torso_back",
                                                                             "left_shoulder", "right_shoulder",
                                                                             "skirt", "scarf_left", "scarf_right")]))
    if len(body):
        over[body] = edge_over(points[body])[0]
        under[body] = edge_over(points[body], top=True)[0]
    for name in ("left_sleeve", "right_sleeve"):
        mine = np.flatnonzero(regions == REGIONS.index(name))
        if len(mine) and (skin_regions == REGIONS.index(name)).any():
            over[mine] = edge_over(points[mine], up=sleeve_up(skin, skin_regions, REGIONS.index(name)))[0]
    return over, under


def trousers(regions):
    """Whether a garment is a pair of trousers: most of its points its legs'."""
    return bool(np.isin(regions, [REGIONS.index("left_leg"), REGIONS.index("right_leg")]).mean() > 0.5)


def slice_offsets(place):
    """Each point's region middle at its height (x, z: halfway across its slice SEAM_BIN_M tall, interpolated up
    the height) and its offset (x, z) from it."""
    slices = np.floor((place[:, 1] - place[:, 1].min()) / SEAM_BIN_M).astype(int)
    held = np.unique(slices)
    centres = np.array([0.5 * (place[slices == level][:, [0, 2]].min(axis=0) + place[slices == level][:, [0, 2]]
                               .max(axis=0)) for level in held])  # halfway across, not the points' median: a's
    # pelvis's median lay 11 to 13 cm forward of its middle, by her front's two walls and folds, so its rise line's
    # way across was a few mm over her whole lower front and drew an orange squiggle (#223 jeans round 8)
    heights = np.array([np.median(place[slices == level, 1]) for level in held])
    centre = np.stack([np.interp(place[:, 1], heights, centres[:, axis]) for axis in (0, 1)], axis=1)
    return centre, place[:, [0, 2]] - centre


def knees_of(skin, weights, names):
    """Each knee's height: halfway between the highest skin point its shin bone leads and the lowest its thigh bone
    does, {+1: the leg at +x, -1: the other}."""
    dominant = np.argmax(weights, axis=1)
    knees = {}
    for thigh, shin in (("LeftLeg", "LeftShin"), ("RightLeg", "RightShin")):
        shin_points = skin[dominant == list(names).index(shin)]
        thigh_points = skin[dominant == list(names).index(thigh)]
        side = 1.0 if np.median(shin_points[:, 0]) > np.median(skin[:, 0]) else -1.0
        knees[side] = 0.5 * (float(shin_points[:, 1].max()) + float(thigh_points[:, 1].min()))
    return knees


def wash_places(points, regions, middle, knees, size=MARK_MM["wash_denim_front"], knee=WASH_KNEE_M * 1000.0):
    """Where the library's wash marks (fabrics.wash_mark) lie on a pair of trousers: each point's (u, v) shares in
    the front patch and in the back one, u its turn from its panel's inner line (a leg's inseam, facing the middle
    between the legs; on the hips the rise, the centre front or back) round to its side seam (`slice_offsets`' middle),
    v its height over its own knee (`knees`, `knees_of`; the patch's knee `knee` up it); a point of the other half
    takes its patch's place mirrored past the inner line or the side seam and over the patch's top (no face across
    the seams or the other half's middle reads the patch inside it); (-1, -1) off the legs and hips:
    {"wash_denim_front": points x 2, "wash_denim_back": points x 2}. `middle`: the body's middle line."""
    front, back = np.full((len(points), 2), -1.0), np.full((len(points), 2), -1.0)
    for name in ("left_leg", "right_leg", "pelvis"):
        mine = np.flatnonzero(regions == REGIONS.index(name))
        if not len(mine):
            continue
        place = points[mine]
        centre, off = slice_offsets(place)
        side = np.where(place[:, 0] > middle, 1.0, -1.0)
        forward = off[:, 1] >= 0.0
        if name == "pelvis":  # a quarter turn from the centre front or back to the side seam
            inner = np.stack([np.zeros(len(place)), np.where(forward, 1.0, -1.0)], axis=1)
            span = np.pi / 2.0
        else:  # half a turn from the inseam, facing the middle, over the front or back to the side seam
            inner = np.stack([np.where(centre[:, 0] < middle, 1.0, -1.0), np.zeros(len(place))], axis=1)
            span = np.pi
        cosine = np.einsum("pd,pd->p", off, inner) / np.maximum(np.linalg.norm(off, axis=1), 1e-9)
        way = np.clip(np.arccos(np.clip(cosine, -1.0, 1.0)) / span, 0.0, 1.0)
        knee_at = np.where(side > 0.0, knees[1.0], knees[-1.0])
        up = ((place[:, 1] - knee_at) * 1000.0 + knee) / size[1]
        mirrored = np.stack([np.where(way < 0.5, -way, 2.0 - way), up + 2.0], axis=1)
        own = np.stack([way, up], axis=1)
        front[mine] = np.where(forward[:, None], own, mirrored)
        back[mine] = np.where(forward[:, None], mirrored, own)
    return {"wash_denim_front": front, "wash_denim_back": back}


def seam_places(points, regions, signed=False):
    """Each point's way across to its nearest seam line (m of arc round its region's middle, halfway across each
    slice SEAM_BIN_M tall, up its height): a trouser leg's inseam facing the middle between the two legs and its side seam facing
    away, the pelvis's side seams (+x, -x) and its rise down its front and back (+z, -z); inf off the legs and
    pelvis. `signed`: which side of its line a point lies, as its turn round the middle from the line."""
    across = np.full(len(points), np.inf)
    legs = [np.flatnonzero(regions == REGIONS.index(leg)) for leg in ("left_leg", "right_leg")]
    middle = np.mean([np.median(points[leg, 0]) for leg in legs if len(leg)]) if any(len(leg) for leg in legs) else 0.0
    for name in ("left_leg", "right_leg", "pelvis"):
        mine = np.flatnonzero(regions == REGIONS.index(name))
        if not len(mine):
            continue
        place = points[mine]
        centre, off = slice_offsets(place)
        turn, radius = np.arctan2(off[:, 1], off[:, 0]), np.linalg.norm(off, axis=1)
        if name == "pelvis":
            lines = np.radians([0.0, 90.0, 180.0, -90.0])
        else:
            inward = np.where(centre[:, 0] < middle, 0.0, np.pi)
            lines = np.stack([inward, inward + np.pi], axis=1)
        apart = np.angle(np.exp(1j * (turn[:, None] - (lines if lines.ndim == 2 else lines[None, :]))))
        nearest = np.take_along_axis(apart, np.argmin(np.abs(apart), axis=1)[:, None], axis=1)[:, 0]
        across[mine] = (nearest if signed else np.abs(nearest)) * radius
    return across


def front_arcs(points, middle, step=ARC_SLICE_M, bins=ARC_BINS):
    """Each point's way round the garment from its centre front at its own height (m of arc, + toward +x, her left),
    and that slice's way from the centre front to each side seam (a quarter turn, +x then -x) and to the centre back
    (a half turn, the +x way then the -x way): points x 1, x 2, x 2. Read in slices `step` tall, each round its own
    middle (x the body's middle line `middle`, `body_middle_x`; z halfway between its front and back), its outline the
    farthest point in each of `bins` turns (an empty turn's read between its neighbours), its arc summed out from the
    front both ways (turn times radius alone: a's flat front lay 6 to 15 cm off a slice's median, and a belt loop's
    window took in the whole front)."""
    level = np.floor((points[:, 1] - points[:, 1].min()) / step).astype(int)
    grid = (np.arange(bins) + 0.5) / bins * 2.0 * np.pi - np.pi
    arc, quarter, half = np.zeros(len(points)), np.zeros((len(points), 2)), np.zeros((len(points), 2))
    for slice_index in np.unique(level):
        mine = np.flatnonzero(level == slice_index)
        place = points[mine]
        centre = 0.5 * (place[:, 2].min() + place[:, 2].max())
        turn = np.arctan2(place[:, 0] - middle, place[:, 2] - centre)
        radius = np.hypot(place[:, 0] - middle, place[:, 2] - centre)
        which = np.minimum(((turn + np.pi) / (2.0 * np.pi) * bins).astype(int), bins - 1)
        outline = np.full(bins, np.nan)
        np.fmax.at(outline, which, radius)
        held = np.isfinite(outline)
        outline = np.interp(grid, grid[held], outline[held], period=2.0 * np.pi)
        width = 2.0 * np.pi / bins
        ahead = np.cumsum(outline[grid > 0.0]) * width - 0.5 * outline[grid > 0.0][0] * width  # 0 to pi
        behind = -(np.cumsum(outline[grid < 0.0][::-1]) * width - 0.5 * outline[grid < 0.0][-1] * width)[::-1]
        way = np.r_[behind, ahead]
        arc[mine] = np.interp(turn, grid, way)
        quarter[mine] = np.interp([np.pi / 2.0, -np.pi / 2.0], grid, way)
        half[mine] = [ahead[-1] + 0.5 * outline[-1] * width, behind[0] - 0.5 * outline[0] * width]
    return arc, quarter, half


def patch_shares(across_m, down_m, size_mm, top_m):
    """A patch mark's (u, v) shares at points `across_m` along it and `down_m` under the garment's top edge, the patch's
    top `top_m` under that edge: -1 off the patch."""
    shares = np.stack([across_m * 1000.0 / size_mm[0], 1.0 - (down_m - top_m) * 1000.0 / size_mm[1]], axis=1)
    return np.where(((shares >= 0.0) & (shares <= 1.0)).all(axis=1)[:, None], shares, -1.0)


def body_middle_x(skin, skin_regions):
    """The body's middle line, x: the median of its torso's skin (a's: -17.5 mm; between her two legs' medians -33
    mm, her stride's, and her jeans model's own fly 13 mm and button 3 mm off it)."""
    return float(np.median(skin[np.isin(skin_regions, [REGIONS.index("torso_front"), REGIONS.index("torso_back")]), 0]))


def construction_places(points, depth, middle, band=WAIST_BAND_M):
    """Where the library's jeans construction marks (MARK_MM) lie on a pair of trousers (#223 jeans round 8: the
    photo's fly, waistband, belt loops, pockets and rivets, the denim's bind none of them): each point's (u, v) shares
    in each mark's patch, -1 off it, from the pattern's landmarks, the garment's top edge (each point's `depth` under
    it), its centre front and its side seams (`front_arcs`: the seams at a quarter turn): the fly's J-stitch from the
    centre front toward FLY_SIDE under the waistband, the front scoop and coin pocket from each side seam toward the
    front under it (scaled to start SCOOP_FROM_FRONT_M off the centre front), the belt loops from the top edge
    (LOOPS_M and the centre back), the tack button on the
    waistband's middle at the centre front, a rivet at each end of each scoop's opening (RIVETS_MM), the whiskers
    over each front panel from beside the fly out toward its hip (WHISKERS_M, mirrored on her right):
    {surface: points x 2}. `middle`: the body's middle line (`body_middle_x`)."""
    arc, quarter, half = front_arcs(points, middle)
    front = (arc < quarter[:, 0]) & (arc > quarter[:, 1])
    marks = {"fly_jeans_gold": np.where(front[:, None], patch_shares(FLY_SIDE * arc, depth,
                                                                      MARK_MM["fly_jeans_gold"], band), -1.0),
             "button_jeans_brass": np.where(front[:, None], patch_shares(
                 arc + MARK_MM["button_jeans_brass"][0] / 2000.0, depth, MARK_MM["button_jeans_brass"],
                 (band - MARK_MM["button_jeans_brass"][1] / 1000.0) / 2.0), -1.0)}
    scoop, rivet, loop, whiskers = (np.full((len(points), 2), -1.0) for _ in range(4))
    width, height = MARK_MM["pocket_front_jeans_gold"]
    for side, seam in ((1.0, 0), (-1.0, 1)):
        to_side = side * (quarter[:, seam] - arc)  # + in front of this side seam
        scale = np.maximum(side * quarter[:, seam] - SCOOP_FROM_FRONT_M, 0.01) * 1000.0 / width  # the scoop's size
        mine = (side * arc > 0.0) & front
        whiskers = np.where(mine[:, None] & (whiskers < 0.0), patch_shares(
            side * arc - WHISKERS_M[0], depth, MARK_MM["whiskers_denim_fade"], WHISKERS_M[1]), whiskers)
        scoop = np.where(mine[:, None] & (scoop < 0.0), patch_shares(
            (width / 1000.0 - to_side / scale), depth / scale, (width, height), band / scale), scoop)
        for u_mm, v_mm in RIVETS_MM:  # each rivet at its place in the scaled scoop, at its own size
            rivet = np.where(mine[:, None] & (rivet < 0.0), patch_shares(
                (width - u_mm) * scale / 1000.0 - to_side + MARK_MM["rivet_copper"][0] / 2000.0, depth,
                MARK_MM["rivet_copper"], band + ((height - v_mm) * scale - MARK_MM["rivet_copper"][1] / 2.0) / 1000.0),
                rivet)
        for ahead in (side * quarter[:, seam] - LOOPS_M[0], LOOPS_M[1]):
            loop = np.where((side * arc > 0.0)[:, None] & (loop < 0.0), patch_shares(
                to_side - ahead + MARK_MM["belt_loop_jeans_gold"][0] / 2000.0, depth,
                MARK_MM["belt_loop_jeans_gold"], 0.0), loop)
    back = np.where(arc > 0.0, arc - half[:, 0], arc - half[:, 1])  # from the centre back
    loop = np.where((loop < 0.0) & ~front[:, None], patch_shares(back + MARK_MM["belt_loop_jeans_gold"][0] / 2000.0,
                                                                  depth, MARK_MM["belt_loop_jeans_gold"], 0.0), loop)
    marks.update({"pocket_front_jeans_gold": scoop, "rivet_copper": rivet, "belt_loop_jeans_gold": loop,
                  "whiskers_denim_fade": whiskers})
    return marks


def construction_lift(marks, loop=LOOP_M, button=BUTTON_M, fly=FLY_LIFT_M, roll=FLY_ROLL_M, edge=HEM_EDGE_M):
    """How far out each point is lifted by the construction under it (`construction_places`' marks), over the
    waistband's own: a belt loop's strip `loop` (its 12 mm between its 3 mm margins, eased over `edge` at its long
    edges), the tack button's dome `button` (8.5 mm round), the fly's placket `fly` inside its J-stitch's inner row (32
    mm off the centre front, its hook's quarter ellipse to the centre 6 mm over its foot), eased over `edge`, and its
    folded edge at the centre front `roll` more (FLY_ROLL_M: falling off as a quarter round), a step to the other
    front."""
    def eased(away):
        share = np.clip(away / edge, 0.0, 1.0)
        return share * share * (3.0 - 2.0 * share)
    lift = np.zeros(len(next(iter(marks.values()))))
    on = marks["belt_loop_jeans_gold"][:, 0] >= 0.0
    width = MARK_MM["belt_loop_jeans_gold"][0]
    u_mm = marks["belt_loop_jeans_gold"][:, 0] * width
    lift += np.where(on, loop * eased(np.minimum(u_mm - 3.0, width - 3.0 - u_mm) / 1000.0), 0.0)
    on = marks["button_jeans_brass"][:, 0] >= 0.0
    size = np.asarray(MARK_MM["button_jeans_brass"])
    off = np.linalg.norm((marks["button_jeans_brass"] - 0.5) * size, axis=1) / 8.5
    lift += np.where(on, button * np.sqrt(np.clip(1.0 - off * off, 0.0, 1.0)), 0.0)
    on = marks["fly_jeans_gold"][:, 0] >= 0.0
    u_mm, v_mm = (marks["fly_jeans_gold"] * MARK_MM["fly_jeans_gold"]).T
    hook = np.clip((40.0 - v_mm) / 34.0, 0.0, None)
    inner = 32.0 * np.sqrt(np.clip(1.0 - hook * hook, 0.0, 1.0))  # the inner row's way off the centre at this height
    lift += np.where(on, fly * eased((inner - u_mm) / 1000.0) + roll[0] * (1.0 - quarter_round(u_mm / 1000.0,
                                                                                               roll[1])), 0.0)
    return lift


def fly_zone(arcs, depth, band=WAIST_BAND_M):
    """Which points lie on the fly (#223 jeans round 8: its placket flat, its fold the J-stitch's, not the rise's): on
    the front (`arcs`: `front_arcs`' three), within the fly mark's width of the centre front either side, from the
    waistband's lower seam (`depth` under the top edge) to the fly's foot."""
    arc, quarter, _ = arcs
    width, height = MARK_MM["fly_jeans_gold"]
    return ((arc < quarter[:, 0]) & (arc > quarter[:, 1]) & (np.abs(arc) < width / 1000.0) & (depth >= band)
            & (depth < band + height / 1000.0))


def waistband_stitched(sides, height, depth, arc, fly, band=WAIST_BAND_M):
    """The topstitch's line per point (the npz's `seam`: signed way across and way along, m): the waistband's own two
    seams within the waistband and SEAM_HALF_M under it (the top edge's, `depth` under it, and its lower seam's,
    across upward), along its way round (`arc`, `front_arcs`), else the side seams' (`sides`, along the `height`);
    none (1 across) on the `fly` (`fly_zone`: the rise's stitch drew a second line beside the J-stitch)."""
    across = np.where(np.isfinite(sides), sides, 1.0)
    along = np.asarray(height, float).copy()
    waist = depth < band + SEAM_HALF_M
    across = np.where(waist, np.where(depth < band / 2.0, depth, band - depth), across)
    along = np.where(waist, arc, along)
    return np.where(fly & ~waist, 1.0, across), along


def hem_turn(over, lift=STACK_M - CLOTH_M, turn=HEM_TURN_M, rounded=HEM_ROUND_M, edge=HEM_EDGE_M):
    """How far out a point `over` an edge (a leg's lowest, a waistband's top) is lifted by the folded layers over it:
    `lift` over the turn, rounded as a quarter round within `rounded` of the edge, eased out (smoothstep) over `edge`
    past the turn's top."""
    share = np.clip(over / rounded, 0.0, 1.0)
    round_share = np.sqrt(np.clip(1.0 - (1.0 - share) ** 2, 0.0, 1.0))
    fade = np.clip((over - turn) / edge, 0.0, 1.0)
    return lift * round_share * (1.0 - fade * fade * (3.0 - 2.0 * fade))


def seam_rise(across, lift=SEAM_STACK_M - CLOTH_M, half=SEAM_HALF_M, edge=HEM_EDGE_M):
    """How far out a point `across` from a seam line is lifted by the seam's allowances under it: `lift` within
    `half` of the line, eased out (smoothstep) over `edge` past it."""
    fade = np.clip((across - half) / edge, 0.0, 1.0)
    return lift * (1.0 - fade * fade * (3.0 - 2.0 * fade))


def stack_lift(over, under, across, lift=STACK_M - CLOTH_M, turn=HEM_TURN_M, band=WAIST_BAND_M):
    """Each point's lift out of the cloth by the stacked layers under it: the turned-up hem (`over` its lowest edge,
    `lift` over `turn`), the waistband or neckband (`under` the top edge, `lift` over `band`) and the seams (`across`
    from a seam line), the most of the three."""
    def safe(values):
        return np.where(np.isfinite(values), values, 1.0)
    return np.max([np.where(np.isfinite(over), hem_turn(safe(over), lift=lift, turn=turn), 0.0),
                   np.where(np.isfinite(under), hem_turn(safe(under), lift=lift, turn=band), 0.0),
                   np.where(np.isfinite(across), seam_rise(safe(across)), 0.0)], axis=0)


def quarter_round(away, size):
    """A quarter round's rise (0 to 1) `away` from its edge over `size` (a cross-section's quarter circle, steep at the
    edge, flat past `size`)."""
    share = np.clip(away / size, 0.0, 1.0)
    return np.sqrt(np.clip(1.0 - (1.0 - share) ** 2, 0.0, 1.0))


def quilt_rise(points, regions, lines, collar, edge_away, rise=QUILT_RISE_M, size=QUILT_ROUND_M):
    """Each point's rise out of the cloth by a puffer's tube (module docstring 10): over the body (its torso, pelvis and
    shoulders; never its sleeves, nor its collar over `collar`'s height), a quarter round over `size` from its nearest
    stitch line (`lines`, heights, and the collar's base) and from its nearest edge (`edge_away`: its hems' and front's
    `over`) and from the sleeves' points, `rise` tall."""
    body = np.isin(regions, [REGIONS.index(name) for name in ("pelvis", "torso_front", "torso_back", "left_shoulder",
                                                              "right_shoulder")])
    seams = np.r_[np.asarray(lines, float), collar]
    away = np.abs(points[:, 1:2] - seams[None, :]).min(axis=1)
    sleeves = ~body & np.isin(regions, [REGIONS.index("left_sleeve"), REGIONS.index("right_sleeve")])
    off_sleeves = cKDTree(points[sleeves]).query(points)[0] if sleeves.any() else np.full(len(points), np.inf)
    shares = quarter_round(away, size) * quarter_round(np.where(np.isfinite(edge_away), edge_away, size), size) \
        * quarter_round(off_sleeves, size)
    return np.where(body & (points[:, 1] < collar), rise * shares, 0.0)


def channels_across(points, regions, skin, skin_regions):
    """Each point's way across a puffer's channels: up its body (its channels run round it) and up its arm on a
    sleeve (`sleeve_up`; they run round the arm)."""
    across = np.tile([0.0, 1.0, 0.0], (len(points), 1))
    for name in ("left_sleeve", "right_sleeve"):
        region = REGIONS.index(name)
        if (regions == region).any() and (skin_regions == region).any():
            across[regions == region] = sleeve_up(skin, skin_regions, region)
    return across


def open_edges(points, faces, least=OPEN_EDGE_M):
    """The model's open edges: its boundary loops (edges of one face) longer than `least`, each its points' indices."""
    edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    unique, counts = np.unique(edges, axis=0, return_counts=True)
    rims = unique[counts == 1]
    if not len(rims):
        return []
    joined = sparse.coo_matrix((np.ones(len(rims)), (rims[:, 0], rims[:, 1])), shape=(len(points),) * 2)
    pieces = csgraph.connected_components(joined, directed=False)[1]
    lengths = np.bincount(pieces[rims[:, 0]], weights=np.linalg.norm(points[rims[:, 0]] - points[rims[:, 1]], axis=1),
                          minlength=len(points))
    return [np.unique(rims[pieces[rims[:, 0]] == piece]) for piece in np.flatnonzero(lengths > least)]


def finished_edges(points, faces, rules=()):
    """The open edges a garment's open front is turned and finished on (`open_edges`, `finished`): none on a scarf
    (`rules` holding "scarf"). A scarf has no front: its two boundary loops are its knit ends, cut out of her
    full-person model, wandering across its width, and read as a front by height slices (`edge_line`) their centre
    line ran through the scarf's middle (the rims 60 mm off it at the median, 101 at p90, against a's puffer's 3 and 7):
    c's scarf drew a turned edge, a zip tape and a pull through its ends, 158 of their points inside her coat at walk
    frame 262 (6.7 mm in at the median, 29 most), 315 over 20 walk frames failing the inside gate (#223)."""
    return [] if "scarf" in rules else open_edges(points, faces)


def neck_loops(loops, seated, share=NECK_LOOP_SHARE):
    """Which of the open edges `loops` are a neckline: more than `share` of their points laid on the neck (`seated`,
    `on_neck`: where `neck_line_cut` or `layered.neck_cut` cut round it). A neckline is turned and stacked as a hem
    is, never finished as an open front (`finished`: a turned edge, a zip tape and a pull up the front)."""
    return [bool(seated[loop].mean() > share) for loop in loops]


def edge_line(points, loop, step=EDGE_BIN_M, smooth=EDGE_SMOOTH):
    """An open edge's centre line: its loop's points (both walls' rims) in slices `step` tall, each slice's middle,
    smoothed over `smooth` slices, bottom to top (an open front runs up the body): (line points, the loop points'
    way across from it, m)."""
    from scipy.ndimage import gaussian_filter1d
    place = points[loop]
    slices = np.floor((place[:, 1] - place[:, 1].min()) / step).astype(int)
    held = np.unique(slices)
    middles = np.array([place[slices == level].mean(axis=0) for level in held])
    line = gaussian_filter1d(middles, smooth, axis=0, mode="nearest") if len(middles) > 2 else middles
    nearest = cKDTree(line).query(place)[1]
    return line, np.linalg.norm(place - line[nearest], axis=1)


def edge_away(points, lines):
    """Each point's way to its nearest open edge's centre line (m; inf with none)."""
    if not lines:
        return np.full(len(points), np.inf)
    return cKDTree(np.concatenate(lines)).query(points)[0]


def edge_finish(line, cloth, outward, thickness, rim, tape=TAPE_M, count=EDGE_ROUND, pull=False):
    """An open edge's finish (module docstring 8): a turned edge centred on its centre `line`, as wide and thick as its
    `rim`'s points (both walls' cut ends) lie from the line (their 90th centile across it and out of the cloth, at
    least half the `thickness` and at most all of it, so the raw ends lie inside it), and past it the zip's tape `tape`
    wide and thick (its tape and teeth, a few mm proud of the front; none with `tape` None, a bare front), each a
    closed tube of `count` points round its section along the line, its ends closed; with `pull` (and a tape),
    the zip's slider and pull tab at the tape's foot, hanging
    straight down along the tape's face (`pull_plate`): (points, faces, kind per point: 1 the turned edge, 2 the tape, 3 the pull; way along the line, m,
    the pull's u share across its patch; share across the tape, -1 at the cloth to 1 at the teeth, the pull's v share
    up its patch). The way across points from the `cloth` beside the line (its points) to the line, the front's way
    `outward`."""
    tangent = np.gradient(line, axis=0)
    tangent /= np.maximum(np.linalg.norm(tangent, axis=1, keepdims=True), 1e-12)
    beside = cloth[cKDTree(cloth).query(line, k=min(64, len(cloth)))[1]].mean(axis=1)
    across = line - beside
    across -= np.sum(across * tangent, axis=1, keepdims=True) * tangent
    across /= np.maximum(np.linalg.norm(across, axis=1, keepdims=True), 1e-12)
    normal = np.cross(tangent, across)
    normal *= np.where(np.sum(normal * outward, axis=1) < 0.0, -1.0, 1.0)[:, None]
    along = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]
    turns = np.linspace(0.0, 2.0 * np.pi, count, endpoint=False)
    nearest = cKDTree(line).query(rim)[1]
    off = rim - line[nearest]
    wide, thick = (float(np.clip(np.quantile(np.abs(np.sum(off * way[nearest], axis=1)), 0.9), 0.5 * thickness,
                                 thickness)) for way in (across, normal))
    pieces = [(line, wide, thick, 1)]
    if tape is not None:  # a bare front (no zip) is its turned edge alone
        pieces.append((line + across * (wide + 0.5 * tape[0]) + normal * (thick - 0.5 * tape[1]), 0.5 * tape[0],
                       0.5 * tape[1], 2))
    points, faces, kinds, ways, shares = [], [], [], [], []
    start = 0
    rows = len(line)
    for middle, wide, thick, kind in pieces:
        ring = (middle[:, None, :] + np.cos(turns)[None, :, None] * wide * across[:, None, :]
                + np.sin(turns)[None, :, None] * thick * normal[:, None, :]).reshape(-1, 3)
        ends = np.array([middle[0], middle[-1]])
        index = np.arange(rows * count).reshape(rows, count)
        nxt = np.roll(index, -1, axis=1)
        quads = np.stack([index[:-1], nxt[:-1], nxt[1:], index[1:]], axis=-1).reshape(-1, 4)
        tube = np.r_[quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]]
        first, last = rows * count, rows * count + 1
        caps = np.r_[np.stack([np.full(count, first), nxt[0], index[0]], axis=1),
                     np.stack([np.full(count, last), index[-1], nxt[-1]], axis=1)]
        points.append(np.r_[ring, ends])
        faces.append(np.r_[tube, caps] + start)
        kinds.append(np.full(len(ring) + 2, kind))
        ways.append(np.r_[np.repeat(along, count), along[0], along[-1]])
        shares.append(np.r_[np.tile(np.cos(turns), rows), 0.0, 0.0])
        start += len(ring) + 2
    if pull and tape is not None:
        foot = pieces[1][0][0] + normal[0] * 0.5 * (tape[1] + PULL_THICK_M)  # on the tape's face at its foot
        hang = np.array([0.0, -1.0, 0.0]) - normal[0] * -normal[0, 1]  # straight down (-y) along the tape's face
        hang /= np.linalg.norm(hang)
        side = np.cross(normal[0], hang)
        side *= np.sign(side @ across[0]) or 1.0
        plate_points, plate_faces, plate_u, plate_v = pull_plate(foot, hang, side, normal[0])
        points.append(plate_points)
        faces.append(plate_faces + start)
        kinds.append(np.full(len(plate_points), 3))
        ways.append(plate_u)
        shares.append(plate_v)
    return (np.concatenate(points), np.concatenate(faces), np.concatenate(kinds), np.concatenate(ways),
            np.concatenate(shares))


def pull_plate(foot, down, across, normal, size=None, on=PULL_ON_M, thick=PULL_THICK_M, grid=PULL_GRID):
    """A zip's slider and pull tab as a thin plate (the library's zip_pull_grey patch, `size` mm across and down, its
    shape cut by the decal's transparency in the render) centred across the tape's foot `foot` on its face, its top
    `on` up the tape and the rest hanging `down` past it, `thick` through along `normal`, its front and back each a
    `grid` of points: (points, faces, u share across the patch, v share up it)."""
    from tools.characters.garments import fabrics
    width, height = np.asarray(fabrics.ZIP_PULL_MM if size is None else size, float) / 1000.0
    u, v = np.meshgrid(np.linspace(0.0, 1.0, grid[0]), np.linspace(0.0, 1.0, grid[1]))
    u, v = u.ravel(), v.ravel()
    face = foot + np.outer(u - 0.5, across) * width + np.outer(height * (1.0 - v) - on, down)
    index = np.arange(grid[0] * grid[1]).reshape(grid[1], grid[0])
    quads = np.stack([index[:-1, :-1], index[:-1, 1:], index[1:, 1:], index[1:, :-1]], axis=-1).reshape(-1, 4)
    sheet = np.r_[quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]]
    points = np.r_[face + 0.5 * thick * normal, face - 0.5 * thick * normal]
    return points, np.r_[sheet, sheet[:, ::-1] + len(face)], np.r_[u, u], np.r_[v, v]


def stacked(binding, lift, outer):
    """The binding with the outer wall's points lifted out by `lift` (`stack_lift`: the inner wall stays, so a hem,
    waistband or seam stands its layers thick, rounded at the edge)."""
    offsets = binding["offsets"].copy()
    offsets[..., 2] += np.where(outer, lift, 0.0)[:, None]
    return {**binding, "offsets": offsets}


def drawn_thickness(points, faces, outer, count=5000, seed=0):
    """The drawn cloth's thickness: from `count` outer wall faces (every corner outer) a ray inward along the face's
    normal (wound either way: the shorter of the two ways' first hits within 2 cm) to the next face, quantiles 10,
    50, 90 (mm) and the share of rays that met one."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    mine = np.flatnonzero(outer[faces].all(axis=1))
    mine = np.random.default_rng(seed).choice(mine, min(count, len(mine)), replace=False)
    centres, normals = mesh.triangles_center[mine], mesh.face_normals[mine]
    found = np.full((2, len(mine)), np.inf)
    for side, sign in enumerate((1.0, -1.0)):
        origins = centres + sign * normals * 1e-6
        places, rays, _ = mesh.ray.intersects_location(origins, sign * normals, multiple_hits=False)
        found[side, rays] = np.linalg.norm(places - origins[rays], axis=1)
    near = found.min(axis=0)
    near = near[near < 0.02]
    return {"mm": [round(float(value) * 1000, 3) for value in np.quantile(near, [0.1, 0.5, 0.9])] if len(near) else [],
            "share_met": round(len(near) / max(len(mine), 1), 3)}


def far_of(binding, points, skin, skin_faces, far=FAR_M):
    """Which points lie farther than `far` off their sheet, counting only what of that way lies outside the body: a
    point drawn inside the skin is the garment's outside pressed into the flesh (TRELLIS.2 drew a's jeans' crotch 5 to
    24 mm inside her), never its inside, and once her sheet covered the crotch 7510 of its points still lay 15 to 41 mm
    under it, filled from the bound points round them and left in the body (the skin showed through from below and
    behind, 705 and 924 pixels of the crotch's 25,000; #223 bind round 4)."""
    height = worn.signed_off(points, skin, skin_faces)[0]
    return np.linalg.norm(binding["offsets"][:, 0], axis=1) - np.maximum(-height, 0.0) > far


def legs_joined(sheet_faces, sheet_regions):
    """How many sheet faces join the two legs (corners on both)."""
    corners = sheet_regions[sheet_faces]
    left, right = REGIONS.index("left_leg"), REGIONS.index("right_leg")
    return int(((corners == left).any(axis=1) & (corners == right).any(axis=1)).sum())


def beside_matrix():
    """Which regions a region's points may be bound to (itself and those BESIDE it), REGIONS x REGIONS."""
    allowed = np.eye(len(REGIONS), dtype=bool)
    for region, beside in BESIDE.items():
        for name in beside:
            allowed[REGIONS.index(region), REGIONS.index(name)] = True
    return allowed


def regions_bridged(sheet_faces, sheet_regions):
    """How many sheet faces join two regions not BESIDE each other (a sleeve and the torso's side under the arm, the
    two legs), by the pair: {"<region> + <region>": faces}."""
    corners = sheet_regions[sheet_faces]
    pairs = np.sort(corners[:, [[0, 1], [1, 2], [2, 0]]], axis=2)
    apart = ~beside_matrix()[pairs[..., 0], pairs[..., 1]]
    bridged = np.flatnonzero(apart.any(axis=1))
    first = pairs[bridged, np.argmax(apart[bridged], axis=1)]
    keys, counts = np.unique(first, axis=0, return_counts=True)
    return {f"{REGIONS[low]} + {REGIONS[high]}": int(count) for (low, high), count in zip(keys, counts)}


def fill_of(faces, count, far):
    """The fill for the `far` points (bool, count): the far points of every piece of the mesh holding a near one,
    the near points, the far block of the mesh's graph Laplacian factored, its coupling to the near points, each far
    point's patch (the far points joined to it through far points) and each patch's ring (the near points it touches,
    as indices into the near points)."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    joined = sparse.coo_matrix((np.ones(2 * len(edges)), (np.r_[edges[:, 0], edges[:, 1]],
                                                          np.r_[edges[:, 1], edges[:, 0]])), shape=(count, count)).tocsr()
    pieces = csgraph.connected_components(joined, directed=False)[1]
    held = np.zeros(pieces.max() + 1, bool)
    held[pieces[~far]] = True
    far = far & held[pieces]
    laplacian = (sparse.diags(np.asarray(joined.sum(axis=1)).ravel()) - joined).tocsr()
    outer, inner = np.flatnonzero(far), np.flatnonzero(~far)
    block, coupling = laplacian[outer][:, outer], laplacian[outer][:, inner]
    patches = csgraph.connected_components(block, directed=False)[1]
    rows = np.argsort(patches, kind="stable")
    starts = np.searchsorted(patches[rows], np.arange(patches.max() + 2 if len(outer) else 1))
    rings = [np.unique(coupling[rows[start:end]].indices) for start, end in zip(starts[:-1], starts[1:])]
    return {"far": outer, "near": inner, "solve": splu(block.tocsc()), "coupling": coupling, "patches": patches,
            "rings": rings}


def turned_fit(start, end):
    """The rigid turn and shift that best carry the points `start` onto `end` (least squares, Kabsch; under three
    points, no turn and their mean shift): (3 x 3, 3)."""
    if len(start) < 3:
        return np.eye(3), (end - start).mean(axis=0) if len(start) else np.zeros(3)
    middle, moved = start.mean(axis=0), end.mean(axis=0)
    left, _, right = np.linalg.svd((start - middle).T @ (end - moved))
    turn = (left @ right).T
    if np.linalg.det(turn) < 0.0:
        right[-1] *= -1.0
        turn = (left @ right).T
    return turn, moved - turn @ middle


def filled(points, rest, fill):
    """The far points carried by the rigid turn of the near points round their patch (`turned_fit` on its ring) and
    given the smoothest move between what of the near points' moves that turn leaves (the points rebuilt, every
    point). Moved alone, a's jeans' hem past its sheet's rim (PAST_M) lagged her swinging leg (walk frame 150: 36 edges
    over 3 times their rest, 20 turned with its ring)."""
    near, outer = fill["near"], fill["far"]
    placed, need = points.copy(), np.zeros((len(outer), 3))
    for patch, ring in enumerate(fill["rings"]):
        rows = np.flatnonzero(fill["patches"] == patch)
        turn, shift = turned_fit(rest[near[ring]], points[near[ring]])
        placed[outer[rows]] = rest[outer[rows]] @ turn.T + shift
        left = points[near[ring]] - (rest[near[ring]] @ turn.T + shift)
        need[rows] = -(fill["coupling"][rows][:, ring] @ left)
    placed[outer] += fill["solve"].solve(need)
    return placed


def turned_over(reference, points, faces):
    """Which faces are turned over from `reference` to `points` (their normals more than square apart)."""
    def normals(at):
        return np.cross(at[faces[:, 1]] - at[faces[:, 0]], at[faces[:, 2]] - at[faces[:, 0]])
    first, second = normals(reference), normals(points)
    return (np.linalg.norm(first, axis=1) > 1e-14) & (np.einsum("ij,ij->i", first, second) < 0.0)


def front_folded(reference, points, faces, step=FRONT_RAY_M):
    """How many rays from the front (along -z, one every `step` over the garment's box) first meet a face turned over
    from the model as made (`turned_over`): the cloth's inside or a fold seen from the front, drawn as a crack line
    (#223 garm70: a's tee's chest, 551 rays at its drawn rest)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    low, high = points.min(axis=0), points.max(axis=0)
    across, up = np.meshgrid(np.arange(low[0], high[0], step), np.arange(low[1], high[1], step))
    origins = np.column_stack([across.ravel(), up.ravel(), np.full(across.size, high[2] + 0.1)])
    first = mesh.ray.intersects_first(origins, np.tile([0.0, 0.0, -1.0], (len(origins), 1)))
    return int(turned_over(reference, points, faces)[first[first >= 0]].sum())


def rim_edges(faces):
    """The sheet's open edges (in one face only) as sorted point pairs."""
    edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    keys, counts = np.unique(edges, axis=0, return_counts=True)
    return keys[counts == 1]


def past_rim(binding, faces, reach):
    """Which bound points lie past their sheet's rim: their nearest triangle's closest place on one of its open edges
    (`rim_edges`) and the point more than `reach` beyond it across the sheet (its offset in the triangle's plane)."""
    corners = faces[binding["triangles"][:, 0]]
    bary = binding["bary"][:, 0]
    on_edge = bary < 1e-6  # the corner opposite each edge the closest place lies on
    pairs = np.sort(np.stack([corners[:, [1, 2]], corners[:, [2, 0]], corners[:, [0, 1]]], axis=1), axis=2)
    rim = rim_edges(faces)
    open_edge = np.isin(pairs[..., 0] * (faces.max() + 1) + pairs[..., 1], rim[:, 0] * (faces.max() + 1) + rim[:, 1])
    beyond = np.linalg.norm(binding["offsets"][:, 0, :2], axis=1) > reach
    return (on_edge & open_edge).any(axis=1) & beyond


def uncarried_of(binding, rest, far, faces, skin, skin_faces, reach):
    """The model's points its sheet cannot carry: far under it (`far`, bound under the sheet) and inside the skin or
    within `reach` of it (a facing: the inside of a waistband, a top's armpit under the sheet bridging it), or past its
    rim (`past_rim`) inside the skin (a cuff run into the hand). A far point under the sheet standing off the skin is
    the model's outer wall in a fold and follows its own mesh's neighbours (`fill_of`): laid flat on the sheet, c's
    trousers' 1.5 to 2.6 cm deep fold valleys under a sheet 3.5 to 4 cm wider round (20,784 points, 12 to 21 mm off
    her skin as the kept ones are) stretched the faces round them, their longest edge p99 10.6 mm on the model to
    28.3 mm drawn and 9.4% of them past an aspect of 10 (1.3%), drawn as crushed fields down her legs (#223 12-17)."""
    under = heights_of(binding) < 0.0
    facing = worn.signed_off(rest, skin, skin_faces)[0] < reach
    inside = trimesh.Trimesh(skin, skin_faces, process=False).contains(rest)
    return (far & under & facing) | (past_rim(binding, faces, reach) & inside)


def laid_on_sheet(binding, uncarried, height=FACING_M):
    """The binding with each `uncarried` point bound to its nearest sheet triangle alone, at its closest place,
    `height` out of the sheet (under the inner wall, CLEAR_M: a facing lies on the cloth's inside)."""
    laid = {key: value.copy() for key, value in binding.items()}
    laid["weights"][uncarried] = 0.0
    laid["weights"][uncarried, 0] = 1.0
    laid["offsets"][uncarried] = 0.0
    laid["offsets"][uncarried, 0, 2] = height
    return laid


def across_regions(binding, point_regions, sheet_faces, sheet_regions):
    """How many points are bound to a triangle neither of their region nor one BESIDE it, and how many to the other
    leg's or the other sleeve's: (across, other side)."""
    face_regions = triangle_regions(sheet_faces, sheet_regions)[binding["triangles"]]
    allowed = beside_matrix()
    opposite = {"left_leg": "right_leg", "right_leg": "left_leg", "left_sleeve": "right_sleeve",
                "right_sleeve": "left_sleeve", "scarf_left": "scarf_right", "scarf_right": "scarf_left"}
    other = np.full(len(REGIONS), -1)
    for region, mirror in opposite.items():
        other[REGIONS.index(region)] = REGIONS.index(mirror)
    used = binding["weights"] > 0
    wrong = ~allowed[point_regions[:, None], face_regions] & used
    mirrored = (face_regions == other[point_regions][:, None]) & used
    return int(wrong.any(axis=1).sum()), int(mirrored.any(axis=1).sum())


def welded(points, faces):
    """The model's points welded where they coincide: (welded points, faces on them, index of each given point)."""
    unique, index = np.unique(np.round(points, 7), axis=0, return_inverse=True)
    return unique, index.reshape(-1)[faces], index.reshape(-1)


def model_rest(points, faces, skin, weights, names, joints):
    """The model as it is bound: welded (`welded`), smoothed over MODEL_SMOOTH_M and, a top's, hung over the torso's
    hull as its sheet's model was (`layered.top_hung`; `skin` and `joints` the pictured pose's): (points, faces, how
    many were hung). Bound from the model as drawn, a's tee lay where TRELLIS.2 drew it on the photo's person, 5 to
    8 cm inside her bust under a sheet hung 4 cm off it: 52,431 of its points lay farther than FAR_M off their sheet
    and were filled across from the points round them, 231,810 were raised to it by up to 11 cm, and her tee drew torn
    open over the bust (one edge 10.6 times its length) and 3.2 mm inside the skin between her breasts in the walk
    (#223 tee30). Hung, 3,224 lie far and the torso's front lies 5 mm under its sheet (median, 19 most)."""
    rest, faces, _ = welded(points, faces)
    rest = smoothed(rest, surface_laplacian(rest, faces), MODEL_SMOOTH_M)
    rest, count = layered.top_hung(rest, skin, weights, names, joints)
    return rest, faces, count


def edge_stretch(points, rest, faces, shortest=0.0005):
    """The edges' lengths over their rest lengths, edges at least `shortest` long at rest: 99th and 99.9th centiles
    and most."""
    edges = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    rest_length = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    edges, rest_length = edges[rest_length >= shortest], rest_length[rest_length >= shortest]
    ratio = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1) / rest_length
    return float(np.quantile(ratio, 0.99)), float(np.quantile(ratio, 0.999)), float(ratio.max())


def model_of(glb, matrix=None):
    """The placed model's one mesh, carried by the 4 x 4 in the `matrix` npz when given: (points, faces, uv per point,
    paint image)."""
    mesh = trimesh.load(glb, force="mesh", process=False)
    if matrix is not None:
        mesh.apply_transform(np.load(matrix)["matrix"])
    return (np.asarray(mesh.vertices, float), np.asarray(mesh.faces), np.asarray(mesh.visual.uv, float),
            mesh.visual.material.baseColorTexture)


def edges_of(rest, regions, skin, skin_regions, fabric):
    """A garment's stacked edges (`stack_lift`'s three readings): a pair of trousers' leg hems, waistband and seams
    (`hem_places`, `waist_places`, `seam_places`), a top's hems and neckline (`top_places`, no seams): (over, under,
    across, arcs round a trouser leg's hem, 0 elsewhere)."""
    if trousers(regions):
        over, arc = hem_places(rest, regions)
        return over, waist_places(rest, regions), seam_places(rest, regions), arc
    over, under = top_places(rest, regions, skin, skin_regions)
    if fabric["neck_band"] is None:
        under = np.full(len(rest), np.inf)
    return over, under, np.full(len(rest), np.inf), np.zeros(len(rest))


def finished(saved, loops, laid, outward, regions, thickness, sheet_rest, sheet_faces, sheet_regions, sheet_frames,
             reach=(0.008, 0.03), zipped=True):
    """The drawn garment with each open edge finished (`edge_finish`, the turned edge `thickness` across and, when
    `zipped`, its zip tape and on her left front's (+x) the zip's pull) on the drawn rest's edge `loops`
    (`edge_line`), the finish bound
    to the sheet at rest as a model's points are (`bound`, of its nearest point's region) and drawn every frame;
    `saved`'s arrays carried over (the finish's corner UV 0, hem 1 over, worn 0, its seam 1 across) and `trim` added
    (each point's kind, 0 the cloth, 1 the turned edge, 2 the tape, 3 the pull; its way along the edge, m, or the
    pull's u share; its share across the tape, or the pull's v share): (saved, record: loops, their lengths, the rims'
    way across from their centre lines, mm, p50 and p90, the finish's points, the loop carrying the pull)."""
    flat = len(loops)
    loops = running_up(laid, loops)
    flat -= len(loops)
    if not loops:
        return saved, {"loops": 0, "flat_loops": flat}
    pieces, ragged = [], []
    left = int(np.argmax([laid[loop, 0].mean() for loop in loops]))  # her left front (+x) carries the zip's pull
    for index, loop in enumerate(loops):
        line, across = edge_line(laid, loop)
        ragged.append(across)
        away = cKDTree(line).query(laid)[0]
        cloth = laid[(away > reach[0]) & (away < reach[1])]
        pieces.append(edge_finish(line, cloth, outward[cKDTree(laid).query(line)[1]], thickness, laid[loop],
                                  tape=TAPE_M if zipped else None, pull=zipped and index == left))
    count = len(laid)
    points, faces, kinds, ways, shares = [], [], [], [], []
    start = count
    for piece_points, piece_faces, kind, way, share in pieces:
        points.append(piece_points)
        faces.append(piece_faces + start)
        kinds.append(kind)
        ways.append(way)
        shares.append(share)
        start += len(piece_points)
    points = np.concatenate(points)
    binding = bound(points, regions[cKDTree(laid).query(points)[1]], sheet_rest, sheet_faces, sheet_regions)
    frames = np.stack([drawn(binding, frame, sheet_faces) for frame in sheet_frames])
    added = len(points)
    faces = np.concatenate(faces)
    out = {"frames": np.concatenate([saved["frames"], frames.astype(np.float32)], axis=1),
           "rest": np.concatenate([saved["rest"], drawn(binding, sheet_rest, sheet_faces)]),
           "faces": np.concatenate([saved["faces"], faces]),
           "corner_uv": np.concatenate([saved["corner_uv"], np.zeros((len(faces), 3, 2))]),
           "hem": np.concatenate([saved["hem"], np.tile([0.0, 1.0], (added, 1))]),
           "worn": np.concatenate([saved["worn"], np.zeros((added, saved["worn"].shape[1]))]),
           "seam": np.concatenate([saved["seam"], np.c_[np.ones(added), points[:, 1]]]),
           "trim": np.r_[np.zeros((count, 3)), np.c_[np.concatenate(kinds), np.concatenate(ways),
                                                     np.concatenate(shares)]]}
    ragged = np.concatenate(ragged)
    return out, {"loops": len(loops), "length_m": [round(float(np.ptp(laid[loop, 1])), 3) for loop in loops],
                 "rim_across_mm_p50_p90": [round(float(value) * 1000, 2) for value in np.quantile(ragged, [0.5, 0.9])],
                 "finish_points": int(added), "pull_loop": left if zipped else None, "flat_loops": flat}


def running_up(points, loops, step=EDGE_BIN_M):
    """Of the open edges' `loops`, those running up the body: taller than they are wide, their centre line
    (`edge_line`, read in height slices `step` tall) at least two slices long. A loop lying within one slice has no
    line to finish along: the fitted coat's (#223 fit) left c's coat bind one, and its finish's tangent could not be
    read (numpy's gradient of one point). A hem cut level on a shoe (`layered.hemmed_on_shoes`) leaves a ring round
    the leg 4 to 7 mm tall and 7 to 15 cm across, two slices or three: finished as a front, c's trousers' found no
    cloth beside its line and every part of her bind failed (#223 12-14)."""
    def runs_up(place):
        span = place.max(axis=0) - place.min(axis=0)
        slices = len(np.unique(np.floor((place[:, 1] - place[:, 1].min()) / step)))
        return slices > 1 and span[1] > max(span[0], span[2])
    return [loop for loop in loops if runs_up(points[loop])]


def worn_under_of(words):
    """The draw's words without its `under=<name>:<cloth>` ones, and those as (name, cloth) pairs: (words, pairs)."""
    pairs = [tuple(word[len("under="):].split(":")) for word in words if word.startswith("under=")]
    if any(len(pair) != 2 or not all(pair) for pair in pairs):
        raise SystemExit(f"under= takes <name>:<cloth>, given {pairs}")
    return [word for word in words if not word.startswith("under=")], pairs


def drawn_words_of(words):
    """The draw's words without its `drawn=<npz>` ones (each garment worn under as bound, innermost first), and those
    paths: (words, paths)."""
    return ([word for word in words if not word.startswith("drawn=")],
            [word[len("drawn="):] for word in words if word.startswith("drawn=")])


def shoes_word_of(words):
    """The draw's words without its `shoes=<worn shoes folder>` one, and that folder (None without it): (words,
    folder)."""
    given = [word[len("shoes="):] for word in words if word.startswith("shoes=")]
    if len(given) > 1:
        raise SystemExit(f"shoes= given {len(given)} times")
    return [word for word in words if not word.startswith("shoes=")], (given[0] if given else None)


def bare_of(words):
    """The draw's words without its `bare` one, and whether the open front is zipped (no `bare`): (words, zipped)."""
    return [word for word in words if word != "bare"], "bare" not in words


def open_words_of(words):
    """The open step's words without its `drape=<from share>,<to share>,<m>` and `bare=<fabric>` ones, and those as
    `opened`'s keywords: the drape allowance, and a bare front's finish (its fabric's turned edge alone, no zip's tape,
    `open_finish`): (words, keywords)."""
    given = {}
    for word in words:
        if word.startswith("drape="):
            drape = tuple(float(value) for value in word[len("drape="):].split(","))
            if len(drape) != 3:
                raise SystemExit(f"drape= takes <from share>,<to share>,<m>, given {word}")
            given["drape"] = drape
        elif word.startswith("bare="):
            if word[len("bare="):] not in FABRIC:
                raise SystemExit(f"bare= takes a fabric of {sorted(FABRIC)}, given {word}")
            given["finish"] = open_finish(FABRIC[word[len("bare="):]]["stack"], zipped=False)
    return [word for word in words if not word.startswith(("drape=", "bare="))], given


def rules_of(words):
    """The draw's words without its `--rules <rule>,...` pair, and those rules (`RULES`): (words, rules)."""
    if "--rules" not in words:
        return words, ()
    at = words.index("--rules")
    if at + 1 >= len(words) or not set(words[at + 1].split(",")) <= set(RULES):
        raise SystemExit(f"--rules takes <rule>,... of {RULES}, given {words[at + 1:at + 2]}")
    return words[:at] + words[at + 2:], tuple(words[at + 1].split(","))


def drawn_unders_of(paths, numbers, skin, skin_faces, weights, joints, names):
    """Each garment worn under as it was drawn (`paths`: <name>_bound.npz each): (its frames at the run frames
    `numbers`, its faces, its points' bones, its outer wall's faces and its hood's points or None:
    `drawn_inside.parts_of`, `drawn_inside.outer_walls`, `drawn_inside.hood_of`, on the `skin` it was drawn at rest
    on, posed at `joints`, its faces, `weights` and bone `names`)."""
    found = []
    for path in paths:
        bound = np.load(path)
        rest, faces = np.asarray(bound["rest"], float), np.asarray(bound["faces"]).astype(np.int64)
        found.append((bound["frames"][list(numbers)], faces, drawn_inside.parts_of(rest, skin, weights),
                      drawn_inside.outer_walls(rest, faces, skin, skin_faces),
                      drawn_inside.hood_of(pathlib.Path(path).name.removesuffix("_bound.npz"), rest, skin, weights,
                                           joints, names)))
    return found


def kept_out_of_drawn(points, skin, skin_faces, bones, unders, room=DRAWN_ROOM_M, rounds=DRAWN_ROUNDS, sheets=None):
    """One frame's `points` with each the inside gate counts inside a garment drawn under it (`drawn_inside.under_garment`,
    its parts and outer walls) moved out along its skin's normal past where its way out meets that garment by `room`,
    its neighbours with it (`moved_together`), read again at most `rounds` times. `bones`: (the points' bones, the
    bones' parents and limbs, each skin point's bone); `unders`: (drawn points, faces, points' bones, outer walls[,
    hood's points]) each: a way out met by the hood is covered by it, never pushed through it (`drawn_inside.hood_of`).
    Kept off only the under garment's sheet, where her tee's sheet folded over the jeans' waistband the jeans' draw
    carried their cloth 10.5 to 13 mm over their own sheet and her puffer, kept 6 mm off it, drew 1 to 3 mm inside
    them at walk frames 171, 172 and 236; kept off the jeans' wall at its closest place, 1 or 2 points a frame stayed
    in, the gate's way out being the skin's normal (#223 garm85). The points are read as they are saved (float32): read
    in float64, c's coat's point by her collarbone passed at walk frame 287 and, saved, lay 2.1 mm in her roll-neck
    (its way out met past the contact depth once rounded; 2026-12-13). The move is solved once from the frame as
    given (`asked_again`): each read adds to what each point asks of it, never a move on top of the last (16 reads of
    b's jacket at walk frame 3 each carried 2,000 to 21,000 points up to 3 cm on top of the last, its edges' p99.9
    over their drawn rest 3.42 before the step, 6.51 after; #223 cbulk 12-18). With `sheets` (one per under: the
    points' own sheet and that garment's at the frame, as the gate's `--run` reads them) a point the run lays under it,
    or hidden under it where its own sheet was cut away, is left, as the gate leaves it (`drawn_inside.run_lays_under`)."""
    point_bones, parents, limbs, skin_bones = bones
    given = points.astype(np.float32).astype(float)
    asked, asked_ways = np.zeros(len(given)), np.zeros((len(given), 3))
    for _ in range(rounds):
        points = points.astype(np.float32).astype(float)
        places, normals, _ = drawn_inside.skin_places(points, skin, skin_faces)
        skin_parts = skin_bones[cKDTree(skin).query(places)[1]]
        need = np.zeros(len(points))
        for number, (under, under_faces, under_bones, outer, *hood) in enumerate(unders):
            inside = drawn_inside.under_garment(points, places, normals, under, under_faces, skin, skin_faces,
                                                parts=(point_bones, under_bones, parents, limbs, skin_parts),
                                                outer=outer, sheets=None if sheets is None else sheets[number],
                                                hood=hood[0] if hood else None)
            if not inside.any():
                continue
            starts, ways = points[inside] + normals[inside] * drawn_inside.START_M, normals[inside]
            hits, rays, _ = trimesh.Trimesh(under, under_faces, process=False).ray.intersects_location(
                starts, ways, multiple_hits=False)
            index = np.flatnonzero(inside)[rays]
            need[index] = np.maximum(need[index], np.einsum("pa,pa->p", hits - points[index], normals[index]) + room)
        if not need.any():
            break
        asked, asked_ways = asked_again(points - given, asked, asked_ways, need, normals)
        points = moved_together(given, asked, asked_ways)
        lying = asked > 0.0  # a point asking a move takes it along its own way, its neighbours carried round it
        points[lying] = given[lying] + asked[lying, None] * asked_ways[lying]
    return points


def asked_again(moved, asked, ways, need, normals):
    """Each point's move asked of the frame as given, read again: a point that `need`s more now than its `moved`
    along its way gives (its first need's way, `normals`'s, kept) asks that move plus its need, the most it ever
    asked; (asked, ways)."""
    needing = need > 0.0
    fresh = needing & (asked <= 0.0)
    ways = ways.copy()
    ways[fresh] = normals[fresh]
    done = np.einsum("pa,pa->p", moved, ways)
    asked = asked.copy()
    asked[needing] = np.maximum(asked[needing], done[needing] + need[needing])
    return asked, ways


def kept_off_drawn(saved, drawn, skins, skin_faces, bones, sheets):
    """`saved`'s frames kept out of each garment worn under as it was drawn (`drawn_unders_of`), frame by frame
    (`kept_out_of_drawn`; `skins` one per frame, `bones` the points' bones, parents, limbs and each skin point's bone,
    `sheets` (`run_sheets`) its own sheet's frames and faces and each drawn garment's)."""
    (own, own_faces), lows = sheets
    frames = np.stack([kept_out_of_drawn(np.asarray(frame, float), skins[position], skin_faces, bones,
                                         [(np.asarray(low_frames[position], float), faces, low_bones, outer, hood)
                                          for low_frames, faces, low_bones, outer, hood in drawn],
                                         sheets=[((np.asarray(own[position], float), own_faces),
                                                  (np.asarray(low[position], float), low_faces))
                                                 for low, low_faces in lows])
                       for position, frame in enumerate(saved["frames"])]).astype(np.float32)
    return {**saved, "frames": frames}


def run_sheets(run, name, paths, numbers):
    """(the run's sheet of `name` at the run frames `numbers`, its faces) and each drawn garment's under it (`paths`:
    <name>_bound.npz each, as the person route names them), as the inside gate's `--run` reads them."""
    def sheet_of(garment):
        frames = run[garment]
        return [frames[number] for number in numbers], np.asarray(run[f"{garment}/faces"]).astype(np.int64)
    return sheet_of(name), [sheet_of(pathlib.Path(path).name.removesuffix("_bound.npz")) for path in paths]


def unders_of(run, worn_under, numbers=None):
    """Each garment worn under (`worn_under`: (name, cloth) pairs) as the draw keeps off it: (its sheet at rest, its
    frames, its faces, its room: its cloth's drawn build and stack), its sheet band-stopped as its own draw bands it
    (`sheet_banded`): its drawn build lies over that sheet, not the run's. Kept off the run's sheet, a's jeans drew
    inside her tee at 13 walk frames (garm81: the tee drawn up to 6.6 mm over its run sheet, 5.0 over its banded one,
    its room 4.1 mm). With `numbers` only those run frames, in that order. The room over a garment is its own build and stack and every one worn between it and this one
    (`worn_under` innermost first): where the tee's sheet lay over the jeans' at her waistband's top the jeans were
    kept 4.1 mm off it, 10 to 14 mm over their own sheet, and her puffer, kept only the tee's 4.1 mm off it, drew
    inside them at walk frames 171 and 172 (garm83)."""
    builds = [drawn_build(low_cloth) + FABRIC[low_cloth]["stack"] for _, low_cloth in worn_under]
    unders = []
    for number, (low, low_cloth) in enumerate(worn_under):
        rest, faces = layered.made_rest(run, low), np.asarray(run[f"{low}/faces"]).astype(np.int64)
        frames = run[low]
        sheets = [rest, *(np.asarray(frames[number], float)
                          for number in (range(len(frames)) if numbers is None else numbers))]
        if FABRIC[low_cloth]["sheet_band"]:
            sheets = sheet_banded(sheets, rest, faces, FABRIC[low_cloth]["sheet_band"])
        unders.append((sheets[0], sheets[1:], faces, sum(builds[number:])))
    return unders


def draw(run_path, name, glb, body_path, out, cloth="denim", matrix=None, quilt=None, worn_under=(), drawn_under=(),
         rules=(), zipped=True, shoes=None):
    """`draw` (module docstring); `worn_under` the garments worn under it: (name, cloth) each; `drawn_under` their
    bound npz as drawn, innermost first (`kept_off_drawn`); `rules` its own region rules (`RULES`, `ruled`); an open
    front not `zipped` (`bare`) is finished in its turned edge alone (`finished`); `shoes` the worn shoes' folder
    (`drawn_inside.shoes_of`), every frame kept out of them as posed (`kept_out_of_shoes`)."""
    out.mkdir(parents=True, exist_ok=True)
    fabric = FABRIC[cloth]
    run, body = np.load(run_path), np.load(body_path)
    points, model_faces, uv, paint = model_of(glb, None if matrix == "-" else matrix)
    sheet_faces = run[f"{name}/faces"].astype(np.int64)
    sheet = made_as_settled(layered.made_rest(run, name), np.asarray(run[f"{name}/rest"], float), sheet_faces)
    skin, posed = layered.pictured_pose(body)
    joints = posed  # the pictured pose's (`posed` is the shoes' by frame further on)
    names = [str(bone) for bone in body["names"]]
    if layered.lower(points, skin, cloth_mesh.limbs_of(names)[np.argmax(body["weights"], axis=1)]):
        # the model its sheet was made from: hemmed on the drawn shoes (`layered.hemmed_on_shoes`), each leg let down
        # round its shoe (`layered.legs_let_down`)
        whole = welded(points, model_faces)[0]
        kept = layered.hemmed_on_shoes(*welded(points, model_faces)[:2], layered.shoe_planes(body),
                                       float(skin[:, 1].min()))
        points, model_faces, used = layered.kept_part(points, model_faces, kept)
        uv = uv[used]
        points = layered.legs_let_down(points, model_faces, whole, body, skin, posed, names)[0]
    # what lies inside the neck cut off, as its sheet's model was (`layered.neck_cut`)
    points, model_faces, used, cut_count, _ = layered.neck_cut(points, model_faces, skin, body["faces"],
                                                                      body["weights"], names)
    uv = uv[used]
    rest, faces, hung_count = model_rest(points, model_faces, skin, body["weights"], names, posed)
    made = welded(points, model_faces)[0]
    made = smoothed(made, surface_laplacian(made, faces), MODEL_SMOOTH_M)  # the model as made, before its hang
    hang_turned = int(turned_over(made, rest, faces).sum())  # read before the raise moves `rest`
    skin_regions = labelled(skin, skin, body["weights"], names)
    rest_regions = ruled(rest, labelled(rest, skin, body["weights"], names), rules, posed, names)
    sheet_regions = ruled(sheet, labelled(sheet, skin, body["weights"], names), rules, posed, names)
    rest, binding, far, deep = bound_raised(rest, faces, rest_regions, sheet, sheet_faces, sheet_regions,
                                            lambda tied, place: far_of(tied, place, skin, body["faces"]),
                                            fabric["deep"])
    under = heights_of(binding)[~far] < 0.0
    past = past_rim(binding, sheet_faces, PAST_M)
    far, uncarried = far_split(far, past, uncarried_of(binding, rest, far & ~past, sheet_faces, skin, body["faces"],
                                                       fabric["stack"]))
    over, waist, seams, arc = edges_of(rest, rest_regions, skin, skin_regions, fabric)
    edges = finished_edges(rest, faces, rules)
    seated = np.zeros(len(rest), bool)
    rims = np.unique(np.concatenate(edges)) if edges else np.zeros(0, int)
    seated[rims] = on_neck(welded(points, model_faces)[0][rims], skin, body["faces"], body["weights"], names)
    necklines = neck_loops(edges, seated)
    loops = [loop for loop, neck in zip(edges, necklines) if not neck]  # an open front, finished (`finished`)
    over = np.minimum(over, edge_away(rest, [edge_line(rest, loop)[0] for loop in loops]  # turned as a hem is
                                      + [rest[loop] for loop, neck in zip(edges, necklines) if neck]))
    marks = {}
    if trousers(rest_regions):  # the fly, waistband, loops, pockets and rivets (#223 jeans round 8)
        depth = edge_over(rest, top=True)[0]
        middle = body_middle_x(skin, skin_regions)
        marks = {**wash_places(rest, rest_regions, middle, knees_of(skin, body["weights"], names)),
                 **construction_places(rest, depth, middle)}  # the wash first: the construction drawn over it
        arcs = front_arcs(rest, middle)
        fly = fly_zone(arcs, depth)
        seams = np.where(fly, np.inf, seams)  # the fly lies flat: no rise ridge, worn line or stitch down it
    lift = stack_lift(over, waist, seams, lift=fabric["stack"] - fabric["cloth"], turn=fabric["hem_turn"],
                      band=fabric["neck_band"] or WAIST_BAND_M)
    if marks:
        lift = lift + construction_lift(marks)
    rise = np.zeros(len(rest))
    if quilt is not None:
        rise = quilt_rise(rest, rest_regions, json.loads(pathlib.Path(quilt).read_text())["lines_m"],
                          collar_base_of(skin, skin_regions), np.minimum(over, waist))
        lift = np.maximum(lift, rise)
    fill = fill_of(faces, len(rest), far)
    build = {key: fabric[key] for key in ("cloth", "relief", "wall_reach")}
    if fabric["channels"]:
        build["across"] = channels_across(rest, rest_regions, skin, skin_regions)
    if fabric["walls"] == "facing":
        build["facing"] = facing_out(cloth_tether.vertex_normals(rest, faces), outward_of(binding, sheet, sheet_faces),
                                     heights_of(binding))
    elif fabric["walls"] == "seen":
        build["facing"] = seen_out(rest, faces, outward_of(binding, sheet, sheet_faces))
    unbanded, outer = laid_out(binding, rest, far | uncarried, **build)
    unbanded = laid_on_sheet(stacked(unbanded, lift, outer & ~uncarried), uncarried)
    plain = {"rest": filled(drawn(unbanded, sheet, sheet_faces), rest, fill),
             "frame0": filled(drawn(unbanded, np.asarray(run[name][0], float), sheet_faces), rest, fill)}
    binding, outer = laid_out(binding, rest, far | uncarried, faces=faces, band=fabric["band"], **build)
    outer = outer & ~uncarried
    if quilt is not None:  # its tubes drawn: its own channels and lumps on the body taken off (QUILT_OWN_M)
        tubes = outer & ~far & (rise > 0.0)
        binding = relief_flattened(binding, rest, faces, tubes, QUILT_OWN_M, CLEAR_M + fabric["cloth"])
    binding = laid_on_sheet(stacked(binding, lift, outer), uncarried)
    run_frames = run[name]
    numbers, part = shared_frames(len(run_frames))
    sheets = [sheet, *(np.asarray(run_frames[number], float) for number in numbers)]
    if fabric["sheet_band"]:
        sheets = sheet_banded(sheets, sheet, sheet_faces, fabric["sheet_band"])
    sheet_rest, *sheet_frames = sheets
    held = (deep > RAISED_LEAST_M) & ~uncarried
    skin_faces = np.asarray(body["faces"])
    hidden = drawn_inside.hidden_faces(np.asarray(body["weights"], float), names, skin_faces)
    unders = unders_of(run, worn_under, numbers)
    top = None if fabric["channels"] else drawn_build(cloth) + fabric["stack"]  # a quilt's loft stands out: worn outermost
    laid = drawn_kept(binding, sheet_rest, sheet_faces, held, fill, rest, skin, skin_faces, hidden,
                      [(low_rest, low_faces, room) for low_rest, _, low_faces, room in unders], top)
    outward = outward_of(binding, sheet_rest, sheet_faces)
    raised, rubbed = worn_of(laid, surface_laplacian(laid, faces), outward, worn.signed_off(laid, skin, body["faces"])[0],
                             seams)
    washed = washed_of(laid, outward, trousers(rest_regions))
    sides = seam_places(rest, rest_regions, signed=True) if trousers(rest_regions) else np.full(len(rest), np.inf)
    stitch = (np.where(np.isfinite(sides), sides, 1.0), laid[:, 1])
    if marks:
        stitch = waistband_stitched(sides, laid[:, 1], depth, arcs[0], fly)
    start, skins = int(body["clip_start"]), body["frames"]
    worn_shoes = None if shoes is None else drawn_inside.shoes_of(shoes)
    worlds, binds = np.asarray(body["worlds"], float), np.asarray(body["joints"], float)
    legs = legs_of(laid, shins_at(binds, names))  # each point's leg read at the bind, where the legs stand apart
    posed = (lambda number: None) if worn_shoes is None else (  # noqa: E731
        lambda number: (drawn_inside.shoes_posed(worn_shoes, worlds[min(start + number, len(worlds) - 1)], binds),
                        shins_at(worlds[min(start + number, len(worlds) - 1)], names), legs))
    frames = np.stack([drawn_kept(binding, frame, sheet_faces, held, fill, rest,
                                  np.asarray(skins[min(start + number, len(skins) - 1)], float), skin_faces, hidden,
                                  [(np.asarray(low_frames[position], float), low_faces, room)
                                   for _, low_frames, low_faces, room in unders], top, posed(number))
                       for position, (number, frame) in enumerate(zip(numbers, sheet_frames))]).astype(np.float32)
    wall = outer & ~far
    curvature = {"before": {key: curvature_measure(points, faces, wall) for key, points in plain.items()},
                 "after": {"rest": curvature_measure(laid, faces, wall),
                           "frame0": curvature_measure(frames[0].astype(float), faces, wall)}}
    across, other = across_regions(binding, rest_regions, sheet_faces, sheet_regions)
    sheet_stretches = [layered.stretch(np.asarray(run_frames[number], float), sheet, sheet_faces) for number in numbers]
    saved = {"frames": frames, "rest": laid, "faces": faces, "corner_uv": uv[model_faces],
             "hem": np.stack([arc, np.where(np.isfinite(over), np.maximum(over, 0.0), 1.0)], axis=1),
             "worn": np.stack([raised, rubbed, washed], axis=1),
             "seam": np.stack(stitch, axis=1), **{f"mark/{surface}": shares for surface, shares in marks.items()}}
    finish = {}
    if loops:
        saved, finish = finished(saved, loops, laid, outward, rest_regions, fabric["stack"], sheet_rest, sheet_faces,
                                 sheet_regions, sheet_frames, zipped=zipped)
        saved = finish_kept(saved, len(laid), [np.asarray(skins[min(start + number, len(skins) - 1)], float)
                                               for number in numbers], skin_faces, hidden,
                            [(low_frames, low_faces, room) for _, low_frames, low_faces, room in unders],
                            (sheet_frames, sheet_faces),
                            None if worn_shoes is None else [posed(number)[:2] for number in numbers])
    if drawn_under:
        parents = np.where(np.asarray(body["parents"]) < 0, np.arange(len(body["parents"])), body["parents"])
        bones = (drawn_inside.parts_of(np.asarray(saved["rest"], float), skin, body["weights"]), parents,
                 drawn_inside.limbs_of([str(bone) for bone in body["names"]], parents),
                 np.asarray(body["weights"]).argmax(axis=1))
        saved = kept_off_drawn(saved, drawn_unders_of(drawn_under, numbers, skin, skin_faces, body["weights"], joints,
                                                      names),
                               [np.asarray(skins[min(start + number, len(skins) - 1)], float) for number in numbers],
                               skin_faces, bones, run_sheets(run, name, drawn_under, numbers))
    # measured on the frames as saved, after every step (read before the keep-off-drawn step, b's jacket's 3.42 hid
    # the 6.51 its saved frame 3 drew, #223 cbulk 12-18)
    stretches = [edge_stretch(np.asarray(frame, float)[:len(laid)], laid, faces) for frame in saved["frames"]]
    piece = "" if part is None else f"_part{part}"  # a share's frames, joined by `joined` (route's bind step)
    np.savez(out / f"{name}_bound{piece}.npz", numbers=np.asarray(numbers, np.int32),
             **{key: np.asarray(value, np.int32 if key == "faces" else np.float32) for key, value in saved.items()})
    paint.save(out / f"{name}_paint.png")
    saved_shade(broad_shade(np.asarray(paint.convert("RGB"), float) / 255.0), out / f"{name}_shade.png")
    found = {"points": int(len(rest)), "faces": int(len(faces)),
             "points_per_region": {REGIONS[region]: int((rest_regions == region).sum())
                                   for region in np.unique(rest_regions)},
             "sheet_points_per_region": {REGIONS[region]: int((sheet_regions == region).sum())
                                         for region in np.unique(sheet_regions)},
             "filled_far": int(len(fill["far"])), "laid_on_sheet": int(uncarried.sum()), "bound_across_regions": across, "bound_to_other_side": other,
             "model_hung_points": hung_count, "neck_cut_points": cut_count,
             "necklines": int(sum(necklines)), "hang_turned_over": hang_turned,
             "front_folded": {"rest": front_folded(made, laid, faces),
                              "frame0": front_folded(made, frames[0].astype(float), faces)},
             "raised_deep": {"points": int(held.sum()), "most_m": round(float(deep.max()), 4)},
             "open_edges": finish, "quilt_rise_mm_p50_p90_most": [round(float(value) * 1000, 2) for value in
                                                               np.quantile(rise[rise > 0], [0.5, 0.9, 1.0])]
             if (rise > 0).any() else [],
             "bound_under_sheet_share": float(under.mean()),
             "laid_out_most_m": float(np.linalg.norm(laid - rest, axis=1).max()),
             "outer_wall_share": round(float(outer[~far].mean()), 3),
             "drawn_thickness": drawn_thickness(laid, faces, outer & ~far),
             "stacks": {zone: {"points": int((outer & zone_of).sum()),
                               "drawn_mm": drawn_thickness(laid, faces, outer & ~far & zone_of)["mm"]}
                        for zone, zone_of in (("hem", over < fabric["hem_turn"] - HEM_ROUND_M),
                                              ("waistband", (waist > HEM_ROUND_M)
                                               & (waist < (fabric["neck_band"] or WAIST_BAND_M))),
                                              ("seams", seams < SEAM_HALF_M))},
             "fabric": cloth, "rules": list(rules), "trousers": trousers(rest_regions),
             "sheet_faces_joining_legs": legs_joined(sheet_faces, sheet_regions),
             "sheet_faces_bridging_regions": regions_bridged(sheet_faces, sheet_regions),
             "mean_curvature_p50_p90": curvature,
             "worn": {"raised_p10_p50_p90": [round(float(value), 3) for value in np.quantile(raised, [0.1, 0.5, 0.9])],
                      "rubbed_share": round(float((rubbed > 0.5).mean()), 3),
                      "washed_share": round(float((washed > 0.5).mean()), 3)},
             "drawn_stretch_p99": max(stretch[0] for stretch in stretches),
             "drawn_stretch_p999_most": max(stretch[1] for stretch in stretches),
             "drawn_stretch_most": max(stretch[2] for stretch in stretches),
             "drawn_stretch_most_frame": int(numbers[int(np.argmax([stretch[2] for stretch in stretches]))]),
             "sheet_stretch_p99_most": max(stretch[0] for stretch in sheet_stretches),
             "sheet_stretch_most": max(stretch[1] for stretch in sheet_stretches)}
    (out / f"{name}_bound{piece}.json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)


def shared_frames(count, share=None):
    """The run frames this pod draws under SCORE_SHARE="k/n" (people_cloud's pods: frame i when i % n == k) and its
    part k; every frame and no part when it is unset. A walk of 299 frames drawn on one core took 1 to 3.7 hours a
    garment and up to 42 GB (#223 garm84)."""
    share = share if share is not None else os.environ.get("SCORE_SHARE")
    if not share:
        return list(range(count)), None
    part, parts = (int(word) for word in share.split("/"))
    return list(range(part, count, parts)), part


def joined(out, name, parts):
    """<out>/<name>_bound.npz and .json from its `parts` shares' (`shared_frames`): the frames in run order, every
    other array and the report part 0's but the drawn and sheet stretches, the worst over all parts; the parts
    removed."""
    out = pathlib.Path(out)
    pieces = [np.load(out / f"{name}_bound_part{part}.npz") for part in range(parts)]
    numbers = np.concatenate([piece["numbers"] for piece in pieces])
    order = np.argsort(numbers)
    if not np.array_equal(numbers[order], np.arange(len(numbers))):
        raise SystemExit(f"{name}: the parts' frames are not every run frame once: {sorted(numbers.tolist())[:20]}")
    by_frame = ["frames"]
    saved = {key: pieces[0][key] for key in pieces[0].files if key not in (*by_frame, "numbers")}
    saved.update({key: np.concatenate([piece[key] for piece in pieces])[order] for key in by_frame})
    np.savez(out / f"{name}_bound.npz", **saved)
    reports = [json.loads((out / f"{name}_bound_part{part}.json").read_text()) for part in range(parts)]
    found = dict(reports[0])
    for key in ("drawn_stretch_p99", "drawn_stretch_p999_most", "sheet_stretch_p99_most", "sheet_stretch_most"):
        if all(key in report for report in reports):
            found[key] = max(report[key] for report in reports)
    worst = max(reports, key=lambda report: report["drawn_stretch_most"])
    found["drawn_stretch_most"], found["drawn_stretch_most_frame"] = (worst["drawn_stretch_most"],
                                                                      worst["drawn_stretch_most_frame"])
    (out / f"{name}_bound.json").write_text(json.dumps(found, indent=1))
    for part in range(parts):
        (out / f"{name}_bound_part{part}.npz").unlink()
        (out / f"{name}_bound_part{part}.json").unlink()
    return found


def fronts_of(mask, least=FRONT_LEAST):
    """The photo's garment `mask` without its parts under `least` of its largest part: the garment's own inside seen
    through its open front (c's coat's lining between her fronts at the knee, 7,415 pixels against her fronts' 231,013
    and 237,865, held the gap's middle column and read the gap closed from 0.8 to 0.9 of the front's height, #223
    12-16) is no front. An open front's two halves are parts of a size; a closed garment is one part."""
    from scipy import ndimage
    parts, count = ndimage.label(mask)
    if count < 2:
        return mask
    sizes = np.bincount(parts.ravel())[1:]
    return np.isin(parts, 1 + np.flatnonzero(sizes >= least * sizes.max()))


def photo_gap(mask):
    """The photo's open front (module docstring 8): from the first row both fronts hold down (over it one collar's tip
    alone: the man's jacket's right collar 4 rows over his left, and read from the top row it read none), the gap (px)
    round its middle column (its pixels' mean: the gap's own columns hold none, so their columns' median is off it)
    between its two fronts, to the last row both fronts hold (a gap past GAP_JUMP times the median so far is the hem
    passed, the sleeves alone either side; a row the garment closes across reads 0), the garment read without what
    shows of its inside through the gap (`fronts_of`): (each row's share of that height from the top, its gap)."""
    mask = fronts_of(mask)
    rows = np.flatnonzero(mask.any(axis=1))
    middle = int(round(float(np.nonzero(mask)[1].mean())))
    gaps = []
    for row in range(rows[0], rows[-1] + 1):
        line = mask[row]
        left, right = np.flatnonzero(line[:middle]), np.flatnonzero(line[middle:])
        if not len(left) or not len(right):
            if not gaps:  # over the first row both fronts hold: one collar's tip alone
                continue
            break
        gap = 0 if line[middle] else middle + right[0] - left[-1]
        if gaps and gap > GAP_JUMP * max(float(np.median(gaps)), 1.0):
            break
        gaps.append(gap)
    return np.linspace(0.0, 1.0, len(gaps)), np.array(gaps, float)


def front_edges(mask):
    """The photo's two fronts' edges round the garment `mask`'s middle column, row by row from its top as `photo_gap`
    reads them (a row the garment closes across holds the middle column twice; `fronts_of`): (rows, left edges, right
    edges)."""
    mask = fronts_of(mask)
    rows = np.flatnonzero(mask.any(axis=1))
    middle = int(round(float(np.nonzero(mask)[1].mean())))
    read, lefts, rights = [], [], []
    for row in range(rows[0], rows[-1] + 1):
        line = mask[row]
        left, right = np.flatnonzero(line[:middle]), np.flatnonzero(line[middle:])
        if not len(left) or not len(right):
            if not read:
                continue
            break
        gap = 0 if line[middle] else middle + right[0] - left[-1]
        if read and gap > GAP_JUMP * max(float(np.median([b - a for a, b in zip(lefts, rights)])), 1.0):
            break
        read.append(row)
        lefts.append(middle if line[middle] else left[-1])
        rights.append(middle if line[middle] else middle + right[0])
    return np.array(read), np.array(lefts), np.array(rights)


def photo_stitches(lightness, mask, panel=QUILT_PANEL_PX, share=QUILT_LINE_SHARE, agree=QUILT_ROWS_PX,
                   spacing=QUILT_SPACING_PX, high=QUILT_HIGH_PX):
    """The photo's quilting stitch lines across the body (module docstring 10): on each front panel (`panel` pixels
    beyond its front's edge, `front_edges`), the rows where `share` of its columns is darkest within `spacing` rows
    against itself blurred over `high` rows; the rows both panels hold within `agree`, as shares of the fronts' height
    from their top."""
    from scipy.ndimage import gaussian_filter1d, minimum_filter1d
    rows, lefts, rights = front_edges(mask)
    detail = gaussian_filter1d(lightness - gaussian_filter1d(lightness, high, axis=0), 2.0, axis=0)
    darkest = (detail == minimum_filter1d(detail, 2 * agree + 1, axis=0)) & (detail < 0.0)
    found = []
    for sign, edges in ((-1, lefts), (1, rights)):
        held = np.zeros(len(rows))
        for index, (row, edge) in enumerate(zip(rows, edges)):
            columns = np.arange(edge + sign * panel[0], edge + sign * panel[1], sign)
            columns = columns[(columns >= 0) & (columns < mask.shape[1])]
            columns = columns[mask[row, columns]]
            held[index] = darkest[row, columns].mean() if len(columns) else 0.0
        half = agree // 2
        near = np.convolve(held, np.ones(2 * half + 1), "same")
        peaks = []
        for index in range(len(rows)):
            if near[index] > share and near[index] == near[max(index - spacing, 0):index + spacing + 1].max() and (
                    not peaks or index - peaks[-1] > spacing):
                low = max(index - half, 0)
                peaks.append(low + int(np.argmax(held[low:index + half + 1])))
        found.append(np.array(peaks, int))
    both = [index for index in found[0] if len(found[1]) and np.abs(found[1] - index).min() <= agree]
    return np.array(both, float) / max(len(rows) - 1, 1)


def body_middle(skin, low, high, middle_x, reach=FRONT_REACH_M, step=SEAM_BIN_M):
    """The body's middle front to back (z) at each height from `low` to `high` (m), read in slices `step` tall off the
    skin within `reach` of its middle line `middle_x`: (heights, middles)."""
    near = np.abs(skin[:, 0] - middle_x) < reach
    levels, middles = [], []
    for level in np.arange(low, high + step, step):
        mine = near & (np.abs(skin[:, 1] - level) < step)
        if mine.any():
            levels.append(level)
            middles.append(0.5 * (skin[mine, 2].min() + skin[mine, 2].max()))
    return np.array(levels), np.array(middles)


def headless(skin, weights, names):
    """The `skin`'s points off the head (under HEADLESS of their weight on Head and HeadEnd): the body a collar stands
    round. Read with the head, the middle front to back at a collar's heights ran from the back of a's neck to the
    front of her chin (z 0.036 at 1.50 m), her puffer's collar front under the chin lay behind it and the open cut kept
    6274 of its faces there, drawn as a crumpled ring round her neck and its zip's edges as torn strips (#223 garm69)."""
    head = [names.index(bone) for bone in ("Head", "HeadEnd")]
    return skin[np.asarray(weights)[:, head].sum(axis=1) < HEADLESS]


def front_line(points, skin, middle_x, reach=FRONT_REACH_M):
    """The placed model's centre front: the body's middle front to back at each height (`body_middle`: heights,
    middles) and the model's top and hem on its front within `reach` of the middle line `middle_x`: (heights, middles,
    top, hem)."""
    levels, middles = body_middle(skin, skin[:, 1].min(), skin[:, 1].max(), middle_x)
    front = points[:, 2] > np.interp(points[:, 1], levels, middles)
    line = front & (np.abs(points[:, 0] - middle_x) < reach)
    return levels, middles, points[line, 1].max(), points[line, 1].min()


def cut_half(heights, top, hem, shares, gaps_m, collar_base=None, drape=OPEN_DRAPE, finish=OPEN_FINISH_M):
    """The open front's half width (m) at each of `heights`: half the photo's gap (`gaps_m` at `shares` of the front's
    height from its `top` to its `hem`), plus half the `drape` allowance below its first share (OPEN_DRAPE), plus the
    `finish` drawn past the cut's line (OPEN_FINISH_M, eased out over OPEN_FINISH_EASE_M under `collar_base`), so the
    drawn fronts' edges stand where the photo's do; over
    `collar_base` (the collar, standing round the neck) the gap read at the collar's base: the photo's collar halves
    flare out toward their tops (her photo's gap 19 cm at the collar's top and 14 cm at its base, on a collar 19 cm
    across), and a cut that wide took the collar's whole front half, so what was left of it fell open and lay folded
    (#223 bind puffer edges)."""
    heights = np.asarray(heights, float)
    share = (top - heights) / (top - hem)
    allowance = drape[2] * np.clip((share - drape[0]) / (drape[1] - drape[0]), 0.0, 1.0)
    if collar_base is not None:
        share = np.maximum(share, (top - collar_base) / (top - hem))
        finish = finish * np.clip((collar_base - heights) / OPEN_FINISH_EASE_M, 0.0, 1.0)
    return 0.5 * (np.interp(share, shares, gaps_m) + allowance) + finish


def opened_front(points, faces, skin, middle_x, shares, gaps_m, reach=FRONT_REACH_M, collar_base=None,
                 drape=OPEN_DRAPE, finish=OPEN_FINISH_M):
    """Which of the placed model's `faces` the open front keeps: cut down its centre front (the body's middle line
    `middle_x`, on the body's front) from its collar's top to its hem there, as wide at each height as the photo's
    gap (`cut_half`: `gaps_m` at `shares` of the front's height from its top, held at the collar's base over
    `collar_base`, widened by `drape` from the waist down and by the `finish` drawn past it), so the two fronts end in free edges with the sheets under
    them between."""
    levels, middles, top, hem = front_line(points, skin, middle_x, reach)
    centres = points[faces].mean(axis=1)
    share = (top - centres[:, 1]) / (top - hem)
    half = cut_half(centres[:, 1], top, hem, shares, gaps_m, collar_base, drape, finish)
    cut = ((centres[:, 2] > np.interp(centres[:, 1], levels, middles)) & (np.abs(centres[:, 0] - middle_x) < half)
           & (share > -FRONT_PAST) & (share < 1.0 + FRONT_PAST))
    return ~cut


def cut_snapped(points, faces, keep, middle_x, half):
    """The placed model's `points` with each point on the cut's edge (a corner of a kept face and of a cut one) moved
    across onto the cut's line, `middle_x` plus or minus its `half` width (per point) on its own side: cut face by face,
    the fronts' edges ran in a saw of the model's triangles, drawn torn (#223 bind puffer edges)."""
    edge = np.zeros(len(points), bool)
    edge[faces[keep].ravel()] = True
    on_cut = np.zeros(len(points), bool)
    on_cut[faces[~keep].ravel()] = True
    edge &= on_cut
    snapped = points.copy()
    side = np.where(points[:, 0] >= middle_x, 1.0, -1.0)
    snapped[edge, 0] = middle_x + side[edge] * half[edge]
    return snapped


def collar_base_of(skin, skin_regions):
    """The collar's base: the height of the skin's shoulders' top (the mean of the two shoulders' highest points)."""
    return float(np.mean([skin[skin_regions == REGIONS.index(name), 1].max()
                          for name in ("left_shoulder", "right_shoulder")]))


def seat_lift(points, skin, skin_faces, regions, middle_x, past=SEAT_PAST_M, up=SEAT_UP, step=SEAT_STEP_M,
              most=SEAT_MOST_M):
    """How far (m, a multiple of `step`, never past `most`) an outer garment's placed model is lifted straight up to
    rest on its wearer's shoulders: the least lift that leaves none of its shoulders' points (`regions`, labelled
    against the skin, farther than `past` across from the body's middle line `middle_x`: past the neck, where a
    zipped model's collar front drawn into the throat is no shoulder; over skin facing `up` or more, the shoulders'
    tops: lifted straight up, a point inside the arm's steep side asks far more than the yoke needs) inside the
    `skin`; none when none is. A model
    placed on another body is drawn into a wearer whose shoulders stand higher (#223 run 24: a's puffer placed on her
    earlier body, her new body's shoulders 3.5 to 4.5 cm higher by the neck; 6829 of its shoulder points up to 26 mm
    inside her, its front hem 3 cm under her photo's over the floor), its yoke sat on the slopes under the shoulders'
    top (their slope under the touching puffer 52 degrees median at the walk's first frame, 44 on her earlier body,
    none under 20) and with nothing round the neck to hold it at friction 0.2 it slid off them through the walk (its
    top part 39 mm down, the gate's 30)."""
    shoulders = points[np.isin(regions, [REGIONS.index("left_shoulder"), REGIONS.index("right_shoulder")])
                       & (np.abs(points[:, 0] - middle_x) > past)]
    if len(shoulders):
        shoulders = shoulders[worn.signed_off(shoulders, skin, skin_faces)[2][:, 1] >= up]
    if not len(shoulders):
        return 0.0
    for count in range(int(round(most / step)) + 1):
        lift = count * step
        if worn.signed_off(shoulders + [0.0, lift, 0.0], skin, skin_faces)[0].min() >= 0.0:
            return lift
    raise ValueError(f"the model's shoulders stay inside the wearer's skin lifted {most} m")


def seat_moved(points, regions, lift, fade=SEAT_SLEEVE_FADE_M):
    """The placed model's `points` lifted by `lift` (m) on its trunk and shoulders and down each sleeve eased out
    (smoothstep) over `fade` of a sleeve point's way from the nearest point off the sleeves: the upper arm's joint
    is where it was, so the sleeve stays on the arm (lifted whole, a's puffer's cuffs lay 4.6 cm up into her
    forearms in the arms-out pose and crumpled through each other as the arms came down, 10 self-crossings)."""
    sleeve = np.isin(regions, [REGIONS.index("left_sleeve"), REGIONS.index("right_sleeve")])
    share = np.ones(len(points))
    if sleeve.any() and (~sleeve).any():
        way = np.clip(cKDTree(points[~sleeve]).query(points[sleeve], workers=-1)[0] / fade, 0.0, 1.0)
        share[sleeve] = 1.0 - way * way * (3.0 - 2.0 * way)
    moved = points.copy()
    moved[:, 1] += lift * share
    return moved


def cuffs_drawn_in(points, regions, joints, names, past=CUFF_PAST_M, ease=CUFF_EASE_M):
    """The placed model's `points` with each sleeve's end drawn in along its forearm to lie `past` (m) beyond the
    wrist (`joints`: the pictured pose's, the forearm's and hand's joints by `names`): the sleeve's points within
    `ease` before that end and on past it pressed evenly toward the elbow (none past it moves farther than its end),
    the rest unmoved: (points, each sleeve's end past the wrist before, m). A sleeve ending past the wrist runs into
    the hand, where no sheet can carry it (#223 garm70: a's puffer, placed on the library body and carried onto her
    own, ended 3.8 and 4.4 cm past her wrists, 2,749 of its points inside her hands; its sheet ended where the
    model met the hands, and the model's last 1 to 2.5 cm, bound to the sheet's cuff rim from past it, was drawn inside
    her hands at every frame, 381 points standing). Her photo's cuffs end at the wrist."""
    moved, ends = points.copy(), {}
    for side in ("left", "right"):
        mine = np.flatnonzero(regions == REGIONS.index(f"{side}_sleeve"))
        if not len(mine):
            continue
        title = side.capitalize()
        wrist, elbow = joints[names.index(f"{title}Hand")][:3, 3], joints[names.index(f"{title}ForeArm")][:3, 3]
        way = (wrist - elbow) / np.linalg.norm(wrist - elbow)
        along = (points[mine] - wrist) @ way
        end = float(along.max())
        ends[side] = round(end, 4)
        if end <= past:
            continue
        start = past - ease
        pressed = np.where(along > start, start + (along - start) * (past - start) / (end - start), along)
        moved[mine] += (pressed - along)[:, None] * way
    return moved, ends


def cuffs_gathered(points, regions, joints, names, skin, skin_regions, band=CUFF_GATHER_M, room=CUFF_ROOM_M):
    """The placed model's `points` with each sleeve's cuff gathered round the wrist: the way across the forearm line
    (`joints`: the pictured pose's, the forearm's and hand's by `names`) each sleeve point lies beyond its arm's skin
    (`skin` points of that sleeve's region in `skin_regions`: their farthest across within 5 mm along of it)
    shortened by one share, so the cuff's outer edge (its points from 1 cm before the wrist on: their way across's
    90th percentile) lies `room` beyond the wrist's skin, the share fading smoothly to none `band` up the forearm; a
    cuff already that close, and a point no farther across than its skin, are unmoved, and none is drawn under its
    skin: (points, each sleeve's cuff edge before, m). A loose cuff hangs off the wrist and flares in the walk (#223
    cuffs: a's puffer carried onto her own body, its forearm 2.4 cm shorter than a28's, ended at her wrist, its
    cuff's edge 7.3 cm across the forearm line round a 2.7 cm wrist, its rim's middle 2 cm off it; a28's sleeve ended
    3 cm on, over the larger hand, which held it). Only a garment whose record says `cuffs_gathered` is gathered: a
    tailored jacket's cuff stands open."""
    moved, edges = points.copy(), {}
    for side in ("left", "right"):
        region = REGIONS.index(f"{side}_sleeve")
        mine = np.flatnonzero(regions == region)
        if not len(mine):
            continue
        title = side.capitalize()
        wrist, elbow = joints[names.index(f"{title}Hand")][:3, 3], joints[names.index(f"{title}ForeArm")][:3, 3]
        way = (wrist - elbow) / np.linalg.norm(wrist - elbow)
        arm = skin[skin_regions == region] - wrist
        arm_along = arm @ way
        arm_reach = np.linalg.norm(arm - np.outer(arm_along, way), axis=1)
        along = (points[mine] - wrist) @ way
        across = (points[mine] - wrist) - np.outer(along, way)
        reach = np.linalg.norm(across, axis=1)
        cuff = along > -0.01
        stations = np.arange(-band - 0.01, along.max() + 0.005, 0.005)
        floors = [arm_reach[np.abs(arm_along - station) < 0.005] for station in stations]
        floors = np.array([ring.max() if len(ring) else np.nan for ring in floors])
        known = np.isfinite(floors)
        if not cuff.any() or not known.any():
            continue
        floor = np.interp(along, stations[known], floors[known])
        wrist_floor = float(np.interp(0.0, stations[known], floors[known]))
        edge = float(np.percentile(reach[cuff], 90))
        edges[side] = round(edge, 4)
        if edge <= wrist_floor + room:
            continue
        fade = np.clip((along + band) / band, 0.0, 1.0)
        keep = 1.0 - fade * fade * (3.0 - 2.0 * fade) * (1.0 - room / (edge - wrist_floor))
        gathered = np.where(reach > floor, floor + (reach - floor) * keep, reach)
        moved[mine] -= across * (1.0 - gathered / np.maximum(reach, 1e-9))[:, None]
    return moved, edges


def seated(glb, matrix, body_path, out, gathered=None):
    """`seat` (module docstring): the model lifted to rest on the wearer's shoulders (`seat_lift`, `seat_moved`), the
    body's skin as the sheets are made on it (`layered.pictured_pose`), written as a glb in its own frame (its paint
    and UV kept) beside its record; `gathered` ("gathered") gathers its cuffs round the wrists too
    (`cuffs_gathered`)."""
    if gathered not in (None, "gathered"):
        raise SystemExit(f"seat: the sixth word is 'gathered' or nothing, not {gathered!r}")
    body = np.load(body_path)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    points = model_of(glb, matrix)[0]
    middle_x = body_middle_x(skin, labelled(skin, skin, body["weights"], names))
    regions = labelled(points, skin, body["weights"], names)
    lift = seat_lift(points, skin, body["faces"], regions, middle_x)
    joints = layered.pictured_pose(body)[1]
    drawn_in, ends = cuffs_drawn_in(points, regions, joints, names)
    edges = {}
    if gathered:
        skin_regions = labelled(skin, skin, body["weights"], names)
        drawn_in, edges = cuffs_gathered(drawn_in, regions, joints, names, skin, skin_regions)
    mesh = trimesh.load(glb, force="mesh", process=False)
    placing = np.load(matrix)["matrix"]
    mesh.vertices = trimesh.transform_points(seat_moved(drawn_in, regions, lift), np.linalg.inv(placing))
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    found = {"lift_m": round(lift, 4), "sleeve_fade_m": SEAT_SLEEVE_FADE_M, "cuff_end_past_wrist_m": ends,
             "cuff_past_m": CUFF_PAST_M, "cuff_edge_before_m": edges,
             "cuff_room_m": CUFF_ROOM_M if gathered else None}
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def low_passed(values, waves=NECK_WAVES):
    """Values read round a loop (evenly, periodic) kept to their mean and their first `waves` waves round it."""
    spectrum = np.fft.rfft(values)
    spectrum[waves + 1:] = 0.0
    return np.fft.irfft(spectrum, len(values))


def neckline_of(points, centre, bins=NECK_BINS):
    """A top's neckline round the neck's axis (`centre`, its x and z): per turn, the highest of the `points` (each
    bin's, the median of it and its neighbours where one stands out): (turns, heights, radii, the rim's points)."""
    off = points[:, [0, 2]] - centre
    turn = np.arctan2(off[:, 1], off[:, 0])
    index = np.minimum(((turn + np.pi) / (2 * np.pi) * bins).astype(int), bins - 1)
    rim = np.zeros((bins, 3))
    for number in range(bins):
        mine = np.flatnonzero(index == number)
        rim[number] = points[mine[np.argmax(points[mine, 1])]] if len(mine) else np.nan
    held = np.isfinite(rim[:, 0])
    middles = (np.arange(bins) + 0.5) / bins * 2 * np.pi - np.pi
    rim = np.stack([np.interp(middles, middles[held], rim[held, axis], period=2 * np.pi) for axis in range(3)], axis=1)
    heights = np.median(np.stack([np.roll(rim[:, 1], step) for step in (-1, 0, 1)]), axis=0)
    radii = np.median(np.stack([np.roll(np.hypot(rim[:, 0] - centre[0], rim[:, 2] - centre[1]), step)
                                for step in (-1, 0, 1)]), axis=0)
    return middles, heights, radii, rim


def neck_radii(skin, skin_faces, centre, turns, heights):
    """The neck's skin's way from its axis (`centre`) at each turn and height: a ray out from the axis to the skin."""
    origins = np.c_[np.full(len(turns), centre[0]), heights, np.full(len(turns), centre[1])]
    ways = np.c_[np.cos(turns), np.zeros(len(turns)), np.sin(turns)]
    mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    hits, rays, _ = mesh.ray.intersects_location(origins, ways, multiple_hits=False)
    radii = np.full(len(turns), np.nan)
    radii[rays] = np.linalg.norm(hits - origins[rays], axis=1)
    if np.isnan(radii).all():
        raise ValueError("no ray from the neck's axis meets its skin")
    held = np.isfinite(radii)
    return np.interp(turns, turns[held], radii[held], period=2 * np.pi)


def neck_rounded(points, skin, skin_faces, centre, fade=NECK_FADE_M, shift_fade=NECK_SHIFT_FADE_M, seat=NECK_SEAT_M):
    """A top's `points` with its neckline made round and seated (#223 puffer fit, owner on a's tee: "the neck hole is a
    bit uneven. Like it needs to be nicer round"): the rim's height round the neck kept to its first waves
    (`low_passed`: a crew neck's oval, lower in front) and its way from the neck's axis never under the neck's skin's
    (`neck_radii`) plus `seat`, kept to its first waves too: the rim's mean move carried as one shift eased out
    (smoothstep) over `shift_fade` of a point's way off the rim, and what each turn moves past it over `fade` (moved
    by its turns alone over 5 cm, a's tee's front came 5.6 cm out and its edges stretched 1.9 times, p99): a's TRELLIS.2 tee is smaller than her body (its chest 1 to 4 cm
    inside her skin, its neckline's front 5 cm inside her throat), and its sheet, made outside the skin, carried the
    neckline out by its own uneven reach: drawn, its opening stood 14 mm wider than the model's, ragged (#223 puffer
    fit): (points, record: the rim's height and radius most jump between turns and range, and its most inside the
    neck's skin, before and after, mm)."""
    turns, heights, radii, rim = neckline_of(points, centre)
    wanted_heights = low_passed(heights)
    neck = neck_radii(skin, skin_faces, centre, turns, wanted_heights)
    wanted_radii = low_passed(np.maximum(radii, neck + seat))
    rim_way = np.c_[np.cos(turns), np.sin(turns)]
    moves = np.c_[(wanted_radii - radii)[:, None] * rim_way, wanted_heights - heights]  # x, z, y per turn
    shift = moves.mean(axis=0)
    off = points[:, [0, 2]] - centre
    turn = np.arctan2(off[:, 1], off[:, 0])
    rest = np.stack([np.interp(turn, turns, moves[:, axis] - shift[axis], period=2 * np.pi) for axis in range(3)],
                    axis=1)
    away = cKDTree(rim).query(points)[0]
    def eased(reach):
        share = np.clip(1.0 - away / reach, 0.0, 1.0)
        return share * share * (3.0 - 2.0 * share)
    near, wide = eased(fade), eased(shift_fade)
    moved = points.copy()
    moved[:, [0, 2]] += wide[:, None] * shift[:2] + near[:, None] * rest[:, :2]
    moved[:, 1] += wide * shift[2] + near * rest[:, 2]
    share = np.maximum(near, wide)
    after = neckline_of(moved, centre)
    def jumps(values):
        return [round(float(np.abs(np.diff(np.r_[values, values[0]])).max()) * 1000, 1),
                round(float(np.ptp(values)) * 1000, 1)]
    return moved, {"height_jump_range_mm": [jumps(heights), jumps(after[1])],
                   "radius_jump_range_mm": [jumps(radii), jumps(after[2])],
                   "inside_neck_mm": [round(float(np.max(neck + seat - radii)) * 1000, 1),
                                     round(float(np.max(neck + seat - after[2])) * 1000, 1)],
                   "moved_points": int((share > 0.0).sum())}


def cut_edge(faces, keep, count):
    """Which of `count` points are the cut's edge: corners of a `keep` face and of a cut one."""
    edge = np.zeros(count, bool)
    edge[faces[keep].ravel()] = True
    on_cut = np.zeros(count, bool)
    on_cut[faces[~keep].ravel()] = True
    return edge & on_cut


def turn_of(points, centre):
    """Each point's turn round the neck's axis (`centre`, its x and z), as `neckline_of` reads it."""
    off = points[:, [0, 2]] - centre
    return np.arctan2(off[:, 1], off[:, 0])


def neck_line(points, edge, centre, bins=NECK_BINS):
    """The neckline's one line round the neck: per turn the median height of the cut's `edge` points, kept to its
    first waves (`low_passed`: a crew neck's oval) and never over the model's own rim there (`neckline_of`, the rest
    of the `points`): (turns, heights)."""
    turns, rim_heights, _, _ = neckline_of(points, centre, bins)
    index = np.minimum(((turn_of(points[edge], centre) + np.pi) / (2 * np.pi) * bins).astype(int), bins - 1)
    heights = np.full(bins, np.nan)
    for number in np.unique(index):
        heights[number] = np.median(points[edge][index == number, 1])
    held = np.isfinite(heights)
    heights = np.interp(turns, turns[held], heights[held], period=2 * np.pi)
    return turns, np.minimum(low_passed(heights), rim_heights)


def neck_line_cut(points, faces, skin, skin_faces, weights, names):
    """A top's model whose neckline lies open on the skin (`neck`, module docstring) with what lies inside the neck
    cut off (`layered.neck_inside`) and, near the neck (NECK_LINE_REACH_M out of its skin), what stands more than
    NECK_LINE_OVER_M over the neckline's one line (`neck_line`), the cut's edge laid on that line NECK_SEAT_M out of
    the neck's skin: (points, which faces are kept, the neck's axis, how many points were cut). Cut where it lay
    inside the skin alone, a's tee's edge stepped where its shoulder met its collar's front, 3 cm under the
    shoulder's top: the edge, laid on the skin there, crumpled into a tuft, her sheet ran up her neck over it and the
    bind lifted it 21 mm off the skin (median) as a flap, seen by the close-up and the film at every walk frame
    (#223 12-17)."""
    inside = layered.neck_inside(points, skin, skin_faces, weights, names)
    keep = ~inside[faces].any(axis=1)
    kept = np.unique(faces[keep])
    upper = kept[points[kept, 1] > np.quantile(points[kept, 1], 0.995) - 0.15]
    centre = neck_centre(points[upper], skin, weights, names)
    if not inside.any():
        return np.array(points, float), keep, centre, 0
    edge = cut_edge(faces, keep, len(points))
    on_upper = np.zeros(len(points), bool)
    on_upper[upper] = True
    turns, line = neck_line(points[on_upper], edge[on_upper], centre)
    turn = turn_of(points, centre)
    at = np.interp(turn, turns, line, period=2 * np.pi)
    over = np.flatnonzero(points[:, 1] > at + NECK_LINE_OVER_M)
    near = np.zeros(len(points), bool)
    near[over] = on_neck(points[over], skin, skin_faces, weights, names, NECK_LINE_REACH_M)
    keep &= ~near[faces].any(axis=1)
    edge = cut_edge(faces, keep, len(points))
    laid = np.array(points, float)
    laid[edge, 1] = at[edge]
    mesh = trimesh.Trimesh(skin, skin_faces, process=False)
    place, distance, triangle = trimesh.proximity.closest_point(mesh, laid[edge])
    under = mesh.contains(laid[edge]) | (distance < NECK_SEAT_M)
    seated = laid[edge]
    seated[under] = place[under] + NECK_SEAT_M * mesh.face_normals[triangle[under]]
    laid[edge] = seated
    return laid, keep, centre, int(len(points) - len(np.unique(faces[keep])))


def on_neck(points, skin, skin_faces, weights, names, reach=NECK_ON_M):
    """Which `points` lie on the neck: within `reach` of the skin, its nearest place's triangle carried most by a
    neck bone (`layered.NECK_BONES`), as a neckline cut round the neck lies (`neck_line_cut`, `layered.neck_cut`)."""
    if not len(points):  # a garment with no finished edge (c's wound scarf, #223 12-17: trimesh fails on none)
        return np.zeros(0, bool)
    carried = np.isin(np.asarray(names)[np.argmax(weights, axis=1)], layered.NECK_BONES)
    _, distance, triangle = trimesh.proximity.closest_point(trimesh.Trimesh(skin, skin_faces, process=False), points)
    return (distance < reach) & carried[skin_faces[triangle]].any(axis=1)


def neck_centre(points, skin, weights, names, rounds=3):
    """The neck opening's middle (x, z): from the neck bones' lowest 2 cm of skin, the middle of the top's rim read
    round it (`neckline_of`), read again round that `rounds` times (her neck leans forward over its base: its skin's
    middle lay 3.3 cm before her tee's opening's, and read round it half the rim's turns found the opening's far side)."""
    neck = skin[np.isin(np.argmax(weights, axis=1), [names.index(name) for name in ("Neck1", "Neck2")
                                                     if name in names])]
    centre = neck[neck[:, 1] < neck[:, 1].min() + 0.02][:, [0, 2]].mean(axis=0)
    for _ in range(rounds):
        centre = neckline_of(points, centre)[3][:, [0, 2]].mean(axis=0)
    return centre


def necked(glb, body_path, out):
    """`neck` (module docstring): the top's neckline made round and seated on the neck (`neck_rounded`), then cut
    down to one line round it (`neck_line_cut`), written as a glb (its frame, paint and UV kept) beside its record."""
    body = np.load(body_path)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    mesh = trimesh.load(glb, force="mesh", process=False)
    points = np.asarray(mesh.vertices, float)
    upper = points[:, 1] > np.quantile(points[:, 1], 0.995) - 0.15
    centre = neck_centre(points[upper], skin, body["weights"], names)
    moved, rounds = points[upper], []
    for _ in range(NECK_ROUNDS):
        moved, found = neck_rounded(moved, skin, body["faces"], centre)
        rounds.append(found)
    points[upper] = moved
    found = {key: [rounds[0][key][0], rounds[-1][key][-1]] if key.endswith("_mm") and len(rounds[0][key]) == 2
             else rounds[-1][key] for key in rounds[0]}
    laid, keep, _, cut = neck_line_cut(points, np.asarray(mesh.faces), skin, body["faces"], body["weights"], names)
    mesh.vertices = laid
    mesh.update_faces(keep)
    mesh.remove_unreferenced_vertices()
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    found["centre_m"] = [round(float(value), 4) for value in centre]
    found["cut_points"] = cut
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def photo_scale(person, body):
    """The photo's pixels a metre: the person's height in it (the rows of `person`, her cut-out's mask: a crop of the
    photo at its own pixels, crown to sole) over the body's standing height (its skin at the clip's first frame, the
    photo's stance, crown to sole). Typed from a gap read (1325, run 13's), the cut drew a's opening 8% narrow: her
    height reads 1215."""
    rows = np.flatnonzero(person.any(axis=1))
    standing = np.asarray(body["frames"][int(body["clip_start"])], float)
    return float(rows[-1] - rows[0] + 1) / float(np.ptp(standing[:, 1]))


def person_mask(path):
    """A person's cut-out as a mask: its alpha where it has one, else its lightness over half."""
    from PIL import Image
    picture = Image.open(path)
    if picture.mode in ("RGBA", "LA"):
        return np.asarray(picture)[..., -1] > 127
    return np.asarray(picture.convert("L")) > 127


def opened(glb, matrix, body_path, mask_path, person_path, out, drape=OPEN_DRAPE, finish=OPEN_FINISH_M):
    """`open` (module docstring): the model cut open down its front as the photo's garment hangs open (its `drape`
    allowance and the `finish` drawn past its cut, `cut_half`), written as a glb (its own frame, paint and UV kept)
    beside a record of the gap, the faces cut and the photo's scale (`photo_scale`)."""
    from PIL import Image
    body = np.load(body_path)
    px_per_m = photo_scale(person_mask(person_path), body)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    skin_regions = labelled(skin, skin, body["weights"], names)
    middle_x = body_middle_x(skin, skin_regions)
    shares, gaps = photo_gap(np.asarray(Image.open(mask_path).convert("L")) > 127)
    gaps_m = gaps / float(px_per_m)
    points = model_of(glb, matrix)[0]
    mesh = trimesh.load(glb, force="mesh", process=False)
    faces = np.asarray(mesh.faces)
    collar = collar_base_of(skin, skin_regions)
    body_skin = headless(skin, body["weights"], names)
    keep = opened_front(points, faces, body_skin, middle_x, shares, gaps_m, collar_base=collar, drape=drape,
                        finish=finish)
    top, hem = front_line(points, body_skin, middle_x)[2:]
    snapped = cut_snapped(points, faces, keep, middle_x, cut_half(points[:, 1], top, hem, shares, gaps_m, collar,
                                                                  drape, finish))
    placing = np.load(matrix)["matrix"] if matrix is not None else np.eye(4)
    mesh.vertices = trimesh.transform_points(snapped, np.linalg.inv(placing))
    mesh.update_faces(keep)
    mesh.remove_unreferenced_vertices()
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    found = {"middle_x_m": round(middle_x, 4), "faces_cut": int((~keep).sum()), "faces_kept": int(keep.sum()),
             "collar_base_m": round(collar, 4), "points_snapped": int(np.any(snapped != points, axis=1).sum()),
             "cut_cm_at_share": {f"{share:.1f}": round(float(cut_half(top - share * (top - hem), top, hem, shares,
                                                                      gaps_m, collar, drape, finish)) * 200, 1)
                                 for share in np.linspace(0.0, 1.0, 11)},
             "gap_cm_at_share": {f"{share:.1f}": round(float(np.interp(share, shares, gaps)) / float(px_per_m) * 100,
                                                       1) for share in np.linspace(0.0, 1.0, 11)},
             "photo_rows": int(len(gaps)), "photo_px_per_m": round(px_per_m, 1),
             "drape": [float(value) for value in drape], "finish_m": round(float(finish), 4)}
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def quilted(glb, matrix, body_path, photo, mask_path, out):
    """`quilt` (module docstring): the photo's stitch lines across the body (`photo_stitches`) as heights on the whole
    model's front (its top to its hem at its centre front, `front_line`), written as json."""
    from PIL import Image
    body = np.load(body_path)
    skin = layered.pictured_pose(body)[0]
    names = [str(bone) for bone in body["names"]]
    skin_regions = labelled(skin, skin, body["weights"], names)
    middle_x = float(np.median(skin[np.isin(skin_regions, [REGIONS.index("torso_front"),
                                                            REGIONS.index("torso_back")]), 0]))
    lightness = np.asarray(Image.open(photo).convert("L"), float)
    shares = photo_stitches(lightness, np.asarray(Image.open(mask_path).convert("L")) > 127)
    top, hem = front_line(model_of(glb, matrix)[0], headless(skin, body["weights"], names), middle_x)[2:]
    found = {"shares": [round(float(share), 4) for share in shares],
             "lines_m": [round(float(top - share * (top - hem)), 4) for share in shares],
             "top_m": round(float(top), 4), "hem_m": round(float(hem), 4)}
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def broad_shade(paint, sigma=SHADE_SIGMA_PX):
    """The paint's broad light and dark (its fading and creases, never its colour): its linear luminance blurred over
    `sigma` texels over its median, clipped to SHADE_RANGE (TRELLIS.2's paint is a blurred print with no weave, #223
    bind, owner: "not jean material"; the cloth's colour and weave are the library denim's)."""
    from scipy.ndimage import gaussian_filter
    linear = np.where(paint <= 0.04045, paint / 12.92, ((paint + 0.055) / 1.055) ** 2.4)
    luminance = gaussian_filter(linear @ np.array([0.2126, 0.7152, 0.0722]), sigma)
    return np.clip(luminance / max(float(np.median(luminance)), 1e-6), *SHADE_RANGE)


def saved_shade(shade, path):
    """The shade (a factor, at most 2) as a grey PNG of half its value."""
    from PIL import Image
    Image.fromarray(np.round(np.clip(shade / 2.0, 0.0, 1.0) * 255).astype(np.uint8), "L").save(path)


def masked_pixels(picture, mask):
    """A picture's pixels (sRGB 0..1) under its `mask` (a grey or alpha picture, over half)."""
    from PIL import Image
    shade = Image.open(mask)
    shade = shade.getchannel("A") if shade.mode == "RGBA" else shade.convert("L")
    return np.asarray(Image.open(picture).convert("RGB"), float)[np.asarray(shade) > 127] / 255.0


def diffuse(pixels, top=DIFFUSE_TOP, grey=HIGHLIGHT_GREY):
    """A glossy garment's diffuse pixels (sRGB 0..1): its specular highlights left out, every pixel over its `top`
    lightness centile and every bright greyed one (over the median lightness, its chroma under `grey` of the median's):
    a highlight is the light's colour, not the cloth's."""
    from skimage.color import rgb2lab
    lab = rgb2lab(pixels[None])[0]
    lightness, chroma = lab[:, 0], np.hypot(lab[:, 1], lab[:, 2])
    highlight = (lightness > np.percentile(lightness, top)) | (
        (lightness > np.median(lightness)) & (chroma < grey * np.median(chroma)))
    return pixels[~highlight]


def lab_medians(pixels):
    """Pixels' (sRGB 0..1) CIELAB medians: lightness, chroma, hue (radians, off the medians of a and b)."""
    from skimage.color import rgb2lab
    lab = rgb2lab(pixels[None])[0]
    return np.array([np.median(lab[:, 0]), np.median(np.hypot(lab[:, 1], lab[:, 2])),
                     np.arctan2(np.median(lab[:, 2]), np.median(lab[:, 1]))])


def through_render(pixels, drawn, seen):
    """The photo's `pixels` (sRGB 0..1) moved by what the render did to the colour it was given: `drawn` the medians
    (`lab_medians`) of the tile it drew, `seen` those of its diffuse pixels. Lightness shifted by what the render added,
    chroma scaled by what it kept, hue turned back by its turn, so the tile toned to them draws as the photo's colour
    (its gloss adds the sky's grey over the whole shell; a puffer toned to its photo at chroma 8.2 drew 5.2)."""
    from skimage.color import lab2rgb, rgb2lab
    lab = rgb2lab(pixels[None])[0]
    chroma = np.hypot(lab[:, 1], lab[:, 2]) * drawn[1] / max(seen[1], 1e-6)
    hue = np.arctan2(lab[:, 2], lab[:, 1]) + np.angle(np.exp(1j * (drawn[2] - seen[2])))
    moved = np.stack([lab[:, 0] + drawn[0] - seen[0], chroma * np.cos(hue), chroma * np.sin(hue)], axis=1)
    return np.clip(lab2rgb(moved[None])[0], 0.0, 1.0)


def fabric_toned(photo, mask, out, surface, toned_name, render=None):
    """The library fabric `surface`'s tile drawn by fabrics.py under <out>/<surface> and its colour toned onto the
    photo's garment (its `mask`'s pixels; a GLOSSY fabric's diffuse ones alone) in CIELAB under <out>/<toned_name>
    (worn.toned_paint, the tile's own spread kept); given `render` (<picture> <its mask> <the tone folder it drew>), the
    photo's colour carried through what that render did to the tone it drew (`through_render`): the toning's
    record."""
    from PIL import Image
    from tools.characters.garments import fabrics
    (out / surface).mkdir(parents=True, exist_ok=True)
    fabrics.fabric_written(out / surface, surface, fabrics.FABRICS[surface])
    tile = np.asarray(Image.open(out / surface / "colour.png").convert("RGB"), float) / 255.0
    pixels = masked_pixels(photo, mask)
    glossy = surface in GLOSSY
    if glossy:
        pixels = diffuse(pixels)
    record = {"photo_read": [round(float(value), 1) for value in lab_medians(pixels) * [1, 1, 180 / np.pi]]}
    if render is not None:
        picture, picture_mask, drawn_tone = render
        seen = masked_pixels(picture, picture_mask)
        seen = lab_medians(diffuse(seen) if glossy else seen)
        drawn = lab_medians(np.asarray(Image.open(pathlib.Path(drawn_tone) / "colour.png").convert("RGB"),
                                       float).reshape(-1, 3) / 255.0)
        pixels = through_render(pixels, drawn, seen)
        record["render_drawn"] = [round(float(value), 1) for value in drawn * [1, 1, 180 / np.pi]]
        record["render_seen"] = [round(float(value), 1) for value in seen * [1, 1, 180 / np.pi]]
    toned, stats = worn.toned_paint(tile.reshape(-1, 3), np.ones(tile.shape[0] * tile.shape[1], bool), pixels,
                                    most=1.0)
    stats = {**record, **stats}
    own = out / toned_name
    own.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.round(np.clip(toned.reshape(tile.shape), 0.0, 1.0) * 255).astype(np.uint8), "RGB").save(
        own / "colour.png")
    for kept in ("normal.png", "orm.png", "surface.json", "material.usda"):
        (own / kept).write_bytes((out / surface / kept).read_bytes())
    (own / "toned.json").write_text(json.dumps(stats, indent=1, default=float))
    print(json.dumps(stats, default=float), flush=True)
    return stats


def far_tile(linear, tile_m, box=FAR_BOX_M):
    """The tile's linear colour averaged over `box` squares, wrapping round it (a camera's pixel there: the twill's
    diagonal and the slubs' streaks kept, nothing finer)."""
    from scipy.ndimage import uniform_filter
    pixels = max(int(round(box / tile_m * linear.shape[0])), 1)
    return np.stack([uniform_filter(linear[..., channel], pixels, mode="wrap") for channel in range(3)], axis=-1)


def far_written(folder, box=FAR_BOX_M):
    """<folder>/colour_far.png: the tile (<folder>/colour.png) as seen from where its twill is finer than a pixel
    (`far_tile` over `box`: the photo's own pixel for a fitted denim, so the far tile holds what the fit read)."""
    from PIL import Image
    from tools.characters.garments import fabrics
    tile_m = float(json.loads((folder / "surface.json").read_text())["tile_m"])
    coded = np.asarray(Image.open(folder / "colour.png").convert("RGB"), float) / 255.0
    linear = np.where(coded <= 0.04045, coded / 12.92, ((coded + 0.055) / 1.055) ** 2.4)
    Image.fromarray(np.round(np.clip(fabrics.encoded(far_tile(linear, tile_m, box)), 0.0, 1.0) * 255).astype(
        np.uint8), "RGB").save(folder / "colour_far.png")


def denim_spec(fitted):
    """The library denim's spec with a person's fitted settings in place (`fitted`: denim_fit's record, its
    `denim_indigo_twill` entry's `spec` and `px_per_m`): (spec, the photo's pixel in metres)."""
    from tools.characters.garments import fabrics
    entry = json.loads(pathlib.Path(fitted).read_text())["denim_indigo_twill"]
    spec = {**fabrics.DENIM, **{key: tuple(value) if isinstance(value, list) else value
                                for key, value in entry["spec"].items()}}
    return spec, 1.0 / float(entry["px_per_m"])


def denim(fitted, out):
    """`denim` (module docstring): the library denim drawn at a person's fitted settings (`denim_spec`, denim_fit.py)
    under <out>/denim_toned (the folder the render reads) with its far tile over the photo's pixel (`far_written`),
    the library's own under <out>/denim_indigo_twill, and its hem, seam and construction marks drawn by fabrics.py
    (MARK_MM), their thread the photo's (`thread_marks`)."""
    from tools.characters.garments import fabrics
    spec, pixel = denim_spec(fitted)
    library = fabrics.FABRICS["denim_indigo_twill"]
    for name, fabric in (("denim_indigo_twill", library), ("denim_toned", {**library, "spec": spec})):
        (out / name).mkdir(parents=True, exist_ok=True)
        fabrics.fabric_written(out / name, "denim_indigo_twill", fabric)
    far_written(out / "denim_toned", pixel)
    for mark, entry in thread_marks(("hem_jeans_gold", "topstitch_jeans_gold", *MARK_MM)).items():
        (out / mark).mkdir(parents=True, exist_ok=True)
        fabrics.mark_written(out / mark, mark, entry)


def trims(out, names=ZIP_MARKS):
    """`trims` (module docstring): the library's zip marks `names` (fabrics.MARKS) drawn by fabrics.py under
    <out>/<name>."""
    from tools.characters.garments import fabrics
    for name in names:
        (out / name).mkdir(parents=True, exist_ok=True)
        fabrics.mark_written(out / name, name, fabrics.MARKS[name])


def thread_marks(names, thread=THREAD):
    """The library marks `names` (fabrics.MARKS entries) with their thread drawn in `thread` where their maker takes a
    colour (the stitches; a button's or rivet's metal stays the library's): {name: entry}."""
    import functools
    import inspect
    from tools.characters.garments import fabrics
    made = {}
    for name in names:
        title, drawn, *rest = fabrics.MARKS[name]
        if "colour" in inspect.signature(drawn).parameters:
            drawn = functools.partial(drawn, colour=thread)
        made[name] = (title, drawn, *rest)
    return made


def main():
    given = sys.argv[1:]
    unders = []
    drawn = []
    rules, shoes = (), None
    if given and given[0] == "draw":
        given, unders = worn_under_of(given)
        given, drawn = drawn_words_of(given)
        given, rules = rules_of(given)
        given, zipped = bare_of(given)
        given, shoes = shoes_word_of(given)
    if 6 <= len(given) <= 9 and given[0] == "draw":
        return draw(given[1], given[2], given[3], given[4], pathlib.Path(given[5]), *given[6:], worn_under=unders,
                    drawn_under=drawn, rules=rules, zipped=zipped, shoes=shoes)
    if len(given) == 4 and given[0] == "join":
        return joined(given[1], given[2], int(given[3]))
    if len(given) == 3 and given[0] == "denim":
        return denim(given[1], pathlib.Path(given[2]))
    if len(given) in (6, 9) and given[0] == "tone" and given[4] in TONED:
        return fabric_toned(given[1], given[2], pathlib.Path(given[3]), given[4], given[5], given[6:] or None)
    if len(given) == 2 and given[0] == "trims":
        return trims(pathlib.Path(given[1]))
    if given and given[0] == "open":
        given, opening = open_words_of(given)
        if len(given) == 7:
            return opened(*given[1:], **opening)
    if len(given) == 7 and given[0] == "quilt":
        return quilted(*given[1:])
    if len(given) == 4 and given[0] == "neck":
        return necked(*given[1:])
    if len(given) in (5, 6) and given[0] == "seat":
        return seated(*given[1:])
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
