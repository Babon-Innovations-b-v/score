"""The refinement layer (#249, PRD #243; the owner's 11-30 playtest: "rocket not clean", "cockpit not yet the quality
wanted"): a bounded loop that brings one laid object, or a whole place's worst objects, closer to its concept.

    refine(folder, target, preset, close_up=None, material=None) -> its record (also <folder>/refine.json)

A round makes one change and measures again; it keeps the change only when the measure rises and the shape and
finish checks find no more faults than before, else the scene is put back as it was (scene.usda and place.json).

- **The changes**, each one of the place's own tools, free on this PC: `refinish` (finished.refinish: every shown
  part laid as its nearest palette variant) when the finish check fails the object and it was not refinished this
  run; else `remake` (maker.make: TRELLIS.2 on this PC's card through the card queue, at remake `round`'s first seed,
  generate.seeds_for, never the seed made before; set over the model it replaces and laid at its pose; a kit piece,
  with no made record, at its box's size from `--close-up` with `--material`).
- **The measure**: `prop` counts the shape and finish faults (shapes/, finished/), one round. `key` (the game's key
  models: the rocket, the cockpit pieces) asks a vision judge (Claude on the subscription, EUR 0, kept by its body's
  hash: claude_code.CACHE) to score 0 to TOP how well VIEWS fixed views of the object (set once round its first box,
  rendered through the card queue) show what its close-up shows, up to ROUNDS rounds. `place` judges the place's
  objects with faults, worst first, WORST a round.
- **The hard stop**: a preset's round limit; a plateau (the score not rising PLATEAU rounds running, the owner's rule
  of 2026-11-25); the top score; an object with nothing left to change. Never a paid step: every round runs with
  SCORE_FREE_ONLY=1 and SCORE_CLOUD=local (2099 has no money: this PC's card only).
- **A kept change is written into the version's script.json** (when the folder holds one): a remake's address on
  the step that lays the object, a refinish as its step, so the script still builds the scene (#250).
- **Every round is recorded** in <folder>/refine.json: {"objects": {name: [{"round", "change", "what", "score",
  "faults", "kept", "why"}]}, "runs": [{"target", "preset", "stopped"}]}; a later run carries on from it.
"""
import dataclasses
import json
import os
import pathlib

from score.stages import place_build

RECORD = "refine.json"
SAVED = ("scene.usda", "place.json")  # what a round may change and is put back when it is not kept
PLATEAU = 2  # rounds running whose score did not rise before the loop stops (owner, 2026-11-25: "stop on a plateau")
TOP = 10  # the judge's best score: an object judged so has nothing left to rise to
VIEWS = 4  # fixed views of a judged object, round it at its box's height
VIEW_FOV = 40.0  # degrees across a judged object's view
VIEW_DISTANCE = 1.6  # the view's distance from the box centre, in the box's longest sides
JUDGE_WIDTH = 960  # pixels across a judged view (a review's, never shipped)
SHOWN = 768  # pixels across each picture's longer side as asked
CALLER = "refine-judge"
FINISH_FAULT = "no library finish"  # finished.FAULT, read without importing the check


@dataclasses.dataclass(frozen=True)
class Preset:
    rounds: int  # the most rounds an object (or, for `place`, the place) is given
    judged: bool  # whether a vision judge scores each round, else the faults' count alone
    worst: int = 0  # `place`: the objects refined a round, worst first


PRESETS = {"prop": Preset(rounds=1, judged=False), "key": Preset(rounds=6, judged=True),
           "place": Preset(rounds=3, judged=True, worst=3)}


@dataclasses.dataclass
class Tools:
    """What a round calls; the real ones by default, a test's stubs in their place."""
    faults: object  # (folder, name) -> [fault dict]
    judge: object  # (folder, name, views, close_up) -> (score, reason)
    changes: dict  # {change: (folder, name, round, close_up, material) -> what changed}
    objects: object  # (folder) -> [object name]


def free_only():
    """This process and every one it starts held to free work: no rent, no paid model, this PC's card only."""
    os.environ["SCORE_FREE_ONLY"] = "1"
    os.environ["SCORE_CLOUD"] = "local"


def record_of(folder):
    path = pathlib.Path(folder) / RECORD
    return json.loads(path.read_text()) if path.is_file() else {"objects": {}, "runs": []}


def write_record(folder, record):
    (pathlib.Path(folder) / RECORD).write_text(json.dumps(record, indent=1))


def snapshot(folder):
    """{file name: its bytes} of what a round may change (SAVED)."""
    folder = pathlib.Path(folder)
    return {name: (folder / name).read_bytes() for name in SAVED if (folder / name).is_file()}


def restored(folder, saved):
    """The files of `saved` written back, and an open stage of the scene read again from them."""
    folder = pathlib.Path(folder)
    for name, content in saved.items():
        (folder / name).write_bytes(content)
    from pxr import Sdf
    layer = Sdf.Layer.Find(str((folder / "scene.usda").resolve()))
    if layer:
        layer.Reload(force=True)


def chosen(faults, tried):
    """The round's change: a refinish when the finish check fails the object and none was tried this run, else a
    remake."""
    if any(fault.get("fault") == FINISH_FAULT for fault in faults) and "refinish" not in tried:
        return "refinish"
    return "remake"


def measured(folder, name, preset, tools, views, close_up):
    """(the object's score, its faults, the judge's reason): the judge's score when the preset judges, else minus its
    faults' count."""
    faults = tools.faults(folder, name)
    if not preset.judged:
        return -len(faults), faults, ""
    score, reason = tools.judge(folder, name, views, close_up)
    return float(score), faults, reason


def stopped_why(rounds, preset, limit):
    """Why an object's rounds stop now (None while they go on): its limit, a plateau, the top score, nothing to
    change."""
    made = [entry for entry in rounds if entry["round"] > 0]
    if made and made[-1].get("why") == "nothing to change":
        return "nothing to change"
    if len(made) >= limit:
        return "round limit"
    if len(made) >= PLATEAU and not any(entry["kept"] for entry in made[-PLATEAU:]):
        return "plateau"
    best = max(entry["score"] for entry in rounds if entry["kept"])
    if preset.judged and best >= TOP:
        return "top score"
    return None


def one_round(folder, name, preset, tools, rounds, views, close_up, material):
    """One change to the object, measured, kept only when its score rises and its faults do not grow (else the scene
    put back); the round's record."""
    best = max((entry for entry in rounds if entry["kept"]), key=lambda entry: entry["score"])
    number = rounds[-1]["round"] + 1
    faults = tools.faults(folder, name)
    if not preset.judged and not faults:
        return {"round": number, "change": None, "what": None, "score": best["score"], "faults": 0, "kept": False,
                "why": "nothing to change"}
    change = chosen(faults, {entry["change"] for entry in rounds})
    saved = snapshot(folder)
    try:
        what = tools.changes[change](folder, name, number, close_up, material)
    except Exception as why:
        restored(folder, saved)  # a change cut short leaves the scene as it was, then is recorded or raised
        if not isinstance(why, place_build.Refused):
            raise
        return {"round": number, "change": change, "what": None, "score": best["score"], "faults": best["faults"],
                "kept": False, "why": f"refused: {why}"}
    score, now, reason = measured(folder, name, preset, tools, views, close_up)
    kept = score > best["score"] and len(now) <= best["faults"]
    if not kept:
        restored(folder, saved)
    else:
        scripted(folder, name, change, what)
    why = reason or ("faults fell" if kept else "no fewer faults")
    return {"round": number, "change": change, "what": what, "score": score, "faults": len(now), "kept": kept,
            "why": why}


def scripted(folder, name, change, what):
    """A kept change written into the version's script.json, when the folder holds one (#250: a version is its script,
    built again from empty), so the script still builds the scene: a remake's new address on the step that lays the
    object (its relation kept; an earlier refinish of the old model dropped), else its own `put`; a refinish its
    step."""
    from score.stages.place_build import script
    path = pathlib.Path(folder) / script.SCRIPT
    if not path.is_file():
        return
    read = json.loads(path.read_text())
    steps = read["steps"]
    if change == "refinish":
        steps.append({"step": "refinish", "name": name})
    else:
        steps[:] = [step for step in steps if step != {"step": "refinish", "name": name}]
        laying = [step for step in steps if step.get("name") == name and "address" in step]
        for step in laying:
            step["address"] = what["address"]
        if not laying:
            steps.append(what["step"])
    path.write_text(json.dumps(read, indent=1) + "\n")


def object_rounds(folder, name, preset, tools, record, limit, close_up=None, material=None):
    """The object's rounds run until one of stopped_why's limits, each written to refine.json as it ends; why they
    stopped."""
    rounds = record["objects"].setdefault(name, [])
    views = judged_views(folder, name, record) if preset.judged else []
    if not rounds:
        score, faults, reason = measured(folder, name, preset, tools, views, close_up)
        rounds.append({"round": 0, "change": None, "what": None, "score": score, "faults": len(faults),
                       "kept": True, "why": reason or "as laid"})
        write_record(folder, record)
    begun = len([entry for entry in rounds if entry["round"] > 0])
    while True:
        why = stopped_why(rounds, preset, begun + limit)
        if why:
            return why
        rounds.append(one_round(folder, name, preset, tools, rounds, views, close_up, material))
        write_record(folder, record)


def judged_views(folder, name, record):
    """The named views a judged object is drawn from: set once round its first box (kept in refine.json `views`), so
    every round is judged from the same cameras."""
    views = record.setdefault("views", {})
    if name not in views:
        box = next(entry["box"] for entry in place_build.listing(folder)["objects"] if entry["name"] == name)
        views[name] = view_names(folder, name, box)
    return views[name]


def view_names(folder, name, box):
    """VIEWS views written round `box` ([[x, y, z] low, high]) at its height, each looking at its centre; their
    names."""
    import math
    low, high = box
    centre = [(low[axis] + high[axis]) / 2 for axis in range(3)]
    reach = VIEW_DISTANCE * max(high[axis] - low[axis] for axis in range(3))
    names = []
    for number in range(VIEWS):
        heading = math.radians(45 + 360 * number / VIEWS)
        eye = [centre[0] + reach * math.cos(heading), centre[1] + reach / 3, centre[2] + reach * math.sin(heading)]
        names.append(f"refine_{name}_{number}")
        place_build.view(folder, names[-1], eye, centre, VIEW_FOV)
    return names


def ranked(folder, tools, record, worst):
    """The `worst` objects of the place to refine this round: those the checks fault, most faults first, then the
    lowest judged score so far."""
    def latest(name):
        rounds = record["objects"].get(name)
        return max(entry["score"] for entry in rounds if entry["kept"]) if rounds else 0.0
    faulted = {name: len(tools.faults(folder, name)) for name in tools.objects(folder)}
    faulted_names = [name for name, count in faulted.items() if count]
    return sorted(faulted_names, key=lambda name: (-faulted[name], latest(name)))[:worst]


def place_rounds(folder, preset, tools, record):
    """`preset.rounds` rounds over the place, each refining its worst objects one round; why they stopped."""
    stalled = 0
    for _ in range(preset.rounds):
        names = ranked(folder, tools, record, preset.worst)
        if not names:
            return "nothing to change"
        kept = False
        for name in names:
            object_rounds(folder, name, preset, tools, record, 1)
            kept = kept or record["objects"][name][-1]["kept"]
        stalled = 0 if kept else stalled + 1
        if stalled >= PLATEAU:
            return "plateau"
    return "round limit"


def refine(folder, target, preset, close_up=None, material=None, tools=None):
    """The object `target` (None: the place) refined by `preset`'s rounds, every round in <folder>/refine.json; the
    record."""
    if preset not in PRESETS:
        raise place_build.Refused(f"{preset}: not a preset ({', '.join(PRESETS)})")
    if (target is None) != (preset == "place"):
        raise place_build.Refused("the `place` preset refines the place (--place); `key` and `prop` one object")
    free_only()
    tools = tools or real_tools()
    record = record_of(folder)
    chosen_preset = PRESETS[preset]
    if target is None:
        why = place_rounds(folder, chosen_preset, tools, record)
    else:
        why = object_rounds(folder, target, chosen_preset, tools, record, chosen_preset.rounds, close_up, material)
    record["runs"].append({"target": target or "place", "preset": preset, "stopped": why})
    write_record(folder, record)
    return {"target": target or "place", "preset": preset, "stopped": why,
            "rounds": {name: rounds[-1] for name, rounds in record["objects"].items()},
            "record": str(pathlib.Path(folder) / RECORD)}


# --- the real tools -------------------------------------------------------------------------------------------------

def real_tools():
    return Tools(faults=object_faults, judge=judged, changes={"refinish": refinished, "remake": remade},
                 objects=object_names)


def object_names(folder):
    stage, place = place_build.opened(folder)
    objects = stage.GetPrimAtPath(f"/{place}/Objects")
    return [prim.GetName() for prim in objects.GetChildren()] if objects else []


def object_faults(folder, name):
    """The shape and finish checks' faults of the object, as ready/ tells them."""
    from score.stages.place_build import finished, shapes
    stage, place = place_build.opened(folder)
    return shapes.faults(stage, place).get(name, []) + finished.faults(stage, place).get(name, [])


def refinished(folder, name, number, close_up, material):
    from score.stages.place_build import finished
    return {"refinish": finished.refinish(folder, name)}


def made_record(folder, address):
    """The maker's record of a made model laid from `address` (made/<entry>/<entry>.json), or None for a kit piece."""
    entry = (address or "").split("/", 1)[-1].split("@")[0]
    path = pathlib.Path(folder) / "made" / entry / f"{entry}.json"
    return json.loads(path.read_text()) if path.is_file() else None


def laid(folder, name):
    """(the object's address, its pose (at, turn, scale), its box) as laid."""
    found = next((entry for entry in place_build.listing(folder)["objects"] if entry["name"] == name), None)
    if not found:
        raise place_build.Refused(f"{name}: no such object laid")
    return found["address"], (found["at"], found["turn"], found["scale"]), found["box"]


def remake_plan(record, close_up, material):
    """(the picture source, the material class) a remake is made from: the made record's, else the ones given."""
    source = close_up or (record or {}).get("picture", {}).get("source")
    parts = (record or {}).get("physics", {}).get("parts") or [{}]
    material = material or parts[0].get("class")
    if not source or not material:
        raise place_build.Refused("a kit piece's remake needs --close-up (concept/<n>, take/<take> or a cut-out) and "
                                  "--material (its class)")
    return source, material


def remade(folder, name, number, close_up, material):
    """The object made again with TRELLIS.2 on this PC's card at remake `number`'s first seed (never the one made
    before), set over the model it replaces (a kit piece: at its box's size) and laid at its pose."""
    from score.stages.place_build import maker
    from score.stages.place_build.maker import generate
    address, (at, turn, scale), box = laid(folder, name)
    record = made_record(folder, address)
    source, material = remake_plan(record, close_up, material)
    seed = generate.seeds_for(number)[0]
    if record:
        answer = maker.make(folder, f"{name}_r{number}", source, material, like=address, seed=seed)
        step = {"step": "put", "name": name, "address": answer["address"], "at": at, "turn": turn, "scale": scale}
    else:
        low, high = box
        size = [high[0] - low[0], high[2] - low[2], high[1] - low[1]]  # wide, deep, tall
        answer = maker.make(folder, f"{name}_r{number}", source, material, size=size, seed=seed)
        step = {"step": "put", "name": name, "address": answer["address"],
                "at": [(low[0] + high[0]) / 2, low[1], (low[2] + high[2]) / 2], "rest": True}
    place_build.put(folder, **{key: value for key, value in step.items() if key != "step"})
    return {"address": answer["address"], "seed": seed, "source": source, "step": step}


def close_up_of(folder, name, close_up):
    """The cut-out picture the object is judged against: `close_up` (as `make` reads a source), else the picture its
    made record names."""
    from score.stages.place_build import maker
    address = laid(folder, name)[0]
    source, _ = remake_plan(made_record(folder, address), close_up, "judged")
    work = pathlib.Path(folder) / "refine" / name
    work.mkdir(parents=True, exist_ok=True)
    return maker.picture_of(folder, source, address, work)[0]


def png(path):
    """The picture at `path` as PNG bytes, its longer side SHOWN."""
    import io
    from PIL import Image
    image = Image.open(path).convert("RGB")
    image.thumbnail((SHOWN, SHOWN))
    encoded = io.BytesIO()
    image.save(encoded, "PNG")
    return encoded.getvalue()


def asking_body(words, close_up, drawings):
    """The judge's ask (a Gemini generateContent body, as claude_code reads one): the close-up and each view (PNG
    bytes), answered as a score 0 to TOP and its reason."""
    from score.stages.place_build.maker import front
    parts = [{"text": "The CONCEPT close-up of the object:"}, front.inline(close_up)]
    for number, drawing in enumerate(drawings, 1):
        parts += [{"text": f"Render {number}:"}, front.inline(drawing)]
    text = (f"The renders show a 3D model of one object laid in a scene, from fixed views round it. The object: "
            f"{words}. Score from 0 to {TOP} how well the model matches the object the concept close-up shows: its "
            f"shape and proportions, its parts and details (buttons, holes, seams, panels), its clean edges and its "
            f"colours and materials. {TOP} is indistinguishable in design; 0 is another object. Judge the model "
            "itself, not the scene's light or the camera. `score` is the number; `reason` names what still differs.")
    schema = {"type": "OBJECT", "properties": {"reason": {"type": "STRING"}, "score": {"type": "NUMBER"}},
              "required": ["reason", "score"]}
    return {"contents": [{"role": "user", "parts": [*parts, {"text": text}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": schema}}


def judged(folder, name, views, close_up, ask=None):
    """(the judge's score of the object, its reason): its views rendered through the card queue (render.render) and
    asked against its close-up; `ask` takes the body and gives the answer's JSON text (a test's), else Claude's."""
    from score.stages.place_build import render
    shown = render.render(folder, JUDGE_WIDTH, views)["views"]
    body = asking_body(name.replace("_", " "), png(close_up_of(folder, name, close_up)),
                       [png(shown[view]) for view in views])
    answer = json.loads((ask or claude_ask)(body))
    score = float(answer["score"])
    if not 0 <= score <= TOP:
        raise ValueError(f"the judge scored {score}, outside 0 to {TOP}: {answer}")
    return score, str(answer.get("reason", ""))


def claude_ask(body):
    """The ask sent to Claude on the subscription (EUR 0), its answer's JSON text."""
    from score.adapters.models import claude_code
    answer = claude_code.asked({"judge": body}, caller=CALLER)["judge"]
    if isinstance(answer, Exception):
        raise ValueError(f"no judge answer: {answer}")
    return answer

