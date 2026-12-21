"""Inside Blender (Cycles on the card): the peel's three inner layers of a generated person's walk (BREATH, #254), each
film frame drawn as `blender_render.py`'s park film draws her dressed, so the four layers line up frame by frame:
- skin: her one skin, face, eyes and strands (`blender_render.dressed_body`), bare (no shoes, no garments);
- soma: her SOMA body (`peel.py made`'s soma.npz) skinned on the same joints, in a plain grey clay
  (SOMA_GREY: in MOTOR's skin colour the bare body read as a naked person, owner 12-21: "kinda creepy");
- motor: MOTOR's MyoFullBody fitted in that body (MOTOR's prepare step's clip.npz): its bones, its skin clear (the
  teaser's `translucent_skin`) and its muscles coloured by activation (the teaser's `muscle_object` and ramp), the
  forward carry `peel.py` gave MOTOR's walk taken off again.

    blender -b --python blender_peel.py -- <peel input.json>

The input: {"made", "head", "hair", "library", "shoes": as the render input's; "run_body": the walk's body (shod.npz or
the sheets' led_in.npz: the same joint worlds from its clip start); "swing": the hair rods' swing.npz or null (the
strands ride the head); "frames": the run's frames (the film draws every `render_input.FILM_STEP`-th from its
`film_start`, as the dressed film does);
"film_samples"; "soma"; "motor" (clip.npz, its pictures the film's, in order); "travel" (travel.npy); "figures": MOTOR's paper/motor/figures;
"layers": any of skin, soma, motor; "out"}.

The camera, light and park are the dressed film's (`blender_render.main` and `film`): standing at run frame 0 her
height and middle framed with her shoes on (the dressed render frames her with them; her garments do not reach past
her head or soles), the park placed on that middle and her face, every frame her hips over the turntable's middle and
the turntable turned FILM_TURN_DEG past her front. Pictures <out>/<layer>/<nnn>.png, and <out>/camera.json: each film
frame's camera in the MOTOR job's targets' frame, as MOTOR's render_clip.py --camera reads one (`motor_camera`). Under SCORE_SHARE="k/n" only every n-th film frame from the k-th. Last line PEEL RENDER DONE.
"""
import importlib.util
import json
import math
import pathlib
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "generated"))
sys.path.insert(0, str(HERE))
import blender_body  # noqa: E402
import blender_render  # noqa: E402
import blender_worn  # noqa: E402

render = blender_body.render
cloth = blender_body.cloth
LAYERS = ("skin", "soma", "motor")
SOMA_GREY = (0.42, 0.43, 0.45)  # linear RGB: a neutral clay grey, a hair cool
SOMA_ROUGHNESS = 0.6
KEYS = ("made", "head", "hair", "library", "shoes", "run_body", "swing", "frames", "film_samples", "soma", "motor",
        "travel", "figures", "layers", "out")


def read(path):
    """The peel input at `path`; SystemExit naming what is missing or unknown."""
    given = json.loads(pathlib.Path(path).read_text())
    faults = [f"no {key}" for key in KEYS if key not in given]
    faults += [f"layer {layer!r} is not one of {LAYERS}" for layer in given.get("layers", ()) if layer not in LAYERS]
    if faults:
        raise SystemExit("peel input: " + "; ".join(faults))
    return given


def teaser_of(figures):
    """MOTOR's teaser renderer (its materials, ramp and muscle tubes), loaded from its file under its own name."""
    spec = importlib.util.spec_from_file_location("motor_teaser", pathlib.Path(figures) / "teaser/render.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def shoes_on(shoes, armature, work):
    """Her drawn shoes (blender_worn.shoe_made), the skin under them kept: the new objects."""
    before = set(bpy.data.objects)
    for wanted in json.loads((pathlib.Path(shoes) / "worn.json").read_text()):
        if "skin" in wanted:
            blender_worn.shoe_made(pathlib.Path(shoes), wanted, armature, work)
    return [item for item in bpy.data.objects if item not in before]


def laid(teaser, name, points, faces, made, work):
    """A mesh (points in the run's glTF frame) in MOTOR's look, laid in the body's frame as a garment is."""
    thing = teaser.mesh_object(name, points, faces, made, True)
    blender_worn.framed(thing, work)
    return thing


def made(given, teaser):
    """The scene: her body, head pieces and strands, her shoes (for the framing only), her SOMA body and MOTOR's
    bones and clear skin, staged on the turntable: (state, the head pieces' frame, eyes)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    armature, work, frame, eyes, hair = blender_render.dressed_body(given)
    person = [item for item in bpy.data.objects if item.type in ("MESH", "CURVES", "CURVE")]
    body = dict(np.load(given["run_body"]))
    drawn_hair = hair if "skin" in given["layers"] else []  # only the skin layer draws her strands: laid over her
    # skin at every staged frame (60k to 65k moved), they were work no SOMA or MOTOR picture shows (#223, 299 frames)
    state = {"body": body, "armature": armature, "work": work, "hair": drawn_hair, "swing_path": given["swing"],
             "names": [str(name) for name in body["names"]], "out": given["out"],
             "frame_of_skin": armature.matrix_world.inverted() @ work.matrix_world,
             "matched": blender_render.matched(work, body["bind"]), "garments": {}, "bounds": {},
             "frames": int(given["frames"]), "person": person}
    state["shoes"] = shoes_on(given["shoes"], armature, work)
    state["solids"] = [(work, blender_body.skin_met(work, hair))]
    soma = dict(np.load(given["soma"]))
    state.update(soma_data=soma, travel=np.load(given["travel"]), motor=[],
                 soma=laid(teaser, "soma", soma["bind"], soma["faces"], teaser.material("soma grey", SOMA_GREY, SOMA_ROUGHNESS), work))
    if "motor" in given["layers"]:  # MOTOR's clip is read only when its layer is drawn (it runs after the walk)
        clip = dict(np.load(given["motor"]))
        bones = laid(teaser, "bones", clip["bone_points"][0], clip["bone_faces"],
                     teaser.material("bone", teaser.BONE, 0.5), work)
        bones.modifiers.clear()  # the teaser draws the bones unsubdivided
        clear = laid(teaser, "glass skin", clip["skin_points"][0], clip["skin_faces"], teaser.translucent_skin(), work)
        clear.visible_shadow = False
        state.update(clip=clip, bones=bones, clear=clear, motor=[bones, clear])
    armature.data.pose_position = "POSE"
    state["holder"], state["turntable"] = cloth.staged(1.0)
    return state, frame, eyes


def soma_posed(state, index):
    """Her SOMA body at run frame `index`: linear blend on the run's joint worlds, as the run skins her one skin."""
    soma, body = state["soma_data"], state["body"]
    moves = body["worlds"][int(body["clip_start"]) + index] @ np.linalg.inv(soma["joints"])
    moved = np.einsum("jab,pb->pja", moves[:, :3, :3], soma["bind"]) + moves[None, :, :3, 3]
    blender_render.placed(state["soma"], np.einsum("pj,pja->pa", soma["weights"], moved))


def motor_posed(state, teaser, number, index):
    """MOTOR's body at film picture `number` (run frame `index`): bones and clear skin moved, the carry taken off, and
    its muscles made anew (the teaser's tubes, a material each by its activation): the muscles object."""
    clip, back = state["clip"], state["travel"][index]
    blender_render.placed(state["bones"], clip["bone_points"][number].astype(float) - back)
    blender_render.placed(state["clear"], clip["skin_points"][number].astype(float) - back)
    muscles = teaser.muscle_object(clip["muscle_points"][number].astype(float) - back, clip["muscle_counts"][number],
                                   clip["activations"][number])
    blender_worn.framed(muscles, state["work"])
    return muscles


def dropped(muscles):
    """The muscles object, its curve and its materials removed."""
    curve = muscles.data
    materials = list(curve.materials)
    bpy.data.objects.remove(muscles)
    bpy.data.curves.remove(curve)
    for made_material in materials:
        bpy.data.materials.remove(made_material)


def shown(state, layer, muscles):
    """Only `layer`'s objects drawn (the park's never touched)."""
    things = {"skin": state["person"], "soma": [state["soma"]],
              "motor": state["motor"] + ([muscles] if muscles else [])}
    for name, items in things.items():
        for item in items:
            item.hide_render = name != layer
    for item in state["shoes"]:
        item.hide_render = True


def motor_camera(state, camera, index):
    """The camera at run frame `index` in the MOTOR job's targets' frame (Y up, the walk carried forward as
    travel.npy carries it), as MOTOR's render_clip.py --camera reads one: {"location", "rotation_euler" (XYZ)}."""
    carry = state["travel"][index]
    in_body = state["work"].matrix_world.inverted() @ camera.matrix_world  # Z up: the body's points through z_up
    to_y_up = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))  # z_up's inverse
    placed = Matrix.Translation(tuple(carry)) @ to_y_up @ in_body
    return {"location": list(placed.translation), "rotation_euler": list(placed.to_euler("XYZ"))}


def sensor_width(data):
    """The camera's sensor width that spans the film's width (render_clip.py fits its sensor horizontally)."""
    width, height = blender_render.FILM_SIZE
    if data.sensor_fit == "VERTICAL":
        return data.sensor_height * width / height
    return data.sensor_width if data.sensor_fit == "HORIZONTAL" or width >= height else data.sensor_width * width / height


def film(scene, state, camera, standing, given, teaser):
    """Every run frame the dressed film draws (render_input.film_indices: from the run body's `film_start`, the walk's
    first) from FILM_TURN_DEG round her front, each asked layer,
    <out>/<layer>/<nnn>.png; every frame's camera in MOTOR's frame (all frames, whichever share)."""
    front, low, high, middle = standing
    scene.cycles.samples, scene.cycles.use_denoising = int(given["film_samples"]), True
    scene.render.resolution_x, scene.render.resolution_y = blender_render.FILM_SIZE
    out = pathlib.Path(given["out"])
    for layer in given["layers"]:
        (out / layer).mkdir(parents=True, exist_ok=True)
    cameras = []
    for number, index in enumerate(blender_render.render_input.film_indices(int(state["body"]["film_start"]),
                                                                            state["frames"])):
        blender_render.staged_at(state, index)  # every frame, drawn or not: the camera follows her hips
        render.framed(camera, middle, high, render.MARGIN, blender_render.CAMERA_SHARE * (high.z - low.z),
                      render.STOPS["side"])
        state["turntable"].rotation_euler = (0.0, 0.0, -math.radians(front + blender_render.FILM_TURN_DEG))
        bpy.context.view_layer.update()
        cameras.append({"picture": number, "run_frame": index, **motor_camera(state, camera, index)})
        if not blender_render.in_share(number):
            continue
        soma_posed(state, index)
        muscles = motor_posed(state, teaser, number, index) if "motor" in given["layers"] else None
        for layer in given["layers"]:
            shown(state, layer, muscles)
            scene.render.filepath = str(out / layer / f"{number:03d}.png")
            bpy.ops.render.render(write_still=True)
            print(f"drew {layer} {number:03d}", flush=True)
        if muscles:
            dropped(muscles)
    if blender_render.in_share(0):  # picture 0's camera at the top, every picture's under "frames"
        (out / "camera.json").write_text(json.dumps({
            **{key: cameras[0][key] for key in ("location", "rotation_euler")}, "lens_mm": camera.data.lens,
            "sensor_mm": sensor_width(camera.data), "resolution": list(blender_render.FILM_SIZE),
            "frame": "the MOTOR job's targets' frame (Y up), the walk carried forward as travel.npy carries it; the "
                     "film's camera follows her hips, so each picture has its own (frames)", "frames": cameras},
            indent=1))


def main():
    given = read(sys.argv[sys.argv.index("--") + 1])
    teaser = teaser_of(given["figures"])
    state, frame, eyes = made(given, teaser)
    blender_render.staged_at(state, 0)
    for item in [state["soma"], *state["motor"]]:
        item.hide_render = True
    scene = bpy.context.scene
    items = [item for item in scene.objects if item.type == "MESH" and not item.hide_render]
    low, high = render.bounds(items)
    middle = Vector((0.0, 0.0, (low.z + high.z) / 2))
    print(f"standing height {high.z - low.z:.3f} m", flush=True)
    render.film(scene, render.place(given["library"], middle, cloth.SETTING,
                                    blender_body.blender_head_face(frame, eyes)))
    scene.view_settings.view_transform, scene.view_settings.look = cloth.VIEW
    render.on_card(scene)
    scene.render.resolution_percentage = 100
    camera = render.camera_made(scene)
    front = blender_render.facing_degrees(state, eyes, frame)
    print(f"front at {front:.1f} degrees", flush=True)
    film(scene, state, camera, (front, low, high, middle), given, teaser)
    print("PEEL RENDER DONE", flush=True)


if __name__ == "__main__":
    main()
