"""The drawn garments' points inside the skin or inside the garment under them, standing and over the walk (#223
garm69; owner, 2026-12-06: "still some inconsistencys and meshes passing through eachother"). The walk gate counts
the sims' sheets crossing; this counts what is drawn: each garment's drawn model as `sheet_bound draw` moved it.

At each drawn frame (frame 0 the clip's first, standing; the body is the led-in body at the run's frames):
- inside the skin: a drawn point inside the closed skin (ray parity) farther than CONTACT_M from it, but not where its
  closest place is on the feet (inside the shoes, never drawn: blender_worn.body_hidden; the shoes' own drawn
  shells are open, 32 pieces, and tell no inside);
- inside the garment under: a drawn point whose way out along the skin's normal at its closest place meets the
  garment under it past CONTACT_M and within UNDER_REACH_M, at a place over the same skin (its closest skin place
  within SAME_SKIN_M of the point's) and of the same body part as drawn at rest, arms out (`parts_of`: the bones
  of the posed skin nearest the point's drawn rest and the met face's, one limb or the trunk, or a bone and its
  parent). Across the armpit a sleeve's way out meets the tee's trunk beside it, its closest skin the same arm's: garm70's puffer counted
  477 points inside the tee at walk frame 86 (its sleeve's on LeftArm and RightArm, the tee's met on Chest), each 4 mm
  out of its own sheet with the tee's met place 2 mm under the puffer's sheet; and its trunk's side panel's 87
  standing, whose closest skin was the arm's inner side, its way out across to the tee's side panel (the skin read
  must be of the point's own part too). A garment beside on another body part
  counts where the point lies within its cloth (the way out leaves it through the face met): her sleeve hanging
  against her hip, 32 of its points within the jeans' cloth standing. A way out that enters the garment under through
  its outer wall (`outer_walls`, the faces facing off the skin it is drawn at rest on) starts outside it, whatever
  the parts: on her own body (#223 route80) her puffer's left sleeve, 12 to 20 mm off her upper arm's front at walk
  frames 80 to 90, met the tee's side by her armpit 9 to 17 mm out (53 points at frame 86), a tee face her
  LeftShoulder weighs most on, the arm's parent; each point lay 5.7 to 9.8 mm outside the tee's outer wall.
Both must be 0 at every frame: the person route's `inside` step gates on them before the render
(`tools.characters.person.route.inside_faults`). a28's own garments counted 157 tee, 18 jeans under the tee and 318
puffer over the tee standing, 45,153 over its 96 frames (#223 garm70).

    python -m tools.characters.generated.drawn_inside <led_in.npz> <bound folder> <out.json> <name> ... (innermost
        first; <bound folder>/<name>_bound.npz, sheet_bound draw's)

Writes <out.json>: per garment `skin` (points inside the skin a frame) and `under <name>` (points inside that garment
a frame), with the frame it is worst at and where, and prints the gate's line: DRAWN INSIDE 0 or DRAWN INSIDE <n>.
"""
import ctypes
import json
import pathlib
import sys

import numpy as np
import trimesh

from scipy.spatial import cKDTree

from tools.characters.generated import body as generated_body
from tools.characters.generated import layered, surface_carry

LIBC = ctypes.CDLL("libc.so.6")

UNDER_REACH_M = 0.03  # a garment under met this far out along the skin's normal lies over the point
SAME_SKIN_M = 0.01  # ... and over the same skin when its closest skin place is this near the point's
LIMBS = ("LeftShoulder", "RightShoulder", "LeftLeg", "RightLeg")  # the bones each limb hangs from (`limbs_of`)
FEET = ("LeftFoot", "RightFoot", "LeftToeBase", "RightToeBase", "LeftToeEnd", "RightToeEnd")
CONTACT_M = 0.002  # a point this near under the skin or the garment under lies against it, not through it: the drawn
# cloth's two walls, a millimetre apart, pressed on soft flesh (a28's tee at rest: 787 points inside her skin, 630
# within this, the rest one band under the bust; with the skin read by blended normals 2258 of her jeans' points
# counted, 7.5 cm out beside the ankles)
START_M = 0.00005  # the way out starts this far off the point (never meeting its own garment: it is not cast at it)


def skin_places(points, skin, faces):
    """Each point's closest place on the skin, the skin's normal there (its points' normals blended) and the point's
    height over it (negative inside): (places, normals, heights)."""
    places, triangles, shares, _ = generated_body.Surface(skin, faces).closest(points)
    point_normals = np.asarray(trimesh.Trimesh(skin, faces, process=False).vertex_normals)
    normals = np.einsum("pk,pka->pa", shares, point_normals[faces[triangles]])
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-12)
    return places, normals, np.einsum("pa,pa->p", points - places, normals)


def parts_of(rest, posed, weights):
    """Each drawn point's body part: the bone weighing most on the `posed` skin's point nearest its drawn `rest` (the
    skin the garments are drawn at rest on, `layered.pictured_pose`, arms out: an arm's cloth and the trunk's apart)."""
    return np.asarray(weights).argmax(axis=1)[cKDTree(posed).query(rest)[1]]


def limbs_of(names, parents):
    """Each bone's limb: the LIMBS bone it hangs from (itself or an ancestor), or the root for the trunk and head."""
    limbs = np.zeros(len(names), np.int64)
    for bone in range(len(names)):
        at = bone
        while names[at] not in LIMBS and parents[at] != at:
            at = parents[at]
        limbs[bone] = at if names[at] in LIMBS else 0
    return limbs


def same_part(first, second, parents, limbs):
    """Whether bones `first` and `second` (arrays) lie on one body part: one limb (`limbs_of`), or a bone and its
    parent (a shoulder's and the chest's)."""
    return (limbs[first] == limbs[second]) | (parents[first] == second) | (parents[second] == first)


def outer_walls(rest, faces, skin, skin_faces):
    """Which of a drawn garment's `faces` lie on its outer wall: facing off the `skin` it is drawn at rest on (its
    `rest` on the posed skin; its faces turn out of the cloth, each wall's away from the other)."""
    mesh = trimesh.Trimesh(rest, faces, process=False)
    centres = mesh.triangles_center
    places = generated_body.Surface(skin, skin_faces).closest(centres)[0]
    return np.einsum("pa,pa->p", mesh.face_normals, centres - places) > 0.0


def under_garment(points, places, normals, under, under_faces, skin, faces, reach=UNDER_REACH_M,
                  same=SAME_SKIN_M, contact=CONTACT_M, parts=None, outer=None):
    """Which `points` (their closest skin `places` and its `normals`) lie inside the garment `under` (its drawn points
    and faces): their way out meets it past `contact` and within `reach`, over skin within `same` of their own and,
    with `parts` (the points' bones, the under garment's points' bones, the bones' parents and limbs: `parts_of`,
    `limbs_of`, and the bones of the points' closest skin), on the same body part as the met face's first corner and
    as the skin read (`same_part`), or within its cloth (the way out leaves it through the face met: its faces turn
    out of the cloth, each wall's away from the other). With `outer` (the under garment's faces on its outer wall,
    `outer_walls`) a way out met by an outer wall facing it enters the cloth from outside: never inside it."""
    mesh = trimesh.Trimesh(under, under_faces, process=False)
    hits, rays, met = mesh.ray.intersects_location(points + normals * START_M, normals, multiple_hits=False)
    inside = np.zeros(len(points), bool)
    way = np.einsum("pa,pa->p", hits - points[rays], normals[rays])
    near = (way > contact) & (way < reach)
    if parts is not None:
        point_parts, under_parts, parents, limbs, skin_parts = parts
        through = np.einsum("pa,pa->p", mesh.face_normals[met], normals[rays]) > 0.0
        covered = (same_part(point_parts[rays], skin_parts[rays], parents, limbs)
                   & same_part(point_parts[rays], under_parts[under_faces[met, 0]], parents, limbs))
        near &= covered | through
    if outer is not None:
        near &= ~(outer[met] & (np.einsum("pa,pa->p", mesh.face_normals[met], normals[rays]) < 0.0))
    hits, rays = hits[near], rays[near]
    if len(rays):
        hit_places = skin_places(hits, skin, faces)[0]
        inside[rays[np.linalg.norm(hit_places - places[rays], axis=1) < same]] = True
    return inside


def hidden_faces(weights, names, faces):
    """The skin's faces inside the shoes, never drawn: each point weighted mostly (mannequin.HEAD_SHARE) to the feet."""
    return surface_carry.skin_on(weights, names, FEET)[faces].all(axis=1)


def inside_body(points, skin, faces, hidden, contact=CONTACT_M):
    """Which `points` lie inside the skin (closed: ray parity) where it is drawn (their closest place on none of the
    `hidden` faces) and farther than `contact` from it. Read by the sign along the blended normals at the closest place instead, a28's jeans' hems 7.5 cm
    out beside the ankle counted 2258 points inside: at an edge or a corner those normals point either way."""
    inside = trimesh.Trimesh(skin, faces, process=False).contains(points)
    _, triangles, _, distance = generated_body.Surface(skin, faces).closest(points[inside])
    inside[np.flatnonzero(inside)[hidden[triangles] | (distance <= contact)]] = False
    return inside


def frame_counts(drawn, faces_of, skin, faces, hidden, names, parts=None, walls=None):
    """One frame's counts: {name: {"skin": points inside the skin, "under <name>": points inside each one under it}},
    and the places of the points counted (for where they are); with `parts` ({name: its points' bones}, "parents"
    and "limbs": the bones' parents and limbs, "skin": each skin point's bone) a garment under on another body part counts only where passed
    through; with `walls` ({name: its faces on its outer wall}) never where the way out enters it from outside."""
    counts, where = {}, []
    for number, name in enumerate(names):
        places, normals, _ = skin_places(drawn[name], skin, faces)
        skin_parts = None if parts is None else parts["skin"][cKDTree(skin).query(places)[1]]
        inside = inside_body(drawn[name], skin, faces, hidden)
        record = {"skin": int(inside.sum())}
        where.append(drawn[name][inside])
        for under in names[:number]:
            pair = None if parts is None else (parts[name], parts[under], parts["parents"], parts["limbs"],
                                               skin_parts)
            inside = under_garment(drawn[name], places, normals, drawn[under], faces_of[under], skin, faces,
                                   parts=pair, outer=None if walls is None else walls[under])
            record[f"under {under}"] = int(inside.sum())
            where.append(drawn[name][inside])
        counts[name] = record
    return counts, np.concatenate(where)


def drawn_inside(body_path, bound, out_path, names, share=None):
    """`drawn_inside` (module docstring): every drawn frame's counts written to `out_path`; the total returned. Under
    SCORE_SHARE="k/n" (`sheet_bound.shared_frames`) only frames k, k+n, ... are counted, into <out_path's stem>_part<k>
    beside it, for `joined` (the person route's inside step: one pod took 48 minutes on c's 299-frame walk)."""
    from tools.characters.generated.sheet_bound import shared_frames
    body = np.load(body_path)
    garments = {name: np.load(pathlib.Path(bound) / f"{name}_bound.npz") for name in names}
    faces_of = {name: np.asarray(garment["faces"]) for name, garment in garments.items()}
    # read once: an npz key reads its whole array, every frame (a's 299-frame walk read 2.6 GB a frame, 7 s each, and grew to 40 GB)
    frames_of = {name: garment["frames"] for name, garment in garments.items()}
    numbers, part = shared_frames(len(frames_of[names[0]]), share)
    skins = body["frames"]
    start, skin_faces = int(body["clip_start"]), np.asarray(body["faces"])
    hidden = hidden_faces(np.asarray(body["weights"], float), [str(bone) for bone in body["names"]], skin_faces)
    posed = layered.pictured_pose(body)[0]
    parts = {name: parts_of(np.asarray(garment["rest"], float), posed, body["weights"])
             for name, garment in garments.items()}
    parts["parents"] = np.where(np.asarray(body["parents"]) < 0, np.arange(len(body["parents"])), body["parents"])
    parts["limbs"] = limbs_of([str(bone) for bone in body["names"]], parts["parents"])
    parts["skin"] = np.asarray(body["weights"]).argmax(axis=1)
    walls = {name: outer_walls(np.asarray(garment["rest"], float), faces_of[name], posed, skin_faces)
             for name, garment in garments.items()}
    found = {name: {} for name in names}
    worst = {}
    for frame in numbers:
        skin = np.asarray(skins[min(start + frame, len(skins) - 1)], float)
        drawn = {name: np.asarray(frames_of[name][frame], float) for name in garments}
        counts, where = frame_counts(drawn, faces_of, skin, skin_faces, hidden, names, parts, walls)
        LIBC.malloc_trim(0)  # each frame's freed rays and trees handed back: kept, a's walk grew 60 MB a frame
        for name, record in counts.items():
            for key, value in record.items():
                found[name].setdefault(key, []).append(value)
        if len(where) and len(where) > worst.get("points", 0):
            worst = {"frame": frame, "points": len(where),
                     "at_m_p10_p50_p90": np.round(np.percentile(where, [10, 50, 90], axis=0), 3).tolist()}
    out_path = pathlib.Path(out_path)
    if part is not None:
        out_path = out_path.with_name(f"{out_path.stem}_part{part}{out_path.suffix}")
    return summed(found, worst, numbers, out_path)


def summed(found, worst, numbers, out_path):
    """The counts `found` ({garment: {key: a count a frame of `numbers`}}) written to `out_path` with each one's
    standing (frame 0's, when counted) and most, the `worst` frame and the total, the gate's line printed; the total
    returned."""
    total = sum(sum(values) for record in found.values() for values in record.values())
    first = numbers.index(0) if 0 in numbers else None
    record = {"numbers": list(numbers), "garments": found,
              "standing": {name: {key: values[first] for key, values in kinds.items()}
                           for name, kinds in found.items()} if first is not None else {},
              "most": {name: {key: max(values) for key, values in kinds.items()} for name, kinds in found.items()},
              "worst": worst, "total": int(total)}
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out_path).write_text(json.dumps(record))
    print(json.dumps({"standing": record["standing"], "most": record["most"], "worst": worst}), flush=True)
    print(f"DRAWN INSIDE {total}", flush=True)
    return total


def joined(out_path, parts):
    """<out_path> from its `parts` shares' part files (`drawn_inside` under SCORE_SHARE): every frame's counts in run
    order, the worst frame of all; refused unless the parts hold every frame once; the parts removed."""
    out_path = pathlib.Path(out_path)
    paths = [out_path.with_name(f"{out_path.stem}_part{part}{out_path.suffix}") for part in range(parts)]
    pieces = [json.loads(path.read_text()) for path in paths]
    numbers = [number for piece in pieces for number in piece["numbers"]]
    order = np.argsort(numbers, kind="stable")
    if sorted(numbers) != list(range(len(numbers))):
        raise SystemExit(f"inside: the parts' frames are not every frame once: {sorted(numbers)[:20]}")
    found = {}
    for name in pieces[0]["garments"]:
        found[name] = {key: [[value for piece in pieces for value in piece["garments"][name][key]][index]
                             for index in order] for key in pieces[0]["garments"][name]}
    worsts = [piece["worst"] for piece in pieces if piece["worst"]]
    worst = max(worsts, key=lambda each: each["points"]) if worsts else {}
    total = summed(found, worst, sorted(numbers), out_path)
    for path in paths:
        path.unlink()
    return total


def main():
    given = sys.argv[1:]
    if len(given) < 4:
        raise SystemExit(__doc__)
    drawn_inside(given[0], given[1], given[2], given[3:])


if __name__ == "__main__":
    main()
