"""Level 1's case set (recipe.py, cloud.py, on_machine.py, run_folder.py): the recipe asks 41 bodies x 15 clips, every
case's body (MOTOR's `_evaluation.body_of` rule) on exactly one side of a 19 tuning / 22 check split, the hypercube
bodies every other one by stature from the second; the make folder
handed to characters.py names a program characters.py runs as on_machine.py, steps on_machine.py has, every rig clip
the cases play and the standing clip, the flat walk's constraints and the sim body's rig code; and a run folder laid
from a stored set gives each of its 615 jobs the run's model, the body asked and its own targets there, the stored
bytes, beside the set's split and rig, and a tuned run's weights and end shifts as the seeds' own. Nothing is rented: characters.py is never run, nor the bucket read.

Breaks, each applied once, seen red, reverted (2026-12-03):
- recipe.split's `ranked[1::2]` made `ranked[::2]` -> tuning takes the shortest hypercube body and every other one
  after it, not every other one from the second (the counts stay 19 / 22).
- recipe.CASE_CLIPS without "rigwalk" -> 574 cases, not 615.
- run_folder.run_job's `"targets": str(targets)` dropped -> each job's targets stay "targets.npz", read from wherever
  level 1's worker runs.
- characters.PROGRAMS without "level1_cases.py" -> characters.py refuses the make folder.
- (2026-12-06) run_folder.tuned_into's `run / f"seed_{name}.json"` made `run / f"result_{name}.json"` -> the seeds
  step finds no seed_weights.json and solves at level 1's starting weights and end shifts.
"""
import ast
import json
import pathlib
import sys

import numpy as np
import pytest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cloud  # noqa: E402
import on_machine  # noqa: E402
import recipe  # noqa: E402
import run_folder  # noqa: E402
from score.store import Store  # noqa: E402

TWO_WORD_MOTIONS = ("arms_raise", "sit_stand")  # MOTOR's motor/level1/_evaluation TWO_WORD_MOTIONS
# Worked by hand: the hypercube bodies ranked by their target statures (1.507 g12 ... 1.915 g08), every other one from
# the second, the first nine.
HYPERCUBE_TUNING = ["g13", "g14", "g19", "g20", "g03", "g18", "g09", "g17", "g10"]


def body_of(case):
    """MOTOR's `_evaluation.body_of`: a case's body is its name less its motion."""
    for motion in TWO_WORD_MOTIONS:
        if case.endswith("_" + motion):
            return case[:-len(motion) - 1]
    return case.rsplit("_", 1)[0]


def programs():
    """characters.py's PROGRAMS, read from its source (importing it opens the cloud backend)."""
    tree = ast.parse((cloud.REPO / "tools/cloud/characters.py").read_text())
    found = next(node for node in tree.body if isinstance(node, ast.Assign)
                 and any(getattr(target, "id", None) == "PROGRAMS" for target in node.targets))
    return ast.literal_eval(found.value)


def on_machine_motor_script():
    """The level 1 batch's seeds script for a MOTOR run (../on_machine.py), the file that reads the seed files."""
    return (HERE.parent / "on_machine.py").read_text()


def stored_set(folder, store):
    """A case set as on_machine.py lays it, every recipe case with a tiny job and targets of its own; its output."""
    cases = {}
    for number, (body, clip) in enumerate((body, clip) for body in recipe.bodies() for clip in recipe.CASE_CLIPS):
        place = folder / "cases" / body / clip
        place.mkdir(parents=True)
        np.savez(place / "targets.npz", world=np.full(3, float(number)))
        (place / "job.json").write_text(json.dumps({"rate": 30.0, "people": [{"name": f"{body}_{clip}",
                                                                              "targets": "targets.npz"}]}))
        cases[f"{body}_{clip}"] = f"cases/{body}/{clip}/job.json"
    (folder / "cases.json").write_text(json.dumps(cases))
    statures = {name: target[0] for name, target in recipe.HYPERCUBE.items()}
    (folder / "split.json").write_text(json.dumps(recipe.split(statures)))
    np.savez(folder / "rig.npz", names=np.array(["Root", "Hips"]))
    return store.put_tree(folder)


@pytest.mark.parametrize("case_set, clips", [("level1", 15), ("range", 20)])
def test_every_case_lands_once_in_its_run_with_its_model_body_and_targets(tmp_path, case_set, clips):
    recipe.use(case_set)
    try:
        _lands_once(tmp_path, case_set, clips)
    finally:
        recipe.use("level1")


def _lands_once(tmp_path, case_set, clips):
    split = recipe.split({name: target[0] for name, target in recipe.HYPERCUBE.items()})
    cases = [f"{body}_{clip}" for body in recipe.bodies() for clip in recipe.CASE_CLIPS]
    sides = [sum(body_of(case) in split[side] for side in ("tuning", "check")) for case in cases]
    assert (len(recipe.bodies()), len(recipe.CASE_CLIPS), len(set(cases))) == (41, clips, 41 * clips)
    assert (len(split["tuning"]), len(split["check"]), set(sides)) == (19, 22, {1})
    assert split["tuning"][len(recipe.FIRST_SPLIT["tuning"]):] == HYPERCUBE_TUNING

    make = cloud.make_folder(tmp_path / "make", case_set)
    spec = json.loads((make / "in" / "spec.json").read_text())
    assert spec["set"] == case_set
    program = (cloud.REPO / "tools/characters" / programs()[spec["program"]]).resolve()
    assert program == HERE / "on_machine.py"
    assert set(spec["steps"]) <= set(on_machine.STEPS)
    assert {"standing", *recipe.CASE_CLIPS.values()} <= set(spec["clips"])
    assert (make / spec["scene clips"][recipe.FLAT_CLIP]["constraints"]).is_file()
    assert (make / "in" / "code" / "_body.py").read_bytes() == cloud.BODY_CODE.read_bytes()

    store = Store.in_folder(tmp_path / "store")
    (tmp_path / "set").mkdir()
    output = stored_set(tmp_path / "set", store)
    run, model = tmp_path / "run", tmp_path / "run" / "src" / "vendor" / "myofullbody"
    found = run_folder.laid(run, store, output, "commercial", model)
    assert sorted(found) == sorted(cases)
    for case, job_path in found.items():
        job = json.loads(pathlib.Path(job_path).read_text())
        targets = pathlib.Path(job["people"][0]["targets"])
        assert (job["model"], job["body"], job["people"][0]["name"]) == (str(model), "commercial", case)
        assert targets.is_absolute() and targets.parent == pathlib.Path(job_path).parent
        assert float(np.load(targets)["world"][0]) == cases.index(case)
    assert json.loads((run / "split.json").read_text()) == split and (run / "rig.npz").is_file()
    tuned = tmp_path / "tuned"
    tuned.mkdir()
    (tuned / "result_weights.json").write_text(json.dumps({"marker goal": 2.1, "end weight": 2.1}))
    (tuned / "result_shifts.json").write_text(json.dumps({"C7_T1": [0.0, -0.002, 0.006]}))
    run_folder.tuned_into(run, tuned)
    for name in ("weights", "shifts"):
        assert (run / f"seed_{name}.json").read_bytes() == (tuned / f"result_{name}.json").read_bytes()
    assert all(f'run / "seed_{name}.json"' in on_machine_motor_script() for name in ("weights", "shifts"))
