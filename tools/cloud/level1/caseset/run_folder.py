"""A level 1 run folder (MOTOR's `python -m motor.level1 <run dir>`, ../cloud.py's <run>) laid from a kept case set
(cloud.py), for one MOTOR commit and one model body:

    .venv/bin/python tools/cloud/level1/caseset/run_folder.py <run dir> --motor <MOTOR checkout> --commit <sha> \
        --table <table.json> --body research|commercial [--cases <stored output>] [--tuned <level 1 run dir>]

The run folder gets src/ (`git archive` of the commit: the run's frozen code, which its machine runs), cases/<body>/
<clip>/ (each case's targets.npz, a read-only link to its stored blob, fetched from the store bucket on its first read,
and its job.json given the run's "model" <run>/src/vendor/myofullbody, the "body" asked and its targets' path here:
the set names none of them, MOTOR refusing a run whose cases name two bodies), cases.json ({case: its job.json}),
split.json and rig.npz from the set, and table.json copied from --table. --cases names the set's stored output; the
newest record under cloud.NODE without it. --tuned copies a finished level 1 run's result_weights.json and
result_shifts.json in as seed_weights.json and seed_shifts.json, so a seeds-only batch solves at that run's tuned
global weights and end shifts instead of level 1's starting ones (on_machine.MOTOR_SEED_SCRIPT). A run folder already
there is refused.
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tarfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3])]

BODIES = ("research", "commercial")  # MOTOR's myo.BODIES
MODEL = pathlib.PurePosixPath("vendor/myofullbody")  # MyoFullBody in a MOTOR tree


def run_job(job, model, body, targets):
    """A case's job.json for a run: `model` and `body` named, its person's targets at `targets`."""
    if body not in BODIES:
        raise ValueError(f"no model body {body!r}: {', '.join(BODIES)}")
    return {**job, "model": str(model), "body": body, "people": [{**job["people"][0], "targets": str(targets)}]}


def laid(run, store, output, body, model):
    """The stored set `output` laid in `run` for `body` and `model`: cases/, cases.json, split.json, rig.npz;
    {case: its job.json}."""
    listing = store.listing(output)
    found = {}
    for case, job_name in store.read_file(output, "cases.json").items():
        stored_folder = pathlib.PurePosixPath(job_name).parent
        folder = run / stored_folder
        targets = folder / "targets.npz"
        store.place_blob(listing[str(stored_folder / "targets.npz")], targets)
        job = run_job(store.read_file(output, job_name), model, body, targets)
        (folder / "job.json").write_text(json.dumps(job))
        found[case] = str(folder / "job.json")
    (run / "cases.json").write_text(json.dumps(found, indent=1))
    for name in ("split.json", "rig.npz"):
        store.place_blob(listing[name], run / name)
    return found


def tuned_into(run, tuned):
    """A finished level 1 run's tuned global weights and end shifts copied into `run` as the seeds' own."""
    for name in ("weights", "shifts"):
        shutil.copy2(tuned / f"result_{name}.json", run / f"seed_{name}.json")


def archived(src, motor, commit):
    """The MOTOR commit's tree unpacked into `src` (`git archive`)."""
    src.mkdir(parents=True)
    with subprocess.Popen(["git", "-C", str(motor), "archive", commit], stdout=subprocess.PIPE) as process:
        with tarfile.open(fileobj=process.stdout, mode="r|") as archive:
            archive.extractall(src, filter="data")
    if process.returncode:  # set once the with block has waited for git
        raise SystemExit(f"git archive {commit} in {motor} failed (exit {process.returncode})")


def newest(store):
    """The newest kept case set's output."""
    import cloud
    records = store.records(cloud.NODE)
    if not records:
        raise SystemExit(f"no case set kept under {cloud.NODE}: make one with cloud.py")
    return records[-1]["output"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("run", type=pathlib.Path)
    parser.add_argument("--motor", type=pathlib.Path, required=True, help="a MOTOR checkout holding the commit")
    parser.add_argument("--commit", required=True)
    parser.add_argument("--table", type=pathlib.Path, required=True, help="the starting landmark rows")
    parser.add_argument("--body", choices=BODIES, required=True)
    parser.add_argument("--cases", help="the case set's stored output (default: the newest kept)")
    parser.add_argument("--tuned", type=pathlib.Path,
                        help="a finished level 1 run whose result weights and end shifts the seeds are solved at")
    options = parser.parse_args()
    run = options.run.resolve()
    if options.tuned and not all((options.tuned / f"result_{name}.json").is_file() for name in ("weights", "shifts")):
        raise SystemExit(f"{options.tuned} holds no result_weights.json and result_shifts.json: not a finished run")
    if run.exists():
        raise SystemExit(f"{run} is there already: a run folder is laid once")
    from score.store import Store, offload
    offload.install()
    store = Store.default()
    output = options.cases or newest(store)
    archived(run / "src", options.motor, options.commit)
    model = run / "src" / MODEL
    if not model.is_dir():
        raise SystemExit(f"MOTOR {options.commit} holds no {MODEL}")
    found = laid(run, store, output, options.body, model)
    shutil.copy2(options.table, run / "table.json")
    if options.tuned:
        tuned_into(run, options.tuned)
    print(f"{run}: {len(found)} cases of set {output}, body {options.body}, MOTOR {options.commit}", flush=True)


if __name__ == "__main__":
    main()
