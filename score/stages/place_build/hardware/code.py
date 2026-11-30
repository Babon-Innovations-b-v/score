"""Code-built structure made once and taken into score_lib as a model (2099 ADR-0008: no kit-made content in a place;
suite 1's plan check counts a library model for its row, never a kit piece). Any piece the placing tool builds in
code (a cockpit_kit, launch_kit or cabin_shell piece, a blocks structure, a dome) is written once with its parameters
in its own frame, as its step lays it, and taken in as the draft `model/<entry>`: its USD (one mesh, a GeomSubset a
part, bound to placeholders the place's surfaces go over), its GLB (a material a part), CoACD hulls and its record.

    piece_file(source, piece, sizes, path) -> parts        the USD as the source's step writes it
    made(source, piece, sizes, role, out, entry, words, material, weigh=None) -> record
    kept(entry, key) -> address | None                     the library's entry made from the same parameters
    listing(items, commit) -> score-lib take-in listing    items [(entry, record, title, out folder)]

The model states what it is in its own file, on its default prim, where the library's readers find it laid:
- `score:made_role` (ready.MADE_ROLE): the role it is laid as (a structure, a door, a fixed piece, a mount or a
  prop), read by ready.library_role as the library's own role, so a stair laid a structure is one and a hatch's leaf
  a door; the scene's own opinion never counts (ready.stated_role).
- `score:doorways` (place_build.DOORWAYS): the doorways it holds (launch_kit.doorways: a door wall's), recorded in
  place.json `doorways` when `put` or `place` lays it, as the kit step records a kit piece's.
- `score:ways` (place_build.WAYS): where a walker must get to on it (launch_kit.ways: a switchback's foot and levels),
  the check's walkway targets.
- `score:made_key`: the hash of its source, piece, sizes and role (`key`). The same parameters given again lay the
  library's entry made from them (`kept`, its tag `code_key`), never a second make, so its version stays.
"""
import hashlib
import json
import pathlib

import numpy as np
import trimesh
from pxr import Sdf, Usd, UsdGeom

from score.stages.place_build import hardware

SOURCES = ("cockpit_kit", "launch_kit", "cabin_shell", "blocks", "dome")
MAKER = "score_code"  # the entry's `maker` tag
DOME_SIZES = ("radius", "meridians", "rings", "rib", "openings", "base", "oculus", "strips")


def key(source, piece, sizes, role):
    """The hash of what makes the model (`made_key`): its source, piece, sizes and role, and the code that builds it
    (place_build.kit_code of its kit, or of the shell algorithm for blocks and a dome), so a piece whose code changed
    is made again, never kept as the older code made it (#243: the pad's skirted launch ring given its pit's lid)."""
    from score.stages import place_build
    from score.stages.place_build import dome_shell
    maker = dome_shell if source in ("blocks", "dome") else kit_module(source)
    made_by = place_build.kit_code(pathlib.Path(maker.__file__))
    return hashlib.sha256(json.dumps([source, piece, sizes, role, made_by], sort_keys=True).encode()).hexdigest()[:16]


def kit_module(source):
    """The kit module a kit source names."""
    from score.stages.place_build import cabin_shell, cockpit_kit, launch_kit
    return {"cockpit_kit": cockpit_kit, "launch_kit": launch_kit, "cabin_shell": cabin_shell}[source]


def piece_file(source, piece, sizes, path):
    """The piece written at `path` as its step writes it into a place's assets (the kit step's maker.write, the blocks
    step's dome_shell.blocks_file of `sizes["boxes"]`, the dome step's dome_shell.shell); its parts, sorted. A source,
    piece or size the maker does not take raises ValueError."""
    from score.stages.place_build import dome_shell
    if source not in SOURCES:
        raise ValueError(f"no code source {source!r} (the sources: {', '.join(SOURCES)})")
    if source == "blocks":
        boxes = [[float(value) for value in box[:6]] + [str(box[6])] for box in sizes.get("boxes") or []]
        if not boxes or set(sizes) != {"boxes"}:
            raise ValueError("blocks take one size, `boxes` [[x0, y0, z0, x1, y1, z1, part], ...]")
        dome_shell.blocks_file(path, boxes)
        return sorted({box[6] for box in boxes})
    if source == "dome":
        unknown = set(sizes) - set(DOME_SIZES)
        if unknown or not sizes.get("radius"):
            raise ValueError(f"a dome takes a radius and {', '.join(DOME_SIZES[1:])}, not {sorted(unknown)}")
        base = sizes.get("base")
        made = {"base_high": float(base[0]), "base_wide": float(base[1])} if base else {}
        dome_shell.shell(path, float(sizes["radius"]), meridians=int(sizes.get("meridians", dome_shell.MERIDIANS)),
                         rings=int(sizes.get("rings", dome_shell.RINGS)), rib=float(sizes.get("rib", dome_shell.RIB)),
                         openings=sizes.get("openings") or (), oculus=float(sizes.get("oculus") or 0.0),
                         strip_heights=[float(height) for height in sizes.get("strips") or ()], **made)
        return parts_named(path)
    maker = kit_module(source)
    if piece not in maker.KINDS:
        raise ValueError(f"no {source} piece {piece!r} (its pieces: {', '.join(sorted(maker.KINDS))})")
    return maker.write(path, piece, sizes)


def parts_named(path):
    """The part names (GeomSubsets) of the piece file at `path`, sorted."""
    return sorted(read_parts(path))


def read_parts(path):
    """{part: trimesh} of the piece file at `path`: its mesh's faces (polygons fanned to triangles) by GeomSubset."""
    stage = Usd.Stage.Open(str(path))
    found = {}
    for prim in stage.Traverse():
        if not prim.IsA(UsdGeom.Mesh):
            continue
        mesh = UsdGeom.Mesh(prim)
        points = np.asarray(mesh.GetPointsAttr().Get(), dtype=float)
        counts = np.asarray(mesh.GetFaceVertexCountsAttr().Get(), dtype=int)
        indices = np.asarray(mesh.GetFaceVertexIndicesAttr().Get(), dtype=int)
        starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
        fans = [[[indices[start], indices[start + corner], indices[start + corner + 1]]
                 for corner in range(1, count - 1)] for start, count in zip(starts, counts)]
        for subset in UsdGeom.Subset.GetAllGeomSubsets(mesh):
            faces = [triangle for face in subset.GetIndicesAttr().Get() for triangle in fans[face]]
            part = trimesh.Trimesh(points, np.asarray(faces, dtype=int), process=False)
            part.remove_unreferenced_vertices()
            name = subset.GetPrim().GetName()
            found[name] = trimesh.util.concatenate([found[name], part]) if name in found else part
    return found


def stamped(path, role, doorways, ways, made_key):
    """The piece file at `path` stating on its default prim its role, the doorways it holds and the walker's ways on
    it (each in its own frame) and the key of its parameters; the file saved."""
    from score.stages import place_build
    from score.stages.place_build import ready
    layer = Sdf.Layer.FindOrOpen(str(path))
    stage = Usd.Stage.Open(layer)
    prim = stage.GetDefaultPrim()
    prim.CreateAttribute(ready.MADE_ROLE, Sdf.ValueTypeNames.String).Set(role)
    prim.CreateAttribute("score:made_key", Sdf.ValueTypeNames.String).Set(made_key)
    if doorways:
        prim.CreateAttribute(place_build.DOORWAYS, Sdf.ValueTypeNames.String).Set(json.dumps(doorways, sort_keys=True))
    if ways:
        prim.CreateAttribute(place_build.WAYS, Sdf.ValueTypeNames.String).Set(json.dumps(ways, sort_keys=True))
    layer.Save()


def held_by(source, piece, sizes):
    """(doorways, ways) the piece holds, its own frame: launch_kit's door wall's doorway, its switchback's ways."""
    if source != "launch_kit":
        return {}, {}
    from score.stages.place_build import launch_kit
    return launch_kit.doorways(piece, sizes), launch_kit.ways(piece, sizes)


def made(source, piece, sizes, role, out, entry, words, material, weigh=None):
    """The piece built once and written for the library under `out`: `<entry>.usda` (laid as its step lays it,
    stating its role, doorways, ways and key), `<entry>-final.glb`, `<entry>-hulls.glb` and `<entry>.json` (its
    source, piece, sizes, role, parts, box in its own frame and physics as the maker's record holds it); the record.
    `weigh` answers the mass ask (a test's), else Claude's."""
    from score.stages.place_build import ready
    if role not in ready.MADE_ROLES:
        raise ValueError(f"a code-built model is a {', '.join(ready.MADE_ROLES)}, not {role}")
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    usd = out / f"{entry}.usda"
    usd.unlink(missing_ok=True)
    parts = piece_file(source, piece, sizes, usd)
    doorways, ways = held_by(source, piece, sizes)
    made_key = key(source, piece, sizes, role)
    stamped(usd, role, doorways, ways, made_key)
    product = read_parts(usd)
    laid, physics = hardware.weighed_files(product, out, entry, words, material, None, weigh)
    whole = trimesh.util.concatenate(list(product.values()))
    record = {"maker": "score code", "source": source, "piece": piece, "sizes": sizes, "role": role, "key": made_key,
              "frame": "its step's own (laid at the pose its step took)", "size_m": [round(side, 4) for side in laid],
              "box": np.round(whole.bounds, 4).tolist(), "parts": parts, "closed": hardware.closed(product),
              "physics": physics, "hulls_file": f"{entry}-hulls.glb", "usd_file": usd.name,
              "faces": int(sum(len(mesh.faces) for mesh in product.values())),
              **({"doorways": doorways} if doorways else {}), **({"ways": ways} if ways else {})}
    (out / f"{entry}.json").write_text(json.dumps(record, indent=1))
    return record


def files_of(out, entry):
    """{file name: path} of the model `made` wrote for `entry` under `out`."""
    return {**hardware.files_of(out, entry), f"{entry}.usda": pathlib.Path(out) / f"{entry}.usda"}


def listed(entry, record, title, out):
    """One code-built model as a score-lib take-in listing's entry: its files, its USD root, what made it and its
    tags (maker score_code, its role and the key of its parameters)."""
    made_with = [{"what": f"{entry}: built in code as {record['source']}'s {record['piece']} of parts "
                          f"{', '.join(record['parts'])} at {' x '.join(f'{side:g}' for side in record['size_m'])} m "
                          f"(score place_build hardware code), laid as a {record['role']}", "source": "score"},
                 {"what": "CoACD hulls and a real-world mass a part (Claude's answer) by score place_build make's sim",
                  "source": "score"}]
    return {"kind": "model", "id": entry, "title": title,
            "files": {name: {"path": str(path), "from": f"made/{name}"} for name, path in files_of(out, entry).items()},
            "usd": {"root": f"{entry}.usda", "use": "reference", "layer": "base", "default_prim": usd_root(out, entry),
                    "meters_per_unit": 1.0, "up_axis": "Y"},
            "made_with": made_with,
            "tags": {"maker": [MAKER], "role": [record["role"]], "code_key": [record["key"]]}}


def usd_root(out, entry):
    """The default prim's path of the model's USD file."""
    layer = Sdf.Layer.FindOrOpen(str(pathlib.Path(out) / f"{entry}.usda"))
    return f"/{layer.defaultPrim}"


def listing(items, commit):
    """The score-lib take-in listing of code-built models, `items` [(entry, record, title, out folder)]."""
    return {"world": "world1", "commit": commit, "taken_from": "score place_build hardware code (built in code)",
            "entries": [listed(*item) for item in items]}


def kept(entry, made_key):
    """The library's newest `model/<entry>` when it was made from the same parameters (its `code_key` tag is
    `made_key`), else None: the same parameters given again lay that entry, its version kept."""
    from score.stages import place_build
    try:
        address = place_build.versioned(f"model/{entry}", place_build.library_root())
        record = place_build.entry_of(address)
    except place_build.Refused:
        return None
    return address if made_key in (record.get("tags") or {}).get("code_key", []) else None


def taken_in(items, work):
    """The code-built models `items` [(entry, record, title, out folder)] committed to score_lib in one take-in as
    draft `model/<entry>` entries; their addresses."""
    return hardware.committed(lambda commit: listing(items, commit), [f"model/{item[0]}" for item in items], work)
