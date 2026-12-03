"""Level 1's case set filmed on rented cards (render_case.py, one blender_cloud job a case; the owner's limits, the
clearance, the watchdog, the self-delete, the delete and the ledger are blender_cloud.py's and batch.py's):

    .venv/bin/python tools/casevideo/cloud.py <run folder> <out> --who "<session>" [--cases '<pattern>,...'] \
        [--classes gpu-24gb,...] [--samples N] [--frames <first>:<end>] [--planned] [--dry-run] [--detach]

<run folder> is a laid level 1 run folder (tools/cloud/level1/caseset/run_folder.py): its cases.json ({case: its
job.json}), each case's targets.npz beside its job.json, as the set lays them. --planned takes the recipe's cases at
the places run_folder.py lays them (cases/<body>/<clip>/job.json), to price the set before it is laid: only with
--dry-run. Each case comes back to <out>/<case>/ (render_case.py says what is in it); a case with its done.json there
is no job. The job files are written to <out>/jobs/.

A job's minutes come from its clip's seconds as the case set's recipe asks them (recipe.SENTENCES, people/clips.py's
walking), never from its targets, which are read-only links to the store bucket fetched on their first read: pricing
downloads nothing. They are an estimate (FRAME_SECONDS, JOB_MINUTES) until a batch's done.json files measured them.
--samples sets Cycles' samples (SAMPLES) and --frames cuts each case's video (a proof); a job's minutes
follow both.

Spending: it rents only inside a cleared run (SCORE_SPEND_TICKET, or the owner's spend yes under `override`), as
every renting call. --dry-run checks and prices the call and rents nothing.
"""
import argparse
import fnmatch
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cloud"), str(HERE.parent / "cloud/level1/caseset")]

import _case  # noqa: E402
import blender_cloud  # noqa: E402
import recipe  # noqa: E402

CLASSES = ("gpu-24gb", "gpu-48gb")
SCRIPT = HERE / "render_case.py"
# One video frame of one view on a 24 GB card (Cycles, 720 x 1280, denoised on the card): FRAME_SECONDS plus
# SAMPLE_SECONDS a sample, measured on an L4 2026-12-03 (g01_squat's first 20 frames in three views: 48 samples in
# 62.6 s, 16 in 30.1 s, each with ~8 s of Blender start). JOB_MINUTES is the job's start, skinning, scene and the
# videos' encoding; HEADROOM because a job past its minutes is stopped and its whole render lost.
FRAME_SECONDS = 0.10
SAMPLE_SECONDS = 0.017
SAMPLES = 16  # 16 and 48 denoised show no difference a person can see (2026-12-03): 16 is a third of the time
JOB_MINUTES = 1.0
HEADROOM = 1.5
WALKING_SECONDS = 5.0  # people/clips.py's walking, the case set's rigwalk
UNKNOWN_SECONDS = max(seconds for _, seconds in recipe.SENTENCES.values())  # the flat walk's: not in the recipe


def clip_seconds(case):
    """The seconds of the clip a case (`<body>_<clip>`, both holding underscores) plays, as its recipe asks them."""
    named = max((name for name in recipe.CASE_CLIPS if case.endswith(f"_{name}")), key=len, default=None)
    clip = recipe.CASE_CLIPS.get(named)
    if clip in recipe.SENTENCES:
        return recipe.SENTENCES[clip][1]
    return WALKING_SECONDS if clip == "walking" else UNKNOWN_SECONDS


def minutes(case, samples=SAMPLES, frames=None):
    """A case's job minutes: its video frames (all, or `frames` = (first, end)) in every view at `samples`, plus
    JOB_MINUTES, with HEADROOM."""
    count = int(clip_seconds(case) * _case.RATE) + 1
    if frames is not None:
        count = max(0, min(count, frames[1]) - frames[0])
    per_frame = FRAME_SECONDS + SAMPLE_SECONDS * samples
    return round(HEADROOM * (JOB_MINUTES + count * len(_case.VIEWS) * per_frame / 60.0), 1)


def proof(options):
    """(samples, (first, end) or None) asked on the command line."""
    frames = tuple(int(part) for part in options.frames.split(":")) if options.frames else None
    return options.samples, frames


def laid(run):
    """A run folder's cases: {case: its job.json}, each path taken from the run folder when relative."""
    return {case: run / path for case, path in json.loads((run / "cases.json").read_text()).items()}


def planned(run):
    """The recipe's cases at the places run_folder.py lays them in `run`: {case: its job.json}."""
    return {f"{body}_{clip}": run / "cases" / body / clip / "job.json"
            for body in recipe.bodies() for clip in recipe.CASE_CLIPS}


def still_to_make(cases, out, patterns=("*",)):
    """The asked cases ({case: job.json}) with no done.json in `out`."""
    return {case: job for case, job in cases.items()
            if any(fnmatch.fnmatch(case, pattern) for pattern in patterns) and not (out / case / "done.json").exists()}


def job(case, job_path, out, samples=SAMPLES, frames=None):
    """One case's job for blender_cloud.py: render_case.py on its job.json and the targets.npz beside it (the set's
    layout), its folder brought back."""
    asked = [f"--samples={samples}", *([f"--frames={frames[0]}:{frames[1]}"] if frames else [])]
    return blender_cloud.job_of(SCRIPT, [job_path, out / case, f"--case={case}", *asked],
                                [job_path, job_path.parent / "targets.npz"], [out / case],
                                minutes(case, samples, frames))


def written(left, out, samples=SAMPLES, frames=None):
    """Each case's job file in <out>/jobs/."""
    folder = out / "jobs"
    folder.mkdir(parents=True, exist_ok=True)
    paths = []
    for case, job_path in sorted(left.items()):
        path = folder / f"{case}.json"
        path.write_text(json.dumps(job(case, job_path, out, samples, frames), indent=1))
        paths.append(path)
    return paths


def command(paths, options):
    """blender_cloud.py's call for the job files."""
    return [str(blender_cloud.cloud_python()), str(blender_cloud.HERE / "blender_cloud.py"), *map(str, paths),
            "--who", options.who, "--classes", options.classes,
            *(["--dry-run"] if options.dry_run else []), *(["--detach"] if options.detach else [])]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("run", type=pathlib.Path, help="a laid level 1 run folder")
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--who", required=True)
    parser.add_argument("--cases", dest="patterns", default="*", help="case name patterns, comma separated")
    parser.add_argument("--classes", default=",".join(CLASSES))
    parser.add_argument("--samples", type=int, default=SAMPLES, help="Cycles' samples a pixel")
    parser.add_argument("--frames", default=None, help="<first>:<end> of each case's video frames (a proof)")
    parser.add_argument("--planned", action="store_true", help="the recipe's cases, before the run folder is laid")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--detach", action="store_true")
    options = parser.parse_args()
    if options.planned and not options.dry_run:
        raise SystemExit("--planned prices the set before it is laid: only with --dry-run")
    run, out = options.run.resolve(), options.out.resolve()
    found = planned(run) if options.planned else laid(run)
    left = still_to_make(found, out, options.patterns.split(","))
    samples, frames = proof(options)
    print(f"casevideo: {len(found)} cases, {len(left)} still to film, about "
          f"{sum(minutes(case, samples, frames) for case in left):.0f} card minutes", flush=True)
    if not left:
        return 0
    return subprocess.run(command(written(left, out, samples, frames), options)).returncode


if __name__ == "__main__":
    sys.exit(main())
