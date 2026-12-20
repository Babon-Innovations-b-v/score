"""The drawn garments' points inside the skin or inside the garment under them, standing and over the walk (#223
garm69; owner, 2026-12-06: "still some inconsistencys and meshes passing through eachother"). The walk gate counts
the sims' sheets crossing; this counts what is drawn: each garment's drawn model as `sheet_bound draw` moved it.

At each drawn frame (frame 0 the clip's first, standing, the stills'; then the film's, from the body's `film_start`:
`drawn_numbers`; the body is the led-in body at the run's frames):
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
  LeftShoulder weighs most on, the arm's parent; each point lay 5.7 to 9.8 mm outside the tee's outer wall. With
  `--run` (the run's npz) a point whose own sheet the run lays under the garment under's sheet there is never inside
  it (`run_lays_under`): that garment lies over it, b's hood out over his jacket's collar (#223 12-20). A point whose
  way out meets the garment under's hood (`hood_of`) is covered by it, never inside it: the hood is the one garment
  part that may lie over the garment worn over it (`worn.hooded`, `worn.lying_over`, `layered.hoods_held`).
- inside the drawn shoes (with `--shoes`: the worn shoes, `shoes.py`'s drawn models skinned to the body's frames): a
  drawn point under a shoe's surface past CONTACT_M, read along its nearest point's normal within SHOE_REACH_M (each
  shoe is one closed solid, TRELLIS.2's, its shell open in places: no ray parity). The skin under the shoes is never
  drawn and was never read here, so a hem drawn into a boot's shaft counted nothing (#223 cbulk, 12-18: c's trousers
  had drawn points inside her boots at 94 of 100 walk frames read, up to 84 at once and 22.5 mm deep, her sheet
  outside the shoes' hull to 6.5 mm; b's at 13 of 41, 49 and 19 mm; the render drew the trouser leg through the shaft).
  A point outside both shoes' convex hulls is never under them (`shoes_posed`'s hulls, `hulls_off`): read off a shoe
  point 3 to 5 cm away, whose normal does not point at it, c's n19 remake (#223, 12-19) counted 794 trouser points
  (18 standing, her left leg 4 cm over her boot's top, read 10 to 18 mm deep off its front rim's forward normal) and
  247 coat points (most 72 at walk frame 130), every one 32 to 50 mm off the shoe's surface and outside its hull; the
  bind's keep-out (`sheet_bound.kept_out_of_shoes`) reads the same depth and lifted what it read.
- stretched by the bind: the drawn model's edges past EDGE_TORN times their drawn rest, at a frame whose p99.9 of
  that is past `STRETCHED_P999_MOST`, read off the saved frames themselves (`drawn_stretch`): the sheet moved
  cleanly and the drawing tore the model over it (#223 cbulk, 12-18: c's coat's sheet p99.9 1.04 over the walk, its
  drawn coat p99.9 5.37 and 12,224 edges past twice their frame-0 lengths, the front panel crumpled in the film; no
  gate read it). Read off a record the bind wrote before its last step, b's jacket gave 3.42 where the frame it saved
  read 6.51 (its keep-off-drawn step came after), and a bind made before the record counted nothing.
All must be 0 at every frame: the person route's `inside` step gates on them before the render
(`tools.characters.person.route.inside_faults`). a28's own garments counted 157 tee, 18 jeans under the tee and 318
puffer over the tee standing, 45,153 over its 96 frames (#223 garm70).

    python -m tools.characters.generated.drawn_inside <led_in.npz> <bound folder> <out.json> <name> ... (innermost
        first; <bound folder>/<name>_bound.npz, sheet_bound draw's) [--shoes <worn shoes folder>] [--run <run.npz>]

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
from tools.characters.generated import layered, surface_carry, worn

LIBC = ctypes.CDLL("libc.so.6")

UNDER_REACH_M = 0.03  # a garment under met this far out along the skin's normal lies over the point
SAME_SKIN_M = 0.01  # ... and over the same skin when its closest skin place is this near the point's
OWN_SHEET_REACH_M = 0.015  # a drawn point with no place of its own sheet this near has none there: its sheet was
# cut away (`layered.in_hood`: b's jacket's behind his neck, where the worn-in hood lies), and it is drawn from its
# neighbours, as `sheet_bound.FAR_M`'s far points are (`hidden_under`)
LIMBS = ("LeftShoulder", "RightShoulder", "LeftLeg", "RightLeg")  # the bones each limb hangs from (`limbs_of`)
FEET = ("LeftFoot", "RightFoot", "LeftToeBase", "RightToeBase", "LeftToeEnd", "RightToeEnd")
CONTACT_M = 0.002  # a point this near under the skin or the garment under lies against it, not through it: the drawn
# cloth's two walls, a millimetre apart, pressed on soft flesh (a28's tee at rest: 787 points inside her skin, 630
# within this, the rest one band under the bust; with the skin read by blended normals 2258 of her jeans' points
# counted, 7.5 cm out beside the ankles)
START_M = 0.00005  # the way out starts this far off the point (never meeting its own garment: it is not cast at it)
SHOE_REACH_M = 0.05  # a drawn point is read against a drawn shoe's surface within this of its nearest point
STRETCHED_P999_MOST = 4.0  # a drawn frame whose edges' p99.9 over their drawn rest is past this is torn: the
# inside gate's `stretched` (#223 cbulk, 12-18, against each edge's drawn rest at walk frames: the bind's raw
# triangles 5.2 to 6.5 and its fill 2.5 to 3.5 on a, b and c; the keep-outs took c's coat at frames 180 and 246, as
# the film crumpled it, to 4.7 and 5.0 and b's jacket at frames 3 and 33 to 10.6 and 9.9; a's puffer 3.3 and 3.9)
EDGE_TORN = 2.0  # a drawn edge past this times its drawn rest is counted torn (`drawn_stretch`)
EDGE_LEAST_M = 0.0005  # ... of the edges at least this long at rest (the welded model's slivers)
SIDES = ("left", "right")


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
                  same=SAME_SKIN_M, contact=CONTACT_M, parts=None, outer=None, sheets=None, hood=None):
    """Which `points` (their closest skin `places` and its `normals`) lie inside the garment `under` (its drawn points
    and faces): their way out meets it past `contact` and within `reach`, over skin within `same` of their own and,
    with `parts` (the points' bones, the under garment's points' bones, the bones' parents and limbs: `parts_of`,
    `limbs_of`, and the bones of the points' closest skin), on the same body part as the met face's first corner and
    as the skin read (`same_part`), or within its cloth (the way out leaves it through the face met: its faces turn
    out of the cloth, each wall's away from the other). With `outer` (the under garment's faces on its outer wall,
    `outer_walls`) a way out met by an outer wall facing it enters the cloth from outside: never inside it. With
    `sheets` (the points' own sheet and the under garment's, (points, faces) each, as the run left them at the frame)
    a point the run lays under the under garment where its way out met it, or hidden under it where its own sheet
    was cut away (`run_lays_under`), is never inside it: that garment lies over it there. With `hood` (the under
    garment's points that are its hood, `hood_of`) a way out met by a hood face is covered by the hood, never inside
    it."""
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
    if hood is not None:
        near &= ~hood[under_faces[met, 0]]
    hits, rays = hits[near], rays[near]
    if sheets is not None and len(rays):
        kept = ~run_lays_under(points[rays], hits, normals[rays], *sheets)
        hits, rays = hits[kept], rays[kept]
    if len(rays):
        hit_places = skin_places(hits, skin, faces)[0]
        inside[rays[np.linalg.norm(hit_places - places[rays], axis=1) < same]] = True
    return inside


def run_lays_under(points, met, ways, own, under):
    """Which `points` the run lays under the garment `under` (its sheet, (points, faces)) where their way out (`ways`)
    `met` its drawn model: their `own` sheet's closest place lies under the under garment's sheet, along its normals
    at its closest place to the place met (as `sheet_bound.kept_off_under` reads its own sheet), or they are
    `hidden_under` it (no own sheet near them, their way out meeting the under sheet). The sims keep the sheets
    apart and in their order, so such a point lies under a part of the garment under that lies over its own: b's hood
    lying out over his jacket's collar (#223 12-20; read off the under sheet's place closest to the point itself, the
    hoodie's neck under the collar, not the hood met over it, every collar point read as over it). Read as inside the
    hoodie, the collar was pushed out through the hood by `sheet_bound.kept_out_of_drawn` and its neighbours after
    it, read after read: 166 s a frame at walk frame 0 against 10 s for every other keep, the bind's 16 pods past
    their 120 minutes."""
    own_places = generated_body.Surface(*own).closest(points)[0]
    places, triangles, shares, _ = generated_body.Surface(*under).closest(met)
    point_normals = np.asarray(trimesh.Trimesh(under[0], under[1], process=False).vertex_normals)
    normals = np.einsum("pk,pka->pa", shares, point_normals[np.asarray(under[1])[triangles]])
    return (np.einsum("pa,pa->p", own_places - places, normals) < 0.0) | hidden_under(points, ways, own_places, under)


def hidden_under(points, ways, own_places, under, reach=UNDER_REACH_M, own_reach=OWN_SHEET_REACH_M):
    """Which `points` lie hidden under the garment `under` (its sheet, (points, faces)) where their own garment's sheet
    was cut away: their own sheet's closest place (`own_places`) farther than `own_reach` off them, and their way out
    (`ways`) meeting the under sheet within `reach` or their closest place on it lying over them (along its normals
    there: of b's collar points still read inside his hoodie at walk frame 0, 995 of 1,347 lay under the hoodie's
    sheet so, 2 cm at the median, their own sheet 4.4 cm off, and only 70 met it along their skin's normal within
    3 cm). Such a point is drawn from its neighbours, not carried by a sheet
    of its own, and the under garment's sheet lies over it: b's jacket's collar behind his neck, its sheet cut away
    where his worn-in hood lies (`layered.in_hood`), the hood passing through the collar's wall 13 to 16 cm under its
    top. Pushed out through the hood (`sheet_bound.kept_out_of_drawn`, `kept_off_under`), some 4,000 collar points a
    frame tore the collar (the drawn edges' p99.9 24 to 57 over their rest) and each frame took 166 to 512 s (#223
    12-20). A point with its own sheet within `own_reach` is never hidden here: the sheets' order says where it lies
    (`run_lays_under`), and the bind and the gate read it as before."""
    hidden = np.zeros(len(points), bool)
    alone = np.flatnonzero(np.linalg.norm(own_places - points, axis=1) > own_reach)
    if not len(alone):
        return hidden
    mesh = trimesh.Trimesh(under[0], under[1], process=False)
    hits, rays, _ = mesh.ray.intersects_location(points[alone], ways[alone], multiple_hits=False)
    met = np.linalg.norm(hits - points[alone][rays], axis=1) < reach
    hidden[alone[rays[met]]] = True
    places, triangles, shares, _ = generated_body.Surface(*under).closest(points[alone])
    normals = np.einsum("pk,pka->pa", shares, np.asarray(mesh.vertex_normals)[np.asarray(under[1])[triangles]])
    hidden[alone[np.einsum("pa,pa->p", points[alone] - places, normals) < 0.0]] = True
    return hidden


def hood_of(name, rest, skin, weights, joints, names):
    """Which of a drawn garment's points are its hood, None for a garment with none (`worn.hooded`): its `rest` (drawn
    on the posed `skin` of `joints`, `weights` its skin's, `names` its bones') in the hood's region as its own draw
    rules it (`sheet_bound.ruled`'s "hood", `worn.hood_band`: behind the neck, down its drape) and every point of it
    over the neck joint within worn.HOOD_HALF_M of the neck's axis (the hood folds over the collar from the neck's
    base, `worn.fold_line`; above the base a hooded garment is its hood all round, its open front at the throat too).
    The hood is the one part of a garment that may lie over the garment worn over it (`worn.lying_over`,
    `layered.hoods_held`): b's hood lies out over his jacket's collar (his photo). A jacket point whose way out met
    it was read inside his hoodie and pushed out through the hood by `sheet_bound.kept_out_of_drawn`, its
    neighbours carried into the hood's other walls read and pushed again: 408 to 479 collar points read inside at
    walk frames 0, 75 and 150 (338, 325 and 410 of them meeting the hood so, 52 to 94 its band behind the neck
    alone), 15,000 to 35,000 points moved over 1 cm, the drawn p99.9 1.8 before the keep and 3.5, 6.6 and 9.1 after
    (#223 12-20)."""
    if not worn.hooded(name):
        return None
    from tools.characters.generated import sheet_bound  # it imports this module (through surface_carry)
    regions = sheet_bound.ruled(rest, sheet_bound.labelled(rest, skin, weights, names), ("hood",), joints, names)
    _, height, radius = worn.around_neck(rest, joints[names.index("Neck1")][:3, 3])
    return (regions == sheet_bound.REGIONS.index("hood")) | ((height >= 0.0) & (radius < worn.HOOD_HALF_M))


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


def inside_shoes(points, shoes, contact=CONTACT_M, reach=SHOE_REACH_M):
    """Which `points` lie inside the drawn `shoes` (their points and outward point normals, posed) farther than
    `contact` under the surface: read along the normal of the shoe point nearest each, within `reach` of it."""
    return shoe_depths(points, shoes, reach)[0] > contact


def shoe_depths(points, shoes, reach=SHOE_REACH_M):
    """How deep each of `points` lies under the drawn `shoes`' surface (their points and outward point normals,
    posed, `shoes_posed`), read along the normal of the shoe point nearest it, never less far out than it lies outside
    every shoe's convex hull (`hulls_off`: the shoe lies inside its hull), and that normal: (depths, m, 0 or less
    outside or farther than `reach` off the shoe; normals, zero there)."""
    surface, normals, hulls = shoes
    distance, nearest = cKDTree(surface).query(points, distance_upper_bound=reach)
    near = distance < np.inf
    depths, ways = np.zeros(len(points)), np.zeros((len(points), 3))
    ways[near] = normals[nearest[near]]
    depths[near] = np.minimum(-np.einsum("ij,ij->i", points[near] - surface[nearest[near]], ways[near]),
                              -hulls_off(points[near], hulls))
    return depths, ways


def hulls_off(points, hulls):
    """How far each of `points` lies outside every one of the convex `hulls` (each its facets' outward plane
    equations, `shoes_posed`), read as its farthest facet plane (m, at most its distance to the hull; 0 or less
    inside one)."""
    off = np.full(len(points), np.inf)
    for planes in hulls:
        off = np.minimum(off, (points @ planes[:, :3].T + planes[:, 3]).max(axis=1))
    return off


def shoes_of(folder):
    """The worn shoes (`folder`'s shoe_<side>_render.glb and _skin.npz, `shoes.py`'s), joined: (points at the bind,
    faces, each point's joints and shares, each point's shoe)."""
    points, faces, joints, shares, sides, first = [], [], [], [], [], 0
    for number, side in enumerate(SIDES):
        mesh = trimesh.load(pathlib.Path(folder) / f"shoe_{side}_render.glb", force="mesh", process=False)
        skin = np.load(pathlib.Path(folder) / f"shoe_{side}_skin.npz")
        points.append(np.asarray(mesh.vertices, float))
        faces.append(np.asarray(mesh.faces) + first)
        joints.append(np.asarray(skin["joints"]))
        shares.append(np.asarray(skin["shares"], float))
        sides.append(np.full(len(mesh.vertices), number))
        first += len(mesh.vertices)
    return (np.concatenate(points), np.concatenate(faces), np.concatenate(joints), np.concatenate(shares),
            np.concatenate(sides))


def shoes_posed(shoes, world, binds):
    """The joined `shoes` (`shoes_of`; without its points' shoes, one shoe) skinned to one frame's joint `world`s from
    their `binds`: (points, outward point normals, each shoe's convex hull as its facets' outward plane equations)."""
    from scipy.spatial import ConvexHull
    from tools.characters.generated.shoes import skinned
    points, faces, joints, shares = shoes[:4]
    sides = shoes[4] if len(shoes) > 4 else np.zeros(len(points), int)
    posed = skinned(points, joints, shares, world[None], binds)[0]
    hulls = [ConvexHull(posed[sides == side]).equations for side in np.unique(sides)]
    return posed, np.asarray(trimesh.Trimesh(posed, faces, process=False).vertex_normals), hulls


def rest_edges(rest, faces, least=EDGE_LEAST_M):
    """A drawn garment's edges at least `least` long at its drawn `rest` and those lengths: (edges, lengths)."""
    edges = np.unique(np.sort(np.asarray(faces)[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0)
    lengths = np.linalg.norm(rest[edges[:, 0]] - rest[edges[:, 1]], axis=1)
    return edges[lengths >= least], lengths[lengths >= least]


def drawn_stretch(frame, edges, lengths):
    """One saved drawn `frame`'s edges (`rest_edges`) over their drawn rest: (p99.9, how many past EDGE_TORN)."""
    ratios = np.linalg.norm(frame[edges[:, 0]] - frame[edges[:, 1]], axis=1) / lengths
    return float(np.quantile(ratios, 0.999)), int((ratios > EDGE_TORN).sum())


def stretched_count(frame, edges, lengths):
    """The drawn edges counted torn at one saved `frame` (`drawn_stretch`): those past EDGE_TORN when its p99.9 is
    past STRETCHED_P999_MOST, else none."""
    p999, torn = drawn_stretch(frame, edges, lengths)
    return torn if p999 > STRETCHED_P999_MOST else 0


def frame_counts(drawn, faces_of, skin, faces, hidden, names, parts=None, walls=None, shoes=None, sheets=None,
                 hoods=None):
    """One frame's counts: {name: {"skin": points inside the skin, "under <name>": points inside each one under it,
    with `shoes` (`shoes_posed`) "shoes": points inside them}}, and the places of the points counted (for where they
    are); with `parts` ({name: its points' bones}, "parents"
    and "limbs": the bones' parents and limbs, "skin": each skin point's bone) a garment under on another body part counts only where passed
    through; with `walls` ({name: its faces on its outer wall}) never where the way out enters it from outside; with
    `sheets` ({name: its sheet at the frame, (points, faces)}) never where the run lays the point under it; with
    `hoods` ({name: its hood's points or None, `hood_of`}) never where its way out meets the hood."""
    counts, where = {}, []
    for number, name in enumerate(names):
        places, normals, _ = skin_places(drawn[name], skin, faces)
        skin_parts = None if parts is None else parts["skin"][cKDTree(skin).query(places)[1]]
        inside = inside_body(drawn[name], skin, faces, hidden)
        record = {"skin": int(inside.sum())}
        where.append(drawn[name][inside])
        if shoes is not None:
            in_shoes = inside_shoes(drawn[name], shoes)
            record["shoes"] = int(in_shoes.sum())
            where.append(drawn[name][in_shoes])
        for under in names[:number]:
            pair = None if parts is None else (parts[name], parts[under], parts["parents"], parts["limbs"],
                                               skin_parts)
            inside = under_garment(drawn[name], places, normals, drawn[under], faces_of[under], skin, faces,
                                   parts=pair, outer=None if walls is None else walls[under],
                                   sheets=None if sheets is None else (sheets[name], sheets[under]),
                                   hood=None if hoods is None else hoods[under])
            record[f"under {under}"] = int(inside.sum())
            where.append(drawn[name][inside])
        counts[name] = record
    return counts, np.concatenate(where)


def drawn_numbers(numbers, film_start):
    """Of the run frames `numbers` (from the clip's start), those a picture draws: frame 0 (the stills,
    blender_render's `staged_at(state, 0)`) and the film's from `film_start` on (render_input.film_indices). The cloth
    settles through the rest and the bridge between them, which nothing draws: b's jacket was refused at frame 8 of
    that settle, stretched 4.08 there and within its sheet's at every drawn frame (#223 12-20)."""
    return [number for number in numbers if number == 0 or number >= film_start]


def drawn_inside(body_path, bound, out_path, names, share=None, shoes=None, run=None):
    """`drawn_inside` (module docstring): every drawn frame's counts written to `out_path`; the total returned. Under
    SCORE_SHARE="k/n" (`sheet_bound.shared_frames`) only frames k, k+n, ... are counted, into <out_path's stem>_part<k>
    beside it, for `joined` (the person route's inside step: one pod took 48 minutes on c's 299-frame walk). With
    `shoes` (the worn shoes' folder) each garment's points inside them are counted too (`inside_shoes`). With `run`
    (the run's npz) a point is never counted inside a garment its sheet lies under there (`run_lays_under`)."""
    from tools.characters.generated.sheet_bound import shared_frames
    body = np.load(body_path)
    garments = {name: np.load(pathlib.Path(bound) / f"{name}_bound.npz") for name in names}
    faces_of = {name: np.asarray(garment["faces"]) for name, garment in garments.items()}
    # read once: an npz key reads its whole array, every frame (a's 299-frame walk read 2.6 GB a frame, 7 s each, and grew to 40 GB)
    frames_of = {name: garment["frames"] for name, garment in garments.items()}
    rested = {name: rest_edges(np.asarray(garment["rest"], float), faces_of[name]) for name, garment in garments.items()}
    numbers, part = shared_frames(len(frames_of[names[0]]), share)
    numbers = drawn_numbers(numbers, int(body["film_start"]))
    skins = body["frames"]
    start, skin_faces = int(body["clip_start"]), np.asarray(body["faces"])
    bones = [str(bone) for bone in body["names"]]
    hidden = hidden_faces(np.asarray(body["weights"], float), bones, skin_faces)
    posed, joints = layered.pictured_pose(body)
    hoods = {name: hood_of(name, np.asarray(garment["rest"], float), posed, body["weights"], joints, bones)
             for name, garment in garments.items()}
    parts = {name: parts_of(np.asarray(garment["rest"], float), posed, body["weights"])
             for name, garment in garments.items()}
    parts["parents"] = np.where(np.asarray(body["parents"]) < 0, np.arange(len(body["parents"])), body["parents"])
    parts["limbs"] = limbs_of(bones, parts["parents"])
    parts["skin"] = np.asarray(body["weights"]).argmax(axis=1)
    walls = {name: outer_walls(np.asarray(garment["rest"], float), faces_of[name], posed, skin_faces)
             for name, garment in garments.items()}
    found = {name: {} for name in names}
    worst = {}
    worn = None if shoes is None else shoes_of(shoes)
    sheet_frames, sheet_faces = {}, {}
    if run is not None:
        ran = np.load(run)
        sheet_frames = {name: ran[name] for name in names}  # read once, every frame (as `frames_of`)
        sheet_faces = {name: np.asarray(ran[f"{name}/faces"]).astype(np.int64) for name in names}
    worlds, binds = np.asarray(body["worlds"], float), np.asarray(body["joints"], float)
    for frame in numbers:
        skin = np.asarray(skins[min(start + frame, len(skins) - 1)], float)
        drawn = {name: np.asarray(frames_of[name][frame], float) for name in garments}
        posed = None if worn is None else shoes_posed(worn, worlds[min(start + frame, len(worlds) - 1)], binds)
        sheets = None if run is None else {name: (np.asarray(sheet_frames[name][frame], float), sheet_faces[name])
                                           for name in names}
        counts, where = frame_counts(drawn, faces_of, skin, skin_faces, hidden, names, parts, walls, posed, sheets,
                                     hoods)
        for name in names:
            counts[name]["stretched"] = stretched_count(drawn[name], *rested[name])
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
    return summed(found, worst, numbers, out_path,
                  drawn_numbers(range(len(frames_of[names[0]])), int(body["film_start"])))


def summed(found, worst, numbers, out_path, expected=None):
    """The counts `found` ({garment: {key: a count a frame of `numbers`}}) written to `out_path` with each one's
    standing (frame 0's, when counted) and most, the `worst` frame and the total, and the whole run's frames a
    picture draws (`expected`, `drawn_numbers`, for `joined`), the gate's line printed; the total returned."""
    total = sum(sum(values) for record in found.values() for values in record.values())
    first = numbers.index(0) if 0 in numbers else None
    record = {"numbers": list(numbers), "garments": found,
              "standing": {name: {key: values[first] for key, values in kinds.items()}
                           for name, kinds in found.items()} if first is not None else {},
              "most": {name: {key: max(values) for key, values in kinds.items()} for name, kinds in found.items()},
              "worst": worst, "total": int(total)}
    if expected is not None:
        record["expected"] = list(expected)
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out_path).write_text(json.dumps(record))
    print(json.dumps({"standing": record["standing"], "most": record["most"], "worst": worst}), flush=True)
    print(f"DRAWN INSIDE {total}", flush=True)
    return total


def joined(out_path, parts):
    """<out_path> from its `parts` shares' part files (`drawn_inside` under SCORE_SHARE): every frame's counts in run
    order, the worst frame of all; refused unless the parts hold every frame a picture draws once (their `expected`;
    parts written without it, every frame: b's join refused the drawn frames alone, #223 12-20); the parts removed."""
    out_path = pathlib.Path(out_path)
    paths = [out_path.with_name(f"{out_path.stem}_part{part}{out_path.suffix}") for part in range(parts)]
    pieces = [json.loads(path.read_text()) for path in paths]
    numbers = [number for piece in pieces for number in piece["numbers"]]
    order = np.argsort(numbers, kind="stable")
    if sorted(numbers) != pieces[0].get("expected", list(range(len(numbers)))):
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
    given, words = sys.argv[1:], {"--shoes": None, "--run": None}
    for word in words:
        if word in given:
            at = given.index(word)
            words[word], given = given[at + 1], given[:at] + given[at + 2:]
    if len(given) < 4:
        raise SystemExit(__doc__)
    drawn_inside(given[0], given[1], given[2], given[3:], shoes=words["--shoes"], run=words["--run"])


if __name__ == "__main__":
    main()
