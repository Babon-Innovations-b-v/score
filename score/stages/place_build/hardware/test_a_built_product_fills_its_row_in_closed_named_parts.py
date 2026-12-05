"""A built product fills its row's box as the maker lays a model (y up, front +z, stood on y = 0, centred), every part
a closed solid under its own name, its GLB keeps those parts and their hard edges, and its record and take-in listing
carry its mass and its maker (never TRELLIS.2). A code-built piece (code.py: a kit piece, blocks, a dome) is written as
its step writes it, its own file stating its role (a stair laid a structure is one, a hatch's leaf a door), the
doorways it holds and its walker's ways; its listing lays that file as the model's USD root, tagged score_code with
its role and the key of its parameters, one key for the same parameters and another for others.

Breaks that turn this red (each applied once and seen red, then reverted):
- hardware.parts: the centring shift dropped -> the knob stands off y = 0 and off its centre
- hardware.bent: its caps dropped -> the pull handle's bar is open at its feet, no closed solid
- hardware.edged: smooth_shade's split dropped (one vertex a corner) -> the read GLB's plate corner has one normal
- hardware.written: a material's name not the part's -> the read GLB names its parts part_<n>
- hardware.socket: the dish's floor laid under the raised face (as first built) -> its pin holes sit inside the face
- hardware.made: the record's physics not the maker's shape -> the scene package finds no `physics.mass_kg`
- hardware.listing: tagged trellis2 -> the entry claims a picture-made maker
- hardware.shifted: a turn's pivot left unmoved by the centring -> the lever's pivot lies off the lever
- structures.ecs_outlet: the collar's profile left open at its foot -> the outlet's collar is no closed solid
- cockpit.lit_key: the legend set at the bezel's depth -> the word sinks inside the cap
- cockpit.lit_key: its legend named key_legend (as first built) -> the key has no lamp_ part, so the game never lights it
- cockpit.rectangles: a closed run kept open past its last row -> the lettering's boxes run off the cap
- cockpit.slab: the outline not turned counter-clockwise -> the plate's top faces in, not a closed solid
- cockpit.hand_stick: its pivot left on the floor under the base (`[0.0, 0.0, 0.0]`) -> the stick's pivot lies off
  the parts it turns; cockpit.throttle_quadrant: the knob turned along y, not x -> its box is off the row's (2099 #265, 2026-12-03)
- cockpit.finishes_of: a part without a FINISHES row passed over -> the record lacks that part's surface
- cockpit.decal_picture: the ink drawn opaque -> the decal has no transparency
- structures.filled: the deep and tall stretches swapped -> every structure's box is off its row
- structures.lattice_tower: a girt laid at its bottom, not its top, at each height -> the tower's top girt stands under
  its columns' tops, so a level laid on it at its height floats (the girt's top is checked at each height)
- structures.lattice_tower: a doorway's bottom girt kept (as pad@29's frame laid it, 0.4 m high across the way to its
  base door) or its X-bracing left down to the bottom girt -> a part stands in the portal's way under its head
- structures.lattice_tower: a raised doorway's strut kept from its bay's bottom girt (as pad@31's frame stood across
  its crew arm at 41.75 m, 2099 #161) or its sill read as the bottom bay -> a part stands in the arm's way through the
  -x face's two panels under their head
- rooms.oil_can: the mouth's profile left off the axis -> the tin is no closed solid
- code.stamped: its role left unwritten -> the laid stair reads a prop, the hatch's leaf a door only by its name and
  the door wall a prop; its doorways left unwritten -> place_build.file_doorways finds no door wall's doorway
- code.listed: no `usd` root -> put converts the GLB and loses the stated role; its tags without the key -> `kept`
  never finds the entry made from the same parameters
- code.key: the sizes left out -> two stairs of other levels share one key; the kit's code left out -> a stair whose
  kit changed keeps the key of the one made before, so it is never made again
"""
import json
import pathlib

import numpy as np
import pytest
import trimesh
from PIL import Image

from pxr import Sdf, Usd, UsdGeom

from score.stages import place_build
from score.stages.place_build import gltf, hardware, ready
from score.stages.place_build.hardware import cockpit, code

# kind, size (wide, deep, tall), options, the parts it must hold, whether it is made whole (hulls and mass) here
ROWS = [
    ("knob", (0.055, 0.065, 0.09), {}, {"plate", "knob", "screw"}, True),
    ("lever", (0.12, 0.06, 0.05), {}, {"rose", "lever"}, False),
    ("pull", (0.02, 0.03, 0.12), {}, {"handle", "foot"}, False),
    ("nail", (0.014, 0.02, 0.028), {}, {"nail", "wire"}, False),
    ("switch", (0.08, 0.02, 0.08), {"surround": False, "screws": 2}, {"plate", "rocker", "screw"}, False),
    ("socket", (0.08, 0.03, 0.08), {}, {"plate", "face", "hole"}, False),
    ("junction", (0.36, 0.15, 0.42), {}, {"box", "lid", "screw", "gland"}, False),
    ("meter", (0.2, 0.14, 0.42), {}, {"box", "door", "window", "dial", "hinge", "cable"}, False),
    ("split_ac", (0.8, 0.3, 0.55), {"fan": "right"}, {"case", "guard", "fan", "grille", "cover", "bracket"}, False),
    ("window_ac", (0.6, 0.5, 0.4), {"brace": False}, {"case", "louvre", "grille"}, False),
    ("grate", (0.5, 0.3, 0.05), {}, {"frame", "bars", "gully"}, False),
    ("intercom", (0.2, 0.05, 0.35), {}, {"body", "faceplate", "screen", "speaker", "keys"}, False),
    ("lit_key", (0.029, 0.012, 0.021), {"words": "RADIAL OUT"}, {"housing", "knob", "lamp_legend"}, False),
    ("lit_key", (0.029, 0.012, 0.021), {"words": "MASTER ALARM", "glow": "#e8402c"}, {"housing", "knob", "lamp_legend"},
     False),
    ("rotary", (0.047, 0.016, 0.059), {"positions": ["OFF", "1", "2"], "label": "FLOOD"}, {"skirt", "knob", "legend"},
     False),
    ("toggle_well", (0.026, 0.03, 0.05), {"wickets": True, "collar": True},
     {"well", "bushing", "collar", "lever", "legend", "wicket"}, False),
    ("toggle_well", (0.033, 0.035, 0.05), {"cover": "stripe", "throw": "down"},
     {"well", "bushing", "lever", "legend", "cover", "base", "hinge", "stripe"}, False),
    ("talkback", (0.016, 0.008, 0.016), {}, {"bezel", "window", "flag", "flag_face", "flag_stripe"}, False),
    ("panel_plate", (0.5, 0.005, 0.42), {"number": 3}, {"plate", "fastener", "legend"}, False),
    ("main_console", (1.6, 0.49, 0.57), {}, {"shell", "rail", "fastener", "brow"}, False),
    ("hand_stick", (0.09, 0.09, 0.24), {}, {"plate", "fastener", "boot", "shaft", "grip", "trigger", "button", "hat"},
     False),
    ("throttle_quadrant", (0.07, 0.16, 0.2), {}, {"housing", "slot", "scale", "lever", "knob"}, False),
    ("velcro", (0.05, 0.003, 0.035), {}, {"patch", "pile", "stitch"}, True),
    ("checklist", (0.125, 0.036, 0.182), {}, {"card", "print", "ring"}, False),
    ("strap", (0.45, 0.018, 0.04), {}, {"strap", "buckle", "anchor", "stitch"}, False),
    ("loom", (0.49, 0.038, 0.335), {}, {"cable", "lacing", "connector"}, False),
    ("hook_clamp", (0.8, 1.2, 1.5), {}, {"base", "lug", "pin", "hook"}, False),
    ("vent_hood", (4.0, 4.0, 3.0), {}, {"curb", "hood", "louvre", "rib"}, False),
    ("flush_lamp", (0.3, 0.3, 0.05), {}, {"housing", "bezel", "lamp", "lens", "screw"}, False),
    ("access_arm", (16.0, 2.6, 3.2), {}, {"floor", "frame", "brace", "glass", "roof", "rib"}, False),
    ("display", (1.0, 0.3, 2.0), {"stand": "pedestal"}, {"case", "screen", "stand"}, False),
    ("display", (4.0, 0.3, 2.5), {"stand": "truss"}, {"case", "screen", "base", "truss"}, False),
    ("hex_bolt", (0.02, 0.012, 0.02), {}, {"washer", "head", "stud"}, False),
    ("shock_strut", (0.08, 0.08, 0.4), {}, {"foot", "screw", "clevis", "cylinder", "piston", "eye"}, False),
    ("ecs_outlet", (0.1, 0.08, 0.1), {}, {"flange", "screw", "collar", "nozzle", "grille", "hose"}, False),
    ("box_beam", (22.0, 2.0, 1.6), {}, {"flange", "web", "stiffener", "splice", "rivet"}, False),
    ("lattice_tower", (10.9, 10.9, 49.7), {"girts": [10.5, 20.95, 31.4, 41.75, 49.7]},
     {"column", "girt", "brace", "gusset"}, False),
    ("lattice_tower", (10.9, 10.9, 49.7), {"girts": [5.45, 10.5, 49.7], "doorways": [["+x", 0]]},
     {"column", "girt", "brace", "gusset"}, False),
    ("lattice_tower", (10.9, 10.9, 49.7), {"girts": [5.45, 41.75, 45.725, 49.7],
                                           "doorways": [["+x", 0], ["-x", 0, 41.75], ["-x", 1, 41.75]]},
     {"column", "girt", "brace", "gusset"}, False),
    ("steel_door", (2.0, 0.3, 3.0), {}, {"frame", "leaf", "panel", "glass", "wire", "handle", "hinge", "kick"}, False),
    ("stage", (10.0, 5.0, 1.0), {}, {"deck", "joint", "steps"}, False),
    ("counter", (0.55, 0.95, 0.8), {}, {"body", "plinth", "top", "door"}, False),
    ("folded_quilt", (0.75, 0.55, 0.25), {}, {"cloth"}, False),
    ("oil_can", (0.07, 0.07, 0.17), {}, {"tin", "lug", "handle"}, False),
    ("phone", (0.07, 0.01, 0.15), {}, {"body", "screen", "speaker", "button"}, False),
    # code-built pieces: kind "code", size (source, piece, role), options its sizes
    ("code", ("launch_kit", "switchback", "structure"), {"levels": [3.0, 6.0]}, {"landing", "rail", "stringer", "tread"},
     False),
    ("code", ("launch_kit", "door_wall", "structure"), {}, {"frame"}, False),
    ("code", ("cabin_shell", "hatch_door", "door"), {}, {"glass", "handle", "leaf", "rim"}, False),
    ("code", ("blocks", "blocks", "structure"), {"boxes": [[0, 0, 0, 1, 2, 0.2, "wall"], [0, 0, 0.2, 0.2, 2, 1, "post"]]},
     {"post", "wall"}, True),
]


def code_checked(size, sizes, names, whole, tmp_path):
    """A code-built row: its file as its step writes it, stating its role, doorways and ways; laid, it is what it
    states; its listing lays that file as the model's root; with `whole`, made with its hulls and mass."""
    source, piece, role = size
    path = tmp_path / f"{piece}.usda"
    parts = code.piece_file(source, piece, sizes, path)
    assert set(parts) == names
    doorways, ways = code.held_by(source, piece, sizes)
    code.stamped(path, role, doorways, ways, code.key(source, piece, sizes, role))
    assert ready.file_role(path) == role and place_build.file_doorways(path) == json.loads(json.dumps(doorways))
    assert bool(doorways) == (piece == "door_wall") and bool(ways) == (piece == "switchback")
    assert set(code.read_parts(path)) == names
    stage = Usd.Stage.CreateInMemory()
    laid = stage.DefinePrim("/place/Objects/laid")
    laid.GetReferences().AddReference(str(path))
    laid.CreateAttribute("score:library", Sdf.ValueTypeNames.String).Set(f"model/{piece}.test@1")
    laid.CreateAttribute("score:kind", Sdf.ValueTypeNames.String).Set("model")
    laid.CreateAttribute("score:role", Sdf.ValueTypeNames.String).Set(role)
    assert ready.role_of(laid) == role and ready.stated_role(laid) == role
    assert UsdGeom.Mesh(stage.GetPrimAtPath("/place/Objects/laid/geo"))
    if piece == "switchback":  # a stair of other levels is another entry
        assert code.key(source, piece, sizes, role) == code.key(source, piece, dict(sizes), role)
        assert code.key(source, piece, {"levels": [3.0, 7.0]}, role) != code.key(source, piece, sizes, role)
        before = code.key(source, piece, sizes, role)
        with pytest.MonkeyPatch.context() as patched:  # the kit's code changed: the stair is made again
            reading = pathlib.Path.read_bytes
            patched.setattr(pathlib.Path, "read_bytes", lambda path: reading(path) + (
                b"#" if path.name == "launch_kit.py" else b""))
            assert code.key(source, piece, sizes, role) != before
    if not whole:
        return
    answer = json.dumps({"parts": [{"part": number, "kg": 1.0} for number in range(len(names))]})
    record = code.made(source, piece, sizes, role, tmp_path / "made", f"{piece}.test", piece, "metal",
                       weigh=lambda body: answer)
    assert record["role"] == role and record["physics"]["mass_kg"] == pytest.approx(len(names))
    entry = code.listing([(f"{piece}.test", record, "Blocks (built, test)", tmp_path / "made")], "0" * 40)["entries"][0]
    assert set(entry["files"]) == {f"{piece}.test{end}" for end in (".usda", "-final.glb", "-hulls.glb", ".json")}
    assert entry["usd"]["root"] == f"{piece}.test.usda" and entry["usd"]["default_prim"] == "/blocks"
    assert entry["tags"] == {"maker": ["score_code"], "role": [role], "code_key": [record["key"]]}


@pytest.mark.parametrize("kind, size, options, names, whole", ROWS, ids=[row[0] for row in ROWS])
def test_a_built_product_fills_its_row_in_closed_named_parts(kind, size, options, names, whole, tmp_path):
    if kind == "code":
        return code_checked(size, options, names, whole, tmp_path)
    built = hardware.parts(kind, size, **options)
    assert set(built) == names
    assert all(hardware.closed(built).values()), hardware.closed(built)
    joined = trimesh.util.concatenate(list(built.values()))
    low, high = joined.bounds
    assert abs(low[1]) < 1e-9 and abs(low[0] + high[0]) < 1e-9 and abs(low[2] + high[2]) < 1e-9
    wide, deep, tall = size
    laid = [high[0] - low[0], high[2] - low[2], high[1] - low[1]]
    assert np.allclose(laid, [wide, deep, tall], rtol=0.12), laid
    if kind == "socket":  # the pin holes stand proud of the raised face's front (0.75 of the depth), never inside it
        assert built["hole"].bounds[1][2] - low[2] > 0.75 * deep, "pin holes buried under the face"
    _, notes = hardware.built(kind, size, **options)
    for name, move in notes.get("moves", {}).items():  # a moving part's pivot sits on it, in the laid frame
        assert set(move["parts"]) <= names
        if "turn" in move:
            pivot = np.asarray(move["turn"]["pivot"])
            near = trimesh.util.concatenate([built[part] for part in move["parts"]])
            assert np.all(pivot > near.bounds[0] - 0.004) and np.all(pivot < near.bounds[1] + 0.004), (name, pivot)
    if kind == "lattice_tower":  # a girt's top stands at each of its heights, where the levels are laid on it
        tops = {round(float(top), 3) for top in built["girt"].vertices[:, 1]}
        assert all(round(height, 3) in tops for height in options["girts"]), sorted(tops)[-6:]
        ways = {"+x": ([4.4, 0.02, -4.0], [5.6, 2.45, -1.0]),  # the +x face's first panel: under its 2.5 m head
                "-x": ([-5.6, 41.77, -2.0], [-4.4, 44.2, 2.0])}  # the -x face's two panels over the 41.75 m girt
        points = joined.sample(400000)
        for face in {doorway[0] for doorway in options.get("doorways", [])}:
            way_low, way_high = (np.array(corner) for corner in ways[face])
            assert not np.all((points > way_low) & (points < way_high), axis=1).any(), f"a part stands in {face}'s way"
    if kind == "lit_key":  # the word stands on the cap's face, inside its outline, and moves with it
        legend, cap = built["lamp_legend"].bounds, built["knob"].bounds
        assert legend[0][2] >= cap[1][2] - 0.0005 and np.all(legend[0][:2] > cap[0][:2]) and \
            np.all(legend[1][:2] < cap[1][:2]), (legend, cap)
    path = hardware.written(built, tmp_path / f"{kind}-final.glb")
    read = {found[0]: (found[2], found[3]) for found in gltf.meshes(path)[0]}
    assert set(read) == names
    if kind == "switch":  # the plate's back corner keeps a hard edge: three normals at one point
        points, normals = read["plate"]
        corner = np.argmin(points[:, 0] + points[:, 1] + points[:, 2])
        same = np.linalg.norm(points - points[corner], axis=1) < 1e-6
        assert len({tuple(np.round(normal, 3)) for normal in normals[same]}) >= 2
    if not whole:
        return
    answer = json.dumps({"whole_kg": 0.2, "reason": "test", "parts": [{"part": number, "kg": 0.2 / len(names)}
                                                                      for number in range(len(names))]})
    record = hardware.made(kind, size, tmp_path / "made", f"{kind}.test", kind, "metal", options=options,
                           weigh=lambda body: answer)
    assert {path.name for path in record["files"].values()} == {f"{kind}.test-final.glb", f"{kind}.test-hulls.glb",
                                                                 f"{kind}.test.json"}
    kept = json.loads((tmp_path / "made" / f"{kind}.test.json").read_text())
    assert kept["physics"]["mass_kg"] == pytest.approx(0.2) and kept["physics"]["hulls"] >= 1
    listed = hardware.listing([(f"{kind}.test", record, "Knob (built, test)", tmp_path / "made")], "0" * 40)
    entry = listed["entries"][0]
    assert entry["tags"] == {"maker": ["score_hardware"]} and "trellis" not in json.dumps(listed).lower()
    if kind in cockpit.KINDS:  # its record names each part's library surface and how its moving parts move
        assert set(kept["finishes"]) == names and all(row["surface"].startswith("surface/")
                                                      for row in kept["finishes"].values())
        assert kept["notes"] == {}
        decal = cockpit.decals_listing([("stencil_test", "ON", 0.004)], tmp_path / "decals", "0" * 40)["entries"][0]
        with Image.open(decal["files"]["decal.png"]["path"]) as picture:  # white ink through its transparency
            alpha = np.asarray(picture.getchannel("A"))
            assert picture.mode == "RGBA" and alpha.min() == 0 and alpha.max() == 255
        assert decal["tags"]["family"] == ["decal"] and decal["tags"]["ink"] == ["one"]
