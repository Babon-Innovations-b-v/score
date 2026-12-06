"""Runs in GarmentCode's own Python (inside/garment_env.sh, pinned; pygarment, MIT): each garment of an outfit as a
GarmentCode sewing pattern sized to one body's measurements, then its box mesh: the panels triangulated flat and laid
round the body, their seams sewn shut by sharing points. GarmentCode's simulation is never imported (its Warp fork is
non-commercial): `warp` is refused before GarmentCode loads.

    <env>/bin/python tools/characters/garments/inside/pattern.py <job.json>

job.json (written by tools/characters/garments): {"garmentcode": <GarmentCode's folder>, "out": <folder>,
"measured": {the body's own measurements, ../measure.py `measured`}, "mean": "mean_female" or "mean_male" (the
GarmentCode mean body whose measurement file carries the rest over, ../measure.py `sized`), "resolution": <cm
between mesh points>,
"garments": [{"name", "design": <a design file of GarmentCode's assets/design_params>, "set": {"<dotted design
path>": value}, "knee_ease_cm": <optional: a Pants leg taken in at the knee to the knee's girth and this, `slim_legs`>,
"trousers_read" or "top_read": <optional: lengths and widths read off a photo (cm), setting the design's lengths and
widths over `set` (`trousers_read`, `top_read`)>, "open_front": <optional: a shirt left open down its front,
`front_opened`>, "hood_down": <optional: a hood worn down, laid folded back off the head, `hood_laid_down`>, "layer_m": <optional: the garment's layer off the skin (m, the drape's), 0 if left out: the garments
cut innermost first, a photo read's sleeves never narrower than those under them, `sleeves_under`, and a Shirt's body
never narrower than the tops under it, `girth_kept`>}]}.

Writes <out>/measurements.yaml and .json (the 26 measurements the patterns are sized to) and <out>/<name>/ for each
garment: GarmentCode's pattern (<name>_specification.json, design.yaml, the body's
measurements) and <name>.npz, the garment as the drape reads it (centimetres, GarmentCode's frame: y up, facing +z):
    points      the box mesh's points, each seam's point shared by the panels it joins
    copies      every panel's own points laid round the body (a seam's point once in each panel it joins), a garment
                with a worn top laid with it at the level it is cut for (`lowered_to_cut`)
    box         for each copy, the box mesh point it is
    panel       for each copy, its panel's number; panel_names names them
    flat        for each copy, its place on its flat panel (cm): the cloth's rest shape and its texture coordinates
    faces       the panels' triangles, as indices into copies (a triangle a seam folds to a line is dropped)
    label/<l>   the box mesh points GarmentCode labels <l> (its edges' labels: `lower_interface` a garment's top at
                the waist, `right_collar` and `left_collar` a neckline's sides)
"""
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import measure  # noqa: E402  (numpy and scipy only, shared with the score side)

# A hood worn down (`hood_laid_down`): folded back over a line this far over its neck edge, curled round this radius to
# this angle, the line sloped down toward the front from the least of HOOD_SLOPES_DEG that keeps the folded hood out of
# the box the rest of its garment is laid in (a hood laid in it is sewn shut inside the garment's torso or sleeve).
HOOD_FOLD_CM, HOOD_CURL_CM, HOOD_FOLD_DEG = 3.0, 4.0, 170.0
HOOD_SLOPES_DEG = range(10, 65, 5)


def arguments():
    given = sys.argv[1:]
    if len(given) != 1:
        raise SystemExit(__doc__)
    return json.loads(pathlib.Path(given[0]).read_text())


def use_garmentcode(folder):
    """GarmentCode's folder on the import path and its non-commercial simulator's Warp refused."""
    sys.modules["warp"] = None
    sys.path.insert(0, str(folder))


def design_of(garmentcode, garment):
    """The garment's design: its design file's parameters with each `set` path given its value."""
    import yaml
    design = yaml.safe_load((pathlib.Path(garmentcode) / "assets/design_params" / garment["design"]).read_text())
    design = design["design"]
    set_paths(design, garment.get("set", {}))
    return design


def height_share(edge, height):
    """The share (0 to 1) along an edge's curve where it reaches `height` (its y; the edge rises or falls throughout)."""
    curve = edge.as_curve()
    rising = curve.point(1.0).imag > curve.point(0.0).imag
    low, high = 0.0, 1.0
    for _ in range(50):
        middle = (low + high) / 2.0
        if (curve.point(middle).imag < height) == rising:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


def across_at(edge, height):
    """The edge's x where it reaches `height`."""
    return float(edge.as_curve().point(height_share(edge, height)).real)


def across_on(edges, height):
    """The x where the one of `edges` that spans `height` reaches it."""
    spanning = [edge for edge in edges if min(edge.start[1], edge.end[1]) <= height <= max(edge.start[1], edge.end[1])]
    return across_at(spanning[0], height)


def split_at(panel, edge, height, shift):
    """The panel's edge split where it reaches `height`, that point moved `shift` along x, in the panel's outline and
    in every interface of the panel the edge is in, the half at the hem first: a stitch pairs its two interfaces'
    edges in order, and a back panel's leg seams run the other way round its outline from the front's (in outline
    order, the front's hem half was sewn to the back's upper half)."""
    import pygarment as pyg
    share = height_share(edge, height)
    pieces = edge.subdivide_param([share, 1.0 - share])
    pieces[0].end[0] += shift
    panel.edges.substitute(edge, pieces)
    low, high = sorted(pieces, key=lambda piece: min(piece.start[1], piece.end[1]))
    for interface in panel.interfaces.values():
        if any(own is edge for own in interface.edges):
            interface.substitute(edge, pyg.EdgeSequence(low, high), [panel, panel])


def stitches_matched(made):
    """Every stitch of the garment whose two sides no longer split alike matched again (GarmentCode's own
    StitchingRule.match_interfaces): a leg's seams split at the knee after its stitches were matched."""
    stack = [made]
    while stack:
        part = stack.pop()
        for rule in getattr(getattr(part, "stitching_rules", None), "rules", []):
            if not rule.isMatching():
                rule.match_interfaces()
        if hasattr(part, "_get_subcomponents"):
            stack.extend(part._get_subcomponents())


def slim_legs(made, body, design, legs, ease):
    """A Pants leg taken in at the knee (cm): GarmentCode cuts each leg panel straight from the thigh to the hem, so
    a slim leg cut to its thigh and a 37 cm hem stood 56 cm round her 37 cm knee and gathered in folds at the calf
    as she walked (#225 round 6). Each leg panel's outseam and inseam get a point at the knee's height as cut (the
    hem stands (1 - pants.length) of GarmentCode's leg length over the sole), moved in by a quarter of what the leg's
    two panels measure there past the knee's girth and `ease`. A leg left narrower than the calf's girth at the calf's
    height is refused."""
    import pygarment as pyg
    hem_at = (1.0 - design["pants"]["length"]["v"]) * body["_leg_length"]
    panels = {}
    stack = [made]
    while stack:
        part = stack.pop()
        if isinstance(part, pyg.Panel):
            panels[part.name] = part
        elif hasattr(part, "_get_subcomponents"):
            stack.extend(part._get_subcomponents())
    for tag in ("r", "l"):
        pair = [panels[f"pant_{side}_{tag}"] for side in ("f", "b")]
        seams = [(panel, panel.interfaces["outside"].edges[0], panel.interfaces["inside"].edges[0]) for panel in pair]
        hem = [min(vertex[1] for edge in panel.edges for vertex in (edge.start, edge.end)) for panel in pair]
        knee = [low + legs["knee_h"] - hem_at for low in hem]
        wide = sum(abs(across_at(inside, level) - across_at(outside, level))
                   for (_, outside, inside), level in zip(seams, knee))
        take = (wide - legs["knee_circ"] - ease) / 4.0
        if take <= 0.0:
            continue
        for (panel, outside, inside), level in zip(seams, knee):
            inward = np.sign(across_at(inside, level) - across_at(outside, level))
            split_at(panel, outside, level, inward * take)
            split_at(panel, inside, level, -inward * take)
        calf = [low + legs["calf_h"] - hem_at for low in hem]
        round_calf = sum(abs(across_on(panel.interfaces["inside"].edges, level)
                             - across_on(panel.interfaces["outside"].edges, level))
                         for panel, level in zip(pair, calf))
        if round_calf < legs["calf_circ"]:
            raise SystemExit(f"pants leg {tag}: {round_calf:.1f} cm round at the calf, under its "
                             f"{legs['calf_circ']:.1f} cm girth")
        print(f"pants leg {tag}: {wide:.1f} cm round at the knee taken in to {wide - 4.0 * take:.1f} "
              f"(knee {legs['knee_circ']:.1f} + {ease}); {round_calf:.1f} cm round at the calf "
              f"({legs['calf_circ']:.1f})", flush=True)


def within_range(design, path, value):
    """`value` for the dotted design `path`, refused when outside the range GarmentCode's design file gives it."""
    node = design
    for key in path.split("."):
        node = node[key]
    low, high = node["range"][:2]
    if not low <= value <= high:
        raise SystemExit(f"{path} {value:.3f} read off the photo is outside GarmentCode's range {low} to {high}")
    return value


def trousers_read(body, legs, design, read, layer=0.0):
    """GarmentCode's Pants and StraightWB settings that cut trousers as a photo shows them on this body. `read` is
    measured off the photo against the body's height (cm): `top` and `hem` over the sole, `thigh_across`,
    `knee_across` and `hem_across` a leg's width seen from the front, each taken as a round tube's (pi times across).
    The top is GarmentCode's cut top (`cut_top`: the hips' level, the rise's share of hips_line, the band's width),
    the hem stands (1 - length) of the leg length over the sole; a leg's girth along its length is
    hips/2 + (leg_circ - hips/2 + 5) * width - 4 at the thigh and that plus leg_circ * (flare - 1) at the hem
    (pants.py PantPanel and PantsHalf), the width never under GarmentCode's least (the leg's own girth and an inch);
    the knee is taken in to its read girth (`slim_legs`, the ease over the body's knee). By hand, the round 46 jeans
    (length 0.77, width 1.25, flare 0.85) ended at mid-shin and stood 64 cm round at the hip over a 60 cm thigh.
    A hem is cut level and the leg to the lower of the hem seen at the front and `back_hem` (the read's, when it has
    one): a full-length leg's front rests on the shoe's top and its back hangs nearer the floor (the break), and cut to
    the front's a's jeans stood clear of her shoes. The waistband's top is cut to the girth it is worn over at its
    level: GarmentCode's own (hips to waist at the band's top, StraightWB's) laid `layer` further out (m off the
    skin, the garment's `layer_m`: 2 pi times it more), never under GarmentCode's least. Cut 0.97 of the bare skin's
    over her tee, a's band was worn 7% stretched and rode 1.1 to 1.8 cm up her waist's narrowing while sewing and
    walking (#223 garm56). A read with no `top`, `thigh_across` or `hem_across` (hidden in the photo under another
    garment, the man's waistband under his hoodie, c's thighs under her coat, or read outside GarmentCode's range,
    photo.py's `unread`) leaves the rise, width or flare to the design's `set`."""
    band = design["waistband"]["width"]["v"] * body["hips_line"]
    reach = body["leg_circ"] - body["hips"] / 2.0 + 5.0
    width = design["pants"]["width"]["v"]
    if "thigh_across" in read:
        width = max((np.pi * read["thigh_across"] - body["hips"] / 2.0 + 4.0) / reach,
                    design["pants"]["width"]["range"][0])
    thigh = body["hips"] / 2.0 + reach * width - 4.0
    rise = design["pants"]["rise"]["v"]
    if "top" in read:
        rise = (read["top"] - band - body["_leg_length"]) / body["hips_line"]
    share = design["waistband"]["width"]["v"]
    level = min(rise, 1.0 - share) + share  # StraightWB's top: hips to waist at its rise and width
    worn_over = body["hips"] + (body["waist"] - body["hips"]) * level
    hem = min(read["hem"], read.get("back_hem", read["hem"]))
    settings = {"pants.rise": rise,
                "pants.length": 1.0 - hem / body["_leg_length"],
                "pants.width": width,
                "waistband.waist": 1.0 + 2.0 * np.pi * layer * 100.0 / worn_over}
    if "hem_across" in read:
        settings["pants.flare"] = 1.0 + (np.pi * read["hem_across"] - thigh) / body["leg_circ"]
    settings = {path: within_range(design, path, value) for path, value in settings.items()}
    return settings, float(np.pi * read["knee_across"] - legs["knee_circ"])


def top_read(body, design, read, under=0.0):
    """GarmentCode's shirt, sleeve and collar settings that cut a top as a photo shows it on this body. `read` (cm,
    measured off the photo against the body's height): `hem` over the sole, `sleeve_along` the sleeve's reach from the
    shoulder joint along the arm, `sleeve_across` and `cuff_across` the sleeve's width square to the arm at its middle
    and its cuff, `collar` a standing collar's height over the shoulder line. GarmentCode cuts the back's length as
    shirt.length of waist_line down from the neck's base (height - head_l, tee.py), a sleeve's length as its share of
    the arm's length, its top half-girth as the armhole depth (armscye_depth + 2.5) and connecting_width's share more
    (bodice.py eval_dep_params) and its end as end_width of its top, a Turtle collar `depth` cm high. By hand, the
    round 46 puffer (sleeves 37 cm round from the shoulder to the cuff band) hung as a bell at her wrists.
    A sleeve's top is never cut narrower than `under` (cm, `sleeves_under`: the half-girth the sleeves of the tops
    worn under it take), its cuff still the girth read: cut to the photo's 32 cm round, a's open puffer's sleeve tops
    stood 4 cm narrower than her tee's under them, and laid out it crossed the tee's sleeves at both armpits
    (#223 garm48). A read with no sleeves (`sleeve_along` left out: a top worn under another, its sleeves hidden) or
    no `collar` leaves those to the design's `set`; the hem is always read."""
    settings = {"shirt.length": (body["height"] - body["head_l"] - read["hem"]) / body["waist_line"]}
    if "sleeve_along" in read:
        armhole = body["armscye_depth"] + 2.5
        top = max(np.pi * read["sleeve_across"] / 2.0, under)
        settings.update({"sleeve.length": read["sleeve_along"] / body["arm_length"],
                         "sleeve.connecting_width": top / armhole - 1.0,
                         "sleeve.end_width": np.pi * read["cuff_across"] / 2.0 / top})
    if "collar" in read:
        settings["collar.component.depth"] = int(round(read["collar"]))
    return {path: within_range(design, path, value) for path, value in settings.items()}


def sleeve_top(body, design):
    """The half-girth (cm) GarmentCode cuts a top's sleeve to at its top, the armhole's depth and connecting_width's
    share more (bodice.py eval_dep_params), or None for a garment with no sleeves."""
    if design["meta"]["upper"]["v"] is None or design["sleeve"]["sleeveless"]["v"]:
        return None
    return (body["armscye_depth"] + 2.5) * (1.0 + design["sleeve"]["connecting_width"]["v"])


def sleeves_under(worn, layer):
    """The least half-girth (cm) a sleeve's top worn at `layer` (m off the skin, an outfit garment's `layer_m`) is cut
    to: each sleeve top worn under it (`worn`: (layer, half-girth) pairs) laid its layers' gap further out (pi times
    the gap more), the widest of them; 0 over none."""
    return max([half + np.pi * (layer - inner) * 100.0 for inner, half in worn if inner < layer], default=0.0)


def top_girth(body, design):
    """The girth (cm) GarmentCode cuts a Shirt's torso to, shirt.width of the bust (tee.py: each half's front and back
    panels m_width over two), or None for a garment with no Shirt (a fitted top's bodice is drafted to the body)."""
    if design["meta"]["upper"]["v"] != "Shirt":
        return None
    return design["shirt"]["width"]["v"] * body["bust"]


def girth_under(worn, layer):
    """The least girth (cm) a Shirt's torso worn at `layer` (m off the skin) is cut to: each top's girth worn under it
    (`worn`: (layer, girth) pairs) laid its layers' gap further out (two pi times the gap more), the widest of them;
    0 over none."""
    return max([girth + 2.0 * np.pi * (layer - inner) * 100.0 for inner, girth in worn if inner < layer], default=0.0)


def girth_kept(body, design, under):
    """The shirt.width that keeps a Shirt's torso at least `under` round (cm, `girth_under`), {} when it already is or
    the garment has no Shirt; refused past GarmentCode's range. Cut 1.2 of his bust over his 1.15 hoodie, 4.7 cm
    rounder where the 12 mm between their layers asks 7.5, the hoodie man's open flannel was sewn onto the hoodie's
    sides and still crossed it under both armpits 16 cm out (#223 outfit58, three runs: 44, 23 and 4 points); cut 1.23,
    it laid with no crossing to move."""
    girth = top_girth(body, design)
    if girth is None or girth >= under:
        return {}
    width = under / body["bust"]
    low, high = design["shirt"]["width"]["range"][:2]
    if width > high:
        raise SystemExit(f"shirt.width {width:.3f} to go round the tops under it is past GarmentCode's range {low} to "
                         f"{high}")
    return {"shirt.width": width}


def set_paths(design, settings):
    """Each dotted design path in `settings` given its value."""
    for path, value in settings.items():
        node = design
        for key in path.split("."):
            node = node[key]
        node["v"] = value


def front_opened(made):
    """The garment's shirt left open down its front: GarmentCode's Shirt sews its two halves' `front_in` (the front
    torso's centre edge and a collar's front end) together, and has no option to leave them apart (bodice.py Shirt).
    That one stitch is dropped, the back's kept, so a jacket's fronts and a stand collar hang open over what is under
    it. A garment with no Shirt is refused."""
    from assets.garment_programs.bodice import Shirt
    shirt = next((part for part in getattr(made, "subs", []) if isinstance(part, Shirt)), None)
    if shirt is None:
        raise SystemExit(f"{made.name}: open_front asked of a garment with no Shirt")
    front = shirt.right.interfaces["front_in"]
    kept = [rule for rule in shirt.stitching_rules.rules if rule.int1 is not front]
    if len(kept) != len(shirt.stitching_rules.rules) - 1:
        raise SystemExit(f"{made.name}: the Shirt's front stitch not found")
    shirt.stitching_rules.rules = kept


def cut_top(made, body):
    """The level (cm over the floor) a garment's top is cut to be worn at, or None for one with no lower garment or
    with an upper one (a dress, worn from its shoulders):
    its waistband's top (the band's rise, as GarmentCode cuts it, and its width over the hips' level), else its lower
    garment's top at its rise. GarmentCode lays a waistband at the waist whatever the rise (bands.py StraightWB), and
    held where it was laid, woman_stair's mid rise jeans were worn 10 cm over their cut, their crotch seam as far over
    her crotch, dragged down between her legs and hanging there (#225 round 9, owner 2026-11-25: "pants so weird")."""
    from assets.garment_programs.base_classes import BaseBand, BaseBottoms
    if made.upper_name:
        return None
    parts = list(getattr(made, "subs", []))
    band = next((part for part in parts if isinstance(part, BaseBand)), None)
    lower = next((part for part in parts if isinstance(part, BaseBottoms)), None)
    hips = body["_waist_level"] - body["hips_line"]
    if band is not None:
        return float(hips + body["hips_line"] * band.rise + band.width)
    if lower is not None:
        rise = lower.get_rise()
        return float(hips + body["hips_line"] * (1.0 if rise is None else rise))
    return None


def pattern(garmentcode, measurements_file, garment, folder, legs, under, round_under):
    """The garment's sewing pattern on the body, serialised in `folder` (a photo read's sleeves never narrower than
    `under`, `top_read`; a Shirt's torso never less than `round_under` round, `girth_kept`): its specification file,
    the level its top is cut to be worn at (`cut_top`), its sleeves' top half-girth (`sleeve_top`) and its torso's
    girth (`top_girth`)."""
    import yaml
    from assets.bodies.body_params import BodyParameters
    from assets.garment_programs.meta_garment import MetaGarment
    design = design_of(garmentcode, garment)
    body = BodyParameters(str(measurements_file))
    knee_ease = garment.get("knee_ease_cm")
    if "trousers_read" in garment:
        settings, knee_ease = trousers_read(body, legs, design, garment["trousers_read"],
                                             float(garment.get("layer_m", 0.0)))
        set_paths(design, settings)
        print(f"{garment['name']}: {settings}, knee ease {knee_ease:.1f} cm", flush=True)
    if "top_read" in garment:
        settings = top_read(body, design, garment["top_read"], under)
        set_paths(design, settings)
        print(f"{garment['name']}: {settings}", flush=True)
    kept = girth_kept(body, design, round_under)
    if kept:
        set_paths(design, kept)
        print(f"{garment['name']}: {kept}, {round_under:.1f} cm round over the tops under it", flush=True)
    made = MetaGarment(garment["name"], body, design)
    if garment.get("open_front"):
        front_opened(made)
    if knee_ease is not None:
        slim_legs(made, body, design, legs, float(knee_ease))
        stitches_matched(made)
    built = made.assembly()
    if made.is_self_intersecting():
        raise SystemExit(f"{garment['name']}: GarmentCode's pattern has panels crossing themselves")
    written = pathlib.Path(built.serialize(str(folder.parent), tag="", to_subfolder=True, with_3d=False,
                                           with_text=False, view_ids=False, with_printable=False))
    (written / "design.yaml").write_text(yaml.safe_dump({"design": design}))
    return (written / f"{garment['name']}_specification.json", cut_top(made, body), sleeve_top(body, design),
            top_girth(body, design))


def box_record(box):
    """The box mesh as the drape reads it (the module docstring's npz fields)."""
    copies, flat, box_index, panel_of, faces = [], [], [], [], []
    for number, name in enumerate(box.panelNames):
        panel = box.panels[name]
        start = len(copies)
        local = np.asarray(panel.panel_vertices, dtype=float)
        laid = panel.rot_trans_panel(local)
        for index in range(len(local)):
            if index < panel.n_stitches:
                box_index.append(box.verts_loc_glob[(name, index)])
            else:
                box_index.append(index + panel.glob_offset - panel.n_stitches)
        copies.extend(np.asarray(laid, dtype=float))
        flat.extend(local[:, :2])
        panel_of.extend([number] * len(local))
        for face in panel.panel_faces:
            corners = [box_index[start + int(corner)] for corner in face]
            if len(set(corners)) == 3:
                faces.append([start + int(corner) for corner in face])
    return {"points": np.asarray(box.vertices, dtype=float), "copies": np.asarray(copies),
            "box": np.asarray(box_index, dtype=np.int64), "panel": np.asarray(panel_of, dtype=np.int64),
            "panel_names": np.asarray(box.panelNames), "flat": np.asarray(flat),
            "faces": np.asarray(faces, dtype=np.int64),
            **{f"label/{name}": np.asarray(points, dtype=np.int64) for name, points in box.vertex_labels.items()}}


def lowered_to_cut(record, top):
    """The box mesh laid with its worn top (`label/lower_interface`) at the level it is cut for (`top`, cm), every
    point moved down alike; one with no worn top, or no cut level, as laid."""
    if top is None or "label/lower_interface" not in record:
        return record
    drop = float(np.mean(record["points"][record["label/lower_interface"], 1])) - top
    moved = dict(record)
    for key in ("points", "copies"):
        moved[key] = record[key] - np.array([0.0, drop, 0.0])
    return moved


def hood_folded(points, corner, line, normal, side):
    """`points` (cm) of a hood panel laid upright in the plane x = constant, folded back over the line through `corner`
    along `line` (in y and z): each point past it along `normal` curled round HOOD_CURL_CM out of the plane, away from
    the body's middle (`side`, each point's), to HOOD_FOLD_DEG and on straight; the folded sheet keeps every length of
    its panel (a fold, not a stretch). Points short of the line are left."""
    across = (points[:, [2, 1]] - corner) @ normal
    past = np.maximum(across, 0.0)
    turned = np.minimum(past / HOOD_CURL_CM, np.radians(HOOD_FOLD_DEG))
    beyond = past - turned * HOOD_CURL_CM
    folded_at = np.radians(HOOD_FOLD_DEG)
    along = np.where(across > 0.0, HOOD_CURL_CM * np.sin(turned) + beyond * np.cos(folded_at), across)
    outward = HOOD_CURL_CM * (1.0 - np.cos(turned)) + beyond * np.sin(folded_at)
    zy = corner + np.outer((points[:, [2, 1]] - corner) @ line, line) + np.outer(along, normal)
    return np.c_[points[:, 0] + outward * side, zy[:, 1], zy[:, 0]]


def hood_laid_down(record):
    """The box mesh with its hood (GarmentCode's Hood2Panels, panels named *_hood, laid upright round the head) laid
    down, folded back off the head behind the neck for the drape to let fall on the back: GarmentCode lays every hood
    up, and sewn there a hood worn down in the photo was worn over the head and face (#223, the hoodie man). Its neck
    edge (the points it shares with the rest of the garment) stays where GarmentCode sews it; the rest is folded back
    over a line HOOD_FOLD_CM over that edge (`hood_folded`), sloped down toward the front at the least of
    HOOD_SLOPES_DEG that leaves no folded point in the box the rest of the garment is laid in. A garment with no hood,
    or no slope that keeps its hood out of that box, is refused."""
    names = [str(name) for name in record["panel_names"]]
    hood = np.isin(record["panel"], [number for number, name in enumerate(names) if name.endswith("_hood")])
    if not hood.any():
        raise SystemExit("hood_down asked of a garment with no hood")
    shared = np.zeros(len(record["points"]), dtype=bool)
    shared[record["box"][~hood]] = True
    moving = np.zeros(len(record["points"]), dtype=bool)
    moving[record["box"][hood]] = True
    moving &= ~shared
    edge = record["copies"][hood & shared[record["box"]]][:, [2, 1]]
    rest = record["copies"][~hood]
    low, high = rest.min(axis=0), rest.max(axis=0)
    for slope in np.radians(list(HOOD_SLOPES_DEG)):
        line = np.array([np.cos(slope), -np.sin(slope)])  # (z, y): down toward the front
        normal = np.array([np.sin(slope), np.cos(slope)])  # up off the line, over the edge
        corner = edge[0] + normal * (float(((edge - edge[0]) @ normal).max()) + HOOD_FOLD_CM)
        points = record["points"].copy()
        points[moving] = hood_folded(points[moving], corner, line, normal, np.sign(points[moving, 0]))
        folded = moving & ((record["points"][:, [2, 1]] - corner) @ normal > 0.0)
        if not ((points[folded] > low) & (points[folded] < high)).all(axis=1).any():
            copies = record["copies"].copy()
            copies[hood] = hood_folded(copies[hood], corner, line, normal, np.sign(copies[hood, 0]))
            return dict(record, points=points, copies=copies)
    raise SystemExit("hood_down: no fold keeps the hood out of the box its garment is laid in")


def made(job):
    """Every garment's pattern and box mesh in the job's folder."""
    import yaml
    from pygarment.meshgen import boxmeshgen
    # GarmentCode's warning for an edge meshed with two points names `self.name`, which an Edge never has.
    boxmeshgen.Edge.name = "edge"
    out = pathlib.Path(job["out"])
    mean = yaml.safe_load((pathlib.Path(job["garmentcode"]) / "assets/bodies" / f"{job['mean']}.yaml").read_text())
    measurements = out / "measurements.yaml"
    sized = measure.sized(mean["body"], job["measured"])
    measurements.write_text(yaml.safe_dump({"body": sized}))
    (out / "measurements.json").write_text(json.dumps(sized, indent=1))
    worn, rounds = [], []
    for garment in sorted(job["garments"], key=lambda garment: float(garment.get("layer_m", 0.0))):
        folder = out / garment["name"]
        folder.mkdir(parents=True, exist_ok=True)
        layer = float(garment.get("layer_m", 0.0))
        spec, top, sleeve, girth = pattern(job["garmentcode"], measurements, garment, folder, job["measured"],
                                           sleeves_under(worn, layer), girth_under(rounds, layer))
        if sleeve is not None:
            worn.append((layer, sleeve))
        if girth is not None:
            rounds.append((layer, girth))
        box = boxmeshgen.BoxMesh(str(spec), float(job["resolution"]))
        # The box mesh's own look for panels crossing themselves only warns (a coat's SimpleLapel, 2026-11-24).
        if box.is_self_intersecting():
            raise SystemExit(f"{garment['name']}: GarmentCode's box mesh has panels crossing themselves")
        box.load()
        record = lowered_to_cut(box_record(box), top)
        if garment.get("hood_down"):
            record = hood_laid_down(record)
        np.savez(folder / f"{garment['name']}.npz", **record)
        print(f"{garment['name']}: {len(record['points'])} points, {len(record['faces'])} triangles, "
              f"{len(record['panel_names'])} panels", flush=True)


if __name__ == "__main__":
    given = arguments()
    use_garmentcode(given["garmentcode"])
    made(given)
