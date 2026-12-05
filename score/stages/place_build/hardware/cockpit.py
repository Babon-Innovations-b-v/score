"""A real cockpit's panel hardware and cabin clutter built as products (2099 #246, the capsule's real-reference
rebuild, 2026-11-28; the owner on capsule@31: "this is mad ugly? i tought we went for real cockpit, triple a feel"):
each part sized and shaped from the Apollo Block II main display console (the Operations Handbook's drawing, the
Block I panel at Jurvetson's photo), with Soyuz and Crew Dragon for the clutter, from the hardware vocabulary
(`hardware`: plates, turned pieces, bent bars, screw heads) and raised stencil lettering set in Jost (`FONT`, SIL OFL,
a Futura-like face as Apollo's nomenclature), so nothing is a picture.

    lit_key(size, words, ...)          a square lit push key, its word raised on its cap
    rotary(size, positions, ...)       a pointer rotary switch: a white chicken-head pointer in a grey cup, ticks
                                       and position words round its arc
    toggle_well(size, ...)             an Apollo lever toggle in its raised well (bushing, nut, bat lever), its
                                       position words, wickets, and a hinged guard cover, hazard-striped or red
    talkback(size, ...)                a talkback flag window: a bezel, glass and a flag, grey over barber pole
    panel_plate(size, outline, ...)    an odd-shaped panel plate, chamfered, Dzus fasteners round its edge, its number
    main_console(size, ...)            the curved main display console: a crescent shell tilted back, bay rails,
                                       fasteners and a brow, its bays' frames in its record
    velcro(size), checklist(size, ...), strap(size), loom(size, ...)   the cabin's clutter
    hand_stick(size, ...)              a hand controller on its armrest (2099 #265, capsule@37's picture-made stick
                                       read rough): a screwed base plate, a rubber boot, a shaft and a pistol grip
                                       leaning forward with its trigger, thumb button and hat; pitches and rolls
    throttle_quadrant(size, ...)       a throttle lever in its quadrant (2099 #265): a housing with a rounded top, a
                                       dark slot strip along it, ticks on its side, the lever and its T knob; it swings
                                       from idle (aft) to full (forward)

Each kind returns (parts, notes): `notes` carries `moves` (a moving part the game animates: its parts, `turn` about
an axis through a pivot over a range of degrees or `slide` along a direction) and the console's `bays`, in the
product's own frame (hardware.parts shifts them with it). `FINISHES` names each part's library surface and colour.
"""
import math
import pathlib

import numpy as np
import trimesh

from score.stages.place_build import hardware as kit

REPO = pathlib.Path(__file__).resolve().parents[4]
# The stencil face: Jost Medium (the Jost Project Authors, SIL OFL 1.1, data/fonts/jost/OFL.txt; the variable font
# github.com/google/fonts ofl/jost/Jost[wght].ttf, sha256 6343b709..., instanced at wght 500 with fontTools), a
# geometric sans after Futura, as the Apollo panels' nomenclature was set.
FONT = REPO / "data/fonts/jost/Jost-Medium.ttf"
SET_PX = 256  # the size a line is set at before it is cut into rows
INK = 0.00018  # metres raised stencil ink stands off its face
LINE_GAP = 0.55  # share of the cap height between two lines
APOLLO_GREY = "#878c90"  # the MDC's flat medium grey, slightly blue (the Jurvetson panel, the AOH's colour notes)
WALL_GREY = "#a6a9a7"  # the cabin walls' worn light grey (the coordinator, 2026-11-28: "as Apollo and the concept")
PAINT, ANODISED, GLOW = "surface/painted_metal@1", "surface/anodized@1", "surface/glowing@1"
CHROME = "surface/simready_m_opaque_metal_chrome_scratched_a01_0f3bf5cd@1"
CLOTH, RUBBER, GLASS = "surface/cloth@1", "surface/rubber@2", "surface/glass@2"
CARD = "surface/simready_m_opaque_cardboard_white_clean_a01_47d95818@1"
# Each part's library surface and palette colour (None: the surface's own): worn grey painted metal chipped at its
# edges (painted_metal's wear), black anodised, white enamel ink, hazard yellow and black, chrome, glass, a glow.
FINISHES = {
    "plate": (PAINT, APOLLO_GREY), "shell": (PAINT, APOLLO_GREY), "well": (PAINT, APOLLO_GREY),
    "skirt": (PAINT, APOLLO_GREY), "rail": (PAINT, "#7b8084"), "brow": (ANODISED, "#1b1c1e"),
    "wicket": (PAINT, APOLLO_GREY), "fastener": (PAINT, "#5d6266"),
    "housing": (ANODISED, "#18191b"), "bezel": (ANODISED, "#18191b"), "connector": (ANODISED, "#2a2c2e"),
    "legend": (PAINT, "#ecebe4"), "lamp_legend": (GLOW, "#f3eedc"),
    "knob": (PAINT, "#e9e7df"), "bushing": (CHROME, None), "lever": (CHROME, None), "hinge": (CHROME, None),
    "ring": (CHROME, None), "buckle": (CHROME, None), "collar": (PAINT, "#a2241d"),
    "cover": (PAINT, "#151516"), "stripe": (PAINT, "#e0b11e"), "base": (ANODISED, "#18191b"),
    "window": (GLASS, None), "flag": (PAINT, "#8d9093"), "flag_face": (PAINT, "#ecebe4"),
    "flag_stripe": (PAINT, "#141414"),
    "patch": (CLOTH, "#d8d4c8"), "pile": (CLOTH, "#c9c4b6"), "stitch": (CLOTH, "#b8b2a2"),
    "card": (CARD, None), "print": (PAINT, "#1d1e20"), "strap": (CLOTH, "#e0641c"), "anchor": (PAINT, WALL_GREY),
    "cable": (RUBBER, "#e4e1d8"), "lacing": (CLOTH, "#d9d2bc"),
    "boot": (RUBBER, "#161617"), "shaft": (CHROME, None), "grip": (RUBBER, "#1b1b1c"), "trigger": (ANODISED, "#18191b"),
    "button": (PAINT, "#a2241d"), "hat": (ANODISED, "#2a2c2e"), "slot": (ANODISED, "#0e0e0f"),
    "scale": (PAINT, "#ecebe4"),
}


# --- lettering ----------------------------------------------------------------------------------------------------

def set_line(text, rows, grey=False):
    """`text` set in FONT as a boolean raster `rows` tall from its baseline to its cap height (a word's own ink
    neither stretched nor shrunk to its box: a hyphen keeps its place mid-height), cropped across to its ink; with
    `grey` its ink's coverage 0..255 instead (a decal's soft edge)."""
    from PIL import Image, ImageDraw, ImageFont
    face = ImageFont.truetype(str(FONT), SET_PX)
    cap = -face.getbbox("H", anchor="ls")[1]
    left, _, right, _ = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), text, font=face, anchor="ls")
    line = Image.new("L", (right - left + 4, cap + 2), 0)
    ImageDraw.Draw(line).text((2 - left, cap + 1), text, font=face, fill=255, anchor="ls")
    box = line.getbbox()
    line = line.crop((box[0], 1, box[2], cap + 1)) if box else line
    width = max(1, round(line.width * rows / line.height))
    shrunk = np.asarray(line.resize((width, rows), Image.LANCZOS))
    return shrunk if grey else shrunk >= 120


def rectangles(raster):
    """The raster's ink as rectangles (top row, first column, past the last column, rows tall): a run of the same
    columns in consecutive rows is one rectangle."""
    found, open_runs = [], {}
    for row in range(len(raster) + 1):
        here = set()
        if row < len(raster):
            edges = np.flatnonzero(np.diff(np.concatenate([[0], raster[row].astype(np.int8), [0]])))
            here = {(int(first), int(past)) for first, past in zip(edges[0::2], edges[1::2])}
        for run in [run for run in open_runs if run not in here]:
            start = open_runs.pop(run)
            found.append((start, run[0], run[1], row - start))
        for run in here:
            open_runs.setdefault(run, row)
    return found


def lettering(text, cap, at=(0.0, 0.0, 0.0), rows=22, turn=0.0, width=None):
    """`text` ('\\n' between lines) as raised stencil ink: boxes INK deep standing on the plane z = at[2], its lines'
    cap height `cap` (shrunk so the widest line fits `width` when given), centred on `at`, turned `turn` degrees
    about z; None for no text."""
    lines = [line for line in str(text).split("\n") if line.strip()]
    if not lines:
        return None
    rasters = [set_line(line, rows) for line in lines]
    cell = cap / rows
    if width:
        cell = min(cell, width / max(raster.shape[1] for raster in rasters))
    tall = cell * rows * (len(lines) + LINE_GAP * (len(lines) - 1))
    boxes = []
    for number, raster in enumerate(rasters):
        top = tall / 2 - number * cell * rows * (1 + LINE_GAP)
        left = -raster.shape[1] * cell / 2
        for row, first, past, high in rectangles(raster):
            boxes.append(kit.block((past - first) * cell, high * cell, INK,
                                   (left + (first + past) / 2 * cell, top - (row + high / 2) * cell, INK / 2)))
    ink = trimesh.util.concatenate(boxes)
    ink.apply_transform(trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1]))
    ink.apply_translation(at)
    return ink


def bracketed(word, cap, at, rows=22):
    """`word` as stencil ink with Apollo's bracket dashes either side ("— ON —"), centred on `at`."""
    ink = lettering(word, cap, at, rows)
    half = set_line(word, rows).shape[1] * cap / rows / 2
    dashes = [kit.block(cap * 1.3, cap * 0.13, INK, (at[0] + side * (half + cap * 1.15), at[1], at[2] + INK / 2))
              for side in (-1, 1)]
    return trimesh.util.concatenate([ink, *dashes])


# --- shapes -------------------------------------------------------------------------------------------------------

def ear_clipped(outline):
    """The triangles of a simple counter-clockwise polygon `outline` [(x, y)] by ear clipping (indices into it)."""
    points = np.asarray(outline, float)
    left = list(range(len(points)))
    found = []

    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    guard = 0
    while len(left) > 3 and guard < 10000:
        guard += 1
        for spot in range(len(left)):
            before, here, after = left[spot - 1], left[spot], left[(spot + 1) % len(left)]
            a, b, c = points[before], points[here], points[after]
            if cross(a, b, c) <= 1e-14:
                continue
            inside = any(cross(a, b, points[other]) >= 0 and cross(b, c, points[other]) >= 0
                         and cross(c, a, points[other]) >= 0
                         for other in left if other not in (before, here, after))
            if not inside:
                found.append([before, here, after])
                left.pop(spot)
                break
        else:
            raise ValueError("the outline is not a simple counter-clockwise polygon")
    found.append(left)
    return np.asarray(found)


def counter_clockwise(outline):
    """`outline` turned counter-clockwise when it runs clockwise."""
    points = np.asarray(outline, float)
    area = np.sum(points[:, 0] * np.roll(points[:, 1], -1) - np.roll(points[:, 0], -1) * points[:, 1])
    return points if area > 0 else points[::-1]


def inset(outline, by):
    """The counter-clockwise `outline` moved `by` metres in along each edge (mitred corners)."""
    points = np.asarray(outline, float)
    ahead = np.roll(points, -1, axis=0) - points
    normal = np.column_stack([-ahead[:, 1], ahead[:, 0]]) / np.linalg.norm(ahead, axis=1, keepdims=True)
    before = np.roll(normal, 1, axis=0)
    mitre = (normal + before) / (1 + np.sum(normal * before, axis=1, keepdims=True))
    return points + mitre * by


def slab(outline, deep, bevel=0.0, back=0.0):
    """A closed slab of any simple plan `outline` [(x, y)] facing +z from z `back` to `back + deep`, its front edge
    chamfered `bevel` in and back."""
    outline = counter_clockwise(outline)
    count = len(outline)
    rings = [(outline, back), (outline, back + deep - bevel)] + ([(inset(outline, bevel), back + deep)] if bevel else [])
    points = np.vstack([np.column_stack([ring, np.full(count, z)]) for ring, z in rings])
    faces = [face[::-1] for face in ear_clipped(outline)]
    faces += [face + (len(rings) - 1) * count for face in ear_clipped(rings[-1][0])]
    for ring in range(len(rings) - 1):
        for corner in range(count):
            here, there = ring * count + corner, ring * count + (corner + 1) % count
            faces += [[here, there, there + count], [here, there + count, here + count]]
    mesh = trimesh.Trimesh(points, np.asarray(faces), process=True)
    mesh.fix_normals()
    return mesh


def ring_slab(outer, inner, low, high):
    """A closed ring between the plans `outer` and `inner` (as many points each, counter-clockwise, matched point to
    point) from z `low` to `high`: a well's walls, a bezel."""
    outer, inner = counter_clockwise(outer), counter_clockwise(inner)
    count = len(outer)
    points = np.vstack([np.column_stack([plan, np.full(count, z)]) for plan, z in
                        ((outer, low), (outer, high), (inner, high), (inner, low))])
    faces = []
    for band in range(4):
        for corner in range(count):
            here, there = band * count + corner, band * count + (corner + 1) % count
            nxt_here, nxt_there = ((band + 1) % 4) * count + corner, ((band + 1) % 4) * count + (corner + 1) % count
            faces += [[here, there, nxt_there], [here, nxt_there, nxt_here]]
    mesh = trimesh.Trimesh(points, np.asarray(faces), process=True)
    mesh.fix_normals()
    return mesh


def clipped(polygon, low, high):
    """The convex `polygon` [(x, y)] clipped to the box `low`..`high` (Sutherland-Hodgman), or None when nothing is left."""
    found = [tuple(point) for point in polygon]
    for axis, limit, keep in ((0, low[0], 1), (0, high[0], -1), (1, low[1], 1), (1, high[1], -1)):
        if not found:
            return None
        kept = []
        for number, point in enumerate(found):
            previous = found[number - 1]
            point_in, previous_in = (point[axis] - limit) * keep >= 0, (previous[axis] - limit) * keep >= 0
            if point_in != previous_in:
                share = (limit - previous[axis]) / (point[axis] - previous[axis])
                kept.append(tuple(previous[index] + share * (point[index] - previous[index]) for index in range(2)))
            if point_in:
                kept.append(point)
        found = kept
    return found if len(found) >= 3 else None


def stripes(wide, high, pitch, back, deep, lean=45.0):
    """Diagonal stripes `pitch` apart (each half a pitch wide) across a `wide` x `high` field centred at the origin,
    leaning `lean` degrees, raised `deep` from z `back`: a hazard or barber-pole stripe's ink."""
    slope = math.tan(math.radians(lean))
    found = []
    span = wide + high / slope
    for number in range(int(span / pitch) + 2):
        start = -wide / 2 - high / slope + number * pitch
        band = [(start, -high / 2), (start + pitch / 2, -high / 2), (start + pitch / 2 + high / slope, high / 2),
                (start + high / slope, high / 2)]
        kept = clipped(band, (-wide / 2, -high / 2), (wide / 2, high / 2))
        if kept and abs(np.sum(np.asarray(kept)[:, 0] * np.roll(np.asarray(kept)[:, 1], -1)
                               - np.roll(np.asarray(kept)[:, 0], -1) * np.asarray(kept)[:, 1])) > 1e-10:
            found.append(trimesh.convex.convex_hull(np.vstack([np.column_stack([kept, np.full(len(kept), z)])
                                                               for z in (back, back + deep)])))
    return trimesh.util.concatenate(found)


def frames(path):
    """Each point's (side, up) unit vectors carried along `path` without twist (a bent bar's frames)."""
    path = np.asarray(path, float)
    ahead = np.gradient(path, axis=0)
    ahead /= np.linalg.norm(ahead, axis=1, keepdims=True)
    side = np.cross(ahead[0], [0, 0, 1] if abs(ahead[0][2]) < 0.9 else [1, 0, 0])
    found = []
    for forward in ahead:
        side = side - forward * np.dot(side, forward)
        side /= np.linalg.norm(side)
        found.append((side.copy(), np.cross(forward, side)))
    return found


def band(path, wide, thick, flat=(0.0, 0.0, 1.0)):
    """A closed flat band `wide` x `thick` swept along `path`, its flat face kept square to `flat` (a strap lying on a
    wall): webbing."""
    path = np.asarray(path, float)
    ahead = np.gradient(path, axis=0)
    ahead /= np.linalg.norm(ahead, axis=1, keepdims=True)
    corners = []
    for centre, forward in zip(path, ahead):
        across = np.cross(flat, forward)
        across /= np.linalg.norm(across)
        normal = np.cross(forward, across)
        corners.append([centre + side * across * wide / 2 + lift * normal * thick / 2
                        for side, lift in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    points = np.vstack(corners)
    faces = []
    for step in range(len(path) - 1):
        for corner in range(4):
            here, there = step * 4 + corner, step * 4 + (corner + 1) % 4
            faces += [[here, there, there + 4], [here, there + 4, here + 4]]
    tail = (len(path) - 1) * 4
    faces += [[0, 2, 1], [0, 3, 2], [tail, tail + 1, tail + 2], [tail, tail + 2, tail + 3]]
    mesh = trimesh.Trimesh(points, faces, process=True)
    mesh.fix_normals()
    return mesh


def turned_about(mesh, degrees, axis, pivot):
    """`mesh` turned `degrees` about `axis` through `pivot`."""
    mesh = mesh.copy()
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.radians(degrees), axis, pivot))
    return mesh


def dzus(radius, at, axis=(0, 0, 1)):
    """A Dzus quarter-turn fastener's head: a low domed stud head with its slot, seated at `at` along `axis`."""
    return kit.screw(radius, at, axis)


# --- the panel hardware -------------------------------------------------------------------------------------------

def lit_key(size, words="PROGRADE", cap=0.0032, travel=0.0018, glow=None):
    """A square lit push key (the plan's SAS cells, Soyuz's matrix keys, Apollo's MASTER ALARM): a black anodised
    bezel round a dark well, a square cap standing proud of it (moving: `travel` in when pressed) and its word raised
    on the cap in stencil `cap` metres tall, two lines where one would not fit; the legend glows when lit, in
    `glow` (a colour) over the white glow. The parts carry the 2099 game's names for a lit button (game/cockpit
    controls: a click presses its `knob` and `lamp_*` parts in, and lights or darkens its `lamp_*` parts): the cap is
    `knob` (black anodised) and its legend, the key's lit window, `lamp_legend`."""
    wide, deep, tall = size
    rim = min(wide, tall) * 0.1
    bezel_deep = deep * 0.8  # the cap stands a fifth of the depth proud (Apollo's MASTER CAUTION sits in its bezel)
    housing = trimesh.util.concatenate([
        ring_slab(kit.rounded_rect(wide, tall, rim * 0.6), kit.rounded_rect(wide - 2 * rim, tall - 2 * rim, rim * 0.3),
                  0.0, bezel_deep),
        kit.plate(wide - rim, tall - rim, bezel_deep * 0.3)])
    gap = rim * 0.25
    cap_wide, cap_high = wide - 2 * rim - 2 * gap, tall - 2 * rim - 2 * gap
    key = kit.plate(cap_wide, cap_high, deep - bezel_deep * 0.3 - 0.0004, radius=cap_wide * 0.06,
                    bevel=deep * 0.06, back=bezel_deep * 0.3 + 0.0002)
    text = str(words)
    room = cap_wide * 0.86
    if " " in text and len(set_line(text, 22)[0]) * cap / 22 > room:
        middle = len(text) // 2
        split = min((index for index, letter in enumerate(text) if letter == " "), key=lambda index: abs(index - middle))
        text = text[:split] + "\n" + text[split + 1:]
    legend = lettering(text, cap, (0, 0, deep - 0.00022), width=room)
    parts = {"housing": housing, "knob": key, "lamp_legend": legend}
    notes = {"moves": {"knob": {"parts": ["knob", "lamp_legend"], "slide": [0.0, 0.0, -travel]}},
             "words": text.replace("\n", " "),
             "finishes": {"knob": (ANODISED, "#2b2d30"), **({"lamp_legend": (GLOW, glow)} if glow else {})}}
    return parts, notes


def chicken_head(length, back, wide, tall):
    """A white chicken-head pointer along +y from its turning axis (the Jurvetson panel's): one long tapered blade
    from a broad squared tail `back` behind the axis, `wide` across, to a narrow tip `length` ahead of it, its sides
    sloping in to a narrow ridge `tall` high from z = 0, and a low round boss round the axis under it."""
    hub = kit.turned([(0, 0), (wide * 0.42, 0), (wide * 0.42, tall * 0.3), (0, tall * 0.3)])
    outline = np.array([(-wide / 2, -back + wide * 0.08), (-wide / 2 + wide * 0.08, -back),
                        (wide / 2 - wide * 0.08, -back), (wide / 2, -back + wide * 0.08), (wide * 0.07, length),
                        (-wide * 0.07, length)])
    rings = [(outline, 0.0), (outline, tall * 0.35), (outline * [0.3, 0.97], tall)]
    blade = trimesh.convex.convex_hull(np.vstack([np.column_stack([ring, np.full(len(ring), z)]) for ring, z in rings]))
    return trimesh.util.concatenate([hub, blade])


def rotary(size, positions=("OFF", "1", "2", "3"), sweep=90.0, at=0, label=None, cap=0.0035):
    """A pointer rotary switch (Apollo's battery charger, DC indicators, RCS indicators): a round grey cup standing
    off the panel, its floor the skirt the pointer turns over, a white chicken-head pointer (moving: about its axis,
    to each position), a tick and the position's word round an arc outside the cup over `sweep` degrees, and its
    group `label` above; the cup sized so the whole fills the row's width or height, whichever holds it."""
    wide, deep, tall = size
    guess = min(wide, tall) * 0.3
    trial = trimesh.util.concatenate(list(rotary_of(guess, deep, positions, sweep, at, label, cap)[0].values()))
    across, high = trial.extents[0], trial.extents[1]
    cup = guess * min((wide - (across - 2.84 * guess)) / (2.84 * guess), (tall - (high - 2.84 * guess)) / (2.84 * guess))
    return rotary_of(cup, deep, positions, sweep, at, label, cap)


def rotary_of(cup, deep, positions, sweep, at, label, cap):
    """The rotary's (parts, notes) round a cup of radius `cup`: rotary()'s."""
    floor = deep * 0.12
    skirt = kit.turned([(0, 0), (cup * 1.1, 0), (cup * 1.1, deep * 0.42), (cup * 1.02, deep * 0.45),
                        (cup * 0.97, deep * 0.4), (cup * 0.95, floor), (0, floor)])
    knob = chicken_head(cup * 0.9, cup * 0.78, cup * 0.5, deep - floor - 0.0004)
    knob.apply_translation([0, 0, floor - 0.0003])
    angles = [90.0 + sweep / 2 - sweep * number / max(len(positions) - 1, 1) for number in range(len(positions))]
    knob = turned_about(knob, angles[at] - 90.0, [0, 0, 1], [0, 0, 0])
    ticks, words = [], []
    for word, angle in zip(positions, angles):
        direction = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle)), 0.0])
        tick = kit.block(cup * 0.18, cap * 0.16, INK, (0, 0, INK / 2))
        tick = turned_about(tick, angle, [0, 0, 1], [0, 0, 0])
        tick.apply_translation(direction * cup * 1.25)
        ticks.append(tick)
        reach = cup * 1.42 + cap * 0.6 * max(len(word), 1) * abs(math.cos(math.radians(angle))) * 0.5 + cap * 0.5
        words.append(lettering(word, cap, direction * reach))
    if label:
        words.append(lettering(label, cap, (0, cup * 1.42 + cap * 3.2, 0)))
    parts = {"skirt": skirt, "knob": knob, "legend": trimesh.util.concatenate(ticks + [word for word in words if word])}
    turns = [angle - angles[at] for angle in angles]
    notes = {"moves": {"knob": {"parts": ["knob"], "turn": {"axis": [0.0, 0.0, 1.0], "pivot": [0.0, 0.0, 0.0],
                                                             "degrees": turns, "positions": list(positions)}}}}
    return parts, notes


def toggle_well(size, throw="up", words=("ON", "OFF"), wickets=False, cover=None, collar=False, cap=0.0032,
                travel=56.0):
    """An Apollo lever toggle in its well (the Jurvetson panel's MAIN BUS rows): a rounded-rect well standing off the
    panel round a sunk floor, a chrome bushing and hex nut, the bat lever (moving: thrown `throw` up, down or middle
    over `travel` degrees about its pivot in the bushing), with `collar` its red lever-lock collar, its position words
    above and below the well, with `wickets` two guard bails either side, and with `cover` ("stripe" black and yellow,
    "red") a hinged guard cover over it (moving: up about its hinge along the well's top)."""
    wide, deep, tall = size
    well_wide, well_high = wide - (0.0088 if cover else 0.0), tall - (4.4 * cap if words else 0.0)
    well_deep = 0.0095
    rim = 0.0022
    well = trimesh.util.concatenate([
        ring_slab(kit.rounded_rect(well_wide, well_high, 0.003), kit.rounded_rect(well_wide - 2 * rim, well_high - 2 * rim,
                                                                                 0.0015), 0.0, well_deep),
        kit.plate(well_wide - rim, well_high - rim, 0.0015)])
    bushing = trimesh.util.concatenate([
        kit.turned([(0, 0.0012), (0.0058, 0.0012), (0.0058, 0.0042), (0, 0.0042)], sections=6),
        kit.turned([(0, 0.004), (0.0034, 0.004), (0.0034, 0.0085), (0.003, 0.009), (0, 0.009)], sections=20)])
    pivot = np.array([0.0, 0.0, 0.0075])
    tilt = {"up": -travel / 2, "down": travel / 2, "middle": 0.0}[throw]
    # the lever's tip reaches the row's front, or under a cover the cover's roof does (roof_z below)
    lever_long = deep - pivot[2] - 0.0041 if cover else (deep - pivot[2] - 0.0004) / math.cos(math.radians(tilt))
    shank = kit.turned([(0, 0), (0.0018, 0), (0.0016, lever_long * 0.62), (0, lever_long * 0.62)], at=pivot,
                       sections=16)
    paddle_plan = kit.rounded_rect(0.0064, lever_long * 0.46, 0.0019)
    paddle = trimesh.convex.convex_hull(np.vstack([
        np.column_stack([paddle_plan[:, 0], np.full(len(paddle_plan), side * 0.0013),
                         pivot[2] + lever_long * 0.77 + paddle_plan[:, 1]]) for side in (-1, 1)]))
    ribs = [kit.block(0.0058, 0.0007, 0.0006, (0, side * 0.0015, pivot[2] + lever_long * (0.62 + 0.07 * number)))
            for number in range(5) for side in (-1, 1)]
    lever = trimesh.util.concatenate([shank, paddle, *ribs])  # a round shank and Apollo's ribbed flat bat paddle
    bushing = trimesh.util.concatenate([bushing, kit.turned([(0, 0.0004), (0.0066, 0.0004), (0.0066, 0.0016),
                                                             (0, 0.0016)], sections=24)])
    parts = {"well": well, "bushing": bushing}
    if collar:
        parts["collar"] = kit.turned([(0, lever_long * 0.12), (0.0024, lever_long * 0.12), (0.0024, lever_long * 0.3),
                                      (0, lever_long * 0.3)], at=pivot, sections=16)
        parts["collar"] = turned_about(parts["collar"], tilt, [1, 0, 0], pivot)
    parts["lever"] = turned_about(lever, tilt, [1, 0, 0], pivot)
    moving = {"lever": {"parts": ["lever"] + (["collar"] if collar else []),
                        "turn": {"axis": [1.0, 0.0, 0.0], "pivot": pivot.tolist(),
                                 "degrees": [-travel / 2 - tilt, -tilt, travel / 2 - tilt],
                                 "positions": ["up", "middle", "down"]}}}
    if words:
        upper, lower = (list(words) + [None, None])[:2]
        inks = [bracketed(word, cap, (0, sign * (well_high / 2 + cap * 1.1), 0))
                for word, sign in ((upper, 1), (lower, -1)) if word]
        if inks:
            parts["legend"] = trimesh.util.concatenate(inks)
    if wickets:
        bails = []
        for side in (-1, 1):
            x = side * (well_wide / 2 - rim / 2)
            path = [(x, -well_high * 0.3, well_deep - 0.0005), (x, -well_high * 0.3, well_deep + 0.009),
                    (x, well_high * 0.3, well_deep + 0.009), (x, well_high * 0.3, well_deep - 0.0005)]
            bails.append(kit.bent(np.vstack([kit.curve([path[0], path[1], path[1], path[2]], 8)[:-1],
                                             kit.curve([path[2], path[2], path[3], path[3]], 6)]), 0.0014, sides=10))
        parts["wicket"] = trimesh.util.concatenate(bails)
    if cover:
        cover_wide, cover_long = well_wide + 0.003, well_high - 0.001
        hinge_y, hinge_z = well_high / 2 - 0.0012, well_deep + 0.0035
        roof_z = max(pivot[2] + lever_long + 0.0025, hinge_z + 0.004)
        top = kit.plate(cover_wide, cover_long, 0.0016, radius=0.0015, bevel=0.0004, back=roof_z)
        top.apply_translation([0, hinge_y - cover_long / 2, 0])
        cheeks = [kit.block(0.0014, cover_long * 0.92, roof_z - well_deep - 0.0004,
                            (side * (cover_wide / 2 - 0.0007), hinge_y - cover_long * 0.46,
                             (roof_z + well_deep + 0.0004) / 2)) for side in (-1, 1)]
        knuckle = kit.rod(0.0022, (-cover_wide / 2 + 0.002, hinge_y, hinge_z), (cover_wide / 2 - 0.002, hinge_y, hinge_z),
                          sections=16)
        arms = [kit.block(0.002, 0.003, roof_z - hinge_z, (side * (cover_wide / 2 - 0.004), hinge_y,
                                                           (roof_z + hinge_z) / 2)) for side in (-1, 1)]
        parts["cover"] = trimesh.util.concatenate([top, *cheeks, *arms])
        lugs = [kit.block(0.0024, 0.005, hinge_z + 0.002, (side * (cover_wide / 2 + 0.0014), hinge_y, (hinge_z + 0.002) / 2))
                for side in (-1, 1)]
        parts["base"] = trimesh.util.concatenate(lugs)
        parts["hinge"] = kit.rod(0.0009, (-cover_wide / 2 - 0.0028, hinge_y, hinge_z),
                                 (cover_wide / 2 + 0.0028, hinge_y, hinge_z), sections=12)
        parts["cover"] = trimesh.util.concatenate([parts["cover"], knuckle])
        if cover == "stripe":
            ink = stripes(cover_wide - 0.0016, cover_long - 0.0016, 0.0042, roof_z + 0.0016 - 0.00005, 0.0002)
            ink.apply_translation([0, hinge_y - cover_long / 2, 0])
            parts["stripe"] = ink
        moving["cover"] = {"parts": ["cover"] + (["stripe"] if cover == "stripe" else []),
                           "turn": {"axis": [1.0, 0.0, 0.0], "pivot": [0.0, hinge_y, hinge_z], "degrees": [0.0, -105.0],
                                    "positions": ["closed", "open"]}}
    finishes = {"cover": (PAINT, "#a2241d")} if cover == "red" else {}
    return parts, {"moves": moving, "cover": cover, "finishes": finishes}


def talkback(size, show="grey"):
    """A talkback flag window (Apollo's barber poles): a black square bezel, its glass and behind it a flag (moving:
    it slides a window's height) whose upper half is grey and lower half a white barber pole of black stripes; `show`
    the half in the window."""
    wide, deep, tall = size
    opening = tall * 0.32
    open_wide = wide * 0.62
    bezel = trimesh.util.concatenate([
        ring_slab(kit.rounded_rect(wide, tall, wide * 0.06), kit.rounded_rect(open_wide, opening, 0.0004), deep * 0.45, deep),
        kit.plate(wide, tall, deep * 0.2)])
    window = kit.plate(open_wide + 0.0006, opening + 0.0006, deep * 0.08, back=deep * 0.78)
    flag_wide = open_wide + 0.001
    shift = 0.0 if show == "grey" else opening
    flag = kit.block(flag_wide, opening, deep * 0.08, (0, shift, deep * 0.5))
    face = kit.block(flag_wide, opening, deep * 0.08, (0, shift - opening, deep * 0.5))
    ink = stripes(flag_wide, opening, opening * 0.45, deep * 0.54, 0.0002, lean=50.0)
    ink.apply_translation([0, shift - opening, 0])
    parts = {"bezel": bezel, "window": window, "flag": flag, "flag_face": face, "flag_stripe": ink}
    travel = opening if show == "grey" else -opening
    notes = {"moves": {"flag": {"parts": ["flag", "flag_face", "flag_stripe"], "slide": [0.0, travel, 0.0],
                                "shows": show}}}
    return parts, notes


# Apollo's stepped plate (the Jurvetson Block I panel and MDC-1's outline): a notched top, a cut corner, a step in.
STEPPED = [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.18), (0.34, 0.5), (0.06, 0.5), (0.06, 0.44), (-0.06, 0.44),
           (-0.06, 0.5), (-0.38, 0.5), (-0.38, 0.38), (-0.5, 0.38)]


def notched(plan, pitch, wide=0.026, deep=0.007):
    """The plan with trapezoid notches `wide` x `deep` cut up into its lowest edges, each midway between two of the
    fastener spots `pitch` apart along it (the Jurvetson panel's castellated foot)."""
    low = plan[:, 1].min()
    found = []
    for here, there in zip(plan, np.roll(plan, -1, axis=0)):
        found.append(tuple(here))
        if abs(here[1] - low) > 1e-9 or abs(there[1] - low) > 1e-9 or there[0] <= here[0]:
            continue
        count = max(1, round((there[0] - here[0]) / pitch))
        for step in range(count):
            middle = here[0] + (there[0] - here[0]) * (step + 0.5) / count
            if middle - wide / 2 - deep < here[0] or middle + wide / 2 + deep > there[0]:
                continue
            found += [(middle - wide / 2 - deep * 0.5, low), (middle - wide / 2 + deep * 0.3, low + deep),
                      (middle + wide / 2 - deep * 0.3, low + deep), (middle + wide / 2 + deep * 0.5, low)]
    return np.asarray(found)


def panel_plate(size, outline=None, number=None, pitch=0.075, cap=0.014):
    """An odd-shaped panel plate (MDC-1/2/3's plates fitted edge to edge): its plan `outline` [(x, y)] as shares of
    its width and height (STEPPED by default) at `size`, its foot notched between its fasteners, its front edge
    chamfered, Dzus fasteners inset along every edge about `pitch` apart and its panel `number` in stencil in the
    lower left corner."""
    wide, deep, tall = size
    plan = counter_clockwise(np.asarray(outline or STEPPED, float) * [wide, tall])
    plate_deep = min(deep * 0.6, 0.0032)
    parts = {"plate": slab(notched(plan, pitch), plate_deep, bevel=plate_deep * 0.3)}
    heads = []
    inner = inset(plan, 0.008)
    for here, there in zip(inner, np.roll(inner, -1, axis=0)):
        length = float(np.linalg.norm(there - here))
        count = max(1, round(length / pitch))
        for step in range(count):
            point = here + (there - here) * step / count
            if all(np.linalg.norm(point - other) > 0.012 for other in heads):
                heads.append(point)
    parts["fastener"] = trimesh.util.concatenate([dzus(0.0042, (x, y, plate_deep - 0.0003)) for x, y in heads])
    if number is not None:
        low = plan.min(axis=0)
        parts["legend"] = lettering(str(number), cap, (low[0] + 0.03, low[1] + 0.022, plate_deep - 0.00002))
    return parts, {"outline": plan.tolist(), "fasteners": len(heads)}


def main_console(size, bays=3, tilt=20.0, radius=1.3, section=0.3, steps=48):
    """The curved Apollo-style main display console: a crescent shell `size` across and tall, its face a band of a
    circle of `radius` round the seat (concave to +z) leaning `tilt` degrees back, `section` deep from its face's foot
    to its back, its top a flat deck, the whole a closed solid (its depth the section's and the arc's: the row's
    depth is not held); rails round its face and between its `bays` (MDC-1, 2, 3), Dzus fasteners along them and a black
    brow over its top edge. Each bay's frame (its middle, out normal, up and width along the face) is in the notes."""
    wide, _, tall = size
    half = math.asin(min(0.98, wide / 2 / (radius + section)))
    face_tall = tall / math.cos(math.radians(tilt))
    lean = tall * math.tan(math.radians(tilt))
    profile = [(0.0, 0.0), (lean, tall), (section, tall), (section, 0.0)]  # (out from the face's foot, up)

    def at(angle, out, up):
        """The point `out` behind the face's foot circle at `angle` (0: straight ahead of the seat), `up` high."""
        return np.array([(radius + out) * math.sin(angle), up, radius - (radius + out) * math.cos(angle)])

    angles = np.linspace(-half, half, steps + 1)
    points = np.array([at(angle, out, up) for angle in angles for out, up in profile])
    faces = []
    for step in range(steps):
        for corner in range(4):
            here, there = step * 4 + corner, step * 4 + (corner + 1) % 4
            faces += [[here, there + 4, there], [here, here + 4, there + 4]]
    tail = steps * 4
    faces += [[0, 1, 2], [0, 2, 3], [tail, tail + 2, tail + 1], [tail, tail + 3, tail + 2]]
    shell = trimesh.Trimesh(points, faces, process=True)
    shell.fix_normals()
    bar = 0.009

    def on_face(angle, share, lift):
        """A point on the face at `angle`, `share` of the way up, `lift` out of it toward the seat."""
        base = at(angle, lean * share, tall * share)
        normal = np.array([-math.sin(angle) * math.cos(math.radians(tilt)), math.sin(math.radians(tilt)),
                           math.cos(angle) * math.cos(math.radians(tilt))])
        return base + normal * lift, normal

    rails = [kit.bent([on_face(angle, share, bar * 0.6)[0] for angle in np.linspace(-half, half, steps)], bar,
                      sides=8) for share in (0.025, 0.975)]
    cuts = np.linspace(-half, half, bays + 1)
    for angle in cuts:
        rails.append(kit.rod(bar, on_face(angle, 0.0, bar * 0.6)[0], on_face(angle, 1.0, bar * 0.6)[0], sections=8))
    heads = []
    for angle in cuts:
        for share in np.linspace(0.1, 0.9, 5):
            point, normal = on_face(angle, share, bar * 1.5)
            heads.append(dzus(0.0045, point, normal))
    for share in (0.025, 0.975):
        for angle in np.linspace(-half, half, bays * 6 + 1)[1:-1]:
            point, normal = on_face(angle, share, bar * 1.5)
            heads.append(dzus(0.0045, point, normal))
    brow = kit.bent([at(angle, lean + 0.01, tall + 0.008) for angle in np.linspace(-half, half, steps)], 0.014,
                    sides=12)
    frames_of = []
    for left, right in zip(cuts[:-1], cuts[1:]):
        middle = (left + right) / 2
        point, normal = on_face(middle, 0.5, 0.0)
        up = np.array([math.sin(middle) * math.sin(math.radians(tilt)), math.cos(math.radians(tilt)),
                       -math.cos(middle) * math.sin(math.radians(tilt))])
        frames_of.append({"middle": point.round(5).tolist(), "normal": normal.round(5).tolist(),
                          "up": up.round(5).tolist(), "wide": round(radius * (right - left) - 2 * bar, 4),
                          "tall": round(face_tall * 0.95 - 2 * bar, 4)})
    parts = {"shell": shell, "rail": trimesh.util.concatenate(rails), "fastener": trimesh.util.concatenate(heads),
             "brow": brow}
    return parts, {"bays": frames_of, "tilt": tilt, "radius": radius}


# --- the clutter --------------------------------------------------------------------------------------------------

def velcro(size):
    """A velcro patch stuck on a panel or wall (Apollo's and the ISS's white squares): a soft-cornered loop backing,
    its pile standing a little proud inside a stitched border."""
    wide, deep, tall = size
    patch = kit.plate(wide, tall, deep * 0.5, radius=min(wide, tall) * 0.12, bevel=deep * 0.2)
    pile = kit.plate(wide - 0.005, tall - 0.005, deep * 0.5, radius=min(wide, tall) * 0.1, bevel=deep * 0.25,
                     back=deep * 0.5 - 0.0002)
    edge = kit.rounded_rect(wide - 0.0022, tall - 0.0022, min(wide, tall) * 0.11)
    stitch = ring_slab(edge, inset(counter_clockwise(edge), 0.0008), deep * 0.5 - 0.0001, deep * 0.5 + 0.0004)
    return {"patch": patch, "pile": pile, "stitch": stitch}, {}


def checklist(size, cards=4, title="LAUNCH CHECKLIST", lines=11):
    """Checklist cards on two rings, hung by them (Apollo's cue cards clipped on the console's frame): `cards` thin
    cards fanned a little about the rings, the rings through their top, the front card printed with its `title` in
    stencil, ruled lines and a check box on each."""
    wide, deep, tall = size
    card_tall = tall * 0.88
    ring_radius = tall * 0.06
    top = tall - ring_radius * 1.6
    hang = np.array([0.0, top, deep * 0.5])
    stack = []
    for number in range(cards):
        card = kit.block(wide * 0.96, card_tall, 0.0006, (0, top - card_tall / 2 + ring_radius * 0.6,
                                                          deep * 0.5 - 0.0012 * (cards - number)))
        stack.append(turned_about(card, (cards - 1 - number) * 2.2, [1, 0, 0], hang))
    front_z = deep * 0.5 - 0.0012 + 0.0003
    ink = [lettering(title, card_tall * 0.035, (0, top - card_tall * 0.12, front_z), width=wide * 0.8)]
    for number in range(lines):
        y = top - card_tall * (0.22 + 0.068 * number)
        ink.append(kit.block(wide * 0.62, 0.0005, INK, (wide * 0.08, y, front_z + INK / 2)))
        box_size = card_tall * 0.03
        box = ring_slab(kit.rounded_rect(box_size, box_size, 0.0), kit.rounded_rect(box_size - 0.001, box_size - 0.001, 0.0),
                        front_z, front_z + INK)
        box.apply_translation([-wide * 0.38, y + box_size * 0.3, 0])
        ink.append(box)
    rings = []
    for side in (-1, 1):
        loop = [(side * wide * 0.3, top + ring_radius * math.sin(angle), deep * 0.5 + ring_radius * math.cos(angle) - 0.002)
                for angle in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
        rings.append(kit.bent(loop, 0.0011, closed=True, sides=8))
    return {"card": trimesh.util.concatenate(stack), "print": trimesh.util.concatenate(ink),
            "ring": trimesh.util.concatenate(rings)}, {}


def strap(size, wave=0.006):
    """An orange webbing strap run across a wall or a bag (Soyuz's and Dragon's restraints): the webbing `size` long,
    lying in a soft `wave`, a cam buckle at its middle, an anchor plate with a D-ring at each end and box stitching
    where the webbing folds back."""
    wide, deep, tall = size
    webbing = tall * 0.9
    thick = 0.0014
    ends = wide / 2 - 0.022
    xs = np.linspace(-ends, ends, 61)
    path = np.column_stack([xs, np.zeros_like(xs), 0.004 + wave * (0.5 + 0.5 * np.sin(xs / wide * 2 * math.pi * 1.5))])
    strap_part = band(path, webbing, thick)
    folds = [band(np.array([[sign * (ends - 0.03), 0, 0.0055 + wave * 0.5], [sign * ends, 0, 0.0055 + wave * 0.5]]),
                  webbing, thick) for sign in (-1, 1)]
    buckle_z = 0.004 + wave + 0.003
    buckle = trimesh.util.concatenate([
        ring_slab(kit.rounded_rect(0.034, webbing + 0.008, 0.003), kit.rounded_rect(0.026, webbing + 0.001, 0.002),
                  buckle_z - 0.003, buckle_z + 0.003),
        kit.plate(0.012, webbing + 0.004, 0.004, radius=0.001, bevel=0.001, back=buckle_z)])
    anchors, stitches = [], []
    for sign in (-1, 1):
        x = sign * (wide / 2 - 0.012)
        anchors.append(kit.plate(0.022, tall, 0.003, radius=0.004, bevel=0.001))
        anchors[-1].apply_translation([x, 0, 0])
        loop = [(x + 0.007 * math.cos(angle) * sign * 0 + sign * 0.002, webbing / 2 * math.sin(angle) * 0.9,
                 0.004 + 0.003 * math.cos(angle)) for angle in np.linspace(0, 2 * math.pi, 20, endpoint=False)]
        anchors.append(kit.bent(loop, 0.0018, closed=True, sides=8))
        box = kit.rounded_rect(0.018, webbing * 0.7, 0.0)
        mark = ring_slab(box, inset(counter_clockwise(box), 0.0007), 0, 0.0003)
        diagonal = [kit.block(0.0007, math.hypot(0.017, webbing * 0.68), 0.0003, (0, 0, 0.00015))]
        diagonal = [turned_about(diagonal[0], side * math.degrees(math.atan2(0.017, webbing * 0.68)), [0, 0, 1],
                                 [0, 0, 0]) for side in (-1, 1)]
        stitch = trimesh.util.concatenate([mark, *diagonal])
        stitch.apply_translation([sign * (ends - 0.016), 0, 0.0055 + wave * 0.5 + thick / 2])
        stitches.append(stitch)
    return {"strap": trimesh.util.concatenate([strap_part, *folds]), "buckle": buckle,
            "anchor": trimesh.util.concatenate(anchors), "stitch": trimesh.util.concatenate(stitches)}, {}


def loom(size, cables=19, wire=0.0028, lace_every=0.045):
    """A laced cable loom (Apollo's wire bundles under the console, the TMA's connector field): `cables` wires packed
    round a drooping path from the top left to the bottom right of `size`, lacing tied round them every `lace_every`
    metres and a round circular connector on its lower end."""
    wide, deep, tall = size
    control = [(-wide / 2, tall, 0.012), (-wide / 8, tall * 0.95, 0.03), (wide / 6, tall * 0.1, 0.02),
               (wide / 2 - 0.05, 0.04, 0.015)]
    path = kit.curve(control, 64)
    packing, ring = [(0.0, 0.0)], 0
    while len(packing) < cables:  # rings of 6, 12, ... wires round the middle one, a wire apart
        ring += 1
        packing += [(ring * wire * 1.02 * math.cos(angle), ring * wire * 1.02 * math.sin(angle))
                    for angle in np.linspace(0, 2 * math.pi, 6 * ring, endpoint=False) + ring * 0.4]
    bundle = (2 * ring + 1) * wire * 1.02
    found = frames(path)
    wires = []
    for number, (across, up) in enumerate(packing[:cables]):
        offsets = [side * across + top * up for side, top in found]
        wires.append(kit.bent(path + np.asarray(offsets), wire * 0.5, sides=8))
    distances = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
    lacings = []
    for mark in np.arange(lace_every / 2, distances[-1] - 0.03, lace_every):
        index = int(np.searchsorted(distances, mark))
        side, top = found[index]
        loop = [path[index] + (bundle * 0.5 + wire * 0.75) * (side * math.cos(angle) + top * math.sin(angle))
                for angle in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        lacings.append(kit.bent(loop, 0.0006, closed=True, sides=6))
    end, ahead = path[-1], path[-1] - path[-2]
    ahead /= np.linalg.norm(ahead)
    outer = bundle * 0.5 + wire
    connector = kit.turned([(0, 0), (outer * 1.1, 0), (outer * 1.25, 0.012), (outer * 1.9, 0.014),
                            (outer * 1.9, 0.03), (outer * 1.7, 0.032), (outer * 1.7, 0.042), (0, 0.042)],
                           at=end - ahead * 0.004, axis=ahead, sections=18)
    return {"cable": trimesh.util.concatenate(wires), "lacing": trimesh.util.concatenate(lacings),
            "connector": connector}, {}


def hand_stick(size, throw=18.0, lean=12.0):
    """A hand controller (Soyuz's and Dragon's rotation hand controller, a pistol grip): a base plate screwed down
    across the row's wide and deep, a convoluted rubber boot, a chrome shaft from the pivot inside the boot, a grip of
    stacked rounded sections leaning `lean` degrees forward up to the row's top, a trigger at its front, a red thumb
    button and a hat at its top. It moves: pitch about x and roll about z through the pivot, `throw` degrees each way."""
    wide, deep, tall = size
    base_high = 0.012
    base = kit.block(wide, base_high, deep, (0.0, base_high / 2, 0.0))
    screws = [kit.screw(0.0045, (side_x * (wide / 2 - 0.009), base_high, side_z * (deep / 2 - 0.009)), "y")
              for side_x in (-1, 1) for side_z in (-1, 1)]
    boot_high, boot_radius = 0.22 * tall, 0.34 * min(wide, deep)
    folds = 5
    profile = [(0.0, 0.0)] + [((boot_radius if step % 2 == 0 else boot_radius * 0.8) * (1 - 0.55 * step / (2 * folds)),
                                boot_high * step / (2 * folds)) for step in range(2 * folds + 1)] + [(0.0, boot_high)]
    boot = kit.turned(profile, (0.0, base_high, 0.0), "y")
    root = base_high + 0.3 * boot_high  # the gimbal inside the boot the shaft rises from
    pivot = np.array([0.0, root, 0.0])
    grip_low, top = base_high + boot_high + 0.035, tall - 0.012
    shaft = kit.rod(0.0075, (0.0, root, 0.0), (0.0, grip_low + 0.01, 0.0))
    slope = math.tan(math.radians(lean))
    sections = []
    for share in np.linspace(0.0, 1.0, 7):
        height = grip_low + share * (top - grip_low)
        swell = 1.0 + 0.18 * math.sin(math.pi * share)  # the palm swell
        outline = kit.rounded_rect(0.034 * swell, 0.042 * swell, 0.014)
        sections.append(np.column_stack([outline[:, 0], np.full(len(outline), height),
                                         outline[:, 1] + slope * (height - grip_low)]))
    grip = trimesh.convex.convex_hull(np.vstack(sections))
    lean_at = lambda height: slope * (height - grip_low)  # noqa: E731 - the grip's forward lean at a height
    trigger_y = grip_low + 0.55 * (top - grip_low)
    trigger = kit.block(0.010, 0.024, 0.010, (0.0, trigger_y, lean_at(trigger_y) + 0.024))
    button = kit.turned([(0, 0), (0.0055, 0), (0.0055, 0.006), (0, 0.006)], (0.0, top, lean_at(top) + 0.006), "y")
    hat = kit.turned([(0, 0), (0.004, 0), (0.0035, 0.009), (0, 0.012)], (0.0, top, lean_at(top) - 0.008), "y")
    parts = {"plate": base, "fastener": trimesh.util.concatenate(screws), "boot": boot, "shaft": shaft, "grip": grip,
             "trigger": trigger, "button": button, "hat": hat}
    moving = ["shaft", "grip", "trigger", "button", "hat"]
    moves = {"stick": {"parts": moving, "turn": {"axis": [1.0, 0.0, 0.0], "pivot": pivot.tolist(),
                                                 "degrees": [-throw, 0.0, throw], "positions": ["aft", "centre", "forward"]}},
             "stick_roll": {"parts": moving, "turn": {"axis": [0.0, 0.0, 1.0], "pivot": pivot.tolist(),
                                                      "degrees": [-throw, 0.0, throw],
                                                      "positions": ["right", "centre", "left"]}}}
    return parts, {"moves": moves}


def throttle_quadrant(size, travel=60.0, ticks=7):
    """A throttle lever in its quadrant: a housing across the row's wide and deep whose top is an arc along z, a dark
    slot strip on the arc, white ticks on both sides, a lever from the arc's centre inside the housing up to a T knob
    across x at the row's top. It moves: about x through the arc's centre over `travel` degrees, idle (aft) to full."""
    wide, deep, tall = size
    knob_radius = 0.012
    housing_wide = 0.55 * wide
    radius = deep / 2
    centre_y = 0.42 * tall - radius * 0.55
    arc = [math.radians(angle) for angle in np.linspace(-70.0, 70.0, 15)]
    outline = [(0.0, -radius), (0.0, radius)] + [(centre_y + radius * math.cos(angle), radius * math.sin(angle))
                                                 for angle in arc]
    housing = trimesh.convex.convex_hull(np.array([[side * housing_wide / 2, y, z] for side in (-1, 1)
                                                   for y, z in outline]))
    strip = [math.radians(angle) for angle in np.linspace(-travel / 2 - 6, travel / 2 + 6, 11)]
    slot = trimesh.convex.convex_hull(np.array([[side * 0.006, centre_y + (radius + lift) * math.cos(angle),
                                                 (radius + lift) * math.sin(angle)]
                                                for side in (-1, 1) for lift in (-0.002, 0.0015) for angle in strip]))
    marks = []
    for angle in np.linspace(-travel / 2, travel / 2, ticks):
        angle = math.radians(angle)
        for side in (-1, 1):
            marks.append(kit.block(0.0008, 0.002, 0.009, (side * (housing_wide / 2 + 0.0004),
                                                          centre_y + (radius - 0.006) * math.cos(angle),
                                                          (radius - 0.006) * math.sin(angle))))
    pivot = np.array([0.0, centre_y, 0.0])
    lever = kit.rod(0.0055, pivot, (0.0, tall - 2 * knob_radius + 0.002, 0.0))
    knob = trimesh.util.concatenate([
        kit.turned([(0, 0), (knob_radius, 0), (knob_radius, wide), (0, wide)], (-wide / 2, tall - knob_radius, 0.0),
                   "x", sections=20),
        kit.rod(0.008, (0.0, tall - 2 * knob_radius - 0.012, 0.0), (0.0, tall - knob_radius, 0.0))])
    parts = {"housing": housing, "slot": slot, "scale": trimesh.util.concatenate(marks), "lever": lever, "knob": knob}
    moves = {"lever": {"parts": ["lever", "knob"], "turn": {"axis": [1.0, 0.0, 0.0], "pivot": pivot.tolist(),
                                                           "degrees": [-travel / 2, travel / 2],
                                                           "positions": ["idle", "full"]}}}
    return parts, {"moves": moves}


KINDS = {"lit_key": lit_key, "rotary": rotary, "toggle_well": toggle_well, "talkback": talkback,
         "panel_plate": panel_plate, "main_console": main_console, "velcro": velcro, "checklist": checklist,
         "strap": strap, "loom": loom, "hand_stick": hand_stick, "throttle_quadrant": throttle_quadrant}


def finishes_of(product, notes):
    """{part: {surface, colour}} each part of `product` wears (FINISHES, the kind's own `finishes` note over them);
    KeyError for a part with none."""
    chosen = dict(FINISHES, **notes.get("finishes", {}))
    return {part: {"surface": chosen[part][0], **({"colour": chosen[part][1]} if chosen[part][1] else {})}
            for part in product}


# --- the stencil decals -------------------------------------------------------------------------------------------

DECAL_PX = 96  # a decal's cap height in pixels: a 4 mm word drawn sharp at any reading distance in the cabin
DECAL_PAD = 0.25  # share of the cap height left clear round the words
FONT_CREDIT = {"face": "Jost Medium", "authors": "The Jost Project Authors (github.com/indestructible-type/Jost)",
               "licence": "SIL Open Font License 1.1", "file": "data/fonts/jost/Jost-Medium.ttf",
               "source": "github.com/google/fonts ofl/jost/Jost[wght].ttf, instanced at wght 500"}


def decal_picture(words, cap=0.004):
    """(RGBA picture, [wide, tall] metres) of `words` ('\\n' between lines) as a one-ink stencil decal: white ink
    through its transparency, its cap height `cap` metres at DECAL_PX pixels."""
    from PIL import Image
    lines = [set_line(line, DECAL_PX, grey=True) for line in str(words).split("\n")]
    gap, pad = round(DECAL_PX * LINE_GAP), round(DECAL_PX * DECAL_PAD)
    wide = max(line.shape[1] for line in lines) + 2 * pad
    tall = DECAL_PX * len(lines) + gap * (len(lines) - 1) + 2 * pad
    alpha = np.zeros((tall, wide), np.uint8)
    for number, line in enumerate(lines):
        top, left = pad + number * (DECAL_PX + gap), (wide - line.shape[1]) // 2
        alpha[top:top + DECAL_PX, left:left + line.shape[1]] = line
    picture = np.dstack([np.full((tall, wide, 3), 255, np.uint8), alpha])
    metres = cap / DECAL_PX
    return Image.fromarray(picture, "RGBA"), [round(wide * metres, 5), round(tall * metres, 5)]


def decal_listed(entry, words, folder, cap=0.004):
    """One stencil decal written under `folder` (decal.png, surface.json) as a score-lib take-in listing's surface
    entry: family decal, class metal, one ink, its words and size."""
    import json
    folder = pathlib.Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    picture, size = decal_picture(words, cap)
    picture.save(folder / "decal.png")
    flat = str(words).replace("\n", " ")
    record = {"variant": entry, "family": "decal", "recipe": "decal", "size_m": size, "class": "metal",
              "opacity": "opaque", "ink": "one", "words": [flat], "cap_m": cap, "font": FONT_CREDIT,
              "maps": {"decal": "decal.png"}, "source": "score"}
    (folder / "surface.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n")
    drawn = "drawn by score place_build hardware (cockpit.decal_listed)"
    return {"kind": "surface", "id": entry, "title": f"Stencil {flat} (decal)",
            "files": {"decal.png": {"path": str(folder / "decal.png"), "from": drawn},
                      "surface.json": {"path": str(folder / "surface.json"), "from": drawn}},
            "made_with": [{"what": f"{flat} set in {FONT_CREDIT['face']} ({FONT_CREDIT['licence']}, "
                                   f"{FONT_CREDIT['authors']}) as a one-ink white stencil decal {cap * 1000:g} mm "
                                   "in cap height, as the Apollo panels' nomenclature", "source": "score"}],
            "tags": {"family": ["decal"], "class": ["metal"], "ink": ["one"], "words": [flat],
                     "size_m": ["{0:.4f}x{1:.4f}".format(*size)]}}


def decals_listing(rows, folder, commit):
    """The score-lib take-in listing of stencil decals `rows` [(entry, words, cap)] drawn under `folder`."""
    return {"world": "world1", "commit": commit, "taken_from": "score place_build hardware (stencil decals)",
            "entries": [decal_listed(entry, words, pathlib.Path(folder) / entry, cap) for entry, words, cap in rows]}
