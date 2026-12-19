"""A person dressed in sewn clothes (PRD #223, its first clothes slice #225): GarmentCode's sewing patterns (pygarment,
MIT) sized to the person's SOMA body, draped and worn over one clip on Newton's SolverVBD (Apache-2.0), kept as a
time-sampled OpenUSD point cache beside the body, finished with score_lib surfaces and rendered in Blender.

    python -m tools.characters.garments <look> --outfit <outfit.json> --clip <clip> --out <folder> [--frames N]

The look is a built person of the people line: its fit (`PEOPLE/<look>/made/fit/rig.npz`: SOMA's surface on the
person's bones, `source_points`) and the clips rig every body plays (`CLIPS`). The outfit file names each garment's
GarmentCode design and settings, the mean body the unread measurements come from, and each garment's library surface;
the cloth's values are its recipe's row in data/physics/cloth.json, as the people cloth stage reads them.

Steps, each in its own Python: the body measured (`measure.py`, here); the patterns and box meshes
(`inside/pattern.py`, GarmentCode's environment, `inside/garment_env.sh`); the drape and the clip (`inside/drape.py`,
Newton's, score/stages/physics/inside/newton_env.sh) through this PC's card queue; the point cache (`cache.py`,
here); the pictures (`inside/render.py`, Blender). Written in --out: body.npz, pattern/, drape.npz, outfit.usda,
measures.json (body penetration every clip frame, drape seconds a frame), still.png and turn/.
"""
import json
import os
import pathlib
import subprocess

import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[3]
HOME = pathlib.Path.home()
PEOPLE = HOME / ".farm-factory-motion/candidates/prop-people"
CLIPS = PEOPLE / "people-clips/people-clips-make/out/rig.npz"
ENVS = pathlib.Path(os.environ.get("PROPS_HOME", HOME / ".farm-factory-props")) / "envs"
GARMENT_ENV, NEWTON_ENV = ENVS / "garment_env", ENVS / "newton_env"
GARMENT_SCRIPT = REPO / "tools/characters/garments/inside/garment_env.sh"
NEWTON_SCRIPT = REPO / "score/stages/physics/inside/newton_env.sh"
CLOTH_TABLE = REPO / "data/physics/cloth.json"
CARD_QUEUE = REPO / "tools/cloud/backends/card_queue.py"
# An outfit garment's keys pattern.py reads besides its design and `set` (its docstring's job.json).
PATTERN_KEYS = ("knee_ease_cm", "trousers_read", "top_read", "open_front", "hood_down", "layer_m")
RATE = 30.0  # the clips rig's frames a second (score/stages/sim_body/_body.py RATE)
# The body's turn from its bind (A-pose) to the clip's first frame: lowered over 1 s, the arms caught the sleeves'
# underarm cloth against the torso (up to 39 mm inside the body, 2026-11-24).
TURN_SECONDS = 2.0
THICKNESS_M = 0.003  # the cloth's thickness: the people gates' (tools/characters/maker/bodycloth.py MARGIN_MM)
# A fabric's own thickness (cloth.json's thickness_m) lies in this range (m): a 10D down-proof taffeta measures 0.03 mm
# (the puffer shell's row), a 7-gauge cable knit 1.8 mm; past it a row's figure is in the wrong unit.
FABRIC_THICKNESS_RANGE_M = (0.00002, 0.005)
RESOLUTION_CM = 1.5  # GarmentCode's mesh spacing (its datasets' 1.0 to 2.0 cm)
# 40 substeps a frame: at 20 woven cotton's membrane (3e4 N/m) on a walking body blew up at frame 33 (2026-11-24).
DRAPE = {"device": "cuda:0", "rate": RATE, "substeps": 40, "iterations": 10, "gravity": 9.81, "sew_seconds": 4.0,
         "still_seconds": 1.0,
         # Cloth on the body: the soft contact of Newton's VBD dressing benchmark (newton-physics/newton#3084: ke 1e5,
         # kd 0.1; Newton's own default ke 1e3 let a woven cotton's 3e4 N/m membrane through the body by up to 10 cm,
         # 2026-11-24), the margin the cloth's thickness; friction 0.2: at Newton's default 0.5 the walking arms
         # dragged the sleeves with them, tore the tee (its 95th percentile triangle stretched 186% by walk frame 59)
         # and walked it off the left shoulder; at 0.2 it stretched under 12% (2026-11-24). Cloth keeps the cloth's
         # thickness off cloth, looked for a thickness further.
         "contact": {"mu": 0.2, "ke": 1.0e5, "kd": 0.1, "margin": THICKNESS_M},
         "self": {"margin": THICKNESS_M, "gap": THICKNESS_M},
         # The neckline's holds kept through the turn and the clip, as GarmentCode keeps its attachments for the whole
         # of its drape (attachment_frames 400, default_sim_props.yaml): let go after sewing, the tee slid off both
         # shoulders in the turn out of the A-pose (2026-11-24).
         "holds_until": "worn"}
NECK_REACH_CM = 2.0  # past the neck's half width, the body's points round the neck's base that move the holds
CARD_GB = 4.0  # the drape's card share (one outfit, one body)
# Under a belt, the cloth thicknesses off the skin the garment it is worn on (its waistband rides the skin out by its
# radius and the contact margin: 2) and a garment over it (that, the cloth's self-contact gap and its own two: 5) may
# stand.
BELT_LAYERS = (2.0, 5.0)


def built_body(look, clip, build=None, face=None):
    """The person's body for the drape: its SOMA surface at the bind (given another `build`, the outfit's `body`:
    SOMA's shape and a height, shaped.py), the clip played on its build (the sim body's `person_rig`), and its joints
    (`worlds`) and skin every frame of the turn from the bind into the clip and of the clip. With `face` ({"face":
    face.npz, "body": body_face.py's npz}) the surface is the person's own body with its face
    (`tools.characters.whole.carried_skin`), the clothes sewn and worn on the skin that is drawn."""
    from score.stages.sim_body import _body
    from score.stages.people_cloth import skinned
    from tools.characters import played
    from tools.characters import posture
    from tools.characters.garments import shaped
    clips_rig = dict(np.load(CLIPS))
    built = dict(np.load(PEOPLE / look / "made/fit/rig.npz"))
    if build:
        built = shaped.built(built, clips_rig["weights"], clips_rig["parents"], build)
    found, _ = _body.person_rig(clips_rig, built)
    parents, bind = np.asarray(clips_rig["parents"]), np.asarray(found["bind"], dtype=float)
    local = np.asarray(found[f"clip_{clip}"], dtype=float)
    points = np.asarray(found["points"], dtype=float)
    if clip in posture.RELAXED:
        local = relaxed_clip(local, clips_rig, bind, points, np.asarray(built["source_faces"], np.int64), face, clip)
    arms_out = 0.0
    if build:
        bind, points, local, arms_out = shaped.arms_cleared(bind, points, np.asarray(built["source_faces"]),
                                                            np.asarray(clips_rig["weights"], dtype=float),
                                                            clips_rig["names"], parents, local)
    worlds = np.concatenate([played.chained(turned(bind, local[0], parents), parents),
                             played.chained(local, parents)])
    weights = np.asarray(clips_rig["weights"], dtype=float)
    joints = np.tile(np.arange(weights.shape[1]), (len(weights), 1))
    faces = np.asarray(built["source_faces"], dtype=np.int64)
    if face is not None:
        from tools.characters import whole
        skin = whole.carried_skin(dict(np.load(face["face"])), dict(np.load(face["body"])), clips_rig, bind)
        points, faces, weights = skin["points"], skin["faces"], skin["weights"]
        joints = np.tile(np.arange(weights.shape[1]), (len(weights), 1))
    worlds = np.concatenate([bind[None], worlds])
    frames = skinned(points, joints, weights, worlds, bind)
    return {"bind": points, "faces": faces, "weights": weights,
            "names": np.asarray(clips_rig["names"]), "joints": bind, "worlds": worlds, "frames": frames,
            "clip_start": np.array(1 + int(round(TURN_SECONDS * RATE))), "arms_out": arms_out}


def relaxed_clip(local, clips_rig, bind, points, faces, face, clip):
    """A clip made to stand at ease (`posture.RELAXED`) with its feet under the hips, its arms hanging against the
    body that plays it (the face's skin when `face` is given, else the build's surface) and its gaze level, the face's
    own look at rest counted (`tools.characters.posture`); a posture that still faults (its arms, gaze, reach, wrists,
    and a walk's swing, heels and knees: `posture.clip_faults`) stops the run."""
    from tools.characters import posture, whole
    parents, names = np.asarray(clips_rig["parents"]), [str(name) for name in clips_rig["names"]]
    weights = np.asarray(clips_rig["weights"], dtype=float)
    face_file = dict(np.load(face["face"])) if face is not None else None
    hands = None
    if face is not None:
        skin = whole.carried_skin(face_file, dict(np.load(face["body"])), clips_rig, bind)
        points, faces, weights, hands = skin["points"], skin["faces"], skin["weights"], skin["hand_joints"]
    gaze = posture.rest_gaze(face_file)
    clears = posture.clearance({"points": points, "faces": faces, "weights": weights}, names, parents, bind, local)
    local = posture.relaxed(local, parents, names, bind, gaze, clears)
    faults = posture.clip_faults(local, parents, names, bind, gaze, clip, float(np.ptp(points[:, 1])), hands)
    if faults:
        raise ValueError("the clip's posture: " + "; ".join(faults))
    return local


def turned(bind, first, parents):
    """The joints against their parents from the bind's to the clip's first frame's, over TURN_SECONDS (turns
    slerped, places moved straight): frames x joints x 4 x 4, the bind left out and the clip's first frame in."""
    from scipy.spatial.transform import Rotation, Slerp
    start = np.array([bind[joint] if parent < 0 else np.linalg.inv(bind[parent]) @ bind[joint]
                      for joint, parent in enumerate(parents)])
    count = int(round(TURN_SECONDS * RATE))
    shares = np.arange(1, count + 1) / count
    found = np.zeros((count, len(parents), 4, 4))
    found[:, :, 3, 3] = 1.0
    for joint in range(len(parents)):
        turns = Slerp([0.0, 1.0], Rotation.from_matrix([start[joint, :3, :3], first[joint, :3, :3]]))
        found[:, joint, :3, :3] = turns(shares).as_matrix()
        found[:, joint, :3, 3] = start[joint, :3, 3] * (1.0 - shares[:, None]) + first[joint, :3, 3] * shares[:, None]
    return found


def centre(body):
    """The point under the person's chest (Spine2) on its floor (its skin's lowest): GarmentCode lays a pattern round
    x = z = 0 over a floor at 0 (at y 0, woman_stair's clothes were laid 1.85 cm over the levels they were cut for)."""
    names = [str(name) for name in body["names"]]
    spine = np.asarray(body["joints"])[names.index("Spine2")][:3, 3]
    return np.array([spine[0], float(np.asarray(body["bind"])[:, 1].min()), spine[2]])


def measured_body(body):
    """The body's own measurements (measure.py: GarmentCode's and the lower leg's), taken with its chest over
    x = z = 0."""
    from tools.characters.garments import measure
    shift = centre(body)
    joints = np.array(body["joints"])
    joints[:, :3, 3] -= shift
    given = (body["bind"] - shift, body["faces"], body["weights"], body["names"], joints)
    return {**measure.measured(*given), **measure.below_knee(*given)}


def cloth_material(surface):
    """Newton's cloth values of a library surface: its recipe's row of data/physics/cloth.json, turned as the people
    cloth stage turns it (score/stages/people_cloth `material_of`) at RESOLUTION_CM's mean edge."""
    from score.stages.people_cloth import material_of
    table = json.loads(CLOTH_TABLE.read_text())["recipes"]
    if surface["recipe"] not in table:
        raise SystemExit(f"{surface['name']}: its recipe {surface['recipe']!r} has no row in {CLOTH_TABLE.name}")
    edge = RESOLUTION_CM / 100.0
    triangle = np.array([[0.0, 0.0, 0.0], [edge, 0.0, 0.0], [0.0, edge, 0.0]])
    return material_of(table[surface["recipe"]], triangle, np.array([[0, 1, 2]]), THICKNESS_M)


def quilt_materials(surface):
    """Newton's cloth values of a quilted recipe's two cloths (`inside/quilting.py`): its row's `layers`, the shell
    carrying the down's weight (the down has no membrane or bending of its own) and the lining alone, each turned as
    `cloth_material` turns a row (the row's own Poisson's ratio). A recipe with no shell, lining and down is refused."""
    from score.stages.people_cloth import material_of
    row = json.loads(CLOTH_TABLE.read_text())["recipes"].get(surface["recipe"], {})
    layers = row.get("layers", {})
    if not {"shell", "lining", "down"} <= set(layers):
        raise SystemExit(f"{surface['name']}: its recipe {surface['recipe']!r} has no shell, lining and down layers")
    edge = RESOLUTION_CM / 100.0
    triangle = np.array([[0.0, 0.0, 0.0], [edge, 0.0, 0.0], [0.0, edge, 0.0]])
    cloths = {"shell": {**layers["shell"], "density": layers["shell"]["density"] + layers["down"]["density"]},
              "lining": layers["lining"]}
    return {name: material_of({**layer, "poisson": row["poisson"]}, triangle, np.array([[0, 1, 2]]), THICKNESS_M)
            for name, layer in cloths.items()}


def fabric_thickness(recipe, table=CLOTH_TABLE):
    """A recipe's fabric thickness (m): its row's measured thickness_m in data/physics/cloth.json (its source in
    thickness_source). A row without a sourced figure, or one out of FABRIC_THICKNESS_RANGE_M, refuses only the
    garment made of it."""
    row = json.loads(pathlib.Path(table).read_text())["recipes"].get(recipe, {})
    thickness, source = row.get("thickness_m"), row.get("thickness_source")
    least, most = FABRIC_THICKNESS_RANGE_M
    if thickness is None or not source:
        raise SystemExit(f"{recipe}: no sourced thickness_m in {pathlib.Path(table).name}")
    if not least <= thickness <= most:
        raise SystemExit(f"{recipe}: thickness_m {thickness} m is outside {least} to {most} m")
    return float(thickness)


def damping_time(recipe, table=CLOTH_TABLE):
    """A recipe's damping time (s): its row's measured damping ratio and damped period of a hanging strip swinging free
    (damping_ratio, damping_period_s, their source in damping_source; data/physics/cloth.json), turned into damping in
    proportion to stiffness matched to that swing (Rayleigh's stiffness-proportional damping, c = a1 k with
    a1 = 2 zeta / omega_n: Chopra, Dynamics of Structures, ch. 11 'Damping in structures', Rayleigh damping), its
    natural frequency omega_n = 2 pi / (period sqrt(1 - zeta^2)). Undamped, c's coat and scarf rims never came to rest
    while she stood still (3.8 and 3.3 mm a frame at their 95th percentile, half their steps reversing; #223 12-19). A
    row without a sourced ratio and period, or a ratio outside 0 to 1, refuses only the garment made of it."""
    row = json.loads(pathlib.Path(table).read_text())["recipes"].get(recipe, {})
    ratio, period, source = row.get("damping_ratio"), row.get("damping_period_s"), row.get("damping_source")
    if ratio is None or period is None or not source:
        raise SystemExit(f"{recipe}: no sourced damping_ratio and damping_period_s in {pathlib.Path(table).name}")
    if not 0.0 < ratio < 1.0 or period <= 0.0:
        raise SystemExit(f"{recipe}: damping_ratio {ratio} or damping_period_s {period} is no underdamped swing")
    natural = 2.0 * np.pi / (period * np.sqrt(1.0 - ratio ** 2))
    return float(2.0 * ratio / natural)


def worn_friction(skin_fibre, table=CLOTH_TABLE):
    """The worn run's friction for a person whose skin is mostly under `skin_fibre`: (cloth on cloth, cloth on skin),
    data/physics/cloth.json's `friction` (each value with its source there): its cloth_on_cloth static, and its skin
    row for the fibre, cloth_on_cloth's where the fibre has none (cotton: none measured in the source)."""
    friction = json.loads(pathlib.Path(table).read_text())["friction"]
    cloth = float(friction["cloth_on_cloth"]["static"])
    row = friction["skin"].get(skin_fibre)
    return cloth, float(row["sliding"]) if isinstance(row, dict) else cloth


def environment(script, env):
    """An environment built by its script (once; the script's own mark)."""
    subprocess.run(["bash", str(script), str(env)], check=True, stdout=subprocess.DEVNULL)


def patterns(outfit, body, out):
    """GarmentCode's patterns and box meshes of the outfit on the body, in `out`/pattern/."""
    folder = out / "pattern"
    folder.mkdir(parents=True, exist_ok=True)
    job = {"garmentcode": str(GARMENT_ENV / "GarmentCode"), "out": str(folder), "measured": measured_body(body),
           "mean": outfit["mean"], "resolution": RESOLUTION_CM,
           "garments": [{"name": garment["name"], "design": garment["design"], "set": garment.get("set", {}),
                         **{key: garment[key] for key in PATTERN_KEYS if key in garment}}
                        for garment in outfit["garments"]]}
    (folder / "job.json").write_text(json.dumps(job, indent=1))
    environment(GARMENT_SCRIPT, GARMENT_ENV)
    subprocess.run([str(GARMENT_ENV / "bin/python"), str(REPO / "tools/characters/garments/inside/pattern.py"),
                    str(folder / "job.json")], check=True)
    return folder


def holds(garment, record, measurements, shift, under=0):
    """The points a garment's sewing draws to a level, as GarmentCode's simulation attaches them while it sews
    (pygarment/meshgen/garment.py `_add_attachment_labels`): a neckline's halves (`right_collar`, `left_collar`) kept
    inside the planes either side of the neck, a centimetre inside it (its neck_w less 2 cm), along x, each plane's
    normal pointing in; for a garment over `under` necklines, each plane that many layers out (two cloth
    thicknesses each: a coat's neckline held on its shirt's planes was pressed into the shirt's)."""
    half = (measurements["neck_w"] - 2.0) / 2.0 / 100.0 + under * 2.0 * THICKNESS_M
    return [{"label": label, "axis": 0, "value": float(shift[0] + side * half), "side": -side}
            for label, side in (("right_collar", -1.0), ("left_collar", 1.0)) if f"label/{label}" in record]


def necklines_under(outfit, garment, records):
    """How many of the outfit's garments with a neckline are laid under `garment` (a smaller `layer_m`)."""
    layer = float(garment.get("layer_m", 0.0))
    return sum(1 for other in outfit["garments"] if float(other.get("layer_m", 0.0)) < layer
               and "label/right_collar" in records[other["name"]])


def neck(body, measurements, shift):
    """The body's points round its neck's base (height less head_l, within 3 cm of it and NECK_REACH_CM round the
    neck's middle): the drape moves the neckline's holds with their mean."""
    points = np.asarray(body["bind"])
    level = shift[1] + (measurements["height"] - measurements["head_l"]) / 100.0
    reach = (measurements["neck_w"] / 2.0 + NECK_REACH_CM) / 100.0
    return np.flatnonzero((np.abs(points[:, 1] - level) < 0.03) & (np.abs(points[:, 0] - shift[0]) < reach)
                          & (np.abs(points[:, 2] - shift[2]) < reach)).tolist()


def belt_job(outfit):
    """The drape's belt (drape.py's job `belt`): the garment it is worn on, its band's place under that waistband's
    top (accessories' own numbers), how far off the skin each garment it holds in may stand there (the garment under
    it one layer, BELT_LAYERS[0] cloth thicknesses; every other garment it is worn over the next: the belt pulls a tee
    worn over the skirt in, owner 2026-11-24), and how near the skin each garment over it (the belt's `covered by`, a
    coat over a belted shirt) may come there: outside the belt (its inside, its strap and the cloth's own thickness
    past the farthest the belted cloth may stand; held in with the shirt, the coat was pulled into it and the two
    tangled, and the belt was laid round the coat, 2026-11-25)."""
    from tools.characters import accessories
    chosen = outfit["accessories"]["belt"]
    under, over = chosen["on"], set(chosen.get("covered by", []))
    limits = {garment["name"]: THICKNESS_M * BELT_LAYERS[garment["name"] != under]
              for garment in outfit["garments"] if garment["name"] not in over}
    least = max(limits.values()) + accessories.CLEAR_M + accessories.BELT_THICK_M + THICKNESS_M
    return {"on": under, "under_top": accessories.UNDER_TOP_M - accessories.CLEAR_M,
            "width": accessories.BELT_M + 2.0 * accessories.CLEAR_M, "reach": accessories.REACH_M,
            "limits": limits, "outside": {name: least for name in over}}


def draped(outfit, body, pattern_folder, out, frames, shoes=None):
    """The outfit sewn, draped and worn over the clip on Newton, through this PC's card queue: drape.npz. With
    library `shoes` fitted (accessories.shoes_worn), the body the cloth meets wears them (`shod.npz`,
    accessories.shod_frames); body.npz is the skin alone either way."""
    from tools.characters import accessories
    clip_end = int(body["clip_start"]) + frames if frames else len(body["frames"])
    np.savez(out / "body.npz", bind=body["bind"], faces=body["faces"], frames=body["frames"][:clip_end],
             clip_start=body["clip_start"])
    met = out / "body.npz"
    if shoes and any("tuck" in made for made in shoes.values()):
        met = out / "shod.npz"
        np.savez(met, bind=body["bind"], faces=body["faces"],
                 frames=accessories.shod_frames(shoes, body, range(clip_end)), clip_start=body["clip_start"])
    shift = centre(body)
    measurements = json.loads((pattern_folder / "measurements.json").read_text())
    records = {garment["name"]: np.load(pattern_folder / garment["name"] / f"{garment['name']}.npz")
               for garment in outfit["garments"]}
    job = dict(DRAPE, body=str(met), neck=neck(body, measurements, shift), garments=[
        {"name": garment["name"], "record": str(pattern_folder / garment["name"] / f"{garment['name']}.npz"),
         "offset": shift.tolist(), "worn": garment.get("worn", []), "layer_m": float(garment.get("layer_m", 0.0)),
         "holds": holds(garment, records[garment["name"]], measurements, shift,
                        necklines_under(outfit, garment, records)),
         "material": cloth_material(garment["surface"])}
        for garment in outfit["garments"]])
    if "belt" in outfit.get("accessories", {}):
        job["belt"] = belt_job(outfit)
    (out / "drape.json").write_text(json.dumps(job, indent=1))
    environment(NEWTON_SCRIPT, NEWTON_ENV)
    subprocess.run(["python3", str(CARD_QUEUE), "run", "--job", "garment-drape", "--card-gb", str(CARD_GB),
                    "--priority", "other", "--", str(NEWTON_ENV / "bin/python"),
                    str(REPO / "tools/characters/garments/inside/drape.py"), str(out / "drape.json"),
                    str(out / "drape.npz")], check=True)
    return out / "drape.npz"


def penetration(drape, thickness_m):
    """Body penetration of each garment over the clip, from the drape's signed distances: the points inside the body
    on the worst frame, the frames with any, the deepest (mm), and the same past the cloth's thickness."""
    found = {}
    for key in [key for key in drape if key.startswith("inside/")]:
        distance = np.asarray(drape[key], dtype=float)
        inside, past = distance < 0.0, distance < -thickness_m
        found[key[len("inside/"):]] = {
            "points": int(distance.shape[1]), "frames": int(distance.shape[0]),
            "most points inside on a frame": int(inside.sum(axis=1).max()),
            "frames with a point inside": int(inside.any(axis=1).sum()),
            "deepest mm": round(float(max(0.0, -distance.min())) * 1000.0, 2),
            "frames with a point past the thickness": int(past.any(axis=1).sum())}
    return found


def seating(drape, body, records):
    """Each garment's seating over the clip (seated.py): its shoulder seams, neckline and the body through it."""
    from tools.characters.garments import seated
    start = int(body["clip_start"])
    found = {}
    for name, record in records.items():
        worn = np.asarray(drape[name])
        found[name] = seated.measured(
            {"record": record, "sewn": drape[f"{name}/sewn"], "worn": worn, "faces": drape[f"{name}/faces"]},
            {"bind": body["bind"], "faces": body["faces"], "frames": body["frames"][start:start + len(worn)]})
        found[name]["faults"] = seated.faults(found[name])
    return found


def layers(drape, body, outfit):
    """Each garment against every garment laid over it (a larger `layer_m`) over the clip (seated.layered): its
    measures and its faults, keyed "<under> under <over>"."""
    from tools.characters.garments import seated
    found = {}
    laid = [(float(garment.get("layer_m", 0.0)), garment["name"]) for garment in outfit["garments"]]
    for under_layer, under in laid:
        for over_layer, over in laid:
            if over_layer <= under_layer:
                continue
            pair = [{"sewn": drape[f"{name}/sewn"], "worn": drape[name], "faces": drape[f"{name}/faces"]}
                    for name in (under, over)]
            found[f"{under} under {over}"] = seated.layered(*pair, body["bind"])
            found[f"{under} under {over}"]["faults"] = seated.layer_faults(under, over, found[f"{under} under {over}"])
    return found


def measures(drape, body, records, out, outfit):
    """measures.json: penetration, seating, layers, and the drape's seconds a clip frame on this card."""
    clip_frames = max(1, len(drape[next(key for key in drape if key.startswith("inside/"))]) - 1)
    found = {"engine": str(drape["engine"]), "penetration": penetration(drape, THICKNESS_M),
             "seating": seating(drape, body, records), "layers": layers(drape, body, outfit),
             "sew seconds": round(float(drape["seconds/sew"]), 1),
             "clip seconds a frame": round(float(drape["seconds/clip"]) / clip_frames, 3),
             "substeps a frame": DRAPE["substeps"], "iterations": DRAPE["iterations"]}
    (out / "measures.json").write_text(json.dumps(found, indent=1))
    return found
