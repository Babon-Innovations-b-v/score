"""A generated person's render or cloth run on the cluster instead of this PC's card (#223; owner, 2026-11-30: "why does
the rendering take so long if we're doing the rendering on scale way anyway"): a Blender script's stills and film
frames split over several card pods side by side, a Newton script on a card pod, or a person build step (head.py,
the hair step, body.py) as a Python module on a pod, its inputs and outputs through the job store (cluster_jobs: every file up once by its sha256), the outputs brought back to the paths they were named at.

    SCORE_SPEND_TICKET="override <name>" <the cluster's SCORE_K8S_* variables> \
    .venv/bin/python tools/cloud/people_cloud.py <spec.json> --who "<session>" [--detach] [--resume <run>]

A spec:
    {"engine": "blender",                  blender: the blender image's Blender (5.0.1), Cycles on the card with its
                                           kernel cache; newton: the newton-mj4 image's Python (Newton 1.9);
                                           python: the runner image's Python (this PC's uv.lock) running `module`
     "script": "/abs/render5.py",          the script, sent up with every file of its folder (blender, newton)
     "module": "tools.characters.generated.body",  python: the module run with `-m` in this checkout's code
     "code": ["tools/characters", "data/people"],  python: the repo paths the module imports and reads
     "args": ["/abs/...", "1024"],         what follows its `--` (blender) or its name (newton)
     "inputs": ["/abs/folder", "/abs/file"],  files and folders it reads, at the same paths up there
     "outputs": ["/abs/out"],              files and folders it writes, brought back to the same paths here
     "expect": ["/abs/out/a.png", ...],    every file the whole run makes (all shares), checked after it
     "pods": 8,                            card pods side by side (default 1)
     "share": "6/10",                      only this share's items, split over the pods (default: every item)
     "minutes": 40,                        about how long one pod's share runs
     "image": "newton-mj4",                its job image's kind in images.json (default: its engine's, ENGINES)
     "classes": ["gpu-24gb"],              classes in order (default: the L4, then the L40S when no L4 node comes
                                           (CLASSES); a python step a 48-core processor node, PYTHON_CLASSES)
     "memory": "16Gi", "cpu": "4"}         what its pod asks for (a python step's default PYTHON_POD: body.py peaks
                                           near 12 GB; the others' the job layer's card pod, manifests.REQUESTS)

Each pod runs the whole script with SCORE_SHARE="<k>/<n>" set (k from 0): a script that splits renders item i only
when i % n == k (`in_share`, copied into the script, which runs in Blender's own Python), and every pod's outputs
come back into the same folders, so the shares' frames land side by side. A share that fails is said by its number;
the others' outputs still come back. Every file in `expect` must be here after the run, else it fails naming the
missing ones (a spec without `expect` is refused before anything runs): a short return is never a success.
`--resume <run>` brings back an already finished run's outputs (its runner died before it did) through the door's
own bring-back, no pod started, checked and summed up the same way. A spec with `"share": "k/n"` renders only share k
of n (an earlier run's share that ran out of time), split over its pods: pod j takes SCORE_SHARE="<k + j*n>/<n*pods>",
so the pods hold exactly that share's items between them. A python step runs with HOME set to this PC's home, so the
home caches it reads (SOMA under ~/.cache/gemx-check, ICT-FaceKit under ~/.cache/score, the clips rig, the library),
sent as inputs at their own paths, are found where it looks. The one
summary line gives the wall minutes, the pods and the euros the
submitter booked for the run (its ledger rows). The cluster's nodes go when idle (its autoscaler); nothing here holds
one after the run.
"""
import argparse
import json
import os
import pathlib
import shlex
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "k8s"))

import detached  # noqa: E402

KIND = "blender"  # the ledger's kind for the run, as blender_cloud books its cluster runs
CLASSES = ("gpu-24gb", "gpu-48gb")  # a render or cloth pod: the L4, widened to the L40S when no L4 node comes (#223)
PYTHON_CLASSES = ("gpu-24gb", "gpu-48gb")  # a python step: numpy alone, but the CPU pools are in stock shortage and parked, so it takes a card node with room (2026-12-01)
KERNELS = "blender-5.0.1"  # the blender image's compiled card kernels (blender_cloud.CLUSTER_KERNELS)
ENGINES = {"blender": "blender", "newton": "newton-mj4", "python": "runner"}  # engine: its job image (tools/cloud/images);
# newton on newton-mj4 (Newton 1.9): the man's walk held all 166 frames with 5% fewer crossings than on 1.7 (2026-12-01)
PYTHON = "/opt/score/env/bin/python"  # the runner image's environment (uv.lock's, as this PC's .venv)
PYTHON_POD = {"memory": "16Gi", "cpu": "4"}  # a python step's pod: body.py peaks at 10 to 12 GB (2026-12-01)


def in_share(index, share=None):
    """Whether item `index` is this pod's under SCORE_SHARE="k/n" (every item when it is unset)."""
    share = share if share is not None else os.environ.get("SCORE_SHARE", "0/1")
    mine, count = (int(word) for word in share.split("/"))
    return index % count == mine


def command_of(spec):
    """The script's command in its engine's image."""
    arguments = [str(argument) for argument in spec.get("args", ())]
    if spec["engine"] == "blender":
        return ["/opt/blender/blender", "-b", "-setaudio", "None", "--python-exit-code", "1", "--python",
                spec["script"], "--", *arguments]
    if spec["engine"] == "python":
        return [PYTHON, "-m", spec["module"], *arguments]
    return ["newton-run", spec["script"], *arguments]


def jobs_of(spec):
    """One cluster job a pod: the same command, inputs and outputs, its share named in SCORE_SHARE."""
    if spec.get("engine") not in ENGINES:
        raise SystemExit(f"engine {spec.get('engine')!r}: one of {', '.join(ENGINES)}")
    refuse_unplaceable(spec)
    pods = int(spec.get("pods", 1))
    mine, count = (int(word) for word in spec.get("share", "0/1").split("/"))
    inputs = [*script_folder(spec), *(str(path) for path in spec.get("inputs", ()))]
    jobs = []
    for number in range(pods):
        job = {"command": command_of(spec), "code": list(spec.get("code", ())), "inputs": inputs,
               "outputs": [str(path) for path in spec.get("outputs", ())], "minutes": float(spec.get("minutes", 30)),
               "env": {"SCORE_SHARE": f"{mine + number * count}/{count * pods}", "FARM_CYCLES_GPU": "1"}}
        if spec["engine"] == "blender":
            job["kernel_cache"] = KERNELS
        if spec["engine"] == "python":  # numpy on the processor: no card reserved, so several share a card node
            job["env"]["HOME"] = str(pathlib.Path.home())
            job["cards"] = 0
        job.update({key: str(value) for key, value in pod_of(spec).items()})
        jobs.append(job)
    return jobs


def pod_of(spec):
    """The memory and cpu a spec's pod asks for: the spec's own, else PYTHON_POD for a python step and the job
    layer's card default (manifests.REQUESTS) for the others."""
    asked = {key: spec[key] for key in PYTHON_POD if key in spec}
    return {**(PYTHON_POD if spec["engine"] == "python" else {}), **asked}


def refuse_unplaceable(spec):
    """SystemExit when the spec's pod asks more cores or memory than one node of any of its classes holds
    (provider.node_room), naming the ask and the most a node of them holds; nothing when a class's size is unknown.
    2026-12-02: specs asking memory 48Gi, then cpu 8, of the L4 alone (7.8 cores, 44.9 GiB a node) sat Pending
    for hours, the autoscaler saying only "Insufficient cpu"."""
    import provider
    import submitter

    asked = pod_of(spec)
    classes = classes_of(spec)
    rooms = [provider.node_room(name) for name in classes]
    if not asked or None in rooms:
        return
    cores = submitter.quantity(asked.get("cpu", "0"))
    memory = submitter.quantity(asked.get("memory", "0")) / 2 ** 30
    if any(cores <= room_cores and memory <= room_memory for room_cores, room_memory in rooms):
        return
    raise SystemExit(f"the spec's pod asks cpu {asked.get('cpu', 'default')} and memory "
                     f"{asked.get('memory', 'default')}: no node of {', '.join(classes)} holds it (the most one holds: "
                     f"{max(room[0] for room in rooms):g} cores, {max(room[1] for room in rooms):.1f} GiB)")


def script_folder(spec):
    """The folder of a blender or newton spec's script (sent up whole: its sibling imports), none for a python step,
    whose code is the spec's repo paths (`code`) and its module a name in them."""
    if spec["engine"] == "python":
        if not spec.get("module") or not spec.get("code"):
            raise SystemExit("a python step names its module and the repo paths it needs (`module`, `code`)")
        return []
    script = pathlib.Path(spec["script"])
    if not script.is_absolute() or not script.is_file():
        raise SystemExit(f"the script {script} is no file at an absolute path")
    return [str(script.parent)]


def expected(spec):
    """The spec's expected outputs as absolute paths; a spec naming none is refused."""
    paths = [pathlib.Path(path) for path in spec.get("expect") or ()]
    if not paths or not all(path.is_absolute() for path in paths):
        raise SystemExit("the spec's expect: every file the run makes, at absolute paths (none given or one relative)")
    return paths


def missing(spec):
    """The expected outputs that are not here."""
    return [path for path in expected(spec) if not path.is_file()]


def booked_euros(run_name):
    """The euros the submitter booked for the run (its ledger rows), or None when it booked none."""
    import ledger

    rows = [entry for entry in ledger.entries() if entry.get("batch") == run_name]
    return sum(float(entry.get("euros") or 0.0) for entry in rows) if rows else None


def image_of(spec):
    """The kind of the spec's job image: its own `image`, else its engine's (ENGINES)."""
    return spec.get("image") or ENGINES[spec["engine"]]


def classes_of(spec):
    """The classes the spec's pods may take, in order: its own `classes`, else its engine's default."""
    return list(spec.get("classes") or (PYTHON_CLASSES if spec["engine"] == "python" else CLASSES))


def run(spec, who):
    """The spec's pods as one cluster run; (the shares that failed, the run's name, its wall minutes)."""
    import cluster_jobs

    jobs = jobs_of(spec)
    run_name = cluster_jobs.run_id(f"people-{spec['engine']}")
    started = time.time()
    failed = cluster_jobs.run(KIND, jobs, who, classes_of(spec), image=image_of(spec),
                              parallel=len(jobs), name=run_name)
    return failed, run_name, (time.time() - started) / 60


def resume(spec, run_name):
    """An already finished run's outputs brought back through the door's own bring-back, no pod started (its runner
    died before bringing them, a PC restart of 2026-11-30); (the shares not done, the run's name, its wall minutes)."""
    import cluster_jobs

    helper = cluster_jobs.submitter.runtime()
    store = helper.cloud_store()
    started = time.time()
    backs = {str(number): cluster_jobs.output_entries(helper, run_name, str(number), job["outputs"])[1]
             for number, job in enumerate(jobs_of(spec))}
    failed = cluster_jobs.bring_back(helper, store, run_name, backs, backs)
    return failed, run_name, (time.time() - started) / 60


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("spec", type=pathlib.Path)
    parser.add_argument("--who", required=True, help="the session asking")
    parser.add_argument(detached.FLAG, action="store_true", help="progress to a log, one result line at the end")
    parser.add_argument("--resume", metavar="RUN", help="bring back the outputs of this finished run; no pod starts")
    options = parser.parse_args()
    spec = json.loads(options.spec.read_text())
    expected(spec)
    if options.detach:
        detached.relaunch(sys.argv, "people-cloud", spec.get("outputs", []))
    failed, run_name, minutes = resume(spec, options.resume) if options.resume else run(spec, options.who)
    euros = booked_euros(run_name)
    money = f"EUR {euros:.2f}" if euros is not None else "EUR not booked"
    gone = missing(spec)
    print(f"people-cloud: {run_name} {spec['engine']} {spec.get('module') or pathlib.Path(spec['script']).name}: "
          f"{int(spec.get('pods', 1)) - len(failed)} of {spec.get('pods', 1)} pods done in {minutes:.1f} min, "
          f"{len(expected(spec)) - len(gone)} of {len(expected(spec))} outputs back, {money}", flush=True)
    if failed or gone:
        named = ", ".join(str(path) for path in gone[:20]) + (f" and {len(gone) - 20} more" if len(gone) > 20 else "")
        raise SystemExit(f"shares failed: {', '.join(map(str, failed)) or 'none'}; "
                         f"{len(gone)} of {len(expected(spec))} expected outputs missing: {named or 'none'}; "
                         f"{shlex.join(command_of(spec))}")


if __name__ == "__main__":
    main()
