"""A GarmentCode pattern's sewn sheet worn as the garment, shaped and painted by its own TRELLIS.2 model (#223 pattern
step, 2026-12-02). Three rounds of turning a TRELLIS.2 garment model (a two-walled solid) into one sheet of cloth all
ended crossed (gf/sheet/sheet2: the man's fitted rest at 3,360 crossings, his jacket's own 1,653), while GarmentCode's
patterns sewn alone on the body came out clean (step2d j1) but plain and fitted wrong. So the sheet's topology is the
sewn pattern's, clean by construction, and its shape and look are the model's:

1. `sewn_sheet`: a garment sewn alone (`../garments/inside/drape.py` on the raised-arm body, turned down to the bind
   with the arms) as a sheet, moved apart where the sewing left it crossing itself (`untangled`): its points, its
   faces on them wound out panel by panel (`wound_out`), its hood (`over`:
   the hood's panels, lying out over the garment worn over it) and its panels' flat places laid in one atlas (`atlas`).
2. `fit_arrays`: the fitting's arrays (`../garments/inside/fitting/__main__.py`): the sewn sheets as the rest, each
   garment's TRELLIS.2 model as `worn fit --inputs-only` carried it as its wall, the body, and its start dressed as
   a person dresses (`dressed`: each garment laid outside the ones under it, then a hood out over the garment over
   it); the fit runs where the card is.
3. `baked`: the look: each atlas texel's place on the fitted sheet, the model's outermost surface met coming in along
   the sheet's normal from BAKE_REACH_M out (a cage, as the head's hair bake), its paint read there, its normal turned
   into the sheet's own tangent frame and its height (how far it stands out of the sheet) written as maps; a texel the
   cage meets nothing within twice its reach takes its nearest baked texel's.
4. `sims`: each fitted sheet as the walk's sim (`worn.held`'s weights and tether, the hoodie held by the jacket's
   weights under it, `worn.under_hold`), for `worn job`.

    python -m tools.characters.generated.patterned arrays <fit_inputs.npz> <out.npz> <name>=<drape.npz>=<record.npz> ...
    python -m tools.characters.generated.patterned bake <fit folder> <fitted.npz> <out folder> [--size N]
        <name>=<drape.npz>=<record.npz> ...
    python -m tools.characters.generated.patterned sims <body.npz> <arrays.npz> <fitted.npz> <out folder>
        <name>=<cloth.json row> ...
The names innermost first. `bake` reads <fit folder>/<name>_render.glb and <name>_carried.npz (`worn fit`'s) and
writes <out>/<name>_paint.png, _normal.png, _height.npz, _uv.npz, _model.glb (the carried model) and bake.json;
`sims` writes <name>_sim.npz and fit.json, the folder `worn job` reads.
"""
import json
import pathlib
import sys

import numpy as np
from scipy.spatial import cKDTree

from tools.characters.generated import worn

GARMENTCODE_UNIT_M = 0.01  # GarmentCode lays its panels' flat places in centimetres
ATLAS_MARGIN_M = 0.02  # room between two panels in the atlas (a bake's bleed never reaches the next panel)
BAKE_REACH_M = 0.03  # the cage stands this far out along the sheet's normal (the fit's WALL_REACH_M is 5 cm; the
# sheet lies within millimetres of the wall where the fit holds it, 2 to 4 cm off it where the layers do not let it)
HOOD = "hood"  # a panel named with this lies out over the garment worn over it
UNTANGLE_STEP_M = 0.001  # how far each side of a crossing moves a round (under a cloth's own 2 mm room)
UNTANGLE_ROUNDS = 60
UNTANGLE_RINGS = 3  # how far round a crossing its two sides are read and moved
UNDER_FOOT_M = 0.03  # cloth whose footing on the skin lies this near a point's is the cloth under it (laying's)
LIFT_ROUNDS = 3  # a lift grown over this many rings of neighbours (a sheet laid out point by point tears)
LAY_STEP_M = 0.002  # how far a point still crossing the cloth under it moves out a round
LAY_ROUNDS = 40


def sewn_sheet(drape, record, name):
    """A garment sewn alone (`drape`: drape.py's out arrays; `record`: its pattern's box mesh record) as a sheet:
    {"points" (its last frame), "faces" (on the points), "over" (its hood's points), "copies" (each face's corners
    as the record's copies, which carry the flat places), "box" (each copy's point), "flat" (m), "panel" (each copy's
    panel number)}."""
    points = np.asarray(drape[name][-1], float)
    box = np.asarray(record["box"])
    copies = np.asarray(record["faces"])
    faces = box[copies]
    if not np.array_equal(np.sort(faces, axis=1), np.sort(np.asarray(drape[f"{name}/faces"]), axis=1)):
        raise ValueError(f"{name}: the drape's faces are not its record's")
    panel = np.asarray(record["panel"])
    names = [str(each) for each in record["panel_names"]]
    hooded = np.array([HOOD in names[number] for number in panel], bool)
    over = np.zeros(len(points), bool)
    over[box[hooded]] = True
    return {"points": points, "faces": faces, "over": over, "copies": copies, "box": box,
            "flat": np.asarray(record["flat"], float) * GARMENTCODE_UNIT_M, "panel": panel}


def wound_out(points, faces, face_panel, skin, skin_faces):
    """The faces wound so each panel's area mostly looks the skin's way (`worn.facing`): the fitting reads a sheet's
    outward side off its winding (its data term and its layers)."""
    from tools.characters.generated import cloth_mesh
    _, normals = worn.skin_lookup(skin, skin_faces)
    look = worn.facing(points, faces, skin, normals) * cloth_mesh.areas(points, faces)
    faces = faces.copy()
    for panel in np.unique(face_panel):
        mine = face_panel == panel
        if look[mine].sum() < 0:
            faces[mine] = faces[mine][:, ::-1]
    return faces


def self_crossings(points, faces):
    """A sheet's edges through its own faces (sharing no corner with them): (edges as point pairs, faces), a row each."""
    from tools.characters.garments.inside import laying
    edges = laying.edges_of(faces)
    segment, triangle = laying.through(points, edges, points, faces, edge_wise=True)
    apart = ~(edges[segment][:, :, None] == faces[triangle][:, None, :]).any(axis=(1, 2))
    return edges[segment[apart]], faces[triangle[apart]]


def untangled(points, faces, skin, skin_faces, step=UNTANGLE_STEP_M, rounds=UNTANGLE_ROUNDS, ring=UNTANGLE_RINGS):
    """A sewn sheet that crosses itself (a hood's halves folded through each other, a collar's fall through its stand:
    the sewn hoodie 55 to 96 crossings, the jacket 13 to 24) moved apart where it crosses, the fitting being unable to
    undo a crossing: at each crossing, the side lying further off the skin over its `ring` rings (the edge's or the
    face's) is moved `step` out along its way off the skin and the other `step` in (never under the skin), the move
    smoothed over the sheet, round after round until none is left or `rounds` are spent. (points, crossings each round)."""
    points = np.array(points, float)
    footing, outward, _ = worn.skin_footing(skin, skin_faces, points)
    neighbours = worn.adjacency(faces, len(points))
    left = []
    for _ in range(rounds):
        edges, crossed = self_crossings(points, faces)
        left.append(len(edges))
        if not len(edges):
            break
        height = np.einsum("ij,ij->i", points - footing, outward)
        move = np.zeros(len(points))
        for pair, triangle in zip(edges, crossed):
            sides = []
            for seeds in (pair, triangle):
                reach = np.zeros(len(points))
                reach[seeds] = 1.0
                for _ in range(ring):
                    reach = np.maximum(reach, neighbours @ reach)
                sides.append(reach > 0)
            own = [side & ~sides[1 - number] for number, side in enumerate(sides)]
            if not own[0].any() or not own[1].any():
                continue
            up = 0 if height[own[0]].mean() >= height[own[1]].mean() else 1
            move[own[up]] += step
            move[own[1 - up]] -= step
        move = neighbours @ (neighbours @ move)
        move = np.maximum(move, -height)  # never in under the skin's surface
        points += outward * move[:, None]
    return points, left


def atlas(flat, panel, margin=ATLAS_MARGIN_M):
    """Each copy's place in one square atlas (u, v in 0..1): the panels' flat places at one scale, kept upright, laid
    in rows tallest first (shelf packing), `margin` apart. (uv per copy, metres the atlas spans)."""
    numbers = np.unique(panel)
    low = {number: flat[panel == number].min(axis=0) for number in numbers}
    size = {number: flat[panel == number].max(axis=0) - low[number] for number in numbers}
    order = sorted(numbers, key=lambda number: -size[number][1])
    total = sum(float(np.prod(size[number] + margin)) for number in numbers)
    width = max(np.sqrt(total) * 1.15, max(float(size[number][0]) + 2 * margin for number in numbers))
    corner, x, y, row = {}, margin, margin, 0.0
    for number in order:
        if x + size[number][0] + margin > width:
            x, y, row = margin, y + row + margin, 0.0
        corner[number] = np.array([x, y])
        x += size[number][0] + margin
        row = max(row, float(size[number][1]))
    span = max(width, y + row + margin)
    uv = np.zeros_like(flat)
    for number in numbers:
        mine = panel == number
        uv[mine] = (flat[mine] - low[number] + corner[number]) / span
    return uv, span


def laid_outside(points, faces, moving, under, skin, skin_faces, clear, step=LAY_STEP_M, rounds=LAY_ROUNDS):
    """A sheet's `moving` points laid outside the cloth `under` it (its points and faces): each moved out along its
    way off the skin (`worn.skin_footing`) to `clear` further off the skin than that cloth's furthest point whose
    footing lies within UNDER_FOOT_M of its own, the lift grown over its neighbours so the sheet moves in pieces, then
    each moving point of a pair still crossing that cloth moved `step` further out a round, at most `rounds`. Each
    sheet sewn alone on the skin is clean, but worn together they cross everywhere (the jacket through the hoodie at
    5,052 edges as sewn); laid apart from the skin instead (`worn.born_apart`, every height squeezed), their own
    crossings rose from 24 and 55 to 113 and 211 at the armpits and folds (2026-12-02). (points, crossings left)."""
    from tools.characters.garments.inside import laying
    points = np.array(points, float)
    footing, outward, height = worn.skin_footing(skin, skin_faces, points)
    used = np.unique(under[1])  # only the cloth's faces are under it (a hood left out is not)
    under_footing, _, under_height = worn.skin_footing(skin, skin_faces, np.asarray(under[0], float)[used])
    least = height.copy()
    feet = cKDTree(under_footing)
    for index, near in enumerate(feet.query_ball_point(footing, UNDER_FOOT_M)):
        if near and moving[index]:
            least[index] = max(least[index], float(under_height[near].max()) + clear)
    lift = np.where(moving, least - height, 0.0)
    neighbours = worn.adjacency(faces, len(points))
    for _ in range(LIFT_ROUNDS):
        lift = np.where(moving, np.maximum(lift, neighbours @ lift), 0.0)
    points = footing + outward * (height + lift)[:, None]
    for _ in range(rounds):
        _, mine, _ = laying.crossings(points, faces, *under)
        crossing = np.unique(np.concatenate([own.ravel() for own in mine]))
        crossing = crossing[moving[crossing]]
        if not len(crossing):
            return points, 0
        points[crossing] += outward[crossing] * step
    _, mine, _ = laying.crossings(points, faces, *under)
    return points, int(sum(len(own) for own in mine))


def dressed(sheets, skin, skin_faces, gap):
    """Where each sheet's fit starts, dressed as a person dresses (`sheets` innermost first, each {"points",
    "faces", "over", "thickness_m"}): each garment laid outside the ones under it (`laid_outside`; their hoods left
    out), then each hood laid outside the garment over it. (starts, crossings left per lay)."""
    starts, left = [np.array(sheet["points"], float) for sheet in sheets], {}
    for outer in range(1, len(sheets)):
        for inner in range(outer):
            faces = sheets[inner]["faces"]
            kept = faces[~sheets[inner]["over"][faces].any(axis=1)]
            clear = gap + 0.5 * (sheets[inner]["thickness_m"] + sheets[outer]["thickness_m"])
            starts[outer], left[f"{outer} over {inner}"] = laid_outside(
                starts[outer], sheets[outer]["faces"], np.ones(len(starts[outer]), bool), (starts[inner], kept), skin,
                skin_faces, clear)
    for inner in range(len(sheets) - 1):
        if sheets[inner]["over"].any():
            outer = inner + 1
            clear = gap + 0.5 * (sheets[inner]["thickness_m"] + sheets[outer]["thickness_m"])
            starts[inner], left[f"hood {inner} over {outer}"] = laid_outside(
                starts[inner], sheets[inner]["faces"], sheets[inner]["over"],
                (starts[outer], sheets[outer]["faces"]), skin, skin_faces, clear)
    return starts, left


def fit_arrays(fit_inputs, sheets, names):
    """The fitting's arrays: the body and each garment's wall and thickness as `worn fit --inputs-only` wrote them
    (`fit_inputs`), each sewn sheet (`sewn_sheet`, `untangled`, wound out; its crossings each round as
    `<name>_untangled`) as its rest, its hood `over`, its whole wall trusted
    (the mannequin's model is the garment alone, its every side made)."""
    skin, skin_faces = fit_inputs["body_points"], fit_inputs["body_faces"]
    arrays = {"body_points": skin, "body_faces": skin_faces}
    for name in names:
        sheet = sheets[name]
        face_panel = sheet["panel"][sheet["copies"][:, 0]]
        points, left = untangled(sheet["points"], sheet["faces"], skin, skin_faces)
        arrays.update({f"{name}_points": points, f"{name}_untangled": np.array(left),
                       f"{name}_faces": wound_out(points, sheet["faces"], face_panel, skin, skin_faces),
                       f"{name}_over": sheet["over"], f"{name}_data": np.ones(len(sheet["points"]), bool),
                       f"{name}_thickness_m": fit_inputs[f"{name}_thickness_m"],
                       f"{name}_wall_points": fit_inputs[f"{name}_wall_points"],
                       f"{name}_wall_faces": fit_inputs[f"{name}_wall_faces"]})
    laid = [{"points": arrays[f"{name}_points"], "faces": arrays[f"{name}_faces"], "over": arrays[f"{name}_over"],
             "thickness_m": float(arrays[f"{name}_thickness_m"])} for name in names]
    starts, left = dressed(laid, skin, skin_faces, worn.RUN_GAP_M)
    for name, start in zip(names, starts):
        arrays[f"{name}_start"] = start
    arrays["dressed"] = json.dumps(left)
    return arrays


def tangent_frames(places_uv, corners, normals):
    """Each face's tangent and bitangent (unit, along u and v of the atlas, made square to its normal)."""
    edge_one, edge_two = corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    uv_one, uv_two = places_uv[:, 1] - places_uv[:, 0], places_uv[:, 2] - places_uv[:, 0]
    determinant = uv_one[:, 0] * uv_two[:, 1] - uv_two[:, 0] * uv_one[:, 1]
    determinant = np.where(np.abs(determinant) < 1e-20, 1e-20, determinant)
    tangent = (edge_one * uv_two[:, 1:2] - edge_two * uv_one[:, 1:2]) / determinant[:, None]
    tangent -= normals * np.einsum("ij,ij->i", tangent, normals)[:, None]
    tangent /= np.maximum(np.linalg.norm(tangent, axis=1, keepdims=True), 1e-20)
    bitangent = np.cross(normals, tangent) * np.sign(determinant)[:, None]
    return tangent, bitangent


def model_hits(model, places, normals, reach=BAKE_REACH_M):
    """Where the model's outermost surface is met coming in along each normal from `reach` out: (hit or -1 per
    place, the hit points, the hit faces, how far the surface stands out of the place along its normal)."""
    origins = places + normals * reach
    located, ray, face = model.ray.intersects_location(origins, -normals, multiple_hits=True)
    found = np.full(len(places), -1)
    travel = np.einsum("ij,ij->i", located - origins[ray], -normals[ray])
    keep = (travel >= 0) & (travel <= 2 * reach)
    located, ray, face, travel = located[keep], ray[keep], face[keep], travel[keep]
    order = np.lexsort((travel, ray))
    first = order[np.r_[True, ray[order][1:] != ray[order][:-1]]] if len(order) else order
    found[ray[first]] = np.arange(len(first))
    return found, located[first], face[first], reach - travel[first]


def model_read(model, points, faces):
    """The model's paint (sRGB 0..1) and its face normals at points lying on its `faces`."""
    import trimesh
    from tools.characters.generated import projected
    texture = model.visual.material.baseColorTexture
    picture = np.asarray(texture.convert("RGB"), float) / 255.0
    shares = trimesh.triangles.points_to_barycentric(model.triangles[faces], points)
    uv = np.einsum("pk,pkd->pd", shares, np.asarray(model.visual.uv)[model.faces[faces]])
    height, width = picture.shape[:2]
    pixels = np.stack([uv[:, 0] % 1.0 * width - 0.5, (1.0 - uv[:, 1] % 1.0) * height - 0.5], axis=1)
    return projected.read_at(picture, pixels), np.asarray(model.face_normals)[faces]


def baked(sheet, points, model, skin, skin_faces, size):
    """The model's look on the sheet's atlas (`atlas`): paint (sRGB 0..1), normal (tangent space, 0..1 as a normal
    map stores it) and height (m, the model standing out of the sheet) per texel, size x size each, and the record."""
    import trimesh
    from scipy.ndimage import distance_transform_edt
    from tools.characters.generated import projected
    uv, span = atlas(sheet["flat"], sheet["panel"])
    surface = trimesh.Trimesh(points[sheet["box"]], sheet["copies"], process=False)
    surface.visual = trimesh.visual.TextureVisuals(uv=uv)
    rows, columns, places, normals, face = projected.texel_places(surface, size)
    _, skin_normals = worn.skin_lookup(skin, skin_faces)
    footing = cKDTree(skin).query(places)[1]
    normals = normals * np.where(np.einsum("ij,ij->i", normals, skin_normals[footing]) < 0, -1.0, 1.0)[:, None]
    found, located, hit_faces, height_m = model_hits(model, places, normals)
    seen = found >= 0
    paint, model_normals = model_read(model, located, hit_faces)
    model_normals *= np.where(np.einsum("ij,ij->i", model_normals, normals[seen]) < 0, -1.0, 1.0)[:, None]
    tangent, bitangent = tangent_frames(uv[sheet["copies"][face[seen]]],
                                        surface.vertices[sheet["copies"][face[seen]]], normals[seen])
    local = np.stack([np.einsum("ij,ij->i", model_normals, tangent), np.einsum("ij,ij->i", model_normals, bitangent),
                      np.einsum("ij,ij->i", model_normals, normals[seen])], axis=1)
    maps = {"paint": np.zeros((size, size, 3)), "normal": np.tile([0.5, 0.5, 1.0], (size, size, 1)),
            "height": np.zeros((size, size))}
    covered = np.zeros((size, size), bool)
    covered[rows[seen], columns[seen]] = True
    maps["paint"][rows[seen], columns[seen]] = paint
    maps["normal"][rows[seen], columns[seen]] = 0.5 * local + 0.5
    maps["height"][rows[seen], columns[seen]] = height_m
    nearest = tuple(distance_transform_edt(~covered, return_distances=False, return_indices=True))
    maps = {key: value[nearest] for key, value in maps.items()}
    record = {"texels": int(len(rows)), "seen": round(float(seen.mean()), 3), "atlas_m": round(float(span), 3),
              "height_mm p5/p50/p95": [round(1000 * float(value), 1) for value in np.percentile(height_m, [5, 50, 95])]
              if seen.any() else None}
    return maps, uv, record


def carried_model(fit, name):
    """The garment's TRELLIS.2 model (with its paint and atlas) as `worn fit` carried it onto its sheet: its wall."""
    import trimesh
    model = trimesh.load(pathlib.Path(fit) / f"{name}_render.glb", force="mesh")
    carried = np.load(pathlib.Path(fit) / f"{name}_carried.npz")
    rest = worn.drawing_of(np.asarray(model.vertices, float), np.asarray(model.faces), carried["points"],
                           carried["fitted"], carried["faces"], np.ones((len(carried["points"]), 1)))[0]
    model.vertices = rest
    return model


def sims(body, arrays, fitted, names, rows):
    """Each fitted sheet as the walk's sim arrays (`garments/inside/worn.py`): points, faces, the hold (`worn.held`; an
    inner garment held by the one over it where it lies under it, `worn.under_hold`), `over` and its standoff."""
    skin, skin_faces = np.asarray(body["bind"], float), np.asarray(body["faces"])
    body_names = [str(each) for each in body["names"]]
    made = []
    for name in names:
        points, faces = np.asarray(fitted[f"{name}_points"], float), np.asarray(arrays[f"{name}_faces"])
        weights, tether = worn.held(points, faces, skin, skin_faces, body["weights"], body["joints"], body_names, name)
        made.append({"name": name, "points": points, "faces": faces, "weights": weights, "tether": tether,
                     "over": np.asarray(arrays[f"{name}_over"], bool),
                     "standoff": worn.standoff_of(rows[name], len(points))})
    for inner, outer in zip(made[-2::-1], made[:0:-1]):
        inner["weights"], _ = worn.under_hold(inner["points"], inner["faces"], inner["weights"], inner["over"],
                                              outer["points"], outer["faces"], outer["weights"], skin, skin_faces)
    return made


def main(given):
    """The command line (module docstring)."""
    command, rest = given[0], given[1:]
    size = 2048
    if "--size" in rest:
        at = rest.index("--size")
        size = int(rest[at + 1])
        del rest[at:at + 2]
    pairs = [item.split("=") for item in rest if "=" in item]
    plain = [item for item in rest if "=" not in item]
    if command == "arrays":
        fit_inputs = dict(np.load(plain[0]))
        sheets = {name: sewn_sheet(np.load(drape), np.load(record), name) for name, drape, record in pairs}
        arrays = fit_arrays(fit_inputs, sheets, [pair[0] for pair in pairs])
        np.savez(plain[1], **arrays)
        print(json.dumps({name: {"points": len(sheet["points"]), "over": int(sheet["over"].sum())}
                          for name, sheet in sheets.items()}))
    elif command == "bake":
        fit, fitted, out = (pathlib.Path(item) for item in plain[:3])
        out.mkdir(parents=True, exist_ok=True)
        solved = np.load(fitted)
        inputs = np.load(fit / "fit_inputs.npz")
        from PIL import Image
        record = {}
        for name, drape, record_path in pairs:
            sheet = sewn_sheet(np.load(drape), np.load(record_path), name)
            model = carried_model(fit, name)
            model.export(out / f"{name}_model.glb")  # the wall as baked from, for the pictures beside it
            maps, uv, record[name] = baked(sheet, np.asarray(solved[f"{name}_points"], float), model,
                                           inputs["body_points"], inputs["body_faces"], size)
            Image.fromarray((np.clip(maps["paint"], 0, 1) * 255 + 0.5).astype(np.uint8)).save(out / f"{name}_paint.png")
            Image.fromarray((np.clip(maps["normal"], 0, 1) * 255 + 0.5).astype(np.uint8)).save(out / f"{name}_normal.png")
            np.savez(out / f"{name}_height.npz", height=maps["height"].astype(np.float32))
            np.savez(out / f"{name}_uv.npz", uv=uv, copies=sheet["copies"], box=sheet["box"])
        (out / "bake.json").write_text(json.dumps(record, indent=1))
        print(json.dumps(record))
    elif command == "sims":
        body, arrays, fitted = (dict(np.load(item)) for item in plain[:3])
        out = pathlib.Path(plain[3])
        out.mkdir(parents=True, exist_ok=True)
        rows = dict(pairs)
        for garment in sims(body, arrays, fitted, list(rows), rows):
            np.savez(out / f"{garment['name']}_sim.npz", **{key: value for key, value in garment.items()
                                                             if key != "name"})
        (out / "fit.json").write_text(json.dumps({"layers": "next", "from": "patterned sims"}))
        print("PATTERNED SIMS DONE", out)
    else:
        raise SystemExit(f"unknown command {command}: arrays, bake or sims")


if __name__ == "__main__":
    main(sys.argv[1:])
