"""The launch kit (the pad): a launch site's big pieces built in code at their real size, every piece one mesh `geo`
of named parts for the place's palette (cockpit_kit.written), so the launch mount, the tower's stair and the ground
round it are clean turned and straight solids, never a picture-made lump or a stack of boxes.

    write(path, kind, sizes)    the piece of `kind` (KINDS) with its `sizes` written as a USD file at `path`; its parts

Every piece is built standing up (y up, its foot on y = 0, centred on x = z = 0 unless said) and written as built.

- `launch_ring`: the round launch mount: a ring on upright square columns over a round plinth and flame diverter, its clamps, hoses down to the
  deck and orange-lit hardware boxes round its rim; parts ring, leg, plinth, clamp, hose, glow.
- `railing`: a square platform's railing round its edge (posts, top and middle rails); part rail.
- `flood_head`: a floodlight's head, a frame of `columns` x `rows` round lamps facing +z; parts frame, lamp.
- `water`: a harbour's water, one slab `wide` x `deep` and `depth` deep, its top at y = 0, shaded flat (its top's
  normals straight up: the pad's harbour laid as blocks drew smooth, each chamfered corner's lean spread over strips
  kilometres long, and the near water mirrored the city in a patch cut off by a ruler-straight edge); part water.
- `coast`: a stretch of coast round a harbour (2099 #161, the owner: "zero terrain", the pad on a flat plane with no
  land, shore or sea round it): one closed solid `wide` (x, centred) whose shoreline wobbles about z = 0 (the
  waterline y = 0, seeded), its land rolling inland (-z) `deep` metres in seeded hills up to `rise` over a `shore`
  band (a beach or rock edge rising to its `berm`), its sea bed sinking seaward (+z) `sea` metres out to `depth`
  under the water; each `site` [x, z, radius, height] levelled at its height and eased into the land round it (a
  launch site's deck); parts land and shore (the shore band and the sea bed: a sand or rock look). Lay `water` over it
  for the sea itself.
- `door_wall`: a flat wall `wide` (x, centred) by `high` (y, its foot on 0) and `thick` (z, centred) holding a
  doorway of a door's own outline (`rows`: [up, left, right] from its sill up, across from the doorway's middle, which
  stands on the wall's x = 0, as a join reads a leaf's middle): the access arm's end
  cut to the capsule's round hatch (2099 #161), so the walkway's door is the hatch's shape, never a rectangle the
  hatch is seated in; one closed solid, part frame. Its doorway is recorded as the place's (`doorways`), so a
  neighbour place joins it there (area/).

- `switchback`: a launch tower's steel stair (2099 #161: pad@30's stair stacked every flight in one lane, none climbable):
  two lanes either side of a well, the flights climbing them in turn between landings across both lanes at each end,
  so every flight has two flights' rise over it; each of its `levels` a landing at that height open on its +z side,
  where the level's deck meets it; treads square edged with a nosing, closed under their risers, on stringers; rails
  along every flight and round each landing that is no level's; `guard` rails round the top's opening; `open` the
  top landing's sides a floor meets flush, left unrailed. Its foot and its levels' landings (`ways`) are marked on it
  by `kit`, so the check's walkway measure must join them all.

    doorways(kind, sizes)       a piece's doorways in its own frame ({key: sill middle, inward, wide, sill, head})
    ways(kind, sizes)           where a walker must get to on a piece, in its own frame ({label: (x, y, z)})
"""
import math

import numpy as np
import trimesh

from score.stages.place_build.cockpit_kit import about, box, moved, oriented, outline_slab, piece, tube, turned, written

UP = about("x", -90)
STAIR_RISE = 0.19  # the highest riser a switchback's flight takes (an industrial stair's, about 7.5 in)


def stood(pieces, offset=(0.0, 0.0, 0.0)):
    """Turned pieces (axis z) stood up along y and moved by `offset`."""
    return moved(pieces, UP, offset)


def launch_ring(outer=6.2, inner=3.4, top=6.0, thick=1.3, legs=6, clamps=12, hoses=3, column=1.3, skirt=False,
                pads=()):
    """The launch mount (2099 #161: the concept's heavy steel table under the ship, where slanted round legs read as a
    lander): a ring `outer` x `inner` with its top at `top` on `legs` upright square columns `column` across, tied by a
    ring girder at half height, over a round plinth with the flame diverter's steel cone under the ring's opening,
    `clamps` clamps on its top, its rim's hardware boxes lit orange, and `hoses` hoses down to the deck. With `skirt`
    the girder is a closed wall from the plinth up to the ring (the flame pit's wall, #243: suite 1 found the pit under
    the pad's ring walkable and open to the outside under its girder, 2026-11-30), and a lid closes the pit under the
    ring's opening (the pad's pit looked out past the ship's uneven base): no one walks or sees into the pit. Each of
    `pads` ([x0, z0, x1, z1, rise]) is a hold-down plate on the ring's top, `rise` metres high, under a ship's leg
    standing higher than the rest (2099's pad: the made rocket's leg at 52 degrees stands 3 cm over the ring's top, so
    it stood on 27% of its foot)."""
    low = top - thick
    found = stood(turned("ring", [(inner, low), (outer, low), (outer, top), (inner, top), (inner, low)], segments=96))
    found += stood(turned("plinth", [(0.0, 0.0), (outer + 3.0, 0.0), (outer + 2.8, 0.35), (0.0, 0.35)], segments=96))
    found += stood(turned("leg", [(0.0, 0.35), (inner - 0.3, 0.35), (inner - 0.3, 0.75), (0.35, low - 1.4),
                                  (0.0, low - 1.4)], segments=64))
    middle = (inner + outer) / 2
    girder = low * 0.5
    foot, head = (0.35, low) if skirt else (girder - 0.45, girder + 0.45)
    found += stood(turned("leg", [(middle - 0.35, foot), (middle + 0.35, foot), (middle + 0.35, head),
                                  (middle - 0.35, head), (middle - 0.35, foot)], segments=96))
    if skirt:  # the pit's lid under the ring's opening, so no look leaves the pit past a ship's uneven base either
        found += stood(turned("ring", [(0.0, low - 0.1), (inner, low - 0.1), (inner, low), (0.0, low)], segments=96))
    half = column / 2
    for number in range(legs):
        angle = 360.0 * (number + 0.5) / legs
        found += moved(box("leg", (middle - half, 0.35, -half), (middle + half, low + 0.05, half), 0.06),
                       about("y", -angle))
        found += moved(box("clamp", (middle - half - 0.15, 0.35, -half - 0.15), (middle + half + 0.15, 1.1, half + 0.15),
                           0.04), about("y", -angle))
    for x0, z0, x1, z1, rise in pads:
        found += box("clamp", (x0, top, z0), (x1, top + rise, z1), min(0.004, rise / 4))
    for number in range(clamps):
        angle = 2 * math.pi * number / clamps
        clamp = box("clamp", (-0.35, top, inner + 0.45), (0.35, top + 0.8, inner + 1.35), 0.04)
        found += moved(clamp, about("y", -math.degrees(angle) + 90))
    for number in range(clamps * 2):
        angle = 2 * math.pi * (number + 0.25) / (clamps * 2)
        lit = box("glow", (-0.18, low + 0.35, outer - 0.02), (0.18, low + 0.6, outer + 0.1), 0.02)
        found += moved(lit, about("y", -math.degrees(angle) + 90))
        if number % 2 == 0:
            housing = box("clamp", (-0.5, low + 0.7, outer - 0.05), (0.5, top - 0.2, outer + 0.3), 0.03)
            found += moved(housing, about("y", -math.degrees(angle) + 90))
    for number in range(hoses):
        angle = math.radians(200.0 + 40.0 * number)
        out = np.array([math.cos(angle), 0.0, math.sin(angle)])
        path = [out * (outer + 0.25) + np.array([0.0, low + 0.3, 0.0])]
        for step in range(1, 9):
            share = step / 8
            reach = outer + 0.25 + share * 6.0
            height = (low + 0.3) * (1.0 - share) ** 2 + 0.55 * (1 - (1.0 - share) ** 2)
            path.append(out * reach + np.array([0.0, max(height, 0.55), 0.0]))
        found += tube("hose", path, 0.2, 12)
    return found


def railing(wide=10.6, deep=10.6, high=1.1, spacing=1.5, bar=0.035):
    """A railing round a `wide` x `deep` platform's edge (centred on x = z = 0, standing on y = 0): posts every
    `spacing` metres or less, a top rail at `high` and a middle rail."""
    corners = [(-wide / 2, -deep / 2), (wide / 2, -deep / 2), (wide / 2, deep / 2), (-wide / 2, deep / 2)]
    found = []
    for number, (x0, z0) in enumerate(corners):
        x1, z1 = corners[(number + 1) % 4]
        length = math.hypot(x1 - x0, z1 - z0)
        posts = max(2, math.ceil(length / spacing) + 1)
        for post in range(posts - 1):
            share = post / (posts - 1)
            x, z = x0 + (x1 - x0) * share, z0 + (z1 - z0) * share
            found += tube("rail", [(x, 0.0, z), (x, high, z)], bar, 8)
        for height in (high, high * 0.5):
            found += tube("rail", [(x0, height, z0), (x1, height, z1)], bar, 8)
    return found


def flood_head(columns=3, rows=3, lamp=0.6, gap=0.12):
    """A floodlight's head: a frame plate with `columns` x `rows` round lamps `lamp` across facing +z, its foot on
    y = 0, centred on x."""
    pitch = lamp + gap
    wide, high = columns * pitch + gap, rows * pitch + gap
    found = box("frame", (-wide / 2, 0.0, -0.25), (wide / 2, high, 0.0), 0.03)
    for column in range(columns):
        for row in range(rows):
            x = -wide / 2 + gap + pitch * column + lamp / 2
            y = gap + pitch * row + lamp / 2
            found += moved(turned("frame", [(0.0, 0.0), (lamp / 2 + 0.03, 0.0), (lamp / 2 + 0.03, 0.12),
                                            (0.0, 0.12)], segments=24), None, (x, y, 0.0))
            found += moved(turned("lamp", [(0.0, 0.1), (lamp / 2 - 0.02, 0.1), (lamp / 2 - 0.05, 0.16),
                                           (0.0, 0.17)], segments=24, smooth=True), None, (x, y, 0.0))
    return found


WATER_LINES = (0.0, 0.01, 0.025, 0.06, 0.15, 0.4, 1.0)  # shares of the half width the water's grid lines stand at


def water(wide=12000.0, deep=12000.0, depth=3.0):
    """A harbour's water: a closed flat-shaded slab `wide` (x) by `deep` (z), `depth` deep, its top at y = 0,
    centred, its faces a grid finer near its middle (WATER_LINES), so the place laid on it has the water's corners
    round it (the check keeps a ground's faces by their corners near the place)."""
    across = np.unique([sign * share * wide / 2 for share in WATER_LINES for sign in (-1.0, 1.0)])
    along = np.unique([sign * share * deep / 2 for share in WATER_LINES for sign in (-1.0, 1.0)])
    count_x, count_z = len(across), len(along)
    grid_x, grid_z = np.meshgrid(across, along, indexing="ij")
    top = np.column_stack([grid_x.ravel(), np.zeros(grid_x.size), grid_z.ravel()])
    points = np.vstack([top, top - [0.0, depth, 0.0]])
    below = len(top)

    def at(column, row, under=False):
        return column * count_z + row + (below if under else 0)

    triangles = []
    for column in range(count_x - 1):
        for row in range(count_z - 1):
            corners = [at(column, row), at(column, row + 1), at(column + 1, row + 1), at(column + 1, row)]
            triangles += [[corners[0], corners[1], corners[2]], [corners[0], corners[2], corners[3]]]  # up
            under = [corner + below for corner in corners]
            triangles += [[under[0], under[2], under[1]], [under[0], under[3], under[2]]]  # down
    rim = ([at(column, 0) for column in range(count_x)] + [at(count_x - 1, row) for row in range(1, count_z)]
           + [at(column, count_z - 1) for column in range(count_x - 2, -1, -1)]
           + [at(0, row) for row in range(count_z - 2, 0, -1)])
    for here, there in zip(rim, rim[1:] + rim[:1]):
        triangles += [[here, here + below, there + below], [here, there + below, there]]
    triangles = np.asarray(triangles)
    corners = points[triangles]
    faces = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    outward = np.einsum("ij,ij->i", faces, corners.mean(axis=1) - [0.0, -depth / 2, 0.0]) >= 0
    triangles[~outward] = triangles[~outward][:, ::-1]
    from score.stages.place_build.cockpit_kit import piece
    return [piece("water", points, triangles, False)]


COAST_WAVES = 4  # the seeded sines summed for a coast's shoreline and its hills each


def seeded_waves(generator, count, longest, size):
    """A smooth seeded relief, a function of (x, z) in [-size, size]: `count` sines of wavelengths from `longest` down
    by halves, each at a random heading and phase, its amplitude halving with them."""
    waves = [(generator.uniform(0, 2 * math.pi), generator.uniform(0, 2 * math.pi), longest / 2 ** number,
              size / 2 ** number) for number in range(count)]
    total = sum(wave[3] for wave in waves)

    def relief(x, z):
        return sum(height * np.sin(2 * math.pi * (x * math.cos(heading) + z * math.sin(heading)) / length + phase)
                   for heading, phase, length, height in waves) * size / total

    return relief


RIDGE_SHARE = 0.35  # how much of a coast's rise its ridges and gullies (coast_heights) add or take


def coast_heights(x, z, wide, deep, sea, rise, shore, berm, depth, sites, seed):
    """A coast's surface height at (x, z) and how far inland of its shoreline each point is (metres; negative out
    at sea): the sea bed falling from the waterline to `depth` over the first quarter of `sea`, the shore band rising
    to `berm`, the hills inland rising to `rise` over a third of `deep` (coast's words), every site levelled."""
    generator = np.random.default_rng(seed)
    shoreline = seeded_waves(generator, COAST_WAVES, wide / 2, shore * 1.5)
    hills = seeded_waves(generator, COAST_WAVES, deep, 0.5)
    inland = shoreline(x, 0.0) - z
    out = np.clip(-inland / (sea * 0.25), 0.0, 1.0)
    height = np.where(inland <= 0, -depth * out * out * (3 - 2 * out), berm * np.clip(inland / shore, 0.0, 1.0))
    past = np.clip(inland - shore, 0.0, None)
    # Ridges and gullies over the rounded hills (a folded relief, sharp at its crests), so the skyline breaks
    # instead of running as smooth mounds (2099 #161, night judge: "smooth low-poly mounds ... no ridge detail").
    folds = seeded_waves(np.random.default_rng(seed + 11), COAST_WAVES, deep / 3, 1.0)
    ridges = 1.0 - np.abs(folds(x, z))
    height = height + rise * (1.0 - np.exp(-past / (deep / 3))) * (0.6 + hills(x, z) + RIDGE_SHARE * (ridges - 0.5))
    for across, along, radius, level in sites:
        reach = np.hypot(x - across, z - along)
        ease = np.clip((reach - radius) / (radius * 0.5), 0.0, 1.0)
        ease = ease * ease * (3 - 2 * ease)
        height = level + (height - level) * ease
    return height, inland


def coast(wide=4000.0, deep=1500.0, sea=800.0, rise=60.0, shore=40.0, berm=2.5, depth=8.0, cell=20.0, sites=(),
          seed=0, scrub=0.0, roads=0, houses=0, trees=0, palms=0, shrubs=0):
    """A coast (the docstring's `coast`): a heightfield on a grid of `cell` metres, closed by a flat bottom 2 m under
    the sea bed's deepest and its four sides; parts land and shore (inland of the shore band, or not), the land's
    gentle faces (up-normal over `scrub`, the line moved up to SCRUB_PATCH either way by a seeded relief so scrub and
    rock meet in patches, not bands along the slopes) part scrub, its night dressing (coast_dressing), its woods
    (coast_trees), its promenade palms (coast_palms) and its undergrowth (coast_shrubs) when asked."""
    across = np.linspace(-wide / 2, wide / 2, int(round(wide / cell)) + 1)
    along = np.linspace(-deep, sea, int(round((deep + sea) / cell)) + 1)
    grid_x, grid_z = np.meshgrid(across, along, indexing="ij")
    heights, inland = coast_heights(grid_x, grid_z, wide, deep, sea, rise, shore, berm, depth,
                                    [tuple(float(value) for value in site) for site in sites], seed)
    count_x, count_z = grid_x.shape
    top = np.column_stack([grid_x.ravel(), heights.ravel(), grid_z.ravel()])
    floor = float(heights.min()) - 2.0
    points = np.vstack([top, np.column_stack([grid_x.ravel(), np.full(grid_x.size, floor), grid_z.ravel()])])
    below = len(top)
    cells = np.arange(count_x * count_z).reshape(count_x, count_z)[:-1, :-1].ravel()
    corners = np.column_stack([cells, cells + 1, cells + count_z + 1, cells + count_z])
    upward = np.vstack([corners[:, [0, 1, 2]], corners[:, [0, 2, 3]]])  # +z then +x under a corner: faces up
    middle_inland = inland.ravel()[upward].mean(axis=1)
    rim = ([cells_at for cells_at in range(0, count_z)]
           + [column * count_z + count_z - 1 for column in range(1, count_x)]
           + [(count_x - 1) * count_z + row for row in range(count_z - 2, -1, -1)]
           + [column * count_z for column in range(count_x - 2, 0, -1)])
    sides = []
    for here, there in zip(rim, rim[1:] + rim[:1]):
        sides += [[here, there, there + below], [here, there + below, here + below]]
    sides = np.asarray(sides)
    centre = np.array([0.0, 0.0, (sea - deep) / 2])
    faces = points[sides]
    normal = np.cross(faces[:, 1] - faces[:, 0], faces[:, 2] - faces[:, 0])
    inward = np.einsum("ij,ij->i", normal[:, [0, 2]], (faces.mean(axis=1) - centre)[:, [0, 2]]) < 0
    sides[inward] = sides[inward][:, ::-1]
    closed = np.vstack([upward[middle_inland <= shore], upward[:, ::-1] + below, sides])
    from score.stages.place_build.cockpit_kit import piece
    land = upward[middle_inland > shore]
    gentle = np.zeros(len(land), dtype=bool)
    if scrub > 0:
        corners_up = points[land]
        normal_up = np.cross(corners_up[:, 1] - corners_up[:, 0], corners_up[:, 2] - corners_up[:, 0])
        middles = corners_up.mean(axis=1)
        patches = seeded_waves(np.random.default_rng(seed + 13), COAST_WAVES, 300.0, 1.0)(middles[:, 0], middles[:, 2])
        gentle = normal_up[:, 1] / np.linalg.norm(normal_up, axis=1) > scrub - SCRUB_PATCH * np.tanh(2.0 * patches)
    found = [piece("land", points, land[~gentle], True), piece("shore", points, closed, True)]
    if gentle.any():
        found.append(piece("scrub", points, land[gentle], True))
    if roads or houses:
        found += coast_dressing(wide, deep, sea, rise, shore, berm, depth, sites, seed, roads, houses)
    if trees:
        found += coast_trees(wide, deep, sea, rise, shore, berm, depth, sites, seed, trees, roads)
    if palms:
        found += coast_palms(wide, deep, sea, rise, shore, berm, depth, sites, seed, palms)
    if shrubs:
        found += coast_shrubs(wide, deep, sea, rise, shore, berm, depth, sites, seed, shrubs)
    return found


SCRUB_PATCH = 0.08  # how far a coast's seeded patches move its scrub line in up-normal (scrub on steeper ground, rock on gentler)


TREE_SIDES, TREE_RINGS = 7, 4  # a crown lobe's sides round and its rings up (a closed seven-sided ellipsoid)
TREE_HIGH = (6.0, 16.0)  # metres: a tree's least and greatest height (subtropical hill wood: Hong Kong's is 5 to 15 m)


def crown_lobe(x, low, z, high, wide, turn):
    """One closed lobe of a tree's crown: an ellipsoid of TREE_SIDES by TREE_RINGS from `low` up `high`, `wide`
    across, its widest a third of the way up; (points, triangles) wound out."""
    rings = [(low + high * (1 - math.cos(math.pi * step / TREE_RINGS)) / 2,
              wide / 2 * math.sin(math.pi * step / TREE_RINGS) ** 0.8) for step in range(1, TREE_RINGS)]
    points = [(x, low, z), (x, low + high, z)]
    for height, radius in rings:
        for side in range(TREE_SIDES):
            angle = turn + 2 * math.pi * side / TREE_SIDES
            points.append((x + radius * math.cos(angle), height, z + radius * math.sin(angle)))
    triangles = []
    for side in range(TREE_SIDES):
        after = (side + 1) % TREE_SIDES
        triangles.append([0, 2 + side, 2 + after])
        for ring in range(len(rings) - 1):
            lower, upper = 2 + ring * TREE_SIDES, 2 + (ring + 1) * TREE_SIDES
            triangles += [[lower + side, upper + side, upper + after], [lower + side, upper + after, lower + after]]
        top = 2 + (len(rings) - 1) * TREE_SIDES
        triangles.append([1, top + after, top + side])
    return outward(np.asarray(points), np.asarray(triangles), (x, low + high / 2, z))


def outward(points, triangles, middle):
    """The triangles of one closed solid round `middle` wound to face out."""
    corners = points[triangles]
    faces = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    inward = np.einsum("ij,ij->i", faces, corners.mean(axis=1) - np.asarray(middle)) < 0
    triangles = triangles.copy()
    triangles[inward] = triangles[inward][:, ::-1]
    return points, triangles


def joined(solids):
    """Closed solids [(points, triangles)] as one (points, triangles)."""
    points, triangles, count = [], [], 0
    for solid_points, solid_triangles in solids:
        points.append(solid_points)
        triangles.append(solid_triangles + count)
        count += len(solid_points)
    return np.vstack(points), np.vstack(triangles)


def trunk(x, foot, z, top, girth, turn, lean=(0.0, 0.0), sides=3):
    """A closed trunk of `sides` from `foot` to `top`, `girth` round at its foot and two thirds of that at its top,
    its top moved by `lean` (x, z)."""
    points = []
    for level, share, scale in ((foot, 0.0, 1.0), (top, 1.0, 0.65)):
        for side in range(sides):
            angle = turn + 2 * math.pi * side / sides
            points.append((x + lean[0] * share + girth * scale * math.cos(angle), level,
                           z + lean[1] * share + girth * scale * math.sin(angle)))
    triangles = []
    for side in range(sides):
        after = (side + 1) % sides
        triangles += [[side, after, sides + after], [side, sides + after, sides + side]]
    triangles += [[0, index + 1, index] for index in range(1, sides - 1)]
    triangles += [[sides, sides + index, sides + index + 1] for index in range(1, sides - 1)]
    return outward(np.asarray(points, dtype=np.float64), np.asarray(triangles),
                   (x + lean[0] / 2, (foot + top) / 2, z + lean[1] / 2))


def tree_crown(x, ground, z, high, wide, turn, generator=None):
    """One broadleaf tree: a trunk of five sides, its foot sunk 0.5 m under `ground`, under a crown of three to five
    overlapping closed lobes (crown_lobe), the main one `wide` across from 15 to 30 % of `high` up (a short bole, not a
    lollipop's stick) and two to four smaller ones set off it round and up, so the crown breaks into the clumped outline of a subtropical hill wood rather than one
    egg; (points, triangles), each solid wound out."""
    generator = generator or np.random.default_rng(int(abs(x * 31 + z * 17)) % 100000)
    bottom = ground + high * generator.uniform(0.15, 0.3)
    top = ground + high
    solids = [trunk(x, ground - 0.5, z, bottom + (top - bottom) * 0.3, max(0.18, wide * 0.05), turn, sides=5),
              crown_lobe(x, bottom, z, (top - bottom) * 0.85, wide, turn)]
    lobes = int(generator.integers(2, 5))
    for lobe in range(lobes):
        angle = turn + generator.uniform(0, 2 * math.pi) + lobe * 2 * math.pi / lobes
        reach = wide * generator.uniform(0.35, 0.6)
        size = generator.uniform(0.5, 0.75)
        solids.append(crown_lobe(x + reach * math.cos(angle), bottom - high * 0.08 + (top - bottom) * generator.uniform(0.0, 0.3),
                                 z + reach * math.sin(angle), (top - bottom) * 0.8 * size, wide * size, turn + lobe))
    return joined(solids)


def tree_spire(x, ground, z, high, wide, turn, generator):
    """One tall evergreen of the hill wood (a pine or cypress form): a trunk under three to four closed lobes stacked
    up it (crown_lobe), each narrower than the one under it, so its outline tapers to a point instead of rounding;
    (points, triangles), each solid wound out."""
    tiers = int(generator.integers(3, 5))
    solids = [trunk(x, ground - 0.5, z, ground + high * 0.35, max(0.15, wide * 0.06), turn, sides=5)]
    for tier in range(tiers):
        share = tier / tiers
        size = 1.0 - 0.75 * share
        solids.append(crown_lobe(x + generator.uniform(-0.2, 0.2) * wide, ground + high * (0.18 + 0.62 * share), z
                                 + generator.uniform(-0.2, 0.2) * wide, high * 0.42 * (1.0 - 0.3 * share), wide * size,
                                 turn + tier))
    return joined(solids)


SPIRE_SHARE = 0.3  # the share of a coast's trees that grow as tall evergreens (tree_spire), the rest broadleaf (tree_crown)
SHRUB_HIGH = (0.8, 2.6)  # metres: an undergrowth clump's least and greatest height


def shrub(x, ground, z, high, turn, generator):
    """One clump of undergrowth: two to four low closed lobes (crown_lobe) side by side, sunk 0.3 m under `ground`,
    wider than high; (points, triangles)."""
    solids = []
    for lobe in range(int(generator.integers(2, 5))):
        angle = turn + generator.uniform(0, 2 * math.pi)
        reach = high * generator.uniform(0.0, 0.8) * (lobe > 0)
        size = generator.uniform(0.6, 1.0)
        solids.append(crown_lobe(x + reach * math.cos(angle), ground - 0.3, z + reach * math.sin(angle),
                                 high * size + 0.3, high * size * generator.uniform(1.3, 2.0), turn + lobe))
    return joined(solids)


PALM_FRONDS, PALM_HIGH = 13, (7.0, 13.0)  # a palm's fronds and its least and greatest height (Washingtonia, Hong Kong's promenades)


def frond(x, top, z, heading, length, droop):
    """One closed palm frond from a palm's head at (x, top, z): a thin leaf swept out along `heading` in five steps,
    rising then arching down by `droop`, widest at its middle; (points, triangles) wound out."""
    steps = 5
    points = []
    way = np.array([math.cos(heading), 0.0, math.sin(heading)])
    side_way = np.array([-math.sin(heading), 0.0, math.cos(heading)])
    for step in range(steps + 1):
        share = step / steps
        middle = np.array([x, top, z]) + way * length * share + np.array([0.0, length * 0.35 * share - droop * share ** 2, 0.0])
        half = length * 0.16 * math.sin(math.pi * min(0.96, max(0.04, share))) + 0.03
        for across, up in ((-half, 0.0), (0.0, 0.06), (half, 0.0), (0.0, -0.06)):
            points.append(tuple(middle + side_way * across + np.array([0.0, up - abs(across) * 0.25, 0.0])))
    triangles = []
    for step in range(steps):
        low, up = step * 4, (step + 1) * 4
        for side in range(4):
            after = (side + 1) % 4
            triangles += [[low + side, low + after, up + after], [low + side, up + after, up + side]]
    end = steps * 4
    triangles += [[0, 2, 1], [0, 3, 2], [end, end + 1, end + 2], [end, end + 2, end + 3]]
    points = np.asarray(points)
    triangles = np.asarray(triangles)
    # The sweep's faces share one winding; a leaf's sweep is not convex round one middle, so its sign is read from
    # its volume and the whole leaf turned out when it came out inward.
    corners = points[triangles]
    if np.einsum("ij,ij->i", corners[:, 0], np.cross(corners[:, 1], corners[:, 2])).sum() < 0:
        triangles = triangles[:, ::-1]
    return points, triangles


def palm(x, ground, z, high, turn, generator):
    """One palm: a leaning seven-sided trunk from 0.5 m under `ground` to `high` and a head of PALM_FRONDS fronds
    (frond) round it, each drooping; (trunk points, trunk triangles), (fronds points, fronds triangles)."""
    lean = (generator.uniform(-0.8, 0.8), generator.uniform(-0.8, 0.8))
    stem = trunk(x, ground - 0.5, z, ground + high, 0.28, turn, lean, sides=7)
    head = [frond(x + lean[0], ground + high - 0.2, z + lean[1], turn + 2 * math.pi * number / PALM_FRONDS
                  + generator.uniform(-0.2, 0.2), generator.uniform(3.2, 4.6), generator.uniform(2.0, 3.4))
            for number in range(PALM_FRONDS)]
    return stem, joined(head)


def coast_trees(wide, deep, sea, rise, shore, berm, depth, sites, seed, trees, roads=0):
    """A coast's woods: `trees` trees (tree_crown) seeded over its land inland of twice its shore band, thicker up the
    hills and in clumps (a second seeded relief), clear of its sites by twice their radius and of its roads by 8 m;
    a SPIRE_SHARE of them tall evergreens (tree_spire, part tree_spire) and the rest broadleaf (tree_crown, part tree),
    so the wood holds two forms and two greens; each tree sized and turned by the seed."""
    sites = [tuple(float(value) for value in site) for site in sites]
    ground = coast_ground(wide, deep, sea, rise, shore, berm, depth, sites, seed)
    shoreline = seeded_waves(np.random.default_rng(seed), COAST_WAVES, wide / 2, shore * 1.5)
    clumps = seeded_waves(np.random.default_rng(seed + 7), COAST_WAVES, 400.0, 1.0)
    reach = deep * 0.45
    road_at = [shore * 0.6 + number * reach / max(1, roads) for number in range(roads)]
    generator = np.random.default_rng(seed + 2)
    points, spires = [], []
    count = 0
    for _ in range(trees * 30):
        if count >= trees:
            break
        x = generator.uniform(-wide / 2 + 10.0, wide / 2 - 10.0)
        inland_at = generator.uniform(shore * 2.0, deep * 0.95)
        z = float(shoreline(x, 0.0)) - inland_at
        if not off_sites(x, z, sites, 2.0) or any(abs(inland_at - along) < 8.0 + ROAD_WIDE / 2 for along in road_at):
            continue
        thick = 0.35 + 0.65 * min(1.0, inland_at / (deep * 0.4))
        if generator.random() > thick * (0.5 + 0.5 * math.tanh(2.0 * float(clumps(x, z)))):
            continue
        height = float(ground(np.array([x]), np.array([z]))[0][0])
        high = generator.uniform(*TREE_HIGH)
        if generator.random() < SPIRE_SHARE:
            spires.append(tree_spire(x, height, z, high * 1.2, high * generator.uniform(0.3, 0.45),
                                     generator.uniform(0, math.pi), generator))
        else:
            points.append(tree_crown(x, height, z, high, high * generator.uniform(0.75, 1.15),
                                     generator.uniform(0, math.pi), generator))
        count += 1
    from score.stages.place_build.cockpit_kit import piece
    return [piece(part, *joined(solids), False) for part, solids in (("tree", points), ("tree_spire", spires)) if solids]


def coast_shrubs(wide, deep, sea, rise, shore, berm, depth, sites, seed, shrubs):
    """A coast's undergrowth: `shrubs` clumps (shrub) over its land from its shore band inland, thickest near the shore
    and in a ring round each site (from 1.05 to 1.6 times its radius, the edge of the levelled ground), none on a
    site; one piece of part shrub."""
    sites = [tuple(float(value) for value in site) for site in sites]
    ground = coast_ground(wide, deep, sea, rise, shore, berm, depth, sites, seed)
    shoreline = seeded_waves(np.random.default_rng(seed), COAST_WAVES, wide / 2, shore * 1.5)
    generator = np.random.default_rng(seed + 9)
    clumps = []
    ringed = shrubs // 5 if sites else 0
    for _ in range(ringed):
        across, along, radius, _ = sites[int(generator.integers(len(sites)))]
        angle, reach = generator.uniform(0, 2 * math.pi), radius * generator.uniform(1.05, 1.6)
        x, z = across + reach * math.cos(angle), along + reach * math.sin(angle)
        if float(ground(np.array([x]), np.array([z]))[1][0]) < shore * 0.8:
            continue
        clumps.append(shrub(x, float(ground(np.array([x]), np.array([z]))[0][0]), z,
                            generator.uniform(*SHRUB_HIGH), generator.uniform(0, math.pi), generator))
    for _ in range(shrubs * 30):
        if len(clumps) >= shrubs:
            break
        x = generator.uniform(-wide / 2 + 10.0, wide / 2 - 10.0)
        inland_at = shore * 0.9 + generator.exponential(deep * 0.15)
        if inland_at > deep * 0.95:
            continue
        z = float(shoreline(x, 0.0)) - inland_at
        if not off_sites(x, z, sites, 1.05):
            continue
        clumps.append(shrub(x, float(ground(np.array([x]), np.array([z]))[0][0]), z,
                            generator.uniform(*SHRUB_HIGH), generator.uniform(0, math.pi), generator))
    if not clumps:
        return []
    from score.stages.place_build.cockpit_kit import piece
    return [piece("shrub", *joined(clumps), False)]


def coast_palms(wide, deep, sea, rise, shore, berm, depth, sites, seed, palms):
    """A coast's promenade palms: `palms` palms (palm) along its shore band, a few metres inland of the waterline,
    clear of its sites by 1.1 times their radius; parts palm (the trunks) and frond (the heads)."""
    sites = [tuple(float(value) for value in site) for site in sites]
    ground = coast_ground(wide, deep, sea, rise, shore, berm, depth, sites, seed)
    shoreline = seeded_waves(np.random.default_rng(seed), COAST_WAVES, wide / 2, shore * 1.5)
    generator = np.random.default_rng(seed + 5)
    stems, heads = [], []
    for _ in range(palms * 30):
        if len(stems) >= palms:
            break
        x = generator.uniform(-wide / 2 + 10.0, wide / 2 - 10.0)
        z = float(shoreline(x, 0.0)) - generator.uniform(shore * 0.9, shore * 1.6)
        if not off_sites(x, z, sites, 1.1):
            continue
        height = float(ground(np.array([x]), np.array([z]))[0][0])
        stem, head = palm(x, height, z, generator.uniform(*PALM_HIGH), generator.uniform(0, math.pi), generator)
        stems.append(stem)
        heads.append(head)
    if not stems:
        return []
    from score.stages.place_build.cockpit_kit import piece
    return [piece("palm", *joined(stems), False), piece("frond", *joined(heads), False)]


ROAD_WIDE, ROAD_THICK, ROAD_STEP = 7.0, 0.6, 10.0  # a coast road's width, slab and the metres between its points
LAMP_EVERY, LAMP_HIGH = 40.0, 8.0  # a road lamp every so many metres along its road, its head that high over it


def coast_ground(wide, deep, sea, rise, shore, berm, depth, sites, seed):
    """The coast's surface as a function of (x, z) arrays: (height, inland), coast_heights with the coast's own words."""
    sites = [tuple(float(value) for value in site) for site in sites]
    return lambda x, z: coast_heights(np.asarray(x, dtype=np.float64), np.asarray(z, dtype=np.float64), wide, deep,
                                      sea, rise, shore, berm, depth, sites, seed)


def off_sites(x, z, sites, margin):
    """Whether (x, z) stands clear of every levelled site by `margin` times its radius."""
    return all(math.hypot(x - site[0], z - site[1]) > site[2] * margin for site in sites)


def road_line(ground, wide, inland_at, shore_at):
    """A road along the coast `inland_at` metres inland of its shoreline: [(x, y, z)] every ROAD_STEP across."""
    across = np.arange(-wide / 2 + ROAD_STEP, wide / 2 - ROAD_STEP / 2, ROAD_STEP)
    along = shore_at(across) - inland_at
    heights, _ = ground(across, along)
    return np.column_stack([across, heights, along])


def road_slab(line):
    """A closed slab ROAD_WIDE wide under `line`'s points, its top ROAD_THICK / 2 over them and its foot sunk
    1.5 ROAD_THICK under them (a road across a slope stays on its ground); part road."""
    ahead = np.gradient(line[:, [0, 2]], axis=0)
    ahead /= np.linalg.norm(ahead, axis=1, keepdims=True)
    side = np.column_stack([-ahead[:, 1], np.zeros(len(line)), ahead[:, 0]]) * ROAD_WIDE / 2
    lift = np.array([0.0, ROAD_THICK / 2, 0.0])
    points = np.vstack([line - side + lift, line + side + lift, line + side - lift * 3, line - side - lift * 3])
    count = len(line)
    triangles, centres = [], []
    for rail in range(4):
        here, there = rail * count, ((rail + 1) % 4) * count
        for step in range(count - 1):
            triangles += [[here + step, here + step + 1, there + step + 1], [here + step, there + step + 1, there + step]]
            centres += [(line[step] + line[step + 1]) / 2 - lift] * 2
    for end, away in ((0, -1.0), (count - 1, 1.0)):
        for corners in ([end, count + end, 2 * count + end], [end, 2 * count + end, 3 * count + end]):
            triangles.append(corners)
            centres.append(line[end] - lift - away * np.array([ahead[end][0], 0.0, ahead[end][1]]))
    triangles = np.asarray(triangles)
    corners = points[triangles]
    faces = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    outward = np.einsum("ij,ij->i", faces, corners.mean(axis=1) - np.asarray(centres)) >= 0
    triangles[~outward] = triangles[~outward][:, ::-1]
    from score.stages.place_build.cockpit_kit import piece
    return [piece("road", points, triangles, False)]


def road_lamps(line, sites):
    """A lamp on a post every LAMP_EVERY metres along a road's `line`, at its seaward edge, clear of the sites: parts
    post and lamp (the lamp's head, a glow)."""
    found = []
    every = max(1, int(round(LAMP_EVERY / ROAD_STEP)))
    for x, y, z in line[::every]:
        if not off_sites(x, z, sites, 1.2):
            continue
        found += box("post", (x - 0.15, y - 1.0, z + ROAD_WIDE / 2 - 0.15), (x + 0.15, y + LAMP_HIGH, z + ROAD_WIDE / 2 + 0.15), 0.0)
        found += box("lamp", (x - 0.9, y + LAMP_HIGH, z + ROAD_WIDE / 2 - 0.9), (x + 0.9, y + LAMP_HIGH + 0.6, z + ROAD_WIDE / 2 + 0.9), 0.0)
    return found


def coast_house(generator, x, ground_low, z, lit=0.55, floor=3.2):
    """A house on the coast's hills, its foot sunk under its footprint's lowest ground `ground_low`, a parapet and a
    tank house on its flat roof: parts house and window (a `lit` share of its windows, seeded, a lit pane proud of
    each face)."""
    half_x, half_z = generator.uniform(5.0, 11.0), generator.uniform(4.0, 8.0)
    floors = int(generator.integers(2, 6))
    top = ground_low + 1.0 + floors * floor
    found = box("house", (x - half_x, ground_low - 2.0, z - half_z), (x + half_x, top, z + half_z), 0.05)
    # The flat roof of a Hong Kong walk-up: a parapet round its edge and a tank house on it, so the roofline breaks
    # against the night sky instead of a plain box's.
    for low, high in (((-half_x, -half_z), (half_x, -half_z + 0.25)), ((-half_x, half_z - 0.25), (half_x, half_z)),
                      ((-half_x, -half_z + 0.25), (-half_x + 0.25, half_z - 0.25)),
                      ((half_x - 0.25, -half_z + 0.25), (half_x, half_z - 0.25))):
        found += box("house", (x + low[0], top - 0.01, z + low[1]), (x + high[0], top + 1.1, z + high[1]), 0.0)
    tank_x, tank_z = generator.uniform(-half_x + 2.5, half_x - 2.5), generator.uniform(-half_z + 2.0, half_z - 2.0)
    found += box("house", (x + tank_x - 1.5, top - 0.01, z + tank_z - 1.2), (x + tank_x + 1.5, top + 2.6, z + tank_z + 1.2), 0.02)
    for axis, half_across, half_depth in (("x", half_x, half_z), ("z", half_z, half_x)):
        columns = max(1, int(2 * half_across / 3.5))
        pitch = 2 * half_across / columns
        for side in (-1.0, 1.0):
            for level in range(floors):
                for column in range(columns):
                    if generator.random() > lit:
                        continue
                    left = -half_across + column * pitch + pitch * 0.25
                    bottom = ground_low + 1.0 + level * floor + 0.9
                    low = [left, bottom, side * half_depth - 0.1]
                    high = [left + pitch * 0.5, bottom + 1.4, side * half_depth + 0.1]
                    if axis == "z":
                        low, high = [low[2], low[1], low[0]], [high[2], high[1], high[0]]
                    found += box("window", (x + low[0], low[1], z + low[2]), (x + high[0], high[1], z + high[2]), 0.0)
    return found


def coast_dressing(wide, deep, sea, rise, shore, berm, depth, sites, seed, roads, houses):
    """A coast's night: `roads` roads along its shoreline, the first on the shore band and each next higher up the
    hills, a lamp on a post along each (road_lamps), and `houses` houses (coast_house) on its lower hills between
    them in villages (VILLAGE_SHARE of them gathered round seeded village middles, VILLAGE_SPREAD across, the rest
    alone), each lit window a glow, all clear of its sites; parts road, post, lamp, house, window."""
    sites = [tuple(float(value) for value in site) for site in sites]
    ground = coast_ground(wide, deep, sea, rise, shore, berm, depth, sites, seed)
    shoreline = seeded_waves(np.random.default_rng(seed), COAST_WAVES, wide / 2, shore * 1.5)
    shore_at = lambda across: shoreline(across, 0.0)  # noqa: E731
    found = []
    reach = deep * 0.45
    for number in range(roads):
        inland_at = shore * 0.6 + number * reach / max(1, roads)
        line = road_line(ground, wide, inland_at, shore_at)
        clear = np.array([off_sites(x, z, sites, 1.05) for x, _, z in line])
        start = 0
        for stop in list(np.flatnonzero(~clear)) + [len(line)]:
            if stop - start >= 3:
                found += road_slab(line[start:stop]) + road_lamps(line[start:stop], sites)
            start = stop + 1
    generator = np.random.default_rng(seed + 1)
    villages = [(generator.uniform(-wide / 2 + 60.0, wide / 2 - 60.0), generator.uniform(shore * 2.0, shore + reach))
                for _ in range(max(1, houses // VILLAGE_HOUSES))]
    laid, standing = 0, []
    for _ in range(houses * 20):
        if laid >= houses:
            break
        if generator.random() < VILLAGE_SHARE:
            middle_x, middle_inland = villages[int(generator.integers(len(villages)))]
            x = float(np.clip(middle_x + generator.normal(0.0, VILLAGE_SPREAD), -wide / 2 + 30.0, wide / 2 - 30.0))
            inland_at = float(np.clip(middle_inland + generator.normal(0.0, VILLAGE_SPREAD * 0.6), shore * 1.5,
                                      shore + reach))
        else:
            x = generator.uniform(-wide / 2 + 30.0, wide / 2 - 30.0)
            inland_at = generator.uniform(shore * 1.5, shore + reach)
        z = float(shore_at(np.array([x]))[0]) - inland_at
        if any(math.hypot(x - across, z - along) < radius * 1.3 + HOUSE_REACH for across, along, radius, _ in sites):
            continue  # its whole footprint, not its middle alone, clear of each site
        if any(abs(inland_at - (shore * 0.6 + number * reach / max(1, roads))) < 16.0 for number in range(roads)):
            continue  # off the roads
        if any(abs(x - other_x) < 22.0 and abs(z - other_z) < 16.0 for other_x, other_z in standing):
            continue  # clear of the houses laid (their widest footprint)
        standing.append((x, z))
        corner_x, corner_z = np.array([x - 11, x + 11, x - 11, x + 11]), np.array([z - 8, z - 8, z + 8, z + 8])
        heights, _ = ground(corner_x, corner_z)
        found += coast_house(generator, x, float(heights.min()), z)
        laid += 1
    return found


HOUSE_REACH = 13.6  # metres from a coast house's middle to its footprint's farthest corner (11 by 8 at most)
VILLAGE_HOUSES, VILLAGE_SHARE, VILLAGE_SPREAD = 25, 0.8, 45.0  # houses a village holds, the share in villages, metres across one (a standard deviation); no two houses' footprints meet


def door_rows(wide, high, rows):
    """A door wall's doorway rows ([up, left, right] from its sill up) as floats, refused (ValueError) unless two or
    more rise strictly, each left of its right, all inside the wall and under its top."""
    rows = [[float(value) for value in row] for row in rows]
    if len(rows) < 2 or any(len(row) != 3 for row in rows):
        raise ValueError("a door wall's doorway is two or more rows of up, left, right")
    if any(later[0] <= row[0] for row, later in zip(rows, rows[1:])) or rows[0][0] < 0 or rows[-1][0] >= high:
        raise ValueError(f"a door wall's doorway rows rise from 0 or more to under its top {high} m")
    if any(not -wide / 2 < left < right < wide / 2 for _, left, right in rows):
        raise ValueError(f"each doorway row's left stands left of its right, inside the wall {wide} m wide")
    return rows


def thickened(part, front, outside, inside):
    """One closed solid from a face laid in its own two coordinates: `front` its triangles over the keys of its points
    (hashable, wound anticlockwise as seen from outside), `outside` and `inside` each putting the keys (a list) where
    the face's outer and inner skins stand ([n, 3]); a side between the skins along every edge only one triangle has
    (the rim and a doorway's reveal)."""
    keys = {}
    for triangle in front:
        for corner in triangle:
            keys.setdefault(corner, len(keys))
    count = len(keys)
    points = np.vstack([outside(list(keys)), inside(list(keys))])
    front = [[keys[corner] for corner in triangle] for triangle in front]
    used = set()
    for triangle in front:
        used.update(zip(triangle, triangle[1:] + triangle[:1]))
    rim = [(here, there) for (here, there) in used if (there, here) not in used]
    triangles = front + [[a + count, c + count, b + count] for a, b, c in front]
    for here, there in rim:
        triangles += [[there, here, here + count], [there, here + count, there + count]]
    from score.stages.place_build.cockpit_kit import piece
    return [piece(part, points, triangles, False)]


def key(across, up):
    return (round(float(across), 7), round(float(up), 7))


def door_wall(wide=2.4, high=2.6, thick=0.1, rows=((0.0, -0.45, 0.45), (2.0, -0.45, 0.45))):
    """A flat wall holding a doorway of a door's own outline (`rows`, door_rows): its front face (z = thick / 2) laid
    in quads row by row, either side of the doorway between its rows, under the doorway's sill and over its head split
    where the doorway's corners stand (no corner of one quad on another's edge), its back face the same, and a side
    between them along every edge only one quad has (the wall's rim and the doorway's reveal): one closed solid."""
    rows = door_rows(wide, high, rows)
    half = wide / 2
    quads = []
    for (low, left_low, right_low), (top, left_top, right_top) in zip(rows, rows[1:]):
        quads += [[(-half, low), (left_low, low), (left_top, top), (-half, top)],
                  [(right_low, low), (half, low), (half, top), (right_top, top)]]
    for low, top, (_, left, right) in ((0.0, rows[0][0], rows[0]), (rows[-1][0], high, rows[-1])):
        if top > low:
            edges = [-half, left, right, half]
            quads += [[(edges[at], low), (edges[at + 1], low), (edges[at + 1], top), (edges[at], top)]
                      for at in range(3)]
    front = []
    for quad in quads:
        at = [key(*corner) for corner in quad]
        front += [[at[0], at[1], at[2]], [at[0], at[2], at[3]]]
    return thickened("frame", front, lambda flat: np.column_stack([flat, np.full(len(flat), thick / 2)]),
                     lambda flat: np.column_stack([flat, np.full(len(flat), -thick / 2)]))


def switchback_flights(long, landing, tread, levels):
    """A switchback's flights from y 0 through each of `levels`: [(foot height, top height, riser)], each flight the
    same count of risers (a tread every `tread` along the run between its landings `landing` long, the last riser onto
    the landing), as few flights to a level as keep every riser under STAIR_RISE."""
    risers = round((long - 2 * landing) / tread) + 1
    flights, low = [], 0.0
    for level in sorted(float(level) for level in levels):
        count = math.ceil((level - low) / (risers * STAIR_RISE) - 1e-9)
        rise = (level - low) / (count * risers)
        flights += [(low + number * risers * rise, low + (number + 1) * risers * rise, rise) for number in range(count)]
        low = level
    return risers, flights


def switchback_spots(long=5.58, deep=2.6, levels=(10.5, 20.95, 31.4, 42.0), landing=1.3, tread=0.265, well=0.1):
    """Where a walker stands on a switchback (its own frame): {"foot": the floor at the foot of its first flight,
    "level <height>": the middle of the landing at each of its levels} (its top's the last)."""
    _, flights = switchback_flights(long, landing, tread, levels)
    end = long / 2 - landing / 2
    spots = {"foot": [end, 0.0, -(deep + well) / 4]}
    tops = {round(top, 4): number for number, (_, top, _) in enumerate(flights)}
    for level in sorted(float(level) for level in levels):
        number = tops[round(level, 4)]
        spots[f"level {level:g}"] = [end if number % 2 else -end, level, 0.0]
    return spots


SHEET_LOW = 0.05  # metres over its floor a stair rail's sheet starts (switchback's `infill`)
SHEET = 0.006  # metres: a stair rail's sheet's thickness


def sheet(start, end, inset, low, high):
    """A steel sheet between two posts' feet `start` and `end` (sloped with them up a flight), set in `inset` from each,
    from `low` to `high` over them, SHEET thick (part rail)."""
    way = end - start
    level = np.array([way[0], 0.0, way[2]])
    level = level / (np.linalg.norm(level) or 1.0)
    across = np.cross(level, [0.0, 1.0, 0.0]) * SHEET / 2
    inward = way / (np.linalg.norm(way) or 1.0) * inset
    corners = np.asarray([foot + np.array([0.0, height, 0.0]) + side * across
                          for foot in (start + inward, end - inward) for height in (low, high) for side in (-1, 1)])
    middle = corners.mean(axis=0)
    found = []
    for quad in ([0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]):
        points = corners[quad]
        found.append(piece("rail", points, oriented(points, np.array([[0, 1, 2], [0, 2, 3]]),
                                                    points.mean(axis=0) - middle), False))
    return found


def switchback(long=5.58, deep=2.6, levels=(10.5, 20.95, 31.4, 42.0), landing=1.3, tread=0.265, well=0.1,
               plate=0.04, slab=0.1, stringer=0.25, rail=1.0, bar=0.02, nosing=0.08, guard=(), open=(), feet=False,
               infill=False):
    """A steel switchback stair `long` (x) by `deep` (z), centred on x = z = 0, its foot on y = 0 (a launch tower's,
    2099 #161: pad@30's stair stacked every flight in one 1.2 m lane, so near each turn the flight over it came within
    1.1 m of its treads and no walker climbed it). Two lanes either side of a `well` (z), a landing `landing` long
    across both at each end; the flights climb the -z lane toward -x and the +z lane toward +x in turn, the first from
    the +x end (switchback_flights), so a flight stands two flights' rise over the one under it in its lane. Every
    level's landing has its top at that level and is open on its +z side, where the level's deck meets it; every other
    landing is railed round its three open sides, each flight along both its sides. `guard`: the sides of the top's
    opening (+z, -x, +x, -z) railed on the floor round it (`rail` high, just outside the stair), where its top landing
    does not stand. `open`: the top landing's sides left without its rail where a floor meets it flush (its outer end,
    +x or -x, or its back, -z: the pad's cabin deck runs on past the top landing's end, 2099 #161, and its end rail
    left the deck joined to the stair by a gap narrower than a walkway). `feet`: the lowest landing at each end stands
    on two posts at its outer corners down to the ground (part stringer), so the stair stands on its whole plan and
    not on its first step alone (#243: suite 1's footprint read the pad's stair held over 9% of its foot, 2026-11-30).
    The top landing is railed across the lane no flight leaves it by (its edge over the flight under it). `infill`: a
    steel sheet (part rail) between each two posts of every rail, from SHEET_LOW over the floor to under the handrail,
    so a guard stands at every height (2099's suite 2 looks for a rail with two level rays, at 0.5 and 0.9 m: they
    passed the pad's handrail and knee rail, pad@35, 2026-12-01). Parts: tread (grating plates `plate` thick), landing (`slab` thick), stringer (`stringer` deep
    channels under each flight's sides), rail (posts, handrail and knee rail, `bar` round)."""
    risers, flights = switchback_flights(long, landing, tread, levels)
    run = long - 2 * landing
    step = run / (risers - 1)
    lanes = {0: (-deep / 2, -well / 2), 1: (well / 2, deep / 2)}  # the -z lane, the +z lane
    ends = {1: (long / 2 - landing, long / 2), -1: (-long / 2, -long / 2 + landing)}  # each end's landing (x)
    levelled = {round(float(level), 4) for level in levels}
    found = []

    def railed(points):
        """Posts no further apart than 1.2 m along `points` (two ends, each (x, y, z) at its floor) and a handrail
        `rail` and a knee rail half that over the line between them."""
        start, end = np.asarray(points[0], float), np.asarray(points[1], float)
        count = max(1, math.ceil(np.linalg.norm((end - start)[[0, 2]]) / 1.2))
        pieces = []
        for number in range(count + 1):
            foot = start + (end - start) * number / count
            pieces += tube("rail", [foot, foot + [0.0, rail, 0.0]], bar, 8)
        for height in (rail, rail / 2):
            pieces += tube("rail", [start + [0.0, height, 0.0], end + [0.0, height, 0.0]], bar * 1.2, 8)
        if infill:
            for number in range(count):
                pieces += sheet(start + (end - start) * number / count, start + (end - start) * (number + 1) / count,
                                bar + 0.01, SHEET_LOW, rail - bar * 1.5)
        return pieces

    for number, (foot, top, rise) in enumerate(flights):
        lane = number % 2
        way = -1 if lane == 0 else 1  # the -z lane climbs toward -x, the +z lane toward +x
        start = long / 2 - landing if way == -1 else -long / 2 + landing
        z0, z1 = lanes[lane]
        for riser in range(1, risers):
            x0, x1 = sorted((start + way * (riser - 1) * step, start + way * riser * step))
            height = foot + riser * rise
            nosed = (x0 - nosing, x1) if way == 1 else (x0, x1 + nosing)  # its nosing over the tread under it
            # square edged, so its top's edge meets its riser's (a chamfer set the top's edge back from the riser the
            # walkers' floor reads over the tread under it, and a cell there lost its way up)
            found += box("tread", (x0, height - rise + 0.002, z0), (x1, height - plate, z1), 0.0)  # its riser
            found += box("tread", (nosed[0], height - plate, z0), (nosed[1], height, z1), 0.0)
        end = start + way * run
        floor = foot - slab if foot > 0 else 0.0
        top_line = (foot + rise - plate, top - plate)  # the stringers' tops, under the treads' nosings
        bottom = (top_line[0] - stringer, top_line[1] - stringer)
        if bottom[0] < floor:  # its foot cut level on the landing (or the deck) under it
            meet = (floor - bottom[0]) / (bottom[1] - bottom[0]) * run
            outline = [(0.0, floor), (meet, floor)]
        else:
            outline = [(0.0, bottom[0])]
        outline += [(run, bottom[1]), (run, top_line[1]), (0.0, top_line[0])]
        for side in (z0, z1 - 0.05):
            points = [(start + way * along, height, z) for along, height in outline for z in (side, side + 0.05)]
            hull = trimesh.convex.convex_hull(np.asarray(points))
            found.append(("stringer", np.asarray(hull.vertices), np.asarray(hull.faces), False))
        for z in (z0 + 0.04, z1 - 0.04):
            found += railed([(start, foot + rise, z), (end, top, z)])
        x0, x1 = ends[way]
        found += box("landing", (x0, top - slab, -deep / 2), (x1, top, deep / 2), 0.0)
        outer = x1 - 0.04 if way == 1 else x0 + 0.04
        unrailed = set(open) if number == len(flights) - 1 else set()  # the top landing's sides a floor meets
        if ("+x" if way == 1 else "-x") not in unrailed:
            found += railed([(outer, top, -deep / 2 + 0.04), (outer, top, deep / 2 - 0.04)])
        if "-z" not in unrailed:
            found += railed([(x0, top, -deep / 2 + 0.04), (x1, top, -deep / 2 + 0.04)])
        if round(top, 4) not in levelled:
            found += railed([(x0, top, deep / 2 - 0.04), (x1, top, deep / 2 - 0.04)])
        if number == len(flights) - 1:  # the top: no flight leaves it, so its edge over the other lane is railed
            inner = end + way * 0.04
            other = lanes[1 - lane]
            found += railed([(inner, top, other[0] + 0.04), (inner, top, other[1] - 0.04)])
    if feet:
        post = 0.1
        for number in range(min(2, len(flights))):  # the first flight lands at -x, the second at +x
            x0, x1 = (-long / 2, -long / 2 + post) if number == 0 else (long / 2 - post, long / 2)
            for z0 in (-deep / 2, deep / 2 - post):
                found += box("stringer", (x0, 0.0, z0), (x1, flights[number][1] - slab, z0 + post), 0.0)
    top = flights[-1][1]
    last = ends[1 if (len(flights) - 1) % 2 else -1]  # the top landing: where the last flight ends
    outer_end = "+x" if last[0] > 0 else "-x"
    if any(side not in (outer_end, "-z") for side in open):
        raise ValueError(f"switchback: the top landing's sides to leave open are {outer_end} and -z, not "
                         f"{', '.join(side for side in open if side not in (outer_end, '-z'))}")
    open_x = (-long / 2, last[0]) if last[0] > 0 else (last[1], long / 2)
    out = 0.05
    sides = {"+z": [(open_x[0], top, deep / 2 + out), (open_x[1], top, deep / 2 + out)],
             "-z": [(open_x[0], top, -deep / 2 - out), (open_x[1], top, -deep / 2 - out)],
             "-x": [(-long / 2 - out, top, -deep / 2), (-long / 2 - out, top, deep / 2)],
             "+x": [(long / 2 + out, top, -deep / 2), (long / 2 + out, top, deep / 2)]}
    for side in guard:
        if side not in sides:
            raise ValueError(f"switchback: no side {side!r} to guard (the sides: {', '.join(sides)})")
        found += railed(sides[side])
    return found


def ways(kind, sizes):
    """Where a walker of a piece of `kind` with its `sizes` must get to, in its own frame ({label: (x, y, z)}): a
    switchback's foot and its levels' landings (switchback_spots); none for any other piece."""
    if kind != "switchback":
        return {}
    keys = ("long", "deep", "levels", "landing", "tread", "well")
    return switchback_spots(**{key: sizes[key] for key in keys if key in sizes})


KINDS = {"launch_ring": launch_ring, "railing": railing, "flood_head": flood_head, "water": water, "coast": coast,
         "door_wall": door_wall, "switchback": switchback}


def doorways(kind, sizes):
    """The doorways a piece of `kind` holds with its `sizes`, in its own frame: {key: {middle (its sill middle),
    inward (its +z: give the join its inward way), wide, sill, head}}; none but a door wall's."""
    if kind != "door_wall":
        return {}
    defaults = door_wall.__defaults__
    wide, high = float(sizes.get("wide", defaults[0])), float(sizes.get("high", defaults[1]))
    rows = door_rows(wide, high, sizes.get("rows", defaults[3]))
    left, right = min(row[1] for row in rows), max(row[2] for row in rows)
    return {"door": {"middle": [0.0, rows[0][0], 0.0], "inward": [0.0, 0.0, 1.0],
                     "wide": round(right - left, 4), "sill": rows[0][0], "head": rows[-1][0]}}


def write(path, kind, sizes):
    """The piece of `kind` (KINDS) with its `sizes` written at `path` as built (cockpit_kit.written); its parts."""
    if kind not in KINDS:
        raise ValueError(f"no launch piece {kind!r} (pieces are {', '.join(sorted(KINDS))})")
    return written(path, KINDS[kind](**sizes))
