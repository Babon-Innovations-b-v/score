"""A person's route runs from her record, its gates as strict as a28's, and its Blender steps take plain inputs (#223).

One row a case: what is measured (a Blender module's reads at import, the sheets' or walk's gate, the record's Newton
settings on a job, the render input's pictures) and what it must be.

Breaks (each applied once, seen red, reverted), in route.py, render_input.py and the Blender modules:
- `ARGS = sys.argv[sys.argv.index("--") + 1:]` put back at blender_body.py's top: the argv row turns red;
- `blender_body.one_skin = ...` (render_27's patch) added to blender_render.py: the argv row turns red;
- sheet_faults' `own_holes` test dropped: the tee row turns red (its own holes refused);
- walk_faults' "with " test dropped: the crossing row turns red;
- inside_faults reading only the standing frame (`values[0]`): the walk frame row turns red;
- newton_set's `bending_times` multiply dropped: the Newton row turns red;
- render_input.expected's non-denim masks dropped: the front row turns red.
"""
import ast
import pathlib

import pytest

from tools.characters.person import record, render_input, route

HERE = pathlib.Path(__file__).resolve().parent
BLENDER_MODULES = sorted((HERE.parent / "generated").glob("blender_*.py")) + [HERE / "blender_render.py"]
GENERATION_ONE = {"blender_person.py"}  # gen-1's person draw, its arguments still read at import (not a28's route)


def read_at_import(path):
    """A Blender module's top-level statements that read sys.argv or set another module's attribute (a patch)."""
    found = []
    for statement in ast.parse(path.read_text()).body:
        if isinstance(statement, (ast.FunctionDef, ast.ClassDef)):
            continue
        for node in ast.walk(statement):
            if isinstance(node, ast.Attribute) and node.attr == "argv":
                found.append(f"{path.name}:{node.lineno} reads sys.argv")
            if (isinstance(node, ast.Assign) and any(isinstance(target, ast.Attribute)
                                                     and isinstance(target.value, ast.Name) for target in node.targets)):
                found.append(f"{path.name}:{node.lineno} sets another module's attribute")
    return found


def sheet(holes=0, pieces=1, own=False):
    """One garment's sheet measures."""
    return {"self_crossings": 0, "crossings_with_under": {"tee": 0}, "holes": holes, "pieces": pieces,
            "own_holes": own}


def walked(**extra):
    """One garment's walk measures."""
    return {"self": [0, 0], "with tee": [0, 0], "stays_on": True, **extra}


def job():
    """A Newton job as layered.py writes it, the puffer's bending 2."""
    return {"substeps": 40, "garments": [{"name": "tee", "material": {"bending": 1.0}},
                                         {"name": "puffer", "material": {"bending": 2.0}}]}


A = record.read("a_stairwell_woman")
A_FRONT = {"out": "/r", "shots": ["front"],
           "garments": [{"name": item["name"], "drawn": item["drawn"]} for item in A["garments"]]}
MEASURES = {
    "argv": lambda path: [] if path.name in GENERATION_ONE else read_at_import(path),
    "sheets": route.sheet_faults,
    "walk": lambda walk: route.walk_faults({"blown_at": -1, "garments": walk}),
    "inside": lambda garments: route.inside_faults({"garments": garments}),
    "newton": lambda given: (lambda job: [(item["name"], item["material"]) for item in job["garments"]]
                             + [job["substeps"]])(route.newton_set(given, A)),
    "pictures": lambda given: [path.name for path in render_input.expected(given, 96)],
}
ROWS = [*((f"argv {path.name}", "argv", path, []) for path in BLENDER_MODULES),
        ("tee's own holes pass", "sheets", {"garments": {"tee": sheet(holes=3, own=True)}}, []),
        ("puffer holes fail", "sheets", {"garments": {"puffer": sheet(holes=2)}}, ["puffer holes 2"]),
        ("two pieces fail", "sheets", {"garments": {"jeans": sheet(pieces=2)}}, ["jeans pieces 2"]),
        ("refused fails", "sheets", {"refused": ["tee"], "garments": {}}, ["sheets refused ['tee']"]),
        ("crossing in the walk fails", "walk", {"puffer": walked(**{"with tee": [0, 4]})},
         ["puffer with tee: 1 frames, most 4"]),
        ("slipping off fails", "walk", {"jeans": walked(stays_on=False)}, ["jeans does not stay on"]),
        ("clean walk passes", "walk", {"jeans": walked()}, []),
        ("a garment inside the skin in one walk frame fails", "inside",
         {"tee": {"skin": [0, 0, 3]}, "jeans": {"skin": [0, 0, 0], "under tee": [0, 0, 0]}},
         ["tee inside the skin: 1 frames, standing 0, most 3"]),
        ("a tucked tee over the waistband fails", "inside", {"jeans": {"skin": [0], "under tee": [505]}},
         ["jeans inside the tee: 1 frames, standing 505, most 505"]),
        ("nothing inside passes", "inside", {"puffer": {"skin": [0, 0], "under tee": [0, 0]}}, []),
        ("a's Newton settings", "newton", job(),
         [("tee", {"bending": 1.0}), ("puffer", {"bending": 20.0, "bending_damping": 0.2}), 80]),
        ("a's front and its masks", "pictures", A_FRONT,
         ["front.png", "front_tee_mask.png", "front_puffer_mask.png"])]


@pytest.mark.parametrize("measure,given,expected", [row[1:] for row in ROWS], ids=[row[0] for row in ROWS])
def test_a_person_runs_from_her_record_through_plain_inputs(measure, given, expected):
    assert MEASURES[measure](given) == expected
