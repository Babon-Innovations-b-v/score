"""Film one level 1 case (a job.json and its targets.npz) as GEM-X reads a video, in Blender (`-b`):

    blender -b --python tools/casevideo/render_case.py -- <job.json> <out folder> [--case <name>] \
        [--views front_oblique,side,front] [--frames <first>:<end>] [--samples N]

On this PC through the machine's Blender lock: `python3 tools/blender/session.py batch --version 5.2.2
tools/casevideo/render_case.py -- ...`; on rented cards through cloud.py. Writes into <out folder>, for each view,
<view>.mp4 (H.264, yuv420p, RATE frames a second, Blender's own FFmpeg) and <view>.json (the camera and each video
frame's clip time, _case.view_record), then look.json (what the case's seed drew) and done.json last.

The case's skin is SOMA's (_case.skin) on each video frame; its garments come from its skin weights (_case.parts), its
colours and the room's from its seed (the case's name; --case, else the out folder's name). Everything in the picture
is made here: Principled materials over procedural textures, a floor, four walls, an overhead panel light, a key light
and the sky. --frames cuts the video's frames (a proof); --samples sets Cycles' samples (SAMPLES). Cycles on the card
where FARM_CYCLES_GPU is set (the rented machines), else on 8 processor threads.
"""
import argparse
import json
import math
import os
import pathlib
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "tools/blender/inside")]

import _case  # noqa: E402
from library_demo import use_card  # noqa: E402

SAMPLES = 48
WALL_HEIGHT = 3.5
ROOM_MARGIN = 2.5  # metres of floor around the cameras and the clip's skin
# The world is the case's (+Y up); Blender's is +Z up: everything hangs under one empty turned 90 degrees about X.
TURNED = Matrix.Rotation(math.radians(90.0), 4, "X")
# Blender's camera looks down its -Z with +Y up; the record's camera is OpenCV's (x right, y down, z ahead).
OPENCV_TO_BLENDER = Matrix(((1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (0, 0, 0, 1)))


def options():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("job", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--case", help="the case's name, its seed (default: the out folder's name)")
    parser.add_argument("--views", default=",".join(_case.VIEWS))
    parser.add_argument("--frames", help="<first>:<end> of the video's frames, a proof")
    parser.add_argument("--samples", type=int, default=SAMPLES)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1:])


def empty_scene(camera, samples):
    """Cycles at the camera's size, denoised, AgX, RATE frames a second."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.render.threads_mode, scene.render.threads = "FIXED", 8  # never every core of the owner's PC
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    if os.environ.get("FARM_CYCLES_GPU"):  # set on the rented machines only: this PC's card is for game tests
        use_card(scene)
        # The rented machine is the job's own: its every core, and the denoiser on the card. On 8 processor threads
        # OpenImageDenoise took ~4.5 s of every frame's ~5 s on an L4, whatever the samples (2026-12-03).
        scene.render.threads_mode = "AUTO"
        scene.cycles.denoising_use_gpu = True
    scene.cycles.max_bounces = 4
    scene.render.use_persistent_data = True
    scene.render.resolution_x, scene.render.resolution_y = camera["width"], camera["height"]
    scene.render.resolution_percentage = 100
    scene.render.fps, scene.render.fps_base = int(_case.RATE), 1.0
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    return scene


def video_output(scene):
    """H.264 in an MP4, through Blender's own FFmpeg."""
    settings = scene.render.image_settings
    if hasattr(settings, "media_type"):  # Blender 5 picks video output first
        settings.media_type = "VIDEO"
    settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"
    scene.render.ffmpeg.gopsize = int(_case.RATE)


def surface(nodes, links, colour, roughness, texture=None, bump=0.0):
    """A Principled shader of `colour` in a node tree, its colour varied by a procedural texture (`texture`: a function
    adding nodes that returns a factor socket), with a bump of that texture's strength `bump`; its BSDF socket."""
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Base Color"].default_value = (*colour, 1.0)
    shader.inputs["Roughness"].default_value = roughness
    if texture is not None:
        factor = texture(nodes, links)
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = (*(channel * 0.75 for channel in colour), 1.0)
        ramp.color_ramp.elements[1].color = (*(min(1.0, channel * 1.2) for channel in colour), 1.0)
        links.new(factor, ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], shader.inputs["Base Color"])
        if bump:
            bumped = nodes.new("ShaderNodeBump")
            bumped.inputs["Strength"].default_value = bump
            links.new(factor, bumped.inputs["Height"])
            links.new(bumped.outputs["Normal"], shader.inputs["Normal"])
    return shader.outputs["BSDF"]


def material(name, *surfaced):
    """A material of one `surface` (its arguments after the node tree)."""
    made = bpy.data.materials.new(name)
    made.use_nodes = True
    nodes, links = made.node_tree.nodes, made.node_tree.links
    nodes.remove(nodes["Principled BSDF"])
    links.new(surface(nodes, links, *surfaced), nodes["Material Output"].inputs["Surface"])
    return made


def noise(scale, detail=6.0, coordinates="Object"):
    """A texture function: a noise texture's factor at `scale` over the object's (or UV) coordinates."""
    def made(nodes, links):
        found = nodes.new("ShaderNodeTexNoise")
        found.inputs["Scale"].default_value = scale
        found.inputs["Detail"].default_value = detail
        place = nodes.new("ShaderNodeTexCoord")
        links.new(place.outputs[coordinates], found.inputs["Vector"])
        return found.outputs["Fac"]
    return made


def bricks(width, height, mortar):
    """A texture function: a brick texture's factor over the UV map in metres (tiles, planks)."""
    def made(nodes, links):
        found = nodes.new("ShaderNodeTexBrick")
        found.inputs["Scale"].default_value = 1.0
        found.inputs["Brick Width"].default_value = width
        found.inputs["Row Height"].default_value = height
        found.inputs["Mortar Size"].default_value = mortar
        found.inputs["Color1"].default_value = (0.55, 0.55, 0.55, 1.0)
        found.inputs["Color2"].default_value = (0.75, 0.75, 0.75, 1.0)
        found.inputs["Mortar"].default_value = (0.0, 0.0, 0.0, 1.0)
        place = nodes.new("ShaderNodeTexCoord")
        links.new(place.outputs["UV"], found.inputs["Vector"])
        return found.outputs["Color"]
    return made


def garments(look):
    """Each part's `surface` arguments, in _case.PARTS' order."""
    return [(look["skin"], 0.45, noise(60.0, 3.0), 0.05), (look["top"], 0.8, noise(400.0, 2.0), 0.15),
            (look["trousers"], 0.75, noise(300.0, 2.0), 0.2), (look["shoes"], 0.5, noise(80.0, 2.0), 0.05),
            (look["hair"], 0.6, noise(900.0, 1.0), 0.4)]


def worn(look):
    """One material for the whole person: each part's surface over the ones before it where the point attribute of
    its share (_case.parts), blended across the faces, is over a half, so a garment's edge is smooth."""
    made = bpy.data.materials.new("person")
    made.use_nodes = True
    nodes, links = made.node_tree.nodes, made.node_tree.links
    nodes.remove(nodes["Principled BSDF"])
    worn_so_far = None
    for part, surfaced in zip(_case.PARTS, garments(look)):
        shader = surface(nodes, links, *surfaced)
        if worn_so_far is None:
            worn_so_far = shader
            continue
        share = nodes.new("ShaderNodeAttribute")
        share.attribute_name = part
        over = nodes.new("ShaderNodeMath")
        over.operation = "GREATER_THAN"
        over.inputs[1].default_value = 0.5
        links.new(share.outputs["Fac"], over.inputs[0])
        mixed = nodes.new("ShaderNodeMixShader")
        links.new(over.outputs[0], mixed.inputs[0])
        links.new(worn_so_far, mixed.inputs[1])
        links.new(shader, mixed.inputs[2])
        worn_so_far = mixed.outputs[0]
    links.new(worn_so_far, nodes["Material Output"].inputs["Surface"])
    return made


def mesh_object(name, points, faces, parent, uvs=None):
    """A mesh object of `points` (the case's world) and `faces` under `parent`."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(point) for point in np.asarray(points, dtype=float)], [], [tuple(face) for face in faces])
    if uvs is not None:
        layer = mesh.uv_layers.new(name="UVMap")
        corners = [uvs[index] for face in faces for index in face]
        layer.data.foreach_set("uv", np.asarray(corners, dtype=np.float32).ravel())
    found = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(found)
    found.parent = parent
    return found


def body(case, skins, look, parent):
    """The person: the skin's mesh wearing its parts (a point attribute each), smoothed by one subdivision."""
    found = mesh_object("person", skins[0], case["faces"], parent)
    found.data.materials.append(worn(look))
    for part, share in zip(_case.PARTS, _case.parts(case, look).T):
        found.data.attributes.new(part, "FLOAT", "POINT").data.foreach_set("value", share.astype(np.float32))
    found.data.polygons.foreach_set("use_smooth", np.ones(len(case["faces"]), dtype=bool))
    smooth = found.modifiers.new("smooth", "SUBSURF")
    smooth.levels = smooth.render_levels = 1
    return found


def room(low, high, look, parent):
    """The floor (its texture over UVs in metres) and four walls around [low, high] (x and z), open to the sky."""
    floor_texture = {"concrete": (noise(3.0, 8.0, "UV"), 0.1), "wood": (bricks(1.2, 0.18, 0.004), 0.05),
                     "tiles": (bricks(0.6, 0.6, 0.006), 0.05)}[look["floor"]]
    corners = [(low[0], 0.0, low[1]), (high[0], 0.0, low[1]), (high[0], 0.0, high[1]), (low[0], 0.0, high[1])]
    floor = mesh_object("floor", corners, [(0, 3, 2, 1)], parent, uvs=[(point[0], point[2]) for point in corners])
    floor.data.materials.append(material("floor", look["floor colour"], 0.6, *floor_texture))
    walls = material("walls", look["walls"], 0.9, noise(1.5, 4.0), 0.02)
    for first, second in zip(corners, corners[1:] + corners[:1]):
        top = [(point[0], WALL_HEIGHT, point[2]) for point in (second, first)]
        wall = mesh_object("wall", [first, second, *top], [(0, 1, 2, 3)], parent)
        wall.data.materials.append(walls)


def lights(centre, low, high, look, parent):
    """The sky, an overhead panel the room's size and a soft key light from the seed's side."""
    world = bpy.data.worlds.new("sky")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.75, 0.8, 0.9, 1.0)
    world.node_tree.nodes["Background"].inputs[1].default_value = look["sky strength"]
    bpy.context.scene.world = world
    span = np.asarray(high) - np.asarray(low)
    panel = bpy.data.lights.new("panel", "AREA")
    panel.shape, panel.size, panel.size_y = "RECTANGLE", float(span[0]) * 0.6, float(span[1]) * 0.6
    panel.energy = 4.0 * float(span[0] * span[1]) * 0.36
    overhead = bpy.data.objects.new("panel", panel)
    bpy.context.scene.collection.objects.link(overhead)
    overhead.parent = parent
    # An area light shines down its -Z: in the case's world, down its -Y.
    overhead.matrix_parent_inverse = Matrix.Identity(4)
    overhead.matrix_basis = Matrix.Translation((centre[0], WALL_HEIGHT, centre[2])) @ Matrix.Rotation(
        math.radians(-90.0), 4, "X")
    key = bpy.data.lights.new("key", "AREA")
    key.shape, key.size, key.energy = "DISK", 2.5, 40.0 * look["sun strength"]
    held = bpy.data.objects.new("key", key)
    bpy.context.scene.collection.objects.link(held)
    held.parent = parent
    azimuth, elevation = math.radians(look["sun azimuth"]), math.radians(look["sun elevation"])
    reach = min(4.0, float(span.min()) / 2.0 - 0.5)
    place = np.array([centre[0] + reach * math.cos(elevation) * math.sin(azimuth),
                      min(WALL_HEIGHT - 0.3, 1.0 + reach * math.sin(elevation)),
                      centre[2] + reach * math.cos(elevation) * math.cos(azimuth)])
    held.matrix_basis = Matrix(_case.looking(place, np.asarray(centre)).tolist()) @ OPENCV_TO_BLENDER


def camera_object(view, pose, camera, parent):
    """A Blender camera at the view's world-from-camera pose with the record's intrinsics (square pixels, the
    principal point in the middle)."""
    data = bpy.data.cameras.new(view)
    data.sensor_fit, data.sensor_width = "HORIZONTAL", 36.0
    data.lens = camera["fx"] * data.sensor_width / camera["width"]
    data.clip_start, data.clip_end = 0.05, 500.0
    found = bpy.data.objects.new(view, data)
    bpy.context.scene.collection.objects.link(found)
    found.parent = parent
    found.matrix_basis = Matrix(pose.tolist()) @ OPENCV_TO_BLENDER
    return found


def moving(person, skins):
    """A frame handler that lays the skin of video frame (scene frame - 1) on the person's mesh."""
    def laid(scene, *_):
        index = min(max(scene.frame_current - 1, 0), len(skins) - 1)
        person.data.vertices.foreach_set("co", skins[index].astype(np.float32).ravel())
        person.data.update()
    return laid


def rendered(scene, view, out, count):
    """The view's video: frames 1..count to <out>/<view>.mp4."""
    scratch = out / f".{view}-"
    scene.render.filepath = str(scratch)
    scene.frame_start, scene.frame_end = 1, count
    bpy.ops.render.render(animation=True)
    made = sorted(out.glob(f".{view}-*.mp4"))
    if len(made) != 1:
        raise RuntimeError(f"{view}: Blender wrote {[path.name for path in made]}, not one video")
    made[0].replace(out / f"{view}.mp4")


def staged(case, skins, look, views, samples):
    """The scene: the person on its first frame, the room around the skins and the cameras, the lights, every part
    under the turned case world, which it returns (the cameras' parent)."""
    places = np.array([view["pose"][:3, 3] for view in views.values()])
    every = np.concatenate([skins.reshape(-1, 3), places])
    low = every[:, [0, 2]].min(axis=0) - ROOM_MARGIN
    high = every[:, [0, 2]].max(axis=0) + ROOM_MARGIN
    scene = empty_scene(_case.intrinsics(), samples)
    video_output(scene)
    world = bpy.data.objects.new("case world", None)
    scene.collection.objects.link(world)
    world.matrix_basis = TURNED
    person = body(case, skins, look, world)
    room(low, high, look, world)
    lights(skins.reshape(-1, 3).mean(axis=0), low, high, look, world)
    bpy.app.handlers.frame_change_pre.append(moving(person, skins))
    return world


def main():
    given = options()
    out = given.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out / "done.json").unlink(missing_ok=True)
    started = time.time()
    name = given.case or out.name
    case = _case.person(given.job)
    clip_frames, clip_times = _case.timeline(case["rate"], len(case["world"]))
    skins = _case.on_timeline(case, clip_frames)
    look, camera = _case.look_of(_case.seed_of(name)), _case.intrinsics()
    views = _case.filmed(skins, _case.heading(case), look, camera)  # the whole clip's, a proof's slice or not
    if given.frames:
        first, end = (int(part) for part in given.frames.split(":"))
        clip_frames, clip_times, skins = clip_frames[first:end], clip_times[first:end], skins[first:end]
    world = staged(case, skins, look, views, given.samples)
    asked = given.views.split(",")
    for view in asked:
        bpy.context.scene.camera = camera_object(view, views[view]["pose"], camera, world)
        rendered(bpy.context.scene, view, out, len(skins))
        record = _case.view_record(name, view, views[view], camera, clip_frames, clip_times, case["rate"])
        (out / f"{view}.json").write_text(json.dumps(record, indent=1))
        print(f"render_case: {name} {view} {len(skins)} frames, {time.time() - started:.0f} s", flush=True)
    (out / "look.json").write_text(json.dumps(look, indent=1))
    (out / "done.json").write_text(json.dumps({"case": name, "views": asked, "frames": len(skins),
                                               "seconds": round(time.time() - started, 1),
                                               "samples": given.samples, "blender": bpy.app.version_string}))


if __name__ == "__main__":
    main()
