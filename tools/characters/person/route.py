"""A generated person's route, run from her record (#223; a28's run28.sh brought into the repo as one runner).

    python -m tools.characters.person.route <name> --sources <folder> [--home <folder>] [--cluster]
        [--only <step> | --from <step>] [--shots front,...] [--twin <capture key>]

The steps, each on what the ones before wrote under the person's home (<home>; default the store's
$PROPS_HOME/people/<name>), every value from her record (`record.py`), every input a source under <sources>:
1. body: body.py's one-skin body (body/), her face on it from her head and its hair step's folder beside it.
2. frames: the walk's frame timeline (the walk one steady loop of whole strides, its pelvis calmed), the arms turned
   out per frame to the layers' clearance (`frames.py`; frames/).
3. shoes: her shoes fitted and drawn into the body the cloth meets (shoes.py; shoes/shod.npz).
4. carry, per garment: its model, placed on the library body it was fitted on (the record's `library_body`) by its
   `placed_by`, its sleeves first laid onto the pictured pose's arms when the record says `sleeves_laid`, carried onto
   her own shod body by the two bodies' surfaces (surface_carry.py; carry/<name>.glb), and fitted to her photo's
   measures of it (its `photo_fit`; a point inside her skin kept where it is). From here on a garment is in her body's
   frame, placed by the record's `identity` (CARRIED). The seen garments first, each seated after (seat: an outer
   garment lifted onto her shoulders, its cuffs gathered round her wrists when it says `cuffs_gathered`), then each
   the photo hides under another, held inside that one as seated.
   fit: the carried garments' measures gathered (fit.json) and the fit's gate (`fit_faults`).
5. per garment, as its record asks: seat (a hidden one's), neck (a top's neckline
   rounded on her neck), open (a front cut open at the photo's scale), quilt (its stitch lines off the photo);
   sheet_bound.py's.
6. sheets: one clean sheet a garment, under to over (layered.py), and the sheets' gate (`sheet_faults`); with more
   than one garment into undressed/, then dressed in order (`dressed_steps`): under_job and under run the garments
   under the outermost alone through the lead-in, and dressed makes the sheets again with them worn in as they
   stood at its end, the outermost's over them, into sheets/ and its gate.
7. job and newton: the Newton job (layered.py) with the record's own settings on it (`newton_set`: its substeps,
   a garment's bending times and damping), run by garments/inside/worn.py on a card.
8. walk: the walk's measures and the walk gate (`walk_faults`).
9. binds: each garment's model carried on its moving sheet in its fabric (sheet_bound draw), gathered under
   bound/all and gated (each kept off the sheets of the garments listed before it, `under=`, and out of them as drawn,
   `drawn=`, so after them; a denim garment
   carries its whiskers mark, an open garment its trims); hair: the hair's guides as Newton rods (hair_swing.py);
   fabrics: the denim and its construction marks with her thread; tops: the tops' fabrics and the zip's marks;
   paint, per garment whose record names its photo `paint_mask`: its drawn model's own paint toned to the photo
   (paint/<name>_paint.png, drawn by the render with its fabric's `paint_bump` relief); worn_shoes: her fitted
   shoes in the drawn shoes' look.
10. inside: every drawn garment's points inside the skin or the garment under it, standing and at every walk frame
   (drawn_inside.py), and its gate (`inside_faults`: none past the contact depth, or the render is refused).
11. render: the render input (`render_input.py`) and the renderer (`blender_render.py`) on a card; the film's frames
   made one mp4 (renders/walk.mp4; with --twin, renders_twin/). Refused while a strand finish of her hair or lids
   was fitted on another swatch table than the one in the repo (`stale_fibres`).

A step is skipped when it is up to date: every output there, newer than every input, and its stamp
(<home>/stamps/<step>.json: its command) the same; `--only` runs one step whatever its stamp, `--from` that step and
every one after. A step's output goes to <home>/logs/<step>.log, one line printed; a step that leaves one of its outputs
unwritten fails. With --cluster every step that computes runs on the cluster (tools/cloud/people_cloud.py, its
SCORE_K8S_* and SCORE_SPEND_TICKET from the caller), side by side where the route allows, and never here: only the job's
settings, the fabrics', tops' and shoes' copies, a garment's paint toned and the gates' reads run on this PC. Without it a card step goes through this
PC's card queue (tools/cloud/backends/card_queue.py). Last line ROUTE DONE, or ROUTE FAILED <step>: <why>.
"""
import argparse
import concurrent.futures
import json
import math
import os
import pathlib
import shutil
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
INSIDE_MEMORY = "8Gi"  # the inside count's pod: a's 299-frame walk measured 3.4 GB with its frames read once and each frame's
# memory handed back (#223 garm85; at 40Gi it waited 94 min for room on the one L4 node Scaleway could give)
BIND_MEMORY = "8Gi"  # a bind pod of 75 frames: 2 to 4.4 GB measured, and the drawn garments under it read whole (#223 garm85)
# (a garment's record may name its own `bind_memory`, measured: b's hoodie's pods reached 31 GB and took a node down)
BIND_MINUTES = 120  # a bind pod's time: a's jeans, kept out of her shoes over 32 rounds a frame, passed 60 minutes on each of its 4 pods (#223 12-19)
BIND_CPU = "1.5"  # and 1.4 cores of it (one numpy process): asked 4, two filled an L4 node's 7.8
TIMED_FRAMES = 96  # the run frames the steps' minutes below were measured at (a's run, garm80)
TIMED_GARMENTS = 3  # and the garments (a's tee, jeans, puffer): the walk's gate counts each garment's crossings and
# each pair's, so c's four garments (10 counts to a's 6) passed the 63 minutes a's three fit in (#223)
FILM_FPS = 30  # the run's rate: the film draws every run frame (render_input.FILM_STEP)
# a python step's repo paths on the cluster: the modules and what they import (tools/props: colour.py's glb_file; the
# made props' grade, which still_rig loads by its file) and read (the records, the cloth table, the library's
# surfaces); garm76's binds ran with these
CODE = ["tools/characters", "tools/props", "score/stages/place_build/maker/grade.py", "data/people", "data/physics",
        "data/library"]
CARRIED = "identity"  # the record's source placing a carried garment: the carry writes it in her body's frame


class Failed(Exception):
    """A step failed: its message says which and why."""


def home_of(name):
    """The person's home in the store."""
    from score.store import PROPS_HOME
    return PROPS_HOME / "people" / name


def module(name, *arguments):
    """A python step's command: `python -m <name> <arguments>`."""
    return [PYTHON, "-m", name, *map(str, arguments)]


def garment_models(person, home):
    """Each garment's model as the steps after the carry take it: (the seated or carried model the cuts and quilt
    read, the model the sheet and bind read), by name."""
    found = {}
    for garment in person["garments"]:
        name = garment["name"]
        seated = home / "seat" / f"{name}_seated.glb" if garment.get("seat") else carried_model(home, name)
        drawn = (home / "neck" / f"{name}_neck.glb" if garment.get("neck") else
                 home / "open" / f"{name}_open.glb" if garment.get("open") else
                 home / "wound" / f"{name}.glb" if garment.get("wound") else seated)
        found[name] = (seated, drawn)
    return found


def sheet_faults(sheets):
    """The sheets' gate (run23's): none refused, no crossings of a sheet with itself or the sheets under it, one piece
    each, no holes but a garment's own (its record's `own_holes`), no rest with its own pairs nearer than the run's
    self contact (`layered.rest_apart`'s left, its record's `rest_near_own_points`): the faults."""
    faults = [f"sheets refused {sheets['refused']}"] if sheets.get("refused") else []
    for name, garment in sheets["garments"].items():
        if garment["self_crossings"] or any(garment["crossings_with_under"].values()):
            faults.append(f"{name} sheet crossings {garment['self_crossings']} {garment['crossings_with_under']}")
        if garment["pieces"] != 1:
            faults.append(f"{name} pieces {garment['pieces']}")
        if not garment.get("own_holes") and garment["holes"]:
            faults.append(f"{name} holes {garment['holes']}")
        if garment.get("rest_near_own_points", {"left": 1})["left"]:
            faults.append(f"{name} rest near itself {garment.get('rest_near_own_points')}")
    return faults


def walk_faults(walk):
    """The walk's gate: nothing blown or slid (the run stopped, its `blown_stage`), no garment crossing itself or
    another at any frame, every garment staying on through the clip and from where it settled to the clip's start
    (`lead_stays_on`, layered.TOP_DROP_M as the clip's; a walk read before 2026-12-15 has none), and a hidden
    garment's drawn hem at least surface_carry.LAYER_ROOM_M over the drawn hem of the one over it from where it settled
    through the clip (`hem_over_m`, each sheet's hem moved to its drawn model's, layered.drawn_hem_drop: what the
    film draws; the man's hoodie hung 3 to 5.5 cm under his jacket, #223 layer; a frame whose hem lies tucked in a
    garment worn between them, layered.tucked, is none), and no garment's edge stretched past
    laying.BLOWN_STRETCH times its rest at any walk frame (`stretch_most`: blown though finite, as worn.py's own stop
    reads it; c's roll-neck's left cuff ran to 64.8 times in a run made before that stop, the gate passed it, and the
    bind drew her sleeve 39 cm down over her hand with a strip to her coat's hem, #223 12-17): the faults."""
    from tools.characters.garments.inside.laying import BLOWN_STRETCH
    from tools.characters.generated.surface_carry import LAYER_ROOM_M
    stage = f" ({walk['blown_stage']})" if walk.get("blown_stage") else ""
    faults = [f"blown at {walk['blown_at']}{stage}"] if walk.get("blown_at", -1) != -1 else []
    for name, garment in walk["garments"].items():
        for key, values in garment.items():
            if (key == "self" or key.startswith("with ")) and any(values):
                faults.append(f"{name} {key}: {sum(1 for value in values if value)} frames, most {max(values)}")
        if not garment["stays_on"]:
            faults.append(f"{name} does not stay on")
        if garment.get("stretch_most", 0.0) > BLOWN_STRETCH:
            faults.append(f"{name} stretched {garment['stretch_most']} times an edge's rest, past {BLOWN_STRETCH}")
        if garment.get("lead_stays_on") is False:
            faults.append(f"{name} sinks {garment['lead_drop_most_m']} m from where it settled to the clip's start")
        for outer, over in garment.get("hem_over_m", {}).items():
            seen = [value for value in over if value is not None]  # None: tucked in a garment between (layered.tucked)
            if seen and min(seen) < LAYER_ROOM_M:
                faults.append(f"{name} hem {min(seen)} m over {outer}'s, under {LAYER_ROOM_M}")
    return faults


FIT_TOLERANCES_M = {"girth_m": 0.03, "width_m": 0.02, "depth_m": 0.02, "sleeve_girth_m": 0.02, "sleeve_width_m": 0.02, "sleeve_past_m": 0.02,
                    "leg_width_m": 0.02, "hem_m": 0.02, "gap_m": 0.01}
# a fitted garment's seen measure within this of the photo's (#223 fit)
LAYER_GIRTH_M = 0.025  # an outer garment's girth at least this over the one under it at every level both cover


def fit_faults(fits):
    """The fit's gate (#223 fit) on each garment's carry `fit` (by name, under to over): every seen target met
    within its kind's FIT_TOLERANCES_M (an unseen one is not gated), no more faces turned over by the fit than the
    carry turned (`folded` against `carry_folded`), and at every level each garment's girth LAYER_GIRTH_M over the girth
    of the one under it nearest there: the faults. A point inside the skin is not gated here: a TRELLIS.2 model's inner
    wall lies inside it, and the drawn garment is gated by the `inside` step."""
    faults = []
    for name, fit in fits.items():
        if fit["folded"] > fit["carry_folded"]:
            faults.append(f"{name} {fit['folded']} faces turned over by the fit, the carry's {fit['carry_folded']}")
        for key, target in fit["targets"].items():
            if key in fit["unseen"]:
                continue
            after = fit["after"].get(key)
            if after is None or abs(after - target) > FIT_TOLERANCES_M[key.split(".")[0]]:
                faults.append(f"{name} {key} {after} against the photo's {target}")
    levels = {key for fit in fits.values() for key in fit["after"] if key.startswith("girth_m.")}
    for key in sorted(levels):
        worn = [(name, fit["after"][key]) for name, fit in fits.items() if key in fit["after"]]
        for (inner, under), (outer, over) in zip(worn, worn[1:]):
            if over - under < LAYER_GIRTH_M:
                faults.append(f"{outer} {key} {over} not {LAYER_GIRTH_M} over {inner}'s {under}")
    return faults


def fits_gathered(home, names):
    """Each garment's carry `fit` (carry/<name>.json), under to over, written to <home>/fit.json."""
    fits = {name: json.loads(carried_model(home, name).with_suffix(".json").read_text())["fit"] for name in names}
    (home / "fit.json").write_text(json.dumps(fits, indent=1))
    return fits


def fit_gated(home):
    """The fit's gate (`fit_faults`) on <home>/fit.json."""
    faults = fit_faults(json.loads((home / "fit.json").read_text()))
    if faults:
        raise Failed("fit gate: " + "; ".join(faults))


def inside_faults(inside):
    """The drawn garments' gate (#223 garm70): no drawn point inside the skin, the garment under it or the shoes past
    drawn_inside.CONTACT_M, and no drawn frame stretched past its sheet's (drawn_inside.STRETCHED_P999_MOST),
    standing or at any walk frame (its `garments`: per garment, each count a frame): the faults."""
    faults = []
    for name, record in inside["garments"].items():
        for key, values in record.items():
            if any(values):
                what = ("stretched past its sheet by the bind" if key == "stretched" else
                        f"inside the {key.removeprefix('under ') if key != 'skin' else 'skin'}")
                faults.append(f"{name} {what}: {sum(1 for value in values if value)} frames, standing {values[0]}, "
                              f"most {max(values)}")
    return faults


def newton_set(job, person):
    """The Newton job with the record's settings on it: its substeps, its friction measured (`garments.worn_friction`:
    cloth on cloth, and on the skin by her record's `skin_fibre`, `skin_mu`), each garment's bending times its
    record's `bending_times`, and every garment's bending damped in proportion to its stiffness by its fabric's
    measured swing (`garments.damping_time` of its `sim` recipe: Newton's edge_kd the time times the hinge's
    stiffness). Its membrane is never damped: the swing measured is a hanging strip's bend, and Newton's tri_kd at half
    that time times mu, over VBD's step at 80 substeps (1/2400 s), is 43 times mu in the step's stiffness, so the
    membrane crept under its weight and never stopped: a's under run's jeans legs
    stretched 3.5% (p95 12.7%) in a second of gravity, the hems 5.6 cm down and her waistband 1.7 cm, against 0.05%
    (0.4%), 2.0 and 0.9 cm with its bending alone damped (#223 12-20). A garment whose record's `newton` says
    `membrane_damped` keeps that membrane damping (its `why` says where): c's roll-neck, squeezed in her armpit's
    3.8 mm slot where the cloth's contacts need 9 mm, ran away undamped (its armpit edges 2.6 to 4.7 times rest, the
    run stopped at frame 107); damped, the stretch stays frozen under her coat's sleeve, and only her arms held some
    14 degrees wider open the slot, a look the owner turned down (#223 12-20)."""
    from tools.characters import garments
    job["substeps"] = person["newton"]["substeps"]
    job["contact"]["mu"], job["contact"]["skin_mu"] = garments.worn_friction(person["newton"]["skin_fibre"])
    for garment in person["garments"]:
        worn = next((item for item in job["garments"] if item["name"] == garment["name"]), None)
        if worn is None:  # the under run's job holds only the garments under the outermost
            continue
        material = worn["material"]
        material["bending"] *= garment.get("newton", {}).get("bending_times", 1.0)
        time = garments.damping_time(garment["sim"])
        material["bending_damping"] = time * material["bending"]
        if garment.get("newton", {}).get("membrane_damped"):
            material["stretch_damping"] = time * material["mu"] / 2.0
    return job


def carried_model(home, name):
    """The garment `name`'s model carried onto her own body (the carry step's)."""
    return home / "carry" / f"{name}.glb"


class Step:
    """One step: its name, the files it reads and writes, its command here, how it runs (`kind`: python, card or
    blender), its cluster spec (None: here only), what it does after its command (`after`, raises Failed on a fault)
    and the steps it may run beside on the cluster (`beside`)."""

    def __init__(self, name, inputs, outputs, command, kind="python", spec=None, after=None, beside=None):
        self.name, self.inputs, self.outputs, self.command = name, list(inputs), list(outputs), command
        self.kind, self.spec, self.after, self.beside = kind, spec, after, beside


def timed(minutes, person):
    """A step's pod minutes, measured at TIMED_FRAMES run frames, for her run's frames (a step over the frames takes
    as much longer: garm80's 299-frame walk)."""
    return math.ceil(minutes * max(1.0, person["newton"]["frames"] / TIMED_FRAMES))


def compared(minutes, person):
    """A step counting every garment's crossings and each pair's: its timed minutes for TIMED_GARMENTS garments, for
    her garments' counts (a garment's own and one per pair)."""
    counts = lambda garments: garments * (garments + 1) // 2  # noqa: E731
    return math.ceil(timed(minutes, person) * max(1.0, counts(len(person["garments"])) / counts(TIMED_GARMENTS)))


def sized(gigabytes, person):
    """A step's pod memory, measured at TIMED_FRAMES run frames, for her run's frames (a step holding every frame
    needs as much more: garm80's jeans bind was killed out of memory twice at 24 GB for 299 frames)."""
    return f"{math.ceil(gigabytes * max(1.0, person['newton']['frames'] / TIMED_FRAMES))}Gi"


def python_step(name, module_name, arguments, inputs, outputs, minutes, memory="16Gi", brought=None, after=None,
                beside=None):
    """A python step: its command here and its pod's spec (people_cloud's python engine, CODE sent up):
    the module run with `arguments`, reading `inputs`, writing `outputs` (brought back as `brought`, when its
    folders hold more than they)."""
    spec = {"engine": "python", "module": module_name, "code": list(CODE), "args": list(arguments),
            "inputs": list(inputs), "outputs": list(brought or outputs), "expect": list(outputs),
            "minutes": minutes, "memory": memory}
    return Step(name, inputs, outputs, module(module_name, *arguments), spec=spec, after=after, beside=beside)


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
    # the hair step's folder beside the head (body.groom_of): the strands the body bares the head for
    caches = [source("head").parent / body_module.HAIR_FOLDER, body_module.SOMA.parent, generated.CLIPS,
              (library / person["dressed"]).parent]
    body = python_step("body", "tools.characters.generated.body", given, given[1:7] + caches,
                       [made / "body.glb", made / "body.npz"], 30, "20Gi", brought=[made])
    return [body] + after_body(person, sources, home)


def arms_clear_of(person):
    """The arms' room off the trunk and legs the frames step keeps (m): her record's `walk` `arms_clear_m` when it
    sets one, else what her garments lay between arm and trunk skin (frames.arms_clearance), to a tenth of a mm."""
    walk = person.get("walk", {})
    if "arms_clear_m" in walk:
        return walk["arms_clear_m"]
    from tools.characters.person import frames
    return round(frames.arms_clearance(person["garments"])[0], 4)


def after_body(person, sources, home):
    """The body's frames and its shoes."""
    made = home / "body"
    walk = person.get("walk", {})
    legs = ["--legs-clear", walk["legs_clear_m"]] if "legs_clear_m" in walk else []
    frames = python_step("frames", "tools.characters.person.frames",
                         [made / "body.glb", home / "frames", "--arms-clear", arms_clear_of(person), *legs,
                          "--run-frames", person["newton"]["frames"]],
                         [made / "body.glb"], [home / "frames/body.npz", home / "frames/measured.json"], 20,
                         brought=[home / "frames"])
    shoe = records.source(person, "shoe_model", sources)
    shoes = python_step("shoes", "tools.characters.generated.shoes", [home / "frames/body.npz", shoe, home / "shoes"],
                        [home / "frames/body.npz", shoe], [home / "shoes/shod.npz"], 20, brought=[home / "shoes"])
    return [frames, shoes]


def carry_steps(person, sources, home):
    """Each garment carried from the library body it was placed on onto her own shod body and fitted to her photo
    (surface_carry.py), side by side on the cluster, each seen one seated after (`seat_step`); one the photo hides
    under another after them, held inside it as seated (`--over`: the model every step after reads, `garment_models`;
    held inside it as carried, b's hoodie's hem stood a layer's room over his jacket's and his jacket's seat lifted it
    14 mm after, 9 mm over his hoodie's against his photo's 2 to 3 cm under, #223 12-18); then the fit's gate."""
    from tools.characters.generated import body as body_module
    shod, library_body = home / "shoes/shod.npz", records.source(person, "library_body", sources)
    photo = [records.source(person, key, sources) for key in ("person_model", "labels", "own_body", "cutout")]
    seen = [garment for garment in person["garments"] if not hidden_under(garment)]
    names = {f"carry_{garment['name']}" for garment in seen}
    models, steps = garment_models(person, home), []
    for garment in seen + [garment for garment in person["garments"] if hidden_under(garment)]:
        model, out = sources / garment["model"], carried_model(home, garment["name"])
        placement = records.source(person, garment["placed_by"], sources)
        laid = ["--sleeves-laid"] if garment.get("sleeves_laid") else []  # surface_carry.sleeves_laid
        fit = ["--fit", *photo, body_module.SOMA, person["name"], garment["name"]]  # surface_carry.fitted
        over = [models[hidden_under(garment)][0]] if hidden_under(garment) else []  # seated before it, its bound
        steps.append(python_step(f"carry_{garment['name']}", "tools.characters.generated.surface_carry",
                                 [model, placement, library_body, shod, out, *laid, *fit, *(["--over"] + over if over else [])],
                                 [model, placement, library_body, shod, *photo, body_module.SOMA, *over],
                                 [out, out.with_suffix(".json")], 20, "24Gi", beside=None if over else names))
        if garment is seen[-1]:
            steps += [seat_step(person, sources, home, worn) for worn in seen if worn.get("seat")]
    gathered = [garment["name"] for garment in person["garments"]]
    steps.append(Step("fit", [carried_model(home, name).with_suffix(".json") for name in gathered], [home / "fit.json"],
                      module("tools.characters.person.route", person["name"], "--fit-gathered", home, *gathered),
                      after=lambda log: fit_gated(home)))
    return steps


def hidden_under(garment):
    """The garment the photo hides `garment` under (its `photo_fit`'s `under`), or None."""
    return garment.get("photo_fit", {}).get("under")


def seat_step(person, sources, home, garment):
    """A garment's seat on its carried model (sheet_bound's `seat`, its cuffs gathered when its record says
    `cuffs_gathered`)."""
    carried, seated = carried_model(home, garment["name"]), garment_models(person, home)[garment["name"]][0]
    gathered = ["gathered"] if garment.get("cuffs_gathered") else []  # sheet_bound.cuffs_gathered
    return python_step(f"seat_{garment['name']}", "tools.characters.generated.sheet_bound",
                       ["seat", carried, records.source(person, CARRIED, sources), home / "shoes/shod.npz", seated,
                        *gathered], [carried, records.source(person, CARRIED, sources), home / "shoes/shod.npz"],
                       [seated], 15)


def opening_of(garment):
    """A garment's own open front (its record's `open` given as {`drape`: [from share, to share, m], `zip`: false}),
    or {} for one cut as a's puffer is (`open`: true, sheet_bound's OPEN_DRAPE and zipped finish)."""
    return garment["open"] if isinstance(garment.get("open"), dict) else {}


def open_words(garment):
    """The open step's words for a garment's own open front (`opening_of`): its drape allowance and, with no zip,
    its fabric's turned edge alone (`sheet_bound.open_words_of`)."""
    opening = opening_of(garment)
    drape = [f"drape={','.join(str(value) for value in opening['drape'])}"] if "drape" in opening else []
    return drape + ([f"bare={garment['drawn']}"] if opening.get("zip") is False else [])


def cut_steps(person, sources, home):
    """Each garment's seat, neck, open cut and quilt lines on its carried model, as her record asks."""
    shod, models, steps = home / "shoes/shod.npz", garment_models(person, home), []
    bound, placement = "tools.characters.generated.sheet_bound", records.source(person, CARRIED, sources)
    for garment in person["garments"]:
        name = garment["name"]
        seated, _ = models[name]
        if garment.get("seat") and hidden_under(garment):  # a seen garment is seated after the carry (`carry_steps`)
            steps.append(seat_step(person, sources, home, garment))
        if garment.get("neck"):
            out = home / "neck" / f"{name}_neck.glb"
            steps.append(python_step(f"neck_{name}", bound, ["neck", seated, shod, out], [seated, shod], [out], 15))
        if garment.get("open"):
            out, mask = home / "open" / f"{name}_open.glb", sources / garment["mask"]
            cutout = records.source(person, "cutout", sources)
            steps.append(python_step(f"open_{name}", bound, ["open", seated, placement, shod, mask, cutout, out,
                                                            *open_words(garment)],
                                     [seated, placement, shod, mask, cutout], [out, out.with_suffix(".json")], 15))
        if garment.get("quilt"):
            out, mask = home / "quilt" / f"{name}.json", sources / garment["mask"]
            photo = records.source(person, "photo", sources)
            steps.append(python_step(f"quilt_{name}", bound, ["quilt", seated, placement, shod, photo, mask, out],
                                     [seated, placement, shod, photo, mask], [out], 15))
    for garment in person["garments"]:  # after every other cut: it reads the collar's garment as cut
        if garment.get("wound"):  # a scarf made again round the neck off its carried piece (generated.scarf)
            name, out = garment["name"], home / "wound" / f"{garment['name']}.glb"
            under, collar = models[garment["wound"]["under"]][1], models[garment["wound"]["collar"]][1]
            reads = [carried_model(home, name), under, shod, collar]
            steps.append(python_step(f"wound_{name}", "tools.characters.generated.scarf", [*reads, out, garment["drawn"]],
                                     reads, [out, out.with_suffix(".json")], 15))
    return steps


def sheets_gated(home, person, folder="sheets"):
    """The sheets' gate on <home>/<folder>/sheets.json (each garment's `own_holes` from her record)."""
    sheets = json.loads((home / folder / "sheets.json").read_text())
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
    """The sheets, dressed in order (`dressed_steps`), the Newton job and run, and the walk."""
    shod, models = home / "shoes/shod.npz", garment_models(person, home)
    sheets, run, placement = home / "sheets", home / "run", records.source(person, CARRIED, sources)
    names = [garment["name"] for garment in person["garments"]]
    given = [f"{garment['name']}={models[garment['name']][1]}={placement}={garment['drawn']}"
             for garment in person["garments"]]  # every sheet's rest its drawn fabric's build under its model
    # (layered.under_model; given only where a record named it, c's garments' rests lay on their models and her drawn
    # coat stood its 4 mm build outside them, #223 12-19)
    inputs = [shod, *(models[name][1] for name in names), placement]
    sheet_files = [sheets / "sheets.json", sheets / "led_in.npz", *(sheets / f"{name}_sim.npz" for name in names)]
    wrapped = [garment["name"] for garment in person["garments"]
               if "scarf" in garment.get("rules", []) or garment.get("neck_held")]
    wrapped = ["--wrapped", ",".join(wrapped)] if wrapped else []  # layered.neck_held: a scarf at its wrap, a collar
    banded = [garment["name"] for garment in person["garments"] if garment.get("hem_held")]
    wrapped += ["--banded", ",".join(banded)] if banded else []  # layered.hem_held: a top's rib hem round the hips
    cloths = [f"{garment['name']}={garment['sim']}" for garment in person["garments"]]
    first = home / "undressed" if len(names) > 1 else sheets
    first_files = [first / path.name for path in sheet_files]
    sheeted = python_step("sheets", "tools.characters.generated.layered", ["sheets", shod, first, *given, *wrapped],
                          inputs, first_files, 40, "40Gi", brought=[first],
                          after=lambda log: sheets_gated(home, person, first.name))
    sheeted.spec["cpu"] = "6"
    steps = [sheeted]
    if len(names) > 1:
        steps += dressed_steps(person, home, inputs, [*given, *wrapped], cloths[:-1])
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
                                           "expect": [run / "run.npz"], "minutes": timed(120, person),
                                           "memory": "40Gi"}))
    drawn = {name: model for name, (_, model) in garment_models(person, home).items()}  # the models the bind lays
    pairs = [(garment["name"], garment["photo_fit"]["under"]) for garment in person["garments"]
             if garment.get("photo_fit", {}).get("under")]  # each hidden garment's drawn hem over its outer's
    hemmed = (["--hems", ",".join(f"{inner}:{outer}" for inner, outer in pairs)] +
              [word for name in dict.fromkeys(name for pair in pairs for name in pair)
               for word in ("--drawn", f"{name}={drawn[name]}")]) if pairs else []
    steps.append(python_step("walk", "tools.characters.generated.layered",
                             ["walk", run / "run.npz", home / "walk.json", *names, "--body", sheets / "led_in.npz",
                              *hemmed],
                             [run / "run.npz", sheets / "led_in.npz",
                              *(drawn[name] for pair in pairs for name in pair)],
                             [home / "walk.json"], compared(20, person), "24Gi",
                             after=lambda log: walk_gated(home, person)))
    return steps


def dressed_steps(person, home, inputs, rows, under_cloths):
    """Dressed in order, as a person dresses (#223 12-16): the garments under the outermost (`under_cloths`, their
    job rows) run alone through the lead-in from their undressed sheets (`under_job`, `under`), then every sheet made
    again with those worn in as they stood at its end (`layered.worn_in`) and the outermost's made over them
    (`dressed`, `layered dressed`; `rows` the sheets' own). One run more a person, not one a layer: each would take a
    lead-in's run (some 15 minutes on a card) and its sheets again."""
    first, under, sheets = home / "undressed", home / "run_under", home / "sheets"
    names = [garment["name"] for garment in person["garments"]]
    under_sims = [first / f"{row.split('=')[0]}_sim.npz" for row in under_cloths]
    worn = REPO / "tools/characters/garments/inside/worn.py"
    newton_inputs = [under / "job.json", first / "led_in.npz", *under_sims]
    dressed = python_step("dressed", "tools.characters.generated.layered",
                          ["dressed", home / "shoes/shod.npz", sheets, under / "run.npz", first / "led_in.npz", *rows],
                          [*inputs, under / "run.npz", first / "led_in.npz"],
                          [sheets / "sheets.json", sheets / "led_in.npz", *(sheets / f"{name}_sim.npz" for name in names)],
                          40, "40Gi", brought=[sheets], after=lambda log: sheets_gated(home, person))
    dressed.spec["cpu"] = "6"
    return [Step("under_job", [first / "sheets.json", first / "led_in.npz", *under_sims], [under / "job.json"],
                 module("tools.characters.generated.layered", "job", first, under / "job.json", *under_cloths,
                        "--frames", 1),
                 after=lambda log: under_set(under / "job.json", person)),
            Step("under", newton_inputs, [under / "run.npz"], [worn, under / "job.json", under / "run.npz"],
                 kind="newton", spec={"engine": "newton", "script": worn, "args": [under / "job.json", under / "run.npz"],
                                      "inputs": newton_inputs, "outputs": [under / "run.npz"],
                                      "expect": [under / "run.npz"], "minutes": 60, "memory": "40Gi"}),
            dressed]


def job_set(path, person):
    """The record's Newton settings written onto the job at `path` (`newton_set`)."""
    path.write_text(json.dumps(newton_set(json.loads(path.read_text()), person), indent=1))


def under_set(path, person):
    """The under run's job at `path` (the garments under the outermost, `layered dressed`): the record's Newton
    settings, run to the clip's first frame and never stopped as slid (the lead-in is what it is run for)."""
    job = newton_set(json.loads(path.read_text()), person)
    job.pop("slid_m", None)
    job.pop("part_share", None)
    path.write_text(json.dumps(job, indent=1))


def bind_steps(person, sources, home):
    """Each garment's bind (beside the others and the hair on the cluster), the hair's rods, the fabrics and tops."""
    run, led_in, models = home / "run/run.npz", home / "sheets/led_in.npz", garment_models(person, home)
    shoes = home / "worn_shoes"  # every bind kept out of the worn shoes (`sheet_bound.kept_out_of_shoes`): made first
    steps, binds = [], {"bind_" + person["garments"][0]["name"], "hair"}  # the innermost bind beside the hair
    for number, garment in enumerate(person["garments"]):
        name, out = garment["name"], home / "bound" / garment["name"]
        extra = ([records.source(person, CARRIED, sources), home / "quilt" / f"{name}.json"]
                 if garment.get("quilt") else [])
        unders = [f"under={low['name']}:{low['drawn']}" for low in person["garments"][:number]]  # innermost first
        drawn = [home / "bound/all" / f"{low['name']}_bound.npz" for low in person["garments"][:number]]
        rules = ["--rules", ",".join(garment["rules"])] if garment.get("rules") else []  # sheet_bound.RULES
        bare = ["bare"] if opening_of(garment).get("zip") is False else []  # a front with no zip: no tape or pull
        arguments = ["draw", run, name, models[name][1], led_in, out, garment["drawn"], *extra, *unders,
                     *(f"drawn={path}" for path in drawn), *rules, *bare, f"shoes={shoes}"]
        files = [out / f"{name}_bound.npz", out / f"{name}_bound.json"]
        pods = garment.get("bind_pods", bind_pods(person))  # a garment's own when its frames draw slower (record)
        bind = python_step(f"bind_{name}", "tools.characters.generated.sheet_bound", arguments,
                           [run, models[name][1], led_in, *extra, *drawn, shoes], files, BIND_MINUTES,
                           garment.get("bind_memory", BIND_MEMORY), brought=[out],
                           after=lambda log, garment=garment, pods=pods: bind_joined(home, garment, pods),
                           beside=None if number else binds)  # kept out of those drawn under it: after them
        bind.spec["pods"], bind.spec["cpu"] = pods, BIND_CPU
        bind.spec["expect"] = [out / f"{name}_bound_part{part}.{kind}" for part in range(pods) for kind in ("npz", "json")]
        bind.outputs.append(home / "bound/all" / f"{name}_bound.npz")  # its link, made here after it (`after`)
        steps.append(bind)
    made, hair, rods = home / "body", records.source(person, "hair", sources), home / "rods"
    clears = [f"{garment['name']}={garment['hair_clear_m']}" for garment in person["garments"]
              if garment.get("hair_clear_m")]
    script = REPO / "tools/characters/generated/hair_swing.py"
    arguments = [made, hair, led_in, run, rods, *clears]
    steps.append(Step("hair", [made, hair, led_in, run], [rods / "swing.npz", rods / "swing.json"],
                      [script, *arguments], kind="newton",
                      spec={"engine": "newton", "script": script, "args": arguments, "inputs": [made, hair, led_in, run],
                            "outputs": [rods], "expect": [rods / "swing.npz", rods / "swing.json"],
                            "minutes": timed(90, person)},
                      beside=binds))
    steps.insert(1, steps.pop())  # the hair beside the innermost bind; the others after it, each out of those under
    if denim_garment(person):
        denim = records.source(person, "denim_fabrics", sources)
        steps.append(Step("fabrics", [denim], [home / "fabrics/denim_toned/surface.json"],
                          module("tools.characters.person.route", "--fabrics", denim, home / "fabrics",
                                 person["name"])))
    tops = records.source(person, "top_fabrics", sources)
    steps.append(Step("tops", [tops], tops_expected(person, home),
                      module("tools.characters.person.route", "--tops", tops, home / "tops", person["name"])))
    steps += paint_steps(person, sources, home)
    drawn = records.source(person, "shoes_drawn", sources)
    steps.insert(0, Step("worn_shoes", [home / "shoes/shod.npz", drawn], [shoes / "worn.json"],
                         module("tools.characters.person.route", "--worn-shoes", home / "shoes", drawn, shoes,
                                person["name"])))  # before the binds, which keep every garment out of them
    return steps


def inside_gated(home, pods):
    """The inside count's pods' parts joined (`drawn_inside.joined`), then the drawn garments' gate (`inside_faults`)
    on <home>/inside/inside.json."""
    from tools.characters.generated import drawn_inside
    out = home / "inside/inside.json"
    if out.with_name("inside_part0.json").exists():  # run here, unshared, it wrote the whole count
        drawn_inside.joined(out, pods)
    faults = inside_faults(json.loads(out.read_text()))
    if faults:
        raise Failed("inside gate: " + "; ".join(faults))


def inside_step(person, home):
    """The drawn garments' points inside the skin, the garment under or the worn shoes, counted at every frame on the bind's pods
    (each its share of the frames: on one pod c's 299-frame walk took 48 minutes) and gated."""
    names = [garment["name"] for garment in person["garments"]]
    led_in, bound, out = home / "sheets/led_in.npz", home / "bound/all", home / "inside/inside.json"
    shoes, run = home / "worn_shoes", home / "run/run.npz"  # the run's sheets: a garment under lying over is no fault
    pods = bind_pods(person)
    step = python_step("inside", "tools.characters.generated.drawn_inside",
                       [led_in, bound, out, *names, "--shoes", shoes, "--run", run],
                       [led_in, bound, shoes, run], [out], timed(30, person) // pods + 10, INSIDE_MEMORY, brought=[out.parent],
                       after=lambda log: inside_gated(home, pods))
    step.spec["pods"] = pods
    step.spec["expect"] = [out.with_name(f"inside_part{part}.json") for part in range(pods)]
    return step


def bind_pods(person):
    """A bind's pods: one for every TIMED_FRAMES run frames (each draws every pods-th frame, `sheet_bound.shared_frames`),
    so each pod's time and memory are those of a 96-frame bind (#223 garm84: the 299-frame walk drawn on one core took
    1 to 3.7 hours a garment, asked 75 GB and waited hours for an L40S node)."""
    return math.ceil(person["newton"]["frames"] / TIMED_FRAMES)


def bind_joined(home, garment, pods):
    """The bind's pods' parts joined into its one npz and report (`sheet_bound.joined`), then gathered."""
    from tools.characters.generated import sheet_bound
    out = home / "bound" / garment["name"]
    if (out / f"{garment['name']}_bound_part0.npz").exists():  # run here, unshared, it wrote the whole npz
        sheet_bound.joined(out, garment["name"], pods)
    bound_gathered(home, garment)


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


def denim_garment(person):
    """The person's garment drawn in denim (one at most, render_input), or None."""
    return next((garment for garment in person["garments"] if garment["drawn"] == "denim"), None)


def paint_of(home, name):
    """Where the paint step leaves the garment `name`'s own paint toned to her photo (`paint_toned_written`)."""
    return home / "paint" / f"{name}_paint.png"


def paint_steps(person, sources, home):
    """For each garment whose record names its photo `paint_mask`: its drawn model's own paint (the one the bind lays,
    `garment_models`; c's wound scarf's cables) toned onto the photo's pixels of it (`paint_toned_written`), for the
    render to draw with its fabric's relief. Run here: one picture's toning, seconds."""
    photo, models = records.source(person, "photo", sources), garment_models(person, home)
    steps = []
    for garment in person["garments"]:
        if garment.get("paint_mask"):
            name, mask, out = garment["name"], sources / garment["paint_mask"], paint_of(home, garment["name"])
            steps.append(Step(f"paint_{name}", [models[name][1], photo, mask], [out, out.with_suffix(".json")],
                              module("tools.characters.person.route", "--paint", models[name][1], photo, mask, out,
                                     person["name"])))
    return steps


def paint_toned_written(model, photo, mask, out):
    """The model's own paint toned onto the photo garment its `mask` holds (worn.model_paint_toned) written to `out`,
    the toning's record beside it (<out>.json): the record."""
    import trimesh
    from tools.characters.generated import worn
    picture, record = worn.model_paint_toned(trimesh.load(model, force="mesh", process=False), photo, mask)
    out.parent.mkdir(parents=True, exist_ok=True)
    picture.save(out)
    out.with_suffix(".json").write_text(json.dumps(record, indent=1, default=float))
    return record


def tops_expected(person, home):
    """What the tops step leaves under <home>/tops: each garment's toned fabric but the denim's (<drawn>_toned, read
    by blender_render's top material) and, with a garment drawn in nylon, the zip's marks its trims are drawn with."""
    kinds = sorted({garment["drawn"] for garment in person["garments"] if garment["drawn"] != "denim"})
    zips = [home / "tops/zip_moulded_grey/decal.png", home / "tops/zip_pull_grey/decal.png"] if "nylon" in kinds else []
    return [home / "tops" / f"{kind}_toned" / "surface.json" for kind in kinds] + zips


def fabrics_made(denim, out, name):
    """The denim fabrics copied to `out` and the thread marks (the whiskers, the belt loop) drawn again with the
    wearer's thread (sheet_bound.thread_marks, off her denim garment's construction): the marks' sizes."""
    from tools.characters.garments import fabrics
    from tools.characters.generated import sheet_bound
    thread = tuple(denim_garment(records.read(name))["construction"]["thread_linear"])
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(denim, out)
    found = {}
    for mark, entry in sheet_bound.thread_marks(("whiskers_denim_fade", "belt_loop_jeans_gold"), thread).items():
        (out / mark).mkdir(parents=True, exist_ok=True)
        found[mark] = fabrics.mark_written(out / mark, mark, entry)[1]
    return found


def tops_made(tops, out, name):
    """The tops' fabrics copied to `out`, each toned tile's far tile written where it has none (blender_render reads
    it; c's tops came without), and, when the person wears a garment drawn in nylon, the zip's marks drawn under it
    (sheet_bound.trims): the marks' sizes."""
    from tools.characters.generated import sheet_bound
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(tops, out)
    for toned in out.glob("*_toned"):
        if not (toned / "colour_far.png").exists():
            sheet_bound.far_written(toned)
    zipped = any(garment["drawn"] == "nylon" for garment in records.read(name)["garments"])
    return sheet_bound.trims(out) if zipped else {}


def worn_shoes_made(fitted, drawn, out):
    """Her shoes for the render: the shoes step's models fitted to her feet (`fitted`, shoes.py's folder: each shoe's
    render model, its skin weights and the skin hidden under the tops) in the drawn shoes' look (`drawn`, a drawn
    folder's worn.json shoe entries with their paint and fabric; the same shoe model, so its paint fits). The drawn
    folder's own models stood at the feet of the body it was made on (garm80: a's left shoe between her feet).
    Returns the shoes written."""
    out.mkdir(parents=True, exist_ok=True)
    entries = [entry for entry in json.loads((drawn / "worn.json").read_text()) if "skin" in entry]
    for entry in entries:
        shutil.copy(drawn / entry["paint"], out / entry["paint"])
        shutil.rmtree(out / entry["fabric"], ignore_errors=True)
        shutil.copytree(drawn / entry["fabric"], out / entry["fabric"])
        for suffix in ("_render.glb", "_skin.npz"):
            shutil.copy(fitted / f"{entry['name']}{suffix}", out / f"{entry['name']}{suffix}")
        shutil.copy(fitted / "hidden.npz", out / entry["hide_body"])
    (out / "worn.json").write_text(json.dumps(entries, indent=1))
    return [entry["name"] for entry in entries]


def render_given(person, sources, home, shots, twin=None):
    """The render input (`render_input.py`) for her renders under <home>/renders (with `twin`, a capture key: the
    photo twin's studio in place of the park)."""
    from tools.characters.generated import person as generated
    swing_path = home / "rods/swing.npz"
    return {"made": str(home / "body"), "head": str(records.source(person, "head", sources)),
            "hair": str(records.source(person, "hair", sources)), "library": str(generated.LIBRARY),
            "run_body": str(home / "sheets/led_in.npz"), "bound": str(home / "bound/all"),
            "garments": [{"name": garment["name"], "drawn": garment["drawn"],
                          **({"paint": str(paint_of(home, garment["name"]))} if garment.get("paint_mask") else
                             {"paint": str(home / "tops" / garment["paint"])} if garment.get("paint") else {})}
                         for garment in person["garments"]],
            **({"denim_fabrics": str(home / "fabrics"), "tones": str(records.source(person, "tones", sources))}
               if denim_garment(person) else {}),
            "top_fabrics": str(home / "tops"), "shoes": str(home / "worn_shoes"),
            "swing": str(swing_path), "still_samples": person["render"]["still_samples"],
            "film_samples": person["render"]["film_samples"], "shots": list(shots),
            "out": str(home / ("renders_twin" if twin else "renders")), **({"twin": str(twin)} if twin else {})}


def stale_fibres(given):
    """The render input `given`'s strand finishes (its hair step's and its head's lids') not fitted on the swatch table
    the people are drawn by (`fibre.stale_fits`): the faults. The renderer draws a fibre.json as it is, so a fit read
    off a table drawn since in another view draws off its photo (#223: a's hair redder and darker after 2026-12-06)."""
    from tools.characters.generated import fibre
    return fibre.stale_fits([given["hair"], pathlib.Path(given["head"]) / "lids"])


def render_step(person, sources, home, shots, twin=None):
    """The render: its input written, Blender on a card, its pictures checked, the film made one mp4."""
    given = render_given(person, sources, home, shots, twin)
    path = home / "render_input.json"
    from tools.characters.person import frames
    expected = render_input.expected(given, frames.FILM_START, person["newton"]["frames"])
    keys = render_input.paths_of(given)
    inputs = [pathlib.Path(given[key]) for key in keys] + [pathlib.Path(given["swing"])] + ([twin] if twin else [])
    paints = [pathlib.Path(item["paint"]) for item in given["garments"] if item.get("paint")]
    inputs += [paint for paint in paints if not any(folder in paint.parents for folder in inputs)]  # the paint step's
    renders = pathlib.Path(given["out"])
    film = [renders / "walk.mp4"] if "film" in shots else []

    def after(log):
        missing = [str(item) for item in expected if not item.exists()]
        if missing:
            raise Failed(f"render: {len(missing)} pictures missing ({', '.join(missing[:3])})")
        if film:
            film_made(renders)

    return Step("render", inputs, [*expected, *film], [HERE / "blender_render.py", path], kind="blender",
                spec={"engine": "blender", "script": HERE / "blender_render.py", "args": [path],
                      "inputs": [REPO / "tools/characters", path, *inputs], "outputs": [renders],
                      "expect": expected, "pods": person["render"]["pods"],
                      "minutes": timed(50 * 2, person) // person["render"]["pods"],
                      "classes": ["gpu-24gb", "gpu-48gb"]},
                after=after), given


def film_made(renders):
    """renders/film/<nnn>.png made one mp4 at FILM_FPS, renders/walk.mp4."""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FILM_FPS), "-i",
                    str(renders / "film/%03d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    str(renders / "walk.mp4")], check=True)


def steps_of(person, sources, home, shots, twin=None):
    """Her route's steps in order: (the steps, the render input)."""
    render, given = render_step(person, sources, home, shots, twin)
    return (body_steps(person, sources, home) + carry_steps(person, sources, home) + cut_steps(person, sources, home)
            + cloth_steps(person, sources, home) + bind_steps(person, sources, home) + [inside_step(person, home), render]
            ), given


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


def run_on_cluster(step, home, log):
    """`step` on the cluster (people_cloud, its spec written to <home>/specs/<step>.json); never here."""
    spec = home / "specs" / f"{step.name}.json"
    spec.parent.mkdir(parents=True, exist_ok=True)
    spec.write_text(json.dumps(step.spec, indent=1, default=str))
    with open(log, "a") as out:
        code = subprocess.run([PYTHON, str(PEOPLE_CLOUD), str(spec), "--who", f"route {home.name} {step.name}"],
                              stdout=out, stderr=subprocess.STDOUT, cwd=REPO).returncode
    if code:
        raise Failed(f"{step.name}: the cluster run failed: {last_line(log)}")


def last_line(log):
    """The log's last line, cut to 300 characters."""
    lines = pathlib.Path(log).read_text().splitlines() if pathlib.Path(log).exists() else []
    return lines[-1][:300] if lines else "(no output)"


def ran(step, home, cluster):
    """`step` run (on the cluster when asked and it has a spec), its `after` done, its stamp written: its old stamp
    gone first, so a step that fails (its gate among it) is never up to date (garm85: the inside gate failed, its
    output and an earlier stamp left it done, and the next run would have rendered past it)."""
    (home / "stamps" / f"{step.name}.json").unlink(missing_ok=True)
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
    missing = [str(path) for path in step.outputs if not pathlib.Path(path).exists()]
    if missing:
        raise Failed(f"{step.name}: {len(missing)} outputs not written ({', '.join(missing[:3])})")
    stamp = home / "stamps" / f"{step.name}.json"
    stamp.parent.mkdir(parents=True, exist_ok=True)
    stamp.write_text(json.dumps(stamp_of(step)))
    print(f"{step.name}: done in {(time.time() - began) / 60:.1f} min ({last_line(log)})", flush=True)


def chosen(steps, home, only=None, start=None, end=None):
    """The steps to run: `only` that one, from `start` on all, else those not up to date and every one after that
    reads what one of those makes (`reads_made`); none after `end` (a run stopped before its render while a fault
    another step makes is still open, #223 12-14)."""
    names = [step.name for step in steps]
    for name in filter(None, (only, start, end)):
        if name not in names:
            raise SystemExit(f"no step {name!r}: the steps are {', '.join(names)}")
    if end:
        return [step for step in chosen(steps, home, only, start) if names.index(step.name) <= names.index(end)]
    if only:
        return [step for step in steps if step.name == only]
    if start:
        return steps[names.index(start):]
    found = []
    for step in steps:
        if not up_to_date(step, home) or reads_made(step, found):
            found.append(step)
    return found


def reads_made(step, earlier):
    """Whether `step` reads an output of one of the `earlier` steps (an input that is that output or a folder holding
    it)."""
    made = [pathlib.Path(path) for other in earlier for path in other.outputs]
    return any(output == pathlib.Path(given) or pathlib.Path(given) in output.parents
               for given in step.inputs for output in made)


def run_steps(steps, home, cluster):
    """The steps in order; on the cluster a step's `beside` steps next to it start side by side, and a later step
    waits only on those of them whose outputs it reads (`reads_made`), so the hair's pod (its rods read by the render
    alone) no longer holds back the binds after it; a side step that ended is joined at the next step, so its failure
    stops the route there, and every one is joined before this returns (#223)."""
    index, running = 0, {}
    with concurrent.futures.ThreadPoolExecutor(max(len(steps), 1)) as pool:
        while index < len(steps):
            group = [steps[index]]
            while (cluster and group[0].beside and index + len(group) < len(steps)
                   and steps[index + len(group)].name in group[0].beside):
                group.append(steps[index + len(group)])
            for step in [step for step, future in running.items()
                         if future.done() or any(reads_made(member, [step]) for member in group)]:
                running.pop(step).result()
            if len(group) == 1:
                ran(group[0], home, cluster)
            else:
                running.update((step, pool.submit(ran, step, home, cluster)) for step in group)
            index += len(group)
        for step in list(running):
            running.pop(step).result()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name")
    parser.add_argument("--sources", type=pathlib.Path)
    parser.add_argument("--home", type=pathlib.Path)
    parser.add_argument("--cluster", action="store_true")
    parser.add_argument("--only")
    parser.add_argument("--from", dest="start")
    parser.add_argument("--to", dest="end")
    parser.add_argument("--shots", default=",".join((*render_input.SHOTS, "film")))
    parser.add_argument("--twin", type=pathlib.Path, help="a capture key: the stills in the photo twin's studio")
    parser.add_argument("--fabrics", nargs=2, type=pathlib.Path, help=argparse.SUPPRESS)  # the fabrics step's own
    parser.add_argument("--tops", nargs=2, type=pathlib.Path, help=argparse.SUPPRESS)  # the tops step's own
    parser.add_argument("--worn-shoes", nargs=3, type=pathlib.Path, help=argparse.SUPPRESS)  # the worn_shoes step's
    parser.add_argument("--paint", nargs=4, type=pathlib.Path, help=argparse.SUPPRESS)  # a paint_<name> step's own
    parser.add_argument("--fit-gathered", nargs="+", help=argparse.SUPPRESS)  # the fit step's own: <home> <names>
    given = parser.parse_args()
    if given.fit_gathered:
        home, *names = given.fit_gathered
        print(json.dumps({name: fit["after"] for name, fit in fits_gathered(pathlib.Path(home), names).items()}))
        return
    if given.fabrics:
        print(json.dumps(fabrics_made(*given.fabrics, given.name)))
        return
    if given.tops:
        print(json.dumps(tops_made(*given.tops, given.name), default=str))
        return
    if given.worn_shoes:
        print(json.dumps(worn_shoes_made(*given.worn_shoes)))
        return
    if given.paint:
        print(json.dumps(paint_toned_written(*given.paint), default=float))
        return
    if not given.sources:
        parser.error("--sources is needed")
    person = records.read(given.name)
    home = given.home or home_of(given.name)
    steps, render = steps_of(person, given.sources, home, given.shots.split(","), given.twin)
    try:
        todo = chosen(steps, home, given.only, given.start, given.end)
        print(f"{person['name']}: {len(todo)} of {len(steps)} steps to run ({', '.join(step.name for step in todo)})",
              flush=True)
        # the render input is checked whole, so it is written only once the steps that make its inputs have run
        made = [step for step in todo if step.name != "render"]
        run_steps(made, home, given.cluster)
        if len(made) < len(todo):
            stale = stale_fibres(render)
            if stale:
                raise Failed("render: " + "; ".join(stale))
            home.mkdir(parents=True, exist_ok=True)
            render_input.written(home / "render_input.json", render)
            run_steps([step for step in todo if step.name == "render"], home, given.cluster)
    except (Failed, ValueError, KeyError) as fault:
        print(f"ROUTE FAILED {fault}", flush=True)
        raise SystemExit(1)
    print("ROUTE DONE", flush=True)


if __name__ == "__main__":
    main()
