"""Each worn garment gate (#223 garment foundation step 1) turns red on its own fault and stays green without it, on
small made meshes. Breaks (each applied once, seen red, reverted), in worn_checks: `crossing_edges` ending the edge past
its end point (a sheet ending 1 cm short of another counted as crossing it); the open
edge summed without closing each rim loop; `stretched_share` reading `now` as `rest`; `tiny_faces` with the reference's
area left out; `outside_share` casting its rays inward; `walls` joining every surface into one stack (a lined slab's
four surfaces read as one wall); `sleeve_gap` measuring the gap from the picture's top instead of the armpit;
`underarm_squeeze` counting every face as underarm; `neck`'s shoulder read off the whole body's top; `hem_over`
reading the hem's highest point for its median; `forearm_bare` counting a hit at any distance; `judged` with its
limit's sides swapped."""
import numpy as np
import pytest

from tools.characters.generated import worn_checks as wc


def sheet(size=1.0, cells=4, y=0.0, z=0.0):
    """A flat square sheet of `cells` x `cells` quads in x and y, lying at depth `z`, its corner at height `y`."""
    grid = np.linspace(0.0, size, cells + 1)
    xs, ys = np.meshgrid(grid, grid, indexing="ij")
    points = np.stack([xs.ravel(), ys.ravel() + y, np.full(xs.size, z)], 1)
    faces = []
    for i in range(cells):
        for j in range(cells):
            a, b, c, d = i * (cells + 1) + j, (i + 1) * (cells + 1) + j, (i + 1) * (cells + 1) + j + 1, \
                i * (cells + 1) + j + 1
            faces += [[a, b, c], [a, c, d]]
    return points, np.array(faces)


def tube(radius=0.05, length=0.3, around=16, along=6, y0=0.0):
    """An open tube round the y axis (a sleeve or a trouser leg), its rims at y0 and y0 + length."""
    angle = np.linspace(0, 2 * np.pi, around, endpoint=False)
    heights = np.linspace(y0, y0 + length, along + 1)
    points = np.array([[radius * np.cos(a), h, radius * np.sin(a)] for h in heights for a in angle])
    faces = []
    for ring in range(along):
        for k in range(around):
            a, b = ring * around + k, ring * around + (k + 1) % around
            faces += [[a, b + around, b], [a, a + around, b + around]]  # wound with its normals out
    return points, np.array(faces)


def crossings():
    flat, faces = sheet()
    upright = flat[:, [0, 2, 1]] + [0.0, 0.37, -0.5]  # a sheet standing through the flat one's middle
    apart = flat + [0.0, 0.0, 0.2]
    rumpled = flat + [0.0, 0.0, 0.0] + np.random.default_rng(wc.SEED).normal(0, 0.03, flat.shape) * [0, 0, 1]
    short = upright + [0.0, 0.0, -0.51]  # standing under the flat sheet, its top edges ending 1 cm short of it
    return [wc.crossing_edges(rumpled, faces), wc.crossing_edges(flat, faces, upright, faces) > 0,
            wc.crossing_edges(flat, faces, apart, faces), wc.crossing_edges(short, faces, flat, faces)]


def open_edge():
    flat, faces = sheet(size=1.0)
    return round(wc.open_edge_m(flat, faces), 6)


def tears():
    flat, faces = sheet()
    pulled = flat.copy()
    pulled[flat[:, 0] > 0.99, 0] += 1.0  # the last column pulled out: its row of faces stretched
    squashed = flat * [1.0, 0.001, 1.0]
    return [wc.stretched_share(flat, flat, faces), wc.stretched_share(flat, pulled, faces) > 0,
            wc.tiny_faces(flat, faces, flat), wc.tiny_faces(squashed, faces, flat)]


def outside():
    outer, outer_faces = tube(radius=0.06)
    inner_in, _ = tube(radius=0.05, along=6)
    inner_out, _ = tube(radius=0.08, along=6)
    return [wc.outside_share(inner_in, outer, outer_faces, every=1)[0],
            wc.outside_share(inner_out, outer, outer_faces, every=1)[0] > 0.5]


def walls():
    guide, guide_faces = sheet(size=0.4, cells=8)
    guide = guide + [-0.2, 0.0, 0.0]
    slab = [guide + [0, 0, -0.001], guide + [0, 0, -0.003]]  # one wall: two surfaces 2 mm apart under the sheet
    lined = slab + [guide + [0, 0, -0.005], guide + [0, 0, -0.007]]  # a lining slab 2 mm under it
    over_skin = slab + [guide + [0, 0, -0.03]]  # the skin 3 cm under the wall is no part of it
    figures = []
    for stack in (slab, lined, over_skin):
        points = np.concatenate(stack)
        faces = np.concatenate([guide_faces + k * len(guide) for k in range(len(stack))])
        found = wc.walls(points, faces, guide, guide_faces)
        figures.append((round(found["two_walls_share"], 2), round(wc.thickness_miss(found, 0.002), 4)))
    return figures


def picture_gap():
    alpha = np.zeros((100, 100), bool)
    alpha[10:90, 40:60] = True  # the trunk
    alpha[10:90, 10:20] = alpha[10:90, 80:90] = True  # a sleeve each side, apart from the trunk
    alpha[10:40, 20:40] = alpha[10:40, 60:80] = True  # the shoulders joining them down to row 40
    found = wc.sleeve_gap(alpha, 0.01, 35)
    return [round(found["right"]["opens_below_armpit_m"], 2), round(found["right"]["wide_below_m"], 2)]


def squeeze():
    flat, faces = sheet()
    share = np.where(flat[:, 0] > 0.6, 0.5, 0.0)  # the right columns are the underarm
    crushed = flat.copy()
    crushed[:, 1] = np.where(flat[:, 0] > 0.6, flat[:, 1] * 0.2, flat[:, 1])
    found = wc.underarm_squeeze(flat, [crushed], faces, share)
    return [found["underarm_squeezed"] > found["rest_squeezed"], round(found["rest_area_p5"], 2)]


def neck_measured():
    rng = np.random.default_rng(wc.SEED)
    neck = rng.uniform([-0.05, 1.40, -0.05], [0.05, 1.50, 0.05], (4000, 3))  # a neck 10 cm wide up to the chin
    shoulders = rng.uniform([-0.20, 1.35, -0.05], [0.20, 1.44, 0.05], (8000, 3))  # wide up to 1.44
    found = wc.neck(np.concatenate([neck, shoulders]), 1.50)
    return [round(found["chin_to_shoulder_m"], 2), round(found["neck_column_m"], 2)]


def hem_measured():
    leg, faces = tube(radius=0.06, length=0.6, y0=0.20)
    leg[:, 1] += 0.2 * leg[:, 0] * (leg[:, 1] < 0.21)  # the hem tilted: 1.2 cm higher at its back than its front
    hem = wc.hem_loops(leg, faces, 1)[0]
    body, _ = tube(radius=0.04, length=0.4, y0=0.0)
    ring = wc.ring_points(body + [0.1, 0, 0], 1, 0.20, band=0.04)
    over = wc.hem_over(hem, ring, [leg, leg - [0, 0.05, 0]], [body + [0.1, 0, 0]] * 2)
    return [len(hem), [round(value, 3) for value in over]]


def forearm():
    arm, arm_faces = tube(radius=0.04, length=0.3)
    sleeve, sleeve_faces = tube(radius=0.06, length=0.2, y0=0.12)
    far, far_faces = tube(radius=0.5, length=0.3)
    every = np.arange(len(arm))
    return [round(wc.forearm_bare(arm, arm_faces, every, [(sleeve, sleeve_faces)]), 2),
            round(wc.forearm_bare(arm, arm_faces, every, [(far, far_faces)]), 2)]


def judging():
    return [wc.judged("layer_crossing_edges", 0), wc.judged("layer_crossing_edges", 3),
            wc.judged("two_walls_share", 0.99), wc.judged("two_walls_share", 0.5)]


@pytest.mark.parametrize("case, made_value, wanted", [
    ("a rumpled sheet does not cross itself; a sheet standing through another crosses it, one lying apart or ending "
     "short of it does not", crossings, [0, True, 0, 0]),
    ("a 1 m square's open edge is its 4 m rim", open_edge, 4.0),
    ("a sheet at its rest is not torn, a row pulled out is; a face squashed under 1% of its made area is tiny",
     tears, [0.0, True, 0, 32]),
    ("an inner tube under the outer one is covered, one standing out through it is outside", outside, [0.0, True]),
    ("one 2 mm wall reads as two surfaces at 2 mm; a lined slab reads as four surfaces 6 mm deep; the skin under it is no wall", walls,
     [(1.0, 0.0), (0.0, 0.004), (1.0, 0.0)]),
    ("the gap opens 5 cm under the armpit (row 40 against 35) and is 20 cm wide 6 cm lower", picture_gap,
     [0.05, 0.2]),
    ("crushed underarm faces are squeezed past the rest, which keeps its area", squeeze, [True, 1.0]),
    ("the chin 6 cm over the shoulders' top, the neck 6 cm down to where the body is 20 cm wide", neck_measured,
     [0.06, 0.06]),
    ("a trouser hem 20 cm up over a ring at 20 cm sits on it, 5 cm lower in the next frame", hem_measured,
     [16, [0.0, -0.05]]),
    ("a forearm in its sleeve is bare only past the cuff; a sleeve 46 cm off covers nothing", forearm,
     [0.43, 1.0]),
    ("a gate's limit judges its side: crossings at most 0, two walls at least 95%", judging,
     ["green", "red", "green", "red"]),
])
def test_each_cloth_gate_turns_red_on_its_own_fault(case, made_value, wanted):
    assert made_value() == wanted, case
