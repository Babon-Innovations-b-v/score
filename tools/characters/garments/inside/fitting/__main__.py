"""python -m tools.characters.garments.inside.fitting <inputs.npz> <out.npz> <name> ... [--device cpu|cuda:0]

The fit at rest (`fitted`) on saved arrays, in Newton's Python. <inputs.npz> holds `body_points`, `body_faces` and per
garment <name>_points, <name>_faces (the sheet, wound outward), <name>_over, <name>_data and <name>_start (optional: lying over
the garment worn over it; its wall trusted; where its solve starts, the rest staying <name>_points), <name>_thickness_m and its
model in the sheets' frame <name>_wall_points, <name>_wall_faces (the whole model: `outer_wall` keeps its outer wall).
The names innermost first; every inner garment is kept under every one over it. <out.npz> gets <name>_points (the
fitted sheet), <name>_wall_faces (its outer wall) and `record` (JSON); the record's one summary line is printed."""
import argparse
import json

import numpy as np

from tools.characters.garments.inside.fitting import fitted, outer_wall


def sheets_of(inputs, names, device):
    """Each named garment's sheet with its outer wall (`fitted`'s sheets)."""
    sheets = []
    for name in names:
        wall = outer_wall(inputs[f"{name}_wall_points"], inputs[f"{name}_wall_faces"], inputs["body_points"],
                          inputs["body_faces"], device)
        sheets.append({"points": inputs[f"{name}_points"], "faces": inputs[f"{name}_faces"],
                       "thickness_m": float(inputs[f"{name}_thickness_m"]), "wall_points": inputs[f"{name}_wall_points"],
                       "wall_faces": wall, "over": inputs[f"{name}_over"] if f"{name}_over" in inputs
                       else np.zeros(len(inputs[f"{name}_points"]), bool),
                       "data": inputs[f"{name}_data"] if f"{name}_data" in inputs
                       else np.ones(len(inputs[f"{name}_points"]), bool),
                       "start": inputs.get(f"{name}_start", inputs[f"{name}_points"])})
    return sheets


def main():
    """Fit the named garments and write them."""
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs")
    parser.add_argument("out")
    parser.add_argument("names", nargs="+")
    parser.add_argument("--device", default="cpu")
    given = parser.parse_args()
    inputs = dict(np.load(given.inputs))
    sheets = sheets_of(inputs, given.names, given.device)
    pairs = [(inner, outer) for outer in range(len(sheets)) for inner in range(outer)]
    points, record = fitted(sheets, {"points": inputs["body_points"], "faces": inputs["body_faces"]}, pairs,
                            given.device)
    record["outer wall faces"] = {name: len(sheet["wall_faces"]) for name, sheet in zip(given.names, sheets)}
    walls = {f"{name}_wall_faces": sheet["wall_faces"] for name, sheet in zip(given.names, sheets)}
    np.savez(given.out, record=json.dumps(record), **walls,
             **{f"{name}_points": fit for name, fit in zip(given.names, points)})
    print(f"fitted {given.out}: crossings {record['start']['crossings']} -> {record['end']['crossings']}, rounds "
          f"{sum(stage['rounds kept'] for stage in record['stages'])}, least room short by "
          f"{record['end']['short m'] * 1000:.2f} mm, {record['seconds']} s")


if __name__ == "__main__":
    main()
