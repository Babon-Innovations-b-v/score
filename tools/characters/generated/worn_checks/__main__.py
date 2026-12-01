"""The sim gates over a Newton run of worn garments: `python -m tools.characters.generated.worn_checks run <run.npz>
<out.json>` (each garment's self crossings at rest, settled and FRAMES walk frames, its worst stretch, every pair's
layer crossings; the garments in the run's order, innermost first). Prints one line: each gate's worst figure and
red or green; the detail goes to out.json."""
import json
import sys

import numpy as np

from tools.characters.generated import worn_checks as checks

FRAMES = 4


def garments_of(run):
    """The run's garment names in its own order (each `<name>/faces` entry)."""
    return [key[:-len("/faces")] for key in run.files if key.endswith("/faces")]


def run_figures(run):
    """{garment: {self_crossing_edges: {rest, settled, frame<i>}, stretched_share}, "<inner>x<outer>":
    {layer_crossing_edges: {...}}} over the run's rest, settled and FRAMES frames spread over the walk."""
    names = garments_of(run)
    picked = np.linspace(0, len(run[names[0]]) - 1, FRAMES).astype(int)

    def poses(name):
        return {"rest": run[f"{name}/rest"], "settled": run[f"{name}/settled"],
                **{f"frame{index}": run[name][index] for index in picked}}
    figures = {}
    for name in names:
        faces = run[f"{name}/faces"]
        figures[name] = {
            "self_crossing_edges": {key: checks.crossing_edges(points, faces) for key, points in poses(name).items()},
            "stretched_share": max(checks.stretched_share(run[f"{name}/rest"], run[name][index], faces)
                                   for index in picked)}
    for low, inner in enumerate(names):
        for outer in names[low + 1:]:
            outer_poses = poses(outer)
            figures[f"{inner}x{outer}"] = {"layer_crossing_edges": {
                key: checks.crossing_edges(points, run[f"{inner}/faces"], outer_poses[key], run[f"{outer}/faces"])
                for key, points in poses(inner).items()}}
    return figures


def worst(figures):
    """Each gate's worst figure over the garments and poses: {gate: value}."""
    found = {}
    for entry in figures.values():
        for gate, value in entry.items():
            value = max(value.values()) if isinstance(value, dict) else value
            found[gate] = max(found.get(gate, value), value)
    return found


def main(arguments):
    if len(arguments) != 3 or arguments[0] != "run":
        raise SystemExit(__doc__)
    figures = run_figures(np.load(arguments[1]))
    with open(arguments[2], "w") as out:
        json.dump(figures, out, indent=1)
    print("; ".join(f"{gate} {value:.4g} {checks.judged(gate, value)}" for gate, value in worst(figures).items())
          + f" ({arguments[2]})")


if __name__ == "__main__":
    main(sys.argv[1:])
