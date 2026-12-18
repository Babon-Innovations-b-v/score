"""Inside Blender: a sewn garment drawn on the generated person (#223 foundation step 2b, design 3e and 3f), for
blender_body.py: its pattern's panels as one mesh (each panel's own points, so its atlas and its grain split at the
seams), placed every drawn frame at the Newton run's cloth (blender_cloth.at's `garments`: each Blender point a box
mesh point), in its own baked paint (the panels' atlas, the garment model's paint toned to the photo) under the
library fabric's thread-level light and dark, normal and roughness at the fabric's real tile size on the panels' flat
places, with a brushed nap's sheen.

<garment folder> holds garment.npz (bake.py: faces on the panels' copies, each copy's box point, atlas uv, flat place
in metres), jacket_colour.png (the atlas), frames.npz (the run's cloth at each drawn key: `<key>/time`,
`<key>/<name>`, `<key>/<name>_normal`, glTF frame) and fabric/ (the fabric surface's colour.png, normal.png, orm.png
and surface.json, its `tile_m`). A folder of several garments worn together in one run (step 2c: a hoodie under the
jacket) lists them in garments.json, innermost first: [{"name", "record" (its garment.npz), "fabric" (its fabric
folder), "sheen" (its nap's sheen weight)}], each atlas `<name>_colour.png`. A garment's `<name>_relief.png` (16-bit,
1.0 = its bake record's `relief_mm`, `<name>_bake.json`) is its construction's relief over the cloth (a pocket's
patch and flap, buttons, a rib's wales), drawn as bump on the panels' atlas under the fabric's own normal.
"""
import math
import pathlib

import bpy
import numpy as np

NAP_SHEEN = 0.35  # a brushed cotton's sheen weight (its nap's fibres lit at grazing light)
NAP_SHEEN_ROUGHNESS = 0.6
NORMAL_STRENGTH = 1.0
THICKNESS_M = 0.0025  # a flannel's, drawn inward from the run's surface


def to_blender(points):
    """glTF (y up) to Blender (z up)."""
    points = np.asarray(points, np.float64)
    return np.stack([points[:, 0], -points[:, 2], points[:, 1]], axis=1)


def image_node(tree, path, uv_name, colour_space):
    node = tree.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(str(path))
    node.image.colorspace_settings.name = colour_space
    mapping = tree.nodes.new("ShaderNodeUVMap")
    mapping.uv_map = uv_name
    tree.links.new(mapping.outputs["UV"], node.inputs["Vector"])
    return node


def material_of(folder, name, fabric_name="fabric", sheen=NAP_SHEEN):
    """The garment's material: its atlas times the fabric's light and dark (the tile's colour over its mean), the
    fabric's normal and roughness on the `fabric` uv, the construction's relief over it on the atlas (`relief_bump`),
    the nap's sheen."""
    import json
    fabric = folder / fabric_name
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    tree = material.node_tree
    principled = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    atlas = image_node(tree, folder / f"{name}_colour.png", "atlas", "sRGB")
    weave = image_node(tree, fabric / "colour.png", "fabric", "sRGB")
    mean = float(json.loads((fabric / "surface.json").read_text()).get("colour_mean", 0.0)) or tile_mean(
        fabric / "colour.png")
    scaled = tree.nodes.new("ShaderNodeMath")
    scaled.operation = "DIVIDE"
    grey = tree.nodes.new("ShaderNodeRGBToBW")
    tree.links.new(weave.outputs["Color"], grey.inputs["Color"])
    tree.links.new(grey.outputs["Val"], scaled.inputs[0])
    scaled.inputs[1].default_value = mean
    multiply = tree.nodes.new("ShaderNodeMix")
    multiply.data_type = "RGBA"
    multiply.blend_type = "MULTIPLY"
    multiply.inputs["Factor"].default_value = 1.0
    sockets = [socket for socket in multiply.inputs if socket.type == "RGBA"]
    tree.links.new(atlas.outputs["Color"], sockets[0])
    tree.links.new(scaled.outputs["Value"], sockets[1])
    mixed = next(socket for socket in multiply.outputs if socket.type == "RGBA")
    tree.links.new(mixed, principled.inputs["Base Color"])
    orm = image_node(tree, fabric / "orm.png", "fabric", "Non-Color")
    split = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(orm.outputs["Color"], split.inputs["Color"])
    tree.links.new(split.outputs["Green"], principled.inputs["Roughness"])
    normal_image = image_node(tree, fabric / "normal.png", "fabric", "Non-Color")
    normal = tree.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "fabric"
    normal.inputs["Strength"].default_value = NORMAL_STRENGTH
    tree.links.new(normal_image.outputs["Color"], normal.inputs["Color"])
    tree.links.new(normal.outputs["Normal"], principled.inputs["Normal"])
    relief_bump(tree, folder, name, normal, principled)
    principled.inputs["Sheen Weight"].default_value = sheen
    # the nap's fibres are the cloth's own dyed fibres: a white sheen (Blender's default tint) washed the olive flannel
    # to grey clay (#223 step 2b's w4 film: the atlas's median sRGB (73, 59, 43) drew as (74, 68, 63))
    tree.links.new(mixed, principled.inputs["Sheen Tint"])
    principled.inputs["Sheen Roughness"].default_value = NAP_SHEEN_ROUGHNESS
    return material


def relief_bump(tree, folder, name, normal, principled):
    """The garment's `<name>_relief.png` (when baked) as a bump on the atlas uv over the fabric's normal: a pocket,
    flap and buttons painted alone read flat at full size (#223 step 2c)."""
    import json
    picture = folder / f"{name}_relief.png"
    if not picture.exists():
        return
    relief_mm = float(json.loads((folder / f"{name}_bake.json").read_text())["relief_mm"])
    height = image_node(tree, picture, "atlas", "Non-Color")
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = relief_mm / 1000.0
    tree.links.new(height.outputs["Color"], bump.inputs["Height"])
    tree.links.new(normal.outputs["Normal"], bump.inputs["Normal"])
    tree.links.new(bump.outputs["Normal"], principled.inputs["Normal"])


def listed(folder):
    """The garments the folder holds, innermost first (garments.json; a folder without one holds the jacket alone)."""
    import json
    listing = folder / "garments.json"
    if listing.exists():
        return json.loads(listing.read_text())
    return [{"name": "jacket", "record": "garment.npz", "fabric": "fabric", "sheen": NAP_SHEEN}]


def tile_mean(path):
    """The fabric tile's mean grey (0..1, Blender's own BW of its linear colour)."""
    image = bpy.data.images.load(str(path))
    pixels = np.asarray(image.pixels[:], np.float32).reshape(-1, 4)
    return float((pixels[:, :3] @ np.array([0.2126, 0.7152, 0.0722])).mean())


def action_taken_off(armature):
    """The clip's pose kept, the action taken off (a depsgraph update evaluates the action again over a bone set by
    hand: set while it played, the arms stayed where the clip has them); blender_body's `at` puts it back."""
    kept = {bone.name: bone.matrix_basis.copy() for bone in armature.pose.bones}
    armature.animation_data.action = None
    for bone in armature.pose.bones:
        bone.matrix_basis = kept[bone.name]
    bpy.context.view_layer.update()


def arms_out(armature, degrees):
    """Each arm turned `degrees` out at its shoulder about the body's forward axis in the scene, the hand moving away
    from the hips, as the Newton run's body was (`../person/frames.py`, its arms turned out): the clip's pose kept with the
    action taken off, until blender_body's `at` plays it again."""
    from mathutils import Matrix, Vector
    if not degrees:
        return
    action_taken_off(armature)
    # the body's own axes in the scene, whichever way the turntable stands (turned about the world's y, the side and
    # three-quarter views swung the arms forward and back instead of out, so the run's sleeves hung off them)
    across = (armature.matrix_world @ armature.pose.bones["LeftArm"].head
              - armature.matrix_world @ armature.pose.bones["RightArm"].head).normalized()
    forward = Vector((0, 0, 1)).cross(across).normalized()
    hips = armature.matrix_world @ armature.pose.bones["Hips"].head
    for side in ("Left", "Right"):
        bone, hand = armature.pose.bones[f"{side}Arm"], armature.pose.bones[f"{side}Hand"]
        world = armature.matrix_world @ bone.matrix
        pivot = armature.matrix_world @ bone.head
        before = (armature.matrix_world @ hand.head - hips).dot(across)
        for sign in (1.0, -1.0):
            turn = (Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(sign * degrees), 4, forward)
                    @ Matrix.Translation(-pivot))
            bone.matrix = armature.matrix_world.inverted() @ turn @ world
            bpy.context.view_layer.update()
            if abs((armature.matrix_world @ hand.head - hips).dot(across)) > abs(before):
                break


def legs_out(armature, degrees):
    """Each thigh turned `degrees` out at its hip about the body's forward axis in the scene, the knee moving away from
    the hips, its shin and foot kept turned as the clip turns them (moved with the knee alone), as the Newton run's
    body was (`../person/frames.py` legs_turned_out): the clip's pose kept with the action taken off, until
    blender_body's `at` plays it again."""
    from mathutils import Matrix, Vector
    if not degrees:
        return
    action_taken_off(armature)
    across = (armature.matrix_world @ armature.pose.bones["LeftLeg"].head
              - armature.matrix_world @ armature.pose.bones["RightLeg"].head).normalized()
    forward = Vector((0, 0, 1)).cross(across).normalized()
    hips = armature.matrix_world @ armature.pose.bones["Hips"].head
    for side in ("Left", "Right"):
        bone, knee = armature.pose.bones[f"{side}Leg"], armature.pose.bones[f"{side}Shin"]
        world, shin_world = armature.matrix_world @ bone.matrix, armature.matrix_world @ knee.matrix
        pivot, knee_at = armature.matrix_world @ bone.head, armature.matrix_world @ knee.head
        before = (knee_at - hips).dot(across)
        for sign in (1.0, -1.0):
            turn = (Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(sign * degrees), 4, forward)
                    @ Matrix.Translation(-pivot))
            bone.matrix = armature.matrix_world.inverted() @ turn @ world
            bpy.context.view_layer.update()
            if abs((armature.matrix_world @ knee.head - hips).dot(across)) > abs(before):
                break
        moved = Matrix.Translation(armature.matrix_world @ knee.head - knee_at) @ shin_world
        knee.matrix = armature.matrix_world.inverted() @ moved
        bpy.context.view_layer.update()


def made(folder, armature):
    """The garments' objects and the run's frames: ({name: (object, each Blender point's box point)}, frames dict).
    Each object is laid in the frame of the armature's skinned mesh (under the glTF's Person node, turned half round):
    the run's points are in the skin's frame (laid straight under the scene, the jacket was drawn back to front on
    him)."""
    import json
    folder = pathlib.Path(folder)
    frames = dict(np.load(folder / "frames.npz"))
    made_here = {}
    for wanted in listed(folder):
        name = wanted["name"]
        garment = dict(np.load(folder / wanted["record"]))
        tile = float(json.loads((folder / wanted["fabric"] / "surface.json").read_text())["tile_m"])
        first = next(key for key in frames if key.endswith(f"/{name}"))
        start = to_blender(frames[first][0])[garment["box"]]
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(start.tolist(), [], garment["faces"].tolist())
        corners = garment["faces"].ravel()
        for layer, values in (("atlas", garment["uv"]), ("fabric", garment["flat_m"] / tile)):
            uv = mesh.uv_layers.new(name=layer)
            uv.data.foreach_set("uv", values[corners].ravel())
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
        mesh.materials.append(material_of(folder, name, wanted["fabric"], float(wanted.get("sheen", NAP_SHEEN))))
        mesh.update()
        item = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(item)
        # the cloth's thickness: one sheet with its normals set outward drew its inside black where it was seen
        solid = item.modifiers.new("thickness", "SOLIDIFY")
        solid.thickness, solid.offset, solid.use_even_offset = THICKNESS_M, -1.0, False  # even: needles at slivers
        skinned = next(child for child in armature.children if child.type == "MESH")  # the body: the run's frame
        item.parent = skinned.parent
        item.matrix_parent_inverse = skinned.matrix_parent_inverse.copy()
        item.matrix_basis = skinned.matrix_basis.copy()
        print(f"{name}: laid in {skinned.name}'s frame (its parent {skinned.parent.name if skinned.parent else None})",
              flush=True)
        made_here[name] = (item, garment["box"])
    data = {key: list(value) for key, value in frames.items()}
    return made_here, data
