"""Every root's strand grown off `photo_groom`'s guides in Geometry Nodes (Blender, CPU; #223 hair47): Interpolate
Curves (each root among the guides of its own group, the fringe's apart from the rest, so no strand over the eyes
takes a side lock's length; each guide's shape turned from its root's scalp normal onto the root's, or a fringe's
shape copied to the side of the head stood out sideways), then Blender's own hair assets (procedural_hair_node_assets.blend, shipped with
Blender): Clump Hair Curves draws the strands into locks, Frizz Hair Curves and Hair Curves Noise part them.
The strands, as they came out, to <out.npz> (counts, points).

    blender -b --python blender_groom.py -- <guides.npz> <out.npz>
"""
import pathlib
import sys

import bpy
import numpy as np

ARGS = sys.argv[sys.argv.index("--") + 1:]
NEIGHBOURS = 6  # guides a root's strand is interpolated from
CLUMP = {"Factor": 0.75, "Shape": 0.4, "Tip Spread": 0.0015, "Distance Threshold": 0.004, "Guide Distance": 0.006,
         "Seed": 47}  # a lock some 6 mm apart at its root, its strands drawn in to it toward the tip
FRIZZ = {"Factor": 1.0, "Distance": 0.0003, "Shape": 0.5, "Seed": 47}
NOISE = {"Factor": 1.0, "Distance": 0.0002, "Shape": 0.6, "Scale": 60.0, "Scale along Curve": 0.3, "Seed": 47}
ASSETS = "assets/nodes/procedural_hair_node_assets.blend"


def assets_loaded(names):
    """Blender's own hair node groups by name."""
    path = pathlib.Path(bpy.app.binary_path).parent / f"{bpy.app.version[0]}.{bpy.app.version[1]}" / "datafiles" \
        / ASSETS
    with bpy.data.libraries.load(str(path)) as (source, target):
        target.node_groups = [name for name in source.node_groups if name in names]
    return {group.name: group for group in target.node_groups}


def curves_object(name, strands, group, up):
    """A Curves object holding `strands` (n x points x 3), each curve's `group` an int attribute and its `up` (the
    scalp's normal at its root) a vector."""
    data = bpy.data.hair_curves.new(name)
    data.add_curves([strands.shape[1]] * len(strands))
    data.attributes["position"].data.foreach_set("vector", strands.astype(np.float32).ravel())
    data.attributes.new("group", "INT", "CURVE").data.foreach_set("value", group.astype(np.int32))
    data.attributes.new("up", "FLOAT_VECTOR", "CURVE").data.foreach_set("vector", up.astype(np.float32).ravel())
    item = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(item)
    return item


def points_object(name, places, group, up):
    """A mesh of loose vertices at `places`, each its `group` an int attribute and its `up` a vector."""
    mesh = bpy.data.meshes.new(name)
    mesh.vertices.add(len(places))
    mesh.vertices.foreach_set("co", places.astype(np.float32).ravel())
    mesh.attributes.new("group", "INT", "POINT").data.foreach_set("value", group.astype(np.int32))
    mesh.attributes.new("up", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", up.astype(np.float32).ravel())
    mesh.attributes.new("root", "INT", "POINT").data.foreach_set("value", np.arange(len(places), dtype=np.int32))
    item = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(item)
    return item


def group_node(nodes, group, settings):
    """A node of the asset `group` with its inputs set from `settings`."""
    node = nodes.new("GeometryNodeGroup")
    node.node_tree = group
    for key, value in settings.items():
        node.inputs[key].default_value = value
    return node


def tree_made(guides, roots, groups):
    """The node tree: the roots' points, the guides' curves interpolated onto them by group, clumped, frizzed and
    noised."""
    tree = bpy.data.node_groups.new("groom", "GeometryNodeTree")
    tree.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    tree.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = tree.nodes, tree.links
    output = nodes.new("NodeGroupOutput")
    guide_info, root_info = nodes.new("GeometryNodeObjectInfo"), nodes.new("GeometryNodeObjectInfo")
    guide_info.inputs["Object"].default_value, root_info.inputs["Object"].default_value = guides, roots
    to_points = nodes.new("GeometryNodeMeshToPoints")
    links.new(root_info.outputs["Geometry"], to_points.inputs["Mesh"])
    group_id = nodes.new("GeometryNodeInputNamedAttribute")
    group_id.data_type = "INT"
    group_id.inputs["Name"].default_value = "group"
    interpolate = nodes.new("GeometryNodeInterpolateCurves")
    links.new(guide_info.outputs["Geometry"], interpolate.inputs["Guide Curves"])
    links.new(group_id.outputs["Attribute"], interpolate.inputs["Guide Group ID"])
    links.new(to_points.outputs["Points"], interpolate.inputs["Points"])
    links.new(group_id.outputs["Attribute"], interpolate.inputs["Point Group ID"])
    interpolate.inputs["Max Neighbors"].default_value = NEIGHBOURS
    separate = nodes.new("GeometryNodeSeparateGeometry")
    separate.domain = "CURVE"
    curve_group = nodes.new("GeometryNodeInputNamedAttribute")
    curve_group.data_type = "INT"
    curve_group.inputs["Name"].default_value = "group"
    is_fringe = nodes.new("FunctionNodeCompare")
    is_fringe.data_type = "INT"
    is_fringe.operation = "EQUAL"
    is_fringe.inputs[1].default_value = 1
    links.new(curve_group.outputs["Attribute"], is_fringe.inputs[0])
    links.new(interpolate.outputs["Curves"], separate.inputs["Geometry"])
    links.new(is_fringe.outputs["Result"], separate.inputs["Selection"])
    join = nodes.new("GeometryNodeJoinGeometry")
    for part in ("Selection", "Inverted"):  # each group clumped alone: a lock never takes the other group's shape
        clump = group_node(nodes, groups["Clump Hair Curves"], CLUMP)
        links.new(separate.outputs[part], clump.inputs["Geometry"])
        links.new(clump.outputs["Geometry"], join.inputs["Geometry"])
    frizz = group_node(nodes, groups["Frizz Hair Curves"], FRIZZ)
    noise = group_node(nodes, groups["Hair Curves Noise"], NOISE)
    links.new(join.outputs["Geometry"], frizz.inputs["Geometry"])
    links.new(frizz.outputs["Geometry"], noise.inputs["Geometry"])
    links.new(noise.outputs["Geometry"], output.inputs["Geometry"])
    return tree


def evaluated(item):
    """The strands the modifier made, in their roots' order (the groups are joined one after the other): (counts,
    points)."""
    data = item.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    points = np.zeros(len(data.points) * 3, np.float32)
    data.attributes["position"].data.foreach_get("vector", points)
    offsets = np.zeros(len(data.curves) + 1, np.int32)
    data.curve_offset_data.foreach_get("value", offsets)
    root = np.zeros(len(data.curves), np.int32)
    data.attributes["root"].data.foreach_get("value", root)
    counts = np.diff(offsets)
    if (counts != counts[0]).any():
        raise SystemExit(f"blender_groom: strands of {sorted(set(counts.tolist()))} points, one count expected")
    order = np.argsort(root)
    if (root[order] != np.arange(len(root))).any():
        raise SystemExit("blender_groom: the strands' roots are not each root once")
    return counts[order], points.reshape(len(counts), -1, 3)[order].reshape(-1, 3)


def main():
    guides_path, out = ARGS[:2]
    record = np.load(guides_path)
    for item in list(bpy.data.objects):
        bpy.data.objects.remove(item)
    guides = curves_object("guides", record["guides"], record["fringe"], record["guide_up"])
    roots = points_object("roots", record["roots"], record["root_fringe"], record["root_up"])
    groom = curves_object("groom", record["guides"][:1], np.zeros(1, np.int32), record["guide_up"][:1])
    modifier = groom.modifiers.new("groom", "NODES")
    modifier.node_group = tree_made(guides, roots, assets_loaded(
        {"Clump Hair Curves", "Frizz Hair Curves", "Hair Curves Noise"}))
    counts, points = evaluated(groom)
    np.savez_compressed(out, counts=counts, points=points)
    print(f"blender_groom: {len(counts)} strands, {len(points)} points -> {out}", flush=True)


main()
