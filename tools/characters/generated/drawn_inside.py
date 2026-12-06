"""The drawn garments' points inside the skin or inside the garment under them, standing and over the walk (#223
garm69; owner, 2026-12-06: "still some inconsistencys and meshes passing through eachother"). The walk gate counts
the sims' sheets crossing; this counts what is drawn: each garment's drawn model as `sheet_bound draw` moved it.

At each drawn frame (frame 0 the clip's first, standing; the body is the led-in body at the run's frames):
- inside the skin: a drawn point inside the closed skin (ray parity) farther than CONTACT_M from it, but not where its
  closest place is on the feet (inside the shoes, never drawn: blender_worn.body_hidden; the shoes' own drawn
  shells are open, 32 pieces, and tell no inside);
- inside the garment under: a drawn point whose way out along the skin's normal at its closest place meets the
  garment under it past CONTACT_M and within UNDER_REACH_M, at a place over the same skin (its closest skin place
  within SAME_SKIN_M of the point's: an inner sleeve's way out meets the tee on the trunk across the armpit, which is
  not under it).
Both must be 0 at every frame: the person route's `inside` step gates on them before the render
(`tools.characters.person.route.inside_faults`). a28's own garments counted 157 tee, 18 jeans under the tee and 318
puffer over the tee standing, 45,153 over its 96 frames (#223 garm70).

    python -m tools.characters.generated.drawn_inside <led_in.npz> <bound folder> <out.json> <name> ... (innermost
        first; <bound folder>/<name>_bound.npz, sheet_bound draw's)

Writes <out.json>: per garment `skin` (points inside the skin a frame) and `under <name>` (points inside that garment
a frame), with the frame it is worst at and where, and prints the gate's line: DRAWN INSIDE 0 or DRAWN INSIDE <n>.
"""
import json
import pathlib
import sys

import numpy as np
import trimesh

from tools.characters.generated import body as generated_body
from tools.characters.generated import surface_carry

UNDER_REACH_M = 0.03  # a garment under met this far out along the skin's normal lies over the point
SAME_SKIN_M = 0.01  # ... and over the same skin when its closest skin place is this near the point's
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


def under_garment(points, places, normals, under, under_faces, skin, faces, reach=UNDER_REACH_M,
                  same=SAME_SKIN_M, contact=CONTACT_M):
    """Which `points` (their closest skin `places` and its `normals`) lie inside the garment `under` (its drawn points
    and faces): their way out meets it past `contact` and within `reach`, over skin within `same` of their own."""
    mesh = trimesh.Trimesh(under, under_faces, process=False)
    hits, rays, _ = mesh.ray.intersects_location(points + normals * START_M, normals, multiple_hits=False)
    inside = np.zeros(len(points), bool)
    way = np.einsum("pa,pa->p", hits - points[rays], normals[rays])
    near = (way > contact) & (way < reach)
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


def frame_counts(drawn, faces_of, skin, faces, hidden, names):
    """One frame's counts: {name: {"skin": points inside the skin, "under <name>": points inside each one under it}},
    and the places of the points counted (for where they are)."""
    counts, where = {}, []
    for number, name in enumerate(names):
        places, normals, _ = skin_places(drawn[name], skin, faces)
        inside = inside_body(drawn[name], skin, faces, hidden)
        record = {"skin": int(inside.sum())}
        where.append(drawn[name][inside])
        for under in names[:number]:
            inside = under_garment(drawn[name], places, normals, drawn[under], faces_of[under], skin, faces)
            record[f"under {under}"] = int(inside.sum())
            where.append(drawn[name][inside])
        counts[name] = record
    return counts, np.concatenate(where)


def drawn_inside(body_path, bound, out_path, names):
    """`drawn_inside` (module docstring): every drawn frame's counts written to `out_path`; the total returned."""
    body = np.load(body_path)
    garments = {name: np.load(pathlib.Path(bound) / f"{name}_bound.npz") for name in names}
    faces_of = {name: np.asarray(garment["faces"]) for name, garment in garments.items()}
    frames = len(garments[names[0]]["frames"])
    start, skin_faces = int(body["clip_start"]), np.asarray(body["faces"])
    hidden = hidden_faces(np.asarray(body["weights"], float), [str(bone) for bone in body["names"]], skin_faces)
    found = {name: {} for name in names}
    worst = {}
    for frame in range(frames):
        skin = np.asarray(body["frames"][min(start + frame, len(body["frames"]) - 1)], float)
        drawn = {name: np.asarray(garment["frames"][frame], float) for name, garment in garments.items()}
        counts, where = frame_counts(drawn, faces_of, skin, skin_faces, hidden, names)
        for name, record in counts.items():
            for key, value in record.items():
                found[name].setdefault(key, []).append(value)
        if len(where) and len(where) > worst.get("points", 0):
            worst = {"frame": frame, "points": len(where),
                     "at_m_p10_p50_p90": np.round(np.percentile(where, [10, 50, 90], axis=0), 3).tolist()}
    total = sum(sum(values) for record in found.values() for values in record.values())
    record = {"garments": found, "standing": {name: {key: values[0] for key, values in found[name].items()}
                                              for name in names},
              "most": {name: {key: max(values) for key, values in found[name].items()} for name in names},
              "worst": worst, "total": int(total)}
    pathlib.Path(out_path).write_text(json.dumps(record))
    print(json.dumps({"standing": record["standing"], "most": record["most"], "worst": worst}), flush=True)
    print(f"DRAWN INSIDE {total}", flush=True)
    return total


def main():
    given = sys.argv[1:]
    if len(given) < 4:
        raise SystemExit(__doc__)
    drawn_inside(given[0], given[1], given[2], given[3:])


if __name__ == "__main__":
    main()
