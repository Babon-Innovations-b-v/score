"""Level 1's case set (#70) made on the rented card: tools/cloud/characters.py runs it for a make folder whose spec
names "program": "level1_cases.py" (cloud.py beside it writes that folder), in the machine's motion environment
(Kimodo, SOMA-X; characters_setup.sh), never on the owner's PC:

    /root/envs/motion/bin/python on_machine.py /root/make/<name>

Its steps, each timed and recorded in out/make.json by the maker's step runner (tools/characters/maker/chain.py):
  scene clips  the flat walk (recipe.FLAT_WALK's plan, in/files) by Kimodo with its constraints (clips/scene_clips.py)
  clips        people/clips.py's standing and walking and recipe.SENTENCES by Kimodo with people/clips.py's fixed seed
               (prop_chain.clips; the sentences are added to people/clips.py's for this make only)
  rig          SOMA-X's mean rig with every clip (prop_chain.rig): out/rig.npz, the set's template rig
  bodies       recipe.SAMPLE_DRAWS SOMA-shape draws measured, then each recipe.TARGETS body's least-norm coefficients
               (`designed`), stood on the floor (lowest vertex at y = 0): out/bodies/<body>.npz in prop_rig's rig.npz
               form, out/designs.json (each body's target, measures and coefficient sizes, the fit's r2)
  cases        every body x recipe.CASE_CLIPS case as the sim body plays it (score/stages/sim_body/_body.py, carried in
               in/code/ since score/ is not shipped: person_rig with Kimodo's foot contacts, segments_of, clip_frames,
               standing_height, mass_of): out/cases/<body>/<clip>/{job.json, targets.npz}, out/cases.json
               ({case: its job.json under out/}), out/split.json (recipe.split)
A case's job.json is in/job.json (the sim body's rate, gravity, residual and adjust, written here by cloud.py) with its
person; it names no model or body and its targets as "targets.npz" beside it: a level 1 run folder (run_folder.py) gives
each its run's model, body and paths.
"""
import importlib.util
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
CHARACTERS = HERE.parents[2] / "characters"
sys.path[:0] = [str(HERE), str(CHARACTERS / "maker"), str(CHARACTERS / "people"), str(CHARACTERS / "clips")]
sys.path.append(str(HERE.parents[3]))  # the repository: tools.characters.played, which the sim body's rig code imports

import chain as person_chain  # noqa: E402
import clips as sentences  # noqa: E402
import prop_chain  # noqa: E402
import recipe  # noqa: E402
import scene_clips  # noqa: E402

LEGS = ("LeftLeg", "RightLeg")  # the hip joints the leg ratio is measured at


def made_clips(chain):
    """Step `clips`: people/clips.py's and recipe.SENTENCES' clips the spec names, made with the fixed seed."""
    taken = set(recipe.SENTENCES) & set(sentences.SENTENCES)
    if taken:
        raise ValueError(f"{sorted(taken)}: names people/clips.py already gives another sentence")
    sentences.SENTENCES.update(recipe.SENTENCES)
    return prop_chain.clips(chain)


def soma_layer():
    """SOMA-X's layer with its shape PCA (identity "soma"), at the clips rig's level of detail, on the processor."""
    import soma.assets
    from soma.body import SOMALayer
    return SOMALayer(data_root=soma.assets.get_assets_dir(), device="cpu", identity_model_type="soma", lod="low",
                     mode="dense")


def shaped(layer, kept, coefficients):
    """The bind (world 4x4s of the rig's joints, `kept` in SOMA's public order) and rest surface of one shape."""
    import torch
    layer.prepare_identity(torch.from_numpy(np.asarray(coefficients)).float()[None])
    world = layer.public_bind_transforms_world()
    world = (world[0] if world.ndim == 4 else world).detach().numpy().astype(float)[kept]
    points = layer._cached_rest_shape
    return world, (points[0] if points.ndim == 3 else points).detach().numpy().astype(float)


def measures(bind, points, faces, names):
    """A shape's stature, hip joint height (`leg`) over stature, mesh volume and volume BMI."""
    low = points[:, 1].min()
    stature = points[:, 1].max() - low
    triangles = points[faces]
    volume = abs(np.einsum("ij,ij->i", triangles[:, 0], np.cross(triangles[:, 1], triangles[:, 2])).sum() / 6)
    leg = float(np.mean(bind[[names.index(name) for name in LEGS], 1, 3]) - low)
    return {"stature": float(stature), "leg": leg, "leg_ratio": leg / float(stature), "volume": float(volume),
            "bmi_vol": float(volume * 1000 / stature ** 2)}


def turned(bind, mean_bind):
    """The largest turn (degrees) of any joint frame of `bind` off the zero shape's."""
    from scipy.spatial.transform import Rotation
    turns = Rotation.from_matrix(np.swapaxes(mean_bind[:, :3, :3], 1, 2) @ bind[:, :3, :3]).magnitude()
    return float(np.degrees(turns.max()))


def regression(rows, drawn):
    """The linear fit of recipe.MEASURED over the drawn coefficients: its 3 x 128 slopes' pseudo-inverse and each
    measure's r2."""
    targets = np.array([[row[key] for key in recipe.MEASURED] for row in rows])
    inputs = np.c_[drawn, np.ones(len(targets))]
    solved = np.linalg.lstsq(inputs, targets, rcond=None)[0]
    left = ((targets - inputs @ solved) ** 2).sum(axis=0)
    spread = ((targets - targets.mean(axis=0)) ** 2).sum(axis=0)
    return np.linalg.pinv(solved[:recipe.COEFFICIENTS].T), [round(float(value), 4) for value in 1 - left / spread]


def designed(measure_of, inverse, target):
    """The least-norm coefficients whose body measures `target` (None: the zero shape), by recipe.NEWTON_STEPS steps
    on the model itself (`measure_of`: coefficients to their measures) through the fit's pseudo-inverse."""
    coefficients = np.zeros(recipe.COEFFICIENTS)
    for _ in range(recipe.NEWTON_STEPS if target is not None else 0):
        got = measure_of(coefficients)
        coefficients = coefficients + inverse @ (np.array(target) - np.array([got[key] for key in recipe.MEASURED]))
    return coefficients


def build_of(bind, points, parents):
    """A shape stood on the floor (lowest vertex at y = 0) in prop_rig's rig.npz form: bind, each joint's offset in
    its parent's bind frame, source_points."""
    lift = -points[:, 1].min()
    points, bind = points.copy(), bind.copy()
    points[:, 1] += lift
    bind[:, 1, 3] += lift
    offsets = np.array([bind[joint, :3, 3] if parent < 0 else
                        bind[parent, :3, :3].T @ (bind[joint, :3, 3] - bind[parent, :3, 3])
                        for joint, parent in enumerate(parents)])
    return {"bind": bind, "offsets": offsets, "source_points": points}


def bodies(chain):
    """Step `bodies`: the sample, the fit and every recipe.TARGETS body's build and design record."""
    rig = np.load(chain.out / "rig.npz")
    names, faces = [str(name) for name in rig["names"]], rig["faces"].astype(int)
    layer = soma_layer()
    public = list(layer.public_joint_names)
    kept = [public.index(name) for name in names]

    def measure_of(coefficients):
        return measures(*shaped(layer, kept, coefficients), faces, names)

    drawn = np.random.default_rng(recipe.SAMPLE_SEED).standard_normal((recipe.SAMPLE_DRAWS, recipe.COEFFICIENTS))
    inverse, fit_r2 = regression([measure_of(row) for row in drawn], drawn)
    mean_bind = shaped(layer, kept, np.zeros(recipe.COEFFICIENTS))[0]
    folder = chain.out / "bodies"
    folder.mkdir(exist_ok=True)
    summary = {}
    for body, target in recipe.TARGETS.items():
        coefficients = designed(measure_of, inverse, target)
        bind, points = shaped(layer, kept, coefficients)
        np.savez_compressed(folder / f"{body}.npz", names=np.array(names), parents=rig["parents"],
                            **build_of(bind, points, rig["parents"]), faces=rig["faces"], weights=rig["weights"],
                            soma_shape=coefficients)
        summary[body] = {"target": target, **{key: round(value, 4) for key, value in
                                               measures(bind, points, faces, names).items()},
                         "coeff norm sd": round(float(np.linalg.norm(coefficients)), 3),
                         "largest coeff sd": round(float(np.abs(coefficients).max()), 3),
                         "frames turn deg": round(turned(bind, mean_bind), 3)}
    (chain.out / "designs.json").write_text(json.dumps({"regression r2": fit_r2, "bodies": summary}, indent=1))
    return f"{len(summary)} bodies, fit r2 {fit_r2}"


def rig_code(chain):
    """The sim body's rig code (score/stages/sim_body/_body.py as cloud.py carried it in in/code/), loaded."""
    spec = importlib.util.spec_from_file_location("sim_body_rig", chain.folder / "in" / "code" / "_body.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def case_rig(rig):
    """The clips rig holding only what a case plays: the standing clip (every build's lift reads its first frame) and
    each recipe.CASE_CLIPS clip under its case name."""
    found = {key: value for key, value in rig.items() if not key.startswith("clip_") and key != "clips"}
    found["clip_standing"] = rig["clip_standing"]
    found.update({f"clip_{case}": rig[f"clip_{clip}"] for case, clip in recipe.CASE_CLIPS.items()})
    return found


def case_contacts(contacts):
    """Kimodo's foot contacts ({rig clip: its foot_contacts}) under each case clip's name, the standing clip's kept."""
    found = {case: contacts[clip] for case, clip in recipe.CASE_CLIPS.items() if clip in contacts}
    return {**found, **({"standing": contacts["standing"]} if "standing" in contacts else {})}


def one_case(folder, template, person, worlds, played):
    """One case's targets.npz and job.json in `folder`."""
    if not np.isfinite(worlds).all():
        raise ValueError(f"{person['name']}: its clip's frames are not all finite")
    folder.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(folder / "targets.npz", world=worlds, ground=np.array(recipe.FLOOR), points=played["points"],
                        faces=played["faces"], weights=played["weights"])
    (folder / "job.json").write_text(json.dumps({**template, "people": [{**person, "targets": "targets.npz"}]}))


def one_body(code, rig, contacts, body, built, template, out):
    """Every case of one body ({case: its job.json under `out`})."""
    played, _ = code.person_rig(rig, built, contacts)
    names = [str(name) for name in played["names"]]
    kept = code.segments_of(played)[0]
    height = code.standing_height(played)
    person = {"kg": code.mass_of({}, height)["kg"], "height": height,
              "rig": {"names": names, "parents": np.asarray(played["parents"]).tolist(),
                      "bind": np.asarray(played["bind"]).tolist()},
              "segments": [names[joint] for joint in kept]}
    found = {}
    for clip in recipe.CASE_CLIPS:
        case = f"{body}_{clip}"
        folder = out / "cases" / body / clip
        one_case(folder, template, {"name": case, **person}, code.clip_frames(played, clip, kept), played)
        found[case] = str((folder / "job.json").relative_to(out))
    return found


def cases(chain):
    """Step `cases`: every body x clip case, cases.json and split.json."""
    code = rig_code(chain)
    rig = dict(np.load(chain.out / "rig.npz"))
    contacts = case_contacts(code.contacts_of(chain.out, rig))
    played_rig = case_rig(rig)
    template = json.loads((chain.folder / "in" / "job.json").read_text())
    found = {}
    for body in recipe.bodies():
        built = None if body == recipe.WALKER else dict(np.load(chain.out / "bodies" / f"{body}.npz"))
        found.update(one_body(code, played_rig, contacts, body, built, template, chain.out))
    (chain.out / "cases.json").write_text(json.dumps(found, indent=1))
    designs = json.loads((chain.out / "designs.json").read_text())["bodies"]
    split = recipe.split({body: designs[body]["stature"] for body in recipe.HYPERCUBE})
    (chain.out / "split.json").write_text(json.dumps(split, indent=1))
    return f"{len(found)} cases; split {len(split['tuning'])} tuning, {len(split['check'])} check"


STEPS = {"scene clips": scene_clips.made, "clips": made_clips, "rig": prop_chain.rig, "bodies": bodies,
         "cases": cases}


def main():
    chain = person_chain.Chain(pathlib.Path(sys.argv[1]))
    recipe.use(chain.spec.get("set", "level1"))
    for name in chain.spec["steps"]:
        chain.step(name, lambda work=STEPS[name]: work(chain))
    print(f"made {chain.spec['name']} in {chain.record['minutes']} min", flush=True)


if __name__ == "__main__":
    main()
