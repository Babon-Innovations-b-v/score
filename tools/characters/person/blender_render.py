"""Inside Blender (Cycles on the card): a generated person drawn whole as a28 drew her (#223; look27's render_27.py,
the ninth copy of a copy, brought into the repo): her one-skin body (body.py's, blender_body.one_skin: score_lib's
face_skin_light over body.py's paint and finish), the head step's eyes, corneas, wet lines and lashes and the hair
step's strands riding the Head bone (blender_body.eyes_dressed, hair_dressed), the strands following the hair rods'
swing (swing.strands_swung) and laid over the garments and skin each drawn frame (blender_body.hair_over), her drawn
shoes (blender_worn.shoe_made, the skin under their tops left undrawn) and her bound garments in library fabrics.

    blender -b --python blender_render.py -- <render input.json>

The input is `render_input.py`'s (its docstring has the keys and the shots). The body is posed from the run's own
joint worlds (the input's run_body: linear blend skinning from its `joints`), so body, head pieces and shoes stand
exactly where the garments were simulated against; every drawn frame's posed skin is checked against the run's
(`checked`: past CHECK_MOST_M at its 99th percentile the render stops). The garments:
- denim (`denim_material`): the library denim toned to the photo (the tone set's gain, contrast, rub, wash, fade,
  crease and saturation) in metres on the bind's rest, laid by a box projection weighted by the rest's own normals
  (`box_weights`, `boxed`: Cycles' own box projection weighs its faces by the drawn frame's normal and smeared the
  twill where the walk turns the cloth off its rest), the near tile and its blurred far copy mixed by each shading
  point's pixel footprint, the hem mark, the topstitch along the bind's `seam`, the library's construction marks at
  the bind's per point patch coordinates (`mark/<surface>`: fly, scoop, coin pocket, loops, button, rivets,
  whiskers), the button and rivets metallic;
- jersey and nylon (`top_material`): the top's library fabric toned to the photo; the nylon one colour (a taffeta's
  filaments: the tile's streaks drew a felt's mottle) under a clear coat, its open edge's zip tape, teeth and pull
  from the library's zip marks dyed the shell's colour (`trim_finish`, `zip_surface`).
The light, lens and development are the generated route's (blender_cloth's park sky and ground, 85 mm, PBR Neutral;
the stills undenoised, the film denoised); with the input's `twin` (a capture key) the photo twin's studio in place of
the park, the front and three quarters framed and exposed as the photo is (render.studio, twin_framed, twin_exposed).
Under SCORE_SHARE="k/n" only every n-th picture from the k-th. Last line RENDER DONE.
"""
import json
import math
import os
import pathlib
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "generated"))
sys.path.insert(0, str(HERE))
import blender_body  # noqa: E402
import blender_worn  # noqa: E402
import render_input  # noqa: E402
import swing  # noqa: E402

render = blender_body.render
cloth = blender_body.cloth

TO_BLENDER = np.array(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)), float)
PHOTO_SHARE = 0.883  # the photo: the person's height over the frame's (head top 9.7 % down, soles 2 % up)
PHOTO_UNDER = 0.02  # ... the frame's share under her soles
CAMERA_SHARE = 0.685  # the camera's height over her height (render.EYE_HEIGHT 1.15 m of 1.68 m: at the chest)
CLOSE_FRAME_M = 0.62  # the head and shoulders close-up's frame height
CLOSE_HEAD_SIZE = (1200, 1500)
CHECK_MOST_M = 0.002  # the posed skin this near the run's (99th percentile), else the run stops
SIZE = (1200, 1800)
WAIST_BORDER = (0.27, 0.74, 0.30, 0.64)  # the photo's waist and thighs (x 0.27..0.74, 0.36..0.70 down), Blender's from the bottom
FILM_SIZE = (1080, 1620)
FILM_TURN_DEG = 35.0  # the film and the three quarters still from this far round from her front
FADED = (0.073, 0.147, 0.342)  # fabrics.FADED (indigo worn to its ring-dyed core's lighter blue), linear
BUMP_M = 0.0004  # the weave's light to dark drawn as this much relief (blender_person.FABRIC_BUMP_M)
SHEEN = 0.15  # a low fuzz, tinted by the indigo
SHEEN_ROUGHNESS = 0.8  # broad, a fuzz's (at 0.4 the legs' edges drew a satin's sheen, preview of round 5)
FOOTPRINT_M = (0.0002, 0.0006)  # a pixel this wide on the cloth shows the twill whole, this wide none of it (far tile)
HEM_STRIP_M = (0.012, 0.018)  # the hem mark's repeat along the hem and its height over the edge
BOX_POWER = 8.0  # a box face's weight is its rest normal's share along it to this power (30 degrees off a face: 99%)
CLOSE_M = 0.5  # the denim close-up's square side at the leg
CLOSE_HEIGHT = 0.4  # ... its middle this share of the denim garment's height over the hem
CLOSE_SIZE = (700, 700)
JERSEY_FOOTPRINT_M = (0.0002, 0.0008)  # the knit's 0.8 mm loops whole, gone (as the twill's FOOTPRINT_M)
KNITS = ("jersey", "fleece", "rib", "chunky_knit")  # drawn at the knit's footprint; the other matte cloths (flannel,
# the twills, melton) at the weave's (FOOTPRINT_M); every cloth but nylon is drawn matte as the jersey is
JERSEY_ROUGHNESS = (0.82, 0.95)  # a cotton jersey's matte, its orm's green mapped into this
JERSEY_SHEEN = (0.35, 0.5)  # a cotton fuzz's sheen weight and roughness, white
JERSEY_BUMP = 0.6  # the knit's normal map's strength up close
NYLON_COAT = (0.5, 0.06)  # the puffer's glossy finish (the photo's wet-look shell): a clear coat's weight, roughness
NYLON_BUMP = 0.3  # the taffeta's plain weave's normal strength
TAPE_SHADE = 0.55  # an open zip's tape: the shell's colour this dark (her photo's tape: the same sage, darker, matte)
ZIP_STRIP_M = 0.012  # the zip mark's repeat along the tape (fabrics.STRIP_PERIOD_MM)
ZIP_GREY = 0.45  # the zip marks' own grey (fabrics.ZIP_GREY): drawn as the shell's colour times their grey over it
ZIP_ROUGHNESS = 0.3  # the moulded teeth's and pull's (fabrics.MARKS)
ZIP_BUMP_M = 0.0008  # the teeth's and pull's relief, read off their cover
METAL = ("button_jeans_brass", "rivet_copper")  # marks whose cover is metal (fabrics.MARKS: metallic 1)
TONE_NODES = {}  # the denim's tone nodes (`toned` sets them) and every fabric's footprint nodes (`pixel_set`)


def z_up(points):
    return np.stack([points[:, 0], -points[:, 2], points[:, 1]], axis=1)


def image(tree, path, space, vector=None, box=False):
    node = tree.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(str(path), check_existing=True)
    node.image.colorspace_settings.name = space
    if box:
        node.projection, node.projection_blend = "BOX", 0.3
    if vector is not None:
        tree.links.new(vector, node.inputs["Vector"])
    return node


def attribute(tree, name):
    node = tree.nodes.new("ShaderNodeAttribute")
    node.attribute_name = name
    return node


def math_node(tree, operation, value, other, tone=None):
    """A math node on `value` (a socket) and `other` (a socket or a number); kept under `tone` to be toned."""
    node = tree.nodes.new("ShaderNodeMath")
    node.operation = operation
    tree.links.new(value, node.inputs[0])
    if isinstance(other, (int, float)):
        node.inputs[1].default_value = other
    else:
        tree.links.new(other, node.inputs[1])
    if tone:
        TONE_NODES[tone] = node
    return node


def toned(tone):
    """The denim's tone set: its gain, light and dark round it, the rubbed places' share, the faded share, how dark a
    crease goes at most (a broad concave place, the legs' inner sides, drew as dirt at -1), saturation."""
    TONE_NODES["factor"].inputs[1].default_value = tone["gain"] * tone["contrast"]
    TONE_NODES["factor"].inputs[2].default_value = tone["gain"]
    TONE_NODES["rub"].inputs[1].default_value = tone["rub"]
    TONE_NODES["wash"].inputs[1].default_value = tone.get("wash", 0.0)
    TONE_NODES["fade"].inputs[1].default_value = tone["fade"]
    TONE_NODES["crease"].inputs[1].default_value = -tone["crease"]
    TONE_NODES["faded"].inputs["B"].default_value = (*(channel * tone["gain"] for channel in FADED), 1.0)
    TONE_NODES["saturation"].inputs["Saturation"].default_value = tone["saturation"]


def box_weights(tree):
    """The rest's normal's (`fabric_normal`) three box faces' weights, |n|^BOX_POWER summing to 1."""
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(attribute(tree, "fabric_normal").outputs["Vector"], split.inputs["Vector"])
    powered = [math_node(tree, "POWER", math_node(tree, "ABSOLUTE", split.outputs[axis], 0.0).outputs["Value"],
                         BOX_POWER) for axis in "XYZ"]
    total = math_node(tree, "ADD", math_node(tree, "ADD", powered[0].outputs["Value"],
                                             powered[1].outputs["Value"]).outputs["Value"], powered[2].outputs["Value"])
    return [math_node(tree, "DIVIDE", power.outputs["Value"], total.outputs["Value"]).outputs["Value"]
            for power in powered]


def boxed(tree, path, space, vector, weights):
    """The image at `path` laid on `vector` by a box projection weighted by `weights` (`box_weights`): its x face
    read on (y, z), its y face on (x, z), its z face on (y, x), as Cycles' box projection reads them: the colour socket."""
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(vector, split.inputs["Vector"])
    total = None
    for (first, second), weight in zip((("Y", "Z"), ("X", "Z"), ("Y", "X")), weights):
        place = tree.nodes.new("ShaderNodeCombineXYZ")
        tree.links.new(split.outputs[first], place.inputs["X"])
        tree.links.new(split.outputs[second], place.inputs["Y"])
        read = image(tree, path, space, place.outputs["Vector"])
        scaled = tree.nodes.new("ShaderNodeVectorMath")
        scaled.operation = "SCALE"
        tree.links.new(read.outputs["Color"], scaled.inputs[0])
        tree.links.new(weight, scaled.inputs["Scale"])
        if total is None:
            total = scaled.outputs["Vector"]
            continue
        added_up = tree.nodes.new("ShaderNodeVectorMath")
        added_up.operation = "ADD"
        tree.links.new(total, added_up.inputs[0])
        tree.links.new(scaled.outputs["Vector"], added_up.inputs[1])
        total = added_up.outputs["Vector"]
    return total


def construction_marked(tree, fabrics, marks, below):
    """The library's construction marks `marks` over `below` (a mix node): each mark's decal read at the bind's per
    point patch coordinates (its attribute: u and v shares, out of 0..1 off the patch), its alpha the cover; the
    metal marks' cover summed as the Metallic socket (None without them): (mix node, metallic socket)."""
    metal = None
    for surface in marks:
        split = tree.nodes.new("ShaderNodeSeparateXYZ")
        tree.links.new(attribute(tree, surface).outputs["Vector"], split.inputs["Vector"])
        inside = None
        for axis in "XY":
            over = math_node(tree, "GREATER_THAN", split.outputs[axis], 0.0)
            under = math_node(tree, "LESS_THAN", split.outputs[axis], 1.0)
            both = math_node(tree, "MULTIPLY", over.outputs["Value"], under.outputs["Value"])
            inside = both if inside is None else math_node(tree, "MULTIPLY", inside.outputs["Value"],
                                                            both.outputs["Value"])
        place = tree.nodes.new("ShaderNodeCombineXYZ")
        tree.links.new(split.outputs["X"], place.inputs["X"])
        tree.links.new(split.outputs["Y"], place.inputs["Y"])
        decal = image(tree, pathlib.Path(fabrics) / surface / "decal.png", "sRGB", place.outputs["Vector"])
        decal.extension = "CLIP"
        cover = math_node(tree, "MULTIPLY", decal.outputs["Alpha"], inside.outputs["Value"])
        mixed = tree.nodes.new("ShaderNodeMix")
        mixed.data_type = "RGBA"
        tree.links.new(cover.outputs["Value"], mixed.inputs["Factor"])
        tree.links.new(below.outputs["Result"], mixed.inputs["A"])
        tree.links.new(decal.outputs["Color"], mixed.inputs["B"])
        below = mixed
        if surface in METAL:
            metal = cover.outputs["Value"] if metal is None else math_node(tree, "ADD", metal,
                                                                           cover.outputs["Value"]).outputs["Value"]
    return below, metal


def denim_shade(tree, colour):
    """The denim tile's `colour` (a mix node) shaded by the bind's worn shares (`worn`: raised, rubbed, washed) under
    the tone set's nodes (`toned`), faded where it is light and saturated: the shaded node."""
    worn = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(attribute(tree, "worn").outputs["Vector"], worn.inputs["Vector"])
    rubbed = math_node(tree, "MULTIPLY", worn.outputs["Y"], 0.0, "rub")
    light = math_node(tree, "ADD", worn.outputs["X"], rubbed.outputs["Value"])
    light = math_node(tree, "MAXIMUM", math_node(tree, "MINIMUM", light.outputs["Value"], 1.0).outputs["Value"], -1.0,
                      "crease")
    factor = tree.nodes.new("ShaderNodeMath")
    factor.operation = "MULTIPLY_ADD"
    tree.links.new(light.outputs["Value"], factor.inputs[0])
    TONE_NODES["factor"] = factor
    shaded = tree.nodes.new("ShaderNodeMix")
    shaded.data_type, shaded.blend_type = "RGBA", "MULTIPLY"
    shaded.inputs["Factor"].default_value = 1.0
    tree.links.new(colour.outputs["Result"], shaded.inputs["A"])
    tree.links.new(factor.outputs["Value"], shaded.inputs["B"])
    washed = tree.nodes.new("ShaderNodeMix")  # the wash its own lightening, past the worn light's clamp at 1 (the
    washed.data_type, washed.blend_type = "RGBA", "MULTIPLY"  # thighs' fronts are rubbed already: added there it drew
    washed.inputs["Factor"].default_value = 1.0  # 1 L at most)
    tree.links.new(shaded.outputs["Result"], washed.inputs["A"])
    tree.links.new(math_node(tree, "ADD", math_node(tree, "MULTIPLY", worn.outputs["Z"], 0.0, "wash").outputs["Value"],
                             1.0).outputs["Value"], washed.inputs["B"])
    faded = tree.nodes.new("ShaderNodeMix")
    faded.data_type = "RGBA"
    tree.links.new(math_node(tree, "MULTIPLY", math_node(tree, "MAXIMUM", light.outputs["Value"], 0.0).outputs["Value"],
                             0.0, "fade").outputs["Value"], faded.inputs["Factor"])
    tree.links.new(washed.outputs["Result"], faded.inputs["A"])
    TONE_NODES["faded"] = faded
    saturated = tree.nodes.new("ShaderNodeHueSaturation")
    tree.links.new(faded.outputs["Result"], saturated.inputs["Color"])
    TONE_NODES["saturation"] = saturated
    return saturated


def hem_and_seams_marked(tree, fabrics, shaded):
    """The hem mark along the bind's `hem` places and the topstitch along its `seam` places over `shaded`: the
    marked mix node."""
    hem = attribute(tree, "hem")
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(hem.outputs["Vector"], split.inputs["Vector"])
    places = tree.nodes.new("ShaderNodeCombineXYZ")
    for axis, size in zip("XY", HEM_STRIP_M):
        scaled = tree.nodes.new("ShaderNodeMath")
        scaled.operation = "DIVIDE"
        scaled.inputs[1].default_value = size
        tree.links.new(split.outputs[axis], scaled.inputs[0])
        tree.links.new(scaled.outputs["Value"], places.inputs[axis])
    mark = image(tree, fabrics / "hem_jeans_gold" / "decal.png", "sRGB", places.outputs["Vector"])
    inside = tree.nodes.new("ShaderNodeMath")
    inside.operation = "LESS_THAN"
    inside.inputs[1].default_value = HEM_STRIP_M[1]
    tree.links.new(split.outputs["Y"], inside.inputs[0])
    cover = tree.nodes.new("ShaderNodeMath")
    cover.operation = "MULTIPLY"
    tree.links.new(mark.outputs["Alpha"], cover.inputs[0])
    tree.links.new(inside.outputs["Value"], cover.inputs[1])
    marked = tree.nodes.new("ShaderNodeMix")
    marked.data_type = "RGBA"
    tree.links.new(cover.outputs["Value"], marked.inputs["Factor"])
    tree.links.new(shaded.outputs["Color"], marked.inputs["A"])
    tree.links.new(mark.outputs["Color"], marked.inputs["B"])
    seam = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(attribute(tree, "seam").outputs["Vector"], seam.inputs["Vector"])
    stitch_size = json.loads((fabrics / "topstitch_jeans_gold" / "surface.json").read_text())["size_m"]
    stitch_places = tree.nodes.new("ShaderNodeCombineXYZ")
    for axis, source, size in (("X", "Y", stitch_size[0]), ("Y", "X", stitch_size[1])):
        scaled = tree.nodes.new("ShaderNodeMath")
        scaled.operation = "DIVIDE"
        scaled.inputs[1].default_value = size
        tree.links.new(seam.outputs[source], scaled.inputs[0])
        tree.links.new(scaled.outputs["Value"], stitch_places.inputs[axis])
    stitch = image(tree, fabrics / "topstitch_jeans_gold" / "decal.png", "sRGB", stitch_places.outputs["Vector"])
    on_side = tree.nodes.new("ShaderNodeMath")  # 0 <= across < the mark's width
    on_side.operation = "MULTIPLY"
    over = math_node(tree, "GREATER_THAN", seam.outputs["X"], 0.0)
    under = math_node(tree, "LESS_THAN", seam.outputs["X"], stitch_size[1])
    tree.links.new(over.outputs["Value"], on_side.inputs[0])
    tree.links.new(under.outputs["Value"], on_side.inputs[1])
    stitch_cover = math_node(tree, "MULTIPLY", stitch.outputs["Alpha"], on_side.outputs["Value"])
    stitched = tree.nodes.new("ShaderNodeMix")
    stitched.data_type = "RGBA"
    tree.links.new(stitch_cover.outputs["Value"], stitched.inputs["Factor"])
    tree.links.new(marked.outputs["Result"], stitched.inputs["A"])
    tree.links.new(stitch.outputs["Color"], stitched.inputs["B"])
    return stitched


def denim_material(fabrics, marks):
    """The library denim (toned) in metres on the bind's rest, toned by the worn shares (`denim_shade`), the hem mark,
    topstitch and construction `marks` over it (the `fabrics` folder holds them all)."""
    fabrics = pathlib.Path(fabrics)
    surface = json.loads((fabrics / "denim_toned" / "surface.json").read_text())
    made = bpy.data.materials.new("denim")
    made.use_nodes = True
    tree = made.node_tree
    shader = tree.nodes["Principled BSDF"]
    mapping = tree.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (1.0 / float(surface["tile_m"]),) * 3
    tree.links.new(attribute(tree, "fabric_rest").outputs["Vector"], mapping.inputs["Vector"])
    weights = box_weights(tree)
    near_tile = boxed(tree, fabrics / "denim_toned" / "colour.png", "sRGB", mapping.outputs["Vector"], weights)
    far_tile = boxed(tree, fabrics / "denim_toned" / "colour_far.png", "sRGB", mapping.outputs["Vector"], weights)
    footprint = tree.nodes.new("ShaderNodeMath")
    footprint.operation = "MULTIPLY"
    tree.links.new(tree.nodes.new("ShaderNodeCameraData").outputs["View Distance"], footprint.inputs[0])
    TONE_NODES["pixel"] = footprint
    near = tree.nodes.new("ShaderNodeMapRange")
    near.inputs["From Min"].default_value, near.inputs["From Max"].default_value = FOOTPRINT_M
    near.inputs["To Min"].default_value, near.inputs["To Max"].default_value = 1.0, 0.0
    tree.links.new(footprint.outputs["Value"], near.inputs["Value"])
    colour = tree.nodes.new("ShaderNodeMix")
    colour.data_type = "RGBA"
    tree.links.new(near.outputs["Result"], colour.inputs["Factor"])
    tree.links.new(far_tile, colour.inputs["A"])
    tree.links.new(near_tile, colour.inputs["B"])
    weave = boxed(tree, fabrics / "denim_indigo_twill" / "colour.png", "Non-Color", mapping.outputs["Vector"], weights)
    orm = boxed(tree, fabrics / "denim_toned" / "orm.png", "Non-Color", mapping.outputs["Vector"], weights)
    marked = hem_and_seams_marked(tree, fabrics, denim_shade(tree, colour))
    marked, metal = construction_marked(tree, fabrics, marks, marked)
    if metal is not None:
        tree.links.new(metal, shader.inputs["Metallic"])
    tree.links.new(marked.outputs["Result"], shader.inputs["Base Color"])
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = BUMP_M
    tree.links.new(weave, bump.inputs["Height"])
    tree.links.new(near.outputs["Result"], bump.inputs["Strength"])  # the weave's relief fades with its colour
    tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    split_orm = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(orm, split_orm.inputs["Color"])
    rough = tree.nodes.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = 0.75, 1.0
    tree.links.new(split_orm.outputs["Green"], rough.inputs["Value"])
    tree.links.new(rough.outputs["Result"], shader.inputs["Roughness"])
    if metal is not None:  # the brass button's and copper rivets' own roughness (fabrics.MARKS: 0.4, 0.35)
        polished = tree.nodes.new("ShaderNodeMix")
        tree.links.new(metal, polished.inputs["Factor"])
        tree.links.new(rough.outputs["Result"], polished.inputs["A"])
        polished.inputs["B"].default_value = 0.4
        tree.links.new(polished.outputs["Result"], shader.inputs["Roughness"])
    shader.inputs["Sheen Weight"].default_value = SHEEN
    shader.inputs["Sheen Roughness"].default_value = SHEEN_ROUGHNESS
    tree.links.new(marked.outputs["Result"], shader.inputs["Sheen Tint"])
    return made


def footprint_mix(tree, toned_dir, mapping, edges):
    """The toned tile near and its blurred copy far, mixed by each shading point's pixel footprint on the cloth (as the
    denim's): (colour mix node, near share node)."""
    near_tile = image(tree, toned_dir / "colour.png", "sRGB", mapping.outputs["Vector"], True)
    far_tile = image(tree, toned_dir / "colour_far.png", "sRGB", mapping.outputs["Vector"], True)
    footprint = tree.nodes.new("ShaderNodeMath")
    footprint.operation = "MULTIPLY"
    tree.links.new(tree.nodes.new("ShaderNodeCameraData").outputs["View Distance"], footprint.inputs[0])
    TONE_NODES.setdefault("pixels", []).append(footprint)
    near = tree.nodes.new("ShaderNodeMapRange")
    near.inputs["From Min"].default_value, near.inputs["From Max"].default_value = edges
    near.inputs["To Min"].default_value, near.inputs["To Max"].default_value = 1.0, 0.0
    tree.links.new(footprint.outputs["Value"], near.inputs["Value"])
    colour = tree.nodes.new("ShaderNodeMix")
    colour.data_type = "RGBA"
    tree.links.new(near.outputs["Result"], colour.inputs["Factor"])
    tree.links.new(far_tile.outputs["Color"], colour.inputs["A"])
    tree.links.new(near_tile.outputs["Color"], colour.inputs["B"])
    return colour, near


def mean_linear(path):
    """An sRGB picture's mean colour, linear."""
    picture = bpy.data.images.load(str(path), check_existing=True)
    coded = np.asarray(picture.pixels[:], float).reshape(-1, 4)[:, :3]
    linear = np.where(coded <= 0.04045, coded / 12.92, ((coded + 0.055) / 1.055) ** 2.4)
    return tuple(float(value) for value in linear.mean(axis=0))


def top_material(kind, tops, paint=None):
    """A top's library fabric toned to the photo (<tops>/<kind>_toned) in metres on the bind's rest: nylon glossy (its
    zip marks under `tops` too), any other cloth matte as the jersey (its surface.json's `roughness_range` when it
    names one); with `paint` (the garment model's own paint toned to the photo: a plaid no library tile holds) its
    colour is the paint's through the model's own UVs, the fabric giving its weave's relief, roughness and sheen, and
    a fabric naming `paint_bump` (a scarf's cables) the paint's light and dark drawn as that much relief over the
    weave's (blender_worn.PAINT_BUMP_M, as blender_worn.material_of draws it)."""
    matte = kind != "nylon"
    toned_dir = pathlib.Path(tops) / f"{kind}_toned"
    surface = json.loads((toned_dir / "surface.json").read_text())
    made = bpy.data.materials.new(kind)
    made.use_nodes = True
    tree = made.node_tree
    shader = tree.nodes["Principled BSDF"]
    mapping = tree.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (1.0 / float(surface["tile_m"]),) * 3
    tree.links.new(attribute(tree, "fabric_rest").outputs["Vector"], mapping.inputs["Vector"])
    colour, near = footprint_mix(tree, toned_dir, mapping, JERSEY_FOOTPRINT_M if kind in KNITS else FOOTPRINT_M)
    own = None
    if matte and paint:
        own = image(tree, paint, "sRGB", tree.nodes.new("ShaderNodeUVMap").outputs["UV"])
        tree.links.new(own.outputs["Color"], shader.inputs["Base Color"])
    elif matte:
        tree.links.new(colour.outputs["Result"], shader.inputs["Base Color"])
    else:  # a taffeta's filaments are one colour: the tile's streaks (denim's maps' heather) drew a felt's mottle
        base = mean_linear(toned_dir / "colour.png")
        zip_cover, opacity = trim_finish(tree, shader, base, tops)
    normal_map = tree.nodes.new("ShaderNodeNormalMap")
    tree.links.new(image(tree, toned_dir / "normal.png", "Non-Color", mapping.outputs["Vector"], True).outputs["Color"],
                   normal_map.inputs["Color"])
    strength = math_node(tree, "MULTIPLY", near.outputs["Result"], JERSEY_BUMP if matte else NYLON_BUMP)
    tree.links.new(strength.outputs["Value"], normal_map.inputs["Strength"])
    if own is not None and surface.get("paint_bump"):  # the garment's own relief (c's scarf's cables) off its paint
        bump = tree.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = float(surface["paint_bump"])
        bump.inputs["Distance"].default_value = blender_worn.PAINT_BUMP_M
        tree.links.new(own.outputs["Color"], bump.inputs["Height"])
        tree.links.new(normal_map.outputs["Normal"], bump.inputs["Normal"])
        tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    else:
        tree.links.new(normal_map.outputs["Normal"], shader.inputs["Normal"])
    orm = tree.nodes.new("ShaderNodeSeparateColor")
    tree.links.new(image(tree, toned_dir / "orm.png", "Non-Color", mapping.outputs["Vector"], True).outputs["Color"],
                   orm.inputs["Color"])
    rough = tree.nodes.new("ShaderNodeMapRange")
    low, high = surface.get("roughness_range", JERSEY_ROUGHNESS if matte else (0.12, 0.35))
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = low, high
    tree.links.new(orm.outputs["Green"], rough.inputs["Value"])
    tree.links.new(rough.outputs["Result"], shader.inputs["Roughness"])
    if matte:
        shader.inputs["Sheen Weight"].default_value, shader.inputs["Sheen Roughness"].default_value = JERSEY_SHEEN
        shader.inputs["Sheen Tint"].default_value = (1.0, 1.0, 1.0, 1.0)
    else:
        shader.inputs["Coat Weight"].default_value, shader.inputs["Coat Roughness"].default_value = NYLON_COAT
        zip_surface(tree, shader, (zip_cover, opacity), rough, normal_map)
    return made


def trim_finish(tree, shader, base, tops):
    """The shell's colour `base`; on an open edge's zip tape (the npz's `trim`: kind 2) the tape's darker matte
    webbing with the library zip's teeth and stitch row over it (<tops>/zip_moulded_grey, u the way along in
    ZIP_STRIP_M repeats, v the share across from the cloth to the teeth's tips); on the pull's plate (kind 3) the
    library's slider and pull tab (zip_pull_grey at the plate's u and v shares), its shape cut by the decal's
    transparency; each mark dyed the shell's colour (its grey over ZIP_GREY times the shell's). The turned edge (kind
    1) is the shell's: (the zip's cover socket, the plate's opacity socket)."""
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(attribute(tree, "trim").outputs["Vector"], split.inputs["Vector"])
    tape = math_node(tree, "MULTIPLY", math_node(tree, "GREATER_THAN", split.outputs["X"], 1.5).outputs["Value"],
                     math_node(tree, "LESS_THAN", split.outputs["X"], 2.5).outputs["Value"])
    plate = math_node(tree, "GREATER_THAN", split.outputs["X"], 2.5)
    teeth_at = tree.nodes.new("ShaderNodeCombineXYZ")
    tree.links.new(math_node(tree, "DIVIDE", split.outputs["Y"], ZIP_STRIP_M).outputs["Value"], teeth_at.inputs["X"])
    tree.links.new(math_node(tree, "MULTIPLY", math_node(tree, "ADD", split.outputs["Z"], 1.0).outputs["Value"],
                             0.5).outputs["Value"], teeth_at.inputs["Y"])
    teeth = image(tree, pathlib.Path(tops) / "zip_moulded_grey" / "decal.png", "sRGB", teeth_at.outputs["Vector"])
    teeth.extension = "REPEAT"
    pull_at = tree.nodes.new("ShaderNodeCombineXYZ")
    tree.links.new(split.outputs["Y"], pull_at.inputs["X"])
    tree.links.new(split.outputs["Z"], pull_at.inputs["Y"])
    pull = image(tree, pathlib.Path(tops) / "zip_pull_grey" / "decal.png", "sRGB", pull_at.outputs["Vector"])
    pull.extension = "CLIP"
    colour = tree.nodes.new("ShaderNodeMix")
    colour.data_type = "RGBA"
    tree.links.new(tape.outputs["Value"], colour.inputs["Factor"])
    colour.inputs["A"].default_value = (*base, 1.0)
    colour.inputs["B"].default_value = (*(channel * TAPE_SHADE for channel in base), 1.0)
    below = colour
    covers = []
    for decal, where in ((teeth, tape), (pull, plate)):
        dyed = tree.nodes.new("ShaderNodeMix")
        dyed.data_type, dyed.blend_type = "RGBA", "MULTIPLY"
        dyed.inputs["Factor"].default_value = 1.0
        tree.links.new(decal.outputs["Color"], dyed.inputs["A"])
        dyed.inputs["B"].default_value = (*(channel / ZIP_GREY for channel in base), 1.0)
        cover = math_node(tree, "MULTIPLY", decal.outputs["Alpha"], where.outputs["Value"])
        over = tree.nodes.new("ShaderNodeMix")
        over.data_type = "RGBA"
        tree.links.new(cover.outputs["Value"], over.inputs["Factor"])
        tree.links.new(below.outputs["Result"], over.inputs["A"])
        tree.links.new(dyed.outputs["Result"], over.inputs["B"])
        below = over
        covers.append(cover)
    tree.links.new(below.outputs["Result"], shader.inputs["Base Color"])
    zip_cover = math_node(tree, "ADD", covers[0].outputs["Value"], covers[1].outputs["Value"])
    off_plate = math_node(tree, "MULTIPLY", plate.outputs["Value"], -1.0)  # 1 - plate + its cover: the plate's shape
    opacity = math_node(tree, "ADD", math_node(tree, "ADD", off_plate.outputs["Value"],
                                               covers[1].outputs["Value"]).outputs["Value"], 1.0)
    return zip_cover.outputs["Value"], opacity.outputs["Value"]


def zip_surface(tree, shader, zip_shape, rough, normal_map):
    """The zip's teeth and pull glossy (ZIP_ROUGHNESS where their cover is) and raised (a bump of ZIP_BUMP_M off their
    cover over the shell's own normal), the pull's plate cut to its shape (`zip_shape`: the zip's cover socket and the
    plate's opacity socket, the shader's alpha)."""
    zip_cover, opacity = zip_shape
    polished = tree.nodes.new("ShaderNodeMix")
    tree.links.new(zip_cover, polished.inputs["Factor"])
    tree.links.new(rough.outputs["Result"], polished.inputs["A"])
    polished.inputs["B"].default_value = ZIP_ROUGHNESS
    tree.links.new(polished.outputs["Result"], shader.inputs["Roughness"])
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = ZIP_BUMP_M
    tree.links.new(zip_cover, bump.inputs["Height"])
    tree.links.new(normal_map.outputs["Normal"], bump.inputs["Normal"])
    tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    tree.links.new(opacity, shader.inputs["Alpha"])


def point_vectors(mesh, name, values):
    """A point attribute `name` of 3-vectors on `mesh` from `values` (points x up to 3, padded with nought)."""
    values = np.asarray(values, np.float32)
    padded = np.c_[values, np.zeros((len(values), 3 - values.shape[1]), np.float32)]
    mesh.attributes.new(name, "FLOAT_VECTOR", "POINT").data.foreach_set("vector", padded.reshape(-1))


def bound_object(garment, bound, fabrics):
    """A bound garment's mesh at its rest, its own UVs and point attributes (its rest, hem, construction marks, seams,
    trims and worn shares, and its rest's normals), its fabric (`garment`'s `drawn`; `fabrics`: the input's
    denim_fabrics and top_fabrics folders); moved each frame by `placed`."""
    name = garment["name"]
    faces = bound["faces"].astype(int)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(z_up(bound["rest"].astype(float)).tolist(), [], faces.tolist())
    layer = mesh.uv_layers.new(name="uv")
    layer.data.foreach_set("uv", bound["corner_uv"].astype(np.float32).reshape(-1))
    point_vectors(mesh, "fabric_rest", z_up(bound["rest"].astype(float)))
    point_vectors(mesh, "hem", bound["hem"])
    # the bind's marks the wearer's fabrics draw: a28's never drew the wash marks (its wash is the tone's `wash` share
    # on the bind's `worn` column), so a bind's wash places are left off, as render_65b did (garm69, garm76)
    marks = render_input.drawn_marks(bound.files, garment["drawn"], fabrics["denim"])
    for surface in marks:  # the library's construction marks' patch coordinates (sheet_bound)
        point_vectors(mesh, surface, bound[f"mark/{surface}"])
    for key in ("seam", "trim"):  # the jeans' seams; an open edge's finish and zip tape (sheet_bound)
        if key in bound.files:
            point_vectors(mesh, key, bound[key])
    point_vectors(mesh, "worn", bound["worn"])  # raised, rubbed and (trousers) washed
    mesh.update()
    mesh.shade_smooth()
    normals = np.zeros(len(mesh.vertices) * 3, np.float32)
    mesh.vertex_normals.foreach_get("vector", normals)
    mesh.attributes.new("fabric_normal", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", normals)
    drawn = garment["drawn"]
    mesh.materials.append(denim_material(fabrics["denim"], marks) if drawn == "denim"
                          else top_material(drawn, fabrics["tops"], garment.get("paint")))
    thing = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(thing)
    return thing


def placed(thing, points):
    thing.data.vertices.foreach_set("co", z_up(points.astype(float)).astype(np.float32).reshape(-1))
    thing.data.update()


def in_share(index):
    """Whether picture `index` is this run's under SCORE_SHARE="k/n" (every picture when it is unset)."""
    mine, count = (int(word) for word in os.environ.get("SCORE_SHARE", "0/1").split("/"))
    return index % count == mine


def matched(work, bind):
    """Each of the body object's points (split along its texture seams) as its point in the run's body (glTF frame):
    (indices, found): a point under a shoe's top, moved out to the shoe's outside in the run's body (shoes.py), finds
    none and keeps its own skinning."""
    tree = cloth.tree_of(z_up(bind))
    points = cloth.coordinates(work.data)
    nearest = [tree.find(Vector(point)) for point in points]
    indices = np.array([number for _, number, _ in nearest])
    found = np.array([distance < 1e-5 for _, _, distance in nearest])
    print(f"body points matched to the run's: {int(found.sum())} of {len(points)} "
          f"({len(bind)} in the run's body)", flush=True)
    return indices, found


def bones_in_order(armature):
    """The armature's bones, every parent before its children."""
    ordered = []

    def walk(bone):
        ordered.append(bone)
        for child in bone.children:
            walk(child)
    for bone in armature.data.bones:
        if bone.parent is None:
            walk(bone)
    return ordered


def posed(armature, frame_of_skin, worlds, joints, names):
    """The armature posed so its skinning moves the body's points as the run's joints move them (glTF frame:
    worlds @ inverse(joints)), set as each bone's basis from its parent's pose; a bone the run has none of holds its
    rest under its parent. `frame_of_skin` is the skin's frame in the armature's space."""
    convert = Matrix(TO_BLENDER.tolist())
    poses = {}
    for bone in bones_in_order(armature):
        rest = bone.matrix_local
        parent = bone.parent
        if bone.name in names:
            move = Matrix((worlds[names.index(bone.name)] @ np.linalg.inv(joints[names.index(bone.name)])).tolist())
            pose = frame_of_skin @ convert @ move @ convert.inverted() @ frame_of_skin.inverted() @ rest
        else:
            pose = poses[parent.name] @ parent.matrix_local.inverted() @ rest if parent else rest
        poses[bone.name] = pose
        if parent is None:
            basis = rest.inverted() @ pose
        else:
            basis = (parent.matrix_local.inverted() @ rest).inverted() @ poses[parent.name].inverted() @ pose
        armature.pose.bones[bone.name].matrix_basis = basis


def checked(work, frames, indices, found):
    """The posed skin's distance from the run's at this frame (its points `frames`, glTF): (median, p99, most) m."""
    evaluated = work.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    points = cloth.coordinates(mesh)
    evaluated.to_mesh_clear()
    gap = np.linalg.norm(points[found] - z_up(frames[indices[found]]), axis=1)
    return float(np.median(gap)), float(np.percentile(gap, 99)), float(gap.max())


def staged_at(state, index):
    """The whole person at run frame `index`: posed, the garments laid, her hips over the turntable's middle, the
    strands laid over the clothes and skin."""
    body, armature, holder = state["body"], state["armature"], state["holder"]
    frame = int(body["clip_start"]) + index
    posed(armature, state["frame_of_skin"], body["worlds"][frame], body["joints"], state["names"])
    for name, garment in state["garments"].items():
        placed(garment, state["bounds"][name]["frames"][index])
    holder.location = Vector((0.0, 0.0, 0.0))
    bpy.context.view_layer.update()
    # in the turntable's own space, where the holder's place is read: taken in the world's, the film's 35 degree turn
    # turned the shift too, and her 299-frame walk drifted out of the frame's side (#223 garm85)
    hips = holder.parent.matrix_world.inverted() @ (armature.matrix_world @ armature.pose.bones["Hips"].head)
    holder.location = Vector((-hips.x, -hips.y, 0.0))
    bpy.context.view_layer.update()
    gaps = checked(state["work"], body["frames"][frame], *state["matched"])
    if gaps[1] > CHECK_MOST_M:
        raise SystemExit(f"frame {index}: the posed skin lies {gaps} m off the run's (median, p99, most)")
    moved = blender_body.hair_over(swung_hair(state, index), state["solids"])
    print(f"frame {index}: skin off the run's {np.round(np.array(gaps) * 1000, 3).tolist()} mm, "
          f"strands laid over {moved}", flush=True)


def swung_hair(state, index):
    """The strands as their guides swung at run frame `index` (the input's swing.npz), the beard as laid."""
    if not state["swing_path"]:
        return state["hair"]
    record = state.setdefault("swing", dict(np.load(state["swing_path"])))
    follow = state.setdefault("follow", {})
    out = []
    for item, rest in state["hair"]:
        if item.name.startswith("beard") or index >= len(record["offsets"]):
            out.append((item, rest))
            continue
        strands = rest.reshape(len(item.data.curves), -1, 3)
        out.append((item, swing.strands_swung(strands, record, index, follow.setdefault(item.name, {})).reshape(-1, 3)))
    return out


def pixel_set(scene):
    """The cloth's pixel footprint a metre off (the fade from the near tile to the far one)."""
    width = 36.0 / scene.camera.data.lens / scene.render.resolution_y
    for node in ([TONE_NODES["pixel"]] if "pixel" in TONE_NODES else []) + TONE_NODES.get("pixels", []):
        node.inputs[1].default_value = width


def drawn(scene, state, degrees, name, size):
    scene.render.resolution_x, scene.render.resolution_y = size
    pixel_set(scene)
    render.drawn(scene, state["turntable"], degrees, state["out"], name)


def masked(scene, state, degrees, kept, name):
    """The same shot as the kept garment's own mask (alpha): every other mesh and the strands a holdout, the film
    clear, one sample, never developed."""
    others = [thing for thing in bpy.data.objects if thing.type in ("MESH", "CURVES", "CURVE") and thing.name != kept]
    held = [thing.is_holdout for thing in others]
    samples, denoise, mode = scene.cycles.samples, scene.cycles.use_denoising, scene.render.image_settings.color_mode
    for thing in others:
        thing.is_holdout = True
    scene.render.film_transparent, scene.cycles.samples, scene.cycles.use_denoising = True, 1, False
    scene.render.image_settings.color_mode = "RGBA"
    state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(degrees))
    scene.render.filepath = str(pathlib.Path(state["out"]) / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    for thing, was in zip(others, held):
        thing.is_holdout = was
    scene.render.film_transparent, scene.cycles.samples, scene.cycles.use_denoising = False, samples, denoise
    scene.render.image_settings.color_mode = mode
    print(f"drew {name}", flush=True)


def facing_degrees(state, eyes, frame):
    """The turntable's turn that faces her to the camera (her corneas' middle ahead of her Head joint toward -y)."""
    state["turntable"].rotation_euler = (0.0, 0.0, 0.0)
    bpy.context.view_layer.update()
    ahead = blender_body.blender_head_face(frame, eyes) - blender_body.joint_point(state["armature"], "Head")
    return math.degrees(math.atan2(ahead.y, ahead.x)) + 90.0


def photo_framed(camera, low, high):
    """The photo's framing: her height PHOTO_SHARE of the frame, PHOTO_UNDER of it under her soles, the camera at
    CAMERA_SHARE of her height, focused on her middle."""
    tall = high.z - low.z
    frame_m = tall / PHOTO_SHARE
    aim = Vector((0.0, 0.0, low.z - PHOTO_UNDER * frame_m + frame_m / 2.0))
    distance = frame_m / 2.0 / math.tan(camera.data.angle_y / 2.0)
    render.aimed(camera, Vector((0.0, -distance, low.z + CAMERA_SHARE * tall)), aim, render.STOPS["side"], aim)


def close_framed(scene, state, camera):
    """The head and shoulders from the front, CLOSE_FRAME_M tall, aimed between the Head and Neck1 joints and a little
    over, focused on what the frame's middle sees."""
    armature = state["armature"]
    aim = (blender_body.joint_point(armature, "Head") * 0.6 + blender_body.joint_point(armature, "Neck1") * 0.4
           + Vector((0.0, 0.0, 0.02)))
    distance = CLOSE_FRAME_M / 2.0 / math.tan(camera.data.angle_y / 2.0)
    location = Vector((aim.x, aim.y - distance, aim.z))
    hit, seen, *_ = scene.ray_cast(bpy.context.evaluated_depsgraph_get(), location, (aim - location).normalized())
    render.aimed(camera, location, aim, render.STOPS["face"], seen if hit else aim)


def close_denim_framed(state, camera, front, denim):
    """CLOSE_M square on the `denim` garment's right leg (the viewer's left) front at CLOSE_HEIGHT of its height over
    the hem, the camera straight before it, focused on it."""
    state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(front))
    bpy.context.view_layer.update()
    garment = state["garments"][denim]
    local = np.zeros(len(garment.data.vertices) * 3, np.float32)
    garment.data.vertices.foreach_get("co", local)
    world = np.asarray(garment.matrix_world, float)
    points = local.reshape(-1, 3).astype(float) @ world[:3, :3].T + world[:3, 3]
    low, high = points[:, 2].min(), points[:, 2].max()
    level = low + CLOSE_HEIGHT * (high - low)
    band = points[(points[:, 0] < np.median(points[:, 0])) & (np.abs(points[:, 2] - level) < 0.01)]
    aim = Vector((float(np.median(band[:, 0])), float(band[:, 1].min()), float(level)))
    distance = CLOSE_M / 2.0 / math.tan(camera.data.angle_y / 2.0)
    render.aimed(camera, aim + Vector((0.0, -distance, 0.0)), aim, render.STOPS["face"], aim)


def dressed_body(given):
    """Her body imported in its one skin, its head pieces and strands on (blender_body's): (armature, work, frame,
    eyes, hair)."""
    made, library = pathlib.Path(given["made"]), given["library"]
    record = dict(np.load(made / "body.npz"))
    armature, work = cloth.imported(made / "body.glb")
    for item in list(bpy.data.objects):  # the importer's stray sphere, under the ground
        if item.name.startswith("Icosphere"):
            bpy.data.objects.remove(item)
    if armature.animation_data:
        armature.animation_data_clear()
    armature.data.pose_position = "REST"
    bpy.context.view_layer.update()
    frame, eyes = blender_body.eyes_dressed(armature, work, record, given["head"], library)
    hair = blender_body.beard_rooted(blender_body.hair_dressed(frame, record, given["hair"]), work, given["hair"])
    tone = [float(value) for value in record["skin_srgb"]]
    print(f"one skin: {blender_body.skinned(work, record, tone, made, library)} over tone "
          f"{np.round(tone, 3).tolist()}", flush=True)
    return armature, work, frame, eyes, hair


def shoes_worn(shoes, armature, work):
    """Her drawn shoes (blender_worn.shoe_made) from the `shoes` folder, the skin under their tops left undrawn."""
    shoes = pathlib.Path(shoes)
    hidden = False
    for wanted in json.loads((shoes / "worn.json").read_text()):
        if "skin" not in wanted:
            continue
        if not hidden:
            print(f"body: {blender_worn.body_hidden(work, np.load(shoes / wanted['hide_body'])['points'])} faces "
                  f"under the shoes left undrawn", flush=True)
            hidden = True
        blender_worn.shoe_made(shoes, wanted, armature, work)


def made(given):
    """The scene: her body, head pieces, strands, shoes and bound garments, staged on the turntable: (state, the head
    pieces' frame, eyes)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    armature, work, frame, eyes, hair = dressed_body(given)
    body = dict(np.load(given["run_body"]))
    state = {"body": body, "armature": armature, "work": work, "hair": hair, "swing_path": given["swing"],
             "names": [str(name) for name in body["names"]], "out": given["out"],
             "frame_of_skin": armature.matrix_world.inverted() @ work.matrix_world,
             "matched": matched(work, body["bind"])}
    shoes_worn(given["shoes"], armature, work)
    names = [item["name"] for item in given["garments"]]
    bounds = {name: np.load(pathlib.Path(given["bound"]) / f"{name}_bound.npz") for name in names}
    fabrics = {"denim": given.get("denim_fabrics"), "tops": given["top_fabrics"]}
    garments = {}
    for item in given["garments"]:
        garments[item["name"]] = bound_object(item, bounds[item["name"]], fabrics)
        blender_worn.framed(garments[item["name"]], work)
    if "factor" in TONE_NODES:
        toned(json.loads(pathlib.Path(given["tones"]).read_text()))
    state.update(bounds=bounds, garments=garments, frames=min(len(bounds[name]["frames"]) for name in names),
                 solids=[(work, blender_body.skin_met(work, hair))] + [(garment, None) for garment in garments.values()],
                 denim=next((item["name"] for item in given["garments"] if item["drawn"] == "denim"), None))
    armature.data.pose_position = "POSE"
    state["holder"], state["turntable"] = cloth.staged(1.0)
    return state, frame, eyes


def stills(scene, state, camera, standing, given):
    """The asked stills (render_input.SHOTS, each by its own picture number), `standing`: (front degrees, low, high,
    middle)."""
    front, low, high, middle = standing
    shots, capture, size = given["shots"], state["capture"], SIZE
    photo_framed(camera, low, high)
    if capture:  # the twin: the photo's shape and framing, exposed to its regions as the photo is
        size = (round(SIZE[1] * capture["size"][0] / capture["size"][1]), SIZE[1])
        scene.render.resolution_x, scene.render.resolution_y = size
        render.twin_framed(camera, middle, low, high, capture)
        state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(front))
        bpy.context.view_layer.update()
        regions = {name: bpy.data.objects[name] for name in capture["regions"] if name in bpy.data.objects}
        print(f"twin: exposed {render.twin_exposed(scene, capture, regions, given['out']):+.2f} stops to "
              f"{sorted(regions)}", flush=True)
    if "front" in shots and in_share(0):
        drawn(scene, state, front, "front", size)
        for item in given["garments"]:
            if item["drawn"] != "denim":
                masked(scene, state, front, item["name"], f"front_{item['name']}_mask")
    for number, (name, degrees) in enumerate((("three_quarter", FILM_TURN_DEG), ("back", 180.0)), start=1):
        if capture:
            render.twin_framed(camera, middle, low, high, capture)
        else:
            render.framed(camera, middle, high, render.MARGIN, CAMERA_SHARE * (high.z - low.z), render.STOPS["side"])
        if name in shots and in_share(number):
            drawn(scene, state, front + degrees, name, size)
    if capture:
        render.twin_unframed(camera)
    if "close_head" in shots and in_share(3):
        state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(front))
        bpy.context.view_layer.update()
        close_framed(scene, state, camera)
        drawn(scene, state, front, "close_head", CLOSE_HEAD_SIZE)
    if "close50" in shots and state["denim"] and in_share(4):
        close_denim_framed(state, camera, front, state["denim"])
        drawn(scene, state, front, "close50", CLOSE_SIZE)
        masked(scene, state, front, state["denim"], "close50_mask")
    if "waist" in shots and in_share(5):  # the waist at the photo's framing, twice its pixels
        staged_at(state, 0)
        photo_framed(camera, low, high)
        scene.render.resolution_x, scene.render.resolution_y = SIZE
        if state["denim"]:
            masked(scene, state, front, state["denim"], f"front_{state['denim']}_mask")
        scene.render.use_border, scene.render.use_crop_to_border = True, True
        (scene.render.border_min_x, scene.render.border_max_x, scene.render.border_min_y,
         scene.render.border_max_y) = WAIST_BORDER
        drawn(scene, state, front, "waist", (SIZE[0] * 2, SIZE[1] * 2))
        scene.render.use_border = False


def film(scene, state, camera, standing, given):
    """Every run frame (render_input.film_indices: from the run body's `film_start`, the walk's first) from
    FILM_TURN_DEG round her front, denoised, film/<nnn>.png."""
    front, low, high, middle = standing
    scene.cycles.samples, scene.cycles.use_denoising = int(given["film_samples"]), True
    scene.render.resolution_x, scene.render.resolution_y = FILM_SIZE
    pixel_set(scene)
    folder = pathlib.Path(given["out"]) / "film"
    folder.mkdir(exist_ok=True)
    for number, index in enumerate(render_input.film_indices(int(state["body"]["film_start"]), state["frames"])):
        if in_share(render_input.FILM_FIRST + number):
            staged_at(state, index)
            render.framed(camera, middle, high, render.MARGIN, CAMERA_SHARE * (high.z - low.z),
                          render.STOPS["side"])
            state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(front + FILM_TURN_DEG))
            scene.render.filepath = str(folder / f"{number:03d}.png")
            bpy.ops.render.render(write_still=True)
            print(f"drew film {number:03d}", flush=True)


def main():
    given = render_input.read(sys.argv[sys.argv.index("--") + 1])
    state, frame, eyes = made(given)
    if given["shots"] == ["check"]:
        for index in (0, state["frames"] // 2, state["frames"] - 1):
            staged_at(state, index)
        print("RENDER DONE (check)", flush=True)
        return
    staged_at(state, 0)
    scene = bpy.context.scene
    items = [item for item in scene.objects if item.type == "MESH" and not item.hide_render]
    low, high = render.bounds(items)
    middle = Vector((0.0, 0.0, (low.z + high.z) / 2))
    print(f"standing height {high.z - low.z:.3f} m", flush=True)
    state["capture"] = json.loads(pathlib.Path(given["twin"]).read_text()) if given.get("twin") else None
    if state["capture"]:  # the photo twin's studio in place of the park
        render.film(scene, 0.0)
        render.studio(middle, state["capture"])
    else:
        render.film(scene, render.place(given["library"], middle, cloth.SETTING,
                                        blender_body.blender_head_face(frame, eyes)))
    scene.view_settings.view_transform, scene.view_settings.look = cloth.VIEW
    render.on_card(scene)
    scene.render.resolution_percentage = 100
    scene.cycles.samples, scene.cycles.use_denoising = int(given["still_samples"]), False  # stills: no wax
    camera = render.camera_made(scene)
    front = facing_degrees(state, eyes, frame)
    print(f"front at {front:.1f} degrees", flush=True)
    pathlib.Path(given["out"]).mkdir(parents=True, exist_ok=True)
    stills(scene, state, camera, (front, low, high, middle), given)
    if "film" in given["shots"]:
        film(scene, state, camera, (front, low, high, middle), given)
    print("RENDER DONE", flush=True)


if __name__ == "__main__":
    main()
