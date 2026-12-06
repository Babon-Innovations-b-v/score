"""A garment model carried from the body it was placed on onto another body by the two bodies' surfaces (#223 garm69).

a28's garments (TRELLIS.2 models) were placed and fitted on a borrowed 1.78 m library body; the person's own body
stands 1.68 m in her own shape. Carried by the joints (dress65's `sheet_bound carry`: each point moved by its nearest
skin's bone weights between two skeletons), the cloth folded wherever two bones' moves met, drawn as dark scratches on
the tee's chest and torn bits at the hems. Here each garment point keeps its place on the skin instead:

1. The correspondence (`registered`): both bodies are body.py's SOMA skins, but each was refined on its own (their
   head bands split differently) and written in its own point order, so no point is shared by number. The second
   body's skin is laid onto the first's surface: first by its joints (each joint's pictured pose on the second body to
   the first's), then by REGISTER_STEPS rounds of closest places on the first surface (only where the faces agree,
   AGREE, within the step's reach) under a move kept smooth over the second skin's own mesh (its graph Laplacian
   squared, the step's stiffness), from stiff to loose. The result is the second body's SOMA skin, point for point,
   lying on the first body: a SOMA fit to the library body.
2. Each skin point's turn from that laid skin to the second body's own (`surface_turns`: the best rotation of its ring
   of neighbours, Kabsch).
3. Each garment point (`carried`) is placed again by the skin points round it: each skin point j near it puts it at
   its own place on the second body plus its offset from j's laid place, turned by j's turn; the places are blended
   by each skin point's area and a smooth fall off over SPREAD_M past the nearest (zero at three spreads), so a point
   keeps its height off the skin and its place along it, and nothing folds where two limbs' moves meet (the blend is
   smooth across them). The head's skin carries nothing (the tee's throat took the neck's refined points' turn).

    python -m tools.characters.generated.surface_carry <glb> <matrix npz> <from body npz> <to body npz> <out glb>

<glb> placed on the <from body> by <matrix npz> (`-`: placed already); both body npz are shod.npz-like (bind, faces,
weights, names, joints), read in the pictured pose (layered.pictured_pose) the garment models were made on. Writes
<out glb> in the second body's frame (its paint and UV kept; identity places it) and <out>.json: the registration's
closeness (mm p50, p95), the moves' median and 95th centile, the folded triangles (`folded`) and the points inside
the skin (`inside_skin`), on the first body as placed and on the second as carried.
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

from tools.characters.generated import body as generated_body
from tools.characters.generated import layered, mannequin, worn
from tools.characters.maker import prop_rig

# (smoothing length m, reach m) a step, long to short, REGISTER_ROUNDS rounds each: the move is held smooth over the
# step's length (the cotangent bi-Laplacian over the lumped mass, weighed by the length to the fourth against the
# closest places' pull by area, so the refined neck's small faces weigh as their area does).
REGISTER_STEPS = ((0.16, 0.10), (0.12, 0.08), (0.08, 0.06), (0.06, 0.04), (0.04, 0.03), (0.03, 0.02), (0.02, 0.015))
REGISTER_ROUNDS = 5
AGREE = 0.5  # a laid skin point takes a closest place only where its normal and the face's agree this much
SPREAD_M = 0.01  # a garment point's carrying skin points fall off over this past its nearest (zero at three spreads),
FAR_SHARES = (0.5, 0.25)  # ... or over this share of its way to the nearest when more, outside the skin and inside it:
# a point far off the skin is carried by a wide patch of it, smoothly (measured on a's three garments, 2026-12-06: at
# one centimetre throughout her tee's points drawn 4 cm inside her shoulder turned 115 faces over and her puffer's
# collar 216; at these 65 and 3, her jeans 5; wider outside, her jeans' wide legs took the shins' and feet's turns
# together and stretched 1.4 times at the hems)
NEAR = 400  # ... read among this many nearest skin points (the share cut short by it is reported, `cut_short`)
CHUNK = 5000  # garment points carried at a time (memory: NEAR x 12 numbers each)


def skin_of(body):
    """A body npz's skin in the pictured pose: (points, faces, posed joints, bone names, weights)."""
    points, posed = layered.pictured_pose(body)
    return (points, np.asarray(body["faces"]), posed, [str(bone) for bone in body["names"]],
            np.asarray(body["weights"], float))


HEAD = ("Head", "HeadEnd")  # the head's skin is never registered (the library's head is another, larger head)
ENDS = HEAD + ("LeftFoot", "RightFoot", "LeftToeBase", "RightToeBase", "LeftToeEnd", "RightToeEnd")  # ... and with
# the feet carries no garment: a hem over the shoe rides the shin, never the foot's own turn (a's jeans' hems turned 44
# faces over with the feet in, 4 without). The hands carry: without them her puffer's cuffs, past her wrists, turned
# 27 faces over against 3.


def skin_on(weights, names, bones):
    """The skin points weighted at least mannequin.HEAD_SHARE to the `bones` together."""
    return weights[:, [names.index(bone) for bone in bones if bone in names]].sum(axis=1) >= mannequin.HEAD_SHARE


# The skin's parts by each point's strongest bone; a garment point is carried only by its nearest skin point's part
# and the trunk (`apart`): never by the other leg, which lies near in space but far over the skin (both blended, a's
# jeans' inner legs took the other leg's move, her stance 5 cm wider, and stretched five times at the shins). The arms
# stay with the trunk: kept apart there, a sleeve's points switched whole between the two at the armpit and tore (a's
# tee 875 faces turned over against 65).
LEGS = (("LeftLeg", "LeftShin", "LeftFoot", "LeftToeBase", "LeftToeEnd"),
        ("RightLeg", "RightShin", "RightFoot", "RightToeBase", "RightToeEnd"))


def parts_of(weights, names):
    """Each skin point's part by its strongest bone: 0 the trunk, arms and head, 1 the left leg, 2 the right."""
    part_of_bone = {bone: number + 1 for number, bones in enumerate(LEGS) for bone in bones}
    return np.array([part_of_bone.get(names[bone], 0) for bone in weights.argmax(axis=1)])


def apart(nearest, other):
    """Whether a skin point of part `other` may not carry a garment point whose nearest skin point is of `nearest`."""
    return (nearest > 0) & (other > 0) & (nearest != other)


def point_normals(points, faces):
    """Each point's normal (the faces' round it, by area)."""
    return np.asarray(trimesh.Trimesh(points, faces, process=False).vertex_normals)


def registered(start, faces, target, target_faces, free, steps=REGISTER_STEPS, rounds=REGISTER_ROUNDS, agree=AGREE):
    """The skin (`start`, `faces`) laid onto the `target` surface: each round every point but the `free` ones is drawn
    to its closest place there (only on a face its normal agrees with by `agree`, within the step's reach), by its
    area, under a move kept smooth over the step's length (the cotangent bi-Laplacian on `start` over its lumped mass,
    times the length to the fourth). The laid points."""
    surface = generated_body.Surface(target, target_faces)
    laplacian, mass = prop_rig.cotangent_laplacian(np.asarray(start, float), faces)
    smooth = (laplacian @ sparse.diags(1.0 / mass) @ laplacian).tocsc()
    laid = np.asarray(start, float).copy()
    for length, reach in steps:
        for _ in range(rounds):
            places, triangles, _, distance = surface.closest(laid)
            facing = np.einsum("ij,ij->i", point_normals(laid, faces), surface.normals[triangles])
            weight = mass * ((distance < reach) & (facing > agree) & ~free)
            solve = splu((sparse.diags(weight) + length ** 4 * smooth).tocsc())
            pull = weight[:, None] * (places - laid)
            laid = laid + np.column_stack([solve.solve(np.ascontiguousarray(pull[:, axis])) for axis in range(3)])
    return laid


def ring_pairs(faces):
    """Each mesh edge both ways round: (from, to) point ids."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    return np.concatenate([edges, edges[:, ::-1]])


def surface_turns(laid, placed, faces):
    """Each point's turn (3 x 3) taking its ring of neighbours' offsets on the `laid` skin onto the same ring's on
    the `placed` skin (Kabsch: the rotation of their cross-covariance, never a mirror)."""
    first, second = ring_pairs(faces).T
    before, after = laid[second] - laid[first], placed[second] - placed[first]
    covariance = np.zeros((len(laid), 3, 3))
    np.add.at(covariance, first, np.einsum("pa,pb->pab", after, before))
    left, _, right = np.linalg.svd(covariance)
    sign = np.sign(np.linalg.det(left @ right))
    left[:, :, 2] *= sign[:, None]
    return left @ right


def point_areas(points, faces):
    """Each point's share of the area round it (a third of each face it is on)."""
    area = np.linalg.norm(np.cross(points[faces[:, 1]] - points[faces[:, 0]],
                                   points[faces[:, 2]] - points[faces[:, 0]]), axis=1) / 6.0
    shares = np.zeros(len(points))
    np.add.at(shares, faces.ravel(), np.repeat(area, 3))
    return shares


def carried(points, laid, normals, placed, turns, areas, parts, spread=SPREAD_M, near=NEAR, chunk=CHUNK,
            shares=FAR_SHARES):
    """`points` lying over the `laid` skin placed over the `placed` skin (one point order): each by the skin points
    round it, blended by `areas` and a smooth fall off (1 - (past / 3 reach)^2)^3 over how much further each is than the
    nearest, the reach `spread` or the point's way to the nearest times its share in `shares` (outside the laid skin,
    by its nearest's `normals`, or inside), the other leg's `parts` left out (`apart`): the point is laid at the blend
    of their placed places plus its offset from the blend of their laid places, turned by the blend of their turns.
    (The placed points, the share whose `near` nearest ran out before the fall off did.)"""
    tree = cKDTree(laid)
    out, short = np.zeros_like(points), 0
    for begin in range(0, len(points), chunk):
        part = points[begin:begin + chunk]
        distance, index = tree.query(part, k=min(near, len(laid)), workers=-1)
        outside = np.einsum("pa,pa->p", part - laid[index[:, 0]], normals[index[:, 0]]) > 0
        reach = np.maximum(spread, np.where(outside, shares[0], shares[1]) * distance[:, 0])[:, None]
        past = (distance - distance[:, :1]) / (3.0 * reach)
        fall = np.clip(1.0 - past ** 2, 0.0, None) ** 3 * areas[index] * ~apart(parts[index[:, :1]], parts[index])
        short += int((past[:, -1] < 1.0).sum())
        share = fall / fall.sum(axis=1, keepdims=True)
        foot = np.einsum("pk,pka->pa", share, laid[index])
        turn = np.linalg.svd(np.einsum("pk,pkab->pab", share, turns[index]))
        turn = turn[0] @ turn[2]
        out[begin:begin + chunk] = (np.einsum("pk,pka->pa", share, placed[index])
                                    + np.einsum("pab,pb->pa", turn, part - foot))
    return out, short / max(len(points), 1)


def folded(before, after, faces):
    """The faces turned over from `before` to `after` (their normals more than square apart)."""
    def normals(points):
        return np.cross(points[faces[:, 1]] - points[faces[:, 0]], points[faces[:, 2]] - points[faces[:, 0]])
    first, second = normals(before), normals(after)
    real = np.linalg.norm(first, axis=1) > 1e-12
    return int((real & (np.einsum("ij,ij->i", first, second) < 0)).sum())


def inside_skin(points, skin, faces):
    """How many `points` lie inside the skin (`skin`, `faces`: closed): behind its closest place along the points'
    normals blended there."""
    surface = generated_body.Surface(skin, faces)
    places, triangles, shares, _ = surface.closest(points)
    normals = np.einsum("pk,pka->pa", shares, point_normals(skin, faces)[faces[triangles]])
    return int((np.einsum("ij,ij->i", points - places, normals) < 0).sum())


def body_carried(glb, matrix, from_path, to_path, out):
    """`surface_carry` (module docstring): the model placed on the `from_path` body carried onto the `to_path` body,
    written in that body's frame as a glb (its paint and UV kept) beside its record."""
    from_skin, from_faces, from_posed, names, _ = skin_of(np.load(from_path))
    to_body = np.load(to_path)
    to_skin, to_faces, to_posed, to_names, to_weights = skin_of(to_body)
    order = [to_names.index(bone) for bone in names]
    start = worn.skinned(to_skin, to_weights[:, order], to_posed[order], from_posed)
    laid = registered(start, to_faces, from_skin, from_faces, skin_on(to_weights, to_names, HEAD))
    carrying = ~skin_on(to_weights, to_names, ENDS)
    closeness = generated_body.Surface(from_skin, from_faces).closest(laid[carrying])[3]
    kept = np.flatnonzero(carrying)
    turns = surface_turns(laid, to_skin, to_faces)[kept]
    mesh = trimesh.load(glb, force="mesh", process=False)
    if matrix != "-":
        mesh.apply_transform(np.load(matrix)["matrix"])
    points = np.asarray(mesh.vertices, float)
    moved, short = carried(points, laid[kept], point_normals(laid, to_faces)[kept], to_skin[kept], turns,
                           point_areas(to_skin, to_faces)[kept], parts_of(to_weights, to_names)[kept])
    faces = np.asarray(mesh.faces)
    way = np.linalg.norm(moved - points, axis=1)
    found = {"registered_mm_p50_p95": [round(float(np.percentile(closeness, q)) * 1000, 2) for q in (50, 95)],
             "moved_mm_p50_p95": [round(float(np.percentile(way, q)) * 1000, 1) for q in (50, 95)],
             "cut_short": round(short, 4), "points": len(points), "faces": len(faces),
             "folded": folded(points, moved, faces),
             "inside_skin": {"placed": inside_skin(points, from_skin, from_faces),
                             "carried": inside_skin(moved, to_skin, to_faces)}}
    mesh.vertices = moved
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(out)
    out.with_suffix(".json").write_text(json.dumps(found, indent=1))
    print(json.dumps(found), flush=True)
    return found


def main():
    given = sys.argv[1:]
    if len(given) != 5:
        raise SystemExit(__doc__)
    body_carried(*given)


if __name__ == "__main__":
    main()
