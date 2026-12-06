"""Inside Blender (CPU only): a generated person walking with her clothes as cloth (`cloth.py`'s cloth.npz) or skinned
whole (still_rig's body.glb as it is), at her own height, drawn the whole route's photo way (../whole/render.py: the
CC0 park sky as world and ground, the incident meter, 85 mm): standing front; walking at the stride's three points
(left foot ahead, passing, right foot ahead) from the side and three quarters; walking from the back; then the film
(cloth.SECONDS at cloth.FPS from three quarters, numbered frames; the mp4 is made outside).

    blender -b --python blender_cloth.py -- <repo> <body.glb> <cloth.npz> <library> <out> <cloth|skinned>
        <samples> <size> [<film samples> <film size>]

The cloth: the shell's faces of each simulated garment (cloth.SIMULATED) taken off the skinned shell into a mesh of
their own, its points and their normals set every frame to the run's (each Blender point to the nearest garment
point at the bind), never thickened (the shell is the skinned person's own: a solidify's inner layer poked through
its thin noisy walls as dark blotches all over the jacket; round 4, 2026-11-27); the collision body drawn under them,
so a lifted hem shows a body and a T-shirt, never the hollow shell. The armature plays the clip at the run's clip
time, in place (the run's travel taken out).

The hands (still_rig's laid relaxed hands, the shell's `own_hand` material) wear score_lib's face skin finish
(`hands_skinned`: SKIN's random-walk light under the surface, its oil coat, its scanned pores' colour and relief, its
mottle and spots) over their own base colour (the photo's skin with whole's flush and thin tones and the nails, laid
by still_rig): drawn in the glTF's material alone they read as smooth pink rubber (2026-11-27). The pores lie on the
hand's rest points in metres (`REST`), so they ride the hand as it moves.
"""
import math
import pathlib
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "whole"))
sys.path.insert(0, str(HERE))
import render  # noqa: E402
import blender_face  # noqa: E402  (on the path render.py put it)
import painted  # noqa: E402
import twin  # noqa: E402  (on the path render.py put it)

# The people are developed in Khronos PBR Neutral (twin.VIEW): a base colour under unit light shows as its own sRGB,
# with a highlight shoulder. Not "Standard" (a29's white tee clipped, 27% of its pixels at 250 or over, 2026-12-05)
# nor the whole route's AgX look (2026-11-27: its medium high contrast look takes lit skin's chroma down and a
# shadow's up; PBR Neutral raised a29's close_head skin C* from 24.3 to 27.6).
VIEW = twin.VIEW
SHELL = "work"  # still_rig.OUTFIT: the rigged shell's node
SETTING = {"sky": "polyhaven_cloudy_vondelpark"}
VIEWS = (("side", 270.0), ("three_quarter", 215.0))
FILM_DEGREES = 235.0
UNDER = {"trunk": ("Hips", "Spine1", "Spine2", "Chest", "Neck1", "LeftShoulder", "RightShoulder", "LeftArm",
                   "RightArm", "LeftForeArm", "RightForeArm"),
         "legs": ("LeftLeg", "RightLeg", "LeftShin", "RightShin")}
# the body under the clothes, seen only through a gap: the T-shirt's white on the trunk and arms, dark denim on the
# legs; its head, hands and feet are never drawn (the shell's own are)
SKIN = "face_skin_light"  # score_lib's skin finish, the generated face's (blender_skin.SKIN)
HAND = "own_hand"  # still_rig's hand part's material (material_of)
HAND_ROUGHNESS = 0.55  # still_rig.HAND_METAL_ROUGHNESS's roughness: the map's skin; a nail's lower scales the finish's
REST = "rest_m"  # the shell's rest points, metres, as a point attribute: the pores' coordinates
UNDER_COLOURS = {"trunk": (0.78, 0.78, 0.76, 1.0), "legs": (0.06, 0.1, 0.2, 1.0)}


def kinds_of(data):
    """cloth.KINDS as cloth.npz names them (cloth.py needs scipy: not imported here)."""
    return [str(kind) for kind in data["kind_names"]]


def simulated_of(data):
    """The garments cloth.npz moves as cloth."""
    return [str(kind) for kind in data["simulated"]]


def to_blender(points):
    """glTF (y up, facing +z) to Blender (z up, facing -y)."""
    points = np.asarray(points, float)
    return np.stack([points[..., 0], -points[..., 2], points[..., 1]], axis=-1)


def imported(glb):
    """The person (`glb`) imported into an empty scene, its far body hidden; (armature, its shell mesh: still_rig's
    `work`)."""
    for item in list(bpy.data.objects):
        bpy.data.objects.remove(item)
    bpy.ops.import_scene.gltf(filepath=str(glb))
    armature = next(item for item in bpy.data.objects if item.type == "ARMATURE")
    for item in bpy.data.objects:
        if item.type == "MESH" and item.name.startswith("far"):
            item.hide_render = True
    shell = bpy.data.objects[SHELL]
    return armature, shell


def coordinates(mesh):
    found = np.zeros(len(mesh.vertices) * 3)
    mesh.vertices.foreach_get("co", found)
    return found.reshape(-1, 3)


def tree_of(points):
    tree = KDTree(len(points))
    for number, point in enumerate(points):
        tree.insert(Vector(point), number)
    tree.balance()
    return tree


def shell_faces_of(shell, data):
    """Each polygon of the imported shell's face in cloth.npz: the nearest shell face middle."""
    tree = tree_of(to_blender(data["shell_points"][data["shell_faces"]].mean(1)))
    return np.array([tree.find(polygon.center)[1] for polygon in shell.data.polygons])


def face_kinds(shell, data):
    """Each polygon of the imported shell's kind: the kind of the nearest shell face middle of cloth.npz."""
    return data["kinds"][shell_faces_of(shell, data)]


def painted_over(shell, data):
    """The shell's faces cloth.py painted over (cloth.npz's `painted_over`: the body's own old hair round a swapped
    head's neck, now the collar's, the hood's or the neck's) painted again texel by texel in their own texture places
    with the paint of the nearest point of their own kind's surface not painted over, clear of them
    (`painted.CLEAR_M`) and like the kind's (`painted.repainted`, `painted.kind_like`), each face in the material of
    the donor nearest its middle; how many faces."""
    if "painted_over" not in data:
        return 0
    own = shell_faces_of(shell, data)
    over = data["painted_over"][own]
    kinds = data["kinds"][own]
    mesh = shell.data
    loop_point, places, material, triangle_loops, triangle_face, middles = shell_arrays(mesh)
    points = coordinates(mesh)
    pictures = {}
    near_over = nearest_on(points[loop_point[triangle_loops[over[triangle_face]]]], located=True)
    for kind in np.unique(kinds[over]):
        donors = np.flatnonzero((kinds[triangle_face] == kind) & ~over[triangle_face])
        if not len(donors):
            continue
        donor_material = material[triangle_face[donors]]

        def read(found, triangle):
            paint = np.zeros((len(found), 4))
            for number in np.unique(donor_material[triangle]):
                chosen = donor_material[triangle] == number
                read_off = painted.bilinear(picture_of(mesh, number, pictures)[1], found[chosen])
                paint[chosen, :read_off.shape[1]] = read_off
            return paint
        clear = np.linalg.norm(near_over(points[loop_point[triangle_loops[donors]]].mean(1)) -
                               points[loop_point[triangle_loops[donors]]].mean(1), axis=1) > painted.CLEAR_M
        like = clear & painted.kind_like(read(places[triangle_loops[donors]].mean(1), np.arange(len(donors))))
        donors, donor_material = donors[like], donor_material[like]
        triangles = points[loop_point[triangle_loops[donors]]]
        nearest = nearest_on(triangles)
        chosen = np.flatnonzero(over & (kinds == kind))
        material[chosen] = donor_material[nearest(middles[chosen])[1]]
        for number in np.unique(material[chosen]):
            image, picture = picture_of(mesh, number, pictures)
            faces = np.flatnonzero((kinds[triangle_face] == kind) & over[triangle_face] &
                                   (material[triangle_face] == number))
            picture, count = painted.repainted(picture, places[triangle_loops[faces]],
                                               points[loop_point[triangle_loops[faces]]], triangles,
                                               places[triangle_loops[donors]], nearest,
                                               lambda found, triangle: read(found, triangle)[:, :picture.shape[2]])
            pictures[image.name] = (image, picture)
            print(f"painted over: {count} texels of {kinds_of(data)[kind]} in {image.name} ({like.mean():.3f} of its "
                  f"donors read)", flush=True)
    for image, picture in pictures.values():
        image.pixels.foreach_set(picture.astype(np.float32).ravel())
        image.update()
    mesh.polygons.foreach_set("material_index", material.astype(np.int32))
    return int(over.sum())


def shell_arrays(mesh):
    """The mesh's corners' points and texture places, its faces' materials, its triangles' corners and faces, and its
    faces' middles."""
    loop_point = np.zeros(len(mesh.loops), np.int64)
    mesh.loops.foreach_get("vertex_index", loop_point)
    places = np.zeros(len(mesh.loops) * 2)
    mesh.uv_layers.active.data.foreach_get("uv", places)
    material = np.zeros(len(mesh.polygons), np.int64)
    mesh.polygons.foreach_get("material_index", material)
    mesh.calc_loop_triangles()
    triangle_loops = np.zeros(len(mesh.loop_triangles) * 3, np.int64)
    mesh.loop_triangles.foreach_get("loops", triangle_loops)
    triangle_face = np.zeros(len(mesh.loop_triangles), np.int64)
    mesh.loop_triangles.foreach_get("polygon_index", triangle_face)
    middles = np.zeros(len(mesh.polygons) * 3)
    mesh.polygons.foreach_get("center", middles)
    return (loop_point, places.reshape(-1, 2), material, triangle_loops.reshape(-1, 3), triangle_face,
            middles.reshape(-1, 3))


def picture_of(mesh, number, pictures):
    """The base colour image of the mesh's material `number` (`base_image`) and its pixels (rows from the bottom,
    RGBA), read once into `pictures` by the image's name (the shell's materials share one: kept per material, each
    copy was written back over the others' paint)."""
    image = base_image(blender_face.principled_of(mesh.materials[int(number)]).inputs["Base Color"])
    if image.name not in pictures:
        picture = np.zeros(image.size[0] * image.size[1] * image.channels, np.float32)
        image.pixels.foreach_get(picture)
        pictures[image.name] = (image, picture.reshape(image.size[1], image.size[0], image.channels))
    return pictures[image.name]


def base_image(socket):
    """The first image found upstream of a shader socket (the glTF's base colour map, also under the skin finish's
    mixes)."""
    waiting = [link.from_node for link in socket.links]
    while waiting:
        node = waiting.pop(0)
        if node.type == "TEX_IMAGE" and node.image is not None:
            return node.image
        waiting += [link.from_node for found in node.inputs for link in found.links]
    raise RuntimeError(f"no image under {socket.node.name}'s {socket.name}")


def nearest_on(triangles, located=False):
    """`painted.repainted`'s `nearest`: each point's closest point on `triangles` and that triangle's index, by one
    BVH tree (`located`: the closest points alone)."""
    corners = [Vector(point) for point in triangles.reshape(-1, 3)]
    tree = BVHTree.FromPolygons(corners, [(3 * number, 3 * number + 1, 3 * number + 2)
                                          for number in range(len(triangles))], epsilon=0.0)

    def nearest(points):
        hits = [tree.find_nearest(Vector(point)) for point in points]
        found = np.array([tuple(hit[0]) for hit in hits]).reshape(-1, 3)
        return found if located else (found, np.array([hit[2] for hit in hits], np.int64))
    return nearest


def split_off(shell, kinds, kind, number):
    """A copy of the shell holding only `kind`'s polygons (kind number `number`), unskinned (its points are set from the run)."""
    garment = shell.copy()
    garment.data = shell.data.copy()
    garment.name = kind
    bpy.context.scene.collection.objects.link(garment)
    for modifier in list(garment.modifiers):
        garment.modifiers.remove(modifier)
    mesh = bmesh.new()
    mesh.from_mesh(garment.data)
    mesh.faces.ensure_lookup_table()
    bmesh.ops.delete(mesh, geom=[face for face in mesh.faces if kinds[face.index] != number],
                     context="FACES")
    mesh.to_mesh(garment.data)
    mesh.free()
    garment.vertex_groups.clear()
    garment.data.shade_smooth()
    return garment


def kept_only(shell, kinds, dropped):
    """The skinned shell with the `dropped` kinds' polygons removed."""
    mesh = bmesh.new()
    mesh.from_mesh(shell.data)
    mesh.faces.ensure_lookup_table()
    bmesh.ops.delete(mesh, geom=[face for face in mesh.faces if kinds[face.index] in dropped], context="FACES")
    mesh.to_mesh(shell.data)
    mesh.free()


class RestCoordinates:
    """The shell's rest points (REST) standing in for a Texture Coordinate node's Object output, the one output
    blender_face's skin detail reads (`scanned`, `grain_texture`, `spotted`)."""

    def __init__(self, tree):
        node = tree.nodes.new("ShaderNodeAttribute")
        node.attribute_name = REST
        self.outputs = {"Object": node.outputs["Vector"]}


def hands_skinned(shell, library):
    """The shell's hand material (HAND) given the library's skin (SKIN) over its own base colour: the finish's
    roughness, index, light under the surface, oil coat, scanned pores, mottle and spots (as blender_face's `grained`
    lays them, on the rest points), the map's roughness (a nail's glossier) scaling the finish's over HAND_ROUGHNESS.
    The number of hand materials made so (the `library`'s skin)."""
    record = blender_face.library_record(library, SKIN)
    if not record:
        raise FileNotFoundError(f"score_lib surface {SKIN} is not fetched under {library}")
    entry = sorted((pathlib.Path(library) / "surface" / SKIN).glob("*/surface.json"))[-1].parent
    rest = shell.data.attributes.new(REST, "FLOAT_VECTOR", "POINT")
    rest.data.foreach_set("vector", coordinates(shell.data).ravel())
    made = 0
    for material in {slot.material for slot in shell.material_slots if slot.material is not None
                     and slot.material.name.startswith(HAND)}:
        tree = material.node_tree
        principled = blender_face.principled_of(material)
        rough = principled.inputs["Roughness"]
        own = rough.links[0].from_socket if rough.is_linked else None
        for link in list(rough.links):
            tree.links.remove(link)
        rough.default_value = record["constants"]["roughness"]
        principled.inputs["IOR"].default_value = record["constants"]["ior"]
        blender_face.light_through(material, record["subsurface"])
        blender_face.coated(material, record["coat"])
        rest = RestCoordinates(tree)
        blender_face.scanned(tree, principled, record["detail"]["scan"], entry, rest)
        mottle = record["detail"]["mottle"]
        ramp = tree.nodes.new("ShaderNodeMapRange")
        ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = (0.45, 0.75)
        tree.links.new(blender_face.grain_texture(tree, mottle["spacing_m"], rest).outputs["Fac"], ramp.inputs["Value"])
        blender_face.toned(tree, principled.inputs["Base Color"], ramp.outputs["Result"], mottle["share"],
                           mottle["towards"])
        blender_face.spotted(tree, principled, record["detail"].get("spots", []), rest)
        if own is not None:
            share = blender_face.scaled_by(tree, own, 1.0 / HAND_ROUGHNESS)
            tree.links.new(blender_face.times(tree, rough.links[0].from_socket, share), rough)
        made += 1
    return made


def body_made(armature, shell, data):
    """The collision body under the clothes, skinned by its own weights, coloured by its points' strongest joints
    (UNDER) in the person's own jacket's and trousers' paint (cloth.under_colours; UNDER_COLOURS for a run without)."""
    weights = data["body_weights"]
    kinds = data["joint_names"][weights.argmax(1)]
    region_of = np.array([0 if kind in UNDER["trunk"] else 1 if kind in UNDER["legs"] else 2 for kind in kinds])
    face_region = np.array([np.bincount(region_of[face], minlength=3).argmax() for face in data["body_faces"]])
    drawn = face_region < 2
    mesh = bpy.data.meshes.new("under")
    mesh.from_pydata(to_blender(data["body_points"]).tolist(), [], data["body_faces"][drawn].tolist())
    body = bpy.data.objects.new("under", mesh)
    bpy.context.scene.collection.objects.link(body)
    body.parent = shell.parent
    body.matrix_world = shell.matrix_world.copy()
    for joint, name in enumerate(data["joint_names"]):
        group = body.vertex_groups.new(name=str(name))
        for number in np.flatnonzero(weights[:, joint] > 0.0):
            group.add([int(number)], float(weights[number, joint]), "REPLACE")
    modifier = body.modifiers.new("skin", "ARMATURE")
    modifier.object = armature
    for number, (region, colour) in enumerate(UNDER_COLOURS.items()):
        if "under_colours" in data:  # the person's own shirt and trousers (cloth.under_colours)
            colour = (*[float(value) for value in data["under_colours"][number]], 1.0)
        material = bpy.data.materials.new(f"under_{region}")
        material.use_nodes = True
        material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = colour
        material.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
        mesh.materials.append(material)
    mesh.polygons.foreach_set("material_index", face_region[drawn].astype(np.int32))
    mesh.shade_smooth()
    return body


def garments_made(shell, data):
    """{kind: (object, each Blender point's garment point)}; the skinned shell keeps the other kinds, and the faces
    cloth.py painted over wear their kind's paint (`painted_over`)."""
    print(f"faces painted over: {painted_over(shell, data)}", flush=True)
    kinds = face_kinds(shell, data)
    found = {}
    for kind in simulated_of(data):
        garment = split_off(shell, kinds, kind, kinds_of(data).index(kind))
        used = data[f"{kind}_used"]
        tree = tree_of(to_blender(data["shell_points"][used]))
        mapping = np.array([tree.find(Vector(point))[1] for point in coordinates(garment.data)])
        found[kind] = (garment, mapping)
    kept_only(shell, kinds, [kinds_of(data).index(kind) for kind in simulated_of(data)])
    return found


def posed(armature, action, seconds):
    """The armature at `seconds` into its clip."""
    scene = bpy.context.scene
    frame = action.frame_range[0] + seconds * scene.render.fps / scene.render.fps_base
    scene.frame_set(int(math.floor(frame)), subframe=frame - math.floor(frame))


def laid(garments, data, key, index):
    """Each garment's points set to the run's at `key` frame `index` (the run's points are in the glTF frame), each
    shaded by its own smooth normal as the run turns it (the shell's, as the skinned person is: the moved surface's
    own faces drew it lumpy)."""
    for kind, (garment, mapping) in garments.items():
        points = to_blender(data[f"{key}/{kind}"][index])[mapping]
        garment.data.vertices.foreach_set("co", points.ravel())
        garment.data.normals_split_custom_set_from_vertices(to_blender(data[f"{key}/{kind}_normal"][index])[mapping])
        garment.data.update()


def playing(armature, clip):
    action = next(action for action in bpy.data.actions if action.name.split("_")[0] == clip
                  or action.name.startswith(clip))
    armature.animation_data_create()
    armature.animation_data.action = action
    if hasattr(armature.animation_data, "action_slot") and action.slots:
        armature.animation_data.action_slot = action.slots[0]
    return action


def at(armature, action, garments, data, key, index, holder):
    """The person at the run's `key` frame `index`: posed, the cloth laid, hips over the turntable's middle."""
    posed(armature, action, float(data[f"{key}/time"][index]))
    if garments:
        laid(garments, data, key, index)
    holder.location = Vector((0.0, 0.0, 0.0))
    bpy.context.view_layer.update()
    hips = armature.matrix_world @ armature.pose.bones["Hips"].head
    holder.location = Vector((-hips.x, -hips.y, 0.0))
    bpy.context.view_layer.update()


def staged(scale):
    """The person under a holder (sized to her own height) on a turntable; (holder, turntable)."""
    scene = bpy.context.scene
    holder = bpy.data.objects.new("holder", None)
    turntable = bpy.data.objects.new("turntable", None)
    scene.collection.objects.link(holder)
    scene.collection.objects.link(turntable)
    for item in list(scene.objects):
        if item.parent is None and item not in (holder, turntable):
            item.parent = holder
    holder.parent = turntable
    holder.scale = (scale,) * 3
    return holder, turntable


def main():
    given = sys.argv[sys.argv.index("--") + 1:]
    _, glb, cloth_npz, library, out, mode, samples, size = given[:8]
    film_given = given[8:] if len(given) > 8 else None
    bpy.ops.wm.read_factory_settings(use_empty=True)
    data = dict(np.load(cloth_npz))
    armature, shell = imported(glb)
    garments = {}
    if mode == "cloth":
        garments = garments_made(shell, data)
        body_made(armature, shell, data)
    print(f"hand materials skinned: {hands_skinned(shell, library)}", flush=True)
    holder, turntable = staged(float(data["scale"]))
    scene = bpy.context.scene
    standing = playing(armature, "standing")
    at(armature, standing, garments, data, "standing/standing", 0, holder)
    items = [item for item in scene.objects if item.type == "MESH" and not item.hide_render]
    low, high = render.bounds(items)
    middle = Vector((0.0, 0.0, (low.z + high.z) / 2))
    high = Vector((0.0, 0.0, high.z))
    print(f"standing height {high.z - low.z:.3f} m", flush=True)
    exposure = render.place(library, middle, SETTING)
    render.film(scene, exposure)
    scene.view_settings.view_transform, scene.view_settings.look = VIEW
    render.on_card(scene)
    scene.cycles.samples = int(samples)
    scene.render.resolution_x, scene.render.resolution_y = int(size) * 2 // 3, int(size)
    scene.render.resolution_percentage = 100
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 8
    camera = render.camera_made(scene)
    render.framed(camera, middle, high, render.MARGIN, render.EYE_HEIGHT, render.STOPS["side"])
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    render.drawn(scene, turntable, 180.0, out, "standing_front")
    walking = playing(armature, "walking")
    for view, degrees in VIEWS:
        for point in ("left_ahead", "passing", "right_ahead"):
            at(armature, walking, garments, data, f"walking/{point}", 0, holder)
            render.drawn(scene, turntable, degrees, out, f"walk_{view}_{point}")
    at(armature, walking, garments, data, "walking/passing", 0, holder)
    render.drawn(scene, turntable, 0.0, out, "walk_back_passing")
    print("SHEET RENDER DONE", flush=True)
    if film_given:
        scene.cycles.samples = int(film_given[0])
        scene.render.resolution_x, scene.render.resolution_y = int(film_given[1]) * 2 // 3, int(film_given[1])
        film = out / "film"
        film.mkdir(exist_ok=True)
        for index in range(len(data["walking/film/time"])):
            at(armature, walking, garments, data, "walking/film", index, holder)
            turntable.rotation_euler = (0.0, 0.0, -math.radians(FILM_DEGREES))
            scene.render.filepath = str(film / f"{index:03d}.png")
            bpy.ops.render.render(write_still=True)
        print("FILM RENDER DONE", flush=True)


if __name__ == "__main__":
    main()
