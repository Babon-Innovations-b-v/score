"""A generated person's ready-made garments worn as cloth (#223 foundation step 2e): each garment's own TRELLIS.2 model,
as placed on the full-person model (foundation step 2: complete, fitted, its pockets, flaps, buttons, collar and hood
in the model), carried onto the one-skin body (`body.py`) and simulated whole in Newton, its full-detail model drawn
bound to the cloth. No pattern is sewn: the worn shape is the garment.

1. `carried`: the placed model in the body's frame by the similarity body.py's stand applies to the full-person model
   (step 2b's target.py found it from the model's own points before and after: a residual of 4e-14 m).
2. `sim_mesh`: one layer of cloth from the model's shell. TRELLIS.2 draws a garment as a thin solid, two walls 2 to 5 mm
   apart; the outer wall is the faces whose normal looks the way the body's skin there does (the skin's normal at
   the nearest skin point, so a wall inside the body is still judged by the skin's side), that judgement averaged over
   neighbouring faces (`smoothed_facing`: a near-edge-on face at a hem's turn or a flap's edge flips either way alone),
   cleaned to one manifold mesh and remeshed even (`cloth_mesh.cleaned`, `cloth_mesh.remeshed`), its faces wound to
   look out (`outward`). Its open rims are the hem, the cuffs, the front opening and the hood's edge.
3. `unposed`: a sleeve the model holds at another angle than the body's arm (the hoodie's own picture holds its
   arms lower than the person's) is carried onto the arm as skinning carries it: the arm's turn at the shoulder that
   sets the body's arm inside the sleeve is found, the garment takes the posed body's weights and is moved back to
   the bind, and where TRELLIS.2 fused a sleeve to the trunk's side the faces that move stretches are cut.
   `sleeves_to_wrists`: each sleeve shortened along its arm to end SLEEVE_PAST_M past the wrist (the body's SOMA arm
   is some 11 cm shorter than the full-person model's: the jacket's cuffs covered half the hand).
4. `cleared`: every point the body stands within `clear` of (or through) moved out along the skin's normal to it,
   the moves spread over the mesh (`spread`) so the cloth is pushed out as a whole and keeps its folds.
5. `layered`: the inner garment kept under the outer one, both read along the skin's normals: each inner point under
   the outer cloth on its ray (or within `gap` of it) is lowered `gap` under it, never nearer the skin than `clear`
   (where there is no room the outer cloth is lifted instead); one standing clear over it (a hood out over the
   jacket's back) is kept over it.
   `hidden_kept`: the inner garment's faces still through the outer one where it covers them (the hoodie's sleeves
   fused to its sides under the arms) and its sleeve ends past the outer cuffs (hidden in the photo) are cut.
6. The render model is bound to its sim mesh as carried (step 2), so every later move (the fit, the run) carries its
   full detail and paint (Blender's surface deform, `blender_worn.py`).

    python -m tools.characters.generated.worn fit <body.npz> <out folder> <name>=<placed glb>=<matrix npz> ...
        (innermost first): <out>/<name>_render.glb (the model in the body's frame), <out>/<name>_sim0.npz (the sim
        mesh as made), <out>/<name>_carried.npz (as carried, on the cloth's own points and faces: the render model's
        binding), <out>/<name>_sim.npz (fitted: the run's start and rest, and `over`, its points lying out over the
        garment worn over it: a hood), <out>/fit.json.
    python -m tools.characters.generated.worn job <body.npz> <fit folder> <job.json> <name>=<cloth.json row> ...
        [--frames n]: the Newton job (tools/characters/garments/inside/worn.py), the cloth values the rows' own
        (`people_cloth.material_of`), the solver's and contact's the garments drape's (`garments.DRAPE`).
    python -m tools.characters.generated.worn draw <body.npz> <body.json> <fit folder> <run.npz> <out folder>
        <name>=<photo>=<photo mask>=<fabric folder>=<sheen> ...: blender_worn.py's folder (worn.json, frames.npz, each
        model and its paint toned to the photo garment).
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from scipy.sparse import coo_matrix, diags
from scipy.spatial import cKDTree

from tools.characters.generated import cloth_mesh

FACING_LEAST = 0.0  # an averaged facing above this is the outer wall
FACING_ROUNDS = 6  # rounds the facing is averaged over neighbouring faces
MAIN_LEAST_M2 = 0.05  # a sim mesh piece under this is a detail riding the cloth, not cloth of its own
THIN_FACES = 40000  # the outer wall's faces before remeshing (some 8 mm edges, under the sim mesh's)
ORIENT_ROUNDS = 20
SLIVER_EDGE_M = 0.002  # an edge this short in the thinned wall is collapsed before remeshing
TETHER_M = {"jacket": 0.03, "hoodie": 0.015}  # the most a point may leave its skinned place (at 5 and 3 cm the jacket hung
# 3.3 cm off its place on the median and sagged through the hoodie at 1500 points, 2026-11-30;
# the hoodie has the jacket's room round it only)
TETHER_LEAST_M = 0.015  # and the least, at the yoke: no point is pinned
YOKE_BONES = ("Spine2", "Chest", "Neck1", "Neck2", "LeftShoulder", "RightShoulder")
YOKE_UNDER_M = 0.06  # the yoke: trunk-weighted cloth over this far under the shoulder joints
SETTLE_SECONDS = 1.0  # the cloth hangs this long on the still body at its bind before it turns
EDGE_M = 0.012  # the sim mesh's edge (the brief's 1 to 1.5 cm)
POSE_OUT_DEG = tuple(np.arange(-40.0, 20.1, 2.5))  # the arm turns out (negative: down) tried for a sleeve's pose
POSE_FORWARD_DEG = tuple(np.arange(-15.0, 15.1, 5.0))  # and forward
ARMPIT_M = 0.12  # arm skin this near its shoulder joint is the armpit's fold, not in a sleeve's fit
POSE_GAIN_M = 0.002  # a found pose is taken only when it sets the arm this much nearer the sleeve on the mean
WEIGHT_ROUNDS = 10  # rounds the carried weights are averaged over the garment's neighbours
STRETCH_MOST = 1.3  # a face whose edge carrying the sleeves onto the arms stretches past this many times is cut
SLEEVE_PAST_M = 0.01  # a sleeve ends this far past the wrist joint (the photo's cuffs at the wrist, the hands out)
ARMHOLE_M = 0.08  # a sleeve is shortened only from this far down the arm from the shoulder joint
CLEAR_M = 0.004  # the cloth's least room off the skin
GAP_M = 0.004  # and off the cloth under it
LAYER_REACH_M = 0.15  # an inner point is under the outer cloth when a ray out from its skin place meets it this near
LAYER_ROUNDS = 16
HOOD_UNDER_M = 0.02  # the hood's band reaches this far under the shoulder joints (15 cm took the hoodie's own back in,
# and it crossed the jacket all round the band's edge)
HOOD_HALF_M = 0.20  # and this far either side of the neck
OVER_LEAST_M = 0.004  # an inner point in the hood band this far out over the outer cloth as worn lies on it
OVER_ROUNDS = 8
HIDDEN_LEAST_COS = 0.3  # the ways out a hidden point is looked along: this far or more along the skin's normal
ROOT_RINGS = 2  # the hood's root: this many steps over the cloth either side of where over meets under
ROOT_REACH_M = 0.03  # a root point rises over the outer cloth's highest point this near it across  # rounds of the neighbours' vote that settles which points lie over
SPREAD_STIFFNESS = 30.0  # how much more a move's evenness between neighbours weighs than meeting a pushed point's own
SPREAD_NEAR_M = 0.015  # cloth points this near each other move together whether joined or not
SPREAD_NEED = 10.0  # a pushed point's pull toward its own move
SPREAD_ANCHOR = 1.0  # every point's pull toward not moving: a push fades out over some 6 sim edges (with no pull a
# push carried the whole garment piece along, and the hoodie under the jacket crossed it at 4731 points)
CLEAR_ROUNDS = 8
CLEAR_SLACK_M = 0.0005
SKIN_LOOKUPS = {}
ARM_BONES = {"Left": ("LeftArm", "LeftForeArm", "LeftHand"), "Right": ("RightArm", "RightForeArm", "RightHand")}


def carried(scene, matrix):
    """The placed garment model (a trimesh scene or mesh) in the body's frame: one textured trimesh."""
    mesh = scene.to_geometry() if hasattr(scene, "to_geometry") else scene
    mesh = mesh.copy()
    mesh.apply_transform(np.asarray(matrix, float))
    return mesh


def adjacency(faces, count):
    """The points' neighbour matrix (row-normalised, sparse) of a triangle mesh."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    edges = np.concatenate([edges, edges[:, ::-1]])
    matrix = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count)).tocsr()
    matrix.data[:] = 1.0
    sums = np.asarray(matrix.sum(axis=1)).ravel()
    return diags(1.0 / np.maximum(sums, 1.0)) @ matrix


def face_adjacency(faces):
    """The faces' neighbour matrix (through a shared edge, row-normalised with the face itself)."""
    mesh = trimesh.Trimesh(np.zeros((faces.max() + 1, 3)), faces, process=False)
    pairs = mesh.face_adjacency
    pairs = np.concatenate([pairs, pairs[:, ::-1], np.repeat(np.arange(len(faces))[:, None], 2, axis=1)])
    matrix = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(faces),) * 2).tocsr()
    sums = np.asarray(matrix.sum(axis=1)).ravel()
    return diags(1.0 / sums) @ matrix


def skin_normals(skin, skin_faces):
    """The skin's point normals (area-weighted)."""
    return np.asarray(trimesh.Trimesh(skin, skin_faces, process=False).vertex_normals)


def facing(points, faces, skin, normals):
    """Each face's normal against the skin's normal at the skin point nearest its centre (cosine)."""
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    face_normals /= np.maximum(np.linalg.norm(face_normals, axis=1, keepdims=True), 1e-20)
    nearest = cKDTree(skin).query(corners.mean(axis=1))[1]
    return np.einsum("ij,ij->i", face_normals, normals[nearest])


def smoothed_facing(values, faces, rounds=FACING_ROUNDS):
    """`values` per face averaged over its neighbours `rounds` times."""
    matrix = face_adjacency(faces)
    for _ in range(rounds):
        values = matrix @ values
    return values


def outward(points, faces, skin, normals):
    """Each piece's faces wound so most of its area looks the skin's way."""
    pieces = cloth_mesh.pieces_of(faces, len(points))
    look = facing(points, faces, skin, normals) * cloth_mesh.areas(points, faces)
    faces = faces.copy()
    for piece in np.unique(pieces):
        mine = pieces == piece
        if look[mine].sum() < 0:
            faces[mine] = faces[mine][:, ::-1]
    return faces


def unoriented(faces):
    """The faces on an edge that two faces share wound the same way (each piece's winding settled first)."""
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    owner = np.tile(np.arange(len(faces)), 3)
    _, inverse, counts = np.unique(edges, axis=0, return_inverse=True, return_counts=True)
    twice = counts[inverse.ravel()] > 1
    return np.unique(owner[twice])


def orientable(points, faces, rounds=ORIENT_ROUNDS):
    """The outer wall cut where it cannot be wound one way (a strip where the outer wall runs on into the inner one
    round a rim makes a piece one-sided): faces left wound against a neighbour after settling are dropped, again
    until none are (gpytoolbox's remesher crashed or ran out of memory on such pieces): (points, faces)."""
    for _ in range(rounds):
        points, faces = cloth_mesh.tidy(points, faces)
        wrong = unoriented(faces)
        if not len(wrong):
            return points, faces
        faces = cloth_mesh.manifold_edges(points, np.delete(faces, wrong, axis=0))
    raise ValueError(f"the outer wall is still not one-sided after {rounds} rounds")


def main_cloth(points, faces, least=MAIN_LEAST_M2):
    """The sim mesh's pieces of at least `least` square metres, renumbered: a drawstring, a flap or a button as its
    own small piece hangs on nothing in the run and fell away (its drawn detail rides the cloth it lies on)."""
    pieces = cloth_mesh.pieces_of(faces, len(points))
    area = np.bincount(pieces, weights=cloth_mesh.areas(points, faces))
    faces = faces[area[pieces] >= least]
    used = np.unique(faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return points[used], number[faces]


def thinned(points, faces, count=THIN_FACES):
    """The outer wall cut down to `count` faces by quadric decimation, its rims kept, then made manifold again (the
    remesher took over ten minutes on the 3.5 mm wall's 220k faces and was killed at its memory cap)."""
    if len(faces) <= count:
        return points, faces
    mesh = trimesh.Trimesh(points, faces, process=False).simplify_quadric_decimation(face_count=count)
    return cloth_mesh.tidy(*cloth_mesh_cleaned_faces(np.asarray(mesh.vertices), np.asarray(mesh.faces)))


def cloth_mesh_cleaned_faces(points, faces):
    """Faces with degenerate and duplicate ones dropped and no edge shared by three: (points, faces)."""
    faces = faces[cloth_mesh.areas(points, faces) > cloth_mesh.AREA_LEAST]
    return points, cloth_mesh.manifold_edges(points, faces)


def remeshed(points, faces, edge=EDGE_M):
    """`cloth_mesh.remeshed` a piece at a time, each piece one-sided after its rims are resampled (the whole jacket
    crashed gpytoolbox's remesher while each of its pieces remeshed alone): (points, faces)."""
    import subprocess
    import tempfile
    points, faces = orientable(*cloth_mesh.rims_merged(*cloth_mesh.rims_split(points, faces, edge), edge))
    pieces = cloth_mesh.pieces_of(faces, len(points))
    made_points, made_faces, count = [], [], 0
    with tempfile.TemporaryDirectory() as folder:
        given, made = pathlib.Path(folder) / "in.npz", pathlib.Path(folder) / "out.npz"
        for piece in np.unique(pieces):
            mine = faces[pieces == piece]
            if cloth_mesh.areas(points, mine).sum() < cloth_mesh.PIECE_LEAST_M2:
                continue
            used = np.unique(mine)
            number = np.full(len(points), -1)
            number[used] = np.arange(len(used))
            np.savez(given, points=points[used], faces=number[mine])
            subprocess.run([*cloth_mesh.REMESH, str(cloth_mesh.HERE / "cloth_remesh.py"), str(given), str(made),
                            json.dumps({"edge": edge, "rounds": cloth_mesh.REMESH_ROUNDS})], check=True,
                           capture_output=True, timeout=cloth_mesh.REMESH_SECONDS, preexec_fn=cloth_mesh.memory_capped)
            found = np.load(made)
            made_points.append(found["points"].astype(float))
            made_faces.append(found["faces"].astype(int) + count)
            count += len(found["points"])
    return cloth_mesh.slivers_collapsed(np.concatenate(made_points), np.concatenate(made_faces))


def sim_mesh(points, faces, skin, skin_faces, edge=EDGE_M):
    """One layer of cloth over the model's shell (module docstring step 2): (points, faces)."""
    normals = skin_normals(skin, skin_faces)
    outer = smoothed_facing(facing(points, faces, skin, normals), faces) > FACING_LEAST
    kept_points, kept_faces = cloth_mesh.cleaned(points, faces[outer])
    kept_points, kept_faces = orientable(*thinned(kept_points, kept_faces))
    kept_points, kept_faces = cloth_mesh.slivers_collapsed(kept_points, kept_faces, shortest=SLIVER_EDGE_M,
                                                           rounds=10)
    kept_points, kept_faces = orientable(kept_points, kept_faces)
    remeshed_points, remeshed_faces = remeshed(kept_points, kept_faces, edge)
    return remeshed_points, outward(remeshed_points, remeshed_faces, skin, normals)


def spread(moves, need, faces, stiffness=SPREAD_STIFFNESS, points=None):
    """Moves (points x 3) the `need` points must make, carried over the cloth smoothly: the moves d that keep
    SPREAD_NEED * sum over `need` |d - move|^2 + SPREAD_ANCHOR * sum |d|^2 + stiffness * sum over
    edges |d_i - d_j|^2 least (a sparse solve a coordinate), so a
    region moves together and no face is torn between a point pushed one way and its neighbour pushed another (spread
    neighbour to neighbour, the hoodie's fused underarms and the jacket's cuffs stretched up to 15 times). Given the
    cloth's `points`, points within SPREAD_NEAR_M of each other count as neighbours too, so layers of one garment
    lying on each other move together (joined through the mesh alone, the fit's pushes folded the jacket through
    itself at 3112 points, its model as made at 646)."""
    from scipy.sparse.linalg import factorized
    count = len(moves)
    edges = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]])
    if points is not None:  # cloth lying on cloth moves with it: a flap over its pocket, a collar's fold
        edges = np.concatenate([edges, cKDTree(points).query_pairs(SPREAD_NEAR_M, output_type="ndarray")])
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    weights = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])), shape=(count, count)).tocsr()
    weights = weights + weights.T
    laplacian = diags(np.asarray(weights.sum(axis=1)).ravel()) - weights
    held = SPREAD_NEED * need.astype(float) + SPREAD_ANCHOR
    solve = factorized((diags(held) + stiffness * laplacian).tocsc())
    return np.column_stack([solve(SPREAD_NEED * need * moves[:, axis]) for axis in range(3)])


def skin_lookup(skin, skin_faces):
    """The skin's points' tree and normals, made once a skin (the fit asks thousands of times)."""
    key = (id(skin), len(skin), len(skin_faces))
    if SKIN_LOOKUPS.get("key") != key:
        SKIN_LOOKUPS.update(key=key, tree=cKDTree(skin), normals=skin_normals(skin, skin_faces))
    return SKIN_LOOKUPS["tree"], SKIN_LOOKUPS["normals"]


def signed_off(points, skin, skin_faces):
    """Each point's height off the skin along the skin's normal at its nearest skin point (m, negative inside), that
    point and its normal: the skin's points lie some 5 mm apart, so this is the distance to within about a millimetre
    (trimesh's exact signed distance took most of a ten-minute fit)."""
    tree, normals = skin_lookup(skin, skin_faces)
    nearest = tree.query(points)[1]
    return np.einsum("ij,ij->i", points - skin[nearest], normals[nearest]), skin[nearest], normals[nearest]


def cleared(points, faces, skin, skin_faces, clear=CLEAR_M):
    """Every point within `clear` of the skin or through it moved out along the skin's normal to `clear` off it, the
    moves spread (module docstring step 4): (points, the most any point moved, how many had to)."""
    start, count = points.copy(), 0
    for _ in range(CLEAR_ROUNDS):  # the smooth move falls short of a pushed point's own: again until none is
        off, _, normals = signed_off(points, skin, skin_faces)
        short = off < clear - CLEAR_SLACK_M
        if not short.any():
            break
        count = max(count, int(short.sum()))
        moves = np.zeros_like(points)
        moves[short] = normals[short] * (clear - off[short])[:, None]
        points = points + spread(moves, short, faces, points=points)
    return points, float(np.linalg.norm(points - start, axis=1).max()), count


def turned_about(axis, degrees):
    """The rotation (3 x 3) by `degrees` about the unit `axis`."""
    from scipy.spatial.transform import Rotation
    return Rotation.from_rotvec(np.radians(degrees) * np.asarray(axis, float)).as_matrix()


def arm_posed(joints, names, side, out_deg, forward_deg):
    """The bind's joint matrices (joints x 4 x 4) with the arm on `side` turned at its shoulder `out_deg` away from
    the trunk (about the body's forward axis, z) and `forward_deg` forward (about x)."""
    shoulder = joints[names.index(ARM_BONES[side][0])][:3, 3]
    sign = 1.0 if shoulder[0] > 0 else -1.0  # the arm on +x turns out by a turn about +z
    turn = turned_about([1.0, 0.0, 0.0], -forward_deg) @ turned_about([0.0, 0.0, 1.0], sign * out_deg)
    move = np.eye(4)
    move[:3, :3], move[:3, 3] = turn, shoulder - turn @ shoulder
    posed = joints.copy()
    for bone in ARM_BONES[side]:
        posed[names.index(bone)] = move @ joints[names.index(bone)]
    return posed


def skinned(skin, weights, joints, posed):
    """The skin (points x 3) at the bind moved to `posed` (joints x 4 x 4) by its weights."""
    moves = posed @ np.linalg.inv(joints)
    placed = np.einsum("jab,pb->pja", moves[:, :3, :3], skin) + moves[None, :, :3, 3]
    return np.einsum("pj,pja->pa", weights, placed)


def arm_pose_of(points, skin, weights, joints, names, side, outs=POSE_OUT_DEG, forwards=POSE_FORWARD_DEG):
    """The turn of the arm on `side` (out, forward degrees) that sets the body's arm inside the garment's sleeve: the
    one whose arm skin (past the shoulder's fold) lies nearest the garment's points on the mean."""
    tree = cKDTree(points)
    bones = [names.index(bone) for bone in ARM_BONES[side]]
    shoulder = joints[bones[0]][:3, 3]
    arm = (weights[:, bones].sum(axis=1) > 0.9) & (np.linalg.norm(skin - shoulder, axis=1) > ARMPIT_M)
    found = []
    for out in outs:
        for forward in forwards:
            posed = arm_posed(joints, names, side, out, forward)
            moved = skinned(skin[arm], weights[arm], joints, posed)
            found.append((float(tree.query(moved)[0].mean()), out, forward))
    return min(found)


def unposed(points, faces, skin, weights, joints, names):
    """The garment's sleeves carried onto the body's arms (module docstring step 3): the arms' pose the garment's
    sleeves hold found (`arm_pose_of`), each garment point given the weights of the posed body's nearest skin point
    and moved back to the bind with them, then the faces that moving stretched past STRETCH_MOST cut (a sleeve
    TRELLIS.2 fused to the trunk's side under the arm): (the kept points as given, as moved, their faces, {side:
    [out, forward, mean miss m]})."""
    posed, pose = joints.copy(), {}
    for side in ARM_BONES:
        miss, out, forward = arm_pose_of(points, skin, weights, joints, names, side)
        kept_miss = arm_pose_of(points, skin, weights, joints, names, side, (0.0,), (0.0,))[0]
        if kept_miss - miss < POSE_GAIN_M:  # the sleeve already holds the arm's own pose
            miss, out, forward = kept_miss, 0.0, 0.0
        pose[side] = [float(out), float(forward), round(miss, 4)]
        side_posed = arm_posed(joints, names, side, out, forward)
        for bone in ARM_BONES[side]:
            posed[names.index(bone)] = side_posed[names.index(bone)]
    posed_skin = skinned(skin, weights, joints, posed)
    if all(pose[side][:2] == [0.0, 0.0] for side in ARM_BONES):
        pose["cut_faces"] = 0
        return points, points, faces, pose
    carried_weights = weights[cKDTree(posed_skin).query(points)[1]]
    neighbours = adjacency(faces, len(points))
    for _ in range(WEIGHT_ROUNDS):  # a garment point's weights smoothed over its cloth, so neighbours move alike
        carried_weights = neighbours @ carried_weights
    back = joints @ np.linalg.inv(posed)
    moved = np.einsum("jab,pb->pja", back[:, :3, :3], points) + back[None, :, :3, 3]
    moved = np.einsum("pj,pja->pa", carried_weights, moved)
    before, after = cloth_mesh.edge_lengths(points, faces), cloth_mesh.edge_lengths(moved, faces)
    kept = (after / np.maximum(before, 1e-9)).max(axis=1) < STRETCH_MOST
    pose["cut_faces"] = int((~kept).sum())
    kept_faces = faces[kept]
    pieces = cloth_mesh.pieces_of(kept_faces, len(points))
    area = np.bincount(pieces, weights=cloth_mesh.areas(moved, kept_faces))
    kept_faces = kept_faces[area[pieces] >= cloth_mesh.PIECE_LEAST_M2]
    used = np.unique(kept_faces)
    number = np.full(len(points), -1)
    number[used] = np.arange(len(used))
    return points[used], moved[used], number[kept_faces], pose


def first_hits(origins, directions, points, faces, reach=LAYER_REACH_M):
    """Where rays from `origins` along `directions` first meet the mesh (points, faces): (distance m, inf where none
    within `reach`; the face met)."""
    mesh = trimesh.Trimesh(points, faces, process=False)
    located, ray, face = mesh.ray.intersects_location(origins, directions, multiple_hits=True)
    distance = np.full(len(origins), np.inf)
    met = np.full(len(origins), -1)
    if len(ray):
        along = np.einsum("ij,ij->i", located - origins[ray], directions[ray])
        order = np.lexsort((along, ray))
        ray, along, face = ray[order], along[order], face[order]
        first = np.r_[True, ray[1:] != ray[:-1]]
        ray, along, face = ray[first], along[first], face[first]
        near = along < reach
        distance[ray[near]], met[ray[near]] = along[near], face[near]
    return distance, met


def sleeves_to_wrists(points, skin, skin_faces, weights, joints, names, past=SLEEVE_PAST_M, armhole=ARMHOLE_M,
                      faces=None):
    """Each sleeve shortened along its arm so it ends `past` the wrist joint: the body's arm (SOMA's, step 1) is
    shorter than the full-person model's that the garment was placed on, and its sleeves covered half the hand
    (10.8 cm past the wrist). The sleeve's points past `armhole` along the arm from the shoulder joint are drawn in
    along the arm's line by one share, their offset round it kept, eased in by the arm's weight on the cloth (smoothed
    over `faces` when given) from a quarter to three quarters: (points, {side: [sleeve end past the wrist before,
    after, m]})."""
    tree, _ = skin_lookup(skin, skin_faces)
    places = joints[:, :3, 3]
    neighbours = adjacency(faces, len(points)) if faces is not None else None
    moved, found = points.copy(), {}
    for side, bones in ARM_BONES.items():
        shoulder, wrist = places[names.index(bones[0])], places[names.index(bones[2])]
        axis = (wrist - shoulder) / np.linalg.norm(wrist - shoulder)
        arm = weights[tree.query(points)[1]][:, [names.index(bone) for bone in bones]].sum(axis=1)
        for _ in range(WEIGHT_ROUNDS if neighbours is not None else 0):  # a share, eased over the cloth: cut at a
            arm = neighbours @ arm  # half, the jacket's side beside its sleeve was folded through it at the armpit
        along = (points - shoulder) @ axis
        sleeve = (arm > 0.5) & (along > armhole)
        if not sleeve.any():
            continue
        length, goal = float(along[sleeve].max()), float(np.linalg.norm(wrist - shoulder) + past)
        share = (goal - armhole) / (length - armhole)
        drawn = np.clip(along - armhole, 0.0, None) * (1.0 - share) * np.clip(2.0 * arm - 0.5, 0.0, 1.0)
        moved -= drawn[:, None] * axis
        found[side] = [round(length - goal + past, 3), past]
    return moved, found


def hood_band(points, joints, names):
    """The points where a hood may lie out over the outer garment: over HOOD_UNDER_M under the shoulder joints,
    behind the neck's base and within HOOD_HALF_M of the middle (everywhere else the inner garment is under it: the
    hoodie's full sleeves stood out past the jacket's at the back of the arms)."""
    shoulder = min(joints[names.index(side[0])][1, 3] for side in ARM_BONES.values())
    neck = joints[names.index("Neck1")][:3, 3]
    return ((points[:, 1] > shoulder - HOOD_UNDER_M) & (points[:, 2] < neck[2])
            & (np.abs(points[:, 0] - neck[0]) < HOOD_HALF_M))


def lying_over(inner, inner_faces, outer, outer_faces, skin, skin_faces, hood):
    """The inner points that lie out over the outer cloth (in the hood's band, over it on the skin's ray as worn),
    settled by a vote of their neighbours (OVER_ROUNDS) so the hood is one piece over and the neckline under: read
    point by point every round, the hood was a patchwork through the collar."""
    height, place, normal = signed_off(inner, skin, skin_faces)
    outer_height, _ = first_hits(place + normal * 1e-4, normal, outer, outer_faces)
    over = (hood & np.isfinite(outer_height) & (height > outer_height + OVER_LEAST_M)).astype(float)
    neighbours = adjacency(inner_faces, len(inner))
    for _ in range(OVER_ROUNDS):
        over = neighbours @ over
    return hood & (over > 0.5)


def root_of(lying, faces, band):
    """The hood's root: the points of the hood's band within ROOT_RINGS steps over the cloth of where the points lying
    over the outer cloth meet those under it."""
    neighbours = adjacency(faces, len(lying))
    over, under = lying.astype(float), (band & ~lying).astype(float)
    for _ in range(ROOT_RINGS):
        over, under = np.minimum(neighbours @ over * 10.0, 1.0), np.minimum(neighbours @ under * 10.0, 1.0)
    return band & (over > 0) & (under > 0)


def raised_root(inner, root, outer, gap):
    """Each hood root point's move up to `gap` over the outer cloth's highest point within ROOT_REACH_M of it across:
    the hood leaves its neckline inside the collar over the collar's top, never through it (the hoodie's hood root lay
    at the jacket collar's height and crossed it at 150 points)."""
    moves = np.zeros_like(inner)
    if not root.any():
        return moves
    across = cKDTree(outer[:, [0, 2]])
    for index in np.flatnonzero(root):
        near = across.query_ball_point(inner[index, [0, 2]], ROOT_REACH_M)
        if near:
            moves[index, 1] = max(0.0, float(outer[near, 1].max()) + gap - inner[index, 1])
    return moves


def layered_round(inner, inner_faces, outer, outer_faces, skin, skin_faces, lying, crossed, clear, gap, root=None):
    """One round of `layered` (`lying`: the inner points lying out over the outer cloth, `lying_over`; `crossed`:
    the inner points on an edge through the outer cloth, laid down to `clear` off the skin): (inner, outer,
    counts)."""
    height, place, normal = signed_off(inner, skin, skin_faces)
    outer_height, met = first_hits(place + normal * 1e-4, normal, outer, outer_faces)
    covered = np.isfinite(outer_height)
    over = covered & lying
    under = covered & ~over & (height > outer_height - gap)
    lifted_over = covered & over & (height < outer_height + gap)
    goal = np.where(outer_height - gap >= clear, outer_height - gap, clear)
    moves = np.zeros_like(inner)
    moves[under] = normal[under] * (goal[under] - height[under])[:, None]
    moves[lifted_over] = normal[lifted_over] * (outer_height[lifted_over] + gap - height[lifted_over])[:, None]
    down = crossed & ~over & (height > clear)
    moves[down] = normal[down] * (clear - height[down])[:, None]
    must = under | lifted_over | down
    if root is not None:
        raised = raised_root(inner, root, outer, gap)
        rising = np.linalg.norm(raised, axis=1) > 0
        moves[rising] = raised[rising]
        must = must | rising
    inner = inner + spread(moves, must, inner_faces, points=inner)
    tight = under & (outer_height - gap < clear)
    lift = np.zeros(len(outer))
    if tight.any():
        corners = outer_faces[met[tight]]
        need = np.repeat(clear + gap - outer_height[tight], 3)
        np.maximum.at(lift, corners.ravel(), need)
    lifted = lift > 0
    outer_normals = np.asarray(trimesh.Trimesh(outer, outer_faces, process=False).vertex_normals)
    outer_moves = np.zeros_like(outer)
    outer_moves[lifted] = outer_normals[lifted] * lift[lifted][:, None]
    outer = outer + spread(outer_moves, lifted, outer_faces, points=outer)
    return inner, outer, {"under": int(under.sum()), "over": int(over.sum()), "outer_lifted": int(lifted.sum())}


def layered(inner, inner_faces, outer, outer_faces, skin, skin_faces, hood, clear=CLEAR_M, gap=GAP_M,
            rounds=LAYER_ROUNDS):
    """The inner garment kept under the outer one (module docstring step 5), round after round until no inner edge
    passes through the outer cloth or `rounds` are run (the round with the fewest crossings kept): each inner point's
    height over the skin (along the skin's normal) against the outer cloth's on the same ray; one under or within
    `gap` of it is lowered to `gap` under it (never nearer the skin than `clear`: the outer cloth is lifted there
    instead), one standing OVER_LEAST_M or more over it in the hood's band (a hood on the jacket's back, `hood_band`)
    is kept `gap` over it, and the hood's root between the two raised over the outer cloth's top there (`root_of`);
    both are then cleared off the skin again (a lowered point's neighbours are lowered with it): (inner, outer, record)."""
    record, crossed = [], np.zeros(len(inner), bool)
    best = None
    band = hood(inner)
    lying = lying_over(inner, inner_faces, outer, outer_faces, skin, skin_faces, band)
    root = root_of(lying, inner_faces, band)
    for _ in range(rounds):
        inner, outer, counts = layered_round(inner, inner_faces, outer, outer_faces, skin, skin_faces, lying,
                                             crossed, clear, gap, root)
        inner = cleared(inner, inner_faces, skin, skin_faces, clear)[0]
        outer = cleared(outer, outer_faces, skin, skin_faces, clear + gap)[0]
        crossed = crossing_points(inner, inner_faces, outer, outer_faces)
        counts["crossings"] = int(crossed.sum())
        record.append(counts)
        if best is None or counts["crossings"] < best[0]:
            best = (counts["crossings"], inner, outer)
        if not crossed.any():
            break
    return best[1], best[2], record


def hidden_kept(inner, inner_faces, outer, outer_faces, skin, skin_faces, weights, names, band):
    """The inner garment's faces kept: those it shows, and those under the outer cloth that do not pass through it.
    Cut are a face still through the outer cloth where it covers it, outside the hood's band (the hoodie's sleeve
    TRELLIS.2 fused to its side under the arm, which no lowering parts from the jacket's sleeve and side), and a face
    on the forearm or hand that the outer cloth does not cover (a sleeve longer than the jacket's, hidden inside it in
    the photo, ran out past its cuff and through it): (faces kept mask, {"through": n, "past_cuff": n})."""
    from tools.characters.garments.inside import laying
    height, place, normal = signed_off(inner, skin, skin_faces)
    covered = np.isfinite(first_hits(place + normal * 1e-4, normal, outer, outer_faces)[0])
    lying = lying_over(inner, inner_faces, outer, outer_faces, skin, skin_faces, band(inner))
    tree, _ = skin_lookup(skin, skin_faces)
    lower_arm = [names.index(bone) for side in ARM_BONES.values() for bone in side[1:]]
    on_lower_arm = weights[tree.query(inner)[1]][:, lower_arm].sum(axis=1) > 0.5
    edges = laying.edges_of(inner_faces)
    segment, _ = laying.through(inner, edges, outer, outer_faces, edge_wise=False)
    through = np.zeros(len(inner), bool)
    through[edges[segment].ravel()] = True
    corners_through = through[inner_faces].sum(axis=1) >= 2
    hidden = (covered & ~lying)[inner_faces].all(axis=1)
    past_cuff = (on_lower_arm & ~covered)[inner_faces].any(axis=1)
    kept = ~((corners_through & hidden) | past_cuff)
    return kept, {"through": int((corners_through & hidden).sum()), "past_cuff": int(past_cuff.sum())}


def hidden_under(inner, lying, outer, outer_faces, skin, skin_faces):
    """The inner garment's points the outer one hides from every way out: each ray from the point over the skin's
    outward half (HIDDEN_WAYS directions, HIDDEN_LEAST_COS or more along the skin's normal) meets the outer cloth,
    never one lying out over it. Drawn, they could only show through it (the hoodie came through the jacket in patches
    wherever the two cloths' sags differed, 2026-11-30); the cloth itself still runs whole."""
    _, _, normal = signed_off(inner, skin, skin_faces)
    mesh = trimesh.Trimesh(outer, outer_faces, process=False)
    ways = np.array([[x, y, z] for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)],
                    float)
    ways /= np.linalg.norm(ways, axis=1, keepdims=True)
    hidden = ~lying.copy()
    for way in ways:
        looking = hidden & (normal @ way >= HIDDEN_LEAST_COS)
        if not looking.any():
            continue
        origins = inner[looking] + way * 1e-4
        met = mesh.ray.intersects_any(origins, np.repeat(way[None], len(origins), axis=0))
        index = np.flatnonzero(looking)
        hidden[index[~met]] = False
    return hidden


def compacted(garment, kept):
    """A garment's faces cut to `kept`, small pieces left by the cut dropped, its points (as worn and as carried)
    renumbered to those still used."""
    faces = garment["faces"][kept]
    pieces = cloth_mesh.pieces_of(faces, len(garment["points"]))
    area = np.bincount(pieces, weights=cloth_mesh.areas(garment["points"], faces))
    faces = faces[area[pieces] >= cloth_mesh.PIECE_LEAST_M2]
    used = np.unique(faces)
    number = np.full(len(garment["points"]), -1)
    number[used] = np.arange(len(used))
    garment["faces"] = number[faces]
    for key in ("points", "carried"):
        garment[key] = garment[key][used]


def held(points, faces, skin, skin_faces, weights, joints, names, name):
    """How the run holds the cloth, as the cloth code's tether does (`cloth_tether`, game cloth's max distance): each
    point's skin weights (its nearest skin point's, smoothed over the cloth: its skinned place each frame is its
    target) and its tether (`cloth_tether.tethers`: SLOPE over the surface from the yoke, the cloth over the shoulders
    and round the neck, at least TETHER_LEAST_M and at most the garment's TETHER_M), so nothing is pinned: with no
    hold the hoodie's sleeves slid down the sloping arms out of the jacket's cuffs as it settled (2026-11-30)."""
    from scipy.sparse.csgraph import dijkstra
    from tools.characters.generated import cloth_tether
    tree, _ = skin_lookup(skin, skin_faces)
    carried = weights[tree.query(points)[1]]
    neighbours = adjacency(faces, len(points))
    for _ in range(WEIGHT_ROUNDS):
        carried = neighbours @ carried
    carried = carried / carried.sum(axis=1, keepdims=True)
    shoulders = min(joints[names.index(side[0])][1, 3] for side in ARM_BONES.values())
    trunk = carried[:, [names.index(bone) for bone in YOKE_BONES if bone in names]].sum(axis=1) > 0.5
    yoke = trunk & (points[:, 1] > shoulders - YOKE_UNDER_M)
    edges = np.unique(np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1), axis=0)
    lengths = np.linalg.norm(points[edges[:, 0]] - points[edges[:, 1]], axis=1)
    graph = coo_matrix((lengths, (edges[:, 0], edges[:, 1])), shape=(len(points),) * 2)
    from_yoke = dijkstra(graph, directed=False, indices=np.flatnonzero(yoke), min_only=True) if yoke.any() else \
        np.full(len(points), np.inf)
    longest = TETHER_M.get(name, cloth_tether.TETHER_M["jacket"])
    tether = np.maximum(TETHER_LEAST_M, cloth_tether.tethers(longest, np.where(np.isfinite(from_yoke), from_yoke,
                                                                                np.inf)))
    return carried.astype(np.float32), tether.astype(np.float32)


def used_texels(uv, faces, size):
    """The paint's texels some triangle's texture places cover (a size x size mask; glTF's v runs down the picture)."""
    from PIL import Image, ImageDraw
    picture = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(picture)
    corners = uv[faces] * [size, size]
    corners[..., 1] = size - corners[..., 1]
    for triangle in corners:
        draw.polygon([tuple(corner) for corner in triangle], fill=255)
    return np.asarray(picture) > 0


def toned_paint(paint, used, photo):
    """The paint (sRGB 0..1, texels x 3) with its used texels' median lightness, chroma and hue moved onto the photo
    garment's (`photo`: its pixels, sRGB 0..1), its own light and dark and its pattern kept (step 2b's one CIELAB
    move): (sRGB, {"photo": L C hue, "paint": L C hue})."""
    from skimage.color import lab2rgb, rgb2lab
    lab = rgb2lab(paint[None])[0]
    target = rgb2lab(photo[None])[0]

    def medians(values):
        return np.array([np.median(values[:, 0]), np.median(np.hypot(values[:, 1], values[:, 2])),
                         np.arctan2(np.median(values[:, 2]), np.median(values[:, 1]))])

    goal, have = medians(target), medians(lab[used])
    lab[:, 0] += goal[0] - have[0]
    chroma = np.hypot(lab[:, 1], lab[:, 2]) * goal[1] / max(have[1], 1e-6)
    hue = np.arctan2(lab[:, 2], lab[:, 1]) + goal[2] - have[2]
    lab[:, 1], lab[:, 2] = chroma * np.cos(hue), chroma * np.sin(hue)
    record = {key: [round(float(value[0]), 1), round(float(value[1]), 1), round(float(np.degrees(value[2])), 1)]
              for key, value in (("photo", goal), ("paint", have))}
    return np.clip(lab2rgb(lab[None])[0], 0.0, 1.0), record


def metres_per_uv(points, faces, uv):
    """The model's metres per texture unit: the square root of its surface over its atlas' area (medians of the
    faces' own ratios, so a few stretched charts do not count)."""
    surface = cloth_mesh.areas(points, faces)
    flat = cloth_mesh.areas(np.column_stack([uv, np.zeros(len(uv))]), faces)
    kept = flat > 1e-12
    return float(np.sqrt(np.median(surface[kept] / flat[kept])))


def drawn_frames(drape, names, body, stride, rate=30.0):
    """The run's cloth at the keys blender_body.py draws (blender_garment's frames.npz): the standing rest's last
    frame, the stride's three points on the last walk and every frame of the walks after the first as the film, each
    with its time in its clip, and the arms' turn out."""
    count = min(len(drape[names[0]]), len(body["clip"]))
    clip, seconds, cycle = body["clip"][:count], body["seconds"][:count], body["cycle"][:count]
    frames = {}

    def put(key, indices, times):
        frames[f"{key}/time"] = np.asarray(times, float)
        for name in names:
            frames[f"{key}/{name}"] = drape[name][indices]
            frames[f"{key}/{name}_normal"] = np.zeros((len(indices), drape[name].shape[1], 3))

    rest = np.flatnonzero(clip == "standing")
    put("standing/standing", [rest[-1]], [0.0])
    last = int(cycle.max())
    for point in ("left_ahead", "passing", "right_ahead"):
        wanted = round(stride[point] * rate) / rate
        chosen = np.flatnonzero((clip == "walking") & (cycle == last) & (np.abs(seconds - wanted) < 1e-6))
        put(f"walking/{point}", chosen[:1], [wanted])
    film = np.flatnonzero((clip == "walking") & (cycle >= 1))
    put("walking/film", film, seconds[film])
    frames["arms_out_deg"] = np.array([float(body["arms_out_deg"])])
    return frames


def crossing_points(points, faces, other, other_faces):
    """Which points of one mesh lie on an edge passing through the other's triangles (a mask; the candidates looked
    for round each triangle, as a few stretched edges made the edge-wise search's reach take all memory)."""
    from tools.characters.garments.inside import laying
    edges = laying.edges_of(faces)
    segment, _ = laying.through(points, edges, other, other_faces, edge_wise=False)
    found = np.zeros(len(points), bool)
    found[edges[segment].ravel()] = True
    return found


def job_of(body_path, fit, rows, frames=None):
    """The Newton job for the fitted garments (`rows`: [(name, cloth.json row)], innermost first)."""
    from score.stages.people_cloth import material_of
    from tools.characters import garments
    table = json.loads(garments.CLOTH_TABLE.read_text())["recipes"]
    listed = []
    for name, row in rows:
        sim = np.load(fit / f"{name}_sim.npz")
        listed.append({"name": name, "sim": str(fit / f"{name}_sim.npz"),
                       "material": material_of(table[row], sim["points"], sim["faces"], garments.THICKNESS_M)})
    drape = garments.DRAPE
    job = {key: drape[key] for key in ("device", "rate", "substeps", "iterations", "gravity", "contact")}
    job.update({"settle_seconds": SETTLE_SECONDS, "still_seconds": drape["still_seconds"], "body": str(body_path),
                "garments": listed, "self": {**drape["self"], "on": False}, "layer_gap": GAP_M})
    if frames:
        job["frames"] = int(frames)
    return job


def drawn_folder(body, stride, fit, run, out, looks):
    """blender_worn.py's folder (module docstring, `draw`): each garment's model, sim mesh as carried, toned paint
    and fabric, and the run's frames."""
    import shutil
    from PIL import Image
    out.mkdir(parents=True, exist_ok=True)
    listing = []
    for name, photo, mask, fabric, sheen in looks:
        model = trimesh.load(fit / f"{name}_render.glb", force="mesh")
        uv = np.asarray(model.visual.uv, float)
        picture = model.visual.material.baseColorTexture.convert("RGB")
        paint = np.asarray(picture, float) / 255.0
        used = used_texels(uv, np.asarray(model.faces), paint.shape[0])
        pixels = np.asarray(Image.open(photo).convert("RGB"), float) / 255.0
        chosen = np.asarray(Image.open(mask).convert("L")) > 127
        toned, record = toned_paint(paint.reshape(-1, 3), used.ravel(), pixels[chosen])
        Image.fromarray((toned.reshape(paint.shape) * 255 + 0.5).astype(np.uint8)).save(out / f"{name}_paint.png")
        shutil.copy(fit / f"{name}_render.glb", out / f"{name}_render.glb")
        shutil.copy(fit / f"{name}_carried.npz", out / f"{name}_carried.npz")
        shutil.copytree(fabric, out / f"fabric_{name}", dirs_exist_ok=True)
        listing.append({"name": name, "render": f"{name}_render.glb", "sim0": f"{name}_carried.npz",
                        "paint": f"{name}_paint.png", "fabric": f"fabric_{name}", "sheen": float(sheen),
                        "metres_per_uv": metres_per_uv(np.asarray(model.vertices), np.asarray(model.faces), uv),
                        "tone": record})
        print(name, json.dumps(listing[-1]), flush=True)
    (out / "worn.json").write_text(json.dumps(listing, indent=1))
    names = [look[0] for look in looks]
    np.savez_compressed(out / "frames.npz", **drawn_frames(run, names, body, stride))


def command():
    """The subcommand's arguments run (module docstring)."""
    given = sys.argv[1:]
    if given[0] == "job":
        frames = given[given.index("--frames") + 1] if "--frames" in given else None
        rows = [tuple(item.split("=")) for item in given[4:] if "=" in item]
        job = job_of(pathlib.Path(given[1]), pathlib.Path(given[2]), rows, frames)
        pathlib.Path(given[3]).write_text(json.dumps(job, indent=1))
        print(json.dumps({garment["name"]: garment["material"] for garment in job["garments"]}))
    elif given[0] == "draw":
        body = np.load(given[1])
        stride = json.loads(pathlib.Path(given[2]).read_text())["stride"]
        looks = [item.split("=") for item in given[6:]]
        drawn_folder(body, stride, pathlib.Path(given[3]), dict(np.load(given[4])), pathlib.Path(given[5]), looks)
        print("WORN DRAW DONE")
    else:
        fitted(*given[1:3], given[3:]) if given[0] == "fit" else fitted(*given[0:2], given[2:])


def fitted(body_path, out, garments_given):
    """The fit (module docstring steps 1 to 5) of each `name=placed glb=matrix npz`, innermost first."""
    body_path, out = pathlib.Path(body_path), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    body = np.load(body_path)
    skin, skin_faces = body["bind"].astype(float), body["faces"].astype(np.int64)
    names, joints = [str(name) for name in body["names"]], body["joints"][:, :3, 3]
    record, made = {}, []
    for given in garments_given:
        name, placed, matrix = given.split("=")
        if (out / f"{name}_sim0.npz").exists():  # made before in this folder: the sim mesh as carried is reused
            made_before = np.load(out / f"{name}_sim0.npz")
            points, faces = made_before["points"], made_before["faces"]
        else:
            render = carried(trimesh.load(placed), np.load(matrix)["matrix"])
            render.export(out / f"{name}_render.glb")
            welded = trimesh.Trimesh(render.vertices, render.faces, process=True)
            points, faces = sim_mesh(np.asarray(welded.vertices), np.asarray(welded.faces), skin, skin_faces)
            np.savez(out / f"{name}_sim0.npz", points=points, faces=faces)
        points, faces = main_cloth(points, faces)
        carried_points, points, faces, turns = unposed(points, faces, skin, body["weights"], body["joints"], names)
        points, sleeves = sleeves_to_wrists(points, skin, skin_faces, body["weights"], body["joints"], names,
                                            faces=faces)
        turns["sleeves"] = sleeves
        points, most, count = cleared(points, faces, skin, skin_faces)
        record[name] = {"sim_points": len(points), "sim_faces": len(faces),
                        "pieces": int(len(np.unique(cloth_mesh.pieces_of(faces, len(points))))),
                        "rims_m": sorted((round(float(np.linalg.norm(points[loop] - np.roll(points[loop], -1, 0),
                                                                     axis=1).sum()), 2)
                                          for loop in cloth_mesh.rims(faces)), reverse=True)[:8],
                        "arm_pose": turns, "cleared": {"points": count, "most_m": round(most, 4)}}
        made.append({"name": name, "points": points, "faces": faces, "carried": carried_points})
        print(name, json.dumps(record[name]), flush=True)
    for inner, outer in zip(made[:-1], made[1:]):
        band = lambda points: hood_band(points, body["joints"], names)  # noqa: E731
        inner["points"], outer["points"], rounds = layered(inner["points"], inner["faces"], outer["points"],
                                                           outer["faces"], skin, skin_faces, band)
        kept, cut = hidden_kept(inner["points"], inner["faces"], outer["points"], outer["faces"], skin, skin_faces,
                                body["weights"], names, band)
        compacted(inner, kept)
        inner["over"] = lying_over(inner["points"], inner["faces"], outer["points"], outer["faces"], skin,
                                   skin_faces, band(inner["points"]))
        inner["hidden"] = hidden_under(inner["points"], inner["over"], outer["points"], outer["faces"], skin,
                                       skin_faces)
        record[f"{inner['name']} under {outer['name']}"] = {"rounds": rounds, "cut": cut, "crossings_after_cut": int(
            crossing_points(inner["points"], inner["faces"], outer["points"], outer["faces"]).sum())}
        record[f"{inner['name']} under {outer['name']}"]["hidden"] = int(inner["hidden"].sum())
    for garment in made:
        name, points, faces = garment["name"], garment["points"], garment["faces"]
        off, _, _ = signed_off(points, skin, skin_faces)
        record[name]["inside_skin"] = int((off < 0).sum())
        weights, tether = held(points, faces, skin, skin_faces, body["weights"], body["joints"], names, name)
        record[name]["tether_m"] = [round(float(tether.min()), 3), round(float(tether.max()), 3)]
        np.savez(out / f"{name}_sim.npz", points=points, faces=faces, weights=weights, tether=tether,
                 over=garment.get("over", np.zeros(len(points), bool)))  # lying out over the garment over it
        np.savez(out / f"{name}_carried.npz", points=garment["carried"], faces=faces,  # the render model's binding
                 hidden=garment.get("hidden", np.zeros(len(points), bool)))
    (out / "fit.json").write_text(json.dumps(record, indent=1))
    print(json.dumps(record))
    print("WORN FIT DONE")


if __name__ == "__main__":
    command()
