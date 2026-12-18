"""Inside Blender: a generated person's ready-made garments (worn.py, #223 foundation step 2e) drawn on him for
blender_body.py: each garment's full-detail TRELLIS.2 model (its walls, pockets, flaps, buttons, collar and hood, in its
own paint toned to the photo) moved at every drawn frame by its own skinning from its fitted rest plus the Newton
run's cloth offset off its skinned place, smoothed over the sim mesh (`followed`; worn.drawing_of: Blender's surface
deform drew the model in spikes, shards and poles, #223 step 2h). The fabric: the model's paint, the library fabric's
thread-level normal over it on a metric texture place (the atlas' own places scaled by the model's texel size), and a
nap's sheen tinted by the cloth's own colour (#223 step 2b: a white sheen washed the olive flannel to grey clay).

<garment folder> holds worn.json ([{"name", "render": its model in the body's frame (glb), "drawing": its drawing
(worn.drawing_written's npz; a shoe instead names "skin", shoes.py's skin weights, and rides the armature),
optionally "hide_body" (npz `points`: the body's skin in the shoes, left undrawn), "paint": its toned
paint (png), "fabric": a fabric folder (colour.png, normal.png, orm.png, surface.json with `tile_m`),
"metres_per_uv": the atlas' metres a texture unit, "sheen"}, or with "sheet" ({"thickness_m", "colour"},
worn.sheet_folder's; #223 foundation step 3) the run's own sheet drawn in place of the model, its "drawing" the sim's
keys alone (`sheet_made`); a pattern route's sheet (worn.pattern_folder's, #223 wire58) also carries its panels' flat
places (`fabric_flat_m`) and wears the library fabric on them, its "colour" null for the tile's own, and may name
"marks" ({"drawing": <name>_marks.npz, "surfaces": [mark folders], optionally "dyed": {folder: linear rgb}}: its
construction marks, `marks_made`) and "loft" ({"drawing": <name>_loft.npz}: drawn lofted, `loft_made`)], innermost
first) and
frames.npz (as blender_garment.py's: `<key>/time`, `<key>/skinning` the joints' moves from the bind as drawn and
`<key>/cloth_skinning` as the run had them, `<key>/<name>` the sim mesh's points, `arms_out_deg`, `legs_out_deg`).
"""
import json
import pathlib

import bpy
import numpy as np

from blender_garment import NAP_SHEEN_ROUGHNESS, arms_out, image_node, to_blender  # noqa: F401 (arms_out: blender_body)

ROUGHNESS = 0.85  # brushed cotton and fleece: no gloss but the sheen
WEAVE_STRENGTH = 0.6  # the fabric tile's normal over the model's own relief
PAINT_BUMP_M = 0.004  # a fabric naming `paint_bump`: its paint's light to dark drawn as this much relief
HIDE_REACH_M = 0.002  # a body point this near one of a garment's or shoe's hidden skin points (worn.py's) is it
SHEET_LEVELS = 1  # a sheet's subdivision (#223 foundation step 3: the run's 12 mm faces drawn smooth)
SHEET_BACK_SHADE = 0.8  # the back of the fabric drawn this share of its front's colour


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


def linear_mean(image):
    """An 8-bit sRGB image's mean grey in linear light, as the shader's RGB to BW reads it (`pixels` holds the
    encoded values)."""
    encoded = np.asarray(image.pixels[:], np.float32).reshape(-1, 4)[:, :3]
    linear = np.where(encoded <= 0.04045, encoded / 12.92, ((encoded + 0.055) / 1.055) ** 2.4)
    return float((linear @ np.array([0.2126, 0.7152, 0.0722])).mean())


def fibres_laid(tree, paint, fabric, share):
    """The paint times the fabric tile's own light and dark (its grey over its mean), `share` of it: a fabric naming
    `colour_mix` (#223 wdress2: a melton coat drawn in its smooth paint alone read as clay; its tile's fibre
    heather is the wool's): the colour socket."""
    weave = image_node(tree, fabric / "colour.png", "fabric", "sRGB")
    grey = tree.nodes.new("ShaderNodeRGBToBW")
    tree.links.new(weave.outputs["Color"], grey.inputs["Color"])
    scaled = tree.nodes.new("ShaderNodeMapRange")  # 1 + share * (grey / mean - 1)
    mean = linear_mean(weave.image)
    scaled.inputs["From Min"].default_value, scaled.inputs["From Max"].default_value = 0.0, mean
    scaled.inputs["To Min"].default_value, scaled.inputs["To Max"].default_value = 1.0 - share, 1.0
    scaled.clamp = False
    tree.links.new(grey.outputs["Val"], scaled.inputs["Value"])
    multiply = tree.nodes.new("ShaderNodeMix")
    multiply.data_type, multiply.blend_type = "RGBA", "MULTIPLY"
    multiply.inputs["Factor"].default_value = 1.0
    sockets = [socket for socket in multiply.inputs if socket.type == "RGBA"]
    tree.links.new(paint.outputs["Color"], sockets[0])
    tree.links.new(scaled.outputs["Result"], sockets[1])
    return next(socket for socket in multiply.outputs if socket.type == "RGBA")


def material_of(folder, wanted):
    """The model's paint (toned) as base colour (times the tile's fibres for a fabric naming `colour_mix`,
    `fibres_laid`), its sheen tinted by it, the fabric tile's normal and roughness."""
    fabric = folder / wanted["fabric"]
    material = bpy.data.materials.new(wanted["name"])
    material.use_nodes = True
    tree = material.node_tree
    principled = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    paint = image_node(tree, folder / wanted["paint"], "atlas", "sRGB")
    surface = json.loads((fabric / "surface.json").read_text()) if (fabric / "surface.json").exists() else {}
    colour = fibres_laid(tree, paint, fabric, float(surface["colour_mix"])) if surface.get("colour_mix") else \
        paint.outputs["Color"]
    tree.links.new(colour, principled.inputs["Base Color"])
    principled.inputs["Metallic"].default_value = 0.0
    orm = image_node(tree, fabric / "orm.png", "fabric", "Non-Color")
    split = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(orm.outputs["Color"], split.inputs["Color"])
    rough = tree.nodes.new("ShaderNodeMapRange")  # a glossy fabric (a puffer's shell, a shoe's leather) names its own
    low, high = surface.get("roughness_range", (ROUGHNESS - 0.1, 1.0))
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = low, high
    tree.links.new(split.outputs["Green"], rough.inputs["Value"])
    tree.links.new(rough.outputs["Result"], principled.inputs["Roughness"])
    normal_image = image_node(tree, fabric / "normal.png", "fabric", "Non-Color")
    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "fabric"
    normal.inputs["Strength"].default_value = WEAVE_STRENGTH
    tree.links.new(normal_image.outputs["Color"], normal.inputs["Color"])
    if surface.get("paint_bump"):  # the garment's own relief (a scarf's cables, a puffer's channels) off its paint
        bump = tree.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = float(surface["paint_bump"])
        bump.inputs["Distance"].default_value = PAINT_BUMP_M
        tree.links.new(paint.outputs["Color"], bump.inputs["Height"])
        tree.links.new(normal.outputs["Normal"], bump.inputs["Normal"])
        tree.links.new(bump.outputs["Normal"], principled.inputs["Normal"])
    else:
        tree.links.new(normal.outputs["Normal"], principled.inputs["Normal"])
    principled.inputs["Sheen Weight"].default_value = float(wanted["sheen"])
    tree.links.new(colour, principled.inputs["Sheen Tint"])
    principled.inputs["Sheen Roughness"].default_value = NAP_SHEEN_ROUGHNESS
    return material


def body_hidden(skinned, points):
    """The body's faces whose every point lies within HIDE_REACH_M of `points` (the bind's skin under the shoes'
    tops, shoes.py, or under a garment away from its rims, worn.skin_covered; glTF's frame) taken off, so no skin
    shows through a shoe or a garment: the number taken."""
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


def followed_by(render, drawing):
    """`render`'s drawing (worn.drawing_written's npz) in Blender's point order: each Blender point is the file's
    point at its place (the importer may reorder or split them)."""
    from mathutils import kdtree
    places = to_blender(drawing["points"])
    tree = kdtree.KDTree(len(places))
    for index, place in enumerate(places):
        tree.insert(place, index)
    tree.balance()
    order = np.array([tree.find(vertex.co)[1] for vertex in render.data.vertices])
    edges = np.concatenate([drawing["sim_faces"][:, pair] for pair in ([0, 1], [1, 2], [2, 0])])
    follower = {"render": render, "rest": drawing["rest"][order].astype(np.float64),
                "weights": drawing["weights"][order], "corners": drawing["corners"][order],
                "shares": drawing["shares"][order], "sim_rest": drawing["sim_rest"].astype(np.float64),
                "sim_weights": drawing["sim_weights"], "edges": np.concatenate([edges, edges[:, ::-1]]),
                "rounds": int(drawing["rounds"])}
    if "more_outer" in drawing.files:  # under garments further out too (the farther first, the next one last)
        follower["more"] = [(str(name), drawing[f"more{number}_corners"], drawing[f"more{number}_shares"],
                             drawing[f"more{number}_share"][:, None])
                            for number, name in enumerate(drawing["more_outer"])]
    if "outer" in drawing.files:  # under another garment: its offset taken where the two lie close
        follower.update(outer=str(drawing["outer"]), outer_corners=drawing["outer_corners"],
                        outer_shares=drawing["outer_shares"], outer_share=drawing["outer_share"][:, None])
    return follower


def sheet_object(name, drawing):
    """The run's own sheet (worn.sheet_folder's npz: its fitted sim points and faces) as a mesh."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(to_blender(drawing["sim_rest"]).tolist(), [], drawing["sim_faces"].tolist())
    mesh.update()
    item = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(item)
    return item


def sheet_fabric_places(item, flat_m, tile_m):
    """A `fabric` texture place on the sheet's face corners: each corner's flat place on its panel (`flat_m`, faces
    x 3 x 2, metres; a pattern route's sheet, worn.pattern_sheet) over the fabric's tile, so the tile lies on the
    panel's grain at its real size."""
    layer = item.data.uv_layers.new(name="fabric")
    layer.data.foreach_set("uv", (np.asarray(flat_m, np.float64).reshape(-1, 2) / tile_m).ravel())


def sheet_fabric_material(name, fabric, colour, sheen, shade):
    """The library fabric on a sheet (a pattern route's): the tile's own colour, or for a grey fabric (its colour
    the garment's own) `colour` (linear RGB) times the tile's light and dark (`fibres_laid`), times `shade` (the
    back's), its sheen tinted by it, the tile's normal and roughness (a glossy fabric's own `roughness_range`)."""
    surface = json.loads((fabric / "surface.json").read_text())
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    tree = material.node_tree
    principled = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    if colour is None:
        base = image_node(tree, fabric / "colour.png", "fabric", "sRGB").outputs["Color"]
    else:
        flat = tree.nodes.new("ShaderNodeRGB")
        flat.outputs["Color"].default_value = (*colour, 1.0)
        base = fibres_laid(tree, flat, fabric, 1.0)
    shaded = tree.nodes.new("ShaderNodeMix")
    shaded.data_type, shaded.blend_type = "RGBA", "MULTIPLY"
    shaded.inputs["Factor"].default_value = 1.0
    sockets = [socket for socket in shaded.inputs if socket.type == "RGBA"]
    tree.links.new(base, sockets[0])
    sockets[1].default_value = (shade, shade, shade, 1.0)
    colour_socket = next(socket for socket in shaded.outputs if socket.type == "RGBA")
    tree.links.new(colour_socket, principled.inputs["Base Color"])
    principled.inputs["Metallic"].default_value = 0.0
    orm = image_node(tree, fabric / "orm.png", "fabric", "Non-Color")
    split = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(orm.outputs["Color"], split.inputs["Color"])
    rough = tree.nodes.new("ShaderNodeMapRange")
    low, high = surface.get("roughness_range", (ROUGHNESS - 0.1, 1.0))
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = low, high
    tree.links.new(split.outputs["Green"], rough.inputs["Value"])
    tree.links.new(rough.outputs["Result"], principled.inputs["Roughness"])
    normal_image = image_node(tree, fabric / "normal.png", "fabric", "Non-Color")
    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "fabric"
    normal.inputs["Strength"].default_value = WEAVE_STRENGTH
    tree.links.new(normal_image.outputs["Color"], normal.inputs["Color"])
    tree.links.new(normal.outputs["Normal"], principled.inputs["Normal"])
    principled.inputs["Sheen Weight"].default_value = sheen
    tree.links.new(colour_socket, principled.inputs["Sheen Tint"])
    principled.inputs["Sheen Roughness"].default_value = NAP_SHEEN_ROUGHNESS
    return material


def sheet_material(name, colour, sheen, rough):
    """A flat fabric: `colour` (linear RGB), its nap's sheen tinted by it, `rough` its roughness."""
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    principled = next(node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    principled.inputs["Base Color"].default_value = (*colour, 1.0)
    principled.inputs["Roughness"].default_value = rough
    principled.inputs["Metallic"].default_value = 0.0
    principled.inputs["Sheen Weight"].default_value = sheen
    principled.inputs["Sheen Tint"].default_value = (*colour, 1.0)
    principled.inputs["Sheen Roughness"].default_value = NAP_SHEEN_ROUGHNESS
    return material


def pattern_fabric(item, wanted, fabric, surface, flat_m):
    """A pattern route's sheet in its library fabric (`sheet_fabric_material`) on its corners' flat places
    (`flat_m`): its face's material first, its back's second."""
    sheet_fabric_places(item, flat_m, float(surface["tile_m"]))
    colour = None if wanted["sheet"]["colour"] is None else [float(value) for value in wanted["sheet"]["colour"]]
    for suffix, shade in (("", 1.0), ("_back", SHEET_BACK_SHADE)):
        item.data.materials.append(sheet_fabric_material(f"{wanted['name']}{suffix}", fabric, colour,
                                                         float(wanted["sheen"]), shade))


def loft_made(folder, wanted, frame_of):
    """A quilted garment's lofted sheet (worn.json's `loft`, worn.quilted_sheet: its outer wall standing its loft out
    between the stitch lines, its inner wall and rim already built, so no solidify) in its library fabric, subdivided
    once to its refined points, never to the limit surface (#223 wire61: the limit surface's patch tables on its
    276,624 triangles, all of them irregular faces to OpenSubdiv, took Blender to 33.4 GB and the kernel killed the
    render; an 81,920-triangle sphere alone took 8.2 GB under it, 0.5 GB without), laid at its points each frame
    (frames.npz's `<key>/<name>_loft`): its follower."""
    drawing = np.load(folder / wanted["loft"]["drawing"])
    faces = np.asarray(drawing["faces"])
    name = wanted["name"]  # the garment's own name: the photo twin reads its region by it
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(np.zeros((int(faces.max()) + 1, 3)).tolist(), [], faces.tolist())
    mesh.update()
    item = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(item)
    framed(item, frame_of)
    fabric = folder / wanted["fabric"]
    pattern_fabric(item, wanted, fabric, json.loads((fabric / "surface.json").read_text()), drawing["flat_m"])
    mesh.polygons.foreach_set("material_index", np.asarray(drawing["material"], np.int32))
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    smooth = item.modifiers.new("subdivided", "SUBSURF")
    smooth.levels = smooth.render_levels = SHEET_LEVELS
    smooth.use_limit_surface = False
    print(f"{name}: drawn lofted, {len(faces)} triangles", flush=True)
    return {"render": item, "sheet": True}


def sheet_made(folder, wanted, frame_of):
    """A garment drawn as the run's own sheet (worn.json's `sheet`; #223 foundation step 3): solidified about its
    middle (offset 0) at the fabric's thickness with its rim closed, then subdivided as one closed cloth, its back on
    its own back-of-fabric material, laid at the run's points each frame (`followed`): its follower. Solidified after
    the subdivision (#223 wire59, a's puffer), the subdivided triangles' normals swung from point to point along an
    open edge (its points sit in 3 and 4 triangles in turn) and the rim offset along them drew a sawtooth one sim
    edge long down her open front and hem; uncreased and subdivided after, the rim rounds over the cloth's thickness
    (an open edge creased drew the teeth again). The rim is not bevelled: a 0.4 mm
    bevel at edges turning past 60 degrees caught the sim's sharp folds too, opened 0.7 m of the hoodie's and 1.9 m of
    the jacket's surface and doubled the crossings the drawing added (the hoodie man, standing)."""
    drawing = np.load(folder / wanted["drawing"])
    sheet = wanted["sheet"]
    item = sheet_object(wanted["name"], drawing)
    framed(item, frame_of)
    fabric = folder / wanted["fabric"]
    surface = json.loads((fabric / "surface.json").read_text())
    sheen = float(wanted["sheen"])
    if "fabric_flat_m" in drawing.files:  # a pattern route's sheet: the library fabric on its panels' flat places
        pattern_fabric(item, wanted, fabric, surface, drawing["fabric_flat_m"])
    else:
        rough = float(np.mean(surface.get("roughness_range", (ROUGHNESS - 0.1, 1.0))))
        colour = np.asarray(sheet["colour"], float)
        item.data.materials.append(sheet_material(wanted["name"], colour, sheen, rough))
        item.data.materials.append(sheet_material(f"{wanted['name']}_back", colour * SHEET_BACK_SHADE, sheen, rough))
    item.data.polygons.foreach_set("use_smooth", [True] * len(item.data.polygons))
    solid = item.modifiers.new("solid", "SOLIDIFY")  # on the run's own faces, then subdivided as one closed cloth
    solid.thickness, solid.offset = float(sheet["thickness_m"]), 0.0
    solid.use_rim, solid.use_even_offset = True, False
    solid.material_offset, solid.material_offset_rim = 1, 0  # the inner wall the back, the rim the front
    smooth = item.modifiers.new("subdivided", "SUBSURF")
    smooth.levels = smooth.render_levels = SHEET_LEVELS
    edges = np.concatenate([drawing["sim_faces"][:, pair] for pair in ([0, 1], [1, 2], [2, 0])])
    follower = {"render": item, "sheet": True, "sim_rest": drawing["sim_rest"].astype(np.float64),
                "sim_weights": drawing["sim_weights"], "edges": np.concatenate([edges, edges[:, ::-1]]),
                "rounds": int(drawing["rounds"])}
    print(f"{wanted['name']}: drawn as its run's sheet, {len(follower['sim_rest'])} points, "
          f"{sheet['thickness_m'] * 1000:.1f} mm", flush=True)
    return follower


def mark_material(folder, dye=None):
    """A score_lib decal (fabrics.py's mark: decal.png's colour and coverage, normal.png's thread relief, its
    material.usda's roughness and metallic) on the `st` uv, uncovered where its coverage is 0, its colour times `dye`
    when given (a zip dyed to its garment); a strip repeats along its line, a patch is drawn once."""
    import re
    usda = (folder / "material.usda").read_text()
    material = bpy.data.materials.new(folder.name)
    material.use_nodes = True
    tree = material.node_tree
    principled = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    decal = image_node(tree, folder / "decal.png", "st", "sRGB")
    strip = json.loads((folder / "surface.json").read_text()).get("form") == "strip"
    decal.extension = "REPEAT" if strip else "CLIP"
    colour = decal.outputs["Color"]
    if dye is not None:
        dyed = tree.nodes.new("ShaderNodeMix")
        dyed.data_type, dyed.blend_type = "RGBA", "MULTIPLY"
        dyed.inputs["Factor"].default_value = 1.0
        sockets = [socket for socket in dyed.inputs if socket.type == "RGBA"]
        tree.links.new(colour, sockets[0])
        sockets[1].default_value = (*dye, 1.0)
        colour = next(socket for socket in dyed.outputs if socket.type == "RGBA")
    tree.links.new(colour, principled.inputs["Base Color"])
    tree.links.new(decal.outputs["Alpha"], principled.inputs["Alpha"])
    for name in ("roughness", "metallic"):
        found = re.search(rf"float inputs:{name} = ([0-9.]+)", usda)
        principled.inputs[name.capitalize()].default_value = float(found.group(1)) if found else 0.0
    relief = image_node(tree, folder / "normal.png", "st", "Non-Color")
    relief.extension = decal.extension
    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "st"
    tree.links.new(relief.outputs["Color"], normal.inputs["Color"])
    tree.links.new(normal.outputs["Normal"], principled.inputs["Normal"])
    return material


def marks_made(folder, wanted, frame_of):
    """A pattern route's garment's construction marks (worn.pattern_marks: worn.json's `marks`) as one mesh of
    library decals, laid at the marks' points each frame (frames.npz's `<key>/<name>_marks`): its follower."""
    marks = wanted["marks"]
    drawing = np.load(folder / marks["drawing"])
    faces = np.asarray(drawing["faces"])
    name = f"{wanted['name']}_marks"
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(np.zeros((int(faces.max()) + 1, 3)).tolist(), [], faces.tolist())
    mesh.update()
    mesh.uv_layers.new(name="st").data.foreach_set("uv", np.asarray(drawing["st"], np.float64).ravel())
    for surface in marks["surfaces"]:
        mesh.materials.append(mark_material(folder / surface, marks.get("dyed", {}).get(surface)))
    mesh.polygons.foreach_set("material_index", np.asarray(drawing["finish"], np.int32))
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    item = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(item)
    framed(item, frame_of)
    print(f"{name}: {len(faces)} triangles of {len(marks['surfaces'])} library marks", flush=True)
    return {"render": item, "sheet": True}


def skinned_by(points, weights, skinning):
    """`points` (glTF's frame) moved by linear blend skinning: `weights` (points x joints) over each joint's move from
    the bind (`skinning`, joints x 4 x 4)."""
    blended = (weights @ skinning[:, :3, :].reshape(len(skinning), 12)).reshape(-1, 3, 4)
    return np.einsum("pab,pb->pa", blended[:, :, :3], points) + blended[:, :, 3]


def smoothed_over(values, edges, count, rounds):
    """`values` (points x 3) averaged over the sim mesh's neighbours (`edges` both ways) `rounds` times, each round
    half its own and half its neighbours' mean."""
    degree = np.maximum(np.bincount(edges[:, 0], minlength=count), 1)[:, None]
    for _ in range(rounds):
        mean = np.stack([np.bincount(edges[:, 0], weights=values[edges[:, 1], axis], minlength=count)
                         for axis in range(3)], axis=1) / degree
        values = 0.5 * values + 0.5 * mean
    return values


def cloth_offsets(followers, cloths, skinning):
    """Each garment's cloth offset off its skinned place (sim points x 3, glTF's frame) at a frame whose joints moved
    by `skinning` in the run, its sim points `cloths[name]`: smoothed over its sim mesh, and where it lies under another garment
    (`outer`) taking that one's offset by its share (outermost first)."""
    offsets = {}
    for name in reversed(list(followers)):
        follower = followers[name]
        sim_rest = follower["sim_rest"]
        offset = np.asarray(cloths[name], np.float64) - skinned_by(sim_rest, follower["sim_weights"], skinning)
        offset = smoothed_over(offset, follower["edges"], len(sim_rest), follower["rounds"])
        for outer_name, corners, shares, share in follower.get("more", ()):
            if outer_name in offsets:
                outer = np.einsum("pk,pka->pa", shares, offsets[outer_name][corners])
                offset = offset + share * (outer - offset)
        if follower.get("outer") in offsets:
            over = offsets[follower["outer"]][follower["outer_corners"]]
            outer = np.einsum("pk,pka->pa", follower["outer_shares"], over)
            offset = offset + follower["outer_share"] * (outer - offset)
        offsets[name] = offset
    return offsets


def drawn_points(follower, offset, skinning):
    """A garment's drawn points (glTF's frame) at a frame whose joints moved by `skinning`: each point's own skinning
    of its fitted rest plus its cloth's `offset` (`cloth_offsets`) carried to the point by its place on the sim."""
    carried = np.einsum("pk,pka->pa", follower["shares"], offset[follower["corners"]])
    return skinned_by(follower["rest"], follower["weights"], skinning) + carried


FOLLOWERS = {}


def followed(data, key, index):
    """Every garment drawn at `key` frame `index` (blender_body's `at`, after the person is posed)."""
    skinning = np.asarray(data[f"{key}/skinning"][index], np.float64)
    cloths = {name: follower for name, follower in FOLLOWERS.items() if "sim_rest" in follower}  # not the marks
    offsets = cloth_offsets(cloths, {name: data[f"{key}/{name}"][index] for name in cloths},
                            np.asarray(data[f"{key}/cloth_skinning"][index], np.float64))
    for name, follower in FOLLOWERS.items():
        points = to_blender(data[f"{key}/{name}"][index] if follower.get("sheet") else
                            drawn_points(follower, offsets[name], skinning))
        follower["render"].data.vertices.foreach_set("co", points.astype(np.float32).ravel())
        follower["render"].data.update()


def made(folder, armature):
    """The garments drawn by `followed` (FOLLOWERS) and blender_garment.made's shape for blender_body: ({} (no sim
    mesh is laid), frames dict)."""
    folder = pathlib.Path(folder)
    frames = dict(np.load(folder / "frames.npz"))
    skinned = next(child for child in armature.children if child.type == "MESH")
    hidden_done = set()
    for wanted in json.loads((folder / "worn.json").read_text()):
        name = wanted["name"]
        if wanted.get("hide_body") and wanted["hide_body"] not in hidden_done:  # the skin under it
            hidden_done.add(wanted["hide_body"])
            print(f"body: {body_hidden(body_mesh(armature), np.load(folder / wanted['hide_body'])['points'])} faces "
                  f"under {name} left undrawn", flush=True)
        if "skin" in wanted:  # a shoe: skinned, no cloth
            shoe_made(folder, wanted, armature, body_mesh(armature))
            continue
        if "loft" in wanted:  # a quilted pattern sheet: drawn lofted in place of its plain sheet
            FOLLOWERS[f"{name}_loft"] = loft_made(folder, wanted, skinned)
        elif "sheet" in wanted:  # the run's own sheet, no model
            FOLLOWERS[name] = sheet_made(folder, wanted, skinned)
        if "sheet" in wanted:
            if "marks" in wanted:  # a pattern route's construction marks on it
                FOLLOWERS[f"{name}_marks"] = marks_made(folder, wanted, skinned)
            continue
        render = render_object(name, folder / wanted["render"])
        framed(render, skinned)
        tile = float(json.loads((folder / wanted["fabric"] / "surface.json").read_text())["tile_m"])
        fabric_places(render, float(wanted["metres_per_uv"]), tile)
        render.data.materials.clear()
        render.data.materials.append(material_of(folder, wanted))
        render.data.polygons.foreach_set("use_smooth", [True] * len(render.data.polygons))
        if render.data.has_custom_normals:  # the file's normals would stay as imported while the points move
            with bpy.context.temp_override(object=render, active_object=render):
                bpy.ops.mesh.customdata_custom_splitnormals_clear()
        FOLLOWERS[name] = followed_by(render, np.load(folder / wanted["drawing"]))
        print(f"{name}: {len(render.data.vertices)} drawn points following {len(FOLLOWERS[name]['sim_rest'])} cloth "
              f"points", flush=True)
    return {}, {key: list(value) for key, value in frames.items()}
