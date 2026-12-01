"""A generated person's own shoes (#223 foundation step 3): the shoe's own TRELLIS.2 model (one left shoe, drawn alone
from his photo) fitted to each of the one-skin body's feet by the library shoe's fit (`../accessories/shoe_model.py`:
the smallest scale that takes the foot, set where the foot stands flattest, its upper stretched where the foot
presses, carried by the skin weights of the foot points nearest it, so it bends with the toes at the ball), never
cloth. The right shoe is the left's mirror.

1. `oriented`: the model laid in the shoe frame shoe_model reads (x towards the toe, y up, z to the wearer's right,
   metres, its sole at nought): its long axis the ground plane's first principal axis, the heel the end whose top
   stands higher (the collar and heel tab over the toe box), scaled to LENGTH_OVER_FOOT of the body's foot.
2. `model_of`: shoe_model.read's dict from a proxy of the model (TRELLIS.2 draws a shoe as one closed solid, so the
   cavity is its inside and the insole its outsole's underside: the foot stands in the sole, its own lowest on the
   floor where the shoe's is). The proxy is the model cut to PROXY_FACES faces (`proxy`): the fit's skin blend is
   points by body points, dense.
3. `worn`: each side fitted on the body's lower legs (`lower_legs`, the fit's dense blend again) and `lifted` onto
   the floor where it was fitted, the drawn model carried to the bind through the weights of the proxy point nearest each of its points; the skin under each
   shoe's top (`hidden`) is left undrawn, and the body the cloth meets wears the shoe's outside (`shoe_model.shell`):
   a trouser hem breaks over the shoe, not through it.
4. `in_body`: the drawn shoe itself, cut to SHOE_BODY_FACES and skinned as drawn, is carried in shod.npz for the
   worn run's collision mesh (`laying.shoes_joined`): the skin moved out under the top alone stood 3 to 6 cm inside the
   drawn boot (#223 garment foundation), so a hem laid lower rested on nothing.

    python -m tools.characters.generated.shoes <body.npz> <shoe glb> <out folder>
    python -m tools.characters.generated.shoes --in-body <out folder>   (step 4 alone, on shoes fitted before)
Writes <out>/shoe_<side>_render.glb (the drawn model at the bind, in the body's frame, stretched as worn),
<out>/shoe_<side>_skin.npz (its points' SKIN_JOINTS joints and shares, `names`: the drawing skins it to the body's
own armature), <out>/shoe_<side>.npz (the proxy: `points` at the bind as worn, `carried` before its stretch, `faces`,
`weights`),
<out>/hidden.npz (`points`: the body's bind points under the shoes' tops), <out>/shod.npz (body.npz with the skin
under the shoes moved out to their outside, and the drawn shoes as `shoe/bind`, `shoe/faces`, `shoe/frames`: both
shoes' points at the bind, their faces, their points at each of the body's frames), <out>/shoes.json.
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy.spatial import cKDTree

from tools.characters.accessories import shoe_model

PROXY_FACES = 20000  # the fit's proxy (its blend is proxy points by lower-leg points, dense)
LENGTH_OVER_FOOT = 1.12  # the model's first length: the fit then scans shoe_model.LENGTHS round it
SCALES_OVER_LENGTH = (1.0, 1.04, 1.08)  # the heights and widths over its length the fit may give a shoe: the
# library's up to 1.3 made the hoodie man's trail shoe a chunky boot (1.24 high, 1.29 wide, 2026-11-30); the foot it
# then leaves out through the walls is skin under the shoe's top, left undrawn (`hidden`)
KNEE_UNDER_M = 0.0  # the lower legs the fit reads: the body's points this far under the knee joints and down
SIDES = ("Left", "Right")
SKIN_JOINTS = 4  # the joints a drawn shoe point is skinned to (the foot's and the toes' at the ball)
SHOE_BODY_FACES = 3000  # each drawn shoe cut to this many faces for the worn run's collision mesh


def oriented(points, length):
    """The rotation and shift (points @ turn.T * scale + shift) laying the model in shoe_model's frame, its length
    `length`: (turn 3 x 3, scale, shift 3)."""
    flat = points[:, [0, 2]] - points[:, [0, 2]].mean(axis=0)
    long_axis = np.linalg.svd(flat, full_matrices=False)[2][0]
    forward = np.array([long_axis[0], 0.0, long_axis[1]])
    along = points @ forward
    share = (along - along.min()) / np.ptp(along)
    if points[share < 0.3, 1].max() < points[share > 0.7, 1].max():  # the higher end is the heel
        forward = -forward
    up = np.array([0.0, 1.0, 0.0])
    turn = np.stack([forward, up, np.cross(forward, up)])
    laid = points @ turn.T
    scale = length / np.ptp(laid[:, 0])
    return turn, scale, -np.array([laid[:, 0].min(), laid[:, 1].min(), laid[:, 2].mean()]) * scale


def proxy(points, faces, count=PROXY_FACES):
    """The model cut down to `count` faces, its points welded: (points, faces)."""
    welded = trimesh.Trimesh(points, faces, process=True)
    cut = welded.simplify_quadric_decimation(face_count=count)
    return np.asarray(cut.vertices, float), np.asarray(cut.faces, np.int64)


def model_of(points, faces):
    """shoe_model.read's dict for a shoe in its frame (no texture places: the drawn model keeps its own), its heel's
    drop levelled, and the steps and floor that levelled it (the drawn model is levelled alike)."""
    steps = np.arange(points[:, 0].min(), points[:, 0].max() + shoe_model.STEP_M, shoe_model.STEP_M)
    floor = shoe_model.insole_heights(shoe_model.largest_sheet(points, faces), steps)
    points = shoe_model.levelled(points, steps, floor)
    upper = shoe_model.largest_sheet(points, faces)
    walled = trimesh.util.concatenate(shoe_model.walls({"points": points, "faces": faces}))
    return {"points": points, "faces": faces, "uv": np.zeros((len(points), 2)),
            "floor": (steps, shoe_model.insole_heights(upper, steps)),
            "collar": (steps, shoe_model.collar_heights(upper, steps)),
            "top": (steps, shoe_model.leaning(shoe_model.top_heights(walled, steps), steps))}, steps, floor


def lower_legs(body):
    """The body cut to its points under the knees (the fit's skin blend is dense): (its dict for shoe_model, their
    numbers in the whole body)."""
    names = [str(name) for name in body["names"]]
    knee = min(np.asarray(body["joints"])[names.index(f"{side}Shin")][1, 3] for side in SIDES)
    kept = np.flatnonzero(np.asarray(body["bind"])[:, 1] < knee - KNEE_UNDER_M)
    number = np.full(len(body["bind"]), -1)
    number[kept] = np.arange(len(kept))
    faces = np.asarray(body["faces"])
    inside = faces[(number[faces] >= 0).all(axis=1)]
    cut = {key: body[key] for key in ("names", "joints", "worlds", "clip_start", "parents")}
    cut.update(bind=np.asarray(body["bind"])[kept], frames=np.asarray(body["frames"])[:, kept],
               weights=np.asarray(body["weights"])[kept], faces=number[inside])
    return cut, kept


def lifted(made, legs, side):
    """The fitted shoe raised till its lowest stands on the floor where it was fitted (the foot's lowest there): the
    fit sets the foot over the model's insole, here its outsole's underside, which a rockered heel takes under the
    floor (a centimetre at the hoodie man's heels, 2026-11-30); the foot it then leaves under the insole is skin under
    the shoe's top, left undrawn. Its bind points and the skin under its top read again: the lift (m)."""
    at = shoe_model.planted(legs, side)
    place = made["place"]
    floor = float(np.asarray(legs["frames"])[at][shoe_model.foot_points(legs, side, 0.25, at), 1].min())
    lift = max(0.0, floor - float(shoe_model.from_model(made["model"]["points"], place["frame"], place)[:, 1].min()))
    place["shift"] = place["shift"] + np.array([0.0, lift, 0.0])
    made["points"] = to_bind(shoe_model.from_model(made["model"]["points"], place["frame"], place), made["weights"],
                             made["fit moves"])
    near = shoe_model.foot_points(legs, side, 0.25, at)
    made["under top"] = near[shoe_model.under_top(made["model"], place, np.asarray(legs["frames"])[at][near])]
    return lift


def to_bind(points, weights, fit_moves):
    """Points where the shoe was fitted taken back to the bind through their skinning there."""
    matrices = np.einsum("pj,jab->pab", weights, fit_moves)
    return np.einsum("pab,pb->pa", np.linalg.inv(matrices), np.c_[points, np.ones(len(points))])[:, :3]


def drawn_at_bind(render, laid, made, side):
    """The drawn model (`laid`: its points in the shoe frame, levelled) placed as the fit placed the proxy, moved as
    the stretch moved the proxy point nearest each point, and taken to the bind through that point's weights: (a
    textured trimesh, its points' weights)."""
    place = made["place"]
    placed = shoe_model.from_model(laid, place["frame"], place)
    proxy_placed = shoe_model.from_model(made["unstretched"], place["frame"], place)
    nearest = cKDTree(proxy_placed).query(placed)[1]
    stretch = shoe_model.from_model(made["model"]["points"], place["frame"], place) - proxy_placed
    weights = made["weights"][nearest]
    found = render.copy()
    found.vertices = to_bind(placed + stretch[nearest], weights, made["fit moves"])
    if side == "Right":  # mirrored: wound back
        found.faces = np.asarray(found.faces)[:, ::-1]
    return found, weights


def strongest(weights, count=SKIN_JOINTS):
    """Each point's `count` heaviest joints and their shares, summing to one: (joints, shares)."""
    joints = np.argsort(-weights, axis=1)[:, :count]
    shares = np.take_along_axis(weights, joints, axis=1)
    return joints.astype(np.int16), (shares / np.maximum(shares.sum(axis=1, keepdims=True), 1e-12)).astype(np.float32)


def worn(body_path, shoe_path, out):
    """The shoes fitted (module docstring) and written to `out`."""
    out.mkdir(parents=True, exist_ok=True)
    body = dict(np.load(body_path))
    legs, kept = lower_legs(body)
    render = trimesh.load(str(shoe_path), force="mesh")
    at = shoe_model.planted(legs, "Left")
    skin = np.asarray(legs["frames"])[at][shoe_model.foot_points(legs, "Left", shoe_model.FIRST_COVER_M, at)]
    foot_length = float(np.ptp(skin @ shoe_model.foot_frame(legs, "Left", at)[1]))
    turn, scale, shift = oriented(np.asarray(render.vertices, float), foot_length * LENGTH_OVER_FOOT)
    laid_render = np.asarray(render.vertices, float) @ turn.T * scale + shift
    proxy_points, proxy_faces = proxy(laid_render, np.asarray(render.faces))
    model, steps, floor = model_of(proxy_points, proxy_faces)
    laid_render = shoe_model.levelled(laid_render, steps, floor)
    grid = shoe_model.cavity(model)
    record, shod = {"foot_length_m": round(foot_length, 4), "proxy_faces": len(proxy_faces)}, dict(body)
    hidden = []
    for side in SIDES:
        scales = np.array(SCALES_OVER_LENGTH)
        made = shoe_model.fitted(legs, side, model, grid, scales, scales)
        made["unstretched"] = model["points"]
        lift = lifted(made, legs, side)
        carried = to_bind(shoe_model.from_model(model["points"], made["place"]["frame"], made["place"]),
                          made["weights"], made["fit moves"])
        name = f"shoe_{side.lower()}"
        drawn, weights = drawn_at_bind(render, laid_render, made, side)
        drawn.export(out / f"{name}_render.glb")
        joints, shares = strongest(weights)
        np.savez(out / f"{name}_skin.npz", points=np.asarray(drawn.vertices, np.float32), joints=joints,
                 shares=shares, names=np.asarray(body["names"]))
        np.savez(out / f"{name}.npz", points=made["points"], carried=carried, faces=made["faces"],
                 weights=made["weights"].astype(np.float32))
        hidden.append(kept[made["under top"]])
        outside = shoe_model.shell(made, legs)
        whole = {"points": kept[outside["points"]], "moves": outside["moves"]}
        shod["frames"] = np.stack([shoe_model.tuck_at(whole, body, frame, points)
                                   for frame, points in enumerate(np.asarray(shod["frames"]))])
        shod["bind"] = np.array(shod["bind"], float)
        shod["bind"][whole["points"]] += whole["moves"]
        record[side] = {"scale": [round(float(value), 3) for value in made["place"]["scale"]], "lift_m": round(lift, 4),
                        "least_clearance_mm": made["least clearance mm"], "under_top": len(made["under top"]),
                        "shell_moved": int(len(whole["points"])),
                        "shell_most_m": round(float(np.linalg.norm(whole["moves"], axis=1).max()), 4)}
        print(side, json.dumps(record[side]), flush=True)
    np.savez(out / "hidden.npz", points=np.asarray(body["bind"])[np.unique(np.concatenate(hidden))])
    shod.update(in_body(out, shod))
    np.savez(out / "shod.npz", **shod)
    (out / "shoes.json").write_text(json.dumps(record, indent=1))
    return record


def skinned(points, joints, shares, worlds, binds):
    """Points at the bind carried to each frame by their joints and shares (linear blend skinning by each joint's
    move from the bind, `worlds` frames x joints x 4 x 4, as the body's frames are): frames x points x 3."""
    moves = worlds @ np.linalg.inv(binds)
    placed = np.c_[points, np.ones(len(points))]
    return np.einsum("pk,fpkab,pb->fpa", shares, moves[:, joints], placed)[..., :3]


def in_body(out, body, count=SHOE_BODY_FACES):
    """The drawn shoes (`out`'s shoe_<side>_render.glb and _skin.npz, written by `worn`) cut to `count` faces each,
    each point skinned as the drawn point nearest it, at `body`'s frames: {"shoe/bind", "shoe/faces", "shoe/frames"}
    (float32 frames; the faces wound as drawn, the right shoe's turned back by `drawn_at_bind`)."""
    binds, faces, frames, first = [], [], [], 0
    for side in SIDES:
        name = f"shoe_{side.lower()}"
        drawn = trimesh.load(out / f"{name}_render.glb", force="mesh")
        points, cut = proxy(np.asarray(drawn.vertices, float), np.asarray(drawn.faces), count)
        skin = np.load(out / f"{name}_skin.npz")
        nearest = cKDTree(np.asarray(skin["points"], float)).query(points)[1]
        frames.append(skinned(points, skin["joints"][nearest], skin["shares"][nearest],
                              np.asarray(body["worlds"], float), np.asarray(body["joints"], float)))
        binds.append(points)
        faces.append(cut + first)
        first += len(points)
    return {"shoe/bind": np.concatenate(binds), "shoe/faces": np.concatenate(faces),
            "shoe/frames": np.concatenate(frames, axis=1).astype(np.float32)}


def body_given_shoes(out):
    """`in_body` added to shoes fitted before (`out`'s shod.npz written again): the drawn shoes' face count."""
    shod = dict(np.load(out / "shod.npz"))
    shod.update(in_body(out, shod))
    np.savez(out / "shod.npz", **shod)
    return len(shod["shoe/faces"])


if __name__ == "__main__":
    if sys.argv[1] == "--in-body":
        print(json.dumps({"shoe faces": body_given_shoes(pathlib.Path(sys.argv[2]))}))
    else:
        print(json.dumps(worn(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]))))
    print("SHOES DONE")
