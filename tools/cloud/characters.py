"""Make people with the character maker's prop route on rented cards: one machine a person, its chain's steps
(prop_chain.py) run up there one after another, the made person brought back, the machines deleted (job
characters-full, 2026-10-09: no model runs on the owner's PC, and the character model steps had no cloud runner).

    .venv/bin/python tools/cloud/characters.py <make folder> [<make folder> ...] --who "<session>"
        [--classes gpu-24gb,gpu-80gb] [--hold] [--dry-run]

A make folder is ~/.farm-factory-motion/made/<name>/, written by tools/characters/maker/prop_person.py: `in/` holds
the spec and every file the chain reads. Up there the chain is tools/characters/maker/prop_chain.py; what it makes
comes back into the folder's `out/`, with `out/make.json` saying what each step did and how long it took. The people
are spread over machines (spread.py), one person a machine at a time; characters_setup.sh sets each machine up once
(about 14 minutes when it built six environments side by side, before the retired chain's three went).

The shipped person chain (chain.py's own steps) and rebuild.py, which draped kept looks again, were retired with the
garment designs (owner, 2026-10-21: all old stuff is retired).

--hold keeps the first machine after its people, for hands-on work over ssh, until the run folder holds `release`
(or `--minutes`, the run's time limit, has passed). A machine whose set-up failed is deleted, never held to mend: its
people are gaps, and mending is a new batch (#21).
The owner's limits, the self-delete, the watchdog, the delete and the ledger are batch.py's.
"""
import argparse
import json
import os
import pathlib
import shlex
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "props"))

import batch  # noqa: E402
import capacity  # noqa: E402
import ledger  # noqa: E402
import park  # noqa: E402
import pictures  # noqa: E402
import secret_store  # noqa: E402
import spread  # noqa: E402
from paths import REPO  # noqa: E402
import provider  # noqa: E402
from provider import cloud  # noqa: E402

KIND = "characters"
REMOTE = pathlib.PurePosixPath("/root/make")
# What of the repository the chain needs up there.
SHIPPED = ("tools", "vendor/kimodo", "vendor/sam3dbody-cpp")  # data/characters retired (37b54b3b): rsync failed on it
# Measured (paper/evidence/cloud/ledger.jsonl, the characters runs of 2026-10-09 on L4s): a machine's set-up took 14.1
# min at the median of 36 (24.8 at the longest); one person's chain 33 min at the median of 38 chains and 43.3 at the
# longest, so 43 a person (the chain's high) sizes the fleet and the estimate. The run's deadline is not these: it is
# the minutes the owner's limits allow (batch.priced, ledger.minutes_allowed), so a slow set-up or the longest chain
# still ends inside it.
SETUP_MINUTES = 14
PERSON_MINUTES = 43
# Room for the environments, CUDA and the Llama 3 encoder (sized when it held six, Hi3DGen's and klein's among them).
DISK_GB = 200
POLL_SECONDS = 30
# The programs a make folder may run, by the name its spec gives, each at its path under tools/characters: the maker's
# chain, the scene-made clips (score/stages/scene_clips) and level 1's case set (tools/cloud/level1/caseset).
PROGRAMS = {"prop_chain.py": "maker/prop_chain.py", "scene_clips.py": "clips/scene_clips.py",
            "level1_cases.py": "../cloud/level1/caseset/on_machine.py"}
# The characters_setup.sh steps a program needs when it needs fewer than all: level 1's case set runs Kimodo and SOMA-X
# only, so it never builds SAM3DBody-cpp, whose ONNX Runtime download from GitHub failed two case-set makes running
# (pl-waw-2, 2026-12-05: "Downloading ONNX Runtime 1.20.1 ... 0% complete", Could not find ORT_LIB).
SET_UP_STEPS = {"level1_cases.py": ("motion",)}
# The steps measured on a 16 GB card (this PC's RTX 5080, 2026-10-27: scene_clips.py's Kimodo and rig steps in 87 s,
# card peak 3.66 GB, 1.7 GB Kimodo's) with Kimodo's text encoder on the processor (TEXT_ENCODER_DEVICE=cpu, ENCODER),
# which then holds 16.7 GB of system memory.
CLIP_STEPS = {"clips", "rig", "scene clips"}
CLIP_NEED = {"card_gb": 4, "memory_gb": 17}
# The prop route's steps, none loading Kimodo, measured on this PC's RTX 5080 (2026-10-31: the astronaut's makes in
# the this-PC container, nvidia-smi every 100 ms less the desktop's 2.4 GB, the largest process's resident memory):
# identity 3.2 GB card (SAM 3D Body's ONNX) and 2.1 GB, route 0.25 and 2.1, shell 0.2 and 1.8, build 0 and 0.8.
# Rounded up as CLIP_NEED is. A step not here asks the kind's (backends/local.py TOO_BIG's characters).
STEP_NEED = {**{step: CLIP_NEED for step in CLIP_STEPS},
             "identity": {"card_gb": 4, "memory_gb": 3}, "route": {"card_gb": 1, "memory_gb": 3},
             "shell": {"card_gb": 1, "memory_gb": 2}, "build": {"card_gb": 1, "memory_gb": 1}}
# A make with no steps holds the machine for the look's shell, build and route (prop_person.machine_held).
HELD_STEPS = {"shell", "build", "identity", "route"}
ENCODER = "TEXT_ENCODER_DEVICE=cpu"
# Under SCORE_CLOUD=k8s a make runs in the characters-motion image, which holds the motion environment alone (Kimodo,
# SOMA-X, SAM3DBody-cpp): only makes whose every step runs there go to the cluster, the clip makes (people-clips-made,
# scene-clips) and level 1's case set (its bodies are SOMA-X's, its cases numpy: tools/cloud/level1/caseset, MOTOR #25);
# a look's shell, build and route stay on machines.
IMAGE = "characters-motion"
CLUSTER_STEPS = CLIP_STEPS | {"bodies", "cases"}
CLUSTER_CODE = ("tools/characters", "tools/cloud/level1/caseset")
# The models the clip steps read up there (images/characters-motion/models.json): Kimodo, its Llama 3 text encoder
# with its LLM2Vec adapters, and SOMA-X's assets.
CLUSTER_MODELS = ("kimodo-soma-rp-v1.1", "llm2vec-llama3-mntp", "llm2vec-llama3-mntp-supervised",
                  "llama3-8b-instruct", "soma-x-assets")


def price(makes, account, classes, minutes=None):
    """Print the estimate and refuse what passes the owner's limits; the offers, the machines and the minutes
    allowed (`minutes` in place of the estimate, for a held machine)."""
    found = batch.offers(list(classes or capacity.classes_for(KIND)))
    if not found:
        raise SystemExit("no card that holds the character chain is sold by the backend")
    count = capacity.machines_for(len(makes), PERSON_MINUTES, SETUP_MINUTES)
    minutes = minutes or SETUP_MINUTES + max(PERSON_MINUTES, len(makes) * PERSON_MINUTES / count)
    what = f"{len(makes)} people on {count} machine{'s' if count > 1 else ''}"
    return found, count, batch.priced(found, minutes, count, what, account)


def set_up(machine, *steps):
    """The repository's tools, the token and the environments onto one machine: every one, or only `steps`
    (characters_setup.sh's step names, SET_UP_STEPS)."""
    folder, host = machine["folder"], machine["host"]
    batch.remote(folder, host, f"mkdir -p /root/score/vendor /root/score/data {REMOTE}", check=True)
    for part in SHIPPED:
        batch.copy(folder, [REPO / part], f"root@{host}:/root/score/{pathlib.PurePosixPath(part).parent}/",
                   "--exclude", "__pycache__")
    token = folder / "hf-token"
    token.write_text(secret_store.secret("hf-read-token"))
    try:
        batch.copy(folder, [token], f"root@{host}:/root/hf-token")
    finally:
        token.unlink()
    began = time.time()
    with (folder / "setup.log").open("w") as log:
        batch.remote(folder, host, " ".join(("bash /root/score/tools/cloud/characters_setup.sh",) + steps), check=True, stdout=log,
                     stderr=subprocess.STDOUT)
    machine["setup_minutes"] = round((time.time() - began) / 60, 1)
    batch.say(f"{folder.name} set up in {machine['setup_minutes']} min")


def cleanup(_machine):
    """The command that removes a run's own files from its card before it is parked or goes back to its run's card
    pool (park.py): any chain still running and every make folder; the shipped tools and the environments stay."""
    return f"pkill -f '[p]rop_chain[.]py|[v]ideo_motion[.]py' || true; rm -rf {REMOTE}/*"


park.CLEANUPS[KIND] = cleanup


def program_of(make):
    """The maker program a make folder runs up there: the one its spec names, prop_chain.py by default."""
    program = json.loads((make / "in" / "spec.json").read_text()).get("program", "prop_chain.py")
    if program not in PROGRAMS:
        raise SystemExit(f"{make}: no maker program {program!r}")
    return PROGRAMS[program]


def set_up_steps(makes):
    """The set-up steps a run's makes need together: SET_UP_STEPS' when every make's program names its own, else ()
    (every step)."""
    programs = {json.loads((make / "in" / "spec.json").read_text()).get("program", "prop_chain.py") for make in makes}
    if not programs <= SET_UP_STEPS.keys():
        return ()
    return tuple(sorted({step for program in programs for step in SET_UP_STEPS[program]}))


def card_need(makes):
    """The run's measured need: the largest STEP_NEED of its makes' steps (a make with none, HELD_STEPS'), else None
    (its kind's) when a step is unmeasured."""
    steps = {step for make in makes
             for step in json.loads((make / "in" / "spec.json").read_text()).get("steps") or HELD_STEPS}
    if not steps <= STEP_NEED.keys():
        return None
    return {key: max(STEP_NEED[step][key] for step in steps) for key in ("card_gb", "memory_gb")}


def chain_line(name, program=PROGRAMS["prop_chain.py"]):
    """The detached command that runs one make's program and leaves its exit code beside its log."""
    place = REMOTE / name
    run = (f"cd {place} && /root/envs/motion/bin/python /root/score/tools/characters/{program} {place} "
           f"> {place}/chain.log 2>&1; echo $? > {place}/exit")
    return f"setsid -f bash -c {shlex.quote(run)} < /dev/null > /dev/null 2>&1"


def exit_code(folder, host, name):
    """The chain's exit code, or None while it runs (or while a busy machine refuses one ssh)."""
    answer = batch.remote(folder, host, f"cat {REMOTE / name}/exit 2>/dev/null", capture_output=True, text=True)
    return int(answer.stdout) if answer.stdout.strip().lstrip("-").isdigit() else None


def bring_back(folder, host, make):
    """The chain's out folder and log back into the make folder."""
    (make / "out").mkdir(exist_ok=True)
    batch.copy(folder, [f"root@{host}:{REMOTE / make.name}/out/"], f"{make / 'out'}/")
    batch.copy(folder, [f"root@{host}:{REMOTE / make.name}/chain.log"], f"{make / 'out'}/")


def make_one(run, machine, make, card):
    """One person's chain on a machine, from its inputs up to its out folder back; a chain that fails raises
    spread.JobFailed (what it made still comes back)."""
    folder, host = machine["folder"], machine["host"]
    batch.remote(folder, host, f"rm -rf {REMOTE / make.name} && mkdir -p {REMOTE / make.name}", check=True)
    batch.copy(folder, [make / "in"], f"root@{host}:{REMOTE / make.name}/")
    began = time.time()
    encoder = f"{ENCODER} " if machine.get("here") else ""  # this PC's 16 GB card: Kimodo's encoder on the processor
    batch.remote(folder, host, f"{encoder}CUDA_VISIBLE_DEVICES={card or 0} {chain_line(make.name, program_of(make))}",
                 check=True)
    code = None
    while time.time() < run.deadline and (code := exit_code(folder, host, make.name)) is None:
        time.sleep(POLL_SECONDS)
    bring_back(folder, host, make)
    minutes = (time.time() - began) / 60
    machine.setdefault("unit_seconds", []).append(round(minutes * 60, 1))
    batch.say(f"{make.name} ended with {code} on {folder.name} ({machine.get('type')}) after {minutes:.0f} min")
    spread.raise_for(code if code is not None else 1, f"{make.name} ({make / 'out' / 'chain.log'})")


def hold(run, host):
    """Keep the machine for hands-on work until the run folder holds `release` or the time limit."""
    batch.say(f"holding the machine at root@{host} (key {batch.KEY}); touch {run.folder / 'release'} to let it go")
    while not (run.folder / "release").exists() and time.time() < run.deadline:
        time.sleep(POLL_SECONDS)


def held(run, machine, makes):
    """One machine kept for hands-on work: set up, its people made in turn (one that fails is a gap), then held until
    `release`. A set-up that fails ends the run: the machine is deleted, never held to mend (#21), and its people are
    gaps."""
    with spread.tended(run, machine) as host:
        (run.folder / "host").write_text(host)
        try:
            set_up(machine)
        except subprocess.CalledProcessError as failure:
            raise SystemExit(f"the setup failed ({failure}; see {machine['folder'] / 'setup.log'}): "
                             f"{', '.join(make.name for make in makes)} are gaps") from failure
        for make in makes:
            try:
                make_one(run, machine, make, 0)
            except spread.JobFailed as failure:
                batch.say(f"{make.name} failed, a gap: {failure}")
        hold(run, host)


def record(run, makes):
    """Write the run to the ledger, with each machine's card type, set-up minutes and chain minutes."""
    entry = {"started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(run.started)), "batch": run.folder.name,
             "kind": KIND, "makes": [make.name for make in makes],
             **ledger.machines_record(run.machines, run.attempts, run.started),
             "setup_minutes": {machine["folder"].name: machine.get("setup_minutes") for machine in run.machines},
             "wall_minutes": (time.time() - run.started) / 60}
    ledger.record(entry)
    batch.say(f"characters: {entry['wall_minutes']:.0f} min on {len(entry['machines'])} machines, "
              f"€{entry['euros']:.2f}")
    return entry


def on_the_image(make):
    """Whether the characters-motion image runs every step of the make (the clip makes); a look's shell, build and
    route, and a held machine's make (no steps), stay on machines."""
    spec = json.loads((make / "in" / "spec.json").read_text())
    return set(spec.get("steps") or HELD_STEPS) <= CLUSTER_STEPS


def cluster_job(make, minutes=None):
    """One make as the cluster runs it in the characters-motion image: its in/ up at the machine path, its program in
    the motion environment with its log in out/chain.log (as the machine's chain.log comes back), out/ back."""
    spec = json.loads((make / "in" / "spec.json").read_text())
    steps = set(spec.get("steps") or HELD_STEPS)
    if not steps <= CLUSTER_STEPS:
        raise SystemExit(f"{make.name}: steps {', '.join(sorted(steps - CLUSTER_STEPS))} need environments the "
                         f"{IMAGE} image does not hold; run it on machines (SCORE_CLOUD unset)")
    place = REMOTE / make.name
    program = shlex.join(["characters-run", "/root/envs/motion/bin/python",
                          f"tools/characters/{program_of(make)}", str(place)])
    log = place / "out" / "chain.log"
    line = f"mkdir -p {place}/out && {program} > {log} 2>&1; code=$?; tail -n 40 {log}; exit $code"
    return {"command": ["bash", "-c", line], "code": list(CLUSTER_CODE),
            "inputs": [{"local": str(make / "in"), "path": str(place / "in")}],
            "outputs": [{"path": str(place / "out"), "local": str(make / "out")}],
            "models": list(CLUSTER_MODELS), "minutes": minutes or PERSON_MINUTES}


def main_on_cluster(options, makes):
    """main() under SCORE_CLOUD=k8s: each make one job of one cluster run on the kind's classes in its order
    (capacity.py), or the classes asked for; a make that failed is a gap, as on machines."""
    sys.path.insert(0, str(HERE / "k8s"))
    import cluster_jobs

    jobs = [cluster_job(make, options.minutes) for make in makes]
    if options.dry_run:
        batch.say(f"{len(jobs)} characters jobs for the cluster")
        return
    classes = options.classes.split(",") if options.classes else None
    left = cluster_jobs.run(KIND, jobs, options.who, classes, image=IMAGE)
    for number in left:
        batch.say(f"{makes[number].name} failed on the cluster, a gap")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("makes", nargs="+", type=pathlib.Path, help="make folders, each holding in/spec.json")
    parser.add_argument("--who", required=True, help="the session asking")
    parser.add_argument("--classes", help="capability classes to take, comma separated (default: the kind's)")
    parser.add_argument("--hold", action="store_true", help="keep one machine for ssh work until `release`")
    parser.add_argument("--minutes", type=float, help="the run's time limit in place of the estimate (a held "
                        "machine's hands-on work)")
    parser.add_argument("--dry-run", action="store_true", help="check and price, rent nothing")
    options = parser.parse_args()
    makes = [make.resolve() for make in options.makes]
    for make in makes:
        if not (make / "in" / "spec.json").exists():
            raise SystemExit(f"{make} holds no in/spec.json (tools/characters/maker/make.py writes it)")
        program_of(make)
    # A held machine, or a make the image cannot run, rents machines under the cluster too: refused there, the looks'
    # bodies of env1's try of 2026-11-08 (people-body-*-made, prop_person.machine_held) had no route at all.
    if provider.on_cluster() and not options.hold and all(map(on_the_image, makes)):
        main_on_cluster(options, makes)
        return
    classes = options.classes.split(",") if options.classes else None
    account = cloud.account()
    batch.sweep(account)
    found, count, allowed_minutes = price(makes, account, classes, options.minutes)
    if options.dry_run:
        return
    cloud.allow_key(account, "farm-factory-batch", batch.ssh_key())
    batch.stop_on_signals()
    run = pictures.Run(batch.BATCHES / (time.strftime("characters-%Y%m%d-%H%M%S") + f"-{os.getpid()}"),
                       time.time() + allowed_minutes * 60)
    run.started = time.time()
    run.need = card_need(makes)
    run.folder.mkdir(parents=True)
    batch.say(f"run folder {run.folder} ({options.who})")
    try:
        if options.hold:
            machine = batch.claim(run, account, found, 1, KIND, DISK_GB)
            if machine is None:
                raise SystemExit("no card could be rented")
            held(run, machine, makes)
        else:
            queue = spread.Shares(makes, deadline=run.deadline)
            steps = set_up_steps(makes)
            spread.on_machines(run, account, found, count, KIND, queue, lambda machine: set_up(machine, *steps),
                               lambda machine, make, card: make_one(run, machine, make, card), DISK_GB, at_once=1)
            if not run.machines:
                raise SystemExit("no card could be rented")
    finally:
        for machine in run.machines:
            batch.delete_machine(machine)
        if run.machines or run.attempts:
            (run.folder / "cloud.json").write_text(json.dumps(record(run, makes), indent=1, default=str))


if __name__ == "__main__":
    main()
