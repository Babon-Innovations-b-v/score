"""A generated person's record (#223): her measures, the sources her route reads and her garments' own values, one
JSON file a person under data/people/records/<name>.json. The route (`route.py`), body.py (through
`generated.person.PEOPLE`) and the garment steps read a person's values here, never from constants in code.

A record holds:
- `name`, `height_m`, `head_m`, `sex` and the swap and clip fields `generated.person` documents (`cut_depth`,
  `collar_depth`, `hood_open_front`, `dressed`, `dressed_in`, `tether`);
- `sources`: each input the route reads by its key, a path under the sources folder the route is given (`sources_why`:
  where one not plain from its name came from);
- `walk` (optional: `arms_clear_m`, the arms' least gap to the trunk and legs, only to override what her garments lay
  between arm and trunk skin, person/frames.arms_clearance, and `legs_clear_m` when the thighs must be kept that far
  apart, person/frames.py), `garments` (under to over: each its `name`, `model` source path, `placed_by`
  source key (placing the model on the library body, for the carry; only the fit's starting place), `photo_fit` when
  the carry fits it to her photo (surface_carry.fitted: the labels of her whole model's `labels` source that are its
  `trunk`, its `sleeves`, its `legs` (a lower garment's, fitted where the photo shows them) and its `neck` band (a
  collar, hood or scarf), and `under` naming the garment over it when the photo hides it there: then its `trunk` only
  when the photo shows its hem past that one, read for that hem alone, or its `hem_m` read off the photo itself where
  her labelled model draws that hem otherwise), the cloth it is simulated as
  `sim` and drawn as `drawn`, `sleeves_laid` when
  its model's sleeves hang otherwise than the pictured pose's arms (the carry lays them on first), `cuffs_gathered`
  when its seated sleeves gather round the wrists (a puffer's; a tailored jacket's cuff stands open), `neck_held` when
  its collar is held round the neck in the walk as a scarf's wrap is (layered.neck_held), `hem_held` when its rib hem
  grips the hips in the walk (layered.hem_held), `open` when its front
  hangs open in the photo (cut down its front as wide as its photo `mask`'s gap: true for a's zipped puffer, or its
  own `drape` allowance and `zip` false for a front with no zip, route.opening_of), `paint_mask` (a source path: the photo's mask of it) when its own paint is drawn, toned onto
  the photo's pixels of it (route.paint_steps; `paint` instead names one already toned in the tops), `bind_memory` when its
  bind's pods were measured past the route's own ask, `bind_pods` when its frames draw slower than the route's
  share allows, and its own read values), `newton` and `render`: the route's steps' values.
A person whose route is not a28's yet holds only the first group.
"""
import json
import pathlib

RECORDS = pathlib.Path(__file__).resolve().parents[3] / "data/people/records"


def read(name, records=RECORDS):
    """The person `name`'s record (a dict)."""
    path = pathlib.Path(records) / f"{name}.json"
    if not path.exists():
        raise SystemExit(f"no person record {path} (the records: {', '.join(sorted(table(records)))})")
    return json.loads(path.read_text())


def table(records=RECORDS):
    """Every person's record by name."""
    return {path.stem: json.loads(path.read_text()) for path in sorted(pathlib.Path(records).glob("*.json"))}


def garment(record, name):
    """The record's garment `name`."""
    found = [item for item in record.get("garments", ()) if item["name"] == name]
    if not found:
        raise KeyError(f"{record['name']} wears no {name} (her garments: "
                       f"{', '.join(item['name'] for item in record.get('garments', ()))})")
    return found[0]


def source(record, key, sources):
    """The path of the record's source `key` under the `sources` folder."""
    if key not in record.get("sources", {}):
        raise KeyError(f"{record['name']}'s record names no source {key!r}")
    return pathlib.Path(sources) / record["sources"][key]
