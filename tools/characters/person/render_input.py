"""What the person's renderer (`blender_render.py`) is handed (#223): one plain JSON file, written by the route
(`route.py`) and read by the renderer inside Blender (standard library only, so Blender's own Python reads it).

    {"made": <body.py's out folder>, "head": <the head step's out folder>, "hair": <the hair step's out folder>,
     "library": <score_lib>, "run_body": <the sheets' led_in.npz: the body as the garments were simulated on it>,
     "bound": <a folder of <garment>_bound.npz>, "garments": [{"name": "tee", "drawn": "jersey"}, ...] (a garment
     may name "paint": its model's own paint, drawn in place of its fabric's colour),
     "denim_fabrics": <the denim and its construction marks>, "tones": <the denim's tone set, json> (both only
     with a garment drawn in denim), "top_fabrics": <the tops' toned fabrics (<kind>_toned) and the zip's marks>,
     "shoes": <the drawn shoes' folder>,
     "swing": <the hair rods' swing.npz, or null: the strands ride the head>,
     "still_samples": 512, "film_samples": 64, "shots": ["front", ...], "out": <the renders' folder>,
     "twin": <optional: a capture key (twin.capture_of's json); the photo twin's studio in place of the park, the front
              and three quarters framed and exposed as the photo is>}

The shots, in the order their pictures are numbered (SCORE_SHARE="k/n" splits them over card pods by that number;
a shot not asked keeps its number, so shares split the same way whatever is asked):
- front: the photo's framing, and each garment's own mask but the denim's (front_<name>_mask.png);
- three_quarter, back;
- close_head: the head and shoulders;
- close50: a 50 cm square of the denim garment's right leg, and its mask (close50_mask.png);
- waist: the waist at the photo's framing at twice its pixels, and the denim garment's front mask;
- film: every run frame (FILM_STEP) from the run body's `film_start` (the walk's first frame) from three quarters,
  film/<nnn>.png (pictures FILM_FIRST on);
- check: the body posed at three frames and checked against the run's skin, nothing drawn (alone).
"""
import json
import pathlib

SHOTS = ("front", "three_quarter", "back", "close_head", "close50", "waist")  # numbered 0.. in this order
FILM_FIRST = len(SHOTS)  # the film's first picture's number
FILM_STEP = 1  # the film draws every run frame (30 a second): every second one stuttered (garm80)
DRAWN = ("denim", "jersey", "nylon", "fleece", "flannel", "cotton_twill", "wool_twill", "melton", "chunky_knit",
         "rib")  # the fabrics the renderer draws a garment in: sheet_bound.FABRIC's cloths
FOLDERS = ("made", "head", "hair", "library", "bound", "top_fabrics", "shoes")
FILES = ("run_body",)
DENIM = ("denim_fabrics", "tones")  # a folder and a file asked only when a garment is drawn in denim
KEYS = FOLDERS + FILES + ("garments", "swing", "still_samples", "film_samples", "shots", "out")


def denim_of(given):
    """Whether a garment of `given` is drawn in denim."""
    return any(item.get("drawn") == "denim" for item in given.get("garments", []))


def paths_of(given):
    """The render input's folder and file keys `given` must name: the denim's too when a garment is drawn in it."""
    return FOLDERS + FILES + (DENIM if denim_of(given) else ())


def checked(given):
    """`given` (a render input) when it is whole: every key (the denim's with a denim garment), every input there, its
    garments drawn in a known fabric (one at most in denim), its shots known; else ValueError naming what is wrong."""
    faults = [f"no {key}" for key in KEYS + paths_of(given) if key not in given]
    faults += [f"{key} {given[key]} is not there" for key in paths_of(given)
               if key in given and not pathlib.Path(given[key]).exists()]
    if given.get("swing") and not pathlib.Path(given["swing"]).exists():
        faults.append(f"swing {given['swing']} is not there")
    if given.get("twin") and not pathlib.Path(given["twin"]).exists():
        faults.append(f"twin {given['twin']} is not there")
    garments = given.get("garments", [])
    faults += [f"garment {item.get('name')} drawn as {item.get('drawn')!r}, not one of {DRAWN}" for item in garments
               if item.get("drawn") not in DRAWN]
    if sum(item.get("drawn") == "denim" for item in garments) > 1:
        faults.append("more than one garment drawn in denim")
    faults += [f"garment {item['name']} paint {item['paint']} is not there" for item in garments
               if item.get("paint") and not pathlib.Path(item["paint"]).exists()]
    if "bound" in given and pathlib.Path(given["bound"]).exists():
        faults += [f"no {item['name']}_bound.npz in {given['bound']}" for item in garments
                   if not (pathlib.Path(given["bound"]) / f"{item['name']}_bound.npz").exists()]
    shots = given.get("shots", [])
    faults += [f"shot {shot!r} is not one of {SHOTS + ('film', 'check')}" for shot in shots
               if shot not in SHOTS + ("film", "check")]
    if "check" in shots and len(shots) > 1:
        faults.append("check is asked alone")
    if faults:
        raise ValueError("render input: " + "; ".join(faults))
    return given


def written(path, given):
    """`given` checked and written to `path` (JSON); the path."""
    path = pathlib.Path(path)
    path.write_text(json.dumps(checked(given), indent=1))
    return path


def read(path):
    """The render input at `path`, checked."""
    return checked(json.loads(pathlib.Path(path).read_text()))


def drawn_marks(keys, drawn, denim):
    """The construction marks a bound garment draws: its bind's `mark/<surface>` keys the denim fabrics folder `denim`
    holds a surface for, and none unless the garment is `drawn` as denim (a plain trouser's bind carries the jeans'
    marks too, and its wearer has no denim fabrics to read them from: c's render, #223)."""
    if drawn != "denim":
        return []
    surfaces = [key.split("/", 1)[1] for key in keys if key.startswith("mark/")]
    return [surface for surface in surfaces if (pathlib.Path(denim) / surface).is_dir()]


def film_indices(film_start, run_frames):
    """The run frames the film draws (from its run's clip start): every FILM_STEP-th from `film_start` (the walk's
    first, person/frames.py's FILM_START) to the run's `run_frames`."""
    return range(film_start, run_frames, FILM_STEP)


def expected(given, film_start, run_frames):
    """Every picture the render of `given` writes (all shares), its run `run_frames` long and its film from
    `film_start`: the paths."""
    out = pathlib.Path(given["out"])
    denim = [item["name"] for item in given["garments"] if item["drawn"] == "denim"]
    named = {"front": ["front"] + [f"front_{item['name']}_mask" for item in given["garments"]
                                   if item["drawn"] != "denim"],
             "three_quarter": ["three_quarter"], "back": ["back"], "close_head": ["close_head"],
             "close50": ["close50", "close50_mask"] if denim else [],
             "waist": ["waist"] + [f"front_{name}_mask" for name in denim]}
    found = [out / f"{name}.png" for shot in given["shots"] for name in named.get(shot, ())]
    if "film" in given["shots"]:
        found += [out / "film" / f"{number:03d}.png" for number in range(len(film_indices(film_start, run_frames)))]
    return found
