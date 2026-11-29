"""A launch pad's and a street's structures built as products (2099's prologue, 2026-11-28: the pad's hold-down
clamps, the tower base's vent hood, the deck's flush red lamps and the crew access arm, and the street's info kiosk
and stage screen, each failed TRELLIS.2 twice: torn hooks, a lost roof louvre, exploded lamp shells, unglazed bays, a
melted kiosk, a split screen), from the hardware vocabulary (`hardware`: plates, blocks, bent bars, rods, louvres,
frames, screw heads), each part a closed solid under its own name for its library surface.

    hook_clamp(size)               a hold-down clamp: a base block, a clevis's two lugs and its pin, a thick hook
                                   rising from the pin and curling over toward the front, its jaw down
    vent_hood(size)                a vent hood on a curb: an arched hood along x, straight side walls, louvred end
                                   walls, a louvred strip along its crown and arch bands
    flush_lamp(size)               a flush deck lamp lying top up: a square housing, a raised bezel, a lens over its
                                   lamp, four screws
    access_arm(size, bays)         a glazed crew access arm along x, open at both ends: a deck, a post a bay and
                                   chords each side, X braces behind glass panes, a curved roof on arch ribs
    hex_bolt(size)                 a hex bolt facing +z: a washer, a chamfered six-sided head, the stud's end
    shock_strut(size)              a couch's shock strut up y: a screwed foot plate, a clevis and pin, the damper's
                                   cylinder, its piston rod and the top eye
    ecs_outlet(size, vanes)        a cabin air outlet facing +z: a screwed flange, a collar, a nozzle behind grille
                                   vanes, its hose's cuff and stub leaving downward
    display(size, stand)           a lit display: a screen in its case on a `pedestal` (an info kiosk) or on a
                                   skirted base between two `truss` uprights under a top rail (a stage screen)
    box_beam(size, sections)       a riveted steel box girder along x: flanges over two webs, end plates, upright
                                   stiffeners along both webs, splice plates at its `sections`' joints, rivet rows
    lattice_tower(size, girts, ...) a launch tower's square open lattice: box corner columns, an I-section girt on
                                   each face at every height of `girts` (its top, where a level is laid), each bay
                                   split into `panels` by an upright strut and X-braced by straight flat bars back to
                                   back, gusset plates at every crossing and brace end, base plates; a `doorways`
                                   panel a portal (the bottom bay's, or a girt's bay named by its sill): a header
                                   girt over its `head`, no bottom girt at the base, no strut between two portals
    stage(size, steps)             a raised stage: a solid deck, its top's panel joints, steps centred on its front
    steel_door(size, window, wire) a framed steel service door facing +z: frame with stop strips, a stile-and-rail
                                   leaf round two recessed panels, a small wired-glass window in its bead, lever
                                   handles both sides, three barrel hinges, a kick plate

`size` is the row's (wide, deep, tall); each kind is drawn at its close-up's proportions and then held to the row's
box (`filled`), as every hardware product is laid.
"""
import math

import numpy as np
import trimesh

from score.stages.place_build import hardware as kit

ARCH_STEPS = 18  # segments of a built arch (a hood's, a roof's)


def filled(found, size):
    """`found` stretched along each axis so the whole fills the row's box: `size` (wide, deep, tall) as x, z and y."""
    wide, deep, tall = size
    extent = trimesh.util.concatenate(list(found.values())).extents
    stretch = np.diag([wide / extent[0], tall / extent[1], deep / extent[2], 1.0])
    for mesh in found.values():
        mesh.apply_transform(stretch)
    return found


def hull(points):
    """The convex solid round `points`."""
    return trimesh.convex.convex_hull(np.asarray(points, float))


def arch(length, half, low, rise, thick, steps=ARCH_STEPS):
    """A half-elliptic arch shell along x, `length` long: across z from -`half` to `half`, its feet at y `low`,
    its crown `rise` over them, `thick` through; one convex slab a step, each closed."""
    found = []
    for step in range(steps):
        pair = [math.pi * step / steps, math.pi * (step + 1) / steps]
        points = []
        for angle in pair:
            for inset in (0.0, thick):
                z = (half - inset) * math.cos(angle)
                y = low + (rise - inset) * math.sin(angle)
                points += [(-length / 2, y, z), (length / 2, y, z)]
        found.append(hull(points))
    return trimesh.util.concatenate(found)


def arch_face(half, low, rise, thick, at_x, steps=ARCH_STEPS):
    """A flat end wall filling a half-elliptic arch (feet at y `low`, down to y 0 under them), `thick` along x at
    `at_x`: one convex plate."""
    outline = [(half * math.cos(math.pi * step / steps), low + rise * math.sin(math.pi * step / steps))
               for step in range(steps + 1)] + [(-half, 0.0), (half, 0.0)]
    points = [(at_x + side * thick / 2, y, z) for z, y in outline for side in (-1, 1)]
    return hull(points)


def flat_bar(path, across, thick):
    """A flat bar `across` wide in x and `thick` through, swept along `path` (points in a y-z plane): one convex
    slab a segment, each closed, overlapping its neighbours at the joints."""
    path = np.asarray(path, float)
    found = []
    for start, end in zip(path[:-1], path[1:]):
        ahead = end - start
        normal = np.array([0.0, -ahead[2], ahead[1]]) / max(np.linalg.norm(ahead[1:]), 1e-9)
        points = [point + normal * side * thick / 2 + [x * across / 2, 0, 0]
                  for point in (start - ahead * 0.02, end + ahead * 0.02) for side in (-1, 1) for x in (-1, 1)]
        found.append(hull(points))
    return trimesh.util.concatenate(found)


def turned_up(mesh):
    """A part built facing +z laid facing +y (its back on y = 0): turned -90 degrees about x."""
    mesh.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
    return mesh


def hook_clamp(size):
    """A launch mount's hold-down clamp (the pad's twelve round the rocket's skirt, its front toward the skirt): a
    base block and its riser, the clevis's two lugs, the pin through them, and the hook, a thick flat bar rising from the
    pin and curling over toward the front, a jaw block at its tip."""
    wide, deep, tall = size
    base = trimesh.util.concatenate([kit.block(wide, tall * 0.2, deep, (0, tall * 0.1, 0)),
                                     kit.block(wide * 0.72, tall * 0.1, deep * 0.6, (0, tall * 0.25, -deep * 0.1))])
    pivot = np.array([0.0, tall * 0.44, -deep * 0.16])
    lugs = trimesh.util.concatenate([kit.block(wide * 0.16, tall * 0.26, deep * 0.42,
                                               (side * wide * 0.3, tall * 0.4, pivot[2])) for side in (-1, 1)])
    pin = trimesh.util.concatenate([kit.rod(wide * 0.075, (-wide * 0.44, pivot[1], pivot[2]),
                                            (wide * 0.44, pivot[1], pivot[2]), sections=20)])
    across, bar = wide * 0.4, deep * 0.13
    radius = deep * 0.3
    centre = np.array([0.0, tall * 0.66, pivot[2] + radius])
    path = [pivot, (0.0, centre[1], pivot[2])]
    path += [(0.0, centre[1] + radius * math.sin(angle), centre[2] + radius * math.cos(angle))
             for angle in np.linspace(math.pi, -0.2 * math.pi, 48)[1:]]
    hook = flat_bar(path, across, bar)
    tip = np.asarray(path[-1])
    jaw = kit.block(across * 1.2, bar * 1.4, bar * 1.3, tip - [0, bar * 0.5, 0])
    found = {"base": base, "lug": lugs, "pin": pin, "hook": trimesh.util.concatenate([hook, jaw])}
    return filled(found, size)


def vent_hood(size, slats=9):
    """A vent hood on a tower base's roof (the pad's): a curb, a hood arched along x on short straight side walls,
    its end walls closed, a field of `slats` leaning louvres on each end wall, a raised louvred strip along its
    crown, and bands round the arch at its ends and middle."""
    wide, deep, tall = size
    curb_high = tall * 0.1
    length, half = wide * 0.92, deep * 0.46
    wall_top = curb_high + tall * 0.2
    rise = tall * 0.66
    shell = deep * 0.015
    curb = kit.block(wide, curb_high, deep, (0, curb_high / 2, 0))
    walls = [kit.block(length, wall_top - curb_high, shell, (0, (curb_high + wall_top) / 2, side * (half - shell / 2)))
             for side in (-1, 1)]
    hood = [arch(length, half, wall_top, rise, shell)] + walls
    for side in (-1, 1):
        face = arch_face(half, wall_top - curb_high, rise, shell, 0.0)
        face.apply_translation([side * (length / 2 - shell / 2), curb_high, 0])
        hood.append(face)
    louvre = []
    field_wide, field_high = half * 1.1, (wall_top - curb_high) + rise * 0.55
    for side in (-1, 1):
        slats_part = trimesh.util.concatenate([kit.frame(field_wide, field_high, shell * 3, shell * 2.5),
                                               kit.louvres(field_wide - shell * 5, field_high - shell * 5, slats,
                                                           shell * 4, lean=35.0)])
        slats_part.apply_transform(trimesh.transformations.rotation_matrix(side * math.pi / 2, [0, 1, 0]))
        slats_part.apply_translation([side * length / 2, curb_high + field_high / 2 + shell * 2, 0])
        louvre.append(slats_part)
    crown = wall_top + rise
    strip_wide = deep * 0.22
    louvre.append(kit.frame(length * 0.86, strip_wide, shell * 4, shell * 3))
    louvre[-1].apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
    louvre[-1].apply_translation([0, crown - shell, 0])
    for number in range(int(length * 0.86 / (strip_wide * 0.3))):
        x = -length * 0.43 + strip_wide * 0.3 * (number + 0.5)
        slat = kit.block(strip_wide * 0.08, shell * 3, strip_wide * 0.9, (x, crown + shell * 0.5, 0))
        slat.apply_transform(trimesh.transformations.rotation_matrix(math.radians(30), [0, 0, 1], [x, crown, 0]))
        louvre.append(slat)
    band_wide = wide * 0.035
    bands = [arch(band_wide, half + shell * 1.5, wall_top, rise + shell * 1.5, shell * 2.5)
             for _ in (-1, 0, 1)]
    for band, x in zip(bands, (-length / 2 + band_wide / 2, 0.0, length / 2 - band_wide / 2)):
        band.apply_translation([x, 0, 0])
    found = {"curb": curb, "hood": trimesh.util.concatenate(hood), "louvre": trimesh.util.concatenate(louvre),
             "rib": trimesh.util.concatenate(bands)}
    return filled(found, size)


def flush_lamp(size):
    """A flush deck lamp (the pad's red ones under its warning lights), lying top up: a square rounded housing let
    into the deck, a raised bezel rim round it, the lamp under a domed square lens, four corner screws."""
    wide, deep, tall = size
    housing = turned_up(kit.plate(wide, deep, tall * 0.5, radius=wide * 0.09, bevel=tall * 0.08))
    bezel = turned_up(kit.plate(wide * 0.9, deep * 0.9, tall * 0.25, radius=wide * 0.08, bevel=tall * 0.06,
                                back=tall * 0.5))
    lamp = turned_up(kit.plate(wide * 0.6, deep * 0.6, tall * 0.18, radius=wide * 0.05, back=tall * 0.6))
    lens = turned_up(kit.plate(wide * 0.66, deep * 0.66, tall * 0.28, radius=wide * 0.06, bevel=tall * 0.14,
                               back=tall * 0.72))
    corner = wide * 0.37
    screws = trimesh.util.concatenate([kit.screw(wide * 0.03, (x, tall * 0.75, z), axis="y")
                                       for x in (-corner, corner) for z in (-corner, corner)])
    found = {"housing": housing, "bezel": bezel, "lamp": lamp, "lens": lens, "screw": screws}
    return filled(found, size)


def access_arm(size, bays=7):
    """A crew access arm (the pad's, from the tower to the rocket's hatch) along x, open at both ends: a deck, posts
    at every bay's end on both sides with a top and a bottom chord, an X brace in every bay just inside its glass
    pane, and a curved roof over arch ribs at the posts."""
    wide, deep, tall = size
    deck = tall * 0.07
    eave = tall * 0.72
    post = deep * 0.05
    side_z = deep / 2 - post / 2
    bay = wide / bays
    xs = [-wide / 2 + post / 2 + (wide - post) * number / bays for number in range(bays + 1)]
    floor = trimesh.util.concatenate([kit.block(wide, deck, deep, (0, deck / 2, 0)),
                                      kit.block(wide, deck * 0.6, post, (0, deck * 1.3, side_z)),
                                      kit.block(wide, deck * 0.6, post, (0, deck * 1.3, -side_z))])
    frame = []
    for side in (-1, 1):
        z = side * side_z
        frame += [kit.block(post, eave - deck, post, (x, (deck + eave) / 2, z)) for x in xs]
        frame += [kit.block(wide, post, post, (0, eave - post / 2, z)), kit.block(wide, post, post, (0, deck * 2, z))]
    brace = []
    low, high = deck * 2 + post / 2, eave - post
    for side in (-1, 1):
        z = side * (side_z - post * 0.7)
        for left, right in zip(xs[:-1], xs[1:]):
            brace += [kit.rod(post * 0.3, (left, low, z), (right, high, z), sections=10),
                      kit.rod(post * 0.3, (right, low, z), (left, high, z), sections=10)]
    pane = deep * 0.008
    glass = [kit.block(bay - post * 1.4, high - low - post * 0.4, pane, ((left + right) / 2, (low + high) / 2,
                                                                         side * (deep / 2 - pane / 2)))
             for side in (-1, 1) for left, right in zip(xs[:-1], xs[1:])]
    shell = deep * 0.015
    roof = arch(wide, deep / 2, eave, tall - eave, shell)
    ribs = [arch(post, deep / 2 - shell, eave, tall - eave - shell, post * 0.8) for _ in xs]
    for rib, x in zip(ribs, xs):
        rib.apply_translation([x, 0, 0])
    found = {"floor": floor, "frame": trimesh.util.concatenate(frame), "brace": trimesh.util.concatenate(brace),
             "glass": trimesh.util.concatenate(glass), "roof": roof, "rib": trimesh.util.concatenate(ribs)}
    return filled(found, size)


def display(size, stand="pedestal"):
    """A lit display: its screen in a rounded case with a bezel, on a `pedestal` (a street's info kiosk: a neck on a
    foot plate) or on a solid skirted base between two `truss` uprights joined by a top rail (a stage's screen)."""
    wide, deep, tall = size
    if stand == "pedestal":
        case_low, case_high, case_deep, case_wide = tall * 0.38, tall * 0.62, deep * 0.55, wide
    elif stand == "truss":
        case_low, case_high, case_deep, case_wide = tall * 0.16, tall * 0.76, deep * 0.4, wide * 0.92
    else:
        raise ValueError(f"no display stand {stand!r} (pedestal, truss)")
    case = kit.plate(case_wide, case_high, case_deep, radius=case_wide * 0.02, bevel=case_deep * 0.08,
                     back=-case_deep / 2)
    case.apply_translation([0, case_low + case_high / 2, 0])
    screen = kit.plate(case_wide * 0.9, case_high * 0.86, case_deep * 0.06, radius=case_wide * 0.008,
                       back=case_deep / 2 - case_deep * 0.03)
    screen.apply_translation([0, case_low + case_high / 2, 0])
    if stand == "pedestal":
        stand_part = trimesh.util.concatenate([kit.block(wide * 0.34, case_low, case_deep * 0.6, (0, case_low / 2, 0)),
                                               kit.plate(wide * 0.8, deep, tall * 0.04, radius=wide * 0.04,
                                                         bevel=tall * 0.01, back=0.0)])
        foot = stand_part.split(only_watertight=False)
        stand_part = trimesh.util.concatenate([foot[0]] + [turned_up(piece) for piece in foot[1:]])
        return filled({"case": case, "screen": screen, "stand": stand_part}, size)
    base = kit.block(wide, case_low * 0.9, deep, (0, case_low * 0.45, 0))
    truss = []
    rod = deep * 0.06
    top = case_low + case_high + tall * 0.06
    for x in (-wide / 2 + rod, wide / 2 - rod):
        legs = [(x, z) for z in (-deep / 2 + rod, deep / 2 - rod)]
        truss += [kit.rod(rod, (x, case_low * 0.9, z), (x, top, z), sections=10) for x, z in legs]
        rungs = 7
        for number in range(rungs):
            y0 = case_low * 0.9 + (top - case_low * 0.9) * number / rungs
            y1 = case_low * 0.9 + (top - case_low * 0.9) * (number + 1) / rungs
            start, end = (legs[0], legs[1]) if number % 2 == 0 else (legs[1], legs[0])
            truss.append(kit.rod(rod * 0.6, (x, y0, start[1]), (x, y1, end[1]), sections=8))
    truss += [kit.rod(rod, (-wide / 2 + rod, top, z), (wide / 2 - rod, top, z), sections=10)
              for z in (-deep / 2 + rod, deep / 2 - rod)]
    return filled({"case": case, "screen": screen, "base": base, "truss": trimesh.util.concatenate(truss)}, size)


def hex_bolt(size):
    """A hex bolt on its flange facing +z (a porthole ring's twelve, the capsule's): a flat washer, the six-sided head
    chamfered at its crown, the threaded end of the stud standing past it."""
    wide, deep, tall = size
    washer = kit.turned([(0, 0), (wide * 0.5, 0), (wide * 0.5, deep * 0.15), (0, deep * 0.15)], sections=24)
    head = kit.turned([(0, deep * 0.14), (wide * 0.45, deep * 0.14), (wide * 0.45, deep * 0.62),
                       (wide * 0.36, deep * 0.72), (0, deep * 0.72)], sections=6)
    stud = kit.turned([(0, deep * 0.7), (wide * 0.2, deep * 0.7), (wide * 0.2, deep * 0.94), (wide * 0.15, deep),
                       (0, deep)], sections=16)
    return filled({"washer": washer, "head": head, "stud": stud}, size)


def shock_strut(size):
    """A couch's shock strut (Soyuz's, its legs to the floor), standing up y: a foot plate screwed to the floor, a
    clevis's two lugs and pin, the damper's cylinder with its gland ring, the chromed piston rod out of it and the
    top eye that takes the couch's pin."""
    wide, deep, tall = size
    foot = kit.plate(wide, deep, tall * 0.04, radius=wide * 0.1, bevel=tall * 0.008)
    foot = turned_up(foot)
    screws = trimesh.util.concatenate([kit.screw(wide * 0.07, (x, tall * 0.04, z), axis="y")
                                       for x in (-wide * 0.36, wide * 0.36) for z in (-deep * 0.36, deep * 0.36)])
    lugs = trimesh.util.concatenate([kit.block(wide * 0.12, tall * 0.1, deep * 0.4, (side * wide * 0.2, tall * 0.09, 0))
                                     for side in (-1, 1)])
    pin = kit.rod(deep * 0.07, (-wide * 0.3, tall * 0.1, 0), (wide * 0.3, tall * 0.1, 0), sections=12)
    cylinder = trimesh.util.concatenate([kit.rod(wide * 0.26, (0, tall * 0.1, 0), (0, tall * 0.62, 0), sections=20),
                                         kit.rod(wide * 0.3, (0, tall * 0.58, 0), (0, tall * 0.64, 0), sections=20)])
    piston = kit.rod(wide * 0.1, (0, tall * 0.63, 0), (0, tall * 0.9, 0), sections=16)
    eye = trimesh.util.concatenate([kit.block(wide * 0.22, tall * 0.1, deep * 0.26, (0, tall * 0.94, 0)),
                                    kit.rod(deep * 0.07, (-wide * 0.2, tall * 0.95, 0), (wide * 0.2, tall * 0.95, 0),
                                            sections=12)])
    found = {"foot": foot, "screw": screws, "clevis": trimesh.util.concatenate([lugs, pin]), "cylinder": cylinder,
             "piston": piston, "eye": eye}
    return filled(found, size)


def ecs_outlet(size, vanes=5):
    """A cabin air (ECS) outlet where its hose joins the wall, facing +z: a square flange plate screwed to the wall,
    a round collar standing off it, the swivel nozzle in it behind `vanes` grille vanes, and the hose's cuff and
    stub leaving the collar downward."""
    wide, deep, tall = size
    flange = kit.plate(wide, tall, deep * 0.14, radius=wide * 0.12, bevel=deep * 0.03)
    corner = wide * 0.38
    screws = trimesh.util.concatenate([kit.screw(wide * 0.035, (x, y, deep * 0.14), axis="z")
                                       for x in (-corner, corner) for y in (-corner, corner)])
    collar = kit.turned([(wide * 0.2, deep * 0.12), (wide * 0.36, deep * 0.12), (wide * 0.36, deep * 0.52),
                         (wide * 0.3, deep * 0.6), (wide * 0.2, deep * 0.6), (wide * 0.2, deep * 0.12)], sections=32)
    nozzle = kit.turned([(0, deep * 0.3), (wide * 0.27, deep * 0.3), (wide * 0.26, deep * 0.62),
                         (wide * 0.2, deep * 0.72), (0, deep * 0.72)], sections=32)
    pitch = wide * 0.4 / vanes
    grille = trimesh.util.concatenate([kit.block(wide * 0.4, wide * 0.012, deep * 0.06,
                                                 (0, -wide * 0.2 + pitch * (number + 0.5), deep * 0.74))
                                       for number in range(vanes)])
    cuff = kit.rod(wide * 0.13, (0, -tall * 0.24, deep * 0.36), (0, -tall * 0.36, deep * 0.36), sections=20)
    hose = kit.rod(wide * 0.11, (0, -tall * 0.35, deep * 0.36), (0, -tall * 0.5, deep * 0.36), sections=16)
    found = {"flange": flange, "screw": screws, "collar": trimesh.util.concatenate([collar, cuff]), "nozzle": nozzle,
             "grille": grille, "hose": hose}
    return filled(found, size)


def rivet(radius, at, axis):
    """A round rivet head `radius` across, a low dome seated at `at` facing `axis`."""
    rise = radius * 0.6
    return kit.turned([(0, 0), (radius, 0), (radius * 0.8, rise * 0.6), (radius * 0.4, rise), (0, rise)], at, axis,
                      sections=8)


def rivet_row(start, end, step, radius, axis, clear=()):
    """Rivets about `step` apart from `start` to `end` (both ends included), each facing `axis`, none within `clear`'s
    (x, half width) spans."""
    start, end = np.asarray(start, float), np.asarray(end, float)
    count = max(2, int(round(np.linalg.norm(end - start) / step)) + 1)
    spots = [start + (end - start) * number / (count - 1) for number in range(count)]
    return [rivet(radius, spot, axis) for spot in spots if all(abs(spot[0] - x) > half for x, half in clear)]


def box_beam(size, sections=4):
    """A riveted steel box girder along x (the pad's corridor floor beam): a top and a bottom flange plate a little
    wider than the box, two webs, closed end plates, an upright stiffener about every metre along both webs, the
    girder made of `sections` lengths joined by splice plates on both webs and over the top flange, and rows of rivets
    along every flange edge, down each splice plate and over the top splices."""
    wide, deep, tall = size
    flange = min(tall, deep) * 0.02
    web = flange * 0.6
    side = deep / 2 - deep * 0.03  # a web's outer face, the flanges standing out past it
    inner = tall - 2 * flange
    middle = tall / 2
    flanges = [kit.block(wide, flange, deep, (0, flange / 2, 0)), kit.block(wide, flange, deep, (0, tall - flange / 2, 0))]
    webs = [kit.block(wide, inner, web, (0, middle, sign * (side - web / 2))) for sign in (-1, 1)]
    ends = [kit.block(web, inner, 2 * side - 2 * web, (sign * (wide / 2 - web / 2), middle, 0)) for sign in (-1, 1)]
    joints = [-wide / 2 + wide * number / sections for number in range(1, sections)]
    splice_wide, splice_thick = min(0.36, wide / sections * 0.1), web * 0.8
    bar_wide, bar_out = flange * 2.2, deep * 0.022
    bays = max(2, int(round(wide / 1.0)))
    stations = [-wide / 2 + wide * number / bays for number in range(1, bays)]
    stations = [x for x in stations if all(abs(x - joint) > splice_wide for joint in joints)]
    stiffeners, splices, rivets = [], [], []
    head, pitch = flange * 0.4, max(0.12, flange * 4)
    for sign in (-1, 1):
        face = sign * side
        stiffeners += [kit.block(bar_wide, inner, bar_out, (x, middle, face + sign * bar_out / 2)) for x in stations]
        splices += [kit.block(splice_wide, inner * 0.94, splice_thick, (x, middle, face + sign * splice_thick / 2))
                    for x in joints]
        for y in (flange + head * 2.5, tall - flange - head * 2.5):
            rivets += rivet_row((-wide / 2 + pitch / 2, y, face), (wide / 2 - pitch / 2, y, face), pitch, head,
                                (0, 0, sign), [(x, splice_wide / 2 + head) for x in joints + stations])
        for x in joints:
            low, high = middle - inner * 0.42, middle + inner * 0.42
            for offset in (-splice_wide / 4, splice_wide / 4):
                rivets += rivet_row((x + offset, low, face + sign * splice_thick),
                                    (x + offset, high, face + sign * splice_thick), pitch, head, (0, 0, sign))
        for y in (tall, 0.0):  # the flanges' rivet rows over each web, on the top and under the bottom
            rivets += rivet_row((-wide / 2 + pitch / 2, y, face - web / 2), (wide / 2 - pitch / 2, y, face - web / 2),
                                pitch, head, (0, 1 if y else -1, 0), [(x, splice_wide / 2 + head) for x in joints])
    for x in joints:  # the top flange's splice plate and its rivets
        splices.append(kit.block(splice_wide, splice_thick, deep * 0.9, (x, tall + splice_thick / 2, 0)))
        for offset in (-splice_wide / 4, splice_wide / 4):
            rivets += rivet_row((x + offset, tall + splice_thick, -deep * 0.4), (x + offset, tall + splice_thick,
                                                                               deep * 0.4), pitch, head, "y")
    found = {"flange": trimesh.util.concatenate(flanges), "web": trimesh.util.concatenate(webs + ends),
             "stiffener": trimesh.util.concatenate(stiffeners), "splice": trimesh.util.concatenate(splices),
             "rivet": trimesh.util.concatenate(rivets)}
    return filled(found, size)


def box_between(low, high):
    """An axis-aligned box from its `low` corner to its `high` corner (x, y, z)."""
    low, high = np.asarray(low, float), np.asarray(high, float)
    return kit.block(*(high - low), (low + high) / 2)


def member(start, end, wide, thick, normal):
    """A straight flat member from `start` to `end`: `wide` across it in its face, `thick` along that face's
    `normal`; one convex bar, closed."""
    start, end, normal = (np.asarray(point, float) for point in (start, end, normal))
    along = (end - start) / np.linalg.norm(end - start)
    across = np.cross(normal, along)
    across /= np.linalg.norm(across)
    return hull([point + across * side * wide / 2 + normal * way * thick / 2 for point in (start, end)
                 for side in (-1, 1) for way in (-1, 1)])


def triangle_plate(corner, first, second, thick, normal):
    """A flat triangular plate `thick` along `normal`: its corner at `corner`, its legs to `corner + first` and
    `corner + second`."""
    corner, first, second, normal = (np.asarray(point, float) for point in (corner, first, second, normal))
    return hull([point + normal * way * thick / 2 for point in (corner, corner + first, corner + second)
                 for way in (-1, 1)])


LATTICE_FACES = {"+x": ((1, 0, 0), (0, 0, 1)), "-x": ((-1, 0, 0), (0, 0, 1)), "+z": ((0, 0, 1), (1, 0, 0)),
                 "-z": ((0, 0, -1), (1, 0, 0))}


def portal_of(doorway, tops, panels):
    """A lattice doorway ([face, panel] or [face, panel, sill]) as (face, panel, bay): its bay the one whose bottom
    girt's top stands at its sill (within 1 cm), the bottom bay (0) when it names none; ValueError on a face, panel or
    sill the tower does not have."""
    face, panel = doorway[0], int(doorway[1])
    if face not in LATTICE_FACES or not 0 <= panel < panels:
        raise ValueError(f"lattice_tower: doorway {list(doorway)} is no face of {sorted(LATTICE_FACES)} and panel "
                         f"under {panels}")
    if len(doorway) < 3:
        return face, panel, 0
    bays = [bay for bay, top in enumerate(tops[:-1]) if bay > 0 and abs(top - float(doorway[2])) <= 0.01]
    if not bays:
        raise ValueError(f"lattice_tower: doorway {list(doorway)}'s sill is no girt under the top "
                         f"({[round(top, 3) for top in tops[1:-1]]})")
    return face, panel, bays[0]


def lattice_tower(size, girts=None, bays=10, panels=2, column=0.6, doorways=(), head=2.5):
    """A launch tower's square open steel lattice (the pad's, the cabin, stair, levels, ladders and lamps laid on it):
    a box `column` square at each corner standing from the deck to the top; on each of the four faces an I-section
    girt at every height of `girts` (each its top, metres up; `bays` even bays when not given) flush with the face,
    each bay split into `panels` by an upright strut, every panel X-braced by two straight flat bars passing each
    other back to back, a gusset plate where they cross and at each of their four ends, and a base plate under each
    column. Each of `doorways` ([face, panel] or [face, panel, sill]: a face of LATTICE_FACES, a panel counted from its
    face's low `along` end, and the height of one of `girts` whose bay it opens, the bottom bay when none is given) is
    a way through the face there: a portal with a header girt whose foot stands `head` metres over its sill across it
    and the panel's X-bracing laid over the header; at the bottom bay no bottom girt under it, higher up the girt under
    it kept (the level's floor laid on it), and the upright strut between two portals of one bay standing from their
    header (pad@31: a crew arm 2.6 m wide at the 41.75 m level met the strut, brace feet and gussets mid-way, 2099
    #161). Built at the row's size: `girts` keep their heights."""
    wide, deep, tall = size
    girts = sorted(girts) if girts else [tall * number / bays for number in range(1, bays + 1)]
    flange, web, girt_deep, girt_high = 0.04, 0.03, column * 0.5, column * 0.66
    tops = [girt_high] + [height for height in girts if height > girt_high * 2]
    portals = {portal_of(doorway, tops, panels) for doorway in doorways}
    for face, panel, bay in portals:
        sill = 0.0 if bay == 0 else tops[bay]
        if not girt_high < head < tops[bay + 1] - sill - girt_high * 3:
            raise ValueError(f"lattice_tower: a doorway's head {head} m does not fit its bay ({sill} to "
                             f"{tops[bay + 1]} m)")
    found = {"column": [], "girt": [], "brace": [], "gusset": []}
    for x in (-1, 1):
        for z in (-1, 1):
            corner = np.array([x * wide / 2, 0.0, z * deep / 2])
            inner = corner - np.array([x * column, 0.0, z * column])
            found["column"].append(box_between(np.minimum(corner, inner) + [0, 0.04, 0],
                                               np.maximum(corner, inner) + [0, tall, 0]))
            plate_inner = corner - np.array([x * (column + 0.25), 0.0, z * (column + 0.25)])
            found["gusset"].append(box_between(np.minimum(corner, plate_inner), np.maximum(corner, plate_inner) +
                                               [0, 0.04, 0]))
    for face, (normal, along) in LATTICE_FACES.items():
        out, half = (wide / 2, deep / 2) if face.endswith("x") else (deep / 2, wide / 2)
        normal, along = np.array(normal, float), np.array(along, float)

        def at(u, y, depth):
            return normal * (out - depth) + along * u + np.array([0.0, y, 0.0])

        def girt(top, start, end):  # an I-section girt from `start` to `end` along the face: two flanges and a web
            low = top - girt_high
            for y0, y1 in ((top - flange, top), (low, low + flange)):
                found["girt"].append(box_between(np.minimum(at(start, y0, 0), at(end, y1, girt_deep)),
                                                 np.maximum(at(start, y0, 0), at(end, y1, girt_deep))))
            found["girt"].append(box_between(
                np.minimum(at(start, low + flange, (girt_deep - web) / 2), at(end, top - flange, (girt_deep + web) / 2)),
                np.maximum(at(start, low + flange, (girt_deep - web) / 2), at(end, top - flange, (girt_deep + web) / 2))))

        span = half - column
        strut = column * 0.45
        edges = [-span + (2 * span) * number / panels for number in range(panels + 1)]
        ways = sorted(panel for named, panel, bay in portals if named == face and bay == 0)
        kept = [-span]  # the bottom girt runs on under the struts and between the face's portals
        for panel in ways:
            kept += [edges[panel] + (strut / 2 if panel > 0 else 0.0),
                     edges[panel + 1] - (strut / 2 if panel + 1 < panels else 0.0)]
        kept.append(span)
        for start, end in zip(kept[::2], kept[1::2]):
            if end - start > 1e-6:
                girt(tops[0], start, end)
        for top in tops[1:]:
            girt(top, -span, span)
        for bay, (low_top, high_top) in enumerate(zip(tops[:-1], tops[1:])):
            y1 = high_top - girt_high
            opened = {panel for named, panel, at_bay in portals if named == face and at_bay == bay}
            header = (0.0 if bay == 0 else low_top) + head + girt_high  # a portal's header girt's top
            for number, middle in enumerate(edges[1:-1], 1):  # the panels' upright struts, over two portals' header
                foot = header if {number - 1, number} <= opened else low_top
                found["girt"].append(box_between(np.minimum(at(middle - strut / 2, foot, 0), at(middle + strut / 2, y1, strut)),
                                                 np.maximum(at(middle - strut / 2, foot, 0), at(middle + strut / 2, y1, strut))))
            for number, (left, right) in enumerate(zip(edges[:-1], edges[1:])):
                left += strut / 2 if left > -span else 0.0
                right -= strut / 2 if right < span else 0.0
                y0 = low_top
                if number in opened:  # a portal: its header girt, the X-bracing over it
                    girt(header, left, right)
                    y0 = header
                bar, thick = column * 0.36, column * 0.16
                front, back = column * 0.12 + thick / 2, column * 0.12 + thick * 1.5
                found["brace"] += [member(at(left, y0, front), at(right, y1, front), bar, thick, normal),
                                   member(at(right, y0, back), at(left, y1, back), bar, thick, normal)]
                plate = column * 0.06
                on_face = column * 0.12 - plate / 2
                middle = at((left + right) / 2, (y0 + y1) / 2, on_face)
                found["gusset"].append(member(middle - [0, column * 0.55, 0], middle + [0, column * 0.55, 0],
                                              column * 1.1, plate, normal))
                leg = min(right - left, y1 - y0) * 0.16
                for u, y, way_u, way_y in ((left, y0, 1, 1), (right, y0, -1, 1), (left, y1, 1, -1),
                                           (right, y1, -1, -1)):
                    found["gusset"].append(triangle_plate(at(u, y, on_face), along * way_u * leg,
                                                          np.array([0.0, way_y * leg, 0.0]), plate, normal))
    return filled({name: trimesh.util.concatenate(meshes) for name, meshes in found.items()}, size)


def steel_door(size, window=(0.2, 0.2), wire=0.04):
    """A framed steel service door facing +z (a tower base's): a pressed steel frame (jambs, head, a low sill and its
    stop strips), the leaf (stiles and rails round two recessed panels, the upper one holding a small wired-glass
    window in a glazing bead), the window's pane with its square wire mesh set inside it, a lever handle on each side
    on its escutcheon plate, three barrel hinges on the leaf's left edge and a kick plate along its foot. `window` is
    its pane's (wide, high) share of the leaf; `wire` the mesh's pitch in metres."""
    wide, deep, tall = size
    jamb, head, sill = 0.1, 0.1, 0.025
    gap = 0.004
    leaf_thick = min(0.055, deep * 0.4)
    stop = 0.025
    frame = [box_between((-wide / 2, 0, -deep / 2), (-wide / 2 + jamb, tall - head, deep / 2)),
             box_between((wide / 2 - jamb, 0, -deep / 2), (wide / 2, tall - head, deep / 2)),
             box_between((-wide / 2, tall - head, -deep / 2), (wide / 2, tall, deep / 2)),
             box_between((-wide / 2 + jamb, 0, -deep / 2), (wide / 2 - jamb, sill, deep / 2))]
    back = -leaf_thick / 2 - stop  # the stop strips behind the leaf, round the opening
    frame += [box_between((-wide / 2 + jamb, sill, back), (-wide / 2 + jamb + stop, tall - head, -leaf_thick / 2)),
              box_between((wide / 2 - jamb - stop, sill, back), (wide / 2 - jamb, tall - head, -leaf_thick / 2)),
              box_between((-wide / 2 + jamb, tall - head - stop, back), (wide / 2 - jamb, tall - head, -leaf_thick / 2))]
    left, right = -wide / 2 + jamb + gap, wide / 2 - jamb - gap
    foot, crown = sill + gap, tall - head - gap
    leaf_wide, leaf_high = right - left, crown - foot
    half = leaf_thick / 2
    stile, rail_top, rail_low, rail_mid = 0.13, 0.13, 0.24, 0.2
    mid = foot + leaf_high * 0.48
    leaf = [box_between((left, foot, -half), (left + stile, crown, half)),
            box_between((right - stile, foot, -half), (right, crown, half)),
            box_between((left + stile, crown - rail_top, -half), (right - stile, crown, half)),
            box_between((left + stile, foot, -half), (right - stile, foot + rail_low, half)),
            box_between((left + stile, mid - rail_mid / 2, -half), (right - stile, mid + rail_mid / 2, half))]
    inset = half * 0.45  # the panels sit back from both faces of the leaf
    panel_low, panel_high = mid + rail_mid / 2, crown - rail_top
    pane_wide, pane_high = leaf_wide * window[0], leaf_high * window[1]
    pane_middle = (panel_low + panel_high) / 2
    pane_x0, pane_x1 = -pane_wide / 2 + (left + right) / 2, pane_wide / 2 + (left + right) / 2
    pane_y0, pane_y1 = pane_middle - pane_high / 2, pane_middle + pane_high / 2
    x0, x1 = left + stile, right - stile
    panel = [box_between((x0, foot + rail_low, -inset), (x1, mid - rail_mid / 2, inset)),
             box_between((x0, panel_low, -inset), (pane_x0, panel_high, inset)),
             box_between((pane_x1, panel_low, -inset), (x1, panel_high, inset)),
             box_between((pane_x0, panel_low, -inset), (pane_x1, pane_y0, inset)),
             box_between((pane_x0, pane_y1, -inset), (pane_x1, panel_high, inset))]
    bead = 0.03
    for face in (-1, 1):  # a raised moulding round each panel and a glazing bead round the window, both faces
        z0, z1 = sorted((face * inset, face * (half + 0.006)))
        for (a0, b0, a1, b1) in ((x0, foot + rail_low, x1, mid - rail_mid / 2), (x0, panel_low, x1, panel_high),
                                 (pane_x0 - bead, pane_y0 - bead, pane_x1 + bead, pane_y1 + bead)):
            leaf += [box_between((a0, b0, z0), (a1, b0 + bead, z1)), box_between((a0, b1 - bead, z0), (a1, b1, z1)),
                     box_between((a0, b0 + bead, z0), (a0 + bead, b1 - bead, z1)),
                     box_between((a1 - bead, b0 + bead, z0), (a1, b1 - bead, z1))]
    glass_half = 0.004
    glass = box_between((pane_x0, pane_y0, -glass_half), (pane_x1, pane_y1, glass_half))
    strand = 0.0016
    wires = [box_between((x - strand / 2, pane_y0 + 0.002, -strand / 2), (x + strand / 2, pane_y1 - 0.002, strand / 2))
             for x in np.arange(pane_x0 + wire / 2, pane_x1, wire)]
    wires += [box_between((pane_x0 + 0.002, y - strand / 2, -strand / 2), (pane_x1 - 0.002, y + strand / 2, strand / 2))
              for y in np.arange(pane_y0 + wire / 2, pane_y1, wire)]
    handle_y, handle_x = foot + 1.05, right - stile / 2
    handle = []
    for face in (-1, 1):
        plate_z = face * half
        handle.append(kit.block(0.05, 0.24, 0.012, (handle_x, handle_y - 0.04, plate_z + face * 0.006)))
        stem_z = plate_z + face * 0.06
        handle.append(kit.rod(0.011, (handle_x, handle_y, plate_z), (handle_x, handle_y, stem_z), sections=14))
        handle.append(kit.rod(0.011, (handle_x + 0.01, handle_y, stem_z), (handle_x - 0.13, handle_y, stem_z),
                              sections=14))
    hinge = []
    radius = 0.014
    for height in (foot + 0.25, foot + leaf_high / 2, crown - 0.25):
        hinge.append(kit.rod(radius, (left - gap / 2, height - 0.07, half + radius * 0.6),
                             (left - gap / 2, height + 0.07, half + radius * 0.6), sections=14))
        hinge.append(kit.block(0.06, 0.12, 0.003, (left - gap / 2, height, half + 0.0015)))
    kick = box_between((x0 - stile * 0.6, foot + 0.02, half), (x1 + stile * 0.6, foot + rail_low * 0.95, half + 0.003))
    found = {"frame": trimesh.util.concatenate(frame), "leaf": trimesh.util.concatenate(leaf),
             "panel": trimesh.util.concatenate(panel), "glass": glass, "wire": trimesh.util.concatenate(wires),
             "handle": trimesh.util.concatenate(handle), "hinge": trimesh.util.concatenate(hinge), "kick": kick}
    return filled(found, size)


def stage(size, steps=3):
    """A raised stage (the square's, its close-up's proportions): a solid deck the row's height with its top's two
    panel joints, and `steps` treads centred on its front, half its width wide, each a rise of the height over
    `steps` + 1 and a tread of 6% of the depth, the deck behind them."""
    wide, deep, tall = size
    tread = deep * 0.06
    deck_deep = deep - steps * tread
    rise = tall / (steps + 1)
    deck = kit.block(wide, tall, deck_deep, (0, tall / 2, -deep / 2 + deck_deep / 2))
    joint = [kit.block(wide * 0.98, tall * 0.02, deck_deep * 0.006, (0, tall, -deep / 2 + deck_deep * share))
             for share in (0.36, 0.7)]
    flight = [kit.block(wide * 0.53, rise * (number + 1), tread + (0.01 if number == steps - 1 else 0.0),
                        (0, rise * (number + 1) / 2, deep / 2 - tread * (number + 0.5) - (0.005 if number == steps - 1
                                                                                        else 0.0)))
              for number in range(steps)]  # each tread its own band, none overlapping another's faces
    return filled({"deck": deck, "joint": trimesh.util.concatenate(joint),
                   "steps": trimesh.util.concatenate(flight)}, size)


KINDS = {"hook_clamp": hook_clamp, "vent_hood": vent_hood, "flush_lamp": flush_lamp, "access_arm": access_arm,
         "display": display, "hex_bolt": hex_bolt, "shock_strut": shock_strut, "ecs_outlet": ecs_outlet,
         "box_beam": box_beam, "lattice_tower": lattice_tower, "steel_door": steel_door, "stage": stage}
