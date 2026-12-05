"""A whole person wears its own skin, hair and jewellery: the face's body laid on the clips rig's mean body comes back
on it point for point (scaled by height, moved along the floor, its limbs turned onto the mean's); a bob combed on a
round toy head (rooted a quarter as densely as a head with hairs four times as thick, the same cover) passes the hair's
checks (the scalp seen from above against the toy's own cover limits), and each broken groom read again by its own
check fails it: a root lifted off the scalp, strand points before the eyes, the crown's strands taken away (seen bare
from above), 1500 strands gathered into one, no roots within 3 mm of the parting curve (seen bare from above),
a root-free patch, the roots under the hairline's full density taken away (a hard hairline), strands three times a
hair's thickness, every hanging strand cut at one height and the hair under the ears' tops moved 12 mm out on one
side (a ledge) each fail theirs; a
hanging strand the skin holds is moved out over it and one falling freely left; hair inside the skin is put out to
its clearance and hair outside left; a ring goes round the finger it is meant for (read off a toy hand's skin), a
watch round its wrist with its case on the back of the wrist, a chain round the neck on its skin and moving with it;
and `faults` names a piece pushed into the skin; both toy hands (the posture test's welded toy and its mirror) are
laid at rest on the joints read off their skin, their fingertips towards the palm and flushed past the palm, the palm
and forearm left where they were; the photograph's incident meter reads pi
under an even sky of radiance 1 on the card facing the camera and on the ground (so an 18% card needs no exposure
change, and a sky four times as bright two stops less), a bright patch lights the card only when the sky's turn puts
it on the camera's side, and its white balance makes the card neutral; under the park trees' canopy the sky
overhead is held back and the horizon and ground are not, so the ground card takes less light than the front, and
the meter given the canopy reads the canopied sky (no reflector before the face); the people are developed in
Khronos PBR Neutral, its curve Blender's own within 0.006; a photo's capture reads the person's height and the share
under her soles off a toy photo, and its backdrop's colour at her side; the twin's exposure is her regions' mean gain
through PBR Neutral, its backdrop's albedo scaled to the photo's band. Each row is one toy (no SOMA, Newton or Blender).

Breaks that turn it red (each applied once, seen red, reverted): the limbs' turns left out (`posed_like_mean`
returning its points: the toy arm 15 degrees off the mean's); the comb's face guard left out (`direction[front]`
not turned across: the bob falls over the toy's eyes); roots off the scalp
read at five times ROOT_OFF_M (the lifted root passes); the eye box read behind the eyes (the combed bob's back hair
in it); the hair pushed along the nearest point's way instead of the skin's outward normal (`away`
for `normals` in `pushed_out`: a point inside left inside); the ring sized off its finger's nearest skin rather than
its farthest (`.min()` for `.max()` of the radius in `ring`: the ring inside the finger); the fingers counted from the
thickest (`sizes[-1] < sizes[0]` turned: the ring on the middle finger); the watch's case on the wrist's front
(`-back`); `deepest` reading only the first frame (a ring pushed in on the last frame passes); `skin_carried` carrying
only the first frame (the chain left behind as the neck turns); the hand laid on the left hand's palm for both
(`palm_frame`'s handedness sign dropped: the right hand's fingers bend back; seen red 2026-11-26); the hairline's
roots not thinned (`roots` keeping every one: the roots rising within 4 mm); `root_gap` reading the mean distance (the
root-free patch passes); `draped` returning `moved` (the snagged strand left where the skin held it;
each seen red 2026-11-25); the canopy's ramp read from the zenith down (`canopy_gain`'s gains swapped: the horizon
held back, the sky overhead not; seen red 2026-11-28); `metered` reading the open sky when given the canopy
(`lit = radiance`: the face metered as if under the open sky; seen red 2026-12-05); the meter's solid angle without
the cosine of the latitude (the even sky reads 4.0, not pi, on the card), its turn read the other way (`way @ turned(turn).T`: the
patch lights the card from behind; each seen red 2026-11-26); the thickest strand read as the thinnest (`np.min` of
the radius: the cord passes); `cut_spread` reading every end, not only the hanging ones (the fringe's ends spread
the blunt cut); `outline_step` reading one side only
(the ledge on the other passes; each seen red 2026-11-26); the hair read from above only within 3 mm of the scalp
(TOP_READ near_m: the combed toy's laid hair left out, 47% of its scalp bare); the parting's line excused 3 cm either
side (TOP_READ part_half_m: the root-free band along the parting passes; each seen red 2026-11-26); `twin.VIEW`
back to ("Standard", "None") (the tee clips again); PBR Neutral's offset left out (`colour - offset` dropped: 0.5
shows 0.5, not 0.463); the person's rows read one short (`rows[-1]` for `rows[-1] + 1`: share 0.7475); the twin
exposed in linear light without the transform's inverse (`shown` for `neutral_grey_inverse(shown)`: its band shows
0.04 darker than the photo's); the twin exposed by its backdrop band (`exposure_fitted` returning the band's
stops for the mean of `person`); each seen red 2026-12-05); the twin's frame shifted the other way (`eye - centre`
for `centre - eye`: her soles 0.17 of the frame under its bottom; seen red 2026-12-06, #223 wire58)."""
import functools
import math

import numpy as np
import pytest
import trimesh
from scipy.spatial import cKDTree

from tools.characters import whole
from tools.characters.whole import hair, jewellery, meter, twin

NAMES = np.array(["Chest", "LeftArm"])


def toy_mean():
    """A torso box on the floor and an arm tube hanging from its left shoulder, each carried by one joint."""
    torso = trimesh.creation.box(extents=[0.3, 0.5, 0.2]).subdivide_to_size(0.05)
    torso.apply_translation([0.0, 1.25, 0.0])
    arm = trimesh.creation.cylinder(radius=0.04, height=0.5, sections=16).subdivide_to_size(0.05)
    arm.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2.0, [1, 0, 0]))
    arm.apply_translation([0.2, 1.2, 0.0])
    floor = trimesh.creation.box(extents=[0.1, 1.0, 0.1])
    floor.apply_translation([0.0, 0.5, 0.0])
    points = np.concatenate([torso.vertices, arm.vertices, floor.vertices])
    weights = np.zeros((len(points), 2))
    weights[:len(torso.vertices), 0] = 1.0
    weights[len(torso.vertices):len(torso.vertices) + len(arm.vertices), 1] = 1.0
    weights[len(torso.vertices) + len(arm.vertices):, 0] = 1.0
    return points, weights


def toy_hand():
    """A palm and four fingers along +x from a wrist at the origin, the little finger the thinnest, the fingers
    widest across (z): skin points, faces, and the finger the ring goes on (counted from the little one)."""
    palm = trimesh.creation.box(extents=[0.09, 0.025, 0.1]).subdivide_to_size(0.006)
    palm.apply_translation([0.045, 0.0, 0.0])
    pieces = [palm]
    for number, radius in enumerate((0.0065, 0.0075, 0.008, 0.0075)):
        finger = trimesh.creation.cylinder(radius=radius, segment=[[0.085, 0.0, 0.0], [0.17, 0.0, 0.0]],
                                           sections=32).subdivide_to_size(0.003)
        finger.apply_scale([1.0, 1.0, 1.25])
        finger.apply_translation([0.0, 0.0, -0.039 + 0.026 * number])
        pieces.append(finger)
    joined = trimesh.util.concatenate(pieces)
    return np.asarray(joined.vertices), np.asarray(joined.faces)


TOY_STYLE = {"length_m": 0.09, "wave_m": 0.0015, "wave_period_m": 0.06, "parting_m": 0.025, "parting_side": "left",
             "fringe_side": "right"}
TOY_GUIDES = 7200  # the toy's scalp (450 cm2) as densely guided as a head's (12 000 on 748 cm2)
TOY_THIN = 4.0  # and rooted a quarter as densely with hairs four times as thick: the same cover from above, a quarter
# of the strands to read (the strands' thickness limit four times a hair's with them)
TOY_READ = {"pixel_m": 0.0004, "step_m": 0.0004}  # the toy rendered from above at 0.4 mm pixels (a head's: 0.2 mm)
# The toy's own cover limits from above: its 9 cm bob on a 9 cm ball lies over less of the scalp than a head's (the
# combed toy shows some 3% bare, patches of 24 mm2; round 1's head 6.4% and 367 mm2)
TOY_TOP = {"TOP_BARE_LIMIT": 0.05, "TOP_PATCH_LIMIT_M2": 50e-6}


@functools.lru_cache(maxsize=1)
def toy_groom():
    """A round head (9 cm, eyes on its front at its middle's height) and the bob combed on it, as densely: the
    head's points, faces, eyes and the groom (counts, points, radius)."""
    sphere = trimesh.creation.icosphere(subdivisions=4, radius=0.09)
    points, faces = np.asarray(sphere.vertices), np.asarray(sphere.faces)
    eyes = np.array([[0.032, 0.0, 0.07], [-0.032, 0.0, 0.07]])
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(hair, "GUIDES", TOY_GUIDES)
        patch.setattr(hair, "DENSITY", {name: value / TOY_THIN for name, value in hair.DENSITY.items()})
        patch.setattr(hair, "RADIUS", hair.RADIUS * TOY_THIN)
        return points, faces, eyes, hair.combed(points, faces, eyes, TOY_STYLE)


def toy_measured(counts, points, head, faces, eyes, radius, parts):
    """`hair.measured`'s `parts` of a groom on the toy head, rendered from above at TOY_READ."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(hair, "TOP_READ", {**hair.TOP_READ, **TOY_READ})
        return hair.measured(counts, points, head, faces, eyes, TOY_STYLE, radius, parts)


@functools.lru_cache(maxsize=1)
def toy_measures():
    """Every measure of the combed toy bob."""
    head, faces, eyes, (counts, points, radius) = toy_groom()
    return toy_measured(counts, points, head, faces, eyes, radius, tuple(hair.MEASURES))


def tube_skin(radius, start, end, sections=48):
    """A dense tube's surface from `start` to `end` along x (points, faces)."""
    tube = trimesh.creation.cylinder(radius=radius, segment=[start, end], sections=sections)
    tube = tube.subdivide_to_size(0.002)
    return np.asarray(tube.vertices), np.asarray(tube.faces)


def toy_hands():
    """Two toy hands (the posture test's welded toy left hand, its thumb out and fingers fanned, and its mirror across
    z, the right, 1 m away), each carried by its Hand joint and its forearm by its ForeArm's: points, faces, weights,
    names and bind."""
    from tools.characters.posture import test_a_relaxed_clip_hangs_its_arms_and_looks_ahead as posture_test
    one, one_faces, hand, _ = posture_test.toy_hand()
    points = np.concatenate([one, one * [1.0, 1.0, -1.0] + [1.0, 0.0, 0.0]])
    faces = np.concatenate([one_faces, one_faces[:, ::-1] + len(one)])
    names = np.array(["LeftForeArm", "LeftHand", "RightForeArm", "RightHand"])
    weights = np.zeros((len(points), 4))
    weights[:len(one), 1], weights[:len(one), 0] = hand, ~hand
    weights[len(one):, 3], weights[len(one):, 2] = hand, ~hand
    bind = np.tile(np.eye(4), (4, 1, 1))
    bind[:, :3, 3] = [[-0.25, 0.0, 0.0], [0.0, 0.0, 0.0], [0.75, 0.0, 0.0], [1.0, 0.0, 0.0]]
    return points, faces, weights, names, bind


@pytest.mark.parametrize("case", ["laid on the mean", "hair combed on its head", "hair rooted off the scalp",
                                  "hair before the eyes", "hair leaving the crown bald", "hair in a clump",
                                  "hair parted wide", "hair with a gap in its roots", "hair with a hard hairline",
                                  "hair as thick as cord", "hair cut blunt", "hair standing out round the ears",
                                  "hair draped over a snag",
                                  "hair kept out",
                                  "ring round its finger",
                                  "watch round its wrist", "chain round the neck", "ring pushed in",
                                  "chain carried by the skin", "fingers relaxed", "a sky metered at the person",
                                  "developed in PBR Neutral", "a photo's capture read", "the twin exposed by its photo",
                                  "the twin framed as its photo"])
def test_a_whole_person_wears_its_own_skin_hair_and_jewellery(case):
    if case == "developed in PBR Neutral":  # Blender 5.2's own PBR Neutral of these greys and colours, 2026-12-05
        assert twin.VIEW == ("Khronos PBR Neutral", "None")
        shown = twin.neutral([[0.18] * 3, [0.5] * 3, [0.7, 0.6, 0.5], [1.5, 1.4, 1.3], [3.0] * 3, [2.0, 0.5, 0.2]])
        blender = [[0.1409] * 3, [0.4633] * 3, [0.66, 0.5637, 0.4632], [0.9377, 0.8839, 0.8245], [0.9762] * 3,
                   [0.9593, 0.3223, 0.1945]]
        assert np.abs(shown - np.array(blender)).max() < 0.006
        assert twin.neutral_grey_inverse(0.46) == pytest.approx(0.5, abs=1e-4)
    if case == "a photo's capture read":  # a grey backdrop, a person 300 of 400 rows tall, her soles 40 rows up
        photo = np.full((400, 200, 3), (191, 185, 182), np.uint8)
        photo[60:360, 70:130] = (60, 90, 120)
        found = twin.capture_of(photo)
        assert (found["photo_share"], found["photo_under"]) == (0.75, 0.1)
        assert found["backdrop_srgb"] == [191.0, 185.0, 182.0]
        assert found["backdrop_linear"] == pytest.approx(twin.to_linear([191, 185, 182]).tolist(), abs=1e-4)
    if case == "the twin exposed by its photo":  # the backdrop band at 0.1 linear against the photo's sRGB 190
        stops = twin.stops_to(np.full((50, 3), 0.1), np.full((50, 3), 190.0))
        assert twin.neutral(np.full(3, 0.1 * 2.0 ** stops))[0] == pytest.approx(twin.to_linear(190.0), abs=1e-4)
        tee, jeans = twin.stops_to(np.full((9, 3), 0.2), [240.0] * 3), twin.stops_to(np.full((9, 3), 0.02), [90.0] * 3)
        fitted, gain = twin.exposure_fitted({"backdrop": np.full((9, 3), 0.1), "tee": np.full((9, 3), 0.2),
                                             "jeans": np.full((9, 3), 0.02)},
                                            {"backdrop": [190.0] * 3, "tee": [240.0] * 3, "jeans": [90.0] * 3})
        assert fitted == pytest.approx((tee + jeans) / 2.0)  # her regions' mean, not the backdrop's
        assert gain == pytest.approx(2.0 ** (stops - fitted))  # the backdrop's albedo carries the rest
    if case == "the twin framed as its photo":  # a 1.6 m person filling 0.8 of the frame, 0.05 of it under her soles
        capture = {"photo_share": 0.8, "photo_under": 0.05, "camera_share": 0.7, "lens_mm": 85.0}
        found = twin.framing(0.0, 1.6, capture)
        seen = 2.0  # the frame's height at her
        bottom = found["eye_m"] + found["shift"] * seen - seen / 2.0
        assert found["distance_m"] == pytest.approx(seen * 85.0 / 36.0)  # an 85 mm lens on a 36 mm upright sensor
        assert found["eye_m"] == pytest.approx(1.12)
        assert (0.0 - bottom) / seen == pytest.approx(0.05)  # her soles where the photo's are
        assert (1.6 - bottom) / seen == pytest.approx(0.85)  # her crown 0.8 of the frame over them
    if case == "a sky metered at the person":
        even = np.ones((64, 128, 3))
        found = meter.metered(even, 37.0)
        assert found["front"] == pytest.approx([math.pi] * 3, rel=0.01)
        assert found["ground"] == pytest.approx([math.pi] * 3, rel=0.01)
        assert meter.exposure_of(found) == pytest.approx(0.0, abs=0.02)
        assert meter.exposure_of(meter.metered(even * 4.0, 0.0)) == pytest.approx(-2.0, abs=0.02)
        way, _ = meter.directions(128, 64)
        patch = np.zeros((64, 128, 3))
        patch[way @ [1.0, 0.0, 0.0] > np.cos(np.radians(20.0))] = 1.0  # a bright patch along +x of the panorama
        assert meter.metered(patch, 90.0)["front"][0] > 0.3  # turned onto the camera's side: it lights the card
        assert meter.metered(patch, -90.0)["front"][0] < 0.01  # turned behind the card: it does not
        warm = meter.metered(even * [2.0, 1.0, 0.5], 0.0)
        assert np.ptp(meter.balance_of(warm) * warm["front"]) < 1e-9
        canopy = {"from_degrees": 10.0, "to_degrees": 30.0, "gain": 0.15}
        shade = meter.canopied(even, canopy)
        height = way[..., 2]
        assert np.all(shade[height < np.sin(np.radians(10.0)), 0] == 1.0)  # the horizon and the ground lit as before
        assert np.all(shade[height > np.sin(np.radians(30.0)), 0] == pytest.approx(0.15))  # the sky overhead held back
        under = meter.metered(shade, 37.0)
        assert under["ground"][0] < 0.6 * under["front"][0]  # less light from above than towards the camera
        canopied = meter.metered(even, 37.0, canopy)  # the face metered in the shade, nothing before it
        assert canopied["front"] == pytest.approx(under["front"]) and canopied.keys() == under.keys()
    if case == "laid on the mean":
        mean, weights = toy_mean()
        arm = weights[:, 1] > 0.5
        low = mean.copy()
        turn = trimesh.transformations.rotation_matrix(np.radians(15.0), [0, 0, 1], point=[0.2, 1.45, 0.0])
        low[arm] = trimesh.transform_points(low[arm], turn)
        low = low * 0.95 + [0.0, 0.0, 0.05]
        scale, shift = whole.laid(low, mean, weights[:, 0] > 0.5)
        assert scale == pytest.approx(1.0 / 0.95)
        turns = whole.limb_turns(low * scale + shift, mean, weights, NAMES)
        back = whole.posed_like_mean(low * scale + shift, weights, turns)
        assert np.abs(back - mean).max() < 1e-6
    if case == "hair draped over a snag":  # two hanging strands heading down beside a head, one held by the skin
        place = np.array([[0.08, 0.0, 0.0], [0.0, 0.0, -0.08]])
        moved = place + [[0.0, -0.0001, 0.0], [0.0, -hair.STEP_M, 0.0]]
        down = np.tile([0.0, -1.0, 0.0], (2, 1))
        out = hair.draped(moved, place, down, np.array([True, True]), np.zeros(3))
        assert out[0] == pytest.approx(moved[0] + [0.5 * hair.STEP_M, 0.0, 0.0])
        assert out[1] == pytest.approx(moved[1])
    if case == "fingers relaxed":
        points, faces, weights, names, bind = toy_hands()
        moved, tones, joints = whole.relaxed_hands(points, faces, weights, names, bind)
        for side, hand in (("Left", weights[:, 1] > 0.5), ("Right", weights[:, 3] > 0.5)):
            tips = hand & ((points[:, 0] % 1.0) > 0.15)
            assert (moved[tips, 1] - points[tips, 1]).mean() < -0.02  # towards the palm (-y)
            palm = hand & ((points[:, 0] % 1.0) > 0.03) & ((points[:, 0] % 1.0) < 0.06) & \
                (np.abs(np.abs(points[:, 2]) - 0.008) < 0.008)
            assert np.abs(moved[palm] - points[palm]).max() < 1e-3
            assert tones[tips, 0].min() > tones[palm, 0].max()
            assert f"{side}HandThumbEnd" in joints
        assert np.abs(moved[weights[:, 0] > 0.5] - points[weights[:, 0] > 0.5]).max() == 0.0  # the forearm kept
    if case == "hair kept out":
        sphere = trimesh.creation.icosphere(subdivisions=4, radius=0.1)
        points = np.array([[0.0, 0.09, 0.0], [0.105, 0.0, 0.0], [0.0, 0.0, 0.1005]])
        moved, short = whole.pushed_out(points, np.asarray(sphere.vertices), np.asarray(sphere.faces),
                                        np.full(3, 0.002))
        radii = np.linalg.norm(moved, axis=1)
        assert radii[0] > 0.1015 and radii[2] > 0.1015
        assert moved[1] == pytest.approx(points[1])
        assert short == pytest.approx(0.012, abs=0.001)
    if case in ("ring round its finger", "ring pushed in"):
        skin, faces = toy_hand()
        points, _, _ = jewellery.ring(skin, faces, skin, np.zeros(3), 1)
        centre = points.mean(axis=0)
        assert centre[2] == pytest.approx(-0.013, abs=0.002)  # the ring finger, next to the little one
        assert 0.1 < centre[0] < 0.13  # on the finger, not round the palm
        inner = np.hypot(points[:, 1] - centre[1], points[:, 2] - centre[2]).min()
        assert inner >= 0.0075 * 1.25 + jewellery.RING["clear"] - 2e-4
        frames = np.repeat(points[None], 3, axis=0)
        if case == "ring pushed in":
            frames[-1] = centre + (frames[-1] - centre) * np.array([1.0, 0.6, 0.6])
        into = jewellery.deepest(frames, np.repeat(skin[None], 3, axis=0), faces)
        found = {"into the skin mm": {"left_ring": round(into * 1000.0, 2)}}
        assert bool(jewellery.faults(found)) == (case == "ring pushed in"), found
    if case == "watch round its wrist":
        skin, _ = tube_skin(0.03, [0.0, 0.0, 0.0], [0.0, -0.25, 0.0])
        made = jewellery.watch(skin, np.array([0.0, 0.0, 0.0]), np.array([0.0, -0.25, 0.0]),
                               np.array([1.0, 0.0, 0.0]))
        strap = made["strap"][0]
        assert np.hypot(strap[:, 0], strap[:, 2]).min() >= 0.03 + jewellery.WATCH["clear"] - 1e-4
        assert made["case"][0][:, 0].min() > 0.03  # on the back of the wrist (+x), outside the strap
    if case == "chain round the neck":
        neck, faces = tube_skin(0.05, [0.0, 1.3, 0.0], [0.0, 1.7, 0.0])
        points, _, _ = jewellery.necklace(neck, faces, np.array([0.0, 1.5, 0.0]), np.array([0.0, 1.25, 0.0]))
        radii = np.hypot(points[:, 0], points[:, 2])
        assert radii.min() >= 0.05 + jewellery.CHAIN["clear"] - 2e-4  # the tube's own facets
        assert radii.max() < 0.05 + jewellery.CHAIN["clear"] + 2.0 * jewellery.CHAIN["wire"] + 1e-3
        assert points[:, 1].min() < points[:, 1].max() - 0.04  # it falls at the front
    if case == "chain carried by the skin":
        neck, faces = tube_skin(0.05, [0.0, 1.3, 0.0], [0.0, 1.7, 0.0])
        points, _, _ = jewellery.necklace(neck, faces, np.array([0.0, 1.5, 0.0]), np.array([0.0, 1.25, 0.0]))
        turn = trimesh.transformations.rotation_matrix(np.radians(20.0), [1, 0, 0], point=[0.0, 1.3, 0.0])
        frames = np.stack([neck, trimesh.transform_points(neck, turn)])
        carried = whole.skin_carried(whole.skin_bound(points, neck, faces), frames, faces)
        assert len(carried) == 2
        assert np.abs(carried[1] - trimesh.transform_points(points, turn)).max() < 1e-3
    if case in ("hair combed on its head", "hair rooted off the scalp", "hair before the eyes",
                "hair leaving the crown bald", "hair in a clump", "hair parted wide", "hair with a gap in its roots",
                "hair with a hard hairline", "hair as thick as cord", "hair cut blunt",
                "hair standing out round the ears"):
        head, faces, eyes, combed = toy_groom()
        counts, points = combed[0], combed[1].copy()
        strands = points.reshape(len(counts), -1, 3)
        widths = combed[2].reshape(len(counts), -1)
        _, centre, _ = hair.head_frame(head, eyes)
        if case == "hair rooted off the scalp":
            strands[0] += 0.004 * strands[0, 0] / np.linalg.norm(strands[0, 0])  # 4 mm out from the round head
        if case == "hair before the eyes":
            strands[1, -4:] = eyes[0] + [0.0, 0.0, 0.01]
        if case == "hair in a clump":
            strands[:1500] = strands[0] + np.random.default_rng(0).normal(0.0, 0.0003, (1500, 1, 3))
        if case == "hair as thick as cord":  # three times a hair's thickness (the old groom's, 240 um across)
            widths = widths * 3.0
        if case == "hair cut blunt":  # every hanging strand ending at one height
            low = eyes[:, 1].mean() - hair.OUTLINE_READ["under_eyes_m"]
            ends = strands[:, -1, 1]
            strands[..., 1] = np.maximum(strands[..., 1], np.median(ends[ends < low]) + 0.01)
        if case == "hair standing out round the ears":  # on her right, the hair under the ears' tops 12 mm further out
            strands[..., 0] -= 0.012 * ((strands[..., 1] < eyes[:, 1].mean() + 0.01) & (strands[..., 0] < -0.05))
        kept = np.ones(len(strands), dtype=bool)
        if case == "hair leaving the crown bald":
            kept = strands[:, 0, 1] < 0.07
        if case == "hair parted wide":  # no root within 3 mm of the parting: a bare band along it
            line, _ = hair.parting_line(head, faces, eyes, TOY_STYLE)
            kept = cKDTree(line).query(strands[:, 0])[0] > 0.003
        if case == "hair with a gap in its roots":  # a root-free patch 1 cm across at the back of the head
            kept = np.linalg.norm(strands[:, 0] - [0.0, 0.05, -0.075], axis=1) > 0.005
        if case == "hair with a hard hairline":  # every root under its full density's height taken away
            kept = hair.over_hairline(strands[:, 0], eyes, centre) > hair.HAIRLINE_RAMP_M
        strands, widths = strands[kept], widths[kept]
        counts = np.full(len(strands), strands.shape[1])
        # every check on the combed bob; each broken groom read again by its own check only
        part = {"hair combed on its head": tuple(hair.MEASURES), "hair rooted off the scalp": ("roots",),
                "hair before the eyes": ("dense",), "hair leaving the crown bald": ("top",),
                "hair in a clump": ("dense",), "hair parted wide": ("top",), "hair with a gap in its roots": ("gap",),
                "hair with a hard hairline": ("hairline",), "hair as thick as cord": ("thickness",),
                "hair cut blunt": ("cut",), "hair standing out round the ears": ("outline",)}[case]
        found = {**toy_measures(), **toy_measured(counts, strands.reshape(-1, 3), head, faces, eyes,
                                                  widths.reshape(-1), part)}
        named = {"hair combed on its head": "", "hair rooted off the scalp": "roots off the scalp",
                 "hair before the eyes": "in front of the eyes", "hair leaving the crown bald": "bare",
                 "hair in a clump": "clump", "hair parted wide": "bare", "hair with a gap in its roots":
                 "gap in the roots", "hair with a hard hairline": "hard hairline",
                 "hair as thick as cord": "thicker than a hair", "hair cut blunt": "blunt cut",
                 "hair standing out round the ears": "ledge"}[case]
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(hair, "HAIR_RADIUS_LIMIT_M", hair.HAIR_RADIUS_LIMIT_M * TOY_THIN)
            for name, limit in TOY_TOP.items():
                patch.setattr(hair, name, limit)
            lines = hair.faults(found)
        assert (lines == []) if not named else any(named in line for line in lines), (found, lines)
