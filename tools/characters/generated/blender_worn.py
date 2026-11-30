"""Inside Blender: a generated person's ready-made garments (worn.py, #223 foundation step 2e) drawn on him for
blender_body.py: each garment's full-detail TRELLIS.2 model (its walls, pockets, flaps, buttons, collar and hood, in its
own paint toned to the photo) bound by Blender's surface deform to its sim mesh as carried, and the sim mesh laid at the
Newton run's cloth at every drawn frame (blender_cloth.at's `garments`, hidden from the render), so the model follows
the fit and the run with all its detail. The fabric: the model's paint, the library fabric's thread-level normal over
it on a metric texture place (the atlas' own places scaled by the model's texel size), and a nap's sheen tinted by
the cloth's own colour (#223 step 2b: a white sheen washed the olive flannel to grey clay).

<garment folder> holds worn.json ([{"name", "render": its model in the body's frame (glb), "sim0": the sim mesh as
carried (npz; every face of the model is drawn; a shoe instead names "skin", shoes.py's skin weights, and rides the
armature), optionally "hide_body" (npz `points`: the body's skin in the shoes, left undrawn), "paint": its toned
paint (png), "fabric": a fabric folder (colour.png, normal.png, orm.png, surface.json with `tile_m`),
"metres_per_uv": the atlas' metres a texture unit, "sheen"}], innermost first) and
frames.npz (as blender_garment.py's: `<key>/time`, `<key>/<name>` the sim mesh's points, `<key>/<name>_normal`,
`arms_out_deg`).
"""
import json
import pathlib

import bpy
import numpy as np

from blender_garment import NAP_SHEEN_ROUGHNESS, arms_out, image_node, to_blender  # noqa: F401 (arms_out: blender_body)

ROUGHNESS = 0.85  # brushed cotton and fleece: no gloss but the sheen
WEAVE_STRENGTH = 0.6  # the fabric tile's normal over the model's own relief
HIDE_REACH_M = 0.002  # a body point this near one of a shoe's hidden skin points (worn.py's hide_body) is it


def sim_object(name, points, faces, frame_of):
    """The sim mesh as an object hidden from the render, laid in `frame_of`'s frame."""
    mesh = bpy.data.meshes.new(f"{name}_sim")
    mesh.from_pydata(to_blender(points).tolist(), [], np.asarray(faces).tolist())
    mesh.update()
    item = bpy.data.objects.new(f"{name}_sim", mesh)
    bpy.context.scene.collection.objects.link(item)
    framed(item, frame_of)
    item.hide_render = True
    return item


def framed(item, frame_of):
    """`item` laid in the frame of `frame_of` (the body's skinned mesh: the run's points are in its frame)."""
    item.parent = frame_of.parent
    item.matrix_parent_inverse = frame_of.matrix_parent_inverse.copy()
    item.matrix_basis = frame_of.matrix_basis.copy()


def render_object(name, path):
    """The garment model imported (glTF, y up to Blender's z up in its points), joined into one object."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    made = [item for item in bpy.data.objects if item not in before]
    meshes = [item for item in made if item.type == "MESH"]
    for item in meshes:  # its points as the file has them, with no node turn left over
        item.data.transform(item.matrix_world)
        item.parent = None
        item.matrix_world = item.matrix_world.Identity(4)
    for item in made:
        if item.type != "MESH":
            bpy.data.objects.remove(item)
    if len(meshes) > 1:
        with bpy.context.temp_override(active_object=meshes[0], selected_editable_objects=meshes):
            bpy.ops.object.join()
    meshes[0].name = name
    return meshes[0]


def fabric_places(item, metres_per_uv, tile_m):
    """A `fabric` texture place: the atlas' own places scaled so one unit is one fabric tile."""
    atlas = item.data.uv_layers[0]
    values = np.zeros(len(atlas.data) * 2)
    atlas.data.foreach_get("uv", values)
    fabric = item.data.uv_layers.new(name="fabric")
    fabric.data.foreach_set("uv", values * metres_per_uv / tile_m)
    atlas.name = "atlas"


def material_of(folder, wanted):
    """The model's paint (toned) as base colour, its sheen tinted by it, the fabric tile's normal and roughness."""
    fabric = folder / wanted["fabric"]
    material = bpy.data.materials.new(wanted["name"])
    material.use_nodes = True
    tree = material.node_tree
    principled = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    paint = image_node(tree, folder / wanted["paint"], "atlas", "sRGB")
    tree.links.new(paint.outputs["Color"], principled.inputs["Base Color"])
    principled.inputs["Metallic"].default_value = 0.0
    orm = image_node(tree, fabric / "orm.png", "fabric", "Non-Color")
    split = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(orm.outputs["Color"], split.inputs["Color"])
    rough = tree.nodes.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = ROUGHNESS - 0.1, 1.0
    tree.links.new(split.outputs["Green"], rough.inputs["Value"])
    tree.links.new(rough.outputs["Result"], principled.inputs["Roughness"])
    normal_image = image_node(tree, fabric / "normal.png", "fabric", "Non-Color")
    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "fabric"
    normal.inputs["Strength"].default_value = WEAVE_STRENGTH
    tree.links.new(normal_image.outputs["Color"], normal.inputs["Color"])
    tree.links.new(normal.outputs["Normal"], principled.inputs["Normal"])
    principled.inputs["Sheen Weight"].default_value = float(wanted["sheen"])
    tree.links.new(paint.outputs["Color"], principled.inputs["Sheen Tint"])
    principled.inputs["Sheen Roughness"].default_value = NAP_SHEEN_ROUGHNESS
    return material


def body_hidden(skinned, points):
    """The body's faces whose every point lies within HIDE_REACH_M of `points` (the bind's skin under the shoes'
    tops, glTF's frame: shoes.py) taken off, so no foot shows through a shoe: the number taken."""
    import bmesh
    from mathutils import kdtree
    places = to_blender(points)
    tree = kdtree.KDTree(len(places))
    for index, place in enumerate(places):
        tree.insert(place, index)
    tree.balance()
    mesh = bmesh.new()
    mesh.from_mesh(skinned.data)
    under = [tree.find(vertex.co)[2] < HIDE_REACH_M for vertex in mesh.verts]
    gone = [face for face in mesh.faces if all(under[vertex.index] for vertex in face.verts)]
    bmesh.ops.delete(mesh, geom=gone, context="FACES_ONLY")
    mesh.to_mesh(skinned.data)
    mesh.free()
    return len(gone)


def body_mesh(armature):
    """The body's skinned mesh under the armature: its `work` mesh (body.glb also holds the head's `far` copy), else
    its largest."""
    meshes = [child for child in armature.children if child.type == "MESH"]
    named = [child for child in meshes if child.name.startswith("work") or child.data.name.startswith("work")]
    return named[0] if named else max(meshes, key=lambda child: len(child.data.vertices))


def skinned_to(render, armature, skin):
    """`render` (a shoe at the bind) skinned to the body's armature by `skin` (shoes.py's npz: each point's joints and
    shares, read off the nearest of its `points`), so it moves with the foot and bends with the toes."""
    import bmesh
    from mathutils import kdtree
    names = [str(name) for name in skin["names"]]
    used = np.unique(skin["joints"])
    group_of = {int(joint): render.vertex_groups.new(name=names[int(joint)]).index for joint in used}
    places = to_blender(skin["points"])
    tree = kdtree.KDTree(len(places))
    for index, place in enumerate(places):
        tree.insert(place, index)
    tree.balance()
    nearest = np.array([tree.find(vertex.co)[1] for vertex in render.data.vertices])
    joints, shares = skin["joints"][nearest], skin["shares"][nearest]
    mesh = bmesh.new()  # the deform layer set point by point: the vertex groups' API took minutes over 300k points
    mesh.from_mesh(render.data)
    layer = mesh.verts.layers.deform.verify()
    for vertex, own_joints, own_shares in zip(mesh.verts, joints.tolist(), shares.tolist()):
        weights = vertex[layer]
        for joint, share in zip(own_joints, own_shares):
            if share > 0.0:
                weights[group_of[joint]] = share
    mesh.to_mesh(render.data)
    mesh.free()
    groups = group_of
    modifier = render.modifiers.new("skin", "ARMATURE")
    modifier.object = armature
    modifier.use_vertex_groups = True
    return len(groups)


def shoe_made(folder, wanted, armature, body):
    """A shoe (worn.json's entry with `skin`): its model at the bind in the body's frame, its paint and fabric, skinned
    to the body's armature."""
    render = render_object(wanted["name"], folder / wanted["render"])
    framed(render, body)
    tile = float(json.loads((folder / wanted["fabric"] / "surface.json").read_text())["tile_m"])
    fabric_places(render, float(wanted["metres_per_uv"]), tile)
    render.data.materials.clear()
    render.data.materials.append(material_of(folder, wanted))
    render.data.polygons.foreach_set("use_smooth", [True] * len(render.data.polygons))
    joints = skinned_to(render, armature, np.load(folder / wanted["skin"]))
    print(f"{wanted['name']}: {len(render.data.vertices)} drawn points skinned to {joints} joints", flush=True)


def bound(render, sim):
    """`render` bound to `sim` (as it stands now) by surface deform."""
    modifier = render.modifiers.new("cloth", "SURFACE_DEFORM")
    modifier.target = sim
    with bpy.context.temp_override(object=render, active_object=render, modifier=modifier):
        bpy.ops.object.surfacedeform_bind(modifier=modifier.name)
    if not modifier.is_bound:
        raise RuntimeError(f"{render.name}: surface deform did not bind to {sim.name}")


def made(folder, armature):
    """The garments (blender_garment.made's shape): ({name: (sim object, each Blender point's run point)}, frames
    dict). Each render model is bound to its sim mesh as carried, then the sim mesh is laid at the run's frames."""
    folder = pathlib.Path(folder)
    frames = dict(np.load(folder / "frames.npz"))
    skinned = next(child for child in armature.children if child.type == "MESH")
    made_here, hidden_done = {}, set()
    for wanted in json.loads((folder / "worn.json").read_text()):
        name = wanted["name"]
        if wanted.get("hide_body") and wanted["hide_body"] not in hidden_done:  # the feet in the shoes
            hidden_done.add(wanted["hide_body"])
            print(f"body: {body_hidden(body_mesh(armature), np.load(folder / wanted['hide_body'])['points'])} faces "
                  f"in the shoes left undrawn", flush=True)
        if "skin" in wanted:  # a shoe: skinned, no cloth
            shoe_made(folder, wanted, armature, body_mesh(armature))
            continue
        carried = np.load(folder / wanted["sim0"])
        sim = sim_object(name, carried["points"], carried["faces"], skinned)
        render = render_object(name, folder / wanted["render"])
        framed(render, skinned)
        tile = float(json.loads((folder / wanted["fabric"] / "surface.json").read_text())["tile_m"])
        fabric_places(render, float(wanted["metres_per_uv"]), tile)
        render.data.materials.clear()
        render.data.materials.append(material_of(folder, wanted))
        render.data.polygons.foreach_set("use_smooth", [True] * len(render.data.polygons))
        bpy.context.view_layer.update()
        bound(render, sim)
        print(f"{name}: {len(render.data.vertices)} drawn points bound to {len(sim.data.vertices)} cloth points",
              flush=True)
        made_here[name] = (sim, np.arange(len(carried["points"])))
    return made_here, {key: list(value) for key, value in frames.items()}
