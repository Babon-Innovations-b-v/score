"""Inside Blender (Cycles on the graphics card): a generated person's naked body with its own head (`body.py`) drawn
standing and walking, with close-ups of the face, the neck's join, the hands, knees and ankles, and the walking film.

    blender -b --python blender_body.py -- <repo> <body out> <head out> <library> <renders> <samples> <size> \
        <film samples> <film size> <film frames> <height m>

The body is body.py's body.glb on the dressed skeleton, at the person's own height: SOMA's body (part `suit`) in
score_lib's skin (`blender_cloth.hands_skinned`'s finish: its light under the surface, oil coat, scanned pores, mottle
and spots on the rest points) over the photo's skin colour; the head (part `head`) laid in the head model's own frame
so the head step's pieces lie on it as on head.glb (`blender_skin`'s face texture on its planar UV and library skin,
the eyeballs in the photo's iris, the cornea and wet line, the lashes; its hair and other faces in the head's own
paint); the neck under the chin (part `helmet`) in the library skin over its one baked tile (<body out>/neck.png).
The light, lens and development are the generated route's (`blender_cloth`: the park sky, 85 mm, plain sRGB).

Writes <renders>/standing_<view>.png, walk_<view>_<point>.png, walk_back_passing.png, close_<part>.png and
film/<frame>.png (<film frames> at FILM_FPS, the walk looped, from three quarters).
"""
import math
import pathlib
import sys
import types

import bpy
import numpy as np
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
REPO, MADE, HEAD, LIBRARY, OUT, SAMPLES, SIZE, FILM_SAMPLES, FILM_SIZE, FILM_FRAMES, HEIGHT = ARGS[:11]
MADE, HEAD, OUT = pathlib.Path(MADE), pathlib.Path(HEAD), pathlib.Path(OUT)
HERE = pathlib.Path(__file__).resolve().parent
TO_BLENDER = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))  # glTF (y up) to Blender (z up)
PARTS = {"own_suit": "body", "own_head": "head", "own_helmet": "neck"}  # still_rig's part materials, body.py's parts
STANDING = {"front": 180.0, "three_quarter": 215.0, "side": 270.0, "back": 0.0}
# The close-ups: (the joint they are aimed at, the frame's height in metres, the turn); the hands and the near knee
# and ankle from the side the walk is seen from.
CLOSE = {"face_front": ("Head", 0.36, 180.0), "face_three_quarter": ("Head", 0.36, 215.0),
         "neck_front": ("Neck1", 0.24, 180.0), "neck_side": ("Neck1", 0.24, 250.0), "neck_back": ("Neck1", 0.24, 0.0),
         "hand_right": ("RightHand", 0.26, 200.0), "hand_left": ("LeftHand", 0.26, 160.0),
         "knee": ("RightShin", 0.36, 235.0), "ankle": ("RightFoot", 0.32, 235.0)}
FACE_UNDER_JOINT_M = -0.06  # the face's close-ups aimed this far over the Head joint
CLOSE_FSTOP = 8.0
FILM_FPS = 24
SKIN_FOUND = 0.7  # the head's painted skin faces found on the cut head at least (the throat and nape under the
# cut go: 76% of the hoodie man's are kept)


def loaded_with(arguments, loader):
    """`loader()` run with sys.argv's arguments after "--" set to `arguments` (the generated scripts read theirs on
    import), then put back."""
    kept = sys.argv
    sys.argv = [kept[0], "--", *map(str, arguments)]
    try:
        return loader()
    finally:
        sys.argv = kept


def cloth_module():
    """blender_cloth.py's functions without running its main (its last line calls it)."""
    path = HERE / "blender_cloth.py"
    body, tail = path.read_text().rsplit("\nmain()", 1)
    if tail.strip():
        raise RuntimeError(f"{path} no longer ends with its main() call")
    module = types.ModuleType("blender_cloth")
    module.__file__ = str(path)
    exec(compile(body, str(path), "exec"), module.__dict__)
    return module


sys.path.insert(0, str(HERE))
cloth = loaded_with([REPO, MADE / "body.glb", "none", LIBRARY, OUT, "skinned", SAMPLES, SIZE], cloth_module)
blender_head = loaded_with([HEAD / "head.glb", HEAD / "eyes/eyes.npz", LIBRARY, 0.42, SAMPLES, OUT, HEAD],
                           lambda: __import__("blender_head"))
import blender_eyes  # noqa: E402  (loaded above with the head's arguments)
import blender_sheet  # noqa: E402
import blender_skin  # noqa: E402
import render  # noqa: E402  (../whole/render.py, on the path blender_cloth put it)
from blender_eyes import blender_face  # noqa: E402


def matrix_of(array):
    return Matrix([list(map(float, row)) for row in np.asarray(array)])


def parts_apart(work):
    """body.glb's outfit split into one object per part material: {part: object}."""
    bpy.ops.object.select_all(action="DESELECT")
    work.select_set(True)
    bpy.context.view_layer.objects.active = work
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.separate(type="MATERIAL")
    bpy.ops.object.mode_set(mode="OBJECT")
    found = {}
    for item in bpy.context.selected_objects:
        name = item.data.materials[0].name.split(".")[0]
        found[PARTS[name]] = item
        item.name = PARTS[name]
    return found


def in_head_frame(item, rest):
    """`item`'s mesh moved into the head model's own frame (Blender's z up, the model's units), the object at `rest`
    so it stands where it stood."""
    item.data.transform(rest.inverted() @ item.matrix_world)
    item.matrix_world = rest
    item.data.update()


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


def own_paint(item, image_path):
    """The part's glTF material given the head's own paint (`image_path` on its first UV) as its base colour."""
    material = item.data.materials[0]
    principled = blender_face.principled_of(material)
    tree = material.node_tree
    for link in list(principled.inputs["Base Color"].links):
        tree.links.remove(link)
    node = blender_skin.textured(tree, bpy.data.images.load(str(image_path)), item.data.uv_layers[0].name, "sRGB")
    tree.links.new(node.outputs["Color"], principled.inputs["Base Color"])


def skin_finished(item, colour=None, image_path=None):
    """The part in the library skin (blender_cloth.hands_skinned's finish, on its rest points) over `colour` (sRGB)
    or the picture at `image_path` on its first UV (repeating: the neck's tile wraps round)."""
    material = item.data.materials[0]
    material.name = cloth.HAND + "_" + item.name
    principled = blender_face.principled_of(material)
    tree = material.node_tree
    for link in list(principled.inputs["Base Color"].links):
        tree.links.remove(link)
    for link in list(principled.inputs["Roughness"].links):
        tree.links.remove(link)
    if image_path is None:
        linear = [((value + 0.055) / 1.055) ** 2.4 if value > 0.04045 else value / 12.92 for value in colour]
        principled.inputs["Base Color"].default_value = (*linear, 1.0)
    else:
        node = blender_skin.textured(tree, bpy.data.images.load(str(image_path)), item.data.uv_layers[0].name, "sRGB")
        node.extension = "REPEAT"
        tree.links.new(node.outputs["Color"], principled.inputs["Base Color"])
    return cloth.hands_skinned(item)


def faded_to_skin(head, record):
    """The head's paint eased to the body's skin colour toward its edge: the point attribute `edge_fade` (body.npz's,
    found at each point's nearest head point, both in the head model's frame) mixes every head material's base colour
    toward `skin_srgb`. The number of materials faded."""
    from mathutils.kdtree import KDTree
    found = blender_face.z_up(np.asarray(record["head_points"], np.float64))
    tree = KDTree(len(found))
    for index, point in enumerate(found):
        tree.insert(Vector(point.tolist()), index)
    tree.balance()
    fade = np.asarray(record["head_fade"], np.float32)
    shares = np.array([fade[tree.find(vertex.co)[1]] for vertex in head.data.vertices], np.float32)
    head.data.attributes.new("edge_fade", "FLOAT", "POINT").data.foreach_set("value", shares)
    linear = [((value + 0.055) / 1.055) ** 2.4 if value > 0.04045 else value / 12.92 for value in record["skin_srgb"]]
    for material in {slot.material for slot in head.material_slots if slot.material is not None}:
        tree_nodes = material.node_tree
        principled = blender_face.principled_of(material)
        base = principled.inputs["Base Color"]
        source = base.links[0].from_socket
        attribute = tree_nodes.nodes.new("ShaderNodeAttribute")
        attribute.attribute_name = "edge_fade"
        mix = tree_nodes.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        first, second = (next(socket for socket in mix.inputs if socket.name == name and socket.type == "RGBA")
                         for name in ("A", "B"))
        tree_nodes.links.new(attribute.outputs["Fac"], mix.inputs["Factor"])
        tree_nodes.links.new(source, first)
        second.default_value = (*linear, 1.0)
        tree_nodes.links.new(next(socket for socket in mix.outputs if socket.type == "RGBA"), base)
    return len(head.material_slots)


def head_dressed(armature, head, record):
    """The head part with its face, eyes and lashes; (the Head joint's frame, the skin's metric space, eyes)."""
    eyes = dict(np.load(HEAD / "eyes/eyes.npz", allow_pickle=False))
    lids = dict(np.load(HEAD / "lids/lids.npz", allow_pickle=False))
    skin = dict(np.load(HEAD / "skin/skin.npz", allow_pickle=False))
    rest = head.matrix_world @ TO_BLENDER @ matrix_of(record["head_to_rig"]) @ TO_BLENDER.inverted()
    in_head_frame(head, rest)
    own_paint(head, HEAD / "skin/paint.png")
    blender_skin.attributes(head, skin)
    blender_skin.face_uv(head, skin["box"])
    marked = blender_skin.skin_marked(head, skin["skin_centres"], SKIN_FOUND)
    print(f"painted skin faces on the cut head: {marked} of {len(skin['skin_centres'])}", flush=True)
    frame = riding(armature, rest)
    space = bpy.data.objects.new("skin_metres", None)
    bpy.context.scene.collection.objects.link(space)
    space.parent = frame
    blender_skin.skin_material(head, LIBRARY, HEAD / "skin", space)
    print(f"head materials faded to the skin at the edge: {faded_to_skin(head, record)}", flush=True)
    eyes.update({"wet.points": lids["wet.points"], "wet.triangles": lids["wet.triangles"]})
    laid = blender_eyes.laid(head, eyes)
    for item in laid.values():
        item.parent = frame
    blender_head.iris_pictured(laid["eyes"])
    blender_sheet.strand_pieces("lashes", lids["lashes.counts"], lids["lashes.points"], lids["lashes.radius"],
                                __import__("json").loads((HEAD / "lids/fibre.json").read_text())["lashes"], frame)
    return frame, space, eyes


def metric(space, frame):
    """The skin's coordinates in metres: `space` under the head's frame with no scale of its own in the scene."""
    location, rotation, _ = frame.matrix_world.decompose()
    space.matrix_world = Matrix.Translation(location) @ rotation.to_matrix().to_4x4()


def joint_point(armature, joint):
    """The joint's head in the scene, as posed."""
    return armature.matrix_world @ armature.pose.bones[joint].head


def close_drawn(scene, camera, turntable, armature, name, joint, frame_m, degrees):
    """`joint` close up, `frame_m` tall, the person turned `degrees`."""
    turntable.rotation_euler = (0.0, 0.0, -math.radians(degrees))
    bpy.context.view_layer.update()
    aim = joint_point(armature, joint)
    if joint == "Head":
        aim = aim + Vector((0.0, 0.0, -FACE_UNDER_JOINT_M))
    distance = frame_m / 2.0 / math.tan(camera.data.angle_y / 2.0)
    render.aimed(camera, Vector((aim.x, aim.y - distance, aim.z)), aim, CLOSE_FSTOP, aim)
    path = OUT / f"close_{name}.png"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    render.developed(path, camera.data.dof.aperture_fstop)
    print(f"drew close_{name}", flush=True)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    record = dict(np.load(MADE / "body.npz"))
    armature, work = cloth.imported()
    for item in list(bpy.data.objects):  # the importer's stray sphere, under the ground
        if item.name.startswith("Icosphere"):
            bpy.data.objects.remove(item)
    armature.data.pose_position = "REST"
    bpy.context.view_layer.update()
    parts = parts_apart(work)
    frame, space, eyes = head_dressed(armature, parts["head"], record)
    skin_colour = [float(value) for value in record["skin_srgb"]]
    necked = skin_finished(parts["neck"], image_path=MADE / "neck.png") if "neck" in parts else 0  # a head cut at
    # its chin has no faces under it
    print(f"skin materials: body {skin_finished(parts['body'], colour=skin_colour)}, neck {necked}", flush=True)
    armature.data.pose_position = "POSE"
    scale = float(HEIGHT) / float(record["height"])
    holder, turntable = cloth.staged(scale)
    bpy.context.view_layer.update()
    metric(space, frame)
    scene = bpy.context.scene
    data = {"standing/standing/time": [0.0], **{f"walking/{point}/time": [float(record[f"walking/{point}"])]
                                                  for point in ("left_ahead", "passing", "right_ahead")}}
    standing = cloth.playing(armature, "standing")
    cloth.at(armature, standing, {}, data, "standing/standing", 0, holder)
    items = [item for item in scene.objects if item.type == "MESH" and not item.hide_render]
    low, high = render.bounds(items)
    middle = Vector((0.0, 0.0, (low.z + high.z) / 2))
    high = Vector((0.0, 0.0, high.z))
    print(f"standing height {high.z - low.z:.3f} m", flush=True)
    render.film(scene, render.place(LIBRARY, middle, cloth.SETTING, blender_head_face(frame, eyes)))
    scene.view_settings.view_transform, scene.view_settings.look = cloth.VIEW
    render.on_card(scene)
    # the stills undenoised (person.py's: the denoiser smeared the skin into wax), the film denoised
    scene.cycles.samples, scene.cycles.use_denoising = int(SAMPLES), False
    scene.render.resolution_x, scene.render.resolution_y = int(SIZE) * 2 // 3, int(SIZE)
    scene.render.resolution_percentage = 100
    camera = render.camera_made(scene)
    OUT.mkdir(parents=True, exist_ok=True)
    for view, degrees in STANDING.items():
        render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
        render.drawn(scene, turntable, degrees, OUT, f"standing_{view}")
    scene.render.resolution_x = int(SIZE) * 4 // 5
    for name, (joint, frame_m, degrees) in CLOSE.items():
        close_drawn(scene, camera, turntable, armature, f"standing_{name}", joint, frame_m, degrees)
    walking = cloth.playing(armature, "walking")
    cloth.at(armature, walking, {}, data, "walking/passing", 0, holder)
    for name, (joint, frame_m, degrees) in CLOSE.items():
        if not name.startswith("face"):
            close_drawn(scene, camera, turntable, armature, f"walking_{name}", joint, frame_m, degrees)
    scene.render.resolution_x = int(SIZE) * 2 // 3
    render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
    for view, degrees in cloth.VIEWS:
        for point in ("left_ahead", "passing", "right_ahead"):
            cloth.at(armature, walking, {}, data, f"walking/{point}", 0, holder)
            render.drawn(scene, turntable, degrees, OUT, f"walk_{view}_{point}")
    cloth.at(armature, walking, {}, data, "walking/passing", 0, holder)
    render.drawn(scene, turntable, 0.0, OUT, "walk_back_passing")
    print("SHEET RENDER DONE", flush=True)
    if not int(FILM_FRAMES):
        return
    scene.cycles.samples, scene.cycles.use_denoising = int(FILM_SAMPLES), True
    scene.render.resolution_x, scene.render.resolution_y = int(FILM_SIZE) * 2 // 3, int(FILM_SIZE)
    film = OUT / "film"
    film.mkdir(exist_ok=True)
    start, end = walking.frame_range
    seconds = (end - start) / (scene.render.fps / scene.render.fps_base)
    for index in range(int(FILM_FRAMES)):
        path = film / f"{index:03d}.png"
        if path.exists():
            continue
        data["walking/film/time"] = [(index / FILM_FPS) % seconds]  # real time, the clip looped
        cloth.at(armature, walking, {}, data, "walking/film", 0, holder)
        turntable.rotation_euler = (0.0, 0.0, -math.radians(cloth.FILM_DEGREES))
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
    print("FILM RENDER DONE", flush=True)


def blender_head_face(frame, eyes):
    """The corneas' middle in the scene (the meter's face)."""
    points = blender_face.z_up(np.asarray(eyes["cornea_apex"], np.float64))
    return sum((frame.matrix_world @ Vector(point) for point in points), Vector()) / len(points)


if __name__ == "__main__":
    main()
