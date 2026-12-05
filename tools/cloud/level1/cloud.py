"""Sim body's level 1 (#70, score/stages/sim_body/inside/evaluation/level1.py) on a rented card machine instead of this
PC, through blender_cloud.py's machine path (the owner's limits, the watchdog, the self-delete, the delete, the ledger):
one batch a held job of at most BATCH_MINUTES, its outputs brought back every --bring-every minutes and at its end, the
next batch resuming from the checkpoint brought back.

    ~/.farm-factory-props/env/bin/python tools/cloud/level1/cloud.py <run dir> --seeds <seeds root> --who "<session>" \
        [--batches 1] [--minutes 230] [--every 3] [--bring-every 20] [--classes gpu-80gb-x2-48c,...] [--dry-run] [--detach]

Spending: it rents only inside a cleared run (SCORE_SPEND_TICKET, or the owner's spend yes under `override`), as every
renting call (score.adapters.compute.require_cleared); a batch past the owner's limits (4 h, EUR 60) is refused.

- Carried up, at the same absolute paths (blender_cloud: 8 MB and more through the object store, once): every entry of
  the run folder but LEFT_HERE (its latest evaluations, this PC's pid, the batches' job files) (its src/, the run's frozen code, which the machine runs), the seeds root, and every
  absolute path the cases' job.json files name, those under the cases' common data folder as that one folder (the
  MyoFullBody model folder on its own).
- Brought back (every --bring-every minutes while it runs, and at its end, also when it fails or is stopped):
  BROUGHT (checkpoint.jsonl, check.jsonl, steps.jsonl, level1.log, the results), the run's slice of SCORE's store
  (<run>/home/store: every seed, evaluation and block the machine made, kept by `evaluation.stored`) and the seeds root
  (built on the machine as the first batch's first step when it lacks a case's seed: on_machine.py).
- The slice (#70, owner 2026-11-03: level 1's pieces in SCORE's store, never cleared): before a batch it is given the
  store's marks of the seeds root's cases (`stored.exported`), so the machine makes only what is missing; after it
  (and before the next, for a batch cut off here) every piece it brought is put into this PC's store
  (`stored.merged`, SCORE_LEVEL1_STORE else PROPS_HOME's: the first make of a key stands) and the slice removed.
  Evaluation folders older than the newest KEEP_EVALS are then removed here (views: their pieces are in the store).
- The machine: kind `sim-body-l1` (capacity.py: the most cores beside a card first; level 1 is held by processor
  time, two threads a body), the job's env newton_env.sh (built there in a few minutes), its card queue sized to its
  card and every tuning body at once (`--processes`, when the run's own level1.py takes it): on_machine.py.
- Batches run one after another up to --batches; the chain ends early when held_out.json comes back (level 1 settled),
  when a batch fails, or when a batch added no checkpoint line (never a loop). `stop-batch` through the agents' door
  stops it like any batch: the job's outputs come back as it ends.
"""
import argparse
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import blender_cloud  # noqa: E402
import detached  # noqa: E402

KIND = "sim-body-l1"
CLASSES = ("gpu-80gb-x2-48c", "gpu-80gb-x2", "gpu-80gb")
ENV = blender_cloud.REPO / "score/stages/physics/inside/newton_env.sh"
LAUNCHER = HERE / "on_machine.py"
LEVEL1 = "score/stages/sim_body/inside/evaluation/level1.py"
MOTOR_LEVEL1 = "motor/level1/__main__.py"  # a run frozen from MOTOR (MOTOR #23): on_machine.py runs it in MOTOR's Python
# On the cluster a MOTOR run's job runs in the newton-mj4 image, whose /opt/newton holds MOTOR's pins (Newton 4430544f,
# MuJoCo 4.0.1, its MuJoCo Warp): the pod has no git to build MOTOR's own env from its lock (2026-12-03).
MOTOR_IMAGE = "newton-mj4"
MOTOR_IMAGE_PYTHON = "/opt/newton/bin/python"
STORED = blender_cloud.REPO / "score/stages/sim_body/inside/evaluation/stored/__init__.py"
SLICE = "home"  # <run>/home/store: the machine's SCORE_LEVEL1_STORE (on_machine.py)
# The owner's 4 h a batch less blender_cloud's SETUP_MINUTES and a little; level 1 stops STOP_EARLY minutes before
# the job's end, so its outputs come back before the machine must go.
BATCH_MINUTES = 230
STOP_EARLY = 15
BRING_EVERY = 20
# On the cluster a batch's one output beside the seeds: what it made of BROUGHT and the slice, copied in by on_machine
# (the cluster's runtime fails a job on a declared output it did not make, and level 1 writes its results and check
# only as it goes; 2026-12-04, every cluster batch failed at its end on "the command made no check.jsonl").
GATHERED = "gathered"
LEFT_HERE = ("evals", "start.pid", "cloud", GATHERED)  # cloud/: the batches' job files here
BROUGHT = ("checkpoint.jsonl", "check.jsonl", "steps.jsonl", "level1.log", "result_table.json", "result_weights.json",
           "result_shifts.json", "held_out.json")
KEEP_EVALS = 2


def named_paths(value):
    """Every absolute path a job.json's value names that exists here."""
    if isinstance(value, dict):
        return {path for item in value.values() for path in named_paths(item)}
    if isinstance(value, list):
        return {path for item in value for path in named_paths(item)}
    if isinstance(value, str) and value.startswith("/") and pathlib.Path(value).exists():
        return {pathlib.Path(value)}
    return set()


def carried(run, seeds):
    """What the machine reads, each at its path: the run's entries but LEFT_HERE, the seeds root, the cases' data
    folder (their job.json files' common folder) and every other path their job.json files name."""
    jobs = [pathlib.Path(path) for path in json.loads((run / "cases.json").read_text()).values()]
    data = pathlib.Path(os.path.commonpath([job.parent for job in jobs]))
    named = set().union(*(named_paths(json.loads(job.read_text())) for job in jobs))
    outside = {path for path in named if not path.is_relative_to(data)}
    entries = [path for path in sorted(run.iterdir()) if path.name not in LEFT_HERE]
    return [*entries, seeds, data, *sorted(outside)]


def processes(run):
    """Every tuning body at once, when the run's own level 1 takes --processes; None for a run frozen before."""
    takes = (run / "src" / MOTOR_LEVEL1).is_file() or "--processes" in (run / "src" / LEVEL1).read_text()
    return len(json.loads((run / "split.json").read_text())["tuning"]) if takes else None


def job(run, seeds, minutes, every, bring_every, seeds_only=False):
    """The batch's one job for blender_cloud.py: on_machine.py in the Newton env, its outputs brought back as it runs;
    with `seeds_only` the machine makes the cases' seeds and stops."""
    arguments = [run, "--seeds", seeds, "--minutes", minutes - STOP_EARLY, "--every", every,
                 *(["--seeds-only"] if seeds_only else [])]
    wide = processes(run)
    cluster = blender_cloud.provider.on_cluster(KIND)
    imaged = (run / "src" / MOTOR_LEVEL1).is_file() and cluster
    made = [*BROUGHT, SLICE]
    gathering = ["--gather", run / GATHERED, *(f"--bring={name}" for name in made)] if cluster else []
    found = blender_cloud.job_of(LAUNCHER, [*arguments, *(["--processes", wide] if wide else []),
                                            *(["--python", MOTOR_IMAGE_PYTHON] if imaged else []), *gathering],
                                 carried(run, seeds),
                                 [run / GATHERED, seeds] if cluster else [*(run / name for name in made), seeds],
                                 minutes, env=ENV)
    return {**found, "bring_every": bring_every, **({"image": MOTOR_IMAGE} if imaged else {})}


def lines(path):
    return len(path.read_text().splitlines()) if path.exists() else 0


def pruned(run):
    """The run's evaluation folders here but the newest KEEP_EVALS (and every other kind of folder) removed."""
    evaluations = sorted(path for path in (run / "evals").glob("e[0-9]*") if path.is_dir())
    for path in evaluations[:-KEEP_EVALS]:
        shutil.rmtree(path)


def stored_module():
    """`evaluation.stored` of this checkout (standard library and score.store), loaded from its file."""
    spec = importlib.util.spec_from_file_location("level1_stored", STORED)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def brought_back(run, stored, store):
    """The run's slice, when one came back, put into `store` (the first make of a key stands) and removed; how many
    pieces were new there."""
    home = run / SLICE
    if not (home / "store" / "objects").is_dir():
        return 0
    count = stored.merged(stored.Store.in_folder(home / "store"), store)
    shutil.rmtree(home)
    return count


def unpacked(run):
    """A cluster batch's GATHERED folder's entries put in the run folder in place of its own, the folder removed; how
    many (0 when no such folder came back)."""
    folder = run / GATHERED
    if not folder.is_dir():
        return 0
    entries = sorted(folder.iterdir())
    for entry in entries:
        target = run / entry.name
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
        entry.rename(target)
    folder.rmdir()
    return len(entries)


def sliced(run, seeds, stored, store):
    """The run's slice made for a batch: a slice left from a batch cut off here merged first, then the store's marks
    of the seeds root's cases put in it; how many."""
    brought_back(run, stored, store)
    return stored.exported(store, stored.Store.in_folder(run / SLICE / "store"), seeds)


def batch(run, seeds, options):
    """One batch through blender_cloud.py; whether it ended well."""
    stored = stored_module()
    store = stored.default_store()
    print(f"slice: {sliced(run, seeds, stored, store)} seeds' marks given to the machine", flush=True)
    folder = run / "cloud"
    folder.mkdir(exist_ok=True)
    path = folder / f"{time.strftime('%Y%m%d-%H%M%S')}.json"
    path.write_text(json.dumps(job(run, seeds, options.minutes, options.every, options.bring_every,
                                   getattr(options, "seeds_only", False)), indent=1))
    command = [str(blender_cloud.cloud_python()), str(blender_cloud.HERE / "blender_cloud.py"), str(path), "--who",
               options.who, "--classes", options.classes, "--kind", KIND, *(["--dry-run"] if options.dry_run else [])]
    ended = subprocess.run(command).returncode == 0
    unpacked(run)
    print(f"slice: {brought_back(run, stored, store)} pieces new in the store", flush=True)
    pruned(run)
    return ended


def chain(run, seeds, options, one=batch):
    """Up to --batches batches; why the chain ended."""
    for number in range(options.batches):
        before = lines(run / "checkpoint.jsonl")
        if not one(run, seeds, options):
            return f"batch {number + 1} failed: its log is under blender_cloud's batches"
        if options.dry_run:
            return "priced, nothing rented"
        if getattr(options, "seeds_only", False):
            return f"seeds made: {seeds}"
        if (run / "held_out.json").exists():
            return f"level 1 settled in batch {number + 1}: {run / 'held_out.json'}"
        if lines(run / "checkpoint.jsonl") <= before:
            return f"batch {number + 1} added no checkpoint line: stopped"
    return f"{options.batches} batches ran; resume with another call"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("run", type=pathlib.Path)
    parser.add_argument("--seeds", type=pathlib.Path, required=True, help="the run's seeds root (level1.py --card)")
    parser.add_argument("--who", required=True)
    parser.add_argument("--batches", type=int, default=1)
    parser.add_argument("--minutes", type=float, default=BATCH_MINUTES, help="a batch's job minutes")
    parser.add_argument("--every", type=int, default=3)
    parser.add_argument("--bring-every", type=float, default=BRING_EVERY)
    parser.add_argument("--classes", default=",".join(CLASSES))
    parser.add_argument("--dry-run", action="store_true", help="price the first batch, rent nothing")
    parser.add_argument("--seeds-only", action="store_true", help="one batch that makes the cases' seeds (their "
                        "angles.npz) and stops: no level 1 tuning")
    parser.add_argument(detached.FLAG, action="store_true", help="progress to a log, one result line at the end")
    options = parser.parse_args()
    run = options.run.resolve()
    if options.detach:
        detached.relaunch(sys.argv, "level1-cloud", [run / name for name in BROUGHT])
    if not any((run / "src" / entry).is_file() for entry in (LEVEL1, MOTOR_LEVEL1)):
        raise SystemExit(f"{run} holds no frozen code at src/{LEVEL1} or src/{MOTOR_LEVEL1}: a level 1 run runs its "
                         "own src")
    seeds = options.seeds.resolve()
    seeds.mkdir(parents=True, exist_ok=True)  # an input of every batch: a root not there yet fails its upload (rsync 23)
    print(chain(run, seeds, options), flush=True)


if __name__ == "__main__":
    main()
