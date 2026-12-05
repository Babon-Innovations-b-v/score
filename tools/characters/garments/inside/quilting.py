"""A quilted garment's two layers, numpy only (#223 garm51): imported by drape.py in Newton's Python and by the
garments test in score's.

Experimental, out of the route (#223 garm54): a drape job asks for it only with a garment's `quilt`, and the people
route's puffer is one cloth again. In a's full run (garm51) the two-cloth puffer fell 1.15 m off her and dragged her
tee and jeans down with it; its collar fronts' shells had been held on the body's side of the lining (the panel's
outside then read off the box mesh as laid, now off its pattern's placement), and with that fixed, sewn alone on her
it still folds its fronts over (a third to a half of each front's shell nearer her skin than its lining) and sinks
37 cm in her turn. Proven when a quilted puffer sewn over her tee and jeans passes the walk gates.

A down puffer is a shell and a lining stitched together along its channel lines, the down between them pushing the
shell out. Cut as one cloth, a's puffer hung flat as a shirt jacket. Newton's VBD has no inner pressure or volume for
cloth, and GarmentCode no quilting; a single cloth given curved rests between the lines is pulled flat by its own
hanging weight (some 1.5 N/m of tension against a down panel's 1.4e-4 N m bending). So a quilted panel is two
cloths here: its lining at the flat panel, carrying the garment's tension, and its shell, whose rest is the flat panel
puffed out between the lines (`loft_heights`) and eased to the lining at the panel's edges (`edge_taper`), each of its
points tied to the lining point under it by the down (a spring at its loft) and shared with the lining on a line or an
edge. The shell's extra width between the lines and its curved rests (`dihedral_angles` of the puffed rest) bulge it
out, the lines crease it, and both come from the sim, so they move with the body rather than being drawn on.
"""
import numpy as np

LEAST_LOFT_M = 1e-4  # a point lofted less than this is on a line or an edge: the shell and the lining share it
# The down holds the shell at its loft as a spring per shell point, stiff enough that the shell's own weight presses it
# this share of its loft in (five times its weight, a walk's jolt, half its loft). No measured compression of a down
# panel's fill under a few grams was found: a gap named here, not a measurement; a softer tie lets the shell swim on
# the lining as she walks, a stiffer one only slows the solve.
DOWN_SAG = 0.1
# The down between the shell and the lining: a shell point is never let nearer its lining than this share of its loft
# (pressed flat, a down channel keeps some of its fill's height; a distance spring alone holds the shell as readily on
# the body's side of its lining as off it).
DOWN_FLOOR = 0.25
STANDARD_GRAVITY = 9.80665  # m/s2


def loft_heights(along, lines, loft):
    """Each point's loft (the shell's height over the lining) at `along` (its place across the channels), between
    the stitch `lines` (sorted or not, the panel's first and last channel edges among them): a circular arc over each
    channel, its sagitta `loft` (at most half the channel's width) at the channel's middle, nothing on a line and
    nothing outside the outermost lines."""
    along = np.asarray(along, dtype=float)
    lines = np.sort(np.asarray(lines, dtype=float))
    index = np.clip(np.searchsorted(lines, along), 1, len(lines) - 1)
    low, high = lines[index - 1], lines[index]
    chord = high - low
    sagitta = np.minimum(float(loft), chord / 2.0)
    radius = (chord ** 2 / 4.0 + sagitta ** 2) / (2.0 * np.maximum(sagitta, 1e-12))
    off = along - (low + high) / 2.0
    heights = np.sqrt(np.maximum(radius ** 2 - off ** 2, 0.0)) - (radius - sagitta)
    within = (along >= lines[0]) & (along <= lines[-1]) & (chord > 0.0)
    return np.where(within, np.maximum(heights, 0.0), 0.0)


def edge_distances(flat, faces):
    """Each point's distance (in `flat`'s units) to its panel's edge on the flat panel: to the nearest edge used by
    one of the panel's triangles alone (`faces`, indices into `flat`)."""
    flat = np.asarray(flat, dtype=float)[:, :2]
    faces = np.asarray(faces, dtype=np.int64)
    sides = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    unique, counts = np.unique(sides, axis=0, return_counts=True)
    rim = unique[counts == 1]
    if not len(rim):
        return np.full(len(flat), np.inf)
    start, end = flat[rim[:, 0]], flat[rim[:, 1]]
    along = end - start
    length = np.einsum("ij,ij->i", along, along)
    offsets = flat[:, None, :] - start[None, :, :]
    share = np.clip(np.einsum("pij,ij->pi", offsets, along) / np.where(length > 0.0, length, 1.0), 0.0, 1.0)
    return np.linalg.norm(offsets - share[:, :, None] * along[None], axis=2).min(axis=1)


def edge_taper(distance, reach):
    """The share of its loft a point keeps at `distance` from its panel's edge: a quarter circle from none on the edge
    to all at `reach` and past it (a seam stitches the shell to the lining, as a line does)."""
    share = np.clip(np.asarray(distance, dtype=float) / float(reach), 0.0, 1.0)
    return np.sqrt(1.0 - (1.0 - share) ** 2)


def dihedral_angles(points, edges):
    """Each bending edge's angle as Newton's builder reads a rest angle off its points (add_edges): `edges` rows of
    (opposite 1, opposite 2, edge start, edge end), the triangles (o1, start, end) and (o2, end, start)."""
    points = np.asarray(points, dtype=float)
    edges = np.asarray(edges, dtype=np.int64)
    first, second, start, end = (points[edges[:, column]] for column in range(4))

    def unit(vectors):
        length = np.linalg.norm(vectors, axis=1, keepdims=True)
        return vectors / np.where(length > 0.0, length, 1.0)

    normal_one = unit(np.cross(start - first, end - first))
    normal_two = unit(np.cross(end - second, start - second))
    along = unit(end - start)
    cosine = np.clip(np.einsum("ij,ij->i", normal_one, normal_two), -1.0, 1.0)
    sine = np.einsum("ij,ij->i", np.cross(normal_one, normal_two), along)
    return np.arctan2(sine, cosine)


def copy_lofts(record, quilt):
    """Each panel copy's loft (m) in a garment record (pattern.py's npz, flat in cm): over each panel the quilt names
    (`quilt["panels"]`: {name: {"axis": the flat axis across its channels, "lines_cm": its stitch lines and channel
    ends there}}), `loft_heights` at `quilt["loft_m"]` eased to its edges over `quilt["reach_m"]`; nothing elsewhere."""
    flat, panel, faces = np.asarray(record["flat"], dtype=float), record["panel"], np.asarray(record["faces"])
    names = [str(name) for name in record["panel_names"]]
    lofts = np.zeros(len(flat))
    for name, cut in quilt["panels"].items():
        number = names.index(name)
        mine = np.flatnonzero(panel == number)
        local = {copy: index for index, copy in enumerate(mine)}
        own = faces[panel[faces[:, 0]] == number]
        distances = edge_distances(flat[mine], np.vectorize(local.get)(own)) * 0.01
        heights = loft_heights(flat[mine, cut["axis"]] * 0.01, np.asarray(cut["lines_cm"]) * 0.01, quilt["loft_m"])
        lofts[mine] = heights * edge_taper(distances, quilt["reach_m"])
    return lofts


def flat_winding(flat, faces):
    """Each triangle's signed area on its flat panel, doubled (positive wound anticlockwise)."""
    corners = np.asarray(flat, dtype=float)[:, :2][np.asarray(faces)]
    first, second = corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    return first[:, 0] * second[:, 1] - first[:, 1] * second[:, 0]


def outward_signs(points, welded, flat, faces, panel, skin_near):
    """Each panel's side of its flat panel the body is not on, +1 or -1: whether the flat panel's own normal (its
    triangles' winding on the flat panel) points away from the body where the cloth is laid (`points`, the box mesh's,
    `welded` its triangles there; `skin_near`: points -> the nearest skin point to each), by most of its area."""
    points, flat = np.asarray(points, dtype=float), np.asarray(flat, dtype=float)[:, :2]
    laid = points[welded]
    normals = np.cross(laid[:, 1] - laid[:, 0], laid[:, 2] - laid[:, 0])
    centres = laid.mean(axis=1)
    away = np.einsum("ij,ij->i", normals, centres - skin_near(centres))
    winding = flat_winding(flat, faces)
    owner = panel[faces[:, 0]]
    signs = {}
    for number in np.unique(owner):
        mine = owner == number
        signs[int(number)] = 1.0 if np.sum(np.sign(winding[mine]) * away[mine]) >= 0.0 else -1.0
    return signs


def layers_of(record, quilt):
    """A record's quilted cloth (`quilt` as `copy_lofts` reads it, or None): (each copy's loft (m), each box point's
    shell point (its own number past the record's points, or -1 where the shell and lining share it), which triangles
    are quilted, the shell's triangles on the box points and shell points). A box point any of whose copies lies on a
    line or an edge is shared."""
    count, faces, box = len(record["points"]), np.asarray(record["faces"]), np.asarray(record["box"])
    if not quilt:
        return np.zeros(len(box)), np.full(count, -1), np.zeros(len(faces), bool), np.zeros((0, 3), np.int64)
    lofts = copy_lofts(record, quilt)
    least = np.full(count, np.inf)
    np.minimum.at(least, box, lofts)
    lofted = np.flatnonzero(np.isfinite(least) & (least > LEAST_LOFT_M))
    shell_of = np.full(count, -1)
    shell_of[lofted] = count + np.arange(len(lofted))
    names = [str(name) for name in record["panel_names"]]
    quilted = np.isin(record["panel"][faces[:, 0]], [names.index(name) for name in quilt["panels"]])
    welded = box[faces[quilted]]
    return lofts, shell_of, quilted, np.where(shell_of[welded] >= 0, shell_of[welded], welded)


def box_lofts(record, lofts):
    """Each box point's loft: the least of its copies' (a point shared across a seam lies on both panels' edges)."""
    least = np.full(len(record["points"]), np.inf)
    np.minimum.at(least, np.asarray(record["box"]), lofts)
    return np.where(np.isfinite(least), least, 0.0)


def panel_signs(record, copies, skin):
    """`outward_signs` of a record's panels where GarmentCode places each flat panel round the body (`copies`, the
    record's copies in metres at the garment's offset) round the body's `skin` points: a panel's outside is its own,
    so it is read where each panel lies flat and whole, never off the box mesh as laid (laid out, a's puffer's collar
    fronts were voted inward by their far triangles, so their shells were held on the body's side of the lining and
    the jacket fell off her, garm51)."""
    from scipy.spatial import cKDTree
    tree, skin = cKDTree(skin), np.asarray(skin, dtype=float)
    faces = np.asarray(record["faces"])
    return outward_signs(copies, faces, record["flat"], faces, record["panel"],
                         lambda centres: skin[tree.query(centres)[1]])


def shell_laid(points, welded, record, copies, lofts, shell_of, quilted, skin):
    """The shell's points laid over the lining's (`points`, the box mesh's as laid): each its loft out along the
    lining's normal there, turned away from the body (`panel_signs`), its quilted triangles' alone."""
    signs = panel_signs(record, copies, skin)
    faces, flat = np.asarray(record["faces"])[quilted], np.asarray(record["flat"], dtype=float)
    laid = points[welded[quilted]]
    normals = np.cross(laid[:, 1] - laid[:, 0], laid[:, 2] - laid[:, 0])
    winding = np.sign(flat_winding(flat, faces))
    outward = normals * (winding * [signs[int(number)] for number in record["panel"][faces[:, 0]]])[:, None]
    summed = np.zeros_like(points)
    for corner in range(3):
        np.add.at(summed, welded[quilted][:, corner], outward)
    lofted = np.flatnonzero(shell_of >= 0)
    lofted = lofted[np.argsort(shell_of[lofted])]
    unit = summed[lofted] / np.maximum(np.linalg.norm(summed[lofted], axis=1, keepdims=True), 1e-12)
    return points[lofted] + unit * box_lofts(record, lofts)[lofted][:, None]


def lining_signs(record, copies, quilted, skin):
    """Each quilted lining triangle's sign that turns its normal (its corners' winding as laid) away from the body."""
    signs = panel_signs(record, copies, skin)
    faces = np.asarray(record["faces"])[quilted]
    winding = np.sign(flat_winding(record["flat"], faces))
    return winding * np.array([signs[int(number)] for number in record["panel"][faces[:, 0]]])


def hinge_pairs(faces):
    """Each inner edge of `faces` with its two triangles' far corners, as Newton's (o1, o2, v1, v2) rows."""
    found, rows = {}, []
    for face in np.asarray(faces):
        for corner in range(3):
            one, other, far = face[corner], face[(corner + 1) % 3], face[(corner + 2) % 3]
            key = (min(one, other), max(one, other))
            if key in found:
                rows.append((found.pop(key), far, key[0], key[1]))
            else:
                found[key] = far
    return np.array(rows, dtype=np.int64).reshape(-1, 4)


def shell_hinges(record, lofts, shell_of, quilted, copies, skin):
    """The shell's bending edges inside each quilted panel (on its particles: a shell point, or the box point it
    shares with the lining) and their rest angles off the panel puffed out away from the body (`panel_signs`)."""
    signs = panel_signs(record, copies, skin)
    copies = np.asarray(record["faces"])[quilted]
    side = np.array([signs.get(int(number), 1.0) for number in record["panel"]])
    puffed = np.c_[np.asarray(record["flat"], dtype=float) * 0.01, side * lofts]
    hinges = hinge_pairs(copies)
    box = np.asarray(record["box"])[hinges]
    return np.where(shell_of[box] >= 0, shell_of[box], box), dihedral_angles(puffed, hinges)


def down_ties(record, lofts, shell_of, masses, gravity=STANDARD_GRAVITY, sag=DOWN_SAG):
    """The down's springs: (lining point, shell point, rest length (its loft), stiffness) rows, each stiff enough that
    its shell point's weight (`masses`, per particle) presses it `sag` of its loft in."""
    lofted = np.flatnonzero(shell_of >= 0)
    rest = box_lofts(record, lofts)[lofted]
    return [(int(lining), int(shell_of[lining]), float(length), float(masses[shell_of[lining]] * gravity / (sag * length)))
            for lining, length in zip(lofted, rest)]
