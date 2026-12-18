"""Inside Blender (Cycles on the graphics card): a generated person's naked body as one skin (`body.py`) drawn
standing and walking, with close-ups of the face, the neck, the hands, knees and ankles, and the walking film.

    blender -b --python blender_body.py -- <repo> <body out> <head out> <library> <renders> <samples> <size> \
        <film samples> <film size> <film frames> <height m> [<garment folder> [preview]]

With <garment folder> (blender_garment.py's) a sewn garment is worn, laid at the Newton run's cloth at every drawn
frame (its frames.npz holds the stills' keys and the film's own: `walking/film/time`, one drawn frame each, the film's
<film frames> then the run's own count), with close-ups of its hem and both armpits.

The body is body.py's body.glb on the dressed skeleton, at the person's own height: one mesh (SOMA's, its head pulled
onto the head model's) in one material (`one_skin`): score_lib's skin (its light under the surface, oil coat, scanned
pores, mottle and spots on the rest points) over body.py's paint (the head model's colour on the head and neck,
easing into the skin tone down the neck by its alpha), the tone the paint's own on the neck. The head step's eyes
(the photo's iris), corneas, wet lines and lashes ride the Head joint in the head model's own frame, where the body's
lid margins were pinned.
With the hair step's groom beside the head's folder (body.py's `hair_scale`), its strands (hair and a man's beard,
`blender_sheet.strand_pieces`: score_lib's hair_strands_ash_brown fitted to the photo) ride the Head joint in the
groom's space, the beard's roots moved onto the skin (`beard_rooted`), and at every drawn frame the head hair is laid
on and over the worn garments and the skin under its roots as they stand (`hair_over`, over_cloth.py).
The light, lens and development are the generated route's (`blender_cloth`: the park sky, 85 mm, PBR Neutral), or
with TWIN=<capture.json> the photo twin's (`../whole/twin.py`: its studio, the standing views framed as the photo is
and exposed to its garments' regions) so the standing renders are judged against the photo in its light.

Writes <renders>/standing_<view>.png, walk_<view>_<point>.png, walk_back_passing.png, close_<part>.png and
film/<frame>.png (<film frames> at FILM_FPS, the walk looped, from three quarters). Under SCORE_SHARE="k/n" (card pods
side by side, tools/cloud/people_cloud.py) only every n-th picture from the k-th (`in_share`).
The arguments are read in `main` alone: the functions take their folders, so another drawer imports this module as it
is (../person/blender_render.py).
"""
import ast
import itertools
import json
import math
import os
import pathlib
import sys
import types

import bpy
import numpy as np
from mathutils import Matrix, Vector

# TWIN=<capture.json> (twin.capture_of's): the photo twin's studio in place of the park, the standing views framed as
# the photo is and exposed to its regions (render.studio, twin_exposed), so a render is judged against its photo
TWIN = os.environ.get("TWIN")
HERE = pathlib.Path(__file__).resolve().parent
TO_BLENDER = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))  # glTF (y up) to Blender (z up)
STANDING = {"front": 180.0, "three_quarter": 215.0, "side": 270.0, "back": 0.0}
# The close-ups: (the joint they are aimed at, the frame's height in metres, the turn); the hands and the near knee
# and ankle from the side the walk is seen from.
CLOSE = {"face_front": ("Head", 0.36, 180.0), "face_three_quarter": ("Head", 0.36, 215.0),
         "face_side": ("Head", 0.36, 270.0), "face_back": ("Head", 0.36, 0.0),  # the hair's cut and its fall
         "neck_front": ("Neck1", 0.24, 180.0), "neck_side": ("Neck1", 0.24, 250.0), "neck_back": ("Neck1", 0.24, 0.0),
         "hand_right": ("RightHand", 0.26, 200.0), "hand_left": ("LeftHand", 0.26, 160.0),
         "knee": ("RightShin", 0.36, 235.0), "ankle": ("RightFoot", 0.32, 235.0)}
GARMENT_CLOSE = {"hem_front": ("Hips", 0.40, 200.0), "hem_back": ("Hips", 0.40, 20.0),
                 "chest_front": ("Chest", 0.35, 200.0),  # the pockets and buttons
                 "armpit_right": ("RightArm", 0.30, 250.0), "armpit_left": ("LeftArm", 0.30, 110.0),
                 "cuff_right": ("RightHand", 0.30, 250.0), "cuff_left": ("LeftHand", 0.30, 110.0),
                 "waist_front": ("Hips", 0.55, 180.0),  # the trousers' top under the hoodie's and jacket's hems
                 "shoe_side": ("RightFoot", 0.24, 270.0), "shoe_front": ("RightFoot", 0.30, 200.0)}
# a round's quick look may name its own close-ups (PREVIEW_CLOSE="waist_front,knee,ankle"; #223 step 3's trousers)
PREVIEW_CLOSE = tuple(os.environ.get("PREVIEW_CLOSE", "neck_front,neck_back,chest_front,cuff_right,hem_front,"
                                                      "armpit_right").split(","))
HAIR_UNDER_ROOTS_M = 0.02  # the skin the strands lie on: the body's faces this far under the hair's lowest root
FACE_UNDER_JOINT_M = -0.06  # the face's close-ups aimed this far over the Head joint
CLOSE_FSTOP = 8.0
HANDS_OFF = (-9.0, 0.0, 0.02)  # hands.OFF_HAND: a point off the hands, no nail, no side, no crease
HAND_MATCH_M = 1e-5  # a body point is a hand place this near it
FILM_FPS = 24


sys.path.insert(0, str(HERE))
import blender_cloth as cloth  # noqa: E402
import blender_head  # noqa: E402
import blender_eyes  # noqa: E402
import over_cloth  # noqa: E402
import blender_sheet  # noqa: E402
import blender_skin  # noqa: E402
import render  # noqa: E402  (../whole/render.py, on the path blender_cloth put it)
from blender_eyes import blender_face  # noqa: E402


def matrix_of(array):
    return Matrix([list(map(float, row)) for row in np.asarray(array)])


def riding(armature, matrix):
    """An empty on the Head joint at `matrix` in the scene (set with the armature at its bind)."""
    frame = bpy.data.objects.new("head_frame", None)
    bpy.context.scene.collection.objects.link(frame)
    frame.parent = armature
    frame.parent_type = "BONE"
    frame.parent_bone = "Head"
    bpy.context.view_layer.update()
    frame.matrix_world = matrix
    bpy.context.view_layer.update()
    return frame


def linear_of(colour):
    return [((value + 0.055) / 1.055) ** 2.4 if value > 0.04045 else value / 12.92 for value in colour]


def arguments():
    """The arguments after Blender's `--` (module docstring), read by `main` alone."""
    given = sys.argv[sys.argv.index("--") + 1:]
    names = ("repo", "made", "head", "library", "out", "samples", "size", "film_samples", "film_size", "film_frames",
             "height")
    found = types.SimpleNamespace(**dict(zip(names, given[:11])))
    found.made, found.head, found.out = pathlib.Path(found.made), pathlib.Path(found.head), pathlib.Path(found.out)
    # blender_garment's folder: a sewn garment worn ("none": none, a quick look of the body alone)
    found.garment = pathlib.Path(given[11]) if len(given) > 11 and given[11] != "none" else None
    found.preview = len(given) > 12 and given[12] == "preview"  # a quick look: PREVIEW_CLOSE, denoised, no film
    return found


def hair_folder(head):
    """The hair step's folder (`__main__`) beside the head's out folder: the strands body.py bared."""
    return pathlib.Path(head).parent / "hair"


def one_skin(body, paint_path, tone, finish_path, relief_most, hair_roughness, made, library):
    """The body's one material: score_lib's skin (cloth.SKIN: its gloss, index, light under the surface, oil coat,
    scanned pores, mottle and spots, on the rest points in metres) over the paint (body.py's, on the body's one set of
    texture places) laid by its alpha over the skin `tone` (sRGB). The mottle's and the spots' colours are the
    library's moved as the tone is moved off the library's own colour, and the mottle eases out under the paint (the
    photo has its own). Then body.py's finish (`finished`), and the hands' detail where body.py's `made` body.npz
    holds its hand fields (a body made before hands.py has none: its hands are drawn without that detail)."""
    record = blender_face.library_record(library, cloth.SKIN)
    if not record:
        raise FileNotFoundError(f"score_lib surface {cloth.SKIN} is not fetched under {library}")
    entry = sorted((pathlib.Path(library) / "surface" / cloth.SKIN).glob("*/surface.json"))[-1].parent
    body.data.attributes.new(cloth.REST, "FLOAT_VECTOR", "POINT").data.foreach_set(
        "vector", cloth.coordinates(body.data).ravel())
    material = body.data.materials[0]
    material.name = "one_skin"
    tree = material.node_tree
    principled = blender_face.principled_of(material)
    for socket in ("Base Color", "Roughness", "Metallic"):
        for link in list(principled.inputs[socket].links):
            tree.links.remove(link)
    principled.inputs["Metallic"].default_value = 0.0
    principled.inputs["Roughness"].default_value = record["constants"]["roughness"]
    principled.inputs["IOR"].default_value = record["constants"]["ior"]
    blender_face.light_through(material, record["subsurface"])
    blender_face.coated(material, record["coat"])
    image = bpy.data.images.load(str(paint_path))
    image.alpha_mode = "CHANNEL_PACKED"
    paint = blender_skin.textured(tree, image, body.data.uv_layers[0].name, "sRGB")
    laid = tree.nodes.new("ShaderNodeMix")
    laid.data_type = "RGBA"
    first, second = (next(socket for socket in laid.inputs if socket.name == name and socket.type == "RGBA")
                     for name in ("A", "B"))
    tone_linear = np.array(linear_of(tone))
    first.default_value = (*tone_linear, 1.0)
    tree.links.new(paint.outputs["Color"], second)
    tree.links.new(paint.outputs["Alpha"], laid.inputs["Factor"])
    tree.links.new(next(socket for socket in laid.outputs if socket.type == "RGBA"), principled.inputs["Base Color"])
    rest = cloth.RestCoordinates(tree)
    blender_face.scanned(tree, principled, record["detail"]["scan"], entry, rest)
    moved = tone_linear / np.maximum(np.asarray(record["constants"]["diffuseColor"], float), 1e-6)
    mottle = record["detail"]["mottle"]
    ramp = tree.nodes.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = (0.45, 0.75)
    tree.links.new(blender_face.grain_texture(tree, mottle["spacing_m"], rest).outputs["Fac"], ramp.inputs["Value"])
    bare = tree.nodes.new("ShaderNodeMath")
    bare.operation = "SUBTRACT"
    bare.inputs[0].default_value = 1.0
    tree.links.new(paint.outputs["Alpha"], bare.inputs[1])
    blender_face.toned(tree, principled.inputs["Base Color"], blender_face.times(tree, ramp.outputs["Result"],
                                                                                   bare.outputs[0]),
                       mottle["share"], tuple(np.clip(np.asarray(mottle["towards"]) * moved, 0.0, 1.0)))
    spots = [{**spot, "towards": list(np.clip(np.asarray(spot["towards"]) * moved, 0.0, 1.0))}
             for spot in record["detail"].get("spots", [])]
    blender_face.spotted(tree, principled, spots, rest)
    finished(tree, principled, finish_path, body.data.uv_layers[0].name, relief_most, hair_roughness)
    if "hands_points" not in np.load(pathlib.Path(made) / "body.npz").files:
        print("hand detail OFF: this body predates hands.py (straight fingers, no nail or crease fields)", flush=True)
        return material.name
    print(f"hand fields on {hand_fields(body, made)} points", flush=True)
    hand_detail(tree, principled, library_hands(record, cloth.SKIN), moved, rest)
    return material.name


def library_hands(record, surface):
    """The skin finish's hand detail (its `hands`): the library record's, or until the record is taken in with it,
    the finish's own in ../face/finishes.py (read as data: it imports nothing Blender has)."""
    if "hands" in record:
        return record["hands"]
    source = (HERE.parent / "face" / "finishes.py").read_text()
    table = next(node.value for node in ast.parse(source).body
                 if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "FINISHES")
    print(f"hands: {surface}'s hand detail read from finishes.py (the library record has none yet)", flush=True)
    return ast.literal_eval(table)[surface]["hands"]


def hand_fields(body, made):
    """body.py's hand fields (hands.py) on the body's points as two point attributes, `hands_first` and
    `hands_second`, matched by place (the importer splits points along the texture's seams and turns y up to z up);
    a point off the hands takes hands.OFF_HAND's and none."""
    record = np.load(pathlib.Path(made) / "body.npz")
    places = blender_face.z_up(np.asarray(record["hands_points"], float))
    points = cloth.coordinates(body.data)
    tree = cloth.tree_of(places)
    first = np.tile(np.asarray(HANDS_OFF, float), (len(points), 1))
    second = np.zeros((len(points), 3))
    nearest = [tree.find(Vector(point)) for point in points]
    found = np.array([distance < HAND_MATCH_M for _, _, distance in nearest])
    numbers = np.array([number for _, number, _ in nearest])
    if found.sum() < len(places):
        raise RuntimeError(f"hand fields: {int(found.sum())} body points on {len(places)} hand places")
    first[found] = record["hands_first"][numbers[found]]
    second[found] = record["hands_second"][numbers[found]]
    for name, values in (("hands_first", first), ("hands_second", second)):
        body.data.attributes.new(name, "FLOAT_VECTOR", "POINT").data.foreach_set("vector", values.ravel())
    return int(found.sum())


def math_of(tree, operation, *inputs):
    """A math node's output over `inputs` (sockets or numbers)."""
    node = tree.nodes.new("ShaderNodeMath")
    node.operation = operation
    for slot, value in zip(node.inputs, inputs):
        if isinstance(value, (int, float)):
            slot.default_value = value
        else:
            tree.links.new(value, slot)
    return node.outputs[0]


def ramp_of(tree, value, low, high):
    """`value` eased from 0 at `low` to 1 at `high` (a smoothstep, clamped; `high` under `low` runs it downward)."""
    node = tree.nodes.new("ShaderNodeMapRange")
    node.interpolation_type = "SMOOTHSTEP"
    node.inputs["From Min"].default_value, node.inputs["From Max"].default_value = low, high
    tree.links.new(value, node.inputs["Value"])
    return node.outputs["Result"]


def gaussian_of(tree, value, spread):
    """exp(-(value / spread)^2)."""
    scaled = math_of(tree, "DIVIDE", value, spread)
    return math_of(tree, "EXPONENT", math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", scaled, scaled), -1.0))


def hand_detail(tree, principled, hands, moved, rest):
    """The skin's hand detail by hand_fields' attributes (the library finish's `hands`): the nail (its own tint,
    a paler free edge, gloss, less light under it and a small rise), the cuticle, the knuckles' and fingertips' tone
    moved as the skin tone is, the knuckles' fine wrinkles across the finger's back, the flexion creases across its
    front at each knuckle, the palm's lines and the veins over the back of the hand, as colour and a bump under the
    pores'."""
    first, second = (tree.nodes.new("ShaderNodeAttribute") for _ in range(2))
    first.attribute_name, second.attribute_name = "hands_first", "hands_second"
    split_first, split_second = tree.nodes.new("ShaderNodeSeparateXYZ"), tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(first.outputs["Vector"], split_first.inputs["Vector"])
    tree.links.new(second.outputs["Vector"], split_second.inputs["Vector"])
    along, facing, knuckle = split_first.outputs
    redness, finger, hand = split_second.outputs
    nail_row, cuticle_row = hands["nail"], hands["cuticle"]
    on_finger = ramp_of(tree, finger, 0.3, 0.6)
    back = ramp_of(tree, facing, nail_row["facing"], nail_row["facing"] + 0.15)
    nail = math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", ramp_of(tree, along, nail_row["from"],
                                                                        nail_row["from"] + nail_row["edge"]), back),
                   on_finger)
    tip = math_of(tree, "MULTIPLY", nail, ramp_of(tree, along, nail_row["tip_from"], nail_row["tip_from"] + 0.05))
    before = ramp_of(tree, along, nail_row["from"] - cuticle_row["width"], nail_row["from"])
    cuticle = math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", before, math_of(tree, "SUBTRACT", 1.0, nail)),
                      math_of(tree, "MULTIPLY", back, on_finger))
    palmar = ramp_of(tree, facing, -0.3, -0.7)
    tinted = lambda row: tuple(np.clip(np.asarray(row["towards"]) * moved, 0.0, 1.0))  # noqa: E731
    colour = principled.inputs["Base Color"]
    blender_face.toned(tree, colour, redness, hands["knuckles"]["share"], tinted(hands["knuckles"]))
    crease = gaussian_of(tree, knuckle, hands["creases"]["width_m"])
    blender_face.toned(tree, colour, math_of(tree, "MULTIPLY", crease, palmar), hands["creases"]["share"],
                       tinted(hands["creases"]))
    blender_face.toned(tree, colour, cuticle, cuticle_row["share"], tinted(cuticle_row))
    blender_face.toned(tree, colour, nail, nail_row["share"], tuple(nail_row["towards"]))
    blender_face.toned(tree, colour, tip, 1.0, tuple(nail_row["tip_towards"]))
    rough = principled.inputs["Roughness"]
    tree.links.new(mixed_value(tree, rough.links[0].from_socket if rough.is_linked else rough.default_value,
                               nail_row["roughness"], nail), rough)
    weight = principled.inputs["Subsurface Weight"]
    tree.links.new(mixed_value(tree, weight.links[0].from_socket if weight.is_linked else weight.default_value,
                               nail_row["subsurface"], nail), weight)
    wrinkle_row, palm_row = hands["wrinkles"], hands["palm"]
    broken = blender_face.grain_texture(tree, wrinkle_row["broken_m"], rest).outputs["Fac"]  # no two lines alike
    phase = math_of(tree, "ADD", knuckle, math_of(tree, "MULTIPLY", math_of(tree, "SUBTRACT", broken, 0.5),
                                                  wrinkle_row["spacing_m"]))
    wave = math_of(tree, "COSINE", math_of(tree, "MULTIPLY", phase, 2.0 * math.pi / wrinkle_row["spacing_m"]))
    wrinkles = math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", wave, gaussian_of(tree, knuckle,
                                                                                      wrinkle_row["reach_m"])),
                       math_of(tree, "MULTIPLY", ramp_of(tree, facing, 0.1, 0.5),
                               math_of(tree, "MULTIPLY", on_finger, ramp_of(tree, broken, 0.3, 0.6))))
    cells = tree.nodes.new("ShaderNodeTexVoronoi")
    cells.feature = "DISTANCE_TO_EDGE"
    cells.inputs["Scale"].default_value = 1.0 / palm_row["spacing_m"]
    tree.links.new(rest.outputs["Object"], cells.inputs["Vector"])
    line = ramp_of(tree, cells.outputs["Distance"], palm_row["width"], 0.0)
    in_palm = math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", palmar, ramp_of(tree, hand, 0.85, 1.0)),
                      math_of(tree, "SUBTRACT", 1.0, on_finger))
    vein_row = hands["veins"]
    on_back = math_of(tree, "MULTIPLY", math_of(tree, "MULTIPLY", ramp_of(tree, facing, 0.1, 0.5), hand),
                      math_of(tree, "SUBTRACT", 1.0, on_finger))
    veins = math_of(tree, "MULTIPLY", blender_face.vein_lines(tree, vein_row["spacing_m"], vein_row["width"],
                                                              rest.outputs["Object"]), on_back)
    blender_face.toned(tree, colour, veins, vein_row["share"], tinted(vein_row))
    height = math_of(tree, "MULTIPLY", wrinkles, wrinkle_row["depth_m"])
    for share, depth in ((veins, vein_row["rise_m"]), (math_of(tree, "MULTIPLY", crease, palmar), -hands["creases"]["depth_m"]),
                         (math_of(tree, "MULTIPLY", line, in_palm), -palm_row["depth_m"]),
                         (nail, nail_row["rise_m"])):
        height = math_of(tree, "ADD", height, math_of(tree, "MULTIPLY", share, depth))
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 1.0
    tree.links.new(height, bump.inputs["Height"])
    pores = principled.inputs["Normal"].links[0].from_node
    if pores.inputs["Normal"].is_linked:
        tree.links.new(pores.inputs["Normal"].links[0].from_socket, bump.inputs["Normal"])
    tree.links.new(bump.outputs["Normal"], pores.inputs["Normal"])


def mixed_value(tree, first, second, factor):
    """A float mix node's output: `first` (a socket or a number) toward `second` (a number) by `factor` (a socket)."""
    node = tree.nodes.new("ShaderNodeMix")
    node.data_type = "FLOAT"
    first_in, second_in = (next(socket for socket in node.inputs if socket.name == name and socket.type == "VALUE")
                           for name in ("A", "B"))
    if isinstance(first, (int, float)):
        first_in.default_value = first
    else:
        tree.links.new(first, first_in)
    second_in.default_value = second
    tree.links.new(factor, node.inputs["Factor"])
    return next(socket for socket in node.outputs if socket.type == "VALUE")


def finished(tree, principled, finish_path, uv_name, relief_most, hair_roughness):
    """body.py's finish on the one skin: the head model's relief (red, RELIEF_MOST either way of a half) bumped under
    the pores' bump, and its hair (green: no oil coat, no light under the skin, the hair's own roughness) and beard
    (blue: the light under the skin as blender_skin lowers it under dark thin hair). Drawn all in the skin's coat and
    light, the hair read as a plastic helmet (2026-11-30)."""
    image = bpy.data.images.load(str(finish_path))
    channels = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(blender_skin.textured(tree, image, uv_name, "Non-Color").outputs["Color"], channels.inputs["Color"])
    relief, hair, beard = channels.outputs[0], channels.outputs[1], channels.outputs[2]
    height = tree.nodes.new("ShaderNodeMath")
    height.operation = "MULTIPLY_ADD"
    height.inputs[1].default_value, height.inputs[2].default_value = 2.0 * relief_most, -relief_most
    tree.links.new(relief, height.inputs[0])
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 1.0
    tree.links.new(height.outputs[0], bump.inputs["Height"])
    pores = principled.inputs["Normal"].links[0].from_node
    tree.links.new(bump.outputs["Normal"], pores.inputs["Normal"])
    rough = principled.inputs["Roughness"]
    tree.links.new(mixed_value(tree, rough.links[0].from_socket if rough.is_linked else rough.default_value,
                               hair_roughness, hair), rough)
    for name in ("Coat Weight", "Subsurface Weight"):
        tree.links.new(mixed_value(tree, principled.inputs[name].default_value, 0.0, hair), principled.inputs[name])
    scale = principled.inputs["Subsurface Scale"]
    tree.links.new(mixed_value(tree, scale.default_value, scale.default_value * blender_skin.UNDER_DARK, beard), scale)


def skinned(body, record, tone, made, library):
    """`one_skin` on the body with body.py's paint, finish and their numbers (body.npz's `record`, in its `made`
    folder)."""
    made = pathlib.Path(made)
    return one_skin(body, made / "paint.png", tone, made / "finish.png", float(record["relief_most"]),
                    float(record["hair_roughness"]), made, library)


def eyes_dressed(armature, body, record, head, library):
    """The head step's eyes, corneas, wet lines and lashes (its out folder `head`'s eyes/eyes.npz and lids/lids.npz)
    riding the Head joint in the head model's own frame (body.npz's head_to_rig): the body's lid margins were pinned
    to the head model's lid openings (their finishes the `library`'s). (the joint's frame, eyes)."""
    head = pathlib.Path(head)
    eyes = dict(np.load(head / "eyes/eyes.npz", allow_pickle=False))
    lids = dict(np.load(head / "lids/lids.npz", allow_pickle=False))
    rest = body.matrix_world @ TO_BLENDER @ matrix_of(record["head_to_rig"]) @ TO_BLENDER.inverted()
    frame = riding(armature, rest)
    eyes.update({"wet.points": lids["wet.points"], "wet.triangles": lids["wet.triangles"]})
    laid = blender_eyes.laid(body, eyes, library)
    for item in laid.values():
        item.parent = frame
    blender_head.iris_pictured(laid["eyes"], head)
    blender_sheet.strand_pieces("lashes", lids["lashes.counts"], lids["lashes.points"], lids["lashes.radius"],
                                json.loads((head / "lids/fibre.json").read_text())["lashes"], frame)
    return frame, eyes


def hair_dressed(frame, record, folder):
    """The hair step's strands (its `folder`'s groom.npz: the hair and a man's beard, in blender_sheet's finish fitted
    to the photo, fibre.json) riding the Head joint in the groom's space under `frame` (the head model's frame times
    body.npz's `hair_scale`: body.py laid the skin on the scalp they grow from). [(each strands object, its points as
    laid, local)]; none when the body keeps the head model's painted hair (`hair_scale` 0)."""
    scale = float(record.get("hair_scale", 0.0))
    if not scale:
        return []
    groom = dict(np.load(pathlib.Path(folder) / "groom.npz"))
    fibre = json.loads((pathlib.Path(folder) / "fibre.json").read_text())
    space = bpy.data.objects.new("groom_space", None)
    bpy.context.scene.collection.objects.link(space)
    space.parent = frame
    space.scale = (1.0 / scale,) * 3
    items = blender_sheet.strand_pieces("hair", groom["counts"], groom["points"], groom["radius"], fibre["hair"], space)
    if len(groom["beard_counts"]):
        items += blender_sheet.strand_pieces("beard", groom["beard_counts"], groom["beard_points"],
                                             groom["beard_radius"], fibre["beard"], space,
                                             groom["beard_white"].astype(bool) if "beard_white" in groom else None)
    bpy.context.view_layer.update()
    print(f"strands: {sum(len(item.data.curves) for item in items)} ({', '.join(item.name for item in items)})",
          flush=True)
    return [(item, positions_of(item)) for item in items]


def beard_rooted(hair, body, folder):
    """Each beard strand moved whole so its root lies on the `body`'s skin at the bind, along its root's way out of its
    skin (`root_ways`, `over_cloth.rooted_along`; a root meeting no skin facing it is dropped): the skin lies on the
    head model's lumpy painted beard, the strands grew on the hair step's smoothed one, and half buried they drew as
    black blots (2026-12-01); moved to the skin's closest place, the roots by the jaw's corner and under the nose piled
    on the ears' lobes and the nostrils' rims (#223 beard). Moved, a strand is kept off the nose again (`off_nose`).
    The beard's [(object, its points as laid)] in place of the old; `folder` the hair step's."""
    from mathutils.bvhtree import BVHTree
    world = np.array(body.matrix_world)
    points = cloth.coordinates(body.data) @ world[:3, :3].T + world[:3, 3]
    body.data.calc_loop_triangles()
    corners = np.zeros(len(body.data.loop_triangles) * 3, np.int64)
    body.data.loop_triangles.foreach_get("vertices", corners)
    tree = BVHTree.FromPolygons(points.tolist(), corners.reshape(-1, 3).tolist())
    laid = []
    for item, rest in hair:
        if item.name.startswith("beard"):
            frame = np.array(item.matrix_world)
            strands = rest.reshape(len(item.data.curves), -1, 3)
            placed = strands @ frame[:3, :3].T + frame[:3, 3]
            moved, kept = over_cloth.rooted_along(placed, root_ways(item, frame, folder), over_cloth.caster(tree))
            shift = (moved - placed)[kept, 0]
            strands = (moved - frame[:3, 3]) @ np.linalg.inv(frame[:3, :3]).T
            radius_dropped(item, kept)
            strands = off_nose(item, strands, folder)
            rest = strands.reshape(-1, 3)
            item.data.attributes["position"].data.foreach_set("vector", rest.astype(np.float32).ravel())
            item.data.update_tag()
            millimetres = np.r_[0.0, np.linalg.norm(shift, axis=1) * 1000.0]
            print(f"{item.name}: roots moved onto the skin along their ways, median {np.median(millimetres):.1f} mm, "
                  f"most {millimetres.max():.1f} mm, {int((~kept).sum())} dropped", flush=True)
        laid.append((item, rest))
    return laid


def off_nose(item, strands, folder):
    """A beard object's `strands` (local, strands x points x 3) kept off the nose's places the hair step read
    (groom.npz's `beard_nose`, `beard.nose_under`) by over_cloth.NOSTRIL_CLEAR_M (`over_cloth.ended_before`): moved onto
    the skin, a moustache root under the nose landed in a nostril (2026-12-01). A dropped strand is drawn at no
    radius. The strands."""
    from mathutils.kdtree import KDTree
    nose = dict(np.load(pathlib.Path(folder) / "groom.npz")).get("beard_nose", np.zeros((0, 3)))
    if not len(nose):
        return strands
    nose = blender_face.z_up(nose)  # as `blender_sheet.strands_of` lays the strands in the groom's space
    tree = KDTree(len(nose))
    for number, place in enumerate(nose):
        tree.insert(tuple(place), number)
    tree.balance()
    near = np.array([tree.find(tuple(point))[2] < over_cloth.NOSTRIL_CLEAR_M for point in strands.reshape(-1, 3)])
    ended, kept = over_cloth.ended_before(strands, near.reshape(strands.shape[:2]))
    radius_dropped(item, kept)
    print(f"{item.name}: kept off the nose, {int((~kept).sum())} dropped, "
          f"{int((kept & np.any(ended != strands, axis=(1, 2))).sum())} shortened", flush=True)
    return ended


def root_ways(item, frame, folder):
    """A beard object's roots' ways out of their skin in the world (unit): the hair step `folder`'s groom.npz's
    `beard_normals`, chosen as `blender_sheet.strand_pieces` chose the object's strands (the grey ones
    `<name>_white`), turned by its `frame`."""
    groom = np.load(pathlib.Path(folder) / "groom.npz")
    if "beard_normals" not in groom.files:
        raise SystemExit(f"{pathlib.Path(folder) / 'groom.npz'} has no beard_normals: make the hair step again (#223 beard)")
    white = groom["beard_white"].astype(bool)
    ways = blender_face.z_up(groom["beard_normals"][white if item.name.endswith("_white") else ~white].astype(float))
    ways = ways @ frame[:3, :3].T
    return ways / np.linalg.norm(ways, axis=1, keepdims=True)


def radius_dropped(item, kept):
    """A strands object's strands not `kept` drawn at no radius."""
    radius = np.zeros(len(item.data.points), np.float32)
    item.data.attributes["radius"].data.foreach_get("value", radius)
    radius = radius.reshape(len(kept), -1)
    radius[~kept] = 0.0
    item.data.attributes["radius"].data.foreach_set("value", radius.ravel())


def positions_of(item):
    """A strands object's points (local)."""
    found = np.zeros(len(item.data.points) * 3, np.float32)
    item.data.attributes["position"].data.foreach_get("vector", found)
    return found.reshape(-1, 3).astype(np.float64)


def skin_met(body, hair):
    """Which of the `body`'s points the hair may lie on (at the bind): those HAIR_UNDER_ROOTS_M or more under the
    lowest root of its head hair (the beard rides its own skin): the strands root on the scalp, the body's own skin."""
    roots = [((rest.reshape(len(item.data.curves), -1, 3)[:, 0]) @ np.array(item.matrix_world)[:3, :3].T
              + np.array(item.matrix_world)[:3, 3]) for item, rest in hair if not item.name.startswith("beard")]
    if not roots:
        return np.zeros(len(body.data.vertices), bool)
    world = np.array(body.matrix_world)
    points = cloth.coordinates(body.data) @ world[:3, :3].T + world[:3, 3]
    return points[:, 2] < np.vstack(roots)[:, 2].min() - HAIR_UNDER_ROOTS_M


def surface_now(solids):
    """The `solids` ((object, which of its points count, or None for all)) as they stand in the scene now, evaluated
    (skinned, followed): (points, triangles whose every corner counts)."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    points, triangles, count = [], [], 0
    for item, wanted in solids:
        evaluated = item.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        mesh.calc_loop_triangles()
        corners = np.zeros(len(mesh.loop_triangles) * 3, np.int64)
        mesh.loop_triangles.foreach_get("vertices", corners)
        corners = corners.reshape(-1, 3)
        if wanted is not None:
            corners = corners[wanted[corners].all(1)]
        world = np.array(evaluated.matrix_world)
        points.append(cloth.coordinates(mesh) @ world[:3, :3].T + world[:3, 3])
        triangles.append(corners + count)
        count += len(points[-1])
        evaluated.to_mesh_clear()
    return np.vstack(points), np.vstack(triangles)


def hair_over(hair, solids):
    """Each head hair strand of `hair` laid on and over the `solids` (the worn garments, the body's skin under the
    roots) as they stand now (`over_cloth`), its points as laid (`hair_dressed`) carried by the Head; how many moved.
    The strands ride the Head and the cloth and shoulders move on their own (layer 3's fallback, foundation design)."""
    from mathutils.bvhtree import BVHTree
    points, triangles = surface_now(solids)
    if not len(triangles):
        return 0
    tree = BVHTree.FromPolygons(points.tolist(), triangles.tolist())
    edges = np.linalg.norm(points[triangles] - points[np.roll(triangles, 1, axis=1)], axis=2)
    cast = over_cloth.caster(tree)
    moved = 0
    for item, rest in hair:
        if item.name.startswith("beard"):
            continue
        world = np.array(item.matrix_world)
        strands = (rest @ world[:3, :3].T + world[:3, 3]).reshape(len(item.data.curves), -1, 3)
        size = over_cloth.voxel_size(np.linalg.norm(np.diff(strands, axis=1), axis=2), edges)
        laid, count = over_cloth.laid_over(strands, cast, over_cloth.cloth_keys(points, triangles, size), size)
        local = (laid.reshape(-1, 3) - world[:3, 3]) @ np.linalg.inv(world[:3, :3]).T
        item.data.attributes["position"].data.foreach_set("vector", local.astype(np.float32).ravel())
        item.data.update_tag()
        moved += count
    return moved


def joint_point(armature, joint):
    """The joint's head in the scene, as posed."""
    return armature.matrix_world @ armature.pose.bones[joint].head


def close_drawn(scene, camera, turntable, armature, name, joint, frame_m, degrees, out):
    """`joint` close up, `frame_m` tall, the person turned `degrees`, focused on what the frame's middle sees (at the
    joint inside the head, the face's front lay some 9 cm before the focus and the chin drew blurred, 2026-12-01)."""
    turntable.rotation_euler = (0.0, 0.0, -math.radians(degrees))
    bpy.context.view_layer.update()
    aim = joint_point(armature, joint)
    if joint == "Head":
        aim = aim + Vector((0.0, 0.0, -FACE_UNDER_JOINT_M))
    distance = frame_m / 2.0 / math.tan(camera.data.angle_y / 2.0)
    location = Vector((aim.x, aim.y - distance, aim.z))
    hit, seen, *_ = scene.ray_cast(bpy.context.evaluated_depsgraph_get(), location, (aim - location).normalized())
    render.aimed(camera, location, aim, CLOSE_FSTOP, seen if hit else aim)
    path = pathlib.Path(out) / f"close_{name}.png"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    render.developed(path, camera.data.dof.aperture_fstop)
    print(f"drew close_{name}", flush=True)


def in_share(index):
    """Whether picture `index` (the stills in drawing order, then the film's frames) is this run's under
    SCORE_SHARE="k/n": when its index % n is k; every picture with none set."""
    mine, count = (int(word) for word in os.environ.get("SCORE_SHARE", "0/1").split("/"))
    return index % count == mine


def main():
    given = arguments()
    made, head, library, out, size = given.made, given.head, given.library, given.out, given.size
    bpy.ops.wm.read_factory_settings(use_empty=True)
    record = dict(np.load(made / "body.npz"))
    armature, work = cloth.imported(made / "body.glb")
    for item in list(bpy.data.objects):  # the importer's stray sphere, under the ground
        if item.name.startswith("Icosphere"):
            bpy.data.objects.remove(item)
    armature.data.pose_position = "REST"
    bpy.context.view_layer.update()
    frame, eyes = eyes_dressed(armature, work, record, head, library)
    hair = beard_rooted(hair_dressed(frame, record, hair_folder(head)), work, hair_folder(head))
    solids = [(work, skin_met(work, hair))] if hair else []
    tone = [float(value) for value in record["skin_srgb"]]
    print(f"one skin: {skinned(work, record, tone, made, library)} over tone {np.round(tone, 3).tolist()}", flush=True)
    garments, garment_data, arms_out, legs_out, drawn_by = ({}, {}, 0.0, 0.0, None)
    garment = given.garment
    if garment is not None:
        sys.path.insert(0, str(HERE))
        import blender_garment
        drawn_by = blender_garment
        if (garment / "worn.json").exists():  # ready-made garments (worn.py), their models bound to the cloth
            import blender_worn as drawn_by
        garments, garment_data = drawn_by.made(garment, armature)
        solids += [(follower["render"], None) for follower in getattr(drawn_by, "FOLLOWERS", {}).values()] if hair \
            else []
        solids += [(garment, None) for garment, _ in garments.values()] if hair else []
        arms_out = float(garment_data.pop("arms_out_deg", [0.0])[0])
        legs_out = float(garment_data.pop("legs_out_deg", [0.0])[0])  # one for every frame, else each key's own
        CLOSE.update(GARMENT_CLOSE)

    def at(action, key, index):
        """The person at `key` frame `index` (blender_cloth.at), the arms and legs turned out as the cloth's run turned
        them."""
        if armature.animation_data.action is not action:  # arms_out took it off
            armature.animation_data.action = action
            if hasattr(armature.animation_data, "action_slot") and action.slots:
                armature.animation_data.action_slot = action.slots[0]
        cloth.at(armature, action, garments, data, key, index, holder)
        if hasattr(drawn_by, "followed"):  # ready-made garments follow their cloth by their own skinning
            drawn_by.followed(data, key, index)
        if arms_out:
            blender_garment.arms_out(armature, arms_out)
        legs = data[f"{key}/legs_out_deg"][index] if f"{key}/legs_out_deg" in data else legs_out
        if legs:
            blender_garment.legs_out(armature, float(legs))
        if hair:
            print(f"{key} {index}: strands laid over the clothes and skin {hair_over(hair, solids)}", flush=True)

    armature.data.pose_position = "POSE"
    scale = float(given.height) / float(record["height"])
    holder, turntable = cloth.staged(scale)
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    data = {"standing/standing/time": [0.0], **{f"walking/{point}/time": [float(record[f"walking/{point}"])]
                                                  for point in ("left_ahead", "passing", "right_ahead")},
            **garment_data}
    standing = cloth.playing(armature, "standing")
    at(standing, "standing/standing", 0)
    items = [item for item in scene.objects if item.type == "MESH" and not item.hide_render]
    low, high = render.bounds(items)
    middle = Vector((0.0, 0.0, (low.z + high.z) / 2))
    high = Vector((0.0, 0.0, high.z))
    print(f"standing height {high.z - low.z:.3f} m", flush=True)
    capture = json.loads(pathlib.Path(TWIN).read_text()) if TWIN else None
    if capture:
        render.film(scene, 0.0)
        render.studio(middle, capture)
    else:
        render.film(scene, render.place(library, middle, cloth.SETTING, blender_head_face(frame, eyes)))
    scene.view_settings.view_transform, scene.view_settings.look = cloth.VIEW
    render.on_card(scene)
    # the stills undenoised (person.py's: the denoiser smeared the skin into wax), the film denoised
    scene.cycles.samples, scene.cycles.use_denoising = int(given.samples), False
    scene.render.resolution_x, scene.render.resolution_y = int(size) * 2 // 3, int(size)
    scene.render.resolution_percentage = 100
    camera = render.camera_made(scene)
    out.mkdir(parents=True, exist_ok=True)
    if capture:
        twin_lit(scene, camera, turntable, (middle, low, high), capture, out, size)
    picture = itertools.count()
    for view, degrees in STANDING.items():
        if given.preview and view not in ("front", "three_quarter"):
            continue
        if capture:
            render.twin_framed(camera, middle, low, high, capture)
        else:
            render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
        if in_share(next(picture)):
            render.drawn(scene, turntable, degrees, out, f"standing_{view}")
    render.twin_unframed(camera)
    scene.render.resolution_x = int(size) * 4 // 5
    if given.preview:
        preview(scene, camera, turntable, armature, at, (middle, high), (out, size))
        return
    for name, (joint, frame_m, degrees) in CLOSE.items():
        if in_share(next(picture)):
            close_drawn(scene, camera, turntable, armature, f"standing_{name}", joint, frame_m, degrees, out)
    walking = cloth.playing(armature, "walking")
    at(walking, "walking/passing", 0)
    for name, (joint, frame_m, degrees) in CLOSE.items():
        if not name.startswith("face") and in_share(next(picture)):
            close_drawn(scene, camera, turntable, armature, f"walking_{name}", joint, frame_m, degrees, out)
    scene.render.resolution_x = int(size) * 2 // 3
    render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
    for view, degrees in cloth.VIEWS:
        for point in ("left_ahead", "passing", "right_ahead"):
            at(walking, f"walking/{point}", 0)
            if in_share(next(picture)):
                render.drawn(scene, turntable, degrees, out, f"walk_{view}_{point}")
    at(walking, "walking/passing", 0)
    if in_share(next(picture)):
        render.drawn(scene, turntable, 0.0, out, "walk_back_passing")
    print("SHEET RENDER DONE", flush=True)
    if not int(given.film_frames):
        return
    scene.cycles.samples, scene.cycles.use_denoising = int(given.film_samples), True
    scene.render.resolution_x, scene.render.resolution_y = int(given.film_size) * 2 // 3, int(given.film_size)
    film = out / "film"
    film.mkdir(exist_ok=True)
    start, end = walking.frame_range
    seconds = (end - start) / (scene.render.fps / scene.render.fps_base)
    own_film = "walking/film/time" in garment_data  # the run's own frames, each its time in the clip
    for index in range(len(garment_data["walking/film/time"]) if own_film else int(given.film_frames)):
        path = film / f"{index:03d}.png"
        if not in_share(next(picture)) or path.exists():
            continue
        if not own_film:
            data["walking/film/time"] = [(index / FILM_FPS) % seconds]  # real time, the clip looped
        at(walking, "walking/film", index if own_film else 0)
        turntable.rotation_euler = (0.0, 0.0, -math.radians(cloth.FILM_DEGREES))
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
    print("FILM RENDER DONE", flush=True)


def twin_lit(scene, camera, turntable, standing, capture, out, size):
    """The twin's picture size (the photo's shape at the run's height), its camera on the standing person (`standing`:
    her middle, low and high corners) from the front, and its exposure fitted to the photo's regions the scene draws
    (render.twin_exposed: each capture region an object of that name, the garments)."""
    width, height = capture["size"]
    scene.render.resolution_x = round(int(size) * width / height)
    regions = {name: bpy.data.objects[name] for name in capture["regions"] if name in bpy.data.objects}
    if not regions:
        raise SystemExit(f"TWIN: none of the photo's regions {sorted(capture['regions'])} is drawn; the twin is "
                         f"exposed by the garments the photo shows")
    render.twin_framed(camera, *standing, capture)
    turntable.rotation_euler = (0.0, 0.0, -math.radians(STANDING["front"]))
    bpy.context.view_layer.update()
    print(f"twin: exposed {render.twin_exposed(scene, capture, regions, out):+.2f} stops to {sorted(regions)}",
          flush=True)


def preview(scene, camera, turntable, armature, at, standing, drawn_to):
    """A garment's quick look (blender_body's `preview`): denoised, the stand standing from three quarters, the
    PREVIEW_CLOSE close-ups standing, and the walk's passing from the side and three quarters (`standing`: her middle
    and high corner; `drawn_to`: the out folder and the picture size)."""
    (middle, high), (out, size) = standing, drawn_to
    scene.cycles.use_denoising = os.environ.get("PREVIEW_DENOISE", "1") == "1"  # 0: strands seen as drawn
    for name in PREVIEW_CLOSE:
        joint, frame_m, degrees = CLOSE[name]
        close_drawn(scene, camera, turntable, armature, f"standing_{name}", joint, frame_m, degrees, out)
    scene.render.resolution_x = int(size) * 2 // 3
    render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
    walking = cloth.playing(armature, "walking")
    at(walking, "walking/passing", 0)
    for view, degrees in cloth.VIEWS:
        render.drawn(scene, turntable, degrees, out, f"walk_{view}_passing")
    print("PREVIEW RENDER DONE", flush=True)


def blender_head_face(frame, eyes):
    """The corneas' middle in the scene (the meter's face)."""
    points = blender_face.z_up(np.asarray(eyes["cornea_apex"], np.float64))
    return sum((frame.matrix_world @ Vector(point) for point in points), Vector()) / len(points)


if __name__ == "__main__":
    main()
