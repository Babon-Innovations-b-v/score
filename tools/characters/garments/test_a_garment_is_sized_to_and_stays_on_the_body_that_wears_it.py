"""A garment is sized to the body that wears it and stays where its pattern seats it: measure.py reads GarmentCode's
measurements off a body's own surface (girths at their levels, the arm's length and angle, the shoulders' width, the
neck's base) and carries the rest from GarmentCode's mean body by the girth each follows or by the height; seated.py
fails a garment sewn off centre, a shoulder seam sliding off its shoulder, a neckline dropping, the body standing out
through the cloth that covers it, cloth torn (part of it left behind as the body walks on, or hanging off the rest
from when it was sewn), or a garment under it out
through it (the toy torso worn as a garment under the tee), and passes one that sways with the body;
shaped.py gives a body another build (wider and taller as its
shape model and height say) and turns its arms out of a wider torso, the least it needs, refusing one past its most;
bands.py cuts a band out of a garment's cloth along its edges, a set height over its hem; details.py lays a garment's
construction marks on its cloth (a seam's mark on one panel's side and its other side's on the other, an edge's along
each open edge, a plain seam left bare, a patch at its anchor), each a hair's breadth outside the cloth's drawn face; inside/laying.py lays a box mesh's points that stand inside the
body out of it (in a thigh, and between two thighs that cross each other) and leaves one with no way out inside, for
the drape to refuse, moves trouser legs laid as GarmentCode lays them (wide of the legs) across over the legs, short of
the crotch's middle, and leaves a sleeve cap's sheet laid through a torso panel out of self contact against it;
inside/laying.py lifts the skin under sewn cloth to stand clear outside it (where an outer layer is sewn alone), two
thighs that face each other only to the middle between them, and leaves the bare skin; inside/laying.py puts back an
outer layer's points its lay takes through the cloth under it, and counts its crossings with that cloth only where
neither crosses itself (a toy coat strip through a toy shirt, the shirt's sleeve or the coat's own sheet through it); inside/laying.py rests a seam's triangle laid 15 times its panel as laid when sewing starts
and at its flat panel (as Newton's builder rests a triangle) when it ends, so float32 reads its area as the seam
closes, and a laid sliver at its flat panel throughout. Each row is a toy body of
tubes measured, and a toy tee (torso, shoulders, a collar band, sleeve panels between the side and shoulder seams)
worn on a toy torso one way, or the toy body reshaped or its arms cleared.

Breaks that turn it red (each applied once, seen red, reverted), in measure.py: a girth taken off another band than its
own (the bust's off the waist's levels, the hips' with the hands in the cut), a girth not the tape's (the cut's points
summed rather than its hull's perimeter), the wrist read off the upper arm, the arm's angle taken against the vertical,
the knee's girth read off the thigh's band or the calf's off the knee's, a length left in metres, the front's length over the bust left unread (carried by the height), an unread measurement
carried by the height where it follows a girth, or a read one overwritten by the mean body's. In seated.py: the side
seam taken for the shoulder seam (the lower chain), the neckline's fall read off its points at the clip's first frame
rather than their places on the moving skin, the body's outward normal not turning the cloth's (a covered point under
inward-wound cloth read as out), or a seam's place on the shoulder judged by its distance off the skin alone (a seam
slid down the arm's side in the turn, lying on the skin, read as seated); a garment under another judged by its winding
point by point or not at all (a garment wound inward read as through), against its sewn shape rather than its frames, or
never failed; torn edges never failed, or judged against the sewn cloth rather than the cut. In shaped.py: the arms turned in rather than out, an arm point read sunk
outside the torso, the
armpit's fold counted or every arm point left out, a shape's standard deviations not scaling its direction, the height
not set, or the joints left unscaled with the skin. In bands.py: the triangles taken whole by their middles (not cut on
the band's edges), or a cut's point made once per panel rather than once per seam point (the cloth opened along its
seams). In details.py: a seam taken for an open edge (two panels sharing box points not matched), a plain seam marked,
a strip laid outside its panel (its inward normal not turned), the lift not past the thickness on outward-wound cloth,
or a patch's side taken towards the body's middle, a dart (a panel sewn to itself) taken for an open edge, a "middle" patch's level read at the panel's top, a neck's rib stopped at its ends, or a neckline's edge at its unlabelled centre corner taken for a hem. In inside/laying.py: no point inside put out (each moved straight off
its nearest skin), no way out along the axes for a point the first step leaves inside, that step's points not looked
at again, or a point the layer's reach moves into a fold of the skin kept there; a seam's triangle rested at its flat
panel from the start (its float32 area ratio lost as the seam is crushed), a rest's corner 2 put the other way along
its first edge or its shape transposed (not Newton's), the share not reaching the flat panel, or a laid sliver kept as
its start; trouser legs not moved over the legs, moved the other way, or moved in past the crotch's gap; a crossing's points not left out against the triangle it passes through, its edge not against that
triangle's edges, or an edge sharing a corner with a triangle taken for one through it (cloth that crosses nothing
leaving its own neighbours out of self contact); a waistband's top worn where the skin is nearest it (off its level
on a body that narrows above the hips), its side seams' tops not held (the ring open at the seams), each point worn
where its own level way in meets the skin, spaced by count rather than by its cut, or run the other way round her (left
and right swapped), or a side seam closed by the point under its top; the skin an outer layer is sewn alone on not
past the cloth under it by its clear, moved in rather than out, or moved where no cloth lies, or lifted in full where two
thighs face (each through the other's, its room ahead not halved: seen red 2026-11-26), or the skin's room read for every
point at once (a hood's lift held 27 GB of point pairs, 2026-12-06) or looked for in a ball that misses its cone; an
outer layer's points the
lay takes through the cloth under it not put back, a crossing at cloth that crosses itself held (neither cloth's own
crossings, or only one's, looked at) or every crossing left out, or cloth that crosses nothing read as crossing itself
by its triangles sharing a corner (seen red 2026-11-26). In inside/laying.py for a worn run (#223 garment foundation): the floor read at the
lowest the body ever reaches or before the clip starts rather than where its planted foot stands, the drawn shoe's
faces not moved past the skin's points or a bare body changed, a sleeve read off one point's arm share rather than its
face's mean, or a layer's room read off the drawn depth where both garments carry a standoff, or kept on a side not
asked for; a layer's room left past its reach (a hood point put where the next look cannot see it) or cut on the
points without the widest face's room taken off, a room within the reach cut; a blown run's fastest points read off
their places rather than their moves, or slowest first; a blown run's edges read without the non-finite ones, or
its blown frame stepped again without the last whole state put back (seen red 2026-12-18, #223: b's w2); a worn run's
top sink (`laying.top_read`, `top_sunk`: the run
stops as "slid" on it, #223) read on heights alone (the skin's own sink counted as a slide), off every point rather
than the top part (the hem's fall counted), or against the skin nearest the rest rather than the settled points; a worn
run's held yoke (`laying.held_shift`, #223 12-19: b's jacket held 4.5 cm high on its Chest-carried tethers as his
shoulders dropped) lowered by its sinking weights' place alone rather than its difference from the trunk's, raised
where the shoulders rise, or a point with no sinking weights lowered (seen red 2026-12-19), or held where the trunk
carries it as the shoulders come forward or go back (a's tee pinched under her puffer's yoke tore along its armhole,
#223 12-19 afix); a worn run's cloth with no air
drag (VBD reads none: b's kicked jacket front flew on 15 cm off his trousers, #223 b11), or its drag added after the
solver's step that reads the forces (seen red 2026-12-19). A worn run's self contact left at Newton's default 2-ring filter (a
fold sharper than an edge closes through itself unseen, #223 fixself), or leaving out of it a pair near at rest that
does not cross, two garments' (a jacket through the hoodie under it, #223) or one garment's own (b's lapel edge and c's
waistband rim through their own cloth as the walk closed them, #223 fit);
a worn run's shape friction set to cloth on skin itself (VBD averages it with cloth on cloth, so wool's 0.75 reached the
skin as 0.73), or to cloth on cloth when the job names no cloth on skin wrongly, or a cloth on skin no shape gives
passed;
its rim edges left out of Newton's edge rows (`laying.contact_edges` returning the hinges alone: VBD's edge-edge
contact never sees a rim, and two rim edges of a's tee's hole under her arm passed through each other at walk frame 69,
#223 check25c), or a rim's missing far corner numbered from the garment's first particle rather than kept -1. In inside/pattern.py: a hood worn down left up, its neck edge folded with it, folded
stretched rather than kept to its panel's lengths, or folded at a slope that lays it in its garment's box (each seen red
2026-12-06, #223 outfit58); a waistband laid where
GarmentCode lays it rather than at the level it is cut for, moved up rather than down, its flat copies left behind its
points, or a garment with no worn top moved. In fabrics.py: a strip mark's pattern not a whole number of times in its
repeat (the rib's 1.6 mm ribs in 12 mm), or the denim's wear mottled across its tile, or a fabric's roughness range
and paint bump left out of its surface.json (`fabric_written` without them, seen red 2026-12-01, #223 wdress). In
__init__.py: a fabric's thickness read off another key than thickness_m, a row with no thickness_source taken, or a
figure out of its range (a thickness written in mm) taken; in data/physics/cloth.json, a row left without its sourced
thickness_m (each seen red 2026-12-01, #223 step 4), or a woven row's membrane outside a real woven swatch's measured
range (the twill row at Wang 2011's origin, young 609.6: the man's trousers stretched like rubber, seen red 2026-12-02,
#223 fixcloth), or a row left without its sourced damping_ratio and damping_period_s, or the damping time read as the
ratio over the damped frequency rather than twice it over the natural one (`damping_time` at zeta / omega_d, seen red
2026-12-19, #223 damp). In inside/laying.py: a waist ring's plane taken at the ring's mean height, not a centimetre
under each point as laid (#223 garm46). In inside/pattern.py for a photo read (#223 garm48): the rise read off the
top without the band taken off, the length as the hem's share of the leg rather than one less it, a leg's girth read
as its width across (not a tube's, pi times), the width let under GarmentCode's least, the flare read off the hem
without the thigh the width gives, a read outside GarmentCode's range taken, the leg cut to the front's hem resting
on the shoe rather than the lower back's, the waistband's top cut to the bare skin's girth under a garment laid out
over another (a's band worn 7% stretched over her tee rode up her waist, #223 garm56), a top's length from the floor
rather than the neck's base, a sleeve's girth from the armhole's depth without GarmentCode's 2.5 cm, or a sleeve's top
cut narrower than a sleeve worn under it laid its layers' gap out (a's open puffer over her tee, #223 garm48), a
Shirt's body cut less round than a top worn under it laid its layers' gap out (the hoodie man's flannel over his
hoodie, outfit58), or a
part left unread (hidden under another garment, or outside GarmentCode's range: the man's waistband under his hoodie,
c's thighs under her coat, outfit58) read anyway or given no value. In photo.py (outfit58): a sleeve read off the
lowest or longest piece of rows standing apart whatever its side (c's coat's fronts over its lining taken for her
sleeve, or a front read for a sleeve that never stands apart), its width off the whole half rather than its outermost run, a sleeve against the body read at all, or a
read's set paths taken out for keys it does not hold (seen red 2026-12-06). In inside/drape.py and inside/worn.py: a projection after the solver's step (the tether, a layer's
order, a hold, the belt) that moves a point's position and leaves its velocity, so VBD's next substep undoes it (the
four of them, seen red 2026-12-02, #223 fixturn); the tether moving a point's position after the step, past VBD's
contact, rather than aiming its velocity before it (the hoodie man's held jacket collar put through the hood lying over
it at walk frame 130: seen red 2026-12-13, #223); the tether holding a point within its length of its skinned
place alone, never its drop under it (a hold's tether is its start's distance from its rest and the slack, and a's
jeans' waistband sank 1.7 cm under its rest by it in the under run, her hems to the floor: break applied once, seen
red, reverted, 2026-12-20, #223 fjeans); a worn run's blow-up read off non-finite points only, or its
stretch multiple moved off five times the rest (b's under run at friction 0.001 ran on to 94 cm triangles as
unblown, #223 2026-12-17); a worn run's collider left unclosed (the drawn shoes joined into
the skin with their two-sided flaps, so Newton reads contact sides off pseudo-normals: seen red 2026-12-02, #223
fixcontact) or a shoe's piece with no volume taken for a hull (qhull refuses it: b's 3-point sliver stopped his
sheets, #223; again at its drawn points, read flat by numpy's rank's own tolerance, 12-19), or its collider's box read off the bind alone or off every shape's points (Newton culls a contact
outside it: c's calf swung back past it through her trousers and coat, seen red 2026-12-03, #223 fixcoat). In
inside/quilting.py (#223 garm51): a channel's loft drawn as a parabola rather than its circular arc, the shell laid in
toward the body rather than out, its lining's normals turned toward the body, or a hinge's second normal wound the other way from Newton's (each seen red
2026-12-05); a panel's outside read off its box mesh as laid rather than where its pattern places it (garm51: a's collar
fronts' shells held on the body's side of her lining). In measure.py: a photo's scale read off the head's top rather than the nose's tip (seen red 2026-12-05).
A worn garment's measures (measure.py, #223 fit): a girth taken at a level the garment's cut does not reach past
(`covered_girths` without its COVER_M test: a jacket ending at the hip read a hip girth off its hem's last ring), a
sleeve's end read along the arm from the wrist rather than past it (`sleeve_past` without the arm's length taken off),
or the chest level read at the shoulder joints (each seen red 2026-12-13).
"""
import json
import math
import pathlib
import tracemalloc

import numpy as np
import pytest

from tools.characters.garments import bands, details, fabrics, measure, seated, shaped
from tools.characters.garments.inside import laying

NAMES = ["Hips", "Spine2", "Chest", "Neck1", "LeftShoulder", "RightShoulder", "LeftArm", "RightArm", "LeftForeArm",
         "LeftHand", "RightForeArm", "RightHand", "LeftLeg", "LeftShin", "RightLeg", "RightShin", "LeftFoot",
         "RightFoot"]
SIDES = 48
ARM = math.radians(50.0)  # the arms' angle under the horizontal (not 45: its sine and cosine would agree)


def tube(centres, radii, axis, joint_of):
    """A ring of SIDES points round each centre (normal `axis`), joined ring to ring; each ring's joint."""
    axis = np.asarray(axis, dtype=float) / np.linalg.norm(axis)
    first = np.cross(axis, [0.0, 0.0, 1.0] if abs(axis[2]) < 0.9 else [1.0, 0.0, 0.0])
    first /= np.linalg.norm(first)
    second = np.cross(axis, first)
    angles = np.linspace(0.0, 2.0 * math.pi, SIDES, endpoint=False)
    points = np.concatenate([np.asarray(centre) + radius * (np.cos(angles)[:, None] * first + np.sin(angles)[:, None]
                                                            * second) for centre, radius in zip(centres, radii)])
    faces = []
    for ring in range(len(centres) - 1):
        for side in range(SIDES):
            here, there = ring * SIDES + side, ring * SIDES + (side + 1) % SIDES
            faces += [[here, there, here + SIDES], [there, there + SIDES, here + SIDES]]
    joints = np.repeat([joint_of(ring) for ring in range(len(centres))], SIDES)
    return points, np.asarray(faces), joints


def toy_body(scale):
    """A body of tubes, `scale` times the base size: a torso with a bust, a waist and hips, two legs (a thigh, a
    narrower knee, a calf and an ankle), two arms ARM down with a narrower wrist. Its measurements as built (cm and
    degrees)."""
    levels = np.linspace(0.80, 1.50, 57)
    profile = np.interp(levels, [0.80, 0.90, 0.97, 1.05, 1.25, 1.50], [0.13, 0.15, 0.12, 0.11, 0.14, 0.10])
    pieces = [tube([[0.0, level, 0.0] for level in levels], profile, [0, 1, 0],
                   lambda ring: "Hips" if levels[ring] < 1.0 else "Spine2" if levels[ring] < 1.15 else "Chest")]
    for side in (1.0, -1.0):
        prefix = "Left" if side > 0 else "Right"
        legs = np.linspace(0.0, 0.85, 35)
        legs_r = np.interp(legs, [0.0, 0.10, 0.32, 0.45, 0.60, 0.85], [0.03, 0.03, 0.05, 0.045, 0.06, 0.06])
        pieces.append(tube([[side * 0.07, level, 0.0] for level in legs], legs_r, [0, 1, 0],
                           lambda ring, p=prefix, l=legs: f"{p}Leg" if l[ring] > 0.45 else f"{p}Shin"))
        direction = np.array([side * math.cos(ARM), -math.sin(ARM), 0.0])
        shares = np.linspace(0.0, 1.0, 41)
        radii = [0.025 if 0.75 <= share <= 0.97 else 0.04 for share in shares]
        pieces.append(tube([np.array([side * 0.2, 1.4, 0.0]) + direction * 0.5 * share for share in shares], radii,
                           direction, lambda ring, p=prefix, s=shares: f"{p}Arm" if s[ring] < 0.5 else f"{p}ForeArm"))
    points, faces, joints, offset = [], [], [], 0
    for piece_points, piece_faces, piece_joints in pieces:
        points.append(piece_points)
        faces.append(piece_faces + offset)
        joints.append(piece_joints)
        offset += len(piece_points)
    joints = np.concatenate(joints)
    weights = np.zeros((len(joints), len(NAMES)))
    weights[np.arange(len(joints)), [NAMES.index(name) for name in joints]] = 1.0
    places = {"Hips": (0, 0.95), "Spine2": (0, 1.10), "Chest": (0, 1.20), "Neck1": (0, 1.45),
              "LeftShoulder": (0.1, 1.42),
              "RightShoulder": (-0.1, 1.42), "LeftLeg": (0.07, 0.85), "RightLeg": (-0.07, 0.85),
              "LeftShin": (0.07, 0.45), "RightShin": (-0.07, 0.45), "LeftFoot": (0.07, 0.08),
              "RightFoot": (-0.07, 0.08)}
    bind = np.tile(np.eye(4), (len(NAMES), 1, 1))
    for name, (x, y) in places.items():
        bind[NAMES.index(name), :2, 3] = x, y
    for side, prefix in ((1.0, "Left"), (-1.0, "Right")):
        direction = np.array([side * math.cos(ARM), -math.sin(ARM), 0.0])
        for name, share in (("Arm", 0.0), ("ForeArm", 0.5), ("Hand", 1.0)):
            bind[NAMES.index(prefix + name), :3, 3] = np.array([side * 0.2, 1.4, 0.0]) + direction * 0.5 * share
    bind[:, :3, 3] *= scale
    built = {"height": 150.0, "head_l": 0.0, "bust": 2 * math.pi * 14.0, "waist": 2 * math.pi * 11.0,
             "hips": 2 * math.pi * 15.0, "leg_circ": 2 * math.pi * 6.0, "wrist": 2 * math.pi * 2.5, "arm_length": 50.0,
             "shoulder_w": 40.0, "arm_pose_angle": math.degrees(ARM), "waist_line": 45.0,
             # the front's profile from the waist (1.05 m, r 11 cm) over the bust (1.25, 14) to the neck (1.50, 10)
             "waist_over_bust_line": math.hypot(20.0, 3.0) + math.hypot(25.0, 4.0),
             "knee_circ": 2 * math.pi * 4.5, "knee_h": 45.0, "calf_circ": 2 * math.pi * 5.0, "calf_h": 32.0}
    built = {key: value * (scale if key != "arm_pose_angle" else 1.0) for key, value in built.items()}
    return np.concatenate(points) * scale, np.concatenate(faces), weights, bind, built


def revolved(profile, sides, turn):
    """A surface of revolution round y of (radius, height) rings, `sides` points a ring starting `turn` radians
    round, its triangles wound outward."""
    angles = turn + np.linspace(0.0, 2.0 * math.pi, sides, endpoint=False)
    points = np.concatenate([np.stack([radius * np.cos(angles), np.full(sides, height), radius * np.sin(angles)],
                                      axis=1) for radius, height in profile])
    faces = []
    for ring in range(len(profile) - 1):
        for side in range(sides):
            here, there = ring * sides + side, ring * sides + (side + 1) % sides
            faces += [[here, here + sides, there], [there, here + sides, there + sides]]
    return points, np.asarray(faces)


TORSO, NECK, CLOTH = 0.15, 0.06, 0.005  # m: the toy torso's and neck's radii, the cloth's distance off them
TOP, ARMHOLE = 0.5, 0.40  # m: the shoulders' height, the sleeve panels' lowest


def toy_torso():
    """A torso tube up to its shoulders, its shoulders closing in to a neck tube: 64 points a ring."""
    profile = ([(TORSO, height) for height in np.arange(0.0, TOP, 0.01)]
               + [(radius, TOP) for radius in np.arange(TORSO, NECK, -0.01)]
               + [(NECK, height) for height in np.arange(TOP, 0.62, 0.01)])
    return revolved(profile, 64, math.pi / 64.0)


def toy_tee():
    """A tee CLOTH off the toy torso, as pattern.py records a garment: its torso over the shoulders in four panels
    (left at +x, front at +z), a sleeve panel each side from ARMHOLE up, a collar band up the neck whose top ring
    is the neckline. (record, points, welded faces)."""
    top = TOP + CLOTH
    profile = ([(TORSO + CLOTH, height) for height in np.arange(0.105, top, 0.02)] + [(TORSO + CLOTH, top)]
               + [(radius, top) for radius in np.arange(TORSO + CLOTH - 0.02, NECK + CLOTH, -0.02)]
               + [(NECK + CLOTH, top)] + [(NECK + CLOTH, height) for height in (0.525, 0.545, 0.565)])
    points, faces = revolved(profile, 32, 0.0)
    faces = faces[:, ::-1]  # wound inward, as a GarmentCode panel may be
    middle = points[faces].mean(axis=1)
    names = ["right_btorso", "right_ftorso", "left_btorso", "left_ftorso", "right_sleeve", "left_sleeve", "collar"]
    panel = 2 * (middle[:, 0] > 0) + (middle[:, 2] > 0)
    sleeve = (middle[:, 1] > ARMHOLE) & (middle[:, 1] < top) & (np.abs(middle[:, 2]) < 0.05)
    panel[sleeve] = 4 + (middle[sleeve, 0] > 0)
    panel[middle[:, 1] > top + 0.001] = 6
    copies, box, panel_of, copied = [], [], [], np.zeros_like(faces)
    for number in range(len(names)):
        mine = np.flatnonzero(panel == number)
        used = np.unique(faces[mine])
        local = {int(point): len(box) + index for index, point in enumerate(used)}
        copied[mine] = np.vectorize(local.get)(faces[mine])
        box.extend(used)
        panel_of.extend([number] * len(used))
    neckline = np.flatnonzero(np.isclose(points[:, 1], 0.565))
    record = {"points": points * 100.0, "box": np.asarray(box), "panel": np.asarray(panel_of),
              "panel_names": np.asarray(names), "faces": copied, "flat": points[np.asarray(box)] * 100.0,
              "label/right_collar": neckline[points[neckline, 0] <= 0.0],
              "label/left_collar": neckline[points[neckline, 0] > 0.0]}
    return record, points, faces


FRAMES = 6


def worn(wear, body, cloth, record, scale):
    """The toy tee's sewn points and the torso and tee over FRAMES frames as `wear` wears them: both swaying and
    walking forward and down a stair together, and from the middle frame on what the wear breaks."""
    sewn = cloth.copy()
    shoulders = np.isclose(cloth[:, 1], (TOP + CLOTH) * scale) & np.isclose(cloth[:, 2], 0.0, atol=1e-9)
    seams = {"left": np.flatnonzero(shoulders & (cloth[:, 0] > 0.0))}
    if wear == "sewn off centre":
        sewn[seams["left"], 0] += 0.04  # the seams' middle 2 cm to the left
    moves = [np.array([0.02 * math.sin(frame), -0.08 * frame / FRAMES, 0.03 * frame]) for frame in range(FRAMES)]
    bodies, cloths = np.array([body + move for move in moves]), np.array([sewn + move for move in moves])
    later = slice(FRAMES // 2, None)
    if wear == "slid off the left shoulder":
        cloths[later, seams["left"], 0] += 0.04
    if wear == "slid down the left arm in the turn":
        # from frame 0 on the torso's side under the shoulder, a centimetre apart down it
        down = np.array([[TORSO + CLOTH, TOP - 0.03 - 0.01 * rank, 0.0] for rank in range(len(seams["left"]))])
        cloths[:, seams["left"]] = (down[None] + np.array(moves)[:, None]) * scale
    if wear == "a seam moved under its limit":
        cloths[later, seams["left"], 0] += 0.015
    if wear == "neckline dropped":
        for height, drop in ((0.565, 0.03), (0.545, 0.015)):
            ring = np.flatnonzero(np.isclose(cloth[:, 1], height))
            cloths[later, ring, 1] -= drop
    if wear == "torn into a flap":
        # from the middle frame the left side's lower half left behind where it was, the rest walking on
        flap = np.flatnonzero((cloth[:, 0] > 0.0) & (cloth[:, 1] < (TOP - 0.15) * scale))
        cloths[later, flap] = sewn[flap] + moves[FRAMES // 2]
    if wear == "torn as it was sewn":
        # the left side's lower half sewn 10 cm low, hanging off the rest from the start and worn on with it
        flap = np.flatnonzero((cloth[:, 0] > 0.0) & (cloth[:, 1] < (TOP - 0.15) * scale))
        sewn[flap, 1] -= 0.1
        cloths = np.array([sewn + move for move in moves])
    if wear == "body out through the cloth":
        belly = np.flatnonzero((body[:, 1] > 0.2) & (body[:, 1] < 0.3) & (body[:, 2] > 0.1))
        bodies[later][:, belly] += np.stack([body[belly, 0], np.zeros(len(belly)), body[belly, 2]], axis=1) * (
            0.009 / TORSO)
    return sewn, cloths, bodies


PARENTS = [-1, 0, 1, 2, 2, 2, 4, 5, 6, 8, 7, 10, 0, 12, 0, 14, 13, 15]  # NAMES' parents


def widened(points, weights, share):
    """The toy body with its torso (Hips, Spine2, Chest) `share` times as wide and deep."""
    torso = np.isin(np.asarray(weights).argmax(axis=1), [NAMES.index(name) for name in ("Hips", "Spine2", "Chest")])
    found = np.array(points, dtype=float)
    found[torso] *= [share, 1.0, share]
    return found


def toy_clip(bind, inward):
    """Three frames of the toy body with both upper arms turned `inward` degrees further down than at the bind."""
    from scipy.spatial.transform import Rotation
    local = np.array([bind[joint] if parent < 0 else np.linalg.inv(bind[parent]) @ bind[joint]
                      for joint, parent in enumerate(PARENTS)])
    clip = np.repeat(local[None], 3, axis=0)
    for name, side in (("LeftArm", 1.0), ("RightArm", -1.0)):
        clip[:, NAMES.index(name), :3, :3] = Rotation.from_rotvec([0.0, 0.0, -side * math.radians(inward)]).as_matrix()
    return clip


def arms_turned_out(scale, wear):
    """shaped.arms_cleared on the toy body for a `wear` of ARMS: (torso widening, arms turned in) -> the degrees
    the arms are turned out, or None when they cannot be cleared."""
    points, faces, weights, bind, _ = toy_body(scale)
    share, inward = ARMS[wear]
    try:
        return shaped.arms_cleared(bind, widened(points, weights, share), faces, weights, NAMES, np.array(PARENTS),
                                   toy_clip(bind, inward))[3]
    except ValueError:
        return None


# Rows of shaped.py (a body given another build): the torso's widening and the arms' turn in on the clip.
ARMS = {"arms clear of a mean torso": (1.0, 25.0), "arms sunk in a wide torso": (1.6, 25.0),
        "arms sunk past the most turn": (2.0, 25.0)}


def toy_built(scale):
    """shaped.built on the toy body as its own shape model, one direction widening the torso a twentieth, given two
    standard deviations of it and a height of 1.8 m: (its torso girth over the toy's, its height in m)."""
    points, faces, weights, bind, _ = toy_body(scale)
    shapes = {"mean": points, "faces": faces, "directions": (widened(points, weights, 1.1) - points)[None] / 2.0}
    build = {"bind": bind, "source_points": points, "points": points, "weights": weights}
    found = shaped.built(build, weights, PARENTS, {"shape": {"0": 2.0}, "height_m": 1.8}, shapes)
    assert "points" not in found and "weights" not in found
    measured = measure.measured(found["source_points"], faces, weights, NAMES, found["bind"])
    girth = measured["waist"] / measure.measured(points, faces, weights, NAMES, bind)["waist"]
    return girth * float(scale) / (1.8 / (points[:, 1].max() - points[:, 1].min())), measured["height"] / 100.0


def taped(scale, width):
    """The toy tee's torso cut along a band `width` tall 3 cm over its hem (bands.cut): how far the band's triangles
    and the rest stray from their sides of its edges (m, 0 when the cut is clean), refused when the band's area is
    not its girth times its width or the cut opened the cloth."""
    record, cloth, _ = toy_tee()
    sewn = cloth * scale
    banded = bands.cut(record, sewn, {"width_m": width, "torso_m": [0.03], "sleeve_m": []})
    points = bands.frames_with(sewn[None], banded["made"], banded["weights"])[0]
    corners = points[banded["faces"]]
    above = corners[:, :, 1] - sewn[:, 1].min()
    within = np.minimum(above - 0.03, 0.03 + width - above)  # a corner's depth inside the band, negative out of it
    torso = above.max(axis=1) < TOP * scale - sewn[:, 1].min()  # the triangles under the shoulders' turn
    stray = max(0.0, -within[banded["banded"]].min(), within[~banded["banded"] & torso].max())
    areas = 0.5 * np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
    girth = 2.0 * math.pi * (TORSO + CLOTH) * scale
    assert areas[banded["banded"]].sum() == pytest.approx(girth * width, rel=0.02)
    welded = np.asarray(record["box"])[record["faces"]]
    assert len(seated.open_edge_points(banded["faces"])) == len(seated.open_edge_points(welded))
    return stray


def toy_sheet():
    """Two 20 x 30 cm flat panels side by side on the plane z = 0.1 m (front, +z out), sharing their middle edge
    (x = 0) at the body's middle, as pattern.py records them: the right panel at -x, the left at +x."""
    grid = np.arange(0.0, 21.0, 2.0), np.arange(0.0, 31.0, 2.0)
    copies, flat, box, panel_of, faces, places = [], [], [], [], [], {}
    for number, sign in ((0, -1.0), (1, 1.0)):
        start = len(copies)
        for row, height in enumerate(grid[1]):
            for column, across in enumerate(grid[0]):
                key = (round(sign * across, 3), height)
                places.setdefault(key, len(places))
                copies.append([sign * across, height, 10.0])
                flat.append([sign * across, height])
                box.append(places[key])
                panel_of.append(number)
        width = len(grid[0])
        for row in range(len(grid[1]) - 1):
            for column in range(width - 1):
                corner = start + row * width + column
                quad = [corner, corner + 1, corner + width + 1, corner + width]
                if sign < 0:
                    quad = quad[::-1]
                faces += [[quad[0], quad[1], quad[2]], [quad[0], quad[2], quad[3]]]
    points = np.zeros((len(places), 3))
    for (across, height), index in places.items():
        points[index] = [across / 100.0, height / 100.0, 0.1]
    record = {"copies": np.asarray(copies), "flat": np.asarray(flat), "box": np.asarray(box),
              "panel": np.asarray(panel_of), "panel_names": np.asarray(["right", "left"]), "faces": np.asarray(faces)}
    return record, points


def necklines():
    """The toy sheet with the top edge's points from 2 to 18 cm out labelled a collar's, its corners not (as GarmentCode
    labels a tee's front neckline, its centre front corner left out): how many of each panel's open edges details.py
    takes for the neck."""
    record, _ = toy_sheet()
    box, flat = np.asarray(record["box"]), np.asarray(record["flat"])
    top = np.unique(box[(flat[:, 1] == 30.0) & (np.abs(flat[:, 0]) >= 2.0) & (np.abs(flat[:, 0]) <= 18.0)])
    record = {**record, "label/right_collar": top[top < 0], "label/left_collar": top}
    return [len(groups.get("neck", [])) for _, groups in sorted(details.classified(
        record, details.panel_edges(record)).items())]


def marked(library, plain):
    """The toy sheet's marks (a 6 mm seam mark, a 10 mm edge mark, a 4 x 2 cm patch 5 cm towards the left panel's
    side and 5 cm down from its top inner corner): each mark's triangle count, the farthest any point lies off the
    sheet less the lift, and the patch's middle (cm)."""
    record, points = toy_sheet()
    sizes = {"seam": [0.012, 0.006], "edge": [0.012, 0.010], "patch": [0.04, 0.02]}
    for name, size in sizes.items():
        own = pathlib.Path(library) / "surface" / name / "1"
        own.mkdir(parents=True, exist_ok=True)
        (own / "surface.json").write_text(json.dumps({"size_m": size}))
    surface = {name: {"name": name, "address": f"surface/{name}@1"} for name in sizes}
    garment = {"details": {"seam": surface["seam"], "edge": surface["edge"],
                           "plain seams": [["right", "left"]] if plain else [],
                           "patches": [{"mark": surface["patch"], "panel": "left", "anchor": "top-centre",
                                        "across_cm": 5.0, "down_cm": 5.0}]}}
    body = points - [0.0, 0.0, 0.1]
    made = details.laid(record, garment, library, points[None], body, 0.003)
    laid, triangles, _, finish, surfaces = made
    names = [known["name"] for known in surfaces]
    counts = {name: int((finish == index).sum()) for index, name in enumerate(names)}
    sheet = record["faces"][0]
    normal = np.cross(*(points[record["box"][sheet[1:]]] - points[record["box"][sheet[0]]]))
    lift = details.CLEAR_M + (0.003 if normal[2] > 0 else 0.0)
    off = float(np.abs(laid[0][:, 2] - 0.1 - lift).max())
    past = float(max(np.abs(laid[0][:, 0]).max() - 0.2, -laid[0][:, 1].min(), laid[0][:, 1].max() - 0.3)) * 100.0
    patch = laid[0][triangles[finish == names.index("patch")].ravel()]
    return counts, off, past, (patch[:, :2].min(axis=0) + patch[:, :2].max(axis=0)) / 2.0 * 100.0


def darted(library):
    """The toy sheet as one panel sewn to itself down its middle (a dart: GarmentCode shapes Pants' waist with them),
    a 6 mm seam mark and a 10 mm edge mark given and no dart mark: each mark's triangle count."""
    record, points = toy_sheet()
    record = {**record, "panel": np.ones_like(record["panel"])}
    for name, size in {"seam": [0.012, 0.006], "edge": [0.012, 0.010]}.items():
        own = pathlib.Path(library) / "surface" / name / "1"
        own.mkdir(parents=True, exist_ok=True)
        (own / "surface.json").write_text(json.dumps({"size_m": size}))
    garment = {"details": {name: {"name": name, "address": f"surface/{name}@1"} for name in ("seam", "edge")}}
    _, _, _, finish, surfaces = details.laid(record, garment, library, points[None], points - [0.0, 0.0, 0.1], 0.003)
    return {known["name"]: int((finish == index).sum()) for index, known in enumerate(surfaces)}


def neck_ends():
    """The toy sheet's left panel's top edge (0 to 20 cm) as a neckline's rib strip, 1.9 cm wide: its flat points'
    least and most x (cm)."""
    record, _ = toy_sheet()
    flat, panel_of = np.asarray(record["flat"]), np.asarray(record["panel"])
    copies = np.flatnonzero((panel_of == 1) & (flat[:, 1] == 30.0))
    copies = copies[np.argsort(flat[copies, 0])]
    points = details.strip(record, 1, copies, [0.012, 0.019], 0.012, details.NECK_OVERRUN_CM)[0]
    return [float(points[:, 0].min()), float(points[:, 0].max())]


def middle_patch():
    """The middle (cm) of a 4 x 2 cm patch laid on the toy sheet's left panel (20 cm wide) at its width's middle 10 cm
    under its top, 2 cm towards its side."""
    record, points = toy_sheet()
    spec = {"panel": "left", "anchor": "middle", "across_cm": 2.0, "down_cm": 10.0}
    _, flat_points, _, _ = details.patch(record, ["right", "left"], spec, [0.04, 0.02])
    return (flat_points.min(axis=0) + flat_points.max(axis=0)) / 2.0


def toy_thighs(apart=0.1):
    """Two closed thighs, 6 cm round and `apart` (m) between their axes, at 10 cm overlapping 2 cm between them (as a
    SOMA body's touching thighs cross each other): (points, faces)."""
    points, faces = [], []
    for side in (1.0, -1.0):
        levels = np.linspace(0.0, 0.8, 17)
        ring_points, ring_faces, _ = tube([[side * apart / 2.0, level, 0.0] for level in levels], [0.06] * len(levels),
                                          [0, 1, 0], lambda ring: "Hips")
        ends = [len(ring_points), len(ring_points) + 1]
        ring_points = np.concatenate([ring_points, [[side * 0.05, 0.0, 0.0], [side * 0.05, 0.8, 0.0]]])
        last = (len(levels) - 1) * SIDES
        caps = [[ends[0], (side_ + 1) % SIDES, side_] for side_ in range(SIDES)]
        caps += [[ends[1], last + side_, last + (side_ + 1) % SIDES] for side_ in range(SIDES)]
        faces.append(np.concatenate([ring_faces, caps]) + sum(len(each) for each in points))
        points.append(ring_points)
    return np.concatenate(points), np.concatenate(faces)


def pants_laid(clear):
    """Toy pants points as GarmentCode's box mesh may lay them on another body (one 3 cm deep in a thigh, as her tee's
    sleeve fronts in her arms; one in the overlap between the thighs, as her jeans' front crotch curve above her crotch,
    the skin nearest it the other thigh's; one outside) laid 6 mm out with `clear`: how many stay inside the body."""
    skin, faces = toy_thighs()

    def inside(points):
        return np.abs(laying.winding(points, skin, faces)) > laying.INSIDE
    points = np.array([[0.08, 0.5, 0.0], [0.0, 0.5, 0.0], [0.0, 0.5, 0.2]])
    assert inside(points).tolist() == [True, True, False]
    laid = laying.laid_out(points, skin, 0.006, clear, inside)
    nearest = skin[np.linalg.norm(skin - points[2], axis=1).argmin()]
    assert np.linalg.norm(laid[2] - nearest) == pytest.approx(np.linalg.norm(points[2] - nearest) + 0.006)
    return int(inside(laid).sum())


def skin_worn_under(clear):
    """A toy thigh's skin (`toy_thighs`' left one) worn by cloth sewn 1 cm off it from 20 to 40 cm up
    (`laying.worn_skin`, `clear` past it): each skin point's distance off its axis well inside the cloth's span and
    well outside it, and the most a point moved."""
    points, faces = toy_thighs()
    keep = np.flatnonzero(points[:, 0] > 0.0)
    skin, faces = points[keep], np.searchsorted(keep, faces[np.isin(faces, keep).all(axis=1)])
    ring = skin[(skin[:, 1] >= 0.2) & (skin[:, 1] <= 0.4)]
    cloth = ring + np.concatenate([(ring[:, [0, 2]] - [0.05, 0.0]) / 0.06 * 0.01, np.zeros((len(ring), 1))],
                                  axis=1)[:, [0, 2, 1]]
    worn = laying.worn_skin(skin, faces, cloth, clear)
    off = np.linalg.norm(worn[:, [0, 2]] - [0.05, 0.0], axis=1)
    side = np.linalg.norm(skin[:, [0, 2]] - [0.05, 0.0], axis=1) > 0.059
    covered = side & (skin[:, 1] > 0.25) & (skin[:, 1] < 0.35)
    bare = side & ((skin[:, 1] < 0.15) | (skin[:, 1] > 0.45))
    return off[covered], off[bare], float(np.linalg.norm(worn - skin, axis=1).max())


def skins_worn_facing(gap):
    """Two toy thighs `gap` (m) apart, each worn by cloth sewn 1 cm off it from 20 to 40 cm up with 5 mm clear past it
    (`laying.worn_skin`): how far the left thigh's lifted skin stands past the middle between them (towards the right
    thigh) and the lift on its outer side."""
    points, faces = toy_thighs(0.12 + gap)
    middles = np.where(points[:, 0] > 0.0, 0.06 + gap / 2.0, -0.06 - gap / 2.0)
    band = (points[:, 1] >= 0.2) & (points[:, 1] <= 0.4)
    ring = points[band]
    out = np.stack([ring[:, 0] - middles[band], np.zeros(len(ring)), ring[:, 2]], axis=1)
    cloth = ring + out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9) * 0.01
    worn = laying.worn_skin(points, faces, cloth, 0.005)
    left = (points[:, 0] > 0.0) & (points[:, 1] > 0.25) & (points[:, 1] < 0.35)
    outer = left & (points[:, 0] > middles + 0.059)
    return float(-worn[left, 0].min()), float(np.median(worn[outer, 0] - points[outer, 0]))


def room_read_in_shares(most_pairs):
    """Two toy thighs 2 cm apart, each skin point's room ahead read out to 50 cm (a hood's lift, `laying.room_ahead`)
    `most_pairs` point pairs at a time: the most memory traced reading it (bytes) and the largest gap to each point's
    room found over every pair of skin points at once."""
    points, faces = toy_thighs(0.14)
    normals, reach = laying.skin_normals(points, faces), np.full(len(points), 0.5)
    tracemalloc.start()
    try:
        room = laying.room_ahead(points, normals, reach, most_pairs=most_pairs)
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    way = points[None, :, :] - points[:, None, :]
    along = np.einsum("ijk,ik->ij", way, normals)
    side = np.linalg.norm(way - along[:, :, None] * normals[:, None, :], axis=2)
    slope = math.tan(math.radians(laying.FACING_DEGREES))
    facing = ((np.linalg.norm(way, axis=2) <= 0.5) & (along > 0.0) & (side <= slope * along)
              & (normals @ normals.T < 0.0))
    every = np.where(facing, along, np.inf).min(axis=1)
    found = np.isfinite(every)
    assert np.array_equal(found, np.isfinite(room)) and found.any(), (found.sum(), np.isfinite(room).sum())
    return peak, float(np.abs(room[found] - every[found]).max())


def legs_laid(moved):
    """Toy trousers laid as GarmentCode lays them (each leg's front and back panels flat, 24 cm wide, from 6 cm off the
    crotch's middle outwards, a crotch point both legs hold) beside two toy legs 8 cm either side of the middle, 8 cm
    across, and `laying.over_legs` applied or not: (the share of each leg's width at its lowest level inside its laid
    cloth's, the least, the nearest a leg's point comes to the crotch's middle, the crotch point's move; m)."""
    columns, levels = np.linspace(0.06, 0.30, 13), np.arange(0.05, 0.76, 0.05)
    points, panel, names = [[0.0, 0.8, 0.0], [0.0, 0.8, 0.0]], [0, 2], ["pant_f_l", "pant_b_l", "pant_f_r", "pant_b_r"]
    for number, name in enumerate(names):
        side, depth = (1.0 if name.endswith("_l") else -1.0), (0.15 if "_f_" in name else -0.15)
        for level in levels:
            points.extend([side * column, level, depth] for column in columns)
            panel.extend([number] * len(columns))
    points = np.asarray(points)
    box = np.arange(len(points))
    box[1] = 0  # the crotch point held by the left and right front panels both
    record = {"panel_names": np.asarray(names), "box": box, "panel": np.asarray(panel)}
    turn = np.linspace(0.0, 2.0 * math.pi, 24, endpoint=False)
    skin = np.array([[side * 0.08 + 0.04 * math.cos(angle), level, 0.04 * math.sin(angle)]
                     for side in (1.0, -1.0) for level in np.arange(0.0, 0.8, 0.01) for angle in turn])
    legs, crotch = laying.leg_points(record)
    laid = points[np.unique(box)]
    index = {int(point): number for number, point in enumerate(np.unique(box))}
    legs = {side: np.array([index[int(point)] for point in mine]) for side, mine in legs.items()}
    crotch = np.array([index[int(point)] for point in crotch])
    after = laying.over_legs(laid, legs, crotch, skin) if moved else laid
    shares, nearest = [], []
    for side, mine in legs.items():
        low = mine[after[mine, 1] == after[mine, 1].min()]
        leg = skin[(np.abs(skin[:, 1] - 0.05) < 0.005) & (side * skin[:, 0] > 0.0), 0]
        inside = np.clip(leg, after[low, 0].min(), after[low, 0].max())
        shares.append(float(np.ptp(inside) / np.ptp(leg)))
        nearest.append(float(np.min(side * after[mine, 0])))
    return min(shares), min(nearest), float(np.linalg.norm(after[crotch] - laid[crotch]))


def builder_rest(corners):
    """Newton's builder's rest of triangles from their corners (add_triangles: the corners seen in the triangle's own
    frame, the first axis along corner 0 to 1): D's inverse per triangle."""
    first, second = corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    along = first / np.linalg.norm(first, axis=1, keepdims=True)
    normal = np.cross(first, second)
    up = np.cross(normal / np.linalg.norm(normal, axis=1, keepdims=True), along)
    frame = np.stack([along, up], axis=2)
    return np.linalg.inv(np.matmul(frame.transpose(0, 2, 1), np.stack([first, second], axis=2)))


def area_ratio_error(corners, rest):
    """How far Newton's float32 J_s squared (the area ratio's square, (f0.f0)(f1.f1) - (f0.f1)^2 of the deformation
    gradient's columns) is off its float64 value for triangles at `corners` resting at `rest`, relative to it."""
    found = []
    for kind in (np.float32, np.float64):
        edges = np.stack([corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]], axis=2).astype(kind)
        gradient = np.matmul(edges, rest.astype(kind))
        one, two = gradient[:, :, 0], gradient[:, :, 1]
        found.append(np.sum(one * one, axis=1) * np.sum(two * two, axis=1) - np.sum(one * two, axis=1) ** 2)
    return np.abs(found[0].astype(float) - found[1]) / found[1]


def seam_rested(wear):
    """A toy seam's triangle (a 1.3 cm panel triangle laid with its corner 1 20 cm across the body, as a back panel's
    triangle at a box mesh's shoulder) or a laid sliver, rested through its sewing (`laying.rest_lengths`): (the laid
    cloth's stretch at the start, its rest at the end against Newton's flat rest, float32's error on its area ratio
    with its corner 2 crushed to 0.4 mm along the long edge and 0.03 mm off it (woman_stair_modern's tee triangle 4609
    as it blew up) resting at the start and resting flat, the rest's area half way)."""
    flat = np.array([[[0.0, 0.0, 0.0], [0.013, 0.0, 0.0], [0.006, 0.011, 0.0]]])
    far = np.array([0.02, 0.2, 0.05])
    laid = np.array([[[0.0, 0.0, 0.0], far, [0.006, 0.011, 0.0]] if "seam" in wear
                     else [[0.0, 0.0, 0.0], [0.4, 0.0, 0.0], [0.2, 0.0001, 0.0]]])
    lengths = laying.edge_lengths(laid[0], [[0, 1, 2]]), laying.edge_lengths(flat[0], [[0, 1, 2]])
    start, _ = laying.rest_shapes(laying.rest_lengths(*lengths, 0.0))
    end, _ = laying.rest_shapes(laying.rest_lengths(*lengths, 1.0))
    _, half = laying.rest_shapes(laying.rest_lengths(*lengths, 0.5))
    gradient = np.matmul(np.stack([laid[:, 1] - laid[:, 0], laid[:, 2] - laid[:, 0]], axis=2), start)
    along = far / np.linalg.norm(far)
    off = np.cross(along, [1.0, 0.0, 0.0])
    crushed = laid.copy()
    crushed[0, 2] = 0.0004 * along + 0.00003 * off / np.linalg.norm(off)
    return (float(np.linalg.norm(gradient)), float(np.abs(end - builder_rest(flat)).max()),
            float(area_ratio_error(crushed, start)[0]), float(area_ratio_error(crushed, builder_rest(flat))[0]),
            float(half[0]))


def grid(columns, rows, corner, across, up):
    """A sheet of triangles: (columns + 1) x (rows + 1) points from `corner` along `across` and `up` (m a step)."""
    points = np.array([np.asarray(corner) + column * np.asarray(across) + row * np.asarray(up)
                       for row in range(rows + 1) for column in range(columns + 1)], dtype=float)
    faces = []
    for row in range(rows):
        for column in range(columns):
            here = row * (columns + 1) + column
            faces += [[here, here + 1, here + columns + 1], [here + 1, here + columns + 2, here + columns + 1]]
    return points, np.asarray(faces)


def sleeve_crossed(wear):
    """A toy torso panel (a 10 x 10 sheet of 1 cm triangles, bent as a back is round, so neighbouring triangles are not
    in one plane) and a sleeve cap's strip (3 mm wide, its edges 1 cm long) standing across it, poked through the
    middle of one of its triangles or a centimetre clear of it, as one cloth: its crossing filters
    (`laying.crossing_filters`, every edge a contact edge), the strip's edge through the torso, the torso triangles it
    may pass through and that edge's number."""
    torso, torso_faces = grid(10, 10, [0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0])
    torso[:, 2] = 2.0 * (torso[:, 0] - 0.05) ** 2
    sleeve, sleeve_faces = grid(1, 2, [0.0505, 0.052, -0.0105 if "through" in wear else 0.01],
                                [0.003, 0.0, 0.0], [0.0, 0.0, 0.01])
    points, triangles = np.concatenate([torso, sleeve]), np.concatenate([torso_faces, sleeve_faces + len(torso)])
    edges = laying.edges_of(triangles)
    points_to, edges_to = laying.crossing_filters(points, triangles, edges)
    # the strip's edge at x 5.05 cm from its second row (z -0.05 cm) to its third (z 0.95 cm) passes through the torso
    # between 5 and 6 cm, where no torso edge meets the strip
    lower, upper = len(torso) + 2, len(torso) + 4
    under = [number for number, face in enumerate(torso_faces)
             if (torso[face][:, :2] >= 0.0499).all() and (torso[face][:, :2] <= 0.0601).all()]
    crossing = int(np.flatnonzero((edges == sorted((lower, upper))).all(axis=1))[0])
    return points_to, edges_to, (lower, upper), under, crossing


def coat_kept_clear():
    """A toy coat (a 10 x 10 sheet of 1 cm triangles 1 cm over a toy shirt's) laid out along `normals` that point into
    the shirt at its middle row (an arm's and a torso's in the armpit) and away from it elsewhere
    (`laying.kept_clear`): the edge-triangle pairs it then crosses the shirt at, its points left moved (all but the
    middle row and the rows either side of it, each crossing edge's two points put back) and its middle row's points
    left moved."""
    shirt, shirt_faces = grid(10, 10, [0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0])
    coat, coat_faces = grid(10, 10, [0.0, 0.0, 0.01], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0])
    middle = np.abs(coat[:, 1] - 0.05) < 1e-9
    laid = coat + np.where(middle, -0.02, 0.005)[:, None] * [0.0, 0.0, 1.0]
    kept = laying.kept_clear(coat, laid, coat_faces, shirt, shirt_faces)
    pairs, _, _ = laying.crossings(kept, coat_faces, shirt, shirt_faces)
    moved = np.linalg.norm(kept - coat, axis=1) > 0.0
    return sum(map(len, pairs)), int(moved.sum()), int(moved[middle].sum())


def coat_held(wear):
    """A toy shirt (a 10 x 10 sheet of 1 cm triangles, a sleeve's strip through it at its middle when `wear` says the
    shirt crosses itself) and a toy coat's strip (3 mm wide, through the shirt's middle triangle, or through its corner
    one, bent, with a sheet of its own it passes through when `wear` says the coat crosses itself): the coat's points whose
    crossings with the shirt VBD's self contact would hold (`laying.held_crossings`, each cloth's `crossed_cloth`)."""
    shirt, shirt_faces = grid(10, 10, [0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0])
    if "shirt crosses itself" in wear:
        sleeve, sleeve_faces = grid(1, 2, [0.0505, 0.052, -0.0105], [0.003, 0.0, 0.0], [0.0, 0.0, 0.01])
        shirt, shirt_faces = np.concatenate([shirt, sleeve]), np.concatenate([shirt_faces, sleeve_faces + 121])
    corner = [0.004, 0.001, -0.0105] if "at the corner" in wear else [0.054, 0.051, -0.0105]
    coat, coat_faces = grid(1, 2, corner, [0.003, 0.0, 0.0], [0.0, 0.0, 0.01])
    coat[[3, 4], 1] += 0.001  # bent, so neighbouring triangles are not in one plane
    if "coat crosses itself" in wear:
        own, own_faces = grid(2, 2, [corner[0] - 0.005, corner[1] - 0.005, 0.005], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0])
        coat, coat_faces = np.concatenate([coat, own]), np.concatenate([coat_faces, own_faces + len(coat)])
    held = laying.held_crossings(coat, coat_faces, shirt, shirt_faces, laying.crossed_cloth(coat, coat_faces),
                                 laying.crossed_cloth(shirt, shirt_faces))
    return held.tolist()


def toy_band():
    """A toy waistband's box mesh as pattern.py records it: a front panel (+z) and a back panel, each 9 columns by 2
    rows, sewn at the side seams by their end columns' shared points, laid as GarmentCode's box mesh lays them (flat
    panels 8 cm off the toy body at 0.3 m high, the seams' points at the sides) and cut 6 cm a column at the front, 9
    at the back; `lower_interface` labels each panel's top edge without its seam corners, as GarmentCode does.
    (record, laid points in m)."""
    across = np.linspace(-0.2, 0.2, 9)
    laid = []
    for height in (0.3, 0.28):
        laid += [[-0.26, height, 0.0]] + [[x, height, 0.31] for x in across[1:-1]] + [[0.26, height, 0.0]]
    for height in (0.3, 0.28):
        laid += [[x, height, -0.31] for x in across[1:-1]]
    box, panel, copies, faces = [], [], [], []
    for number, step in enumerate((6.0, 9.0)):
        start = len(box)
        for row in range(2):
            for column in range(9):
                seam = column in (0, 8)
                box.append(row * 9 + column if number == 0 or seam else 18 + row * 7 + column - 1)
                panel.append(number)
                copies.append([column * step, -row * 2.0, 0.0])
        for column in range(8):
            here, below = start + column, start + 9 + column
            faces += [[here, below, here + 1], [here + 1, below, below + 1]]
    box = np.asarray(box)
    top = box[[number * 18 + column for number in range(2) for column in range(1, 8)]]
    record = {"box": box, "panel": np.asarray(panel), "faces": np.asarray(faces), "copies": np.asarray(copies),
              "label/lower_interface": top}
    return record, np.asarray(laid)


WIDER = 1.3  # the toy waist's x over its z


def waistband_worn():
    """The toy band's top ring (`toy_band`) worn by `laying.top_ring` and `laying.worn_places` on a body whose waist is
    WIDER across than deep and whose hips widen 4 cm in each 10 cm down: how many points the ring holds, each place's
    height off its point's level and its distance off the skin at that level (m, the most of each), the most and
    least of the worn edges' lengths over their cut lengths, and how many places stand on the other side (left or right,
    front or back) from their points as laid."""
    profile = [(0.15 + 0.4 * (0.5 - height), height) for height in np.arange(0.0, 0.81, 0.01)]
    profile = [(max(radius, 0.12), height) for radius, height in profile]
    skin, faces = revolved(profile, 96, 0.0)
    skin[:, 0] *= WIDER
    record, laid = toy_band()
    order, cut = laying.top_ring(record, ["lower_interface"], 0.01)
    ring = laid[order]
    triangles, weights = laying.worn_places(ring, cut, skin, faces)
    worn = np.sum(skin[faces[triangles]] * weights[:, :, None], axis=1)
    radius = 0.15 + 0.4 * (0.5 - 0.3)
    stretch = np.linalg.norm(np.roll(worn, -1, axis=0) - worn, axis=1) / cut
    sided = np.abs(ring[:, [0, 2]]) > 1e-9
    return (len(order), float(np.abs(worn[:, 1] - ring[:, 1]).max()),
            float(np.abs(np.hypot(worn[:, 0] / WIDER, worn[:, 2]) - radius).max()),
            float(stretch.max()), float(stretch.min()),
            int(np.sum(sided & (np.sign(worn[:, [0, 2]]) != np.sign(ring[:, [0, 2]])))))


# GarmentCode's design ranges (assets/design_params at the pinned commit) for the paths a photo read sets.
RANGES = {"pants": {"rise": [0.5, 1], "length": [0.2, 0.9], "width": [1.0, 1.5], "flare": [0.5, 1.2]},
          "shirt": {"length": [0.5, 3.5], "width": [1.0, 1.3]}, "sleeve": {"length": [0.1, 1.15], "connecting_width": [0, 2],
                                                      "end_width": [0.2, 2]},
          "collar": {"component": {"depth": [2, 8]}}}


def photo_cut(kind, read):
    """A garment's GarmentCode settings from a photo read on a toy GarmentCode body (cm: hips 100, waist 70, leg_circ
    60, hips_line 30, leg length 80, a band 0.15 of hips_line; 170 tall, head 25, waist_line 30, arm 50, armscye 12.5):
    trousers' (settings, knee ease) or a top's settings, rounded (a read may carry its own `layer`, a top's the
    (layer, sleeve top half-girth) pairs `worn` with it and the (layer, girth) pairs of the tops' bodies `round` it
    too; the toy top a Shirt 1.05 of a 100 cm bust)."""
    from tools.characters.garments.inside import pattern
    ranged = lambda node: {key: ranged(value) if "range" not in value and isinstance(value, dict) else value
                           for key, value in node.items()}
    design = {**{group: {key: ({"range": value} if isinstance(value, list) else
                               {inner: {"range": deeper} for inner, deeper in value.items()})
                         for key, value in paths.items()} for group, paths in RANGES.items()},
              "waistband": {"width": {"v": 0.15, "range": [0.1, 1.0]}, "waist": {"v": 0.97, "range": [1.0, 2.0]}}}
    design = ranged(design)
    for group, key in (("pants", "rise"), ("pants", "width"), ("pants", "flare")):
        design[group][key]["v"] = 1.0  # GarmentCode's own, what a part left unread keeps
    design["shirt"]["width"]["v"], design["meta"] = 1.05, {"upper": {"v": "Shirt"}}
    body = {"hips": 100.0, "waist": 70.0, "leg_circ": 60.0, "hips_line": 30.0, "_leg_length": 80.0, "height": 170.0,
            "head_l": 25.0,
            "waist_line": 30.0, "arm_length": 50.0, "armscye_depth": 12.5, "bust": 100.0}
    if kind == "trousers":
        read = dict(read)
        settings, ease = pattern.trousers_read(body, {"knee_circ": 34.0}, design, read, read.pop("layer", 0.0))
        return {key: round(float(value), 4) for key, value in settings.items()}, round(ease, 4)
    read = dict(read)
    layer = read.pop("layer", 0.0)
    under = pattern.sleeves_under(read.pop("worn", []), layer)
    cut = pattern.top_read(body, design, read, under) | pattern.girth_kept(body, design,
                                                                           pattern.girth_under(read.pop("round", []), layer))
    return {key: round(float(value), 4) for key, value in cut.items()}


def quilt_lofts():
    """A channel's loft at its lines, its quarter, its middle and past its last line (lines 0, 10 and 20 cm, a 2 cm
    loft), and the share kept at 0, 1.5, 3 and 5 cm off a panel's edge (eased in over 3 cm)."""
    from tools.characters.garments.inside import quilting
    heights = quilting.loft_heights([0.0, 0.025, 0.05, 0.1, 0.15, 0.25], [0.2, 0.0, 0.1], 0.02)
    shares = quilting.edge_taper([0.0, 0.015, 0.03, 0.05], 0.03)
    return [round(float(value), 5) for value in heights], [round(float(value), 4) for value in shares]


def quilt_hinges():
    """A hinge's angle along x as Newton's builder reads it, its second triangle's far corner lifted 0 and 1 (m) along
    the first triangle's normal."""
    from tools.characters.garments.inside import quilting
    angles = []
    for lift in (0.0, 1.0):
        points = [[0.5, 1.0, 0.0], [0.5, -1.0, lift], [0.0, 0.0, 0.0], [1.0, 0.0, 0.0]]
        angles.append(round(float(quilting.dihedral_angles(points, [[0, 1, 2, 3]])[0]), 6))
    return angles


def quilt_shell(laid_under=False):
    """A toy quilted panel (20 by 20 cm, points 5 cm apart, one stitch line across at 10 cm, a 2 cm loft eased over
    3 cm) laid level 10 cm over the skin: its shell points, where they are laid (their heights), the down's rest
    lengths, whether its shell's rest bends, and the signs that turn its lining's triangles away from the skin; its
    pattern placing it 10 cm over the skin. `laid_under`: the box mesh laid 10 cm under the skin instead, its shell's
    heights and its lining's signs."""
    from tools.characters.garments.inside import quilting
    grid = np.array([[x, y] for y in range(0, 25, 5) for x in range(0, 25, 5)], dtype=float)
    faces = []
    for row in range(4):
        for column in range(4):
            corner = row * 5 + column
            faces += [[corner, corner + 1, corner + 6], [corner, corner + 6, corner + 5]]
    record = {"points": np.c_[grid, np.zeros(len(grid))], "copies": np.c_[grid, np.full(len(grid), 10.0)],
              "box": np.arange(len(grid)), "panel": np.zeros(len(grid), dtype=np.int64), "panel_names": ["front"],
              "flat": grid, "faces": np.array(faces)}
    quilt = {"loft_m": 0.02, "reach_m": 0.03, "panels": {"front": {"axis": 1, "lines_cm": [0.0, 10.0, 20.0]}}}
    lofts, shell_of, quilted, shell_faces = quilting.layers_of(record, quilt)
    laid = np.c_[grid * 0.01, np.full(len(grid), 0.1)]
    welded = record["box"][record["faces"]]
    skin, placed = np.c_[grid * 0.01, np.zeros(len(grid))], record["copies"] * 0.01
    shell = quilting.shell_laid(laid, welded, record, placed, lofts, shell_of, quilted, skin)
    ties = quilting.down_ties(record, lofts, shell_of, np.ones(len(grid) + int((shell_of >= 0).sum())))
    _, angles = quilting.shell_hinges(record, lofts, shell_of, quilted, placed, skin)
    signs = quilting.lining_signs(record, placed, quilted, skin)
    if laid_under:  # the box mesh laid under the skin, its panel's outside still where its pattern places it
        shell = quilting.shell_laid(laid * [1.0, 1.0, -1.0], welded, record, placed, lofts, shell_of, quilted, skin)
        return sorted({round(float(value), 6) for value in shell[:, 2]}), sorted({float(sign) for sign in signs})
    return (int((shell_of >= 0).sum()), sorted({round(float(value), 6) for value in shell[:, 2]}),
            sorted({round(rest, 6) for _, _, rest, _ in ties}), bool(np.abs(angles).max() > 0.1),
            sorted({float(sign) for sign in signs}))


def toy_coat_mask(against=False):
    """A toy open coat's photo mask (1 cm a pixel, its middle at column 150): two fronts either side of the middle down
    to a hem at row 350, a sleeve 21 wide hanging straight down each side from row 60 to 250, 20 off the fronts (or
    touching them, `against`), and under the left sleeve's cuff its front standing apart from the lining shown inside
    it (rows 300 to 340), lower than the sleeve and nearer the middle."""
    picture = np.zeros((400, 300), dtype=bool)
    picture[50:351, 100:148] = picture[50:351, 153:201] = True
    left, right = ((80, 100), (200, 220)) if against else ((60, 81), (220, 241))
    picture[60:251, left[0]:left[1]] = picture[60:251, right[0]:right[1]] = True
    picture[300:341, 126:130] = False  # the front's edge apart from the lining shown inside it
    return picture


def coat_sleeve(against=False):
    """photo.sleeve's left sleeve off the toy coat (`toy_coat_mask`): angle, middle and cuff widths, cuff row."""
    from tools.characters.garments import photo
    return tuple(round(value, 3) for value in photo.sleeve(toy_coat_mask(against), 150, -1, 350, 1.0))


def reads_set():
    """An outfit's garments with photo reads set (photo.with_reads): the paths each read key sets taken out of
    `set`, the rest kept; a garment with no read untouched."""
    from tools.characters.garments import photo
    outfit = {"garments": [
        {"name": "coat", "set": {"shirt.length": 2.0, "sleeve.length": 1.1, "shirt.width": 1.2}},
        {"name": "trousers", "set": {"pants.rise": 0.9, "pants.width": 1.1, "pants.flare": 0.5, "pants.length": 0.8}},
        {"name": "tee", "set": {"shirt.length": 1.4}}]}
    dressed = photo.with_reads(outfit, {"coat": ("top_read", {"hem": 50.0}),
                                        "trousers": ("trousers_read", {"hem": 12.0, "knee_across": 12.0})})
    return [(garment["name"], sorted(garment["set"]), sorted(key for key in garment if key.endswith("_read")))
            for garment in dressed["garments"]]


def photo_scale():
    """A toy head's nose tip height (its midline's furthest forward point between 6 cm under the Head joint and
    HeadEnd, a chin further forward under that and a cheek off the midline further still), and the photo's
    centimetres a pixel with the nose's row 2000 pixels over the sole's."""
    bind = np.array([[0.0, 0.0, 0.0], [0.0, 1.55, 0.10], [0.0, 1.60, 0.09], [0.0, 1.40, 0.2], [0.05, 1.56, 0.3],
                     [0.0, 1.70, 0.0]])
    joints = np.tile(np.eye(4), (2, 1, 1))
    joints[0, 1, 3], joints[1, 1, 3] = 1.5, 1.7
    height = measure.nose_tip_height(bind, joints, ["Head", "HeadEnd"])
    return round(height, 6), round(measure.cm_per_pixel(height, 400, 2400), 6)


def worn_measured():
    """[the levels a toy skeleton sets (chest, waist, hip, neck; m), a toy jacket tube's girths (cm) at the levels it
    covers, its hem over the floor (cm) and a toy sleeve's end past its wrist (cm)]."""
    joint = {"LeftArm": (0.18, 1.40, 0.0), "RightArm": (-0.18, 1.40, 0.0), "Spine1": (0.0, 1.05, 0.0),
             "Spine2": (0.0, 1.15, 0.0), "Hips": (0.0, 0.95, 0.0), "Neck1": (0.0, 1.45, 0.0)}
    levels = measure.fit_levels({name: np.asarray(place) for name, place in joint.items()})
    jacket, faces, _ = tube([[0.0, height, 0.0] for height in np.linspace(0.88, 1.40, 27)], [0.2] * 27, [0, 1, 0],
                            lambda ring: 0)
    girths = measure.covered_girths(jacket, faces, levels)
    sleeve = np.array([[0.18 + way, 1.40 - way, 0.0] for way in np.linspace(0.0, 0.40, 41)])
    past = measure.sleeve_past(sleeve, np.array(joint["LeftArm"]), np.array([0.18 + 0.25, 1.40 - 0.25, 0.0]))
    return ([round(levels[level], 3) for level in ("chest", "waist", "hip", "neck")],
            {level: round(value * 100, 1) for level, value in girths.items()},
            round(measure.hem_height(jacket[:, 1], 0.0) * 100, 1), round(past * 100, 1))


def band_lowered(top):
    """The toy waistband's box mesh (cm) laid by pattern.py at the level `top` its top is cut for: (its worn top's
    levels, each point's and each copy's move, cm), and a tee's record (no worn top) and the band with no cut level
    left as laid (True)."""
    from tools.characters.garments.inside import pattern
    record, laid = toy_band()
    record = {**record, "points": laid * 100.0, "copies": np.asarray(record["copies"], dtype=float) + [0.0, 30.0, 0.0]}
    lowered = pattern.lowered_to_cut(record, top)
    ring = lowered["points"][record["label/lower_interface"], 1]
    moves = np.concatenate([lowered[key] - record[key] for key in ("points", "copies")])
    tee = {key: value for key, value in record.items() if key != "label/lower_interface"}
    kept = all(np.array_equal(pattern.lowered_to_cut(given, cut)[key], given[key])
               for given, cut in ((tee, top), (record, None)) for key in ("points", "copies"))
    return ring, moves, kept


def hood_down(named=True):
    """A toy hood laid down by pattern.py (cm): each side's hood panel upright in the plane x = +-6 (4 columns of 4 cm
    along z from -8, 6 rows of 5 cm from y 50 up), its bottom row shared with a neck panel under it (x = +-6, y 45 to
    50), beside a torso box (x +-15, y 0 to 50, z +-10): (the neck edge's largest move, the most any edge of the hood
    grew (a chord across the curl comes out shorter than its panel's, never longer), its folded points in the box the rest is laid in, its top's drop), or the refusal's text for a
    garment whose hood panels are not named as GarmentCode names them (`named` False)."""
    from tools.characters.garments.inside import pattern
    copies, box, panel, faces, points, names = [], [], [], [], [], []
    def panel_of(name, laid, sheet, shared=None):
        start, first = len(copies), len(points)
        names.append(name)
        for number, point in enumerate(laid):
            copies.append(point)
            panel.append(len(names) - 1)
            if shared is not None and number in shared:
                box.append(shared[number])
            else:
                box.append(len(points))
                points.append(point)
        faces.extend((np.asarray(sheet) + start).tolist())
        return {number: box[start + number] for number in range(len(laid))}
    for z in (-10.0, 10.0):
        panel_of(f"torso_{z:+.0f}", *grid(6, 5, [-15.0, 0.0, z], [5.0, 0.0, 0.0], [0.0, 10.0, 0.0]))
    for side, x in (("left", 6.0), ("right", -6.0)):
        neck = panel_of(f"{side}_neck", *grid(4, 1, [x, 45.0, -8.0], [0.0, 0.0, 4.0], [0.0, 5.0, 0.0]))
        laid, sheet = grid(4, 6, [x, 50.0, -8.0], [0.0, 0.0, 4.0], [0.0, 5.0, 0.0])
        panel_of(f"{side}_hood" if named else f"{side}_cowl", laid, sheet, {column: neck[5 + column]
                                                                           for column in range(5)})
    record = {"points": np.asarray(points), "copies": np.asarray(copies), "box": np.asarray(box),
              "panel": np.asarray(panel), "panel_names": np.asarray(names), "faces": np.asarray(faces)}
    try:
        down = pattern.hood_laid_down(record)
    except SystemExit as refused:
        return str(refused)
    hood = np.isin(record["panel"], [number for number, name in enumerate(names) if name.endswith("_hood")])
    edge = np.unique([record["box"][copy] for copy in np.flatnonzero(hood)
                      if record["box"][copy] in set(record["box"][~hood])])
    lengths = lambda laid: np.linalg.norm(laid[record["faces"][hood[record["faces"][:, 0]]]]
                                          - laid[record["faces"][hood[record["faces"][:, 0]]][:, [1, 2, 0]]], axis=2)
    folded = np.unique(record["box"][hood])[np.linalg.norm(down["points"][np.unique(record["box"][hood])]
                                                            - record["points"][np.unique(record["box"][hood])],
                                                            axis=1) > 1e-9]
    rest = record["copies"][~hood]
    inside = ((down["points"][folded] > rest.min(axis=0)) & (down["points"][folded] < rest.max(axis=0))).all(axis=1)
    return (float(np.abs(down["points"][edge] - record["points"][edge]).max()),
            float((lengths(down["copies"]) - lengths(record["copies"])).max()), int(inside.sum()),
            round(float(record["points"][hood_points(record, hood)][:, 1].max()
                        - down["points"][hood_points(record, hood)][:, 1].max()), 1))


def hood_points(record, hood):
    """The box points a record's hood copies are."""
    return np.unique(record["box"][hood])


def fabric_repeats():
    """How cleanly the drawn fabrics repeat: the strip marks' rows whose step across the repeat (last column to first)
    is bigger than any step inside them, and the denim tile's colour blurred over a centimetre, its spread over its
    mean (a blotch larger than the threads repeating every tile)."""
    from scipy.ndimage import uniform_filter
    broken = 0
    for title, drawn, _, _, form in fabrics.MARKS.values():
        if form != "strip":
            continue
        rgba = drawn().maps()[0].astype(float)
        inside = np.abs(np.diff(rgba, axis=1)).max(axis=(1, 2))
        broken += int(np.sum(np.abs(rgba[:, 0] - rgba[:, -1]).max(axis=1) > inside + 1e-9))
    size = fabrics.TILE_PX // 2  # four pixels a thread: the threads still drawn, the tile drawn in a quarter the time
    colour = fabrics.denim_maps(size=size)[0].mean(axis=-1)
    blurred = uniform_filter(colour, size=int(round(0.01 / fabrics.TILE_M * size)), mode="wrap")
    return broken, float(blurred.std() / colour.mean())


def fabric_records(folder):
    """A glossy fabric's roughness range, a relief fabric's paint bump and a heathered fabric's colour mix as its
    surface.json records them, a plain fabric's with none; and the leather tile's relief within its spec (#223
    wdress, wdress2)."""
    plain = lambda spec: (np.full((8, 8, 3), 0.4), np.zeros((8, 8)), np.full((8, 8), 0.9))  # noqa: E731
    found = []
    for name, extra in (("glossy", {"roughness_range": [0.1, 0.3], "paint_bump": 0.5, "colour_mix": 1.0}),
                        ("plain", {})):
        (folder / name).mkdir()
        fabrics.fabric_written(folder / name, name, {"maps": plain, "spec": None, "why": name, **extra})
        record = json.loads((folder / name / "surface.json").read_text())
        found.append([record.get("roughness_range"), record.get("paint_bump"), record.get("colour_mix")])
    height = fabrics.leather_maps(size=256)[1]
    return found, bool(0.0 <= height.min() and height.max() <= fabrics.LEATHER["relief_mm"] + 1e-12)


def fabric_thicknesses(folder):
    """Every cloth.json row's fabric thickness (mm, by recipe), and what a toy table's rows give: a sourced figure, one
    with no source, one with none, one written in mm."""
    from tools.characters import garments
    table = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]
    real = {name: round(garments.fabric_thickness(name) * 1000.0, 3) for name in table}
    toy = folder / "cloth.json"
    toy.write_text(json.dumps({"recipes": {
        "sourced": {"thickness_m": 0.0007, "thickness_source": "a measured table"},
        "unsourced": {"thickness_m": 0.0007}, "none": {"thickness_source": "a measured table"},
        "in mm": {"thickness_m": 0.7, "thickness_source": "a measured table"}}}))
    given = {}
    for name in ("sourced", "unsourced", "none", "in mm"):
        try:
            given[name] = garments.fabric_thickness(name, toy)
        except SystemExit as refused:
            given[name] = "outside" if "outside" in str(refused) else "refused"
    return real, given


def fabric_dampings(folder):
    """Every cloth.json row's damping time (ms, by recipe), and what a toy table's rows give: a sourced swing (ratio
    0.2 at 0.5 s), one with no source, one with no period, one overdamped."""
    from tools.characters import garments
    table = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]
    real = {name: round(garments.damping_time(name) * 1000.0, 2) for name in table}
    toy = folder / "cloth.json"
    swing = {"damping_ratio": 0.2, "damping_period_s": 0.5, "damping_source": "a measured swing"}
    toy.write_text(json.dumps({"recipes": {
        "sourced": swing, "unsourced": {**swing, "damping_source": ""},
        "no period": {key: value for key, value in swing.items() if key != "damping_period_s"},
        "overdamped": {**swing, "damping_ratio": 1.2}}}))
    given = {}
    for name in ("sourced", "unsourced", "no period", "overdamped"):
        try:
            given[name] = round(garments.damping_time(name, toy) * 1000.0, 2)
        except SystemExit:
            given[name] = "refused"
    return real, given


def woven_membranes():
    """Each woven cloth.json row's membrane (young, N/m) beside a real woven swatch's measured range (Larionov et al.
    2022, Table 3: cotton 1840 to 2019, polyester 1028 to 3271, denim 3793 to 20590): whether it lies in it."""
    from tools.characters import garments
    table = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]
    measured = {"twill": (3793.0, 20590.0), "flannel": (1840.0, 3271.0), "melton": (1840.0, 3271.0),
                "puffer_shell": (1028.0, 3271.0)}
    return {name: bool(low <= table[name]["young"] <= high) for name, (low, high) in measured.items()}


def projections_unmoved():
    """The kernels and functions of the Newton runners (inside/drape.py, inside/worn.py) that set a point's position
    without its velocity: VBD's next inertia target is a point's position plus its velocity's step, so a projection
    after the solver's step that leaves the velocity stale is undone the next substep (#223 fixturn). Read off their
    source (Newton and Warp are not in the test's venv)."""
    import ast
    found = []
    for name in ("drape.py", "worn.py"):
        tree = ast.parse((pathlib.Path(__file__).parent / "inside" / name).read_text())
        for function in [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]:
            stores = {target.value.id for node in ast.walk(function) if isinstance(node, ast.Assign)
                      for target in node.targets
                      if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name)}
            if "positions" in stores and "velocities" not in stores:
                found.append(function.name)
    return sorted(found)


def blown_stretched(source=None):
    """A strip of two triangles with one corner pulled out to 4.9 and to 5.1 times its edge, read by
    `laying.stretched` (whether each is blown), its multiple, and whether worn.py's `finite` calls it (read off the
    source: Newton and Warp are not in the test's venv)."""
    import ast
    rest = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0], [0.01, 0.01, 0.0]])
    edges = laying.edges_of(np.array([[0, 1, 2], [1, 3, 2]]))
    lengths = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    pulled = lambda times: rest + [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0.01 * times - 0.01, 0]]  # noqa: E731
    tree = ast.parse(source or (pathlib.Path(__file__).parent / "inside" / "worn.py").read_text())
    finite = next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == "finite")
    called = any(isinstance(node, ast.Attribute) and node.attr == "stretched" for node in ast.walk(finite))
    return ([laying.stretched(pulled(times), edges, lengths) for times in (4.9, 5.1)], laying.BLOWN_STRETCH, called)


def blown_recorded(source=None):
    """A strip of two triangles (1 cm square) with its fourth corner pulled 5 cm up, then not finite: the edges
    `laying.blown_edges` names (corner pairs) and their multiples of rest, longest first; and what worn.py's
    `stepped` calls on a blown frame, in order, its finer substeps and whether it loops (read off the source: Newton
    and Warp are not in the test's venv)."""
    import ast
    rest = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0], [0.01, 0.01, 0.0]])
    edges = laying.edges_of(np.array([[0, 1, 2], [1, 3, 2]]))
    lengths = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    pulled, lost = rest.copy(), rest.copy()
    pulled[3, 1], lost[3] = 0.06, np.nan
    named = []
    for points in (pulled, lost):
        found, multiple, middle = laying.blown_edges(points, edges, lengths)
        named.append([sorted(map(int, pair)) for pair in edges[found]])
        named.append([round(float(value), 2) if np.isfinite(value) else None for value in multiple])
    tree = ast.parse(source or (pathlib.Path(__file__).parent / "inside" / "worn.py").read_text())
    stepped = next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == "stepped")
    handler = next(node for node in ast.walk(stepped) if isinstance(node, ast.ExceptHandler))
    calls = [node.func.attr for node in ast.walk(handler) if isinstance(node, ast.Call)
             and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name)
             and node.func.value.id == "self"]
    finer = any(isinstance(node, ast.Name) and node.id == "RETRY_SUBSTEPS" for node in ast.walk(handler))
    looped = any(isinstance(node, (ast.For, ast.While)) for node in ast.walk(stepped))
    return named, calls, finer, looped


def tether_aimed(source=None):
    """Whether worn.py's tether moves no position (`tethered` stores its velocity only) and is aimed before the
    solver's step in `Worn.frame`, so VBD's contact and truncation keep its move off other cloth: (stores positions,
    stores velocities, aimed before the step). Read off the source (Newton and Warp are not in the test's venv)."""
    import ast
    tree = ast.parse(source or (pathlib.Path(__file__).parent / "inside" / "worn.py").read_text())
    functions = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    stores = {target.value.id for node in ast.walk(functions["tethered"]) if isinstance(node, ast.Assign)
              for target in node.targets if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name)}
    calls = {}
    for node in ast.walk(functions["frame"]):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            calls.setdefault(node.func.attr, node.lineno)
    return "positions" in stores, "velocities" in stores, calls["held"] < calls["step"]


def tether_dropped(source=None):
    """Whether worn.py's tether holds a point no more than its `drop` under its skinned place, whatever its tether's
    length: (`tethered` takes a `drop` per point, its aim's height set to minus that drop where it lies under it, the
    run reads each garment's `drop` off its sim). Read off the source (Newton and Warp are not in the test's venv)."""
    import ast
    tree = ast.parse(source or (pathlib.Path(__file__).parent / "inside" / "worn.py").read_text())
    functions = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    kernel = functions["tethered"]
    taken = "drop" in [argument.arg for argument in kernel.args.args]
    floored = any(isinstance(node, ast.Compare) and isinstance(node.left, ast.Subscript)
                  and isinstance(node.left.slice, ast.Constant) and node.left.slice.value == 1
                  and isinstance(node.ops[0], ast.Lt) and isinstance(node.comparators[0], ast.UnaryOp)
                  and isinstance(node.comparators[0].operand, ast.Subscript)
                  and getattr(node.comparators[0].operand.value, "id", None) == "drop"
                  for node in ast.walk(kernel))
    read = any(isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant) and node.slice.value == "drop"
               for node in ast.walk(next(node for node in ast.walk(tree)
                                         if isinstance(node, ast.ClassDef) and node.name == "Worn")))
    return taken, floored, read


def worn_run_aired(source=None):
    """Whether worn.py's `Worn.frame` launches the still air's drag (`aired`) after the step's forces are cleared and
    before the solver's step, whether `aired` adds to the forces, and its drag coefficient and air density. Read off the
    source (Newton and Warp are not in the test's venv)."""
    import ast
    tree = ast.parse(source or (pathlib.Path(__file__).parent / "inside" / "worn.py").read_text())
    functions = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    calls = {}
    for node in ast.walk(functions["frame"]):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            named = node.args[0].id if node.func.attr == "launch" and isinstance(node.args[0], ast.Name) else None
            calls.setdefault(named or node.func.attr, node.lineno)
    added = any(isinstance(node, ast.Attribute) and node.attr == "atomic_add" for node in ast.walk(functions["aired"]))
    constants = {target.id: node.value.value for node in tree.body if isinstance(node, ast.Assign)
                 for target in node.targets if isinstance(target, ast.Name) and isinstance(node.value, ast.Constant)}
    return ("aired" in calls and calls["clear_forces"] < calls["aired"] < calls["step"], added,
            constants.get("AIR_DRAG"), constants.get("AIR_DENSITY"))


def worn_run_floor():
    """A walking body's lowest point 1 cm under the floor at every frame but one, where the foot dips 3 cm through it:
    the floor `laying.floor_of` reads (m)."""
    frames = np.zeros((14, 4, 3))
    frames[:, :, 1] = [[-0.01, 0.2, 0.5, 1.0]] * 14
    frames[10, 0, 1] = -0.04
    frames[:6, 0, 1] = -0.5  # the turn before the clip starts: not read
    return laying.floor_of(frames, 6)


def worn_run_shod():
    """A two-triangle body carrying a one-triangle drawn shoe (`laying.shoes_joined`): (its faces, its frames' shape,
    the skin's count) joined, and whether a body without shoes comes back as it is."""
    body = {"bind": np.zeros((4, 3)), "faces": np.array([[0, 1, 2], [0, 2, 3]]), "frames": np.zeros((5, 4, 3)),
            "shoe/bind": np.ones((3, 3)), "shoe/faces": np.array([[0, 1, 2]]), "shoe/frames": np.ones((5, 3, 3))}
    joined = laying.shoes_joined(body)
    bare = {key: body[key] for key in ("bind", "faces", "frames")}
    return joined["faces"].tolist(), joined["frames"].shape, int(joined["skin_count"]), laying.shoes_joined(bare) is bare


def worn_run_colliders():
    """A closed box skin wearing two drawn shoes, each a closed box with a two-sided flap (one triangle wound both
    ways, as the man's drawn shoes carry 141), and a loose two-sided sliver of three points (b's right shoe carries one,
    9 mm wide): each of `laying.collision_shapes`' shapes as (closed, every edge shared by two faces; its volume
    outward), and a bare body's one shape its own faces."""
    corners = np.array([[x, y, z] for x in (0.0, 1.0) for y in (0.0, 1.0) for z in (0.0, 1.0)])
    box = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6],
                    [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    shoe = np.concatenate([corners * 0.2, corners * 0.2 + [0.5, 0.0, 0.0], [[0.1, 0.3, 0.1], [0.6, 0.3, 0.1]],
                           [[0.18270364714707626, 0.10057753903929506, 0.04930409923120314],
                            [0.17225393835972172, 0.10588986141168565, 0.04968644949426025],
                            [0.17804887429319585, 0.10303428759350074, 0.04896453386033713]]])  # b's, as drawn
    flaps = np.array([[0, 1, 16], [1, 0, 16], [8, 9, 17], [9, 8, 17], [18, 19, 20], [19, 18, 20]])
    shoe_faces = np.concatenate([box, box + 8, flaps])
    body = laying.shoes_joined({"bind": corners * 3.0, "faces": box, "frames": (corners * 3.0)[None],
                                "shoe/bind": shoe, "shoe/faces": shoe_faces, "shoe/frames": shoe[None]})

    def shape(faces):
        edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
        closed = bool((np.unique(edges, axis=0, return_counts=True)[1] == 2).all())
        points = body["bind"][faces]
        volume = np.einsum("ij,ij->i", points[:, 0], np.cross(points[:, 1], points[:, 2])).sum() / 6.0
        return closed, bool(volume > 0.0)
    bare = laying.collision_shapes({"bind": corners, "faces": box, "frames": corners[None]})
    return [shape(faces) for faces in laying.collision_shapes(body)], [faces.tolist() for faces in bare] == [box.tolist()]


def worn_run_self_contact():
    """A worn run's self contact for 3 mm margin and gap (`laying.self_contact`): a garment of two 1 cm triangles
    2 mm apart, a second garment's triangle 2 mm over its top one, none crossing. The ring distance under which Newton
    leaves a pair out, its rest distance (none: Newton reads it over every pair, garments not told apart), whether self
    contact is on, and the triangles each point and the edges each edge is left out against (`laying.crossing_filters`,
    what a worn run leaves out: only pairs crossing as laid)."""
    settings = laying.self_contact({"margin": 0.003, "gap": 0.003})
    corners = np.array([[0.0, 0.0, 0.0], [0.01, 0.0, 0.0], [0.0, 0.01, 0.0]])
    points = np.concatenate([corners, corners + [0.0, 0.0, 0.002], corners + [0.0, 0.0, 0.004]])
    triangles = np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])
    points_to, edges_to = laying.crossing_filters(points, triangles, laying.edges_of(triangles))
    return (settings["particle_topological_contact_filter_threshold"],
            settings.get("particle_rest_shape_contact_exclusion_radius", 0.0), settings["particle_enable_self_contact"],
            points_to, edges_to)


def worn_run_skin_friction():
    """A worn run's shape friction (`laying.skin_shape_mu`): Newton's VBD averages the cloth's and the shape's
    friction at a body contact, so wool on skin 0.75 under cloth on cloth 0.71 asks the shape 0.79; a job with no
    cloth on skin wears cloth on cloth, the shape's own the same; cloth on skin under half of cloth on cloth, which no
    shape friction gives, is refused (None)."""
    def refused(contact):
        try:
            return laying.skin_shape_mu(contact)
        except SystemExit:
            return None
    wool = laying.skin_shape_mu({"mu": 0.71, "skin_mu": 0.75})
    return (round((wool + 0.71) / 2.0 / 0.75, 6),
            round(laying.skin_shape_mu({"mu": 0.71}), 6), refused({"mu": 0.71, "skin_mu": 0.3}))


def worn_run_rim_edges():
    """A garment of two triangles (a square, one inner edge), numbered from particle 10 (`laying.contact_edges` on its
    one hinge): how many edge rows Newton gets, whether they are every edge of the garment, and each rim row's two far
    corners (its triangle's far corner, then -1)."""
    faces = np.array([[0, 1, 2], [0, 2, 3]])
    rows = laying.contact_edges([[1, 3, 0, 2]], faces, 10)
    covered = sorted(map(tuple, np.sort(rows[:, 2:], axis=1).tolist())) == \
        list(map(tuple, (laying.edges_of(faces) + 10).tolist()))
    return len(rows), covered, sorted(map(tuple, rows[rows[:, 1] == -1][:, :2].tolist()))


def worn_run_boxes():
    """A two-triangle skin whose far corner swings 0.5 m back behind the bind over the run, and a one-triangle shoe:
    each of `laying.collision_boxes`' boxes (lower, upper, rounded)."""
    bind = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 1.0, 0.0], [2.0, 0.0, 0.0],
                     [3.0, 0.0, 0.0], [2.0, 0.5, 0.0]])
    frames = np.repeat(bind[None], 3, axis=0)
    frames[1, 2, 2] = -0.5
    body = {"bind": bind, "frames": frames}
    shapes = [np.array([[0, 1, 2], [0, 2, 3]]), np.array([[4, 5, 6]])]
    return [(low.round(6).tolist(), high.round(6).tolist()) for low, high in laying.collision_boxes(body, shapes)]


def worn_run_sleeves():
    """A strip of three faces whose points hang from the trunk, half from the arm, and from the forearm: which faces
    `laying.sleeve_faces` reads as the sleeve's."""
    names = ["Chest", "LeftArm", "LeftForeArm"]
    weights = np.array([[1, 0, 0], [1, 0, 0], [0.4, 0.6, 0], [0.6, 0.4, 0], [0, 0.5, 0.5], [0, 0, 1]], float)
    faces = np.array([[0, 1, 2], [1, 2, 3], [3, 4, 5]])
    return laying.sleeve_faces(faces, weights, names).tolist()


def worn_run_rooms(standoffs):
    """The rooms `laying.layer_rooms` keeps for a hoodie under a jacket, each side asked for: the jacket's points' and
    the hoodie's faces' (mm), with standoffs given to both or neither (the drawn depth then)."""
    hoodie = {"depth": np.array([5.0, 5.0, 5.0, 2.0]) / 1000.0, "standoff": None}
    jacket = {"depth": np.array([8.0, 8.0, 8.0]) / 1000.0, "standoff": None}
    if standoffs:
        hoodie["standoff"], jacket["standoff"] = np.full(4, 0.0004), np.full(3, 0.00025)
    faces, rooms = np.array([[0, 1, 3]]), {}
    for face_room, particle_room in ((True, True), (True, False), (False, False)):
        face, particle = laying.layer_rooms(hoodie, faces, jacket, np.array([0, 2]), face_room, particle_room)
        rooms[(face_room, particle_room)] = (np.round(face * 1000, 4).tolist(), np.round(particle * 1000, 4).tolist())
    return rooms


def worn_run_reach():
    """A hood's points laid out 2, 9 and 15 mm over a jacket whose faces stand 0.25 and 3 mm, kept 4 mm off at a 16 mm
    reach (`laying.rooms_within`): (the faces' rooms, the points' rooms), mm."""
    faces, points = laying.rooms_within(np.array([0.25, 3.0]) / 1000.0, np.array([2.0, 9.0, 15.0]) / 1000.0,
                                        0.004, 0.016)
    return np.round(faces * 1000, 4).tolist(), np.round(points * 1000, 4).tolist()


def worn_run_yoke_sunk(move):
    """A yoke point 72% on the LeftShoulder's skin and 28% on the Chest's, held by the Chest alone, and an unheld point
    on the Chest, the shoulder 0.3 m off the origin, the shoulder joint moved by `move` (its axis, 1 up or 2 forward):
    [the held point's shift (mm, along that axis) as the shoulder moves 3 cm down or back, as it moves 2 cm up or
    forward, the unheld point's as it moves 3 cm down or back]."""
    rest = np.array([[0.1, 1.4, 0.0], [0.0, 1.2, 0.0]])
    weights = np.array([[1.0, 0.0], [1.0, 0.0]])  # [Chest, LeftShoulder], the hold's folded
    sinks = np.array([[0.28, 0.72], [0.0, 0.0]])
    moved = lambda by: np.stack([np.eye(4), np.eye(4) + np.outer(np.eye(4)[move], [0.0, 0.0, 0.0, by])])  # noqa: E731
    shifts = [laying.held_shift(rest, weights, sinks, moved(by)) for by in (-0.03, 0.02)]
    return [round(float(shifts[0][0, move]) * 1000.0, 1), round(float(shifts[1][0, move]) * 1000.0, 1),
            round(float(shifts[0][1, move]) * 1000.0, 1)]


def worn_run_top_sink():
    """A column of ten cloth points 1 cm off a column of skin points, its two top ones settled 6 cm down from their
    rest: [the top part read, its sink with its top 4 cm down and its lowest 50 cm down over a still skin, the same
    over the skin sunk 1 cm, the skin points read under the top]."""
    heights = np.linspace(0.0, 0.9, 10)
    rest = np.stack([np.full(10, 0.01), heights, np.zeros(10)], axis=1)
    skin = np.stack([np.zeros(10), heights, np.zeros(10)], axis=1)
    settled = rest.copy()
    settled[8:, 1] -= 0.06  # settled lower than its rest: the skin under it is read off where it settled
    read = laying.top_read(settled, rest, skin, 0.2)
    now = settled.copy()
    now[8:, 1] -= 0.04
    now[0, 1] -= 0.5
    return [sorted(read[0].tolist()), round(laying.top_sunk(now, skin, read), 6),
            round(laying.top_sunk(now, skin - [0.0, 0.01, 0.0], read), 6), sorted(read[1].tolist())]


def worn_run_fastest():
    """Five points 10 cm apart in a row, a frame later the fourth moved 3 cm, the second 1 cm, the rest 1 mm: the two
    `laying.fastest` names first."""
    before = np.zeros((5, 3))
    before[:, 0] = np.arange(5) * 0.1
    last = before + [0.001, 0.0, 0.0]
    last[3] += [0.0, 0.03, 0.0]
    last[1] += [0.0, 0.0, -0.01]
    return laying.fastest(before, last, 2).tolist()


@pytest.mark.parametrize("scale, wear, failed", [
    (1.0, "seated", []),
    (1.15, "seated", []),
    (1.0, "a seam moved under its limit", []),
    (1.0, "sewn off centre", ["off centre"]),
    (1.0, "slid off the left shoulder", ["left shoulder seam"]),
    (1.15, "slid down the left arm in the turn", ["body through cloth", "left shoulder seam", "torn",
                                                  "under through over"]),
    (1.0, "neckline dropped", ["neckline drop"]),
    (1.0, "torn into a flap", ["body through cloth", "torn", "under through over"]),
    (1.0, "torn as it was sewn", ["torn"]),
    (1.0, "body out through the cloth", ["body through cloth", "under through over"]),
    (1.0, "arms clear of a mean torso", 0.0),
    (1.0, "arms sunk in a wide torso", 14.0),
    (1.0, "arms sunk past the most turn", None),
    (1.0, "built a tenth wider and 1.8 m tall", (1.1, 1.8)),
    (1.0, "a band round the torso", 0.05),
    (1.15, "a band round the torso", 0.05),
    (1.0, "marks on a seam, its edges and a pocket", False),
    (1.0, "marks with the seam plain", True),
    (1.0, "a patch at its panel's middle, at its level", [12.0, 20.0]),
    (1.0, "a neck's rib run on past its ends", [-0.8, 20.8]),
    (1.0, "a dart's sides left unmarked", {"edge": 2 * 2 * (20 * 2 + 30) * 2}),
    (1.0, "a neckline's marks run to its centre seam", [10, 10]),
    (1.0, "pants laid round thighs that touch", 0),
    (1.0, "pants laid with too short a way out", 1),
    (1.0, "trouser legs laid over the legs", True),
    (1.0, "trouser legs laid as GarmentCode lays them", False),
    (1.0, "a seam's triangle laid across the body", "rests as laid"),
    (1.0, "a sliver laid", "rests flat"),
    (1.0, "a sleeve cap laid through its torso", True),
    (1.0, "a sleeve cap laid clear of its torso", False),
    (1.0, "a coat laid out through its shirt put back", (0, 88, 0)),
    (1.0, "a coat through its shirt in the middle, the shirt crosses itself there", []),
    (1.0, "a coat through its shirt in the middle, the coat crosses itself there", []),
    (1.0, "a coat through its shirt in the middle, neither crosses itself", [2, 3, 4, 5]),
    (1.0, "a coat through its shirt at the corner, the shirt crosses itself in the middle", [2, 3, 4, 5]),
    (1.0, "a waistband's top worn at its level", 0.0),
    (1.0, "a skin worn under the cloth sewn on it", 0.005),
    (1.0, "skins worn where two thighs face", 0.02),
    (1.0, "a skin's room read a share at a time", 2000),
    (1.0, "a waistband laid at the level it is cut for", 25.0),
    (1.0, "a hood worn down laid folded back off the head", (0.0, 0.0, 0, 18.0)),
    (1.0, "a hood worn down refused on a garment with no hood", "hood_down asked of a garment with no hood"),
    (1.0, "trousers cut as a photo shows them",
     ({"top": 102.5, "hem": 12.0, "thigh_across": 64.0 / math.pi, "knee_across": 45.0 / math.pi,
       "hem_across": 52.0 / math.pi},
      ({"pants.rise": 0.6, "pants.length": 0.85, "pants.width": 1.2, "pants.flare": 0.8, "waistband.waist": 1.0},
       11.0))),
    (1.0, "trousers cut as a photo shows them, over a tee and breaking over the shoe",
     ({"top": 102.5, "hem": 12.0, "back_hem": 9.6, "thigh_across": 64.0 / math.pi, "knee_across": 45.0 / math.pi,
       "hem_across": 52.0 / math.pi, "layer": 0.006},
      ({"pants.rise": 0.6, "pants.length": 0.88, "pants.width": 1.2, "pants.flare": 0.8, "waistband.waist": 1.0486},
       11.0))),
    (1.0, "trousers cut as a photo shows them, the thigh read under the body's",
     ({"top": 102.5, "hem": 12.0, "thigh_across": 50.0 / math.pi, "knee_across": 45.0 / math.pi,
       "hem_across": 52.0 / math.pi},
      ({"pants.rise": 0.6, "pants.length": 0.85, "pants.width": 1.0, "pants.flare": 0.85, "waistband.waist": 1.0},
       11.0))),
    (1.0, "trousers cut as a photo shows them, the hem past GarmentCode's least length",
     ({"top": 102.5, "hem": 70.0, "thigh_across": 64.0 / math.pi, "knee_across": 45.0 / math.pi,
       "hem_across": 52.0 / math.pi}, None)),
    (1.0, "trousers cut as a photo shows them, the top, thigh and hem left unread",
     ({"hem": 12.0, "knee_across": 45.0 / math.pi},
      ({"pants.rise": 1.0, "pants.length": 0.85, "pants.width": 1.0, "waistband.waist": 1.0}, 11.0))),
    (1.0, "a top cut as a photo shows it, its sleeves and collar left unread", ({"hem": 100.0}, {"shirt.length": 1.5})),
    (1.0, "a top's sleeve read off its photo mask, where it hangs apart from the fronts",
     (False, (0.0, 21.0, 21.0, 250.0))),
    (1.0, "a top's sleeve read off its photo mask, hanging against the body", (True, None)),
    (1.0, "photo reads set in their outfit",
     [("coat", ["shirt.width", "sleeve.length"], ["top_read"]), ("trousers", ["pants.flare", "pants.rise", "pants.width"],
                                                                 ["trousers_read"]), ("tee", ["shirt.length"], [])]),
    (1.0, "a top cut as a photo shows it",
     ({"hem": 100.0, "sleeve_along": 50.0, "sleeve_across": 33.0 / math.pi, "cuff_across": 0.8 * 33.0 / math.pi,
       "collar": 5.4},
      {"shirt.length": 1.5, "sleeve.length": 1.0, "sleeve.connecting_width": 0.1, "sleeve.end_width": 0.8,
       "collar.component.depth": 5})),
    (1.0, "a top cut as a photo shows it, over a tee's wider sleeve",
     ({"hem": 100.0, "sleeve_along": 50.0, "sleeve_across": 33.0 / math.pi, "cuff_across": 0.8 * 33.0 / math.pi,
       "collar": 5.4, "worn": [(0.0, 19.5), (0.01, 30.0)], "layer": 0.005},
      {"shirt.length": 1.5, "sleeve.length": 1.0, "sleeve.connecting_width": 0.4047, "sleeve.end_width": 0.6265,
       "collar.component.depth": 5})),
    (1.0, "a top cut as a photo shows it, over a hoodie's rounder body",
     ({"hem": 100.0, "round": [(0.0, 104.0), (0.01, 98.0)], "layer": 0.02},
      {"shirt.length": 1.5, "shirt.width": 1.1657})),
    (1.0, "a waistband's ring kept over its own waist plane", [0.99, 1.01, 0.97]),
    (1.0, "fabrics drawn to repeat cleanly", 0.05),
    (1.0, "fabric thicknesses sourced and in range",
     ({"cloth": 0.61, "denim": 0.68, "flannel": 0.5, "jersey": 0.786, "twill": 0.7, "puffer_shell": 0.03,
       "melton": 1.45, "cable_knit": 1.8, "rib_knit": 0.688, "puffer_down": 0.06},
      {"sourced": 0.0007, "unsourced": "refused", "none": "refused", "in mm": "outside"})),
    (1.0, "fabric dampings sourced, a woven's and a knit's measured swing",
     ({"cloth": 35.77, "denim": 35.77, "flannel": 35.77, "jersey": 31.81, "twill": 35.77, "puffer_shell": 35.77,
       "melton": 35.77, "cable_knit": 31.81, "rib_knit": 31.81, "puffer_down": 35.77},
      {"sourced": 31.19, "unsourced": "refused", "no period": "refused", "overdamped": "refused"})),
    (1.0, "woven rows' membranes within a real woven swatch's measured range",
     {"twill": True, "flannel": True, "melton": True, "puffer_shell": True}),
    (1.0, "projections after the solver's step carry their move into the velocity", []),
    (1.0, "a worn run's tether aims a point's velocity before the solver's step, never moves it past its contact",
     (False, True, True)),
    (1.0, "a held point never sinks more than its drop under its skinned place, however long its tether",
     (True, True, True)),
    (1.0, "a worn run stops as blown when its cloth stretches past five times its rest though finite",
     ([False, True], 5.0, True)),
    (1.0, "a worn run's floor where its planted foot stands", -0.01),
    (1.0, "a worn run's body wearing its drawn shoes", ([[0, 1, 2], [0, 2, 3], [4, 5, 6]], (5, 7, 3), 4, True)),
    (1.0, "a worn run's colliders each closed, the shoes as their hulls", ([(True, True)] * 3, True)),
    (1.0, "a worn run's self contact keeps a point off its neighbours' triangles and every pair near at rest",
     (1, 0.0, True, {}, {})),
    (1.0, "a worn run's rim edges are in its self contact", (5, True, [(10, -1), (10, -1), (12, -1), (12, -1)])),
    (1.0, "a worn run's skin friction is cloth on skin, never cloth on cloth", (1.0, 0.71, None)),
    (1.0, "a worn run's collider boxes round every frame", [([0.0, 0.0, -0.5], [1.0, 1.0, 0.0]),
                                                          ([2.0, 0.0, 0.0], [3.0, 0.5, 0.0])]),
    (1.0, "a ready-made garment's sleeves read off its arms' weights", [False, False, True]),
    (1.0, "a worn layer's rooms from both garments' standoffs",
     {(True, True): ([0.4], [0.25, 0.25]), (True, False): ([0.4], [0.0, 0.0]), (False, False): ([0.0], [0.0, 0.0])}),
    (1.0, "a worn layer's rooms from the drawn depth without standoffs",
     {(True, True): ([4.0], [8.0, 8.0]), (True, False): ([4.0], [0.0, 0.0]), (False, False): ([0.0], [0.0, 0.0])}),
    (1.0, "a worn layer's rooms within its reach", ([0.25, 3.0], [2.0, 8.0, 8.0])),
    (1.0, "a blown worn run's fastest points", [3, 1]),
    (1.0, "a blown worn run's stretched edges recorded, its frame stepped again once, finer",
     ([[[1, 3], [2, 3]], [6.0, 5.1], [[1, 3], [2, 3]], [None, None]], ["restored", "frame", "finite"], True, False)),
    (1.0, "a worn run's top sink, the skin's own aside", [[8, 9], 0.04, 0.03, [7, 8]]),
    (1.0, "a worn run's held yoke sinks with the shoulders' tops, never raised by them", [-21.6, 0.0, 0.0]),
    (1.0, "a worn run's held yoke rides its shoulders' tops forward and back", [-21.6, 14.4, 0.0]),
    (1.0, "a worn run's cloth dragged by still air each substep", (True, True, 1.17, 1.225)),
    (1.0, "fabrics record their own roughness, paint bump and colour mix",
     ([[[0.1, 0.3], 0.5, 1.0], [None, None, None]], True)),
    (1.0, "a quilted panel lofted between its stitch lines, eased in at its edges",
     ([0.0, 0.01555, 0.02, 0.0, 0.02, 0.0], [0.0, 0.866, 1.0, 1.0])),
    (1.0, "a quilted shell's hinges read as Newton's builder reads them", [0.0, round(-math.pi / 4.0, 6)]),
    (1.0, "a quilted shell laid at its loft off the lining, away from the body, shared on its lines and edges",
     (6, [0.12], [0.02], True, [1.0])),
    (1.0, "a quilted shell's side where its pattern places its panel, not off its box mesh as laid", ([-0.08], [1.0])),
    (1.0, "a photo's scale from the nose's tip, not the crown", (1.55, 0.0775)),
    (1.0, "a worn garment measured at the levels it covers, its hem and its sleeve's end past the wrist",
     ([1.3, 1.1, 0.87, 1.46], {"waist": 125.6, "chest": 125.6}, 88.0, 20.9)),
])
def test_a_garment_is_sized_to_and_stays_on_the_body_that_wears_it(scale, wear, failed, tmp_path):
    points, faces, weights, bind, built = toy_body(scale)
    found = {**measure.measured(points, faces, weights, NAMES, bind),
             **measure.below_knee(points, faces, weights, NAMES, bind)}
    for key, value in built.items():
        # a girth is a SIDES-gon's perimeter (0.07% under its circle's); a level is read to the scan's step
        tolerance = 0.01 * value if key in ("bust", "waist", "hips", "leg_circ", "wrist", "knee_circ",
                                            "calf_circ") else 1.5
        assert found[key] == pytest.approx(value, abs=tolerance), key
    mean = {"height": 166.0, "bust": 97.0, "underbust": 81.0, "back_width": 46.0, "hip_inclination": 12.7,
            "armscye_depth": 12.6, "arm_length": 51.6, "waist": 80.0, "hips": 104.0}
    sized = measure.sized(mean, found)
    assert sized["underbust"] == pytest.approx(81.0 * found["bust"] / 97.0, rel=1e-3)
    assert sized["armscye_depth"] == pytest.approx(12.6 * found["height"] / 166.0, rel=1e-3)
    assert sized["hip_inclination"] == 12.7
    assert sized["arm_length"] == pytest.approx(found["arm_length"], rel=1e-3)
    if wear in ARMS:
        assert arms_turned_out(scale, wear) == failed
        return
    if wear.startswith("built"):
        assert toy_built(scale) == pytest.approx(failed, abs=0.01)
        return
    if wear.startswith("a band"):
        assert taped(scale, failed) == pytest.approx(0.0, abs=1e-9)
        return
    if wear.startswith("trouser legs"):
        share, nearest, crotch = legs_laid(failed)
        # moved over the legs, each leg's width lies inside its laid cloth's at the hem, no leg point nearer the
        # crotch's middle than the gap, the crotch seam where it was laid; as GarmentCode lays them, a quarter out
        assert (share == pytest.approx(1.0)) == failed, share
        assert nearest >= laying.CROTCH_GAP_M - 1e-9 and crotch == 0.0, (nearest, crotch)
        return
    if wear.startswith("a skin worn"):
        # the skin under the cloth stands its clear outside it (the 48-gon's sides 0.1% inside its circle), out along
        # its own normal; the bare skin is where it was
        covered, bare, most = skin_worn_under(failed)
        assert covered == pytest.approx(0.07 + failed, abs=0.0005), covered
        assert bare == pytest.approx(0.06, abs=1e-9) and most < 0.01 + failed + 0.0005, (bare, most)
        return
    if wear.startswith("a skin's room"):
        # read a bounded share of point pairs at a time, the same room as every pair read at once (all at once: 16 MB)
        peak, gap = room_read_in_shares(failed)
        assert peak < 2_000_000 and gap < 1e-12, (peak, gap)
        return
    if wear.startswith("skins worn"):
        # each thigh's skin facing the other lifted half the gap, the two meeting in the middle, not through each other;
        # its outer side lifted the cloth's centimetre and the clear
        past, outer = skins_worn_facing(failed)
        assert past <= 1e-3 and outer == pytest.approx(0.015, abs=0.0005), (past, outer)
        return
    if wear.startswith("pants"):
        # the drape refuses a garment with a point left inside the body, never sews it
        assert pants_laid(0.001 if "too short" in wear else 0.0045) == failed
        return
    if wear.startswith(("a seam's", "a sliver")):
        stretch, off_newton, area_error, flat_error, half_area = seam_rested(wear)
        # at the start the laid cloth is at its rest (a deformation gradient a rotation: its norm the square root of
        # two), where at its flat panel it stood 18 times stretched; at the end the rest is Newton's own flat one
        if failed == "rests as laid":
            assert stretch == pytest.approx(math.sqrt(2.0), abs=1e-6)
            # resting flat, float32 loses the crushed triangle's area ratio whole (the blow-up); resting as laid not
            assert flat_error > 0.5 and area_error < 0.01, (flat_error, area_error)
        else:
            assert stretch > 20.0, stretch
        assert off_newton == pytest.approx(0.0, abs=1e-6) and half_area > 0.0
        return
    if wear.startswith("a worn run's floor"):
        # the planted foot's floor, not the walk's deepest dip through it nor the frames before the clip
        assert worn_run_floor() == pytest.approx(failed, abs=1e-9)
        return
    if wear.startswith("a worn run's self contact"):
        # Newton's filter at 1 ring, not its default 2 (a fold sharper than an edge closed through itself unseen),
        # and no pair left out for lying near at rest, a garment's own or two garments'
        assert worn_run_self_contact() == failed
        return
    if wear.startswith("a worn run's skin friction"):
        # the contact VBD averages comes out at the cloth on skin asked, cloth on cloth where none is, one past
        # reach refused
        assert worn_run_skin_friction() == failed
        return
    if wear.startswith("a worn run's rim edges"):
        # every rim edge in Newton's edge rows, its missing far corner -1: VBD's edge-edge contact reads only these
        assert worn_run_rim_edges() == failed
        return
    if wear.startswith("a worn run's collider boxes"):
        # each shape's box round its own points at the bind and every frame, not the bind's alone
        assert worn_run_boxes() == failed
        return
    if wear.startswith("a worn run's colliders"):
        # the skin's own faces, and each shoe's outward hull: a two-sided flap left in reads cloth outside as inside
        assert worn_run_colliders() == failed
        return
    if wear.startswith("a worn run's body"):
        # the shoe's faces after the skin's points, its frames beside the skin's; a bare body given back as it is
        assert worn_run_shod() == failed
        return
    if wear.startswith("a ready-made garment's sleeves"):
        # a face is the sleeve's by its points' mean arm share past a half, the trunk's half-arm point included
        assert worn_run_sleeves() == failed
        return
    if wear.startswith("a worn layer's rooms within"):
        # gap plus the widest face's room plus a point's never past the reach less 1 mm; rooms within it kept
        assert worn_run_reach() == failed
        return
    if wear.startswith("a worn run's held yoke"):
        # 72% on the shoulder dropping 3 cm lowers it 2.16 cm; a rise lifts nothing; an unheld point is never moved;
        # along the ground it goes with the shoulder both ways (a's tee torn between her puffer's yoke and her skin)
        assert worn_run_yoke_sunk(1 if "sinks" in wear else 2) == failed
        return
    if wear.startswith("a worn run's cloth dragged"):
        # a flat plate's drag broadside (Hoerner 1965) at sea-level air, before the step that reads the forces
        assert worn_run_aired() == failed
        return
    if wear.startswith("a worn run's top sink"):
        # the top part's mean fall from settled less the skin's under it; the hem's fall never read
        assert worn_run_top_sink() == failed
        return
    if wear.startswith("a blown worn run's stretched"):
        # b's w2 blew up in one frame where w1, the same job, ran on, and kept only the two states before it (#223)
        assert blown_recorded() == failed
        return
    if wear.startswith("a blown worn run's"):
        # the points that moved most between the last two finite states, fastest first
        assert worn_run_fastest() == failed
        return
    if wear.startswith("a worn layer's rooms"):
        # with standoffs every side keeps its own; without, only the side asked for keeps the drawn depth
        assert worn_run_rooms("both" in wear) == failed
        return
    if wear.startswith("fabric thicknesses"):
        # each row's measured figure as its source gives it; a toy row without a sourced one, or one in mm, refused
        assert fabric_thicknesses(tmp_path) == failed
        return
    if wear.startswith("fabric dampings"):
        # each row's damping time from its source's measured ratio and period; a toy row without either refused
        assert fabric_dampings(tmp_path) == failed
        return
    if wear.startswith("woven rows"):
        # every woven row's young within the measured wovens' range (Wang 2011's origin values read 20 times softer)
        assert woven_membranes() == failed
        return
    if wear.startswith("a worn run stops as blown"):
        # b's under run at friction 0.001 ran on to 94 cm triangles as unblown, its sheets then crossed (#223)
        assert blown_stretched() == failed
        return
    if wear.startswith("a held point never sinks"):
        # a hold's tether is its start's room to its rest: as a sphere it sank a's jeans' waistband 1.7 cm (#223)
        assert tether_dropped() == failed
        return
    if wear.startswith("a worn run's tether"):
        # drawn back after the step, the jacket collar went past VBD's contact through the hood lying over it (#223)
        assert tether_aimed() == failed
        return
    if wear.startswith("projections after"):
        # the tether, the layers' order, the holds and the belt each set the velocity with the position they move
        assert projections_unmoved() == failed
        return
    if wear.startswith("fabrics record"):
        assert fabric_records(tmp_path) == failed
        return
    if wear.startswith("fabrics"):
        # every strip mark runs on across its repeat; the denim's shade varies under 5% over a centimetre (its 3 cm
        # wear clouds, 10%, read as an acid wash tiled every 10 cm, #225 round 9; its wash's patches not cut at
        # `wash_longest_mm`, 6.6%, #223 denim30)
        broken, blotches = fabric_repeats()
        assert broken == 0 and blotches < failed, (broken, blotches)
        return
    if wear.startswith("a waistband's ring kept"):
        # each ring point's level a centimetre under where it is laid, never the ring's mean or the laid height itself
        laid = np.array([[0.0, 1.0, 0.0], [0.1, 1.02, 0.0], [0.2, 0.98, 0.0], [0.3, 0.5, 0.0]])
        assert np.allclose(laying.waist_levels(laid, [0, 1, 2], 0.01), failed, atol=1e-6)
        return
    if wear.startswith("a quilted panel"):
        # a circular arc over each channel, its loft at the middle, none on a line or past the last; eased in from
        # none on the edge over its reach as a quarter circle
        assert quilt_lofts() == failed
        return
    if wear.startswith("a quilted shell's hinges"):
        # flat reads 0; the far corner lifted along the first triangle's normal reads -45 degrees, as Newton's runtime
        assert quilt_hinges() == failed
        return
    if wear.startswith("a quilted shell laid"):
        # the six points off the line and the edges get a shell point, laid 2 cm out (away from the skin under it)
        # over the lining's 10 cm, the down's rest its loft, the shell's rest bent round its channels
        assert quilt_shell() == failed
        return
    if wear.startswith("a quilted shell's side"):
        # laid under the skin, the shell is still laid on the panel's own outside (+z, where its pattern places it
        # over the skin), 2 cm over the lining's -10 cm, not 2 cm under it
        assert quilt_shell(laid_under=True) == failed
        return
    if wear.startswith("a worn garment measured"):
        # the tube (0.88 to 1.40 m, 20 cm round) covers the waist and the chest but not the hip (0.87), its hem at
        # 0.88 (its lowest ring), the sleeve 0.40 * sqrt(2) along (its 99.5th centile) against an arm of 0.25 * sqrt(2)
        assert worn_measured() == failed
        return
    if wear.startswith("a photo's scale"):
        # the nose's tip at 1.55 m (not the chin under the window, the cheek off the midline or the crown at 1.70)
        assert photo_scale() == failed
        return
    if wear.startswith("trousers cut") or wear.startswith("a top cut"):
        # each length and width set as GarmentCode cuts it: the top at the cut top, the hem at its share of the leg,
        # the thigh's girth from the width (never under GarmentCode's least), the hem's from the flare, the knee's ease,
        # the leg to the back's hem under the front's, the band's top round the skin laid out its layer; a top's back
        # length from the neck's base, its sleeve's share of the arm, its armhole and cuff girths
        read, wanted = failed
        kind = "trousers" if wear.startswith("trousers") else "top"
        if wanted is None:
            with pytest.raises(SystemExit):
                photo_cut(kind, read)
            return
        assert photo_cut(kind, read) == wanted
        return
    if wear.startswith("a top's sleeve read"):
        # the sleeve's straight line, its 21 wide at the middle and the cuff, its cuff's row: the piece of rows that
        # stands apart outside the hem (not the front over its lining under the cuff, lower and inside the hem's reach); a sleeve that never
        # stands apart from the body is no read
        against, wanted = failed
        if wanted is None:
            with pytest.raises(ValueError):
                coat_sleeve(against)
            return
        assert coat_sleeve(against) == wanted
        return
    if wear.startswith("photo reads set"):
        # a hem read takes out the length it sets (and the trousers' waistband), a knee read nothing, the rest kept
        assert reads_set() == failed
        return
    if wear.startswith("a hood worn down"):
        # its neck edge where GarmentCode sews it, every length of its panels kept (folded, never stretched), none of
        # it folded into the box its garment is laid in, its top down off the head; a garment with no hood refused
        found = hood_down(named=wear.endswith("off the head"))
        if isinstance(failed, str):
            assert found == failed, found
            return
        assert found[0] == pytest.approx(failed[0], abs=1e-9) and found[1] <= failed[1] + 1e-9, found
        assert found[2] == failed[2] and found[3] >= failed[3], found
        return
    if wear.startswith("a waistband laid"):
        # the top ring at its cut level (laid at 30 cm), every point and every flat copy moved down alike by the 5 cm
        ring, moves, kept = band_lowered(failed)
        assert ring == pytest.approx(failed, abs=1e-9) and kept, (ring, kept)
        assert moves == pytest.approx(np.tile([0.0, failed - 30.0, 0.0], (len(moves), 1)), abs=1e-9), moves
        return
    if wear.startswith("a waistband"):
        # the ring closed by both side seams' tops (14 labelled, 16 held), worn on the skin at its own level (the
        # 96-sided ring's chords at most 0.2 mm in), each edge stretched alike round her (but for its chords' 2% across
        # the waist's turns), every point on its own side
        held, level, off, most, least, swapped = waistband_worn()
        assert held == 16 and level == pytest.approx(failed, abs=1e-9) and off < 0.0005, (held, level, off)
        assert most / least < 1.02 and swapped == 0, (most, least, swapped)
        return
    if wear.startswith("a coat laid"):
        # the coat's points the lay takes through the shirt (its middle row and the triangles on it) put back as sewn,
        # the rest left out: it crosses the shirt nowhere
        assert coat_kept_clear() == failed
        return
    if wear.startswith("a coat through"):
        # a crossing where either cloth crosses itself is left out, as self contact leaves it out; one elsewhere,
        # beside cloth that crosses itself or not, is held
        assert coat_held(wear) == failed
        return
    if wear.startswith("a sleeve cap"):
        points_to, edges_to, (lower, upper), under, crossing = sleeve_crossed(wear)
        if failed:
            # the crossing edge's points are left out against the torso triangle it passes through, and the edge
            # against that triangle's edges both ways
            assert all(under[0] in points_to.get(point, set()) or under[1] in points_to.get(point, set())
                       for point in (lower, upper)), points_to
            assert crossing in edges_to and all(crossing in edges_to[other] for other in edges_to[crossing])
        else:
            # cloth that crosses nothing (its own triangles sharing corners never counted) leaves nothing out
            assert points_to == {} and edges_to == {}, (points_to, edges_to)
        return
    if wear.startswith("a neck's rib"):
        # the rib runs on past the neckline's ends so two halves meeting at an angle leave no wedge between them
        assert neck_ends() == pytest.approx(failed, abs=1e-6)
        return
    if wear.startswith("a patch at"):
        # a knee's fading wherever the leg narrows: the middle of the panel's width at the patch's level
        assert middle_patch() == pytest.approx(failed, abs=1e-6)
        return
    if wear.startswith("a dart"):
        # the sheet's outer edge marked all round (140 cm, a strip every 0.5 cm), its middle (a dart, a panel sewn
        # to itself) neither a seam nor a hem
        assert darted(tmp_path) == failed
        return
    if wear.startswith("a neckline"):
        # each panel's ten top edges are the neck's, those at its unlabelled corners too, and no side edge
        assert necklines() == failed
        return
    if wear.startswith("marks"):
        counts, off, past, middle = marked(tmp_path, failed)
        # the seam's 30 cm, a strip a side every 0.5 cm: 60 quads a side; each panel's three open edges 70 cm
        assert counts.get("seam", 0) == (0 if failed else 2 * 60 * 2), counts
        assert counts["edge"] == 2 * 2 * (20 * 2 + 30) * 2 and counts["patch"] == 4 * 2 * 2, counts
        assert off == pytest.approx(0.0, abs=1e-6) and past < 1e-6, (off, past)
        assert middle == pytest.approx([5.0, 25.0], abs=1e-6)
        return
    torso, torso_faces = toy_torso()
    record, cloth, cloth_faces = toy_tee()
    sewn, cloths, bodies = worn(wear, torso * scale, cloth * scale, record, scale)
    seating = seated.measured({"record": record, "sewn": sewn, "worn": cloths, "faces": cloth_faces},
                              {"bind": torso * scale, "faces": torso_faces, "frames": bodies})
    assert seating["body points covered"] > 1000, seating
    lines = seated.faults(seating)
    # the torso worn as a garment under the tee, its triangles wound inward (as a GarmentCode panel may be), turned
    # out by the body inside it
    under = {"sewn": torso * scale, "worn": bodies, "faces": torso_faces[:, ::-1]}
    lines += seated.layer_faults("under", "over", seated.layered(
        under, {"sewn": sewn, "worn": cloths, "faces": cloth_faces}, torso * scale * [0.9, 0.95, 0.9]))
    assert sorted(kind for kind in ["off centre", "left shoulder seam", "right shoulder seam", "neckline drop",
                                    "body through cloth", "under through over", "torn"]
                  if any(kind in line for line in lines)) == failed, lines
