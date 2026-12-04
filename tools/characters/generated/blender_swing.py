"""Inside Blender on a cluster pod: the swinging hair's two Blender steps around its Newton run (#223 hairswing;
swing.py has the model, hair_swing.py the run), on blender_body.py's person as it draws her walking film.

    blender -b --python blender_swing.py -- export <swing folder> <frame m> <hands|nohands> <blender_body.py> \
        <blender_body.py's arguments...> preview
    blender -b --python blender_swing.py -- draw <swing folder> <frame m> <hands|nohands> <blender_body.py> \
        <blender_body.py's arguments...> preview

export: at every frame of the garment run's film (its frames.npz's `walking/film/time`) the head's frame (the groom's
space), the body's skin and the worn garments within reach of the hair, with the guide strands chosen off the groom
(`swing.guides_of`, `swing.arc_resampled`), to <swing folder>/export.npz for hair_swing.py.
draw: every strand moved as its guides swung (<swing folder>/swing.npz; `swing.weights_of`, `swing.offsets_on`), then
laid on and over the clothes and skin as blender_body lays it (`hair_over`), and the head drawn from three quarters
and the side, <frame m> tall, at the walk's mean head height (the head's bob shows), to
<renders>/swing_<view>_<frame>.png. Under SCORE_SHARE only every n-th frame from the k-th. With `nohands` a body
built before the hands' fields is drawn without their detail.
"""
import math
import os
import pathlib
import sys

import numpy as np

at_dash = sys.argv.index("--")
MODE, FOLDER, FRAME_M, HANDS, SCRIPT = sys.argv[at_dash + 1:at_dash + 6]
FOLDER, FRAME_M = pathlib.Path(FOLDER), float(FRAME_M)
sys.argv = sys.argv[:at_dash + 1] + sys.argv[at_dash + 6:]
sys.path.insert(0, str(pathlib.Path(SCRIPT).parent))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import blender_body  # noqa: E402
import swing  # noqa: E402

VIEWS = {"three_quarter": 215.0, "side": 270.0}
REACH_PAST_M = 0.08  # the surfaces kept reach this far past the farthest guide point from the head
own_hair_over = blender_body.hair_over
blender_body.STANDING.clear()  # no standing stills: only this script's frames
if HANDS == "nohands":  # a body built before the hand fields: the hands are not judged here
    blender_body.hand_fields = lambda body, made: 0
    blender_body.hand_detail = lambda *given: None
NOW = {"frame": None, "hair": None, "solids": None, "follow": {}}


def groom_guides():
    """The guide chains in the groom's space (as the strands objects hold their points): (chains G x K x 3, their
    lengths)."""
    groom = np.load(blender_body.HAIR_FOLDER / "groom.npz")
    strands = blender_body.blender_face.z_up(groom["points"].astype(np.float64)).reshape(len(groom["counts"]), -1, 3)
    chosen = swing.guides_of(strands)
    return swing.arc_resampled(strands[chosen], swing.GUIDE_POINTS)


def evaluated(item):
    """An object's points in the scene as evaluated now (skinned, followed) and its triangles."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    found = item.evaluated_get(depsgraph)
    mesh = found.to_mesh()
    mesh.calc_loop_triangles()
    corners = np.zeros(len(mesh.loop_triangles) * 3, np.int64)
    mesh.loop_triangles.foreach_get("vertices", corners)
    world = np.array(found.matrix_world)
    points = blender_body.cloth.coordinates(mesh) @ world[:3, :3].T + world[:3, 3]
    found.to_mesh_clear()
    return points, corners.reshape(-1, 3)


def kept_part(items, centre, reach):
    """The `items`' points within `reach` of `centre` now and their triangles whose corners all are, as one surface:
    (per item the kept points' indices, the triangles over the joined kept points)."""
    picks, triangles, count = [], [], 0
    for item in items:
        points, faces = evaluated(item)
        near = np.linalg.norm(points - centre, axis=1) < reach
        faces = faces[near[faces].all(axis=1)]
        used = np.unique(faces)
        renumber = np.full(len(points), -1, np.int64)
        renumber[used] = np.arange(len(used)) + count
        picks.append(used)
        triangles.append(renumber[faces])
        count += len(used)
    return picks, (np.vstack(triangles) if triangles else np.zeros((0, 3), np.int64))


def surface_at(items, picks):
    """The kept points of `items` now (`picks` from `kept_part`)."""
    return np.vstack([evaluated(item)[0][pick] for item, pick in zip(items, picks)]) if items \
        else np.zeros((0, 3))


def hair_over(hair, solids):
    """blender_body's own laying, on the strands as they swung at NOW's frame (draw); in export nothing is laid, the
    hair and the solids are only kept."""
    NOW["hair"], NOW["solids"] = hair, solids
    if MODE == "export" or NOW.get("skip"):
        return 0
    if NOW["frame"] is None:
        return own_hair_over(hair, solids)
    return own_hair_over(swung(hair, NOW["frame"]), solids)


def swung(hair, frame):
    """The head hair's [(object, its points moved as its guides swung at `frame`)] (the beard as laid)."""
    record = NOW.setdefault("swing", dict(np.load(FOLDER / "swing.npz")))
    out = []
    for item, rest in hair:
        if item.name.startswith("beard"):
            out.append((item, rest))
            continue
        strands = rest.reshape(len(item.data.curves), -1, 3)
        moved = swing.strands_swung(strands, record, frame, NOW["follow"].setdefault(item.name, {}))
        out.append((item, moved.reshape(-1, 3)))
    return out


blender_body.hair_over = hair_over


def film_count():
    return len(np.load(blender_body.GARMENT / "frames.npz")["walking/film/time"])


def exported(armature, at):
    """export: the head's frame and the surfaces near the hair at every film frame, with the guides."""
    guides, lengths = groom_guides()
    walking = blender_body.cloth.playing(armature, "walking")
    at(walking, "walking/film", 0)
    space = bpy.data.objects["groom_space"]
    first = np.array(space.matrix_world)
    placed = guides.reshape(-1, 3) @ first[:3, :3].T + first[:3, 3]
    centre = first[:3, 3]
    reach = float(np.linalg.norm(placed - centre, axis=1).max()) + REACH_PAST_M
    solids = NOW["solids"]
    skin, cloth = [solids[0][0]], [item for item, _ in solids[1:]]
    skin_picks, skin_triangles = kept_part(skin, centre, reach)
    cloth_picks, cloth_triangles = kept_part(cloth, centre, reach)
    matrices, skin_points, cloth_points = [], [], []
    for index in range(film_count()):
        at(walking, "walking/film", index)
        matrices.append(np.array(space.matrix_world))
        skin_points.append(surface_at(skin, skin_picks))
        cloth_points.append(surface_at(cloth, cloth_picks))
    times = np.load(blender_body.GARMENT / "frames.npz")["walking/film/time"]
    FOLDER.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(FOLDER / "export.npz", guides=guides.astype(np.float32), lengths=lengths.astype(np.float32),
                        matrices=np.array(matrices), times=times.astype(np.float64),
                        skin_points=np.array(skin_points, np.float32), skin_triangles=skin_triangles,
                        cloth_points=np.array(cloth_points, np.float32), cloth_triangles=cloth_triangles)
    print(f"exported {len(guides)} guides, {len(matrices)} frames, skin {len(skin_triangles)} and cloth "
          f"{len(cloth_triangles)} triangles within {reach:.2f} m", flush=True)


def head_height(armature, at, walking, frames):
    """The Head joint's mean height over the walk's film frames (the camera holds it, so the head's bob shows)."""
    heights, NOW["skip"] = [], True  # the joint alone: no laying
    for index in frames:
        at(walking, "walking/film", index)
        heights.append(blender_body.joint_point(armature, "Head").z)
    NOW["skip"] = False
    return float(np.mean(heights))


def drawn_close(scene, camera, turntable, armature, name, height, degrees):
    """The head `FRAME_M` tall, aimed over the Head joint at `height`, the person turned `degrees`
    (blender_body.close_drawn's lens and focus)."""
    turntable.rotation_euler = (0.0, 0.0, -math.radians(degrees))
    bpy.context.view_layer.update()
    joint = blender_body.joint_point(armature, "Head")
    aim = Vector((joint.x, joint.y, height - blender_body.FACE_UNDER_JOINT_M - FRAME_M * 0.15))
    distance = FRAME_M / 2.0 / math.tan(camera.data.angle_y / 2.0)
    location = Vector((aim.x, aim.y - distance, aim.z))
    hit, seen, *_ = scene.ray_cast(bpy.context.evaluated_depsgraph_get(), location, (aim - location).normalized())
    blender_body.render.aimed(camera, location, aim, blender_body.CLOSE_FSTOP, seen if hit else aim)
    path = blender_body.OUT / f"{name}.png"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    blender_body.render.developed(path, camera.data.dof.aperture_fstop)
    print(f"drew {name}", flush=True)


def drawn(scene, camera, turntable, armature, at):
    """draw: the swung hair at each of this share's film frames from three quarters and the side."""
    walking = blender_body.cloth.playing(armature, "walking")
    count = film_count()
    height = head_height(armature, at, walking, range(0, count, 5))
    scene.cycles.use_denoising = os.environ.get("SWING_DENOISE", "1") == "1"
    for index in range(count):
        if not blender_body.in_share(index):
            continue
        NOW["frame"] = index
        at(walking, "walking/film", index)
        for view, degrees in VIEWS.items():
            drawn_close(scene, camera, turntable, armature, f"swing_{view}_{index:03d}", height, degrees)
    print("SWING RENDER DONE", flush=True)


def preview(scene, camera, turntable, armature, at, middle, high):
    if MODE == "export":
        exported(armature, at)
    else:
        drawn(scene, camera, turntable, armature, at)


blender_body.preview = preview
blender_body.main()
