"""A person's route runs from her record, its gates as strict as a28's, its pods are sent all they read, and its Blender
steps take plain inputs (#223).

One row a case: what is measured (a Blender module's reads at import, the sheets' or walk's gate, the record's Newton
settings on a job, the render input's pictures, the steps' order, what a pod step is sent) and what it must be. A pod
step is sent every repo path its module reaches at import (its imports, followed module by module, and the repo paths
its module-level constants name: the records, the cloth table, still_rig's grade), as `code` or its script's folder or
an input, and every path its arguments (or its render input) name as an input or output, the head's hair step's folder
beside it too (body.groom_of, blender_body.hair_folder).

Breaks (each applied once, seen red, reverted), in route.py, render_input.py and the Blender modules:
- `ARGS = sys.argv[sys.argv.index("--") + 1:]` put back at blender_body.py's top: the argv row turns red;
- `blender_body.one_skin = ...` (render_27's patch) added to blender_render.py: the argv row turns red;
- sheet_faults' `own_holes` test dropped: the tee row turns red (its own holes refused);
- sheet_faults' `rest_near_own_points` test dropped: the rest near itself row turns red;
- walk_faults' "with " test dropped: the crossing row turns red;
- walk_faults' `lead_stays_on` test dropped (a top slid 9 cm in the turn passed, #223): the settled sinking row turns
  red; read as `not garment.get("lead_stays_on")` (a walk read before it failed): the clean walk row turns red;
- walk_faults' blown fault without the run's `blown_stage`: the slid run row turns red;
- walk_faults' `stretch_most` test dropped (c's roll-neck cuff ran to 64.8 times its rest in a run made before
  worn.py's stretch stop and passed, #223 12-17): the stretched walk row turns red; read as at least BLOWN_STRETCH
  (`>=`): the five times row turns red;
- walk_faults' `hem_over_m` test dropped (b's hoodie hung 3 to 5.5 cm under his jacket, #223 layer): the hem within
  a layer's room row turns red; read as at most LAYER_ROOM_M (`<=`): the hem a layer's room over row turns red;
- walk_faults reading a tucked frame (None, layered.tucked; a's tee in her jeans, #223 12-21) as a hem: the tucked hem
  row turns red;
- the walk step back on `timed` (c's four-garment walk gate stopped at 63 minutes): the four garments' walk
  minutes row turns red;
- inside_faults reading only the standing frame (`values[0]`): the walk frame row turns red;
- the route dressing a person at once again (the sheets straight into sheets/, no under run, no dressed step), or the
  under run's job keeping the walk's slide stop (it would stop in the lead-in it is run for) or failing on the
  outermost garment it leaves out: the dressed or the under job row turns red;
- newton_set's `bending_times` multiply dropped, a garment damped only where its record holds a `newton` block or
  by a typed share rather than its fabric's measured swing (data/physics/cloth.json's damping_ratio and
  damping_period_s, `garments.damping_time`; seen red 2026-12-19: the tee undamped), a garment's membrane damped by
  that swing again (Newton's tri_kd: over VBD's step it is 43 times mu and a's jeans crept 3.5% in a second
  of gravity, her hems to the floor; break applied once, seen red, reverted, 2026-12-20), or a garment whose record
  says `membrane_damped` left undamped (c's roll-neck ran away in her armpit; break applied once, seen red, reverted,
  2026-12-20), its friction typed rather than
  read off data/physics/cloth.json's `friction` (the record's 0.4 or 0.6 again), or the record's `skin_fibre` ignored (wool's 0.75 read as cloth on
  cloth): the Newton or the friction row turns red;
- the sheets step's rows given a garment's drawn fabric only where its record names a `sheet_rest` (c's garments' rests
  laid on their models, her drawn coat 4 mm outside it, #223 12-19): the sheet rests row turns red;
- render_input.expected's non-denim masks dropped: the front row turns red;
- route.CODE without "tools/props" (garm74's miss) or "data/people" (garm75's): every python pod row turns red;
- the body step's head/../hair input dropped: the body pod row turns red;
- a carry step's placement (`placed_by`) left out of its inputs: its pod row turns red;
- carry_steps run after cut_steps: the order row turns red;
- a hidden garment's carry held inside the one over it as carried (`--over` its carried model, not the seated one
  every later step reads: b's jacket's seat lifted it 14 mm after his hoodie was held a layer inside it, and his
  hoodie's hem hung 9 mm under his jacket's, #223 12-18): the tee's over row turns red; the seen garments' seats
  left in cut_steps (after the hidden carry reading them): the order row turns red;
- cut_steps reading the garment's source model again (`sources / garment["model"]`): the carried row turns red;
- render_step's twin key left out of its inputs: the render pod row turns red;
- bind_steps without its  word, or the worn_shoes step back after the binds (12-18: c's trousers drawn into her
  boots' shafts, nothing kept them out): the bind shoes row turns red;
- inside_faults reading only the inside counts, not the bind's stretch (`stretched`; 12-18: c's coat torn over its clean
  sheet passed the gate): the stretched coat row turns red;
- render_given's shoes back to the drawn source's own (garm80: a28's shoes at a28's feet): the shoes row turns red;
- bind_steps asking BIND_MEMORY whatever the garment's `bind_memory` (b's hoodie's pods at 31 GB on 8 GB asked, a node
  taken down with c's hair on it): the bind memory row turns red;
- bind_steps drawing on bind_pods(person) whatever the garment's `bind_pods` (b's hoodie: 140 s a frame, the hood's
  53 000 points pulled up to 10 cm within its build, 2.9 hours a 75-frame pod against its 60 minutes): the bind pods
  given row turns red;
- bind_pods returning 1 (garm84: the 299-frame walk drawn on one core, 1 to 3.7 hours a garment): the bind row
  turns red;
- every bind `beside` the others again (garm85: the puffer drew beside the jeans, kept off their sheet, not out of
  them as drawn): the tee and puffer drawn-under rows turn red;
- `chosen` without `reads_made` (garm85: her binds made again and the inside gate, up to date by its times, left
  out, the render next): the run-again row turns red;
- `chosen` ignoring its `end` (12-14: a run held before its render ran it): the stop-at row turns red;
- run_steps joining a whole beside group before the next step (a12: the 118.7-minute hair pod held back the outer
  binds and the inside gate, which never read its rods): the side step row turns red;
- peel.travel following the higher foot (`argmax`): the treadmill row turns red;
- render_input.film_indices from 0 (c's film opened on a second standing and a second turning to walk, #223 12-19):
  the film row turns red; frames.on_the_belt taking a straight line off the hips as they stand (her hips drifted 75
  cm on the spot): the belt row turns red; frames.closed dropping the last frame without closing: the closed row
  turns red; frames.STEADY_SHARE at 0.1 (the slowing last stride kept): the strides row turns red; fitting_mark
  keeping a last stride whose cut runs past the clip's end (the 5 s walk's cut had no frame to close on): the
  strides fitted row turns red; pelvis_calmed
  leaving the legs as the clip has them, or leg_reached laying the knee on the line from hip to ankle: the pelvis row
  turns red; arms_cleared turning out at every frame what the widest needs, or never in (c's arms 33 degrees out as her
  film began, 12-19): the arms row turns red;
- frames.leg_gap reading every point at its distance (never inside the other leg: b's thighs passed 1.5 cm into each
  other in his walk and his trousers, pinched between them, blew at frame 262, #223 12-18), legs_turned_out turning
  the thighs in, or leaving the shins turned with them (the feet out 1.6 cm a degree, not 0.8): the thighs' row turns
  red; legs_cleared turning every frame the most any needs, or legs_eased holding no frame round a need (a frame
  turned less than it needs, short of the room; 12-18): the thighs' row turns red; the frames step without the record's `legs_clear_m`: the legs' room row turns red;
- frames.arms_clearance laying each garment once (its sleeve's or its body's, not both): the arms' room rows turn red;
  over_trunk leaving out a garment hidden under a top (a's tee, b's hoodie): a's and b's rows turn red; the route
  reading the garments' room over a record's own `arms_clear_m`: the override row turns red;
- peel.filmed from run frame 0 (the peel 59 frames out of step with the dressed film, #223 12-19): the peel row
  turns red;
- tops_expected asking the zip's marks of every person (b and c wear no nylon, so their tops step never ends): the
  man's tops row turns red;
- render_input.paths_of asking the denim's fabrics and tones of every render (b and c wear none): the no-denim row
  turns red;
- a garment's `scarf` rule left off the sheets step's command, or asked of every garment (c's scarf sliding 7 cm down
  her neck unheld; every top held at its neck): a wrapped row turns red;
- a garment's `neck_held` left off the sheets step's command (b's jacket creeping 3.4 cm down his shoulders over the
  walk): the neck held row turns red;
- a garment's record `sleeves_laid` left off its carry's command, or asked of every garment (c's rollneck carried
  with its sleeves hanging beside her trunk, its coat's sheet crossing itself): a sleeves laid row turns red;
- a garment's record `cuffs_gathered` left off its seat's command, or asked of every seated garment (a's puffer cuffs
  hanging off her wrists and flaring in the walk; the man's tailored jacket's cuffs drawn in): a cuffs row turns red;
- open_words ignoring a garment's own `open` (c's coat cut with a's puffer's drape and zip tape room), or bind_steps
  leaving `bare` off a front with no zip (a zip tape and pull drawn down her coat's faced edges): an open words or
  bare bind row turns red;
- `garment_models` ignoring a garment's `wound` (c's sheets made on the cut scarf piece, two strips with no wrap): the
  wound row turns red;
- a garment's record `rules` left off its bind's command (the man's hood and skirt bound as a's tops): the rules row
  turns red;
- a garment's record `paint` left out of the render input (the man's plaid jacket drawn as a plain flannel tile): the
  paint row turns red;
- a garment's record `paint_mask` without its paint step, its toned paint left out of the render input or not sent to
  the render's pod (c's cable scarf drawn as two flat cream bands of the knit tile, 12-17): the c's scarf paint row
  turns red; worn.used_texels read square again (`paint.shape[0]`: the wound scarf's 2048 by 128 paint): the toned
  paint row turns red;
- fibre.stale_fits comparing nothing (a's hair fitted on the Standard swatch table drawn redder and darker in PBR
  Neutral, 2026-12-11): the stale fit row turns red;
- render_input.drawn_marks drawing a bind's marks whatever the garment is drawn as (c's plain trousers carry the jeans'
  marks; her render read a denim folder she has none of and every pod failed, 2026-12-12): the plain trousers' marks
  row turns red;
- route.tops_made copying the tops without writing a toned tile's missing far tile (c's tops: all 8 render pods failed
  reading wool_twill_toned/colour_far.png, 2026-12-12): the far tile row turns red;
- fit_faults gating an unseen measure too (b's hoodie's hem under his jacket held to a guess): the missed target row
  turns red; FIT_TOLERANCES_M without a sleeve's girth (12-14: every sleeved person's fit gate failed): it too;
- fit_faults' layer test reading an outer garment as over the one under it whenever it is no smaller (a hoodie 1 cm
  under the jacket over it, where the bind keeps 4 to 6 mm a layer): the layers row turns red;
- fit_faults gating the faces the fit turned over only past the carry's by more than one (b's hoodie's walls squashed
  through each other, 2994 faces, 2026-12-13): the layers row's trousers fault is missed and the row turns red;
  gating at the carry's count with the carry's own turned faces counted again (`>=`): the hoodie's 102 against its
  carry's 102 is refused and the row (and each with none turned) turns red;
- a carry step without its `--fit` (the garment left at the library body's size, b's jacket 10 cm short): the fit
  arguments row turns red (each seen red 2026-12-13, #223 fit).
"""
import ast
import pathlib
import sys

import numpy as np
import pytest

from tools.characters.person import frames, peel, record, render_input, route

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
ROOTS = ("data", "score", "tools")
NOT_READ = {  # repo paths a module-level constant names that no pod step reads
    "tools/cloud/backends/card_queue.py": "garments' drape on this PC's card queue (CARD_QUEUE), not a pod's",
    "score/stages/physics/inside/newton_env.sh": "garments' local Newton environment (NEWTON_SCRIPT), not a pod's"}
BLENDER_MODULES = sorted((HERE.parent / "generated").glob("blender_*.py")) + [HERE / "blender_render.py",
                                                                              HERE / "blender_peel.py"]
FEET_NAMES = [joint for foot in peel.FEET for joint in foot]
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


def module_file(name, importer):
    """The repo file a module name imports from `importer`: tools and score by their package, a plain name from the
    importer's folder or a folder beside it (the Blender modules' and still_rig's sys.path folders); None outside."""
    parts = name.split(".")
    bases = ([REPO] if parts[0] in ("tools", "score") else
             [importer.parent, *sorted(path for path in importer.parent.parent.iterdir() if path.is_dir())])
    for base in bases:
        for found in (base.joinpath(*parts).with_suffix(".py"), base.joinpath(*parts) / "__init__.py"):
            if found.is_file() and parts[0] not in sys.stdlib_module_names:
                return found
    return None


def path_named(node):
    """The repo path a constant names (`"data/people/records"`, or `... / "data" / "people" / "x.json"`), else None."""
    words = []
    while isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant):
        words.insert(0, str(node.right.value))
        node = node.left
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        words = [node.value]
    named = "/".join(words)
    return named if named.split("/")[0] in ROOTS and "/" in named and " " not in named else None


def reached(entry):
    """Every repo path `entry` reaches at import: the files its module-level imports load, module by module, and the
    repo paths their module-level assignments name."""
    seen, todo, found = set(), [entry], set()
    while todo:
        path = todo.pop()
        if path in seen:
            continue
        seen.add(path)
        found.add(str(path.relative_to(REPO)))
        nodes = [ast.parse(path.read_text())]
        while nodes:
            node = nodes.pop()
            names = ([alias.name for alias in node.names] if isinstance(node, ast.Import) else
                     [node.module, *(f"{node.module}.{alias.name}" for alias in node.names)]
                     if isinstance(node, ast.ImportFrom) and node.module and not node.level else [])
            todo += filter(None, (module_file(name, path) for name in names))
            if isinstance(node, ast.Assign):
                found |= set(filter(None, map(path_named, ast.walk(node))))
            nodes += [child for child in ast.iter_child_nodes(node)
                      if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda))]
    return found


def under(path, folders):
    """Whether `path` is one of `folders` or inside one."""
    path = pathlib.Path(path)
    return any(path == folder or folder in path.parents for folder in map(pathlib.Path, folders))


def named_paths(values):
    """The absolute paths among a command's arguments (a `name=path=path` argument's paths too)."""
    return [pathlib.Path(word) for value in values for word in str(value).split("=") if word.startswith("/")]


def unsent(step):
    """What step's pod reads but is not sent: repo paths its module reaches missing from its code, script folder and
    inputs; paths its arguments (the render: its input's) name missing from its inputs and outputs; a head's hair."""
    spec, inputs = step.spec, [pathlib.Path(path) for path in step.spec["inputs"]]
    entry = REPO / f"{spec['module'].replace('.', '/')}.py" if spec["engine"] == "python" else pathlib.Path(spec["script"])
    sent = [REPO / path for path in spec.get("code", ())] + ([entry.parent] if "script" in spec else []) + inputs
    missing = sorted(path for path in reached(entry) if path not in NOT_READ and not under(REPO / path, sent))
    read = named_paths(spec["args"] + (list(A_GIVEN.values()) if step.name == "render" else []))
    missing += [str(path) for path in read if not under(path, inputs + [pathlib.Path(out) for out in spec["outputs"]])]
    return missing + [f"{head}/../hair" for head in inputs if head.name == "head" and head.parent / "hair" not in inputs]


def fit(targets, after, unseen=(), folded=0, carry_folded=0):
    """A garment's carry `fit` for the fit's gate: its targets, the unseen ones, its measures after and the faces the
    fit and the carry turned over."""
    return {"targets": targets, "unseen": list(unseen), "after": after, "folded": folded, "carry_folded": carry_folded}


def sheet(holes=0, pieces=1, own=False, near=0):
    """One garment's sheet measures (`near` its rest's own pairs left nearer than the run's self contact)."""
    return {"self_crossings": 0, "crossings_with_under": {"tee": 0}, "holes": holes, "pieces": pieces,
            "own_holes": own, "rest_near_own_points": {"before": 52, "left": near}}


def walked(**extra):
    """One garment's walk measures."""
    return {"self": [0, 0], "with tee": [0, 0], "stays_on": True, **extra}


LEG_RIG = ["Hips", "LeftLeg", "LeftShin", "LeftFoot", "RightLeg", "RightShin", "RightFoot"]
LEG_PARENTS = np.array([-1, 0, 1, 2, 0, 4, 5])


def leg_tube(centre_x, low, high, radius, joint, count=64, rows=21):
    """A tube of skin round a vertical line at `centre_x` from `low` to `high` (its faces wound out), every point on
    `joint`: (points, faces, joints)."""
    turns = np.linspace(0.0, 2 * np.pi, count, endpoint=False)
    heights = np.linspace(low, high, rows)
    points = np.array([[centre_x + radius * np.cos(turn), height, radius * np.sin(turn)]
                       for height in heights for turn in turns])
    faces = []
    for row in range(rows - 1):
        for column in range(count):
            here, right = row * count + column, row * count + (column + 1) % count
            faces += [[here, here + count, right], [right, here + count, right + count]]
    return points, np.array(faces), np.full(len(points), joint)


def legs_cleared(degrees_in):
    """frames.legs_cleared of a toy pair of legs (thighs 9 cm round lines 20 cm apart, a 2 cm gap; shins 5 cm), its
    clip of 11 frames standing straight but the middle one, each leg turned `degrees_in` in at its hip there, cleared
    to 1 cm: [the legs' gap in the clip as it is (cm), the degrees turned out at each frame (the middle one's need
    eased over the frames round it; the most any frame needs at every frame, b's feet stood 23 cm apart at the median
    against 14.1 as his clip has them, #223 12-18), the gap left (cm), whether each shin and foot keep the clip's
    turn, how far each ankle moves out at the middle frame (cm)] or the refusal."""
    from tools.characters.person import frames
    bind = np.tile(np.eye(4), (len(LEG_RIG), 1, 1))
    for joint, place in enumerate([(0, 1.0, 0), (0.1, 0.9, 0), (0.1, 0.5, 0), (0.1, 0.1, 0),
                                   (-0.1, 0.9, 0), (-0.1, 0.5, 0), (-0.1, 0.1, 0)]):
        bind[joint, :3, 3] = place
    pieces = [leg_tube(0.1, 0.5, 0.9, 0.09, 1), leg_tube(0.1, 0.1, 0.5, 0.05, 2),
              leg_tube(-0.1, 0.5, 0.9, 0.09, 4), leg_tube(-0.1, 0.1, 0.5, 0.05, 5)]
    starts = np.cumsum([0] + [len(piece[0]) for piece in pieces[:-1]])
    points = np.concatenate([piece[0] for piece in pieces])
    faces = np.concatenate([piece[1] + start for piece, start in zip(pieces, starts)])
    weights = np.eye(len(LEG_RIG))[np.concatenate([piece[2] for piece in pieces])]
    clip = np.stack([bind] * 5 + [frames.legs_turned_out(bind[None], LEG_RIG, LEG_PARENTS, -degrees_in)[0]] + [bind] * 5)
    before = frames.leg_gap(points, faces, weights, LEG_RIG, clip, bind)
    try:
        degrees, gap = frames.legs_cleared(clip, points, faces, weights, (LEG_RIG, LEG_PARENTS, bind), 0.01)
    except SystemExit as refused:
        return str(refused)
    turned = frames.legs_turned_out(clip, LEG_RIG, LEG_PARENTS, degrees)
    feet = [LEG_RIG.index("LeftFoot"), LEG_RIG.index("RightFoot")]
    shins = [LEG_RIG.index(f"{side}{part}") for side in ("Left", "Right") for part in ("Shin", "Foot")]
    return [round(100 * before, 1), np.round(degrees, 2).tolist(), round(100 * gap, 1),
            bool(np.allclose(turned[:, shins, :3, :3], clip[:, shins, :3, :3])),
            np.round(100 * np.abs(turned[5, feet, 0, 3] - clip[5, feet, 0, 3]), 1).tolist()]


def treadmill():
    """Three frames of a walk in place: the left foot on the floor sliding 0.1 m back a frame, the right swinging
    forward 0.1 m over it."""
    worlds = np.tile(np.eye(4), (3, len(FEET_NAMES), 1, 1))
    for frame in range(3):
        for joint, name in enumerate(FEET_NAMES):
            left = name.startswith("Left")
            worlds[frame, joint, :3, 3] = (0.1 if left else -0.1, 0.0 if left else 0.2, (-0.1 if left else 0.1) * frame)
    return worlds


WALK_RIG = ["Hips", "Spine1", "LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "RightLeg", "RightShin", "RightFoot",
            "RightToeBase"]
WALK_PARENTS = [-1, 0, 0, 2, 3, 4, 0, 6, 7, 8]


def on_belt():
    """frames.on_the_belt of five frames walking on the spot, the left foot on the floor sliding back unevenly (0.05,
    0.10, 0.05 and 0.10 m a frame) under still hips, the right foot swinging over it: [the hips' way forward at each
    frame (cm), the left foot's step back each frame (cm)]: the hips keep only their way off a steady pace, the
    stance foot steps back at one speed."""
    from tools.characters.person import frames
    slide = [0.0, -0.05, -0.15, -0.2, -0.3]
    worlds = np.tile(np.eye(4), (5, len(WALK_RIG), 1, 1))
    for frame in range(5):
        for joint, name in enumerate(WALK_RIG):
            left = name.startswith("Left")
            worlds[frame, joint, :3, 3] = ((0.1, 0.05 if name == "LeftFoot" else 0.0, slide[frame]) if left else
                                           (-0.1, 0.3, -slide[frame]) if name.startswith("Right") else (0.0, 1.0, 0.0))
    moved = frames.on_the_belt(worlds, WALK_RIG)
    return [np.round(100 * moved[:, 0, 2, 3], 1).tolist(),
            np.round(100 * np.diff(moved[:, WALK_RIG.index("LeftFoot"), 2, 3]), 1).tolist()]


def closed_loop():
    """frames.closed of five frames of a child joint turning 0, 10, 20, 10 and 2 degrees about the vertical: each
    frame's turn (degrees), the 2 degrees the last misses the first by taken out an even share a frame and the last
    frame dropped, so the loop plays round with no jump."""
    from scipy.spatial.transform import Rotation
    from tools.characters.person import frames
    worlds = np.tile(np.eye(4), (5, 2, 1, 1))
    for frame, degrees in enumerate((0.0, 10.0, 20.0, 10.0, 2.0)):
        worlds[frame, 1, :3, :3] = Rotation.from_euler("y", degrees, degrees=True).as_matrix()
    loop = frames.closed(worlds, [-1, 0])
    return np.round(Rotation.from_matrix(loop[:, 1, :3, :3]).as_euler("yxz", degrees=True)[:, 0], 2).tolist()


def strides_kept():
    """frames.steady_strides of c's walk's stride marks, her hips going at her clip's stride speeds (1.14, 1.28, 1.26,
    1.28, 1.23 and 1.15 m/s): (the first mark kept, the last)."""
    from tools.characters.person import frames
    marks, speeds = [5, 40, 71, 104, 138, 172, 209], [1.139, 1.277, 1.259, 1.281, 1.225, 1.151]
    hips = np.zeros((marks[-1] + 1, 3))
    for (start, end), speed in zip(zip(marks[:-1], marks[1:]), speeds):
        hips[start:end + 1, 2] = hips[start, 2] + speed / 30.0 * np.arange(end - start + 1)
    return list(frames.steady_strides(marks, hips))


def pelvis_calmed():
    """frames.pelvis_calmed of eight frames of a pelvis dropping +-10 degrees side to side (its Hips turned about the
    way ahead, the hip joints with it), the knees and ankles where they stood, both feet on the floor: [the
    obliquity's half range after (degrees), the most an ankle moved (mm), each thigh and shin its length (to 0.1 mm),
    the trunk's turn kept]."""
    from scipy.spatial.transform import Rotation
    from tools.characters.person import frames
    places = {"Hips": (0.0, 1.0, 0.0), "Spine1": (0.0, 1.1, 0.0), "LeftLeg": (0.1, 1.0, 0.0),
              "LeftShin": (0.1, 0.55, 0.1), "LeftFoot": (0.1, 0.1, 0.0), "LeftToeBase": (0.1, 0.03, 0.12)}
    places.update({name.replace("Left", "Right"): (-x, y, z) for name, (x, y, z) in places.items() if "Left" in name})
    worlds = np.tile(np.eye(4), (8, len(WALK_RIG), 1, 1))
    for frame in range(8):
        turn = Rotation.from_euler("z", 10.0 * np.sin(2 * np.pi * frame / 8), degrees=True).as_matrix()
        for joint, name in enumerate(WALK_RIG):
            worlds[frame, joint, :3, 3] = places[name]
        worlds[frame, 0, :3, :3] = turn
        for side in ("LeftLeg", "RightLeg"):
            worlds[frame, WALK_RIG.index(side), :3, 3] = np.array(places["Hips"]) + turn @ (
                np.array(places[side]) - places["Hips"])
    moved, _ = frames.pelvis_calmed(worlds, WALK_RIG, WALK_PARENTS)
    obliquity = frames.pelvis_angles(moved, WALK_RIG)[0]
    ankles = [WALK_RIG.index(name) for name in ("LeftFoot", "RightFoot")]
    bones = [(WALK_RIG.index(f"{side}{one}"), WALK_RIG.index(f"{side}{two}")) for side in ("Left", "Right")
             for one, two in (("Leg", "Shin"), ("Shin", "Foot"))]
    length = lambda found, one, two: np.round(np.linalg.norm(found[:, one, :3, 3] - found[:, two, :3, 3], axis=1), 4)  # noqa: E731
    return [round(float(np.ptp(obliquity) / 2), 2),
            round(1000 * float(np.abs(moved[:, ankles, :3, 3] - worlds[:, ankles, :3, 3]).max()), 3),
            all(np.array_equal(length(moved, *bone), length(worlds, *bone)) for bone in bones),
            bool(np.allclose(moved[:, 1, :3, :3], worlds[:, 1, :3, :3]))]


ARM_RIG = ["Hips", "Spine1", "Spine2", "Chest", "LeftLeg", "RightLeg", "LeftArm", "LeftForeArm", "LeftHand", "RightArm",
           "RightForeArm", "RightHand"]
ARM_PARENTS = [-1, 0, 1, 2, 0, 0, 3, 6, 7, 3, 9, 10]


def arms_cleared(chest_out):
    """frames.arms_cleared of a toy body (a chest tube 0.1 m round its middle, shoulders 0.2 m out, each arm a line of
    skin 0.6 m down held 20 degrees out from its side) over 41 frames, the chest moved `chest_out` m towards the left
    arm at the middle one, cleared to 4 cm: [the turn at the first frame (degrees), at the middle one, whether every
    frame is 4 cm clear]: arms with room come in to posture's hang (6 degrees out), a frame short of room turns out."""
    from tools.characters.person import frames
    bind = np.tile(np.eye(4), (len(ARM_RIG), 1, 1))
    places = {"Hips": (0.0, 1.0, 0.0), "Spine1": (0.0, 1.1, 0.0), "Spine2": (0.0, 1.2, 0.0), "Chest": (0.0, 1.3, 0.0),
              "LeftLeg": (0.1, 1.0, 0.0), "RightLeg": (-0.1, 1.0, 0.0)}
    out = np.radians(20.0)
    for side, sign in (("Left", 1.0), ("Right", -1.0)):
        for number, part in enumerate(("Arm", "ForeArm", "Hand")):
            places[f"{side}{part}"] = (sign * (0.2 + 0.3 * number * np.sin(out)), 1.4 - 0.3 * number * np.cos(out), 0.0)
    for joint, name in enumerate(ARM_RIG):
        bind[joint, :3, 3] = places[name]
    chest = leg_tube(0.0, 0.9, 1.4, 0.1, ARM_RIG.index("Chest"))
    arms = []
    for side in ("Left", "Right"):
        top, low = np.array(places[f"{side}Arm"]), np.array(places[f"{side}Hand"])
        line = top + np.linspace(0.0, 1.0, 40)[:, None] * (low - top)
        arms.append((line, np.full(len(line), ARM_RIG.index(f"{side}ForeArm"))))
    points = np.concatenate([chest[0]] + [line for line, _ in arms])
    joints = np.concatenate([chest[2]] + [joint for _, joint in arms])
    weights = np.eye(len(ARM_RIG))[joints]
    clip = np.repeat(bind[None], 41, axis=0)
    clip[20, ARM_RIG.index("Chest"), 0, 3] += chest_out
    degrees, gap = frames.arms_cleared(clip, points, weights, (ARM_RIG, ARM_PARENTS, bind), 0.04)
    return [round(float(degrees[0]), 2), round(float(degrees[20]), 2), gap >= 0.04]


def job():
    """A Newton job as layered.py writes it, the tee's bending 1 and mu 2, the puffer's bending 2 and mu 4."""
    return {"substeps": 40, "contact": {"mu": 0.2}, "garments": [
        {"name": "tee", "material": {"bending": 1.0, "mu": 2.0}},
        {"name": "puffer", "material": {"bending": 2.0, "mu": 4.0}}]}


def under_job(slid):
    """The under run's job (`route.under_set`) of a's tee alone, her puffer over it left out, written with the walk's
    slide stop when `slid`: (the garments it holds, whether it stops on a slide, the tee's bending)."""
    import json
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "job.json"
        given = {**job(), "garments": job()["garments"][:1], **({"slid_m": 0.03, "part_share": 0.1} if slid else {})}
        path.write_text(json.dumps(given))
        route.under_set(path, A)
        made = json.loads(path.read_text())
    return [item["name"] for item in made["garments"]], "slid_m" in made, made["garments"][0]["material"]["bending"]


A = record.read("a_stairwell_woman")
SOURCES, A_HOME = pathlib.Path("/sources"), pathlib.Path("/people/a")
A_STEPS, A_GIVEN = route.steps_of(A, SOURCES, A_HOME, [*render_input.SHOTS, "film"], pathlib.Path("/keys/twin.json"))
PLACED_ON_LIBRARY = {SOURCES / item["model"] for item in A["garments"]} | {
    record.source(A, item["placed_by"], SOURCES) for item in A["garments"] if item["placed_by"] != route.CARRIED}
A_FRONT = {"out": "/r", "shots": ["front"],
           "garments": [{"name": item["name"], "drawn": item["drawn"]} for item in A["garments"]]}
def chosen_after(made_again, end=None):
    """The steps chosen of two stamped steps, the first's input newer than its output when `made_again` (so it runs
    again), the second reading the first's output folder and newer than all."""
    import json
    import os
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        home = pathlib.Path(folder)
        given, made, read = home / "given.txt", home / "made" / "a.txt", home / "b.txt"
        made.parent.mkdir()
        steps = [route.Step("a", [given], [made], ["a"]), route.Step("b", [made.parent], [read], ["b"])]
        (home / "stamps").mkdir()
        for when, path in enumerate((made, given, read) if made_again else (given, made, read)):
            path.write_text(path.name)
            os.utime(path, (1000 + when, 1000 + when))
        for step in steps:
            (home / "stamps" / f"{step.name}.json").write_text(json.dumps(route.stamp_of(step)))
        return [step.name for step in route.chosen(steps, home, end=end)]


def side_by_side(_):
    """run_steps on the cluster over a step `a` beside a `slow` one, then `b` reading a's output and `c` reading
    slow's (`route.ran` stood in): whether `b` began while slow still ran, and `c` only after slow ended."""
    import threading
    from unittest import mock
    began, ended, seen = threading.Event(), threading.Event(), []

    def stood_in(step, home, cluster):
        if step.name == "slow":
            seen.append(began.wait(2))
            ended.set()
        elif step.name == "b":
            began.set()
        elif step.name == "c":
            seen.append(ended.is_set())
    made = pathlib.Path("/made")
    steps = [route.Step("a", [], [made / "a"], [], beside={"a", "slow"}),
             route.Step("slow", [], [made / "rods"], [], beside={"a", "slow"}),
             route.Step("b", [made / "a"], [made / "b"], []), route.Step("c", [made / "rods"], [made / "c"], [])]
    with mock.patch.object(route, "ran", stood_in):
        route.run_steps(steps, made, True)
    return seen


def marks_drawn(drawn):
    """render_input.drawn_marks of a bind carrying a fly and a whiskers mark, the denim folder holding the fly's
    surface, for a garment drawn as `drawn` (the denim folder None unless denim)."""
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        (pathlib.Path(folder) / "fly_jeans_gold").mkdir()
        keys = ["rest", "faces", "mark/fly_jeans_gold", "mark/whiskers_denim_fade"]
        return render_input.drawn_marks(keys, drawn, folder if drawn == "denim" else None)


def far_tiles(name):
    """route.tops_made of a tops folder holding one toned tile without its far tile, for person `name`: whether the
    copy has the far tile."""
    import json
    import tempfile
    from PIL import Image
    with tempfile.TemporaryDirectory() as folder:
        tops, out = pathlib.Path(folder) / "tops", pathlib.Path(folder) / "out"
        (tops / "wool_twill_toned").mkdir(parents=True)
        Image.fromarray(np.full((8, 8, 3), 120, np.uint8), "RGB").save(tops / "wool_twill_toned" / "colour.png")
        (tops / "wool_twill_toned" / "surface.json").write_text(json.dumps({"tile_m": 0.05}))
        route.tops_made(tops, out, name)
        return (out / "wool_twill_toned" / "colour_far.png").exists()


def paint_toned(_):
    """route.paint_toned_written of a band model whose paint is 8 rows by 2 columns of grey light and dark (L 55 and
    65) on a photo garment of cream pixels light to dark (L 47 to 96, read 25 pixels in from its mask's edge): the
    toned paint's median L, its light to dark, and the photo's median L."""
    import tempfile
    import trimesh
    from PIL import Image
    from skimage.color import rgb2lab
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        shades = np.where(np.arange(16) % 2, 0.62, 0.52)  # L 65 and 55, grey
        paint = Image.fromarray((np.repeat(shades[:, None], 3, 1).reshape(8, 2, 3) * 255).astype(np.uint8))
        band = trimesh.Trimesh([[0, 0, 0], [1, 0, 0], [1, 4, 0], [0, 4, 0]], [[0, 1, 2], [0, 2, 3]], process=False)
        band.visual = trimesh.visual.TextureVisuals(uv=[[0, 0], [1, 0], [1, 1], [0, 1]], image=paint)
        band.export(folder / "band.glb")
        cream = np.linspace(0.45, 0.98, 128)[:, None] * [1.0, 0.97, 0.88]
        photo = np.tile(cream[:, None], (1, 128, 1))
        Image.fromarray((photo * 255).astype(np.uint8)).save(folder / "photo.png")
        Image.fromarray(np.full((128, 128), 255, np.uint8)).save(folder / "mask.png")
        record_of = route.paint_toned_written(folder / "band.glb", folder / "photo.png", folder / "mask.png",
                                              folder / "paint" / "band_paint.png")
        toned = rgb2lab(np.asarray(Image.open(folder / "paint" / "band_paint.png").convert("RGB"), float)[None] / 255)
        return [round(float(np.median(toned[..., 0]))), round(float(np.ptp(toned[..., 0]))), record_of["photo"][0]]


def c_scarf_paint(name):
    """The route of person `name`: its paint steps with what each reads, and each painted garment's paint in the render
    input with whether the render's pod is sent it."""
    steps, given = route.steps_of(record.read(name), SOURCES, A_HOME, ["film"])
    render = next(step for step in steps if step.name == "render")
    return ([(step.name, [pathlib.Path(path).name for path in step.inputs]) for step in steps
             if step.name.startswith("paint_")],
            [(item["name"], item["paint"], any(pathlib.Path(item["paint"]) == path or path in pathlib.Path(
                item["paint"]).parents for path in map(pathlib.Path, render.spec["inputs"])))
             for item in given["garments"] if item.get("paint")])


def fits_stale(stamped):
    """route.stale_fibres of a render input whose hair and lids each hold a fibre.json, the hair's finish fitted on the
    repo's swatch table when `stamped`, else on an older one (no stamp), the lids' on the repo's: the faults' finishes."""
    import json
    import tempfile
    from tools.characters.generated import fibre
    with tempfile.TemporaryDirectory() as folder:
        hair, head = pathlib.Path(folder) / "hair", pathlib.Path(folder) / "head"
        (head / "lids").mkdir(parents=True)
        hair.mkdir()
        current = {"melanin": 0.66, "redness": 0.0, "table": fibre.table_stamp()}
        (hair / "fibre.json").write_text(json.dumps({"hair": current if stamped else {"melanin": 0.85,
                                                                                        "redness": 1.0}}))
        (head / "lids" / "fibre.json").write_text(json.dumps({"lashes": current, "brows": current}))
        return [fault.split(" fitted")[0].split("/")[-1] for fault in route.stale_fibres({"hair": hair, "head": head})]


MEASURES = {
    "argv": lambda path: [] if path.name in GENERATION_ONE else read_at_import(path),
    "sheets": route.sheet_faults,
    "walk": lambda walk: route.walk_faults({"blown_at": -1, "garments": walk}),
    "walk run": route.walk_faults,
    "inside": lambda garments: route.inside_faults({"garments": garments}),
    "fit": route.fit_faults,
    "fit arguments": lambda name: (lambda args: [pathlib.Path(str(word)).name for word in args[args.index("--fit"):]]
                                   if "--fit" in args else False)(
        next(step for step in A_STEPS if step.name == name).spec["args"]),
    "newton": lambda given: (lambda job: [(item["name"], {key: round(value, 6)
                                                          for key, value in item["material"].items()})
                                          for item in job["garments"]]
                             + [job["substeps"], job["contact"]["mu"], job["contact"]["skin_mu"]])(
                             route.newton_set(given, A)),
    "newton membrane": lambda given: [None if "stretch_damping" not in item["material"] else round(item["material"]["stretch_damping"], 6)
                                       for item in route.newton_set(given, {
        **A, "garments": [{**garment, "newton": {**garment.get("newton", {}), "membrane_damped": True}}
                          if garment["name"] == "puffer" else garment for garment in A["garments"]]})["garments"]],
    "friction": lambda fibre: (lambda job: (job["contact"]["mu"], job["contact"]["skin_mu"]))(route.newton_set(
        job(), {**A, "newton": {**A["newton"], "skin_fibre": fibre}})),
    "pictures": lambda given: [path.name for path in render_input.expected(given, 59, 96)],
    "film frames": lambda span: list(render_input.film_indices(*span)),
    "under job": under_job,
    "dressed": lambda last: [(step.name, pathlib.Path(step.outputs[0]).parent.name) for step in A_STEPS][
        [step.name for step in A_STEPS].index("sheets"):[step.name for step in A_STEPS].index(last) + 1],
    "order": lambda last: [step.name for step in A_STEPS][:[step.name for step in A_STEPS].index(last) + 1],
    "carried": lambda models: [step.name for step in A_STEPS if not step.name.startswith("carry_")
                               and set(map(pathlib.Path, step.inputs)) & models],
    "shoes": lambda folder: [step.name for step in A_STEPS if A_HOME / "shoes/shod.npz" in map(pathlib.Path, step.inputs)
                             and any(under(out, [folder]) for out in step.outputs)],
    "pod": lambda name: unsent(next(step for step in A_STEPS if step.name == name)),
    "bind pods": lambda name: (lambda step: [step.spec["pods"], step.spec["memory"], step.spec["cpu"], step.spec["minutes"],
                                             sorted(pathlib.Path(path).name for path in step.spec["expect"])])(
        next(step for step in A_STEPS if step.name == name)),
    "bind memory": lambda memory: next(step for step in route.steps_of(
        {**A, "garments": [{**garment, **({"bind_memory": memory} if memory and garment["name"] == "puffer" else {})}
                           for garment in A["garments"]]}, SOURCES, A_HOME, ["film"])[0]
        if step.name == "bind_puffer").spec["memory"],
    "bind pods given": lambda pods: (lambda step: [step.spec["pods"], len(step.spec["expect"])])(next(
        step for step in route.steps_of(
            {**A, "garments": [{**garment, **({"bind_pods": pods} if pods and garment["name"] == "puffer" else {})}
                               for garment in A["garments"]]}, SOURCES, A_HOME, ["film"])[0]
        if step.name == "bind_puffer")),
    "chosen": chosen_after,
    "chosen to": lambda end: chosen_after(True, end),
    "side by side": side_by_side,
    "walk minutes": lambda garments: route.compared(20, {"newton": {"frames": 96}, "garments": [{}] * garments}),
    "drawn under": lambda name: (lambda step, names: [sorted(step.beside) if step.beside else None,
                                                      names[names.index(name) + 1],
                                                      [pathlib.Path(str(word)[len("drawn="):]).name for word in step.spec["args"]
                                                       if str(word).startswith("drawn=")]])(
        next(step for step in A_STEPS if step.name == name), [step.name for step in A_STEPS]),
    "carry": lambda worlds: np.round(peel.travel(worlds, FEET_NAMES), 6).tolist(),
    "legs cleared": legs_cleared,
    "belt": lambda _: on_belt(),
    "closed": lambda _: closed_loop(),
    "strides": lambda _: strides_kept(),
    "strides fitted": lambda _: frames.fitting_mark([31, 65, 101, 136], 31, 136, 21, 150),
    "pelvis": lambda _: pelvis_calmed(),
    "arms cleared": arms_cleared,
    "arms room": lambda name: (lambda found: [round(1000 * found[0], 1), found[1]])(
        frames.arms_clearance(record.read(name)["garments"])),
    "arms room given": lambda clear: route.arms_clear_of({**A, "walk": {"arms_clear_m": clear}}),
    "peel film": lambda span: peel.filmed({"worlds": np.zeros(span[0] + span[2]), "clip_start": span[0],
                                           "film_start": span[1]}),
    "legs clear given": lambda clear: (lambda args: [str(word) for word in args[args.index("--arms-clear"):]])(
        next(step for step in route.steps_of({**A, "walk": {**A.get("walk", {}),
                                                             **({"legs_clear_m": clear} if clear else {})}},
                                             SOURCES, A_HOME, ["film"])[0] if step.name == "frames").spec["args"]),
    "tops": lambda drawn: [str(path.relative_to(A_HOME)) for path in route.tops_expected(
        {"garments": [{"name": kind, "drawn": kind} for kind in drawn]}, A_HOME)],
    "denim asked": lambda drawn: set(render_input.DENIM) <= set(render_input.paths_of(
        {"garments": [{"name": kind, "drawn": kind} for kind in drawn]})),
    "paint": lambda paint: [entry.get("paint") for entry in route.render_given(
        {**A, "garments": [{**garment, **({"paint": paint} if garment["name"] == "puffer" else {})}
                           for garment in A["garments"]]}, SOURCES, A_HOME, ["film"])["garments"]],
    "rules": lambda rules: (lambda args: args[args.index("--rules"):args.index("--rules") + 2])(next(
        step for step in route.steps_of({**A, "garments": [{**garment, **({"rules": rules} if garment["name"] == "puffer"
                                                                           else {})} for garment in A["garments"]]},
                                        SOURCES, A_HOME, ["film"])[0] if step.name == "bind_puffer").spec["args"]),
    "bind shoes": lambda name: (lambda names, step: [names.index("worn_shoes") < names.index(name),
                                                     [arg for arg in step.spec["args"] if str(arg).startswith("shoes=")],
                                                     A_HOME / "worn_shoes" in map(pathlib.Path, step.spec["inputs"])])(
        [step.name for step in A_STEPS], next(step for step in A_STEPS if step.name == name)),
    "wrapped": lambda rules: (lambda args: args[args.index("--wrapped"):args.index("--wrapped") + 2]
                              if "--wrapped" in args else False)(
        next(step for step in route.steps_of({**A, "garments": [{**garment, **({"rules": rules} if garment["name"] ==
                                                                               "puffer" else {})}
                                                                for garment in A["garments"]]}, SOURCES, A_HOME,
                                             ["film"])[0] if step.name == "sheets").spec["args"]),
    "sheet rests": lambda name: [arg.split("=")[0::3] for arg in next(
        step for step in route.steps_of(record.read(name), SOURCES, A_HOME, ["film"])[0] if step.name == "sheets"
    ).spec["args"] if str(arg).count("=") == 3],
    "neck held": lambda held: (lambda args: args[args.index("--wrapped"):args.index("--wrapped") + 2]
                               if "--wrapped" in args else False)(
        next(step for step in route.steps_of({**A, "garments": [{**garment, **({"neck_held": True} if held and
                                                                               garment["name"] == "puffer" else {})}
                                                                for garment in A["garments"]]}, SOURCES, A_HOME,
                                             ["film"])[0] if step.name == "sheets").spec["args"]),
    "sleeves laid": lambda laid: "--sleeves-laid" in (lambda steps: next(step for step in steps
                                                                          if step.name == "carry_tee").spec["args"])(
        route.steps_of({**A, "garments": [{**garment, **({"sleeves_laid": True} if laid and garment["name"] == "tee"
                                                          else {})} for garment in A["garments"]]}, SOURCES, A_HOME,
                       ["film"])[0]),
    "stale fit": fits_stale,
    "marks": marks_drawn,
    "far tile": far_tiles,
    "painted": c_scarf_paint,
    "toned paint": paint_toned,
    "wound": lambda name: (lambda steps: [
        [pathlib.Path(str(word)).name for word in next(step for step in steps if step.name == "wound_scarf").spec["args"]],
        [str(word) for word in next(step for step in steps if step.name == "sheets").spec["args"] if "scarf=" in str(word)],
        [step.name for step in steps].index("wound_scarf") < [step.name for step in steps].index("sheets")])(
        route.steps_of(record.read(name), SOURCES, A_HOME, ["film"])[0]),
    "open words": lambda name: [(garment["name"], route.open_words(garment))
                                for garment in record.read(name)["garments"] if garment.get("open")],
    "bare bind": lambda opening: "bare" in next(step for step in route.steps_of(
        {**A, "garments": [{**garment, **({"open": opening} if garment["name"] == "puffer" else {})}
                           for garment in A["garments"]]}, SOURCES, A_HOME, ["film"])[0]
        if step.name == "bind_puffer").spec["args"],
    "cuffs": lambda gathered: next(step for step in route.steps_of(
        {**A, "garments": [{key: value for key, value in garment.items() if key != "cuffs_gathered" or gathered}
                           for garment in A["garments"]]}, SOURCES, A_HOME, ["film"])[0]
        if step.name == "seat_puffer").spec["args"][5:],
}
ROWS = [*((f"argv {path.name}", "argv", path, []) for path in BLENDER_MODULES),
        ("tee's own holes pass", "sheets", {"garments": {"tee": sheet(holes=3, own=True)}}, []),
        ("puffer holes fail", "sheets", {"garments": {"puffer": sheet(holes=2)}}, ["puffer holes 2"]),
        ("two pieces fail", "sheets", {"garments": {"jeans": sheet(pieces=2)}}, ["jeans pieces 2"]),
        ("a rest near itself fails", "sheets", {"garments": {"puffer": sheet(near=3)}},
         ["puffer rest near itself {'before': 52, 'left': 3}"]),
        ("refused fails", "sheets", {"refused": ["tee"], "garments": {}}, ["sheets refused ['tee']"]),
        ("crossing in the walk fails", "walk", {"puffer": walked(**{"with tee": [0, 4]})},
         ["puffer with tee: 1 frames, most 4"]),
        ("slipping off fails", "walk", {"jeans": walked(stays_on=False)}, ["jeans does not stay on"]),
        ("clean walk passes", "walk", {"jeans": walked()}, []),
        ("a garment stretched past five times an edge's rest in the walk fails", "walk",
         {"rollneck": walked(stretch_most=64.83)}, ["rollneck stretched 64.83 times an edge's rest, past 5.0"]),
        ("a garment stretched five times an edge's rest passes", "walk", {"rollneck": walked(stretch_most=5.0)}, []),
        ("a hidden garment's hem coming within a layer's room of its outer's fails", "walk",
         {"hoodie": walked(hem_over_m={"jacket": [0.02, 0.005, 0.004]})}, ["hoodie hem 0.004 m over jacket's, under 0.005"]),
        ("a hidden garment's hem a layer's room over its outer's passes", "walk",
         {"hoodie": walked(hem_over_m={"jacket": [0.02, 0.005]})}, []),
        ("a hidden garment's hem tucked in a garment between at the frames it comes near passes", "walk",
         {"tee": walked(hem_over_m={"puffer": [0.02, None, None]})}, []),
        ("sinking from where it settled to the clip's start fails", "walk",
         {"puffer": walked(lead_drop_most_m=0.09, lead_stays_on=False)},
         ["puffer sinks 0.09 m from where it settled to the clip's start"]),
        ("a run stopped as slid fails with its stage", "walk run",
         {"blown_at": 140, "blown_stage": "slid", "garments": {"puffer": walked()}}, ["blown at 140 (slid)"]),
        ("a walk gate of three garments keeps its measured minutes", "walk minutes", 3, 20),
        ("four garments' walk gate gets the time of their ten counts", "walk minutes", 4, 34),
        ("a garment inside the skin in one walk frame fails", "inside",
         {"tee": {"skin": [0, 0, 3]}, "jeans": {"skin": [0, 0, 0], "under tee": [0, 0, 0]}},
         ["tee inside the skin: 1 frames, standing 0, most 3"]),
        ("a tucked tee over the waistband fails", "inside", {"jeans": {"skin": [0], "under tee": [505]}},
         ["jeans inside the tee: 1 frames, standing 505, most 505"]),
        ("a trouser hem drawn into the shoes in two walk frames fails", "inside",
         {"trousers": {"skin": [0, 0, 0], "shoes": [0, 84, 12]}}, ["trousers inside the shoes: 2 frames, standing 0, most 84"]),
        ("a coat the bind stretched past its sheet in two walk frames fails", "inside",
         {"coat": {"skin": [0, 0, 0], "stretched": [0, 312, 41]}},
         ["coat stretched past its sheet by the bind: 2 frames, standing 0, most 312"]),
        ("nothing inside passes", "inside", {"puffer": {"skin": [0, 0], "under tee": [0, 0], "shoes": [0, 0],
                                                       "stretched": [0, 0]}}, []),
        ("a fitted garment's seen target missed fails, an unseen one is not gated", "fit",
         {"hoodie": fit({"hem_m": 0.85, "gap_m": 0.05}, {"hem_m": 0.80, "gap_m": 0.055}, unseen=["hem_m"]),
          "jacket": fit({"girth_m.chest": 1.32, "sleeve_past_m.Left": 0.08, "sleeve_girth_m.Left.upper": 0.35},
                        {"girth_m.chest": 1.25, "sleeve_past_m.Left": 0.095, "sleeve_girth_m.Left.upper": 0.40})},
         ["jacket girth_m.chest 1.25 against the photo's 1.32", "jacket sleeve_girth_m.Left.upper 0.4 against the photo's 0.35"]),
        ("a garment not a layer's room over the one under it at a level, or with more faces turned over by the fit "
         "than by the carry, fails", "fit",
         {"trousers": fit({}, {}, folded=35, carry_folded=34),
          "hoodie": fit({}, {"girth_m.chest": 1.30, "girth_m.hip": 1.20}, folded=102, carry_folded=102),
          "jacket": fit({}, {"girth_m.chest": 1.31, "girth_m.hip": 1.30})},
         ["trousers 35 faces turned over by the fit, the carry's 34",
          "jacket girth_m.chest 1.31 not 0.025 over hoodie's 1.3"]),
        ("a fitted pair a layer's room apart passes", "fit",
         {"hoodie": fit({"girth_m.chest": 1.29}, {"girth_m.chest": 1.29}),
          "jacket": fit({"girth_m.chest": 1.32}, {"girth_m.chest": 1.32})}, []),
        ("a carry fits its garment to her photo by her labelled model and own body", "fit arguments", "carry_puffer",
         ["--fit", "a_stairwell_woman.glb", "labels.npz", "a_stairwell_woman.npz", "cutout.png", "SOMA_neutral.npz",
          "a_stairwell_woman", "puffer"]),
        ("a hidden garment is held inside the one over it as that one is seated, the model every step after reads",
         "fit arguments", "carry_tee", ["--fit", "a_stairwell_woman.glb", "labels.npz", "a_stairwell_woman.npz", "cutout.png",
                                        "SOMA_neutral.npz", "a_stairwell_woman", "tee", "--over", "puffer_seated.glb"]),
        ("a's Newton settings", "newton", job(),
         [("tee", {"bending": 1.0, "mu": 2.0, "bending_damping": 0.03181}),
          ("puffer", {"bending": 20.0, "mu": 4.0, "bending_damping": 0.715437}),
          80, 0.71, 0.71]),
        ("a garment whose record keeps its membrane damped is damped by its swing, the others not", "newton membrane",
         job(), [None, 0.071544]),
        ("wool on the skin is measured wool's, cloth on cloth the fabrics' measured", "friction", "wool", (0.71, 0.75)),
        ("a's front and its masks", "pictures", A_FRONT,
         ["front.png", "front_tee_mask.png", "front_puffer_mask.png"]),
        ("a's garments carried onto her body after her shoes, before the cuts, her hidden tee after her puffer is seated",
         "order", "sheets", ["body", "frames", "shoes", "carry_jeans", "carry_puffer", "seat_puffer", "carry_tee", "fit",
                             "neck_tee", "open_puffer", "quilt_puffer", "sheets"]),
        ("a dresses in order: her tee and jeans run through the lead-in alone, her puffer's sheet made over them as they "
         "settled, then the job", "dressed", "job", [("sheets", "undressed"), ("under_job", "run_under"),
                                                     ("under", "run_under"), ("dressed", "sheets"), ("job", "run")]),
        ("the under run holds the garments under the outermost and never stops on a slide", "under job", True,
         (["tee"], False, 1.0)),
        ("after the carry no step reads a garment as placed on the library body", "carried", PLACED_ON_LIBRARY, []),
        ("the render's shoes are the ones fitted to her feet", "shoes", A_GIVEN["shoes"], ["worn_shoes"]),
        ("her 299-frame tee bind runs on one pod a 96 frames, each a 96-frame bind's size", "bind pods", "bind_tee",
         [4, "8Gi", "1.5", 120, [f"tee_bound_part{part}.{kind}" for part in range(4) for kind in ("json", "npz")]]),
        ("a garment whose record names its bind memory has its bind pods ask it", "bind memory", "40Gi", "40Gi"),
        ("a garment without one asks the bind's own", "bind memory", None, "8Gi"),
        ("a garment whose record names its bind's pods is drawn on that many, each its part expected", "bind pods given",
         24, [24, 48]),
        ("a garment without one is drawn on one pod a 96 frames", "bind pods given", None, [4, 8]),
        ("a step reading what a step run again makes runs again", "chosen", True, ["a", "b"]),
        ("steps up to date run not", "chosen", False, []),
        ("a run told to stop at a step runs none after it", "chosen to", "a", ["a"]),
        ("a side step holds back only the steps reading its outputs", "side by side", None, [True, True]),
        ("her tee binds beside the hair, kept out of nothing drawn", "drawn under", "bind_tee",
         [["bind_tee", "hair"], "hair", []]),
        ("her puffer binds after her tee and jeans, out of them as drawn", "drawn under", "bind_puffer",
         [None, "fabrics", ["tee_bound.npz", "jeans_bound.npz"]]),
        ("the man's tops step tones his fleece, flannel and twill, no zip", "tops", ["fleece", "flannel", "cotton_twill"],
         ["tops/cotton_twill_toned/surface.json", "tops/flannel_toned/surface.json", "tops/fleece_toned/surface.json"]),
        ("a's tops step tones her jersey and nylon and draws the zip", "tops", ["jersey", "denim", "nylon"],
         ["tops/jersey_toned/surface.json", "tops/nylon_toned/surface.json", "tops/zip_moulded_grey/decal.png",
          "tops/zip_pull_grey/decal.png"]),
        ("a render with no denim asks no denim fabrics or tones", "denim asked", ["fleece", "melton"], False),
        ("a render with denim asks its fabrics and tones", "denim asked", ["jersey", "denim"], True),
        ("a garment's own paint reaches the render from her tops", "paint", "puffer_paint.png",
         [None, None, str(A_HOME / "tops/puffer_paint.png")]),
        ("a garment's region rules reach its bind", "rules", ["skirt", "hood"], ["--rules", "skirt,hood"]),
        ("every bind keeps its garment out of the worn shoes, made before it", "bind shoes", "bind_jeans",
         [True, [f"shoes={A_HOME / 'worn_shoes'}"], True]),
        ("a garment whose rules name a scarf is held at its wrap round the neck", "wrapped", ["scarf"],
         ["--wrapped", "puffer"]),
        ("a garment with no scarf rule asks no wrap held", "wrapped", ["skirt"], False),
        ("every garment's sheet rests its drawn fabric's build under its model, named in a record or not",
         "sheet rests", "c_older_woman", [["trousers", "wool_twill"], ["rollneck", "rib"], ["scarf", "chunky_knit"],
                                          ["coat", "melton"]]),
        ("a garment whose record holds its collar at the neck is held at its wrap round the neck", "neck held", True,
         ["--wrapped", "puffer"]),
        ("a garment whose record does not hold its collar asks no wrap held", "neck held", False, False),
        ("a garment whose record lays its sleeves has them laid before its carry", "sleeves laid", True, True),
        ("a garment whose record does not keeps its own pose in its carry", "sleeves laid", False, False),
        ("a garment whose record gathers its cuffs has them gathered in its seat", "cuffs", True, ["gathered"]),
        ("a seated garment whose record does not keeps its cuffs open", "cuffs", False, []),
        ("c's scarf is made again round her neck off its carried piece, and her sheets read it", "wound",
         "c_older_woman", [["scarf.glb", "rollneck.glb", "shod.npz", "coat_open.glb", "scarf.glb", "chunky_knit"],
                           ["scarf=/people/a/wound/scarf.glb=/sources/foundation/gf/clean/c/identity.npz=chunky_knit"], True]),
        ("c's coat is cut open by her photo with her own drape and no zip", "open words", "c_older_woman",
         [("coat", ["drape=0.6,0.8,0.0", "bare=melton"])]),
        ("a's puffer is cut open as before, zipped", "open words", "a_stairwell_woman", [("puffer", [])]),
        ("a front whose record has no zip is bound bare", "bare bind", {"zip": False}, True),
        ("a zipped front is bound with its tape and pull", "bare bind", True, False),
        ("a hair finish fitted on an older swatch table refuses the render", "stale fit", False, ["fibre.json hair"]),
        ("finishes fitted on the repo's swatch table pass", "stale fit", True, []),
        ("a denim garment draws the marks its fabrics hold", "marks", "denim", ["fly_jeans_gold"]),
        ("plain trousers draw none of the jeans' marks their bind carries", "marks", "wool", []),
        ("a toned top without its far tile gets one in the tops step", "far tile", "c_older_woman", True),
        ("c's scarf's own paint is toned to her photo's scarf in its step and drawn, sent to the render's pod",
         "painted", "c_older_woman", ([("paint_scarf", ["scarf.glb", "photo.png", "photo_mask.png"])],
                                      [("scarf", "/people/a/paint/scarf_paint.png", True)])),
        ("a band's grey paint 2 texels wide is toned onto its photo garment, its light and dark widened", "toned paint",
         None, [72, 15, 72.0]),
        ("a walk in place is carried forward by its stance foot's slide", "carry", treadmill(),
         [[0.0, 0.0, 0.0], [0.0, 0.0, 0.1], [0.0, 0.0, 0.2]]),
        ("a clip whose thighs pass into each other at a frame has its legs turned out at the hips there the least that "
         "leaves them its room apart, eased over the frames round it, each shin and foot kept as the clip turns them",
         "legs cleared", 3.0, [-2.0, [1.33, 1.67, 2.0, 2.33, 2.67, 3.0, 2.67, 2.33, 2.0, 1.67, 1.33], 2.0, True,
                               [2.1, 2.1]]),
        ("a clip whose legs keep their room is played as it is", "legs cleared", 0.0,
         [2.0, [0.0] * 11, 2.0, True, [0.0, 0.0]]),
        ("a record's legs' room is the frames step's", "legs clear given", 0.009,
         ["--arms-clear", "0.0412", "--legs-clear", "0.009", "--run-frames", "299"]),
        ("a record without the legs' room plays its legs as the clip does", "legs clear given", None,
         ["--arms-clear", "0.0412", "--run-frames", "299"]),
        ("the film starts at the walk's first frame, the rest and bridge before it the cloth's", "film frames",
         (59, 62), [59, 60, 61]),
        ("the peel draws the dressed film's frames, from the walk's first", "peel film", (61, 59, 62), [59, 60, 61]),
        ("a's arms keep what her tee and puffer lay between arm and trunk skin: each twice at its drawn build (2.1 and "
         "9.5 mm), 4.5 mm off each skin and 3 mm between sheets", "arms room", "a_stairwell_woman",
         [41.2, ["tee", "puffer"]]),
        ("b's arms keep what his hoodie and jacket lay there (3.0 and 2.5 mm)", "arms room", "b_hoodie_man",
         [29.0, ["hoodie", "jacket"]]),
        ("c's arms keep what her roll-neck and coat lay there (2.5 and 4.0 mm), never her scarf or trousers",
         "arms room", "c_older_woman", [31.0, ["rollneck", "coat"]]),
        ("a record's own arms' room overrides her garments'", "arms room given", 0.05, 0.05),
        ("a walk on the spot keeps its stance foot going back at one speed, its hips only their way off it", "belt",
         None, [[0.0, -2.5, 0.0, -2.5, 0.0], [-7.5, -7.5, -7.5, -7.5]]),
        ("a cut walk closes round: its last frame's miss taken out an even share a frame", "closed", None,
         [0.0, 9.5, 19.0, 8.5]),
        ("c's walk keeps its steady strides, never the slow start or end", "strides", None, [40, 172]),
        ("a cut that would end past its clip drops its last strides until it fits", "strides fitted", None, 101),
        ("a pelvis dropping +-10 degrees a stride comes to a plain walk's +-4.5, the feet where they stood", "pelvis",
         None, [4.5, 0.0, True, True]),
        ("arms with room come in to a relaxed hang, a frame short of room turns them out", "arms cleared", 0.12,
         [-14.0, 3.0, True]),
        *((f"{step.name}'s pod is sent all it reads", "pod", step.name, []) for step in A_STEPS if step.spec)]


@pytest.mark.parametrize("measure,given,expected", [row[1:] for row in ROWS], ids=[row[0] for row in ROWS])
def test_a_person_runs_from_her_record_through_plain_inputs(measure, given, expected):
    assert MEASURES[measure](given) == expected
