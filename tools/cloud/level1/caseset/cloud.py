"""Level 1's case set (#70) made on a rented card and kept in SCORE's store, its files in the store bucket: 41 SOMA
bodies x 15 clips, each case a job.json and targets.npz, with cases.json, split.json and the template rig.npz
(recipe.py says what each is made from; on_machine.py makes them up there).

    .venv/bin/python tools/cloud/level1/caseset/cloud.py --who "<session>" [--classes gpu-24gb,...] [--dry-run] \
        [--detach]

One make folder (in the store's making folder, removed once its out/ is kept) through tools/cloud/characters.py, the
machine path the people's clips take (characters_setup.sh's motion environment; the owner's limits, the clearance,
the watchdog, the self-delete, the delete and the ledger are characters.py's and batch.py's): its spec names the
program `level1_cases.py` (characters.PROGRAMS: on_machine.py) and its steps; in/ holds the flat walk's constraints
(score/stages/scene_clips plan_of, as plan_flat.py asked it), in/job.json (the sim body's rate, gravity, residual and
adjust) and in/code/_body.py (the sim body's rig code: score/ is not shipped up there). Its out/ comes back here and is
stored whole as one output (score/store put_tree), every blob pushed to the store bucket (offload.push), a record under
NODE keyed by what made it; this PC's copies are the store's cache, evicted by its cap (score/conductor/disk.py).

Spending: it rents only inside a cleared run, as every renting call (score.adapters.compute.require_cleared): the
owner's spend yes under `override` (`decide-yes spend level1-caseset --euros E --purpose P ...`, then `decide <id>`)
and SCORE_SPEND_TICKET="override level1-caseset". --dry-run prices it and rents nothing.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path[:0] = [str(HERE), str(REPO), str(REPO / "tools/cloud")]

import detached  # noqa: E402
import recipe  # noqa: E402

NODE = "level1-cases"
PROGRAM = "level1_cases.py"  # characters.PROGRAMS' name for on_machine.py
STEPS = ["scene clips", "clips", "rig", "bodies", "cases"]
CHARACTERS = REPO / "tools/cloud/characters.py"
BODY_CODE = REPO / "score/stages/sim_body/_body.py"
MADE_BY = [HERE / "recipe.py", HERE / "on_machine.py", BODY_CODE]
GRAVITY = 9.80665  # Earth's: the sim body's reference, its clips played as made (sim_body.slowing 1.0)
# The machine's minutes, from measured numbers but the bring-back's:
SET_UP_MINUTES = 24.8  # characters_setup.sh's longest of 36 set-ups (L4s, 2026-10-09; median 14.1: characters.py)
CLIP_MINUTES = 0.88  # one Kimodo clip and its record: people-clips-make's 4 in 3.52 min (RTX 5080, 2026-10-31)
RIG_MINUTES = 0.04  # a clip's share of the rig step: the same make's 4 in 0.16 min
SHAPE_SECONDS = 0.006  # one SOMA-X shape at lod low on the processor (this PC, 2026-12-03, ten draws)
CASE_SECONDS = 0.49  # person_rig at one build, a clip, Kimodo's contacts on (this PC, 2026-12-03: 4 clips in 1.97 s)
BRING_MINUTES = 5.0  # not measured: out/ (about 350 MB of targets) brought back here


def minutes():
    """The machine's minutes for the whole set: set-up, clips, rig, shapes, cases and bringing it back."""
    clips = len(recipe.rig_clips())
    shapes = recipe.SAMPLE_DRAWS + 1 + len(recipe.TARGETS) * (recipe.NEWTON_STEPS + 1)
    played = len(recipe.bodies()) * (len(recipe.CASE_CLIPS) + 1)  # the standing clip beside each case's
    return round(SET_UP_MINUTES + clips * (CLIP_MINUTES + RIG_MINUTES) + shapes * SHAPE_SECONDS / 60
                 + played * CASE_SECONDS / 60 + BRING_MINUTES, 1)


def flat_plan():
    """recipe.FLAT_WALK's scene-made clip on its flat floor (score/stages/scene_clips plan_of)."""
    import trimesh
    from score.stages import scene_clips
    floor = trimesh.creation.box(bounds=recipe.FLAT_FLOOR).triangles.copy()
    plan, why = scene_clips.plan_of(recipe.FLAT_WALK, {"Structure/floor": floor})
    if why is not None:
        raise SystemExit(f"the flat walk has no plan: {why}")
    if plan["clip"] != recipe.FLAT_CLIP:
        raise SystemExit(f"the flat walk's clip is {plan['clip']}, recipe.FLAT_CLIP {recipe.FLAT_CLIP}")
    return plan


def job_template():
    """What every case's job.json holds beside its person: the sim body's rate, gravity, residual and adjust."""
    from score.stages import sim_body
    return {"rate": sim_body.RATE, "gravity": GRAVITY,
            "residual": {"force": sim_body.RESIDUAL_FORCE, "moment": sim_body.RESIDUAL_MOMENT},
            "adjust": {"move most m": sim_body.MOVE_MOST, "turn most deg": sim_body.FOLLOWED,
                       "follows deg": sim_body.FOLLOWED}}


def make_folder(folder, case_set="level1"):
    """The make folder characters.py runs: in/spec.json (naming the recipe set it makes, so the set's key is its own),
    the flat walk's constraints, in/job.json, in/code/."""
    from score.stages import scene_clips
    scene_clips.make_folder(folder, [flat_plan()], NODE)
    spec = json.loads((folder / "in" / "spec.json").read_text())
    spec.update(name=NODE, program=PROGRAM, steps=STEPS, clips=recipe.rig_clips(), set=case_set,
                approved="the owner's spend yes (SCORE_SPEND_TICKET)")
    (folder / "in" / "spec.json").write_text(json.dumps(spec, indent=1))
    (folder / "in" / "job.json").write_text(json.dumps(job_template(), indent=1))
    (folder / "in" / "code").mkdir()
    shutil.copy2(BODY_CODE, folder / "in" / "code" / "_body.py")
    return folder


def key_of(folder):
    """The set's key: the sha256 of what makes it (recipe.py, on_machine.py, the rig code, the make folder's in/)."""
    digest = hashlib.sha256()
    for path in [*MADE_BY, *sorted(path for path in (folder / "in").rglob("*") if path.is_file())]:
        digest.update(path.name.encode() + b"\0" + path.read_bytes())
    return digest.hexdigest()[:32]


def made(folder, options):
    """characters.py run on the make folder (priced only under --dry-run); whether it ended well."""
    command = [sys.executable, str(CHARACTERS), str(folder), "--who", options.who, "--minutes", str(minutes()),
               *(["--classes", options.classes] if options.classes else []),
               *(["--dry-run"] if options.dry_run else [])]
    return subprocess.run(command).returncode == 0


def whole(out):
    """Why out/ is not a whole case set (every recipe case's job.json and targets.npz, cases.json, split.json,
    rig.npz), or None."""
    if not (out / "cases.json").is_file():
        return f"{out} holds no cases.json: see {out / 'chain.log'} and {out / 'make.json'}"
    cases = json.loads((out / "cases.json").read_text())
    wanted = {f"{body}_{clip}" for body in recipe.bodies() for clip in recipe.CASE_CLIPS}
    lacking = sorted(wanted - set(cases)) + sorted(case for case, job in cases.items()
                                                    if not (out / job).with_name("targets.npz").is_file())
    if lacking or not (out / "split.json").is_file() or not (out / "rig.npz").is_file():
        return f"{out}: {len(lacking)} cases lacking ({', '.join(lacking[:5])}), or no split.json or rig.npz"
    return None


def kept(out, key, case_set="level1"):
    """out/ stored as one output, its blobs in the store bucket, its record under NODE naming its recipe set (level1
    or range, so each set is found by name beside the others); the output's hash."""
    from score.store import Store, offload
    offload.install()
    store, bucket = Store.default(), offload.open_bucket()
    output = store.put_tree(out)
    shas = sorted(set(store.listing(output).values()))
    for sha in shas:
        offload.push(store.objects.path(f"blobs/{sha}"), sha, bucket)
    store.write_record(NODE, key, {"output": output, "set": case_set, "blobs in the bucket": len(shas),
                                   "cases": len(json.loads((out / "cases.json").read_text())),
                                   "finished": datetime.datetime.now(datetime.timezone.utc).isoformat(
                                       timespec="seconds")})
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--who", required=True, help="the session asking")
    parser.add_argument("--classes", help="capability classes, comma separated (default: the characters kind's)")
    parser.add_argument("--dry-run", action="store_true", help="price it, rent nothing")
    parser.add_argument("--set", default="level1", choices=sorted(recipe.SETS),
                        help="the recipe's case set: level1 (level 1's own) or range (DIAL's range of motion)")
    parser.add_argument(detached.FLAG, action="store_true", help="progress to a log, one result line at the end")
    options = parser.parse_args()
    if options.detach:
        detached.relaunch(sys.argv, "level1-caseset", [])
    from score.store import Store
    recipe.use(options.set)
    folder = make_folder(Store.default().making(NODE), options.set)
    key = key_of(folder)
    print(f"{NODE} {key}: {len(recipe.bodies())} bodies x {len(recipe.CASE_CLIPS)} clips, about {minutes()} min "
          f"on one card; make folder {folder}", flush=True)
    if not made(folder, options):
        raise SystemExit(f"characters.py failed; the make folder is left for its log: {folder}")
    if options.dry_run:
        shutil.rmtree(folder)
        print("priced, nothing rented", flush=True)
        return
    broken = whole(folder / "out")
    if broken:
        raise SystemExit(f"not a whole case set, nothing kept: {broken}")
    output = kept(folder / "out", key, options.set)
    shutil.rmtree(folder)
    print(f"{NODE} {key}: kept as output {output}, its blobs in the store bucket", flush=True)


if __name__ == "__main__":
    main()
