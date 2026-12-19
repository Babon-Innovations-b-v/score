"""The peel's inner layers' inputs (BREATH, #254): one walk of a generated person drawn as her skin, her SOMA body and
MOTOR's MyoFullBody, each lined up frame by frame with her dressed park film (`blender_render.py`'s `film`).

    <torch + SOMA-X python> -m tools.characters.person.peel lods <own.npz> <lods.npz>
    python -m tools.characters.person.peel made <home> <own.npz> <lods.npz> <out> [--film-frames N]

`lods` (SOMA-X's Python: on this PC ~/kimodo-env, plain CPU, seconds): SOMA-X's own tables for the person's MHR
identity (own_body.identity_layer's layer, mode dense): its mid detail's faces and skin weights (78 joints), and its low
detail's (SOMA's template topology, 4505 points, whose faces MOTOR's landmark set is linked to) faces, skin weights and
the mid points it keeps (`mid_to_low`: SOMA-X's low detail is a subset of its mid points).

`made` writes, from her home's walk (<home>/shoes/shod.npz: frames.py's timeline, the body the sheets lead in; its
joint worlds are the run's, led_in.npz's at the same frame after its clip start) and her own body (own_body.py's npz:
the SOMA body body.py's one skin was made on; its posture's 27 kept joints are the walk's bind, exactly):
- <out>/soma/soma.npz: her SOMA body at mid detail, at the walk's bind (own `points`, the posture body.glb was bound
  in), its faces and its weights on the walk's 27 joints (SOMA's dropped joints' weight handed to what carries them,
  `tools.labval._soma.merged`, as GEM-X bodies are), so the renderer skins it as it skins her one skin;
- <out>/motor/<name>/: MOTOR's job (`job.json`, `targets.npz`) for the walk from her clip start on, in MOTOR's input
  form (its README "Input"): her SOMA body at SOMA's T-pose bind (own `rest_world` and `rest_points`, low detail),
  every segment's world frame, a flat floor under her path (`tools.labval._job.floor_under`), her mass her SOMA body's
  volume at 1000 kg/m3 (MOTOR's sizing demo's rule for a generated body, which has no measured mass), her height her
  SOMA body's standing height. The walk walks in place, its stance foot sliding back under her (frames.py loops the
  clip in place); on a still floor that is a treadmill without its belt, so the body is carried forward by the stance
  foot's slide (`travel`: each frame the lower foot's move along the floor taken back off the whole body), which keeps
  the stance foot still and changes no joint's turn; <out>/motor/travel.npy holds that carry per frame, so the drawing
  takes it off again and MOTOR's body stands where the film's does;
- <out>/motor/frames.json: the dressed film's run frames (`filmed`: every `render_input.FILM_STEP`-th from the walk's
  `film_start` up to `--film-frames`, by default the whole walk from its clip start: the record's Newton frames), the
  frames MOTOR's prepare step draws.
Last line PEEL MADE (or LODS MADE).
"""
import argparse
import json
import pathlib

import numpy as np

FEET = (("LeftFoot", "LeftToeBase"), ("RightFoot", "RightToeBase"))
DENSITY = 1000.0  # kg/m3: MOTOR's sizing demo's mass of a generated body (its mesh volume at water's density)
BIND_MOST = 1e-3  # own posture against the walk's bind: body.glb stores it in float32 (1.4e-4 off for a)


def lods(own_path, out):
    """SOMA-X's mid and low detail tables for the identity own_body.py laid (module docstring), written to `out`."""
    import soma.assets
    from soma.body import SOMALayer
    found = {}
    for lod in ("mid", "low"):
        layer = SOMALayer(data_root=soma.assets.get_assets_dir(), device="cpu", identity_model_type="mhr", lod=lod,
                          mode="dense")
        found[f"{lod}_faces"] = np.asarray(layer.faces.detach().numpy() if hasattr(layer.faces, "detach")
                                           else layer.faces, np.int64)
        found[f"{lod}_weights"] = layer.public_skinning_weights().detach().numpy().astype(float)
        if lod == "low":
            found["mid_to_low"] = layer.identity_model._nv_lod_mid_to_low.detach().numpy().astype(np.int64)
    own = np.load(own_path)
    if len(own["points"]) != len(found["mid_weights"]):
        raise SystemExit(f"{own_path} holds {len(own['points'])} points, SOMA-X's mid detail "
                         f"{len(found['mid_weights'])}")
    np.savez_compressed(out, **found)
    print({key: value.shape for key, value in found.items()})
    print("LODS MADE")


def travel(worlds, names):
    """The forward carry (frames x 3, metres, y 0) that keeps the lower foot still on the floor: each frame the
    foot lower at the frame before (its Foot and ToeBase joints' mean height) has its move along the floor taken
    back off the whole body; the first frame's carry 0."""
    feet = [[names.index(joint) for joint in foot] for foot in FEET]
    places = np.stack([worlds[:, foot][:, :, :3, 3].mean(axis=1) for foot in feet], axis=1)  # frames x feet x 3
    carry = np.zeros((len(worlds), 3))
    for frame in range(1, len(worlds)):
        lower = int(np.argmin(places[frame - 1, :, 1]))
        step = places[frame, lower] - places[frame - 1, lower]
        carry[frame] = carry[frame - 1] - np.array([step[0], 0.0, step[2]])
    return carry


def carried(worlds, carry):
    """`worlds` (frames x joints x 4 x 4) each moved by its frame's `carry`."""
    moved = np.array(worlds, dtype=float)
    moved[:, :, :3, 3] += carry[:, None, :]
    return moved


def volume(points, faces):
    """A closed mesh's volume (m3, the divergence theorem's signed sum, its sign taken off)."""
    corners = points[faces]
    return abs(float(np.einsum("ij,ij->i", corners[:, 0], np.cross(corners[:, 1], corners[:, 2])).sum()) / 6.0)


def kept_joints(own, walk_names):
    """(the 27 kept joints' numbers in own's 78, their carriers for the 78) as the walk's rig keeps them; the walk's
    names must be own's kept ones."""
    from tools.labval import _soma
    names = [str(name) for name in own["names"]]
    joints, _, carriers = _soma.kept(names, _soma.roots_fixed(np.asarray(own["parents"])))
    if [names[joint] for joint in joints] != walk_names:
        raise SystemExit(f"own body's kept joints {[names[joint] for joint in joints]} are not the walk's {walk_names}")
    return joints, carriers


def soma_body(own, tables, walk, carriers):
    """Her SOMA body at mid detail at the walk's bind (module docstring)."""
    from tools.labval import _soma
    weights = _soma.merged(tables["mid_weights"], carriers, len(walk["names"]))
    gap = float(np.abs(own["world"][kept_joints(own, [str(name) for name in walk["names"]])[0]]
                       - walk["joints"]).max())
    if gap > BIND_MOST:
        raise SystemExit(f"own body's posture is not the walk's bind ({gap} off)")
    return {"bind": np.asarray(own["points"], float), "faces": tables["mid_faces"], "weights": weights,
            "names": walk["names"], "joints": walk["joints"]}


def motor_rig(own, tables, joints, carriers, walk):
    """Her SOMA body in MOTOR's rig form: SOMA's T-pose bind on the walk's 27 joints, its low detail at it, its
    weights on them."""
    from tools.labval import _soma
    return {"names": walk["names"], "parents": np.asarray(walk["parents"]),
            "bind": np.asarray(own["rest_world"], float)[joints],
            "points": np.asarray(own["rest_points"], float)[tables["mid_to_low"]], "faces": tables["low_faces"],
            "weights": _soma.merged(tables["low_weights"], carriers, len(joints))}


def motor_job(rig, worlds, name, folder):
    """MOTOR's job for `worlds` (frames x 27 x 4 x 4, carried) on `rig`, written under `folder` as the sim body stage
    writes one (`tools.labval._job`: its person and targets, its rate, limits and caps), without the stage's model (MOTOR
    solves its own vendored body): (job.json's path, kg, height)."""
    from score.stages import sim_body
    from tools.labval import _job
    segments = sim_body.segments_of(rig)[0]
    names = [str(joint) for joint in rig["names"]]
    kg = round(volume(rig["points"], rig["faces"]) * DENSITY, 1)
    folder.mkdir(parents=True, exist_ok=True)
    person = _job.written_person(name, rig, worlds[:, segments], [names[joint] for joint in segments], kg, folder)
    job = _job.job_of([person], None)
    del job["model"]
    path = folder / "job.json"
    path.write_text(json.dumps(job))
    return path, kg, person["height"]


def skinned_lowest(rig, worlds):
    """Each frame's lowest skin point's height (m) of `rig` posed by `worlds` (linear blend, as MOTOR skins)."""
    moves = worlds @ np.linalg.inv(np.asarray(rig["bind"], float))[None]
    lowest = []
    for move in moves:
        moved = np.einsum("jab,pb->pja", move[:, :3, :3], rig["points"]) + move[None, :, :3, 3]
        lowest.append(float(np.einsum("pj,pja->pa", rig["weights"], moved)[:, 1].min()))
    return np.array(lowest)


def filmed(walk, film_frames=None):
    """The run frames (from its clip start) the dressed film draws of `walk` (shod.npz or led_in.npz), so each peel
    picture is the dressed film's of the same number: `render_input.film_indices` from its `film_start` (the walk's
    first frame) up to `film_frames` (by default the whole walk)."""
    from tools.characters.person import render_input
    run_frames = film_frames or len(walk["worlds"]) - int(walk["clip_start"])
    return list(render_input.film_indices(int(walk["film_start"]), run_frames))


def made(home, own_path, lods_path, out, film_frames):
    """Every input of the peel's inner layers (module docstring) under `out`."""
    home, out = pathlib.Path(home), pathlib.Path(out)
    walk = np.load(home / "shoes/shod.npz")
    own, tables = np.load(own_path), np.load(lods_path)
    names = [str(name) for name in walk["names"]]
    joints, carriers = kept_joints(own, names)
    (out / "soma").mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "soma/soma.npz", **soma_body(own, tables, walk, carriers))
    start = int(walk["clip_start"])
    worlds = np.asarray(walk["worlds"], float)[start:]
    carry = travel(worlds, names)
    rig = motor_rig(own, tables, joints, carriers, walk)
    name = home.name
    job, kg, height = motor_job(rig, carried(worlds, carry), name, out / "motor" / name)
    np.save(out / "motor/travel.npy", carry)
    film = filmed(walk, film_frames)
    (out / "motor/frames.json").write_text(json.dumps(film))
    lowest = skinned_lowest(rig, worlds[film])
    print(f"soma: {len(own['points'])} points; motor: {len(worlds)} frames from the clip start, {kg} kg, "
          f"{height:.3f} m, carried {np.linalg.norm(carry[-1]):.2f} m, film frames' lowest skin "
          f"{1000 * lowest.min():.1f} to {1000 * lowest.max():.1f} mm; {job}")
    print("PEEL MADE")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    steps = parser.add_subparsers(dest="step", required=True)
    tables = steps.add_parser("lods")
    tables.add_argument("own", type=pathlib.Path)
    tables.add_argument("out", type=pathlib.Path)
    inputs = steps.add_parser("made")
    inputs.add_argument("home", type=pathlib.Path)
    inputs.add_argument("own", type=pathlib.Path)
    inputs.add_argument("lods", type=pathlib.Path)
    inputs.add_argument("out", type=pathlib.Path)
    inputs.add_argument("--film-frames", type=int, help="the run's frames the film draws (default: the whole walk)")
    given = parser.parse_args()
    if given.step == "lods":
        lods(given.own, given.out)
    else:
        made(given.home, given.own, given.lods, given.out, given.film_frames)


if __name__ == "__main__":
    main()
