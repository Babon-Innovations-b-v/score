"""A generated person's route, run from her record (#223; a28's run28.sh brought into the repo as one runner).

    python -m tools.characters.person.route <name> --sources <folder> [--home <folder>] [--cluster]
        [--only <step> | --from <step>] [--shots front,...]

The steps, each on what the ones before wrote under the person's home (<home>; default the store's
$PROPS_HOME/people/<name>), every value from her record (`record.py`), every input a source under <sources>:
1. body: body.py's one-skin body (body/).
2. frames: the walk's frame timeline, the arms turned out to the record's clearance (`frames.py`; frames/).
3. shoes: her shoes fitted and drawn into the body the cloth meets (shoes.py; shoes/shod.npz).
4. per garment, as its record asks: seat (an outer garment lifted onto her shoulders), neck (a top's neckline
   rounded on her neck), open (a front cut open at the photo's scale), quilt (its stitch lines off the photo);
   sheet_bound.py's.
5. sheets: one clean sheet a garment, under to over (layered.py), and the sheets' gate (`sheet_faults`).
6. job and newton: the Newton job (layered.py) with the record's own settings on it (`newton_set`: its substeps,
   a garment's bending times and damping), run by garments/inside/worn.py on a card.
7. walk: the walk's measures and the walk gate (`walk_faults`).
8. binds: each garment's model carried on its moving sheet in its fabric (sheet_bound draw), gathered under
   bound/all and gated (each kept off the sheets of the garments listed before it, `under=`; a denim garment
   carries its whiskers mark, an open garment its trims); hair: the hair's guides as Newton rods (hair_swing.py);
   fabrics: the denim and its construction marks with her thread; tops: the tops' fabrics and the zip's marks.
9. inside: every drawn garment's points inside the skin or the garment under it, standing and at every walk frame
   (drawn_inside.py), and its gate (`inside_faults`: none past the contact depth, or the render is refused).
10. render: the render input (`render_input.py`) and the renderer (`blender_render.py`) on a card; the film's frames
   made one mp4 (renders/walk.mp4).

A step is skipped when it is up to date: every output there, newer than every input, and its stamp
(<home>/stamps/<step>.json: its command) the same; `--only` runs one step whatever its stamp, `--from` that step and
every one after. A step's output goes to <home>/logs/<step>.log, one line printed. With --cluster the paid steps run on
the cluster (tools/cloud/people_cloud.py, its SCORE_K8S_* and SCORE_SPEND_TICKET from the caller), side by side where
the route allows, and a step whose pod stays Pending PENDING_SECONDS runs here instead; here a card step goes through
this PC's card queue (tools/cloud/backends/card_queue.py). Last line ROUTE DONE, or ROUTE FAILED <step>: <why>.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import shutil
import signal
import subprocess
import sys
import time

from tools.characters.person import record as records
from tools.characters.person import render_input

REPO = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).resolve().parent
PYTHON = sys.executable
CARD_QUEUE = REPO / "tools/cloud/backends/card_queue.py"
PEOPLE_CLOUD = REPO / "tools/cloud/people_cloud.py"
NEWTON_IMAGE = REPO / "tools/cloud/images/newton-mj4"
NEWTON_ENV = pathlib.Path.home() / ".cache/score/newton-local"  # Newton 1.9 as the newton-mj4 image pins it, made once
NEWTON_PYTHON = "3.12.13"
MEMORY_MOST = "20G"  # a step here runs in a scope this big, never swapping (body.py peaks near 12 GB)
CARD_GB = 13.0  # the renders' and Newton runs' card share (whole-person's measured 13.2 GB: the whole card)
PENDING_SECONDS = 600  # a cluster pod Pending this long: the step is stopped there and runs here
LOOK_SECONDS = 30  # between looks at the cluster's pods
FILM_FPS = 15
CODE = ["tools/characters", "data/physics", "data/people"]  # a python step's repo paths on the cluster


class Failed(Exception):
    """A step failed: its message says which and why."""


def home_of(name):
    """The person's home in the store."""
    from score.store import PROPS_HOME
    return PROPS_HOME / "people" / name


def module(name, *arguments):
    """A python step's command: `python -m <name> <arguments>`."""
    return [PYTHON, "-m", name, *map(str, arguments)]


def garment_models(person, sources, home):
    """Each garment's model as the steps after the cuts take it: (the seated or base model the cuts and quilt read,
    the model the sheet and bind read), by name."""
    found = {}
    for garment in person["garments"]:
        name, base = garment["name"], sources / garment["model"]
        seated = home / "seat" / f"{name}_seated.glb" if garment.get("seat") else base
        drawn = (home / "neck" / f"{name}_neck.glb" if garment.get("neck") else
                 home / "open" / f"{name}_open.glb" if garment.get("open") else seated)
        found[name] = (seated, drawn)
    return found


def sheet_faults(sheets):
    """The sheets' gate (run23's): none refused, no crossings of a sheet with itself or the sheets under it, one piece
    each, no holes but a garment's own (its record's `own_holes`): the faults."""
    faults = [f"sheets refused {sheets['refused']}"] if sheets.get("refused") else []
    for name, garment in sheets["garments"].items():
        if garment["self_crossings"] or any(garment["crossings_with_under"].values()):
            faults.append(f"{name} sheet crossings {garment['self_crossings']} {garment['crossings_with_under']}")
        if garment["pieces"] != 1:
            faults.append(f"{name} pieces {garment['pieces']}")
        if not garment.get("own_holes") and garment["holes"]:
            faults.append(f"{name} holes {garment['holes']}")
    return faults


def walk_faults(walk):
    """The walk's gate: nothing blown, no garment crossing itself or another at any frame, every garment staying on:
    the faults."""
    faults = [f"blown at {walk['blown_at']}"] if walk.get("blown_at", -1) != -1 else []
    for name, garment in walk["garments"].items():
        for key, values in garment.items():
            if (key == "self" or key.startswith("with ")) and any(values):
                faults.append(f"{name} {key}: {sum(1 for value in values if value)} frames, most {max(values)}")
        if not garment["stays_on"]:
            faults.append(f"{name} does not stay on")
    return faults


def inside_faults(inside):
    """The drawn garments' gate (#223 garm70): no drawn point inside the skin or the garment under it past
    drawn_inside.CONTACT_M, standing or at any walk frame (its `garments`: per garment, each count a frame): the
    faults."""
    faults = []
    for name, record in inside["garments"].items():
        for key, values in record.items():
            if any(values):
                faults.append(f"{name} inside the {key.removeprefix('under ') if key != 'skin' else 'skin'}: "
                              f"{sum(1 for value in values if value)} frames, standing {values[0]}, most {max(values)}")
    return faults


def newton_set(job, person):
    """The Newton job with the record's settings on it: its substeps, and each garment's bending times its record's
    `bending_times`, damped at `bending_damping_share` of it."""
    job["substeps"] = person["newton"]["substeps"]
    for garment in person["garments"]:
        settings = garment.get("newton")
        if not settings:
            continue
        material = next(item for item in job["garments"] if item["name"] == garment["name"])["material"]
        material["bending"] *= settings["bending_times"]
        material["bending_damping"] = settings["bending_damping_share"] * material["bending"]
    return job


class Step:
    """One step: its name, the files it reads and writes, its command here, how it runs (`kind`: python, card or
    blender), its cluster spec (None: here only), what it does after its command (`after`, raises Failed on a fault)
    and the steps it may run beside on the cluster (`beside`)."""

    def __init__(self, name, inputs, outputs, command, kind="python", spec=None, after=None, beside=None):
        self.name, self.inputs, self.outputs, self.command = name, list(inputs), list(outputs), command
        self.kind, self.spec, self.after, self.beside = kind, spec, after, beside


def body_steps(person, sources, home):
    """The body (body.py), then its frames and its shoes."""
    source = lambda key: records.source(person, key, sources)  # noqa: E731
    from tools.characters.generated import body as body_module, person as generated
    made = home / "body"
    if "own_body" not in person["sources"]:  # body.py reads the person's own body (own_body.py's) since a28
        body = Step("body", [], [made / "body.glb", made / "body.npz"],
                    [PYTHON, "-c", f"raise SystemExit('{person['name']}s record names no own_body source: "
                                   "body.py needs own_body.py output')"])
        return [body] + after_body(person, sources, home)
    given = [person["name"], source("person_model"), source("labels"), source("head"), source("closeup"),
             source("marks"), source("own_body"), made]
    library = generated.LIBRARY if person.get("dressed_in") == "props" else generated.DRESSED_LIBRARY
    caches = [body_module.SOMA.parent, generated.CLIPS, (library / person["dressed"]).parent]
    body = Step("body", given[1:7] + caches, [made / "body.glb", made / "body.npz"],
                module("tools.characters.generated.body", *given),
                spec={"engine": "python", "module": "tools.characters.generated.body",
                      "code": CODE + ["score/stages/place_build/maker/grade.py", "tools/props/glb_file.py"],
                      "args": given, "inputs": given[1:7] + caches, "outputs": [made],
                      "expect": [made / "body.npz", made / "body.glb"], "minutes": 30, "memory": "20Gi"})
    return [body] + after_body(person, sources, home)


def after_body(person, sources, home):
    """The body's frames and its shoes."""
    made = home / "body"
    frames = Step("frames", [made / "body.glb"], [home / "frames/body.npz", home / "frames/measured.json"],
                  module("tools.characters.person.frames", made / "body.glb", home / "frames", "--arms-clear",
                         person["walk"]["arms_clear_m"]))
    shoe = records.source(person, "shoe_model", sources)
    shoes = Step("shoes", [home / "frames/body.npz", shoe], [home / "shoes/shod.npz"],
                 module("tools.characters.generated.shoes", home / "frames/body.npz", shoe,
                        home / "shoes"), after=lambda log: said(log, "SHOES DONE", "shoes"))
    return [frames, shoes]


def cut_steps(person, sources, home):
    """Each garment's seat, neck, open cut and quilt lines, as her record asks."""
    shod, models, steps = home / "shoes/shod.npz", garment_models(person, sources, home), []
    bound = "tools.characters.generated.sheet_bound"
    for garment in person["garments"]:
        name, base = garment["name"], sources / garment["model"]
        placement = records.source(person, garment["placed_by"], sources)
        seated, _ = models[name]
        if garment.get("seat"):
            steps.append(Step(f"seat_{name}", [base, placement, shod], [seated],
                              module(bound, "seat", base, placement, shod, seated)))
        if garment.get("neck"):
            out = home / "neck" / f"{name}_neck.glb"
            steps.append(Step(f"neck_{name}", [seated, shod], [out], module(bound, "neck", seated, shod, out)))
        if garment.get("open"):
            out, mask = home / "open" / f"{name}_open.glb", sources / garment["mask"]
            steps.append(Step(f"open_{name}", [seated, placement, shod, mask, records.source(person, "cutout", sources)],
                              [out, out.with_suffix(".json")],
                              module(bound, "open", seated, placement, shod, mask,
                                     records.source(person, "cutout", sources), out)))
        if garment.get("quilt"):
            out, mask = home / "quilt" / f"{name}.json", sources / garment["mask"]
            photo = records.source(person, "photo", sources)
            steps.append(Step(f"quilt_{name}", [seated, placement, shod, photo, mask], [out],
                              module(bound, "quilt", seated, placement, shod, photo, mask, out)))
    return steps


def sheets_gated(home, person):
    """The sheets' gate on <home>/sheets/sheets.json (each garment's `own_holes` from her record)."""
    sheets = json.loads((home / "sheets/sheets.json").read_text())
    for garment in person["garments"]:
        if garment["name"] in sheets["garments"]:
            sheets["garments"][garment["name"]]["own_holes"] = bool(garment.get("own_holes"))
    faults = sheet_faults(sheets)
    if faults:
        raise Failed("sheets gate: " + "; ".join(faults))
    return sheets


def walk_gated(home, person):
    """The walk's gate, with the sheets' again (run23's), on <home>/walk.json."""
    sheets_gated(home, person)
    faults = walk_faults(json.loads((home / "walk.json").read_text()))
    if faults:
        raise Failed("walk gate: " + "; ".join(faults))


def cloth_steps(person, sources, home):
    """The sheets, the Newton job and run, and the walk."""
    shod, models = home / "shoes/shod.npz", garment_models(person, sources, home)
    sheets, run = home / "sheets", home / "run"
    names = [garment["name"] for garment in person["garments"]]
    given = [f"{garment['name']}={models[garment['name']][1]}="
             f"{records.source(person, garment['placed_by'], sources)}"
             + (f"={garment['sheet_rest']}" if garment.get("sheet_rest") else "") for garment in person["garments"]]
    inputs = [shod, *(models[name][1] for name in names),
              *{records.source(person, garment["placed_by"], sources) for garment in person["garments"]}]
    sheet_files = [sheets / "sheets.json", sheets / "led_in.npz", *(sheets / f"{name}_sim.npz" for name in names)]
    arguments = ["sheets", shod, sheets, *given]
    steps = [Step("sheets", inputs, sheet_files, module("tools.characters.generated.layered", *arguments),
                  spec={"engine": "python", "module": "tools.characters.generated.layered", "code": CODE,
                        "args": arguments, "inputs": inputs, "outputs": [sheets], "expect": sheet_files,
                        "minutes": 40, "memory": "40Gi", "cpu": "6"},
                  after=lambda log: sheets_gated(home, person))]
    cloths = [f"{garment['name']}={garment['sim']}" for garment in person["garments"]]
    steps.append(Step("job", sheet_files, [run / "job.json"],
                      module("tools.characters.generated.layered", "job", sheets, run / "job.json", *cloths,
                             "--frames", person["newton"]["frames"]),
                      after=lambda log: job_set(run / "job.json", person)))
    worn = REPO / "tools/characters/garments/inside/worn.py"
    newton_inputs = [run / "job.json", sheets / "led_in.npz", *(sheets / f"{name}_sim.npz" for name in names)]
    steps.append(Step("newton", newton_inputs, [run / "run.npz"], [worn, run / "job.json", run / "run.npz"],
                      kind="newton", spec={"engine": "newton", "script": worn, "args": [run / "job.json",
                                                                                       run / "run.npz"],
                                           "inputs": newton_inputs, "outputs": [run / "run.npz"],
                                           "expect": [run / "run.npz"], "minutes": 120, "memory": "40Gi"}))
    steps.append(Step("walk", [run / "run.npz", sheets / "led_in.npz"], [home / "walk.json"],
                      module("tools.characters.generated.layered", "walk", run / "run.npz", home / "walk.json",
                             *names, "--body", sheets / "led_in.npz"),
                      after=lambda log: walk_gated(home, person)))
    return steps


def job_set(path, person):
    """The record's Newton settings written onto the job at `path` (`newton_set`)."""
    path.write_text(json.dumps(newton_set(json.loads(path.read_text()), person), indent=1))


def bind_steps(person, sources, home):
    """Each garment's bind (beside the others and the hair on the cluster), the hair's rods, the fabrics and tops."""
    run, led_in, models = home / "run/run.npz", home / "sheets/led_in.npz", garment_models(person, sources, home)
    steps, binds = [], {"bind_" + garment["name"] for garment in person["garments"]} | {"hair"}
    for number, garment in enumerate(person["garments"]):
        name, out = garment["name"], home / "bound" / garment["name"]
        extra = ([records.source(person, garment["placed_by"], sources), home / "quilt" / f"{name}.json"]
                 if garment.get("quilt") else [])
        unders = [f"under={low['name']}:{low['drawn']}" for low in person["garments"][:number]]  # innermost first
        arguments = ["draw", run, name, models[name][1], led_in, out, garment["drawn"], *extra, *unders]
        files = [out / f"{name}_bound.npz", out / f"{name}_bound.json"]
        steps.append(Step(f"bind_{name}", [run, models[name][1], led_in, *extra], [*files, home / "bound/all" /
                                                                                    f"{name}_bound.npz"],
                          module("tools.characters.generated.sheet_bound", *arguments),
                          spec={"engine": "python", "module": "tools.characters.generated.sheet_bound", "code": CODE,
                                "args": arguments, "inputs": [run, models[name][1], led_in, *extra], "outputs": [out],
                                "expect": files, "minutes": 25, "memory": "24Gi"},
                          after=lambda log, garment=garment: bound_gathered(home, garment), beside=binds))
    made, hair, rods = home / "body", records.source(person, "hair", sources), home / "rods"
    clears = [f"{garment['name']}={garment['hair_clear_m']}" for garment in person["garments"]
              if garment.get("hair_clear_m")]
    script = REPO / "tools/characters/generated/hair_swing.py"
    arguments = [made, hair, led_in, run, rods, *clears]
    steps.append(Step("hair", [made, hair, led_in, run], [rods / "swing.npz", rods / "swing.json"],
                      [script, *arguments], kind="newton",
                      spec={"engine": "newton", "script": script, "args": arguments, "inputs": [made, hair, led_in, run],
                            "outputs": [rods], "expect": [rods / "swing.npz", rods / "swing.json"], "minutes": 90},
                      beside=binds))
    denim = records.source(person, "denim_fabrics", sources)
    steps.append(Step("fabrics", [denim], [home / "fabrics/denim_toned/surface.json"],
                      module("tools.characters.person.route", "--fabrics", denim, home / "fabrics", person["name"])))
    tops = records.source(person, "top_fabrics", sources)
    steps.append(Step("tops", [tops], [home / "tops/zip_moulded_grey/decal.png", home / "tops/zip_pull_grey/decal.png"],
                      module("tools.characters.person.route", "--tops", tops, home / "tops", person["name"])))
    return steps


def inside_gated(home):
    """The drawn garments' gate (`inside_faults`) on <home>/inside.json."""
    faults = inside_faults(json.loads((home / "inside.json").read_text()))
    if faults:
        raise Failed("inside gate: " + "; ".join(faults))


def inside_step(person, home):
    """The drawn garments' points inside the skin or the garment under, counted at every frame and gated."""
    names = [garment["name"] for garment in person["garments"]]
    led_in, bound = home / "sheets/led_in.npz", home / "bound/all"
    return Step("inside", [led_in, *(bound / f"{name}_bound.npz" for name in names)], [home / "inside.json"],
                module("tools.characters.generated.drawn_inside", led_in, bound, home / "inside.json", *names),
                after=lambda log: inside_gated(home))


def bound_gathered(home, garment):
    """The garment's bind linked into <home>/bound/all and gated: a denim garment's carries its whiskers mark, an open
    garment's its trims."""
    import numpy as np
    name = garment["name"]
    gathered = home / "bound/all" / f"{name}_bound.npz"
    gathered.parent.mkdir(parents=True, exist_ok=True)
    gathered.unlink(missing_ok=True)
    os.link(home / "bound" / name / f"{name}_bound.npz", gathered)
    with np.load(gathered) as bound:
        if garment["drawn"] == "denim" and "mark/whiskers_denim_fade" not in bound.files:
            raise Failed(f"{name} bound without its whiskers mark")
        if garment.get("open") and "trim" not in bound.files:
            raise Failed(f"{name} bound without its trims")


def fabrics_made(denim, out, name):
    """The denim fabrics copied to `out` and the thread marks (the whiskers, the belt loop) drawn again with the
    wearer's thread (sheet_bound.thread_marks): the marks' sizes."""
    from tools.characters.garments import fabrics
    from tools.characters.generated import sheet_bound
    thread = tuple(records.garment(records.read(name), "jeans")["construction"]["thread_linear"])
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(denim, out)
    found = {}
    for mark, entry in sheet_bound.thread_marks(("whiskers_denim_fade", "belt_loop_jeans_gold"), thread).items():
        (out / mark).mkdir(parents=True, exist_ok=True)
        found[mark] = fabrics.mark_written(out / mark, mark, entry)[1]
    return found


def tops_made(tops, out):
    """The tops' fabrics copied to `out` and the zip's marks drawn under it (sheet_bound.trims)."""
    from tools.characters.generated import sheet_bound
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(tops, out)
    return sheet_bound.trims(out)


def render_given(person, sources, home, shots):
    """The render input (`render_input.py`) for her renders under <home>/renders."""
    from tools.characters.generated import person as generated
    swing_path = home / "rods/swing.npz"
    return {"made": str(home / "body"), "head": str(records.source(person, "head", sources)),
            "hair": str(records.source(person, "hair", sources)), "library": str(generated.LIBRARY),
            "run_body": str(home / "sheets/led_in.npz"), "bound": str(home / "bound/all"),
            "garments": [{"name": garment["name"], "drawn": garment["drawn"]} for garment in person["garments"]],
            "denim_fabrics": str(home / "fabrics"), "tones": str(records.source(person, "tones", sources)),
            "top_fabrics": str(home / "tops"), "shoes": str(records.source(person, "shoes_drawn", sources)),
            "swing": str(swing_path), "still_samples": person["render"]["still_samples"],
            "film_samples": person["render"]["film_samples"], "shots": list(shots), "out": str(home / "renders")}


def render_step(person, sources, home, shots):
    """The render: its input written, Blender on a card, its pictures checked, the film made one mp4."""
    given = render_given(person, sources, home, shots)
    path = home / "render_input.json"
    expected = render_input.expected(given, person["newton"]["frames"])
    keys = render_input.FOLDERS + render_input.FILES
    inputs = [pathlib.Path(given[key]) for key in keys] + [pathlib.Path(given["swing"])]
    film = [home / "renders/walk.mp4"] if "film" in shots else []

    def after(log):
        missing = [str(item) for item in expected if not item.exists()]
        if missing:
            raise Failed(f"render: {len(missing)} pictures missing ({', '.join(missing[:3])})")
        if film:
            film_made(home / "renders")

    return Step("render", inputs, [*expected, *film], [HERE / "blender_render.py", path], kind="blender",
                spec={"engine": "blender", "script": HERE / "blender_render.py", "args": [path],
                      "inputs": [REPO / "tools/characters", path, *inputs], "outputs": [home / "renders"],
                      "expect": expected, "pods": person["render"]["pods"], "minutes": 50,
                      "classes": ["gpu-24gb", "gpu-48gb"]},
                after=after), given


def film_made(renders):
    """renders/film/<nnn>.png made one mp4 at FILM_FPS, renders/walk.mp4."""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FILM_FPS), "-i",
                    str(renders / "film/%03d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    str(renders / "walk.mp4")], check=True)


def steps_of(person, sources, home, shots):
    """Her route's steps in order: (the steps, the render input)."""
    render, given = render_step(person, sources, home, shots)
    return (body_steps(person, sources, home) + cut_steps(person, sources, home) + cloth_steps(person, sources, home)
            + bind_steps(person, sources, home) + [inside_step(person, home), render]), given


def newest(paths):
    """The newest modification time of the files at or under `paths` (0 when none is there)."""
    times = [0.0]
    for path in map(pathlib.Path, paths):
        if path.is_dir():
            times += [item.stat().st_mtime for item in path.rglob("*") if item.is_file()]
        elif path.exists():
            times.append(path.stat().st_mtime)
    return max(times)


def stamp_of(step):
    """What a step's stamp holds: its command."""
    return {"command": [str(word) for word in step.command]}


def up_to_date(step, home):
    """Whether `step`'s outputs are all there, newer than its inputs, under the same stamp."""
    stamp = home / "stamps" / f"{step.name}.json"
    if not stamp.exists() or json.loads(stamp.read_text()) != stamp_of(step):
        return False
    if not all(pathlib.Path(path).exists() for path in step.outputs):
        return False
    oldest = min(pathlib.Path(path).stat().st_mtime for path in step.outputs)
    return oldest >= newest(step.inputs)


def said(log, line, name):
    """Failed unless the step's log holds `line`."""
    if line not in pathlib.Path(log).read_text():
        raise Failed(f"{name}: no {line!r} in {log}")


def blender_binary():
    """This PC's Blender and the environment it runs with (generated.person's: its libraries)."""
    from tools.characters.generated import person as generated
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = ":".join(filter(None, [str(generated.BLENDER_LIBS), env.get("LD_LIBRARY_PATH")]))
    return str(generated.BLENDER), env


def newton_env():
    """The local Newton environment's Python (made once from the newton-mj4 image's wheels and pins)."""
    python = NEWTON_ENV / "bin/python"
    if python.exists():
        return python
    pins = (NEWTON_IMAGE / "requirements.txt").read_text().replace("file:///opt/newton-wheels/",
                                                                     f"file://{NEWTON_IMAGE}/wheels/")
    pinned = NEWTON_ENV.parent / "newton-local-requirements.txt"
    pinned.parent.mkdir(parents=True, exist_ok=True)
    pinned.write_text(pins)
    subprocess.run(["uv", "venv", "-q", "--python", NEWTON_PYTHON, str(NEWTON_ENV)], check=True)
    subprocess.run(["uv", "pip", "sync", "-q", "--python", str(NEWTON_ENV), "--require-hashes", str(pinned)],
                   check=True)
    return python


def here_command(step):
    """The command that runs `step` on this PC: a python step in a capped scope, a card step through the card
    queue."""
    capped = ["systemd-run", "--user", "--scope", "-q", "-p", f"MemoryMax={MEMORY_MOST}", "-p", "MemorySwapMax=0",
              "--"]
    queued = ["python3", str(CARD_QUEUE), "run", "--job", f"person-{step.kind}", "--card-gb", str(CARD_GB), "--"]
    if step.kind == "python":
        return capped + ["nice", "-n", "19", *map(str, step.command)], None
    if step.kind == "newton":
        return queued + [str(newton_env()), *map(str, step.command)], None
    blender, env = blender_binary()
    script, *arguments = step.command
    return queued + [blender, "-b", "-setaudio", "None", "--python-exit-code", "1", "--python", str(script), "--",
                     *map(str, arguments)], env


def run_here(step, log):
    """`step` run on this PC, its output to `log`; Failed when it fails."""
    command, env = here_command(step)
    with open(log, "a") as out:
        code = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT, env=env, cwd=REPO).returncode
    if code:
        raise Failed(f"{step.name}: exit {code}: {last_line(log)}")


def pending_pods(pid):
    """The cluster's pods of people_cloud's run `pid` and whether one of them is Pending."""
    found = subprocess.run(["kubectl", "--context", os.environ.get("SCORE_K8S_CONTEXT", ""), "get", "pods", "-A",
                            "--no-headers"], capture_output=True, text=True).stdout
    mine = [line for line in found.splitlines() if f"-{pid}-" in line]
    return bool(mine), any(" Pending " in line for line in mine)


def stopped_on_cluster(process):
    """people_cloud's run stopped and its cluster jobs deleted."""
    process.send_signal(signal.SIGTERM)
    process.wait()
    found = subprocess.run(["kubectl", "--context", os.environ.get("SCORE_K8S_CONTEXT", ""), "get", "jobs", "-A",
                            "--no-headers"], capture_output=True, text=True).stdout
    for line in found.splitlines():
        if f"-{process.pid}-" in line:
            space, name = line.split()[:2]
            subprocess.run(["kubectl", "--context", os.environ.get("SCORE_K8S_CONTEXT", ""), "-n", space, "delete",
                            "job", name, "--wait=false"], capture_output=True)


def run_on_cluster(step, home, log):
    """`step` on the cluster (people_cloud), or here when its pod stays Pending PENDING_SECONDS."""
    spec = home / "specs" / f"{step.name}.json"
    spec.parent.mkdir(parents=True, exist_ok=True)
    spec.write_text(json.dumps(step.spec, indent=1, default=str))
    with open(log, "a") as out:
        process = subprocess.Popen([PYTHON, str(PEOPLE_CLOUD), str(spec), "--who", f"route {home.name} {step.name}"],
                                   stdout=out, stderr=subprocess.STDOUT, cwd=REPO)
    pending_since = None
    while process.poll() is None:
        time.sleep(LOOK_SECONDS)
        seen, pending = pending_pods(process.pid)
        pending_since = (pending_since or time.time()) if pending else (None if seen else pending_since)
        if pending_since and time.time() - pending_since >= PENDING_SECONDS:
            stopped_on_cluster(process)
            print(f"{step.name}: pod Pending {PENDING_SECONDS // 60} min on the cluster, running here", flush=True)
            return run_here(step, log)
    if process.returncode:
        raise Failed(f"{step.name}: the cluster run failed: {last_line(log)}")


def last_line(log):
    """The log's last line, cut to 300 characters."""
    lines = pathlib.Path(log).read_text().splitlines() if pathlib.Path(log).exists() else []
    return lines[-1][:300] if lines else "(no output)"


def ran(step, home, cluster):
    """`step` run (on the cluster when asked and it has a spec), its `after` done, its stamp written."""
    log = home / "logs" / f"{step.name}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("")
    for path in step.outputs:
        pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    began = time.time()
    if cluster and step.spec:
        run_on_cluster(step, home, log)
    else:
        run_here(step, log)
    if step.after:
        step.after(log)
    stamp = home / "stamps" / f"{step.name}.json"
    stamp.parent.mkdir(parents=True, exist_ok=True)
    stamp.write_text(json.dumps(stamp_of(step)))
    print(f"{step.name}: done in {(time.time() - began) / 60:.1f} min ({last_line(log)})", flush=True)


def chosen(steps, home, only=None, start=None):
    """The steps to run: `only` that one, from `start` on all, else those not up to date."""
    names = [step.name for step in steps]
    for name in filter(None, (only, start)):
        if name not in names:
            raise SystemExit(f"no step {name!r}: the steps are {', '.join(names)}")
    if only:
        return [step for step in steps if step.name == only]
    if start:
        return steps[names.index(start):]
    return [step for step in steps if not up_to_date(step, home)]


def run_steps(steps, home, cluster):
    """The steps in order; on the cluster a step's `beside` steps next to it run side by side."""
    index = 0
    while index < len(steps):
        group = [steps[index]]
        while (cluster and group[0].beside and index + len(group) < len(steps)
               and steps[index + len(group)].name in group[0].beside):
            group.append(steps[index + len(group)])
        if len(group) == 1:
            ran(group[0], home, cluster)
        else:
            with concurrent.futures.ThreadPoolExecutor(len(group)) as pool:
                for future in [pool.submit(ran, step, home, cluster) for step in group]:
                    future.result()
        index += len(group)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name")
    parser.add_argument("--sources", type=pathlib.Path)
    parser.add_argument("--home", type=pathlib.Path)
    parser.add_argument("--cluster", action="store_true")
    parser.add_argument("--only")
    parser.add_argument("--from", dest="start")
    parser.add_argument("--shots", default=",".join((*render_input.SHOTS, "film")))
    parser.add_argument("--fabrics", nargs=2, type=pathlib.Path, help=argparse.SUPPRESS)  # the fabrics step's own
    parser.add_argument("--tops", nargs=2, type=pathlib.Path, help=argparse.SUPPRESS)  # the tops step's own
    given = parser.parse_args()
    if given.fabrics:
        print(json.dumps(fabrics_made(*given.fabrics, given.name)))
        return
    if given.tops:
        print(json.dumps(tops_made(*given.tops), default=str))
        return
    if not given.sources:
        parser.error("--sources is needed")
    person = records.read(given.name)
    home = given.home or home_of(given.name)
    steps, render = steps_of(person, given.sources, home, given.shots.split(","))
    try:
        todo = chosen(steps, home, given.only, given.start)
        if any(step.name == "render" for step in todo):
            home.mkdir(parents=True, exist_ok=True)
            render_input.written(home / "render_input.json", render)
        print(f"{person['name']}: {len(todo)} of {len(steps)} steps to run ({', '.join(step.name for step in todo)})",
              flush=True)
        run_steps(todo, home, given.cluster)
    except (Failed, ValueError, KeyError) as fault:
        print(f"ROUTE FAILED {fault}", flush=True)
        raise SystemExit(1)
    print("ROUTE DONE", flush=True)


if __name__ == "__main__":
    main()
