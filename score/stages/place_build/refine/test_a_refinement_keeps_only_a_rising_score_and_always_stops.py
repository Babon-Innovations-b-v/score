"""Invariant: a refinement round keeps its change only when the object's score rises and its shape and finish faults
do not grow (else the scene is put back as it was), every round is recorded in refine.json, and the loop always
stops: at its preset's round limit, on a plateau (two rounds running not kept), at the top score or with nothing left
to change; a finish fault is refinished before anything is remade, and the place preset works on its most faulted
objects first; every kept change is written into the folder's script.json, so the script builds what was kept. The
tools are stubs over a scene file (no card, no Claude, no TRELLIS.2).

Breaks that turn this red (each applied once and seen red, then reverted):
- refine.one_round: `and len(now) <= best["faults"]` dropped -> the round whose faults grew is kept
- refine.one_round: `restored(folder, saved)` after a round not kept left out -> the scene keeps the worse model
- refine.stopped_why: the plateau rule left out -> the stalling key runs all its rounds
- refine.stopped_why: `return "top score"` left out -> the object judged 10 is remade again
- refine.chosen: `"refinish" not in tried` dropped -> the finish fault is refinished every round, never remade
- refine.one_round: the `nothing to change` answer left out -> a clean prop is remade
- refine.one_round: a refused change not put back (its `restored` left out) -> its half-made scene stays
- refine.ranked: sorted by fewest faults first (`-faulted[name]` made `faulted[name]`) -> the place refines the
  least faulted object
- refine.refine: the preset and target check left out -> `place` on one object runs
- refine.one_round: `scripted` left out -> the script still lays the rocket's old model and no kept refinish
"""
import json
import os

import pytest

from score.stages import place_build
from score.stages.place_build import refine

FINISH = {"fault": "no library finish"}
SHAPE = {"fault": "misread shape"}


def scene(folder):
    return json.loads((folder / "scene.usda").read_text())


def stub_tools(folder, script, refused=()):
    """Tools whose object states live in the scene file: a change writes the object's next scripted state."""
    def faults(_, name):
        return scene(folder)[name]["faults"]

    def judge(_, name, views, close_up):
        return scene(folder)[name]["score"], "judged"

    def change(kind):
        def made(_, name, number, close_up, material):
            states = scene(folder)
            states[name] = script[name][number - 1]
            (folder / "scene.usda").write_text(json.dumps(states))
            if (name, number) in refused:
                raise place_build.Refused("TRELLIS.2 made a flat card")
            return {kind: number, "address": f"model/{name}_r{number}"}
        return made
    return refine.Tools(faults=faults, judge=judge, changes={"refinish": change("refinish"), "remake": change("remake")},
                        objects=lambda _: sorted(scene(folder)))


def state(score, faults=()):
    return {"score": score, "faults": list(faults)}


CASES = [  # (id, preset, target, laid, script, refused, stopped, changes and kept per round, the scene's scores after)
    ("key stops on a plateau, worse rounds put back", "key", "rocket", {"rocket": state(5)},
     {"rocket": [state(6), state(7), state(6), state(4)]}, (), "plateau",
     [("remake", True), ("remake", True), ("remake", False), ("remake", False)], {"rocket": 7}),
    ("key runs to its round limit while rising", "key", "rocket", {"rocket": state(1)},
     {"rocket": [state(2 + number) for number in range(8)]}, (), "round limit",
     [("remake", True)] * 6, {"rocket": 7}),
    ("a rise with more faults is not kept", "key", "seat", {"seat": state(5)},
     {"seat": [state(8, [SHAPE]), state(4), state(9)]}, (), "plateau",
     [("remake", False), ("remake", False)], {"seat": 5}),
    ("key stops at the top score", "key", "cockpit", {"cockpit": state(6)},
     {"cockpit": [state(10)]}, (), "top score", [("remake", True)], {"cockpit": 10}),
    ("a finish fault is refinished, then remade", "key", "panel", {"panel": state(4, [FINISH])},
     {"panel": [state(4, [FINISH]), state(7), state(6), state(5)]}, (), "plateau",
     [("refinish", False), ("remake", True), ("remake", False), ("remake", False)], {"panel": 7}),
    ("prop: a finish fault refinished in its one round", "prop", "crate", {"crate": state(0, [FINISH])},
     {"crate": [state(0)]}, (), "round limit", [("refinish", True)], {"crate": 0}),
    ("prop: a clean prop has nothing to change", "prop", "crate", {"crate": state(0)},
     {"crate": [state(0, [SHAPE])]}, (), "nothing to change", [(None, False)], {"crate": 0}),
    ("a refused change leaves the scene as it was", "key", "rocket", {"rocket": state(5)},
     {"rocket": [state(9), state(3), state(2)]}, (("rocket", 1),), "plateau",
     [("remake", False), ("remake", False)], {"rocket": 5}),
    ("place refines its most faulted object first", "place", None,
     {"lamp": state(5, [FINISH]), "desk": state(5, [SHAPE, FINISH]), "sign": state(5)},
     {"lamp": [state(6)], "desk": [state(6, [SHAPE]), state(6, [SHAPE]), state(5, [SHAPE])]}, (), "plateau",
     None, {"lamp": 6, "desk": 6, "sign": 5}),
    ("the place preset is refused on one object", "place", "desk", {"desk": state(5)}, {}, (), "refused",
     None, None),
]


@pytest.mark.parametrize("case", CASES, ids=[case[0] for case in CASES])
def test_a_refinement_keeps_only_a_rising_score_and_always_stops(case, tmp_path, monkeypatch):
    _, preset, target, laid, script, refused, stopped, rounds, scores = case
    monkeypatch.setattr(refine, "judged_views", lambda folder, name, record: [f"refine_{name}_0"])
    monkeypatch.delenv("SCORE_FREE_ONLY", raising=False)
    (tmp_path / "scene.usda").write_text(json.dumps(laid))
    (tmp_path / "place.json").write_text("{}")
    (tmp_path / "script.json").write_text(json.dumps({"steps": [
        {"step": "place", "name": name, "address": f"kit/{name}", "relation": "floor"} for name in laid]}))
    tools = stub_tools(tmp_path, script, refused)
    if stopped == "refused":
        with pytest.raises(place_build.Refused):
            refine.refine(tmp_path, target, preset, tools=tools)
        return
    answer = refine.refine(tmp_path, target, preset, tools=tools)
    record = json.loads((tmp_path / refine.RECORD).read_text())
    assert answer["stopped"] == stopped and record["runs"][-1]["stopped"] == stopped
    assert os.environ["SCORE_FREE_ONLY"] == "1" and os.environ["SCORE_CLOUD"] == "local"
    if rounds is not None:
        made = [(entry["change"], entry["kept"]) for entry in record["objects"][target][1:]]
        assert made == rounds, made
    if refused:
        assert record["objects"][target][1]["why"].startswith("refused")
    if preset == "place":  # the desk (two faults) before the lamp (one); the clean sign never touched
        assert list(record["objects"]) == ["desk", "lamp"], list(record["objects"])
    kept_steps = json.loads((tmp_path / "script.json").read_text())["steps"]
    for name, entries in record["objects"].items():  # the script builds what was kept: the last kept remake's model,
        address, refinishes = f"kit/{name}", 0  # then the refinishes kept since
        for entry in entries[1:]:
            if entry["kept"] and entry["change"] == "remake":
                address, refinishes = f"model/{name}_r{entry['round']}", 0
            refinishes += entry["kept"] and entry["change"] == "refinish"
        assert [step["address"] for step in kept_steps if step["name"] == name and "address" in step] == [address]
        assert kept_steps.count({"step": "refinish", "name": name}) == refinishes, kept_steps
    shown = {name: value["score"] for name, value in scene(tmp_path).items()}
    assert shown == {**{name: value["score"] for name, value in laid.items()}, **scores}, shown
