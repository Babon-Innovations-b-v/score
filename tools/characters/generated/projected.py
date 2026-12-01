"""A generated garment's paint made again from its own clean pictures (#223 flannel): TRELLIS.2 paints the jacket's
check faint and mottled with baked dirt and shading (step 2h's speck lifting and de-shading only partly helped), while
the front and back pictures it was made from (Nano Banana Pro, the garment alone) show it crisp. So each picture is
laid back onto the model from its own view and the texture is built from them:

1. `camera_fitted`: each picture's camera, an orthographic view along the model's z (the front looks at +z, the back
   at -z) with a scale, a stretch across, a shift and a small yaw and pitch, fitted to the picture's garment silhouette
   (`silhouette`: off its plain backdrop) by the two-way distance between the model's projected points and the
   silhouette's outline; TRELLIS.2's input framing puts it close, so the fit only refines.
2. `texel_places`: each texel's place and face normal on the model (its triangle in the atlas, barycentric).
3. `view_weights`: how squarely each texel faces each picture (|cos| of its face normal to the view, eased between
   FACING_FROM and FACING_FULL; TRELLIS.2 winds its triangles either way), zero where the model hides it from that
   camera (a ray to the camera hits the model first) or where it falls within EDGE_PX of the silhouette's outline.
4. The texel's colour is the pictures' read at its pixel, weighed. Pockets, flaps, buttons and the placket are in the
   pictures, so they come with the projection.
5. `filled_colour`: a texel neither picture sees squarely (the sides, the sleeves' tops, under the arms, the
   linings and the collar's inside) takes one clean repeat of the check (`check_tile`: the back's plain middle,
   TILE_REPEATS each way laid over each other, its repeat by autocorrelation, `period`) laid on the fabric's grain
   (`grain_places`: the trunk unrolled round an ellipse, each sleeve round its own axis), in the phase the seen texels
   of its nearest well-seen texel's group show (`phase_fitted`: each picture's trunk panel, each whole sleeve), eased
   into the projection where the weights fade. (Round 1 read the fill off the pictures themselves, continued from the
   nearest seen texel and moved by whole repeats: on the slanted, shaded sleeves it read camouflage blotches, and the
   worn drawing turns the picture pose's sleeve tops to the front.)

The result is written as the model's own base colour (`painted_written`), its material named PAINT_NAME: the worn
pipeline then flattens and tones it to the photo garment as it does any paint (`worn.look_written`), its lightness
spread not widened (`worn.contrast_most`).

    python -m tools.characters.generated.projected <model glb> <front picture> <back picture> <out glb>
        [--size 2048]: the model with the new paint, <out>.png (the paint), <out>.json (the cameras, the check's
        repeat and phases, the shares seen and filled). The model is the garment's TRELLIS.2 model as made (in its
        pictures' framing); the paint fits every copy of it with the same atlas (the placed model, its render).
"""
import json
import pathlib
import sys

import numpy as np
import trimesh

BACKDROP_DISTANCE = 22.0  # sRGB 0..255 off the backdrop's median that is garment
FACING_FROM = 0.35  # |cos| to the view under which a picture adds nothing
FACING_FULL = 0.75  # |cos| over which a picture counts fully
EDGE_PX = 6  # a pixel this near the silhouette's outline is not read (the backdrop bleeds in)
WELL_SEEN = 0.5  # total weight over which a texel is a fill's source
PAINT_NAME = "projected"  # the painted model's material name: worn.look_written tones it at its own contrast
PATCH_SIDE = 0.4  # the back's plain patch's side, as a share of the silhouette's height (the check's repeat)
PATCH_DOWN = 0.45  # how far down the garment's height the back's plain patch lies
TILE_REPEATS = 2  # the check's tile is this many repeats each way of the back's plain patch, averaged
TILE_TEXELS = 128  # the tile's side in texels
PHASE_STEPS = 16  # the tile's phases tried each way when it is matched to a group's seen texels
PHASE_SAMPLE = 20000  # the most seen texels a phase is matched on
SLEEVE_X = 0.75  # a sleeve's axis is fitted on its points past this share of the trunk's width from the middle
SLEEVE_REACH = 0.6  # a place this near a sleeve's axis (a share of the trunk's half width) past its shoulder is sleeve
HEM_SHARE = 3  # the trunk's width is read on its lowest points, this percentile of the height (under the cuffs)
LUMINANCE = np.array([0.2126, 0.7152, 0.0722])
HIT_OFFSET = 0.004  # a visibility ray starts this far toward the camera (model units) off its texel
YAW_PITCH_MOST = 0.15  # radians the fit may turn a camera


def silhouette(picture):
    """The garment's pixels in a picture on a plain backdrop (h x w bool): off the border's median colour, holes filled,
    the largest piece kept."""
    from scipy.ndimage import binary_fill_holes, binary_opening, label
    pixels = np.asarray(picture, float)
    border = np.concatenate([pixels[0], pixels[-1], pixels[:, 0], pixels[:, -1]])
    garment = np.linalg.norm(pixels - np.median(border, axis=0), axis=-1) > BACKDROP_DISTANCE
    garment = binary_fill_holes(binary_opening(garment, iterations=2))
    pieces, count = label(garment)
    if count == 0:
        raise ValueError("no garment found on the picture's backdrop")
    sizes = np.bincount(pieces.ravel())
    sizes[0] = 0
    return pieces == int(np.argmax(sizes))


def turned(yaw, pitch, back):
    """The rotation taking model points into a camera's frame (x right, y up, z toward the camera)."""
    yaw_turn = np.array([[np.cos(yaw), 0, np.sin(yaw)], [0, 1, 0], [-np.sin(yaw), 0, np.cos(yaw)]])
    pitch_turn = np.array([[1, 0, 0], [0, np.cos(pitch), -np.sin(pitch)], [0, np.sin(pitch), np.cos(pitch)]])
    behind = np.diag([-1.0, 1.0, -1.0]) if back else np.eye(3)
    return pitch_turn @ yaw_turn @ behind


def pixels_of(points, camera):
    """Model points as a camera's pixels (n x 2: column, row) and their depths toward it."""
    framed = points @ turned(camera["yaw"], camera["pitch"], camera["back"]).T
    columns = camera["scale"] * camera["stretch"] * framed[:, 0] + camera["shift"][0]
    rows = -camera["scale"] * framed[:, 1] + camera["shift"][1]
    return np.stack([columns, rows], axis=1), framed[:, 2]


def camera_fitted(points, garment, back):
    """A picture's camera (dict) fitted to its silhouette: the model's points matched to the silhouette's box first,
    then scale, stretch, shift, yaw and pitch refined on the mean two-way distance between the projected points and
    the silhouette's outline, in pixels (its `miss_px`)."""
    from scipy.ndimage import binary_erosion, distance_transform_edt
    from scipy.optimize import minimize
    from scipy.spatial import cKDTree
    rows, columns = np.nonzero(garment)
    outline = np.argwhere(garment & ~binary_erosion(garment))[:, ::-1].astype(float)
    outside = distance_transform_edt(~garment)
    sample = points[np.random.default_rng(0).choice(len(points), min(len(points), 40000), replace=False)]
    framed = sample @ turned(0.0, 0.0, back).T
    scale = (rows.max() - rows.min()) / np.ptp(framed[:, 1])
    start = {"scale": scale, "stretch": (columns.max() - columns.min()) / (scale * np.ptp(framed[:, 0])),
             "shift": [0.0, 0.0], "yaw": 0.0, "pitch": 0.0, "back": back}
    start["shift"] = [columns.min() - scale * start["stretch"] * framed[:, 0].min(), rows.min() + scale * framed[:, 1].max()]

    def camera_of(values):
        return {"scale": start["scale"] * values[0], "stretch": start["stretch"] * values[1],
                "shift": [start["shift"][0] + values[2], start["shift"][1] + values[3]],
                "yaw": float(np.clip(values[4], -YAW_PITCH_MOST, YAW_PITCH_MOST)),
                "pitch": float(np.clip(values[5], -YAW_PITCH_MOST, YAW_PITCH_MOST)), "back": back}

    def miss(values):
        projected, _ = pixels_of(sample, camera_of(values))
        inside = np.clip(np.round(projected).astype(int), 0, np.array(garment.shape[::-1]) - 1)
        out = outside[inside[:, 1], inside[:, 0]].mean()
        near = cKDTree(projected).query(outline[::4])[0].mean()
        return out + near

    found = minimize(miss, [1.0, 1.0, 0.0, 0.0, 0.0, 0.0], method="Nelder-Mead",
                     options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 1500, "initial_simplex": np.array(
                         [[1, 1, 0, 0, 0, 0], [1.03, 1, 0, 0, 0, 0], [1, 1.03, 0, 0, 0, 0], [1, 1, 8, 0, 0, 0],
                          [1, 1, 0, 8, 0, 0], [1, 1, 0, 0, 0.05, 0], [1, 1, 0, 0, 0, 0.05]], float)})
    camera = camera_of(found.x)
    camera["miss_px"] = round(float(found.fun), 2)
    return camera


def texel_places(model, size):
    """Each covered texel of a size x size atlas: (rows, columns, places (n x 3), face normals (n x 3), faces)."""
    from tools.characters.generated.worn import face_texels
    uv = np.asarray(model.visual.uv, float)
    faces = np.asarray(model.faces)
    owner = face_texels(uv, faces, size)
    rows, columns = np.nonzero(owner >= 0)
    face = owner[rows, columns]
    corners = uv[faces[face]] * size
    corners[..., 1] = size - corners[..., 1]
    centre = np.stack([columns + 0.5, rows + 0.5], axis=1)
    edge_one, edge_two = corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    offset = centre - corners[:, 0]
    area = edge_one[:, 0] * edge_two[:, 1] - edge_one[:, 1] * edge_two[:, 0]
    area = np.where(np.abs(area) < 1e-12, 1e-12, area)
    second = (offset[:, 0] * edge_two[:, 1] - offset[:, 1] * edge_two[:, 0]) / area
    third = (edge_one[:, 0] * offset[:, 1] - edge_one[:, 1] * offset[:, 0]) / area
    weights = np.clip(np.stack([1 - second - third, second, third], axis=1), 0.0, 1.0)
    weights /= weights.sum(1, keepdims=True)
    places = np.einsum("nk,nkd->nd", weights, np.asarray(model.vertices)[faces[face]])
    return rows, columns, places, np.asarray(model.face_normals)[face], face


def view_weights(model, places, normals, camera, garment):
    """How much a picture counts at each texel (0..1): its facing eased between FACING_FROM and FACING_FULL, zero
    where the model hides it from the camera or within EDGE_PX of the silhouette's outline; and the texels' pixels."""
    from scipy.ndimage import binary_erosion
    toward = turned(camera["yaw"], camera["pitch"], camera["back"])[2]  # the camera's z in the model's frame
    facing = np.abs(normals @ toward)
    weight = np.clip((facing - FACING_FROM) / (FACING_FULL - FACING_FROM), 0.0, 1.0)
    weight = weight * weight * (3 - 2 * weight)
    pixels, _ = pixels_of(places, camera)
    inner = binary_erosion(garment, iterations=EDGE_PX)
    spot = np.clip(np.round(pixels).astype(int), 0, np.array(garment.shape[::-1]) - 1)
    weight *= inner[spot[:, 1], spot[:, 0]]
    ask = weight > 0
    hidden = model.ray.intersects_any(places[ask] + HIT_OFFSET * toward, np.tile(toward, (int(ask.sum()), 1)))
    weight[np.flatnonzero(ask)[hidden]] = 0.0
    return weight, pixels


def read_at(picture, pixels):
    """A picture (h x w x 3, 0..1) read bilinearly at pixels (n x 2: column, row; pixel centres at whole numbers)."""
    height, width = picture.shape[:2]
    x = np.clip(pixels[:, 0], 0, width - 1.001)
    y = np.clip(pixels[:, 1], 0, height - 1.001)
    left, top = x.astype(int), y.astype(int)
    across, down = (x - left)[:, None], (y - top)[:, None]
    return (picture[top, left] * (1 - across) * (1 - down) + picture[top, left + 1] * across * (1 - down)
            + picture[top + 1, left] * (1 - across) * down + picture[top + 1, left + 1] * across * down)


def plain_patch(garment):
    """The back picture's plain patch: (its centre (column, row), its side in pixels), PATCH_SIDE of the garment's
    height, round its middle PATCH_DOWN of its height down."""
    rows, columns = np.nonzero(garment)
    side = int(PATCH_SIDE * np.ptp(rows))
    row = int(rows.min() + PATCH_DOWN * np.ptp(rows))
    return np.array([np.median(columns[np.abs(rows - row) < side // 2]), row]), side


def period(picture, centre, side):
    """The check's repeat (columns, rows) in pixels: the strongest autocorrelation peak of the luminance along each
    axis between a quarter and three quarters of the patch's side."""
    half = side // 2
    column, row = np.round(centre).astype(int)
    patch = picture[row - half:row + half, column - half:column + half] @ LUMINANCE
    patch = patch - patch.mean()
    correlation = np.real(np.fft.ifft2(np.abs(np.fft.fft2(patch, s=(2 * side, 2 * side))) ** 2))
    return np.array([float(side // 4 + np.argmax(line[side // 4:3 * side // 4]))
                     for line in (correlation[0, :side], correlation[:side, 0])])


def check_tile(picture, centre, repeat, texels=TILE_TEXELS):
    """One repeat of the check (texels x texels x 3): the picture's TILE_REPEATS x TILE_REPEATS repeats round `centre`
    laid over each other and averaged (the drape's small shifts and the picture's grain averaged out)."""
    steps = (np.arange(texels) + 0.5) / texels
    grid_columns, grid_rows = np.meshgrid(steps, steps)
    corner = centre - repeat * TILE_REPEATS / 2
    total = np.zeros((texels, texels, 3))
    for down in range(TILE_REPEATS):
        for across in range(TILE_REPEATS):
            spots = np.stack([corner[0] + (across + grid_columns.ravel()) * repeat[0],
                              corner[1] + (down + grid_rows.ravel()) * repeat[1]], axis=1)
            total += read_at(picture, spots).reshape(texels, texels, 3)
    return total / TILE_REPEATS ** 2


def ellipse_arc(angle, half_width, half_depth):
    """The arc length round an ellipse (half_width along x, half_depth along z) from its front (+z) to `angle`
    (atan2 of x over half_width and z over half_depth), signed."""
    table = np.linspace(-np.pi, np.pi, 2049)
    speed = np.hypot(half_width * np.cos(table), half_depth * np.sin(table))
    arc = np.concatenate([[0.0], np.cumsum((speed[1:] + speed[:-1]) / 2 * np.diff(table))])
    return np.interp(angle, table, arc - np.interp(0.0, table, arc))


def grain_places(points, places):
    """Each place's spot on the fabric's grain, in model units: (across, along, part). The trunk (part 0) unrolled
    round an ellipse its own width and depth (across: the arc from the front's middle; along: the height); each
    sleeve (part -1 and 1, by the side of x) round its own axis (the principal line of its points past SLEEVE_X of
    the half width; across: the arc round it, along: the run along it from the shoulder), where a place lies within
    SLEEVE_REACH of the axis past its shoulder (the axis where it leaves the trunk's half width) and outside that half
    width."""
    half_width = float(np.percentile(np.abs(points[points[:, 1] < np.percentile(points[:, 1], HEM_SHARE), 0]), 95))
    middle_z = float(np.median(points[:, 2]))
    half_depth = float(np.percentile(np.abs(points[:, 2] - middle_z), 95))
    angle = np.arctan2(places[:, 0] / half_width, (places[:, 2] - middle_z) / half_depth)
    across = ellipse_arc(angle, half_width, half_depth)
    along = places[:, 1].copy()
    part = np.zeros(len(places), int)
    for side in (-1, 1):
        sleeve = points[side * points[:, 0] > SLEEVE_X * 2 * half_width]
        centre = sleeve.mean(axis=0)
        axis = np.linalg.svd(sleeve - centre, full_matrices=False)[2][0]
        axis = axis * np.sign(axis[0] * side)
        shoulder = (side * half_width - centre[0]) / axis[0]
        run = (places - centre) @ axis
        radial = places - centre - run[:, None] * axis
        chosen = (run > shoulder) & (side * places[:, 0] > half_width) \
            & (np.linalg.norm(radial, axis=1) < SLEEVE_REACH * half_width)
        first = np.cross(axis, [0.0, 1.0, 0.0])
        first /= np.linalg.norm(first)
        second = np.cross(axis, first)
        radius = float(np.median(np.linalg.norm(radial[chosen], axis=1)))
        across[chosen] = radius * np.arctan2(radial[chosen] @ second, radial[chosen] @ first)
        along[chosen] = -(run[chosen] - shoulder)
        part[chosen] = side
    return across, along, part


def tile_read(tile, across, along, repeat, phase):
    """The tile read at grain spots (model units; `repeat` the check's in them, columns and rows), moved by `phase`
    (shares of a repeat): wrapped, bilinear."""
    texels = tile.shape[0]
    wrapped = np.concatenate([tile, tile[:1]], axis=0)
    wrapped = np.concatenate([wrapped, wrapped[:, :1]], axis=1)
    spots = np.stack([np.mod(across / repeat[0] + phase[0], 1.0), np.mod(-along / repeat[1] + phase[1], 1.0)], 1)
    return read_at(wrapped, spots * texels)


def phase_fitted(tile, across, along, repeat, luminance):
    """The tile's phase (shares of a repeat, columns and rows) that best matches seen texels' luminance at their grain
    spots: the highest correlation over PHASE_STEPS x PHASE_STEPS phases."""
    best, found = -np.inf, (0.0, 0.0)
    centred = luminance - luminance.mean()
    for first in np.arange(PHASE_STEPS) / PHASE_STEPS:
        for second in np.arange(PHASE_STEPS) / PHASE_STEPS:
            read = tile_read(tile, across, along, repeat, (first, second)) @ LUMINANCE
            score = float(centred @ (read - read.mean()))
            if score > best:
                best, found = score, (first, second)
    return found


def filled_colour(tile, grain, repeat, groups, well, colour, wanted, places):
    """The check continued onto the `wanted` texels: each in the group (`groups`: a picture's panel, or a whole
    sleeve) of its nearest well-seen texel, the tile read at its grain spot in that group's phase (fitted on the
    group's well-seen texels, at most PHASE_SAMPLE of them): (colours, the phases by group)."""
    from scipy.spatial import cKDTree
    across, along = grain
    source = np.flatnonzero(well)
    group_of = groups[source[cKDTree(places[source]).query(places[wanted])[1]]]
    fill = np.empty((int(wanted.sum()), 3))
    targets = np.flatnonzero(wanted)
    phases = {}
    random = np.random.default_rng(0)
    for group in np.unique(group_of):
        members = source[groups[source] == group]
        sample = random.choice(members, min(len(members), PHASE_SAMPLE), replace=False)
        phase = phase_fitted(tile, across[sample], along[sample], repeat, colour[sample] @ LUMINANCE)
        phases[int(group)] = [round(value, 3) for value in phase]
        chosen = group_of == group
        fill[chosen] = tile_read(tile, across[targets[chosen]], along[targets[chosen]], repeat, phase)
    return fill, phases


def pictures_painted(model, pictures, size):
    """The model's new paint (size x size x 3, sRGB 0..1) from its front and back pictures (PIL images), and its record
    (the cameras, the check's repeat (measured on the back), the fill's phases, the shares seen and filled)."""
    from scipy.ndimage import distance_transform_edt
    points = np.asarray(model.vertices)
    rows, columns, places, normals, _ = texel_places(model, size)
    cameras, weights, pixels, images = [], [], [], []
    for number, picture in enumerate(pictures):
        image = np.asarray(picture.convert("RGB"), float) / 255.0
        garment = silhouette(picture.convert("RGB"))
        camera = camera_fitted(points, garment, back=number == 1)
        weight, pixel = view_weights(model, places, normals, camera, garment)
        cameras.append(camera)
        weights.append(weight)
        pixels.append(pixel)
        images.append(image)
        if number == 1:
            centre, side = plain_patch(garment)
            repeat_px = period(image, centre, side)
            tile = check_tile(image, centre, repeat_px)
    weights = np.stack(weights)
    total = weights.sum(0)
    colour = sum(weights[number][:, None] * read_at(images[number], pixels[number]) for number in range(len(images)))
    colour = colour / np.maximum(total, 1e-6)[:, None]
    across, along, part = grain_places(points, places)
    best = np.argmax(weights, axis=0)
    groups = np.where(part != 0, part * 10, best * 2 + (places[:, 0] > 0) * (best == 0))
    well = total >= WELL_SEEN
    wanted = total < 1.0
    repeat = repeat_px / (cameras[1]["scale"] * np.array([cameras[1]["stretch"], 1.0]))
    fill, phases = filled_colour(tile, (across, along), repeat, groups, well, colour, wanted, places)
    share = np.clip(total[wanted], 0.0, 1.0)[:, None]
    colour[wanted] = share * colour[wanted] + (1 - share) * fill
    paint = np.zeros((size, size, 3))
    paint[rows, columns] = colour
    covered = np.zeros((size, size), bool)
    covered[rows, columns] = True
    paint = paint[tuple(distance_transform_edt(~covered, return_distances=False, return_indices=True))]
    record = {"cameras": [{key: (value if not isinstance(value, float) else round(value, 5))
                           for key, value in camera.items()} for camera in cameras],
              "repeat_px": [round(float(value), 1) for value in repeat_px],
              "repeat_units": [round(float(value), 4) for value in repeat], "phases": phases,
              "seen": round(float(well.mean()), 3), "filled": round(float((total <= 0).mean()), 3),
              "eased": round(float((wanted & (total > 0)).mean()), 3), "sleeves": round(float((part != 0).mean()), 3)}
    return paint, record


def painted_written(model_path, pictures, out, size=2048):
    """The model with its paint made from its pictures (`pictures_painted`) as its base colour, and out.json."""
    from PIL import Image
    model = trimesh.load(model_path, force="mesh")
    paint, record = pictures_painted(model, [Image.open(path) for path in pictures], size)
    texture = Image.fromarray((np.clip(paint, 0, 1) * 255 + 0.5).astype(np.uint8))
    model.visual.material.baseColorTexture = texture
    model.visual.material.name = PAINT_NAME
    out = pathlib.Path(out)
    model.export(out)
    texture.save(out.with_suffix(".png"))
    out.with_suffix(".json").write_text(json.dumps(record, indent=1))
    return record


if __name__ == "__main__":
    arguments = sys.argv[1:]
    size = 2048
    if "--size" in arguments:
        at = arguments.index("--size")
        size = int(arguments[at + 1])
        del arguments[at:at + 2]
    print(json.dumps(painted_written(arguments[0], arguments[1:3], arguments[3], size)))
