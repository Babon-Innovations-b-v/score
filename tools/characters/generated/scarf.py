"""A scarf wound round the neck made clean from what the route already holds (#223 scarf, 2026-12-16): her body's
neck, the garment under it, and the scarf piece cut out of her full-person model (`worn.piece_of`), carried onto her
body (`surface_carry`), for the outline of its two hanging ends and its paint.

The cut piece is not a wearable scarf: c's stopped as two strips at 1.47 m under her hair with no wrap round the neck
(rim 9.96 m, 1.8 times a clean band's, 78 loose bits), so its sheet closed it behind the neck as a flat flange
over the coat's collar (`layered.behind_neck`) and lay 3.2 cm off it (p90 5.5). The scarf is made again as one band
swept along one line:

1. `ends_of`: each hanging end's middle line (x, z by height, smoothed) and bottom, and the band's width (the median
   of the two ends' widths), read off the piece below the shoulders.
2. `centre_line`: up the left end, over the collarbone, round the back of the neck at `wrap_height` (its top edge at
   the top of the coat's collar behind the neck, so the wrap lies under it: a scarf at the back of the neck stays
   under the coat's collar, `worn.hooded`) and down the right end, through a smooth spline, at even steps.
3. `band_of`: a closed rounded band (its section a stadium the knit's build thick, `sheet_bound.FABRIC`'s cloth and
   relief: the cables stand proud of the cloth), its inner face laid CLEAR_M on the garment under it and the skin
   (`laid`, read along each section's normal; the piece's own depth is TRELLIS.2's, its ends 5 to 8 cm off her chest), its hanging ends falling straight from the bust down
   (`hung`), each end capped.
4. `painted`: its paint projected from the piece's outermost wall along the band's normal (the cables come out as the
   library's `paint_bump` relief from it), the unseen wrap painted on from the ends' rows.

    python -m tools.characters.generated.scarf <piece glb> <under glb> <shod npz> <coat glb> <out glb> [<cloth>]
        (cloth a `sheet_bound.FABRIC` name, chunky_knit by default): <out glb> and <out>.json (its measures).
"""
import json
import pathlib
import sys

import numpy as np
import trimesh
from PIL import Image
from scipy.interpolate import splev, splprep
from scipy.ndimage import gaussian_filter1d

STEP_M = 0.005  # the band's steps along its line
SECTION = 32  # points round its section
ENDS_TOP_BELOW_M = 0.04  # a hanging end is read off the piece up to this under the shoulders' joints
SLICE_M = 0.01  # the piece read in level slices this thick
SMOOTH_M = 0.04  # an end's middle line smoothed over this
WRAP_TURNS = (0.0, 45.0, 90.0, 135.0, 180.0)  # the wrap's points round the neck, degrees from +x to the back (-z)
# (points in front of the neck's sides bent the band sideways over the collarbones, folded into pleats there)
TURN_M = 0.12  # the band's normal turns from the hanging ends' to the wrap's over this much of its length
CLEAR_M = 0.004  # the band's inner face laid this far out of the garment under it and the skin
REACH_M = 0.3  # the under surfaces are looked for along a section's normal this far behind it
PAST_M = 0.02  # ... and this far past it (a surface farther out is another part's: the shoulder beside the neck)
NECK_REACH_M = 0.12  # the wrap's under surface is read this far out from the neck's axis (past it the shoulders)
STAND = 0.5  # the wrap's normal this share level out of the skin's way (a knit wrap stands against the neck: laid on
# the shoulders' slope alone it lay out flat as a ruff past the coat's collar)
LAYING_ROUNDS = 4  # the band laid on what is under it and hung, this many times
TEXTURE = (2048, 128)  # the paint's rows along the band and columns across it
EDGE_READ = 0.85  # the paint read this share of the half width out (at the piece's rim the rays met the roll-neck's
# navy and the skin's pink painted on its edge)
REPEAT_M = 0.12  # the unseen wrap's paint repeats the ends' rows over this length under the shoulders
PAINT_OFF = 20.0  # a texel read this far off the band's median paint (CIELAB) is another garment's: the roll-neck's
# navy painted on the piece's rim (L under 40 against the knit's 64 to 75, p10 to p90; #223 12-17)


def mesh_of(path):
    """A glb as one mesh, as stored."""
    return trimesh.load(path, force="mesh", process=False)


def neck_axis(joints):
    """The neck's axis: (its foot, its top), the Neck1 and Head joints."""
    return joints["Neck1"], joints["Head"]


def ends_of(piece, shoulders_y, slice_m=SLICE_M, below=ENDS_TOP_BELOW_M, smooth=SMOOTH_M):
    """Each hanging end of the piece (left, x > 0, then right), read in level slices up to `below` under the shoulders:
    ({"y": heights top down, "x", "z": its middle there, "bottom": its lowest point's height}, ...), and the band's
    width (the median across both ends of each slice's x spread)."""
    points = np.asarray(piece.vertices)
    top = shoulders_y - below
    ends, widths = [], []
    for side in (1.0, -1.0):
        own = points[side * points[:, 0] > 0.0]
        bottom = own[:, 1].min()
        heights = np.arange(top, bottom + slice_m, -slice_m)
        rows = []
        for height in heights:
            level = own[np.abs(own[:, 1] - height) < slice_m / 2]
            if len(level) < 3:
                continue
            rows.append((height, level[:, 0].mean(), (level[:, 2].min() + level[:, 2].max()) / 2))
            widths.append(level[:, 0].max() - level[:, 0].min())
        rows = np.array(rows)
        sigma = smooth / slice_m
        ends.append({"y": rows[:, 0], "x": gaussian_filter1d(rows[:, 1], sigma, mode="nearest"),
                     "z": gaussian_filter1d(rows[:, 2], sigma, mode="nearest"), "bottom": float(bottom)})
    return ends, float(np.median(widths))


def wrap_height(coat, low, high, width):
    """The height of the wrap's middle behind the neck: its top edge at the top of the coat's collar there (the coat's
    highest point behind the neck's axis, within the neck's reach across), so the wrap lies under the collar."""
    points = np.asarray(coat.vertices)
    behind = (points[:, 2] < low[2]) & (np.abs(points[:, 0] - low[0]) < 0.08) & (points[:, 1] < high[1])
    return float(points[behind, 1].max()) - width / 2


def outermost(meshes, origins, ways, reach):
    """Along each ray (`origins`, unit `ways`), the farthest hit within `reach` on any of `meshes`: its distance from
    the origin (0 where none)."""
    far = np.zeros(len(origins))
    for mesh in meshes:
        places, rays, _ = mesh.ray.intersects_location(origins, ways, multiple_hits=True)
        if not len(rays):
            continue
        along = np.einsum("ij,ij->i", places - origins[rays], ways[rays])
        keep = along <= reach
        np.maximum.at(far, rays[keep], along[keep])
    return far


def centre_line(ends, low, wrap_y, radii, step=STEP_M):
    """The band's middle line: up the left end, round the back of the neck through each of WRAP_TURNS at `radii` (the
    wrap's middle's distance from the neck's axis there) and `wrap_y` (the front points at the ends' tops' height half
    way up to it), down the right end; a smooth spline at `step`s: (points, the arc length at the left end's top and
    at the right end's top)."""
    left, right = ends
    up = np.c_[left["x"][::-1], left["y"][::-1], left["z"][::-1]]
    down = np.c_[right["x"], right["y"], right["z"]]
    up = np.vstack([[up[0, 0], left["bottom"], up[0, 2]], up])
    down = np.vstack([down, [down[-1, 0], right["bottom"], down[-1, 2]]])
    wrap = []
    for turn, radius in zip(WRAP_TURNS, radii):
        angle = np.radians(turn)
        front = turn < 0.0 or turn > 180.0
        height = (wrap_y + up[-1, 1]) / 2 if front else wrap_y
        wrap.append([low[0] + radius * np.cos(angle), height, low[2] - radius * np.sin(angle)])
    through = np.vstack([up, wrap, down])
    keep = np.r_[True, np.linalg.norm(np.diff(through, axis=0), axis=1) > 1e-6]
    tck, _ = splprep(through[keep].T, s=len(through) * 1e-6, k=3)
    dense = np.array(splev(np.linspace(0, 1, 20000), tck)).T
    arcs = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(dense, axis=0), axis=1))]
    places = np.arange(0.0, arcs[-1], step)
    line = np.c_[[np.interp(places, arcs, dense[:, axis]) for axis in range(3)]].T
    tops = [places[np.argmin(np.linalg.norm(line[:, [0, 2]] - corner[[0, 2]], axis=1)
                             + 10 * (np.abs(line[:, 1] - corner[1])))] for corner in (up[-1], down[0])]
    return line, places, tops


def frames_of(line, places, tops, skin):
    """Each line point's frame (tangent, outward normal, across): outward +z on the hanging ends, out from the skin
    round the wrap (from its nearest skin place, STAND of it turned level: on the shoulders' slope beside the neck
    the band leans on it, never stands on its lower edge nor lies out flat), blended over the way between."""
    tangent = np.gradient(line, axis=0)
    tangent /= np.linalg.norm(tangent, axis=1, keepdims=True)
    nearest, _, _ = trimesh.proximity.closest_point(skin, line)
    off_skin = line - nearest
    off_skin /= np.linalg.norm(off_skin, axis=1, keepdims=True) + 1e-12
    level = off_skin.copy()
    level[:, 1] = 0.0
    level /= np.linalg.norm(level, axis=1, keepdims=True) + 1e-12
    radial = (1.0 - STAND) * off_skin + STAND * level
    forward = np.tile([0.0, 0.0, 1.0], (len(line), 1))
    blend = np.clip(np.minimum(places - tops[0], tops[1] - places) / TURN_M, 0.0, 1.0)[:, None]
    normal = (1 - blend) * forward + blend * radial
    normal -= np.einsum("ij,ij->i", normal, tangent)[:, None] * tangent
    normal = gaussian_filter1d(normal, 4, axis=0, mode="nearest")
    normal /= np.linalg.norm(normal, axis=1, keepdims=True)
    across = np.cross(normal, tangent)
    return tangent, normal, across


def section(width, thick, count=SECTION):
    """A stadium's points (across, out) round it, `width` across and `thick` through, its ends half circles; and
    which lie on its inner (body) side."""
    radius, straight = thick / 2, width / 2 - thick / 2
    perimeter = 4 * straight + 2 * np.pi * radius
    walk = np.linspace(0.0, perimeter, count, endpoint=False)
    points = []
    for along in walk:
        if along < 2 * straight:  # the outer face, across from -straight to +straight
            points.append((-straight + along, radius))
            continue
        along -= 2 * straight
        if along < np.pi * radius:
            angle = np.pi / 2 - along / radius
            points.append((straight + radius * np.cos(angle), radius * np.sin(angle)))
            continue
        along -= np.pi * radius
        if along < 2 * straight:
            points.append((straight - along, -radius))
            continue
        angle = -np.pi / 2 - (along - 2 * straight) / radius
        points.append((-straight + radius * np.cos(angle), radius * np.sin(angle)))
    points = np.array(points)
    return points, points[:, 1] < 0.0


def laid(line, normal, across, shape, inner, under, clear=CLEAR_M, reach=REACH_M, past=PAST_M):
    """How far each section is moved along its normal (out positive) so its inner face lies `clear` on every mesh
    `under` it: the outermost hit along the normal from `reach` behind each inner point to `past` beyond it, the
    section moved by its most standing one (0 where its inner face meets none)."""
    offsets = shape[inner]
    points = (line[:, None] + offsets[None, :, :1] * across[:, None] + offsets[None, :, 1:] * normal[:, None])
    ways = np.repeat(normal, inner.sum(), axis=0)
    origins = points.reshape(-1, 3) - ways * reach
    far = outermost(under, origins, ways, reach + past).reshape(len(line), -1)
    lack = np.where(far > 0.0, far - reach + clear, -np.inf).max(axis=1)
    return np.where(np.isfinite(lack), lack, 0.0)


def hung(line, normal, places, tops):
    """The hanging ends fall straight from their most forward point down (a band hangs off the bust, never back in
    under it): each end's z held at least its highest forward z above it."""
    line = line.copy()
    for start, stop, way in ((0, np.searchsorted(places, tops[0]), -1), (np.searchsorted(places, tops[1]), len(line), 1)):
        order = np.arange(start, stop)[::way]  # from the end's top down
        line[order, 2] = np.maximum.accumulate(line[order, 2])
    return line


def band_of(line, normal, across, shape):
    """The closed band: each section's ring, quads between rings, each end capped by a fan round its middle."""
    rings = line[:, None] + shape[None, :, :1] * across[:, None] + shape[None, :, 1:] * normal[:, None]
    count, size = len(line), len(shape)
    points = np.vstack([rings.reshape(-1, 3), line[0], line[-1]])
    faces = []
    for ring in range(count - 1):
        for corner in range(size):
            a, b = ring * size + corner, ring * size + (corner + 1) % size
            faces += [[a, b + size, b], [a, a + size, b + size]]
    first, last = count * size, count * size + 1
    faces += [[first, (corner + 1) % size, corner] for corner in range(size)]
    faces += [[last, (count - 1) * size + corner, (count - 1) * size + (corner + 1) % size] for corner in range(size)]
    mesh = trimesh.Trimesh(points, np.array(faces), process=False)
    if mesh.volume < 0:
        mesh.invert()
    return mesh


def seen_places(piece, origins, ways, reach):
    """The piece's paint place (u, v) each ray (`origins`, unit `ways`) meets last within `reach`: its outermost
    wall, the one the photo saw (the piece is two walls, its inside painted dark and skin-like); NaN where it meets
    none."""
    places, rays, faces = piece.ray.intersects_location(origins, ways, multiple_hits=True)
    found = np.full((len(origins), 2), np.nan)
    if not len(rays):
        return found
    along = np.einsum("ij,ij->i", places - origins[rays], ways[rays])
    keep = along <= reach
    places, rays, faces, along = places[keep], rays[keep], faces[keep], along[keep]
    order = np.lexsort((along, rays))  # each ray's farthest hit last
    last = np.r_[rays[order][1:] != rays[order][:-1], True]
    chosen = order[last]
    shares = trimesh.triangles.points_to_barycentric(piece.triangles[faces[chosen]], places[chosen])
    found[rays[chosen]] = np.einsum("ij,ijk->ik", shares, np.asarray(piece.visual.uv)[piece.faces[faces[chosen]]])
    return found


def along_line(line, places, normal, across, along):
    """The band's line and frames read at the lengths `along` (linear between its points, frames made unit again):
    (points, normals, acrosses). Read at its nearest point, its 5 mm steps (STEP_M) gave about seven of the paint's
    0.7 mm rows each the same spots: 86% of c's rows were the row above's, drawn as 5 mm steps by the paint's relief."""
    def read(values):
        return np.stack([np.interp(along, places, values[:, axis]) for axis in range(3)], axis=1)
    def unit(values):
        return values / np.linalg.norm(values, axis=1, keepdims=True)
    return read(line), unit(read(normal)), unit(read(across))


def texels_read(picture, place):
    """The `picture`'s colours (float) at the texture `place`s (u, v; v up), bilinear between its four nearest
    texels' middles."""
    height, wide = picture.shape[:2]
    column = np.clip(place[:, 0] * wide - 0.5, 0.0, wide - 1.0)
    row = np.clip((1.0 - place[:, 1]) * height - 0.5, 0.0, height - 1.0)
    left, top = np.floor(column).astype(int), np.floor(row).astype(int)
    right, bottom = np.minimum(left + 1, wide - 1), np.minimum(top + 1, height - 1)
    across, down = (column - left)[:, None], (row - top)[:, None]
    picture = picture.astype(float)
    upper = picture[top, left] * (1.0 - across) + picture[top, right] * across
    lower = picture[bottom, left] * (1.0 - across) + picture[bottom, right] * across
    return upper * (1.0 - down) + lower * down


def own_paint(paint, met, off=PAINT_OFF):
    """Which `met` texels (rows, columns, sRGB 0 to 255) carry the band's own paint: within `off` of the met texels'
    median colour (CIELAB)."""
    from skimage.color import rgb2lab
    lab = rgb2lab(np.clip(paint / 255.0, 0.0, 1.0))
    middle = np.median(lab[met], axis=0)
    return met & (np.linalg.norm(lab - middle, axis=-1) <= off)


def mirror_filled(paint, own):
    """The paint with each texel not its `own` taken from its nearest own texel's mirror: the own texel nearest the
    place as far past that nearest one as the texel lies before it, so a filled patch carries the knit's grain on,
    mirrored, rather than one texel copied across it."""
    from scipy.ndimage import distance_transform_edt
    if not own.any():
        raise ValueError("no texel carries the band's own paint")
    paint = paint.copy()
    nearest_own = distance_transform_edt(~own, return_distances=False, return_indices=True)
    missing = np.argwhere(~own)
    nearest = nearest_own[:, ~own].T
    mirror = np.clip(2 * nearest - missing, 0, np.array(own.shape) - 1)
    source = nearest_own[:, mirror[:, 0], mirror[:, 1]].T
    paint[missing[:, 0], missing[:, 1]] = paint[source[:, 0], source[:, 1]]
    return paint


def painted(line, places, tops, normal, across, width, thick, piece, texture=TEXTURE, repeat=REPEAT_M,
            reach=REACH_M):
    """The band's paint (rows along it, columns across it): each texel of the hanging ends the paint of the piece's
    outermost wall met along the band's normal through its place (`seen_places`, the line read at the texel's own
    length, `along_line`, and the piece's texture between its texels, `texels_read`); a texel whose way meets none, or
    meets another garment's paint on the piece's rim (`own_paint`), takes its nearest own texel's mirror
    (`mirror_filled`; taken from its row's nearest own texel, that one texel was copied across c's inner edges as fine
    streaks along the rows, #223 12-17): read by nearest texel 1,347 texels of c's rim drew the roll-neck's navy as
    black dashes along the scarf's edges; the wrap's texels (unseen behind the neck and under the collar) the ends'
    rows under the shoulders repeated over `repeat`."""
    picture = np.asarray(piece.visual.material.baseColorTexture.convert("RGB"))
    rows, columns = texture
    along = np.linspace(0.0, places[-1], rows)
    across_at = np.linspace(-width / 2, width / 2, columns) * EDGE_READ  # its edge's paint read inside the edge
    points, ways, sideways = along_line(line, places, normal, across, along)
    spots = (points[:, None] + across_at[None, :, None] * sideways[:, None]).reshape(-1, 3)
    ways = np.repeat(ways, columns, axis=0)
    place = seen_places(piece, spots - ways * reach / 2, ways, reach)
    met = ~np.isnan(place[:, 0])
    paint = np.zeros((len(place), 3))
    paint[met] = texels_read(picture, place[met])
    paint, met = paint.reshape(rows, columns, 3), met.reshape(rows, columns)
    paint = mirror_filled(paint, own_paint(paint, met))
    left_top, right_top = np.searchsorted(along, tops[0]), np.searchsorted(along, tops[1])
    span = max(int(repeat / (along[1] - along[0])), 1)
    for row in range(left_top, right_top):
        paint[row] = paint[left_top - 1 - (row - left_top) % span]
    return Image.fromarray(np.clip(np.round(paint), 0, 255).astype(np.uint8))


def textured(band, line, places, across, width, picture, material):
    """The band with its texture places (u across, v along) and the piece's material wearing `picture`."""
    count, size = len(line), (len(band.vertices) - 2) // len(line)
    rings = np.asarray(band.vertices[:-2]).reshape(count, size, 3)
    cross = np.einsum("ijk,ik->ij", rings - line[:, None], across)
    u = np.clip(cross / width + 0.5, 0.0, 1.0)
    v = np.repeat(places / places[-1], size).reshape(count, size)
    uv = np.vstack([np.c_[u.ravel(), 1.0 - v.ravel()], [[0.5, 1.0], [0.5, 0.0]]])
    material = material.copy()
    material.baseColorTexture = picture
    band.visual = trimesh.visual.TextureVisuals(uv=uv, material=material)
    return band


def wound(piece, under, body, coat, cloth="chunky_knit"):
    """The scarf wound round the neck (module docstring): (the textured band, its measures)."""
    from tools.characters.generated import sheet_bound
    from tools.characters.generated import surface_carry as sc
    skin, skin_faces, posed, names, _ = sc.skin_of(body)
    joints = sc.joint_places(posed, names)
    low, high = neck_axis(joints)
    shoulders = (joints["LeftShoulder"][1] + joints["RightShoulder"][1]) / 2
    thick = sheet_bound.FABRIC[cloth]["cloth"] + sheet_bound.FABRIC[cloth]["relief"]
    ends, width = ends_of(piece, shoulders)
    wrap_y = wrap_height(coat, low, high, width)
    surfaces = [under, trimesh.Trimesh(skin, skin_faces, process=False)]
    turns = np.radians(WRAP_TURNS)
    ways = np.c_[np.cos(turns), np.zeros(len(turns)), -np.sin(turns)]
    origins = np.tile([low[0], wrap_y, low[2]], (len(turns), 1))
    radii = outermost(surfaces, origins, ways, NECK_REACH_M) + CLEAR_M + thick / 2
    line, places, tops = centre_line(ends, low, wrap_y, radii)
    shape, inner = section(width, thick)
    for _ in range(LAYING_ROUNDS):  # laid on, hung, laid again: the frames turn with the line
        tangent, normal, across = frames_of(line, places, tops, surfaces[1])
        line = line + gaussian_filter1d(laid(line, normal, across, shape, inner, surfaces), 2, mode="nearest")[:, None] * normal
        line = hung(line, normal, places, tops)
    tangent, normal, across = frames_of(line, places, tops, surfaces[1])
    line = line + np.clip(laid(line, normal, across, shape, inner, surfaces), 0.0, None)[:, None] * normal
    band = band_of(line, normal, across, shape)
    picture = painted(line, places, tops, normal, across, width, thick, piece)
    band = textured(band, line, places, across, width, picture, piece.visual.material)
    outline = trimesh.Trimesh(band.vertices, band.faces, process=True)
    measures = {"width_m": round(width, 4), "thick_m": round(thick, 4), "length_m": round(float(places[-1]), 3),
                "wrap_y_m": round(wrap_y, 4), "ends_bottom_m": [round(end["bottom"], 3) for end in ends],
                "watertight": bool(outline.is_watertight), "pieces": len(outline.split(only_watertight=False)),
                "points": len(band.vertices), "faces": len(band.faces)}
    return band, measures


def command():
    """The command line (module docstring)."""
    given = sys.argv[1:]
    piece, under, body_path, coat, out = given[:5]
    cloth = given[5] if len(given) > 5 else "chunky_knit"
    band, measures = wound(mesh_of(piece), mesh_of(under), np.load(body_path, allow_pickle=True), mesh_of(coat), cloth)
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    band.export(out)
    out.with_suffix(".json").write_text(json.dumps(measures, indent=1))
    print(json.dumps(measures))
    print("SCARF DONE")


if __name__ == "__main__":
    command()
