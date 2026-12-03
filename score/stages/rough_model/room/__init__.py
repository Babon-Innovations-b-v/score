"""The rough room (CONTEXT.md "rough model", 2099 #270): an inside place's rough model measured from a view set of its
locked concept, the pictures one eye sees turning round (concepts.views: each draw's yaw, pitch and lens recorded),
each measured in metres by Depth Anything 3's metric model (depth.py, DA3METRIC-LARGE, Apache-2.0) and fused by those
recorded turns alone; then scaled by one known size seen in a picture and given as the room's shell in metres, the
size and wall line its plan is drawn to. Never shipped, never laid.

    aligned(views, held)      each view's gain: the one factor that makes its distances agree with the views placed
                              before it where both see one direction (the first view and those `held`, the locked
                              ones whose metres a known size holds, keep 1), since a generated view's metric scale is
                              its own
    fused(views)              every view's points, times its gain, turned into the room's frame: x right, y up, z
                              ahead (the first sent draw's direction), the eye at the origin
    measure(view, box)        the median room point of a picture's box (shares of its width and height)
    scale_of(views, known)    the factor that makes a known size measure its metres
    shell(points)             the room's extents (floor, ceiling, left, right, ahead, behind: quantiles of the cloud in
                              bands through the eye) and an axis-aligned ellipsoid fit to each direction's far wall
    disagreement(views)       where two views see one direction, how far their distances part (a generated set is not
                              one room: the measure says by how much)

A view is {name, yaw, pitch, fov, points (H x W x 3, metres, the camera's own OpenCV frame: x right, y down, z ahead),
mask (H x W)}. No threshold is made up: the measures are reported; a known size and its checks are the caller's.
"""
import numpy as np

FAR = 6.0  # metres: a point farther from the eye is no wall of a small room (sky in a window, a depth blunder)
BAND = 0.35  # metres: half the band through the eye a wall's or floor's extent is read in
WALL_QUANTILE = 2.0  # per cent: a wall's extent read past this share of stray points
SHELL_BIN = 3.0  # degrees: the direction bins the far wall is read in
SHELL_QUANTILE = 90  # per cent: a bin's far wall (what stands in front of it is the room's furniture)
SHELL_FEWEST = 20  # points a direction bin needs to give a wall point
OVERLAP_BIN = 2.0  # degrees: the direction bins two views are compared in
OVERLAP_FEWEST = 5  # shared bins two views need to be compared


def basis(yaw, pitch):
    """The room-from-camera turn of a camera at `yaw` (degrees to the right) and `pitch` (degrees up): its columns the
    camera's right, down and ahead (OpenCV) in the room's frame (x right, y up, z ahead)."""
    psi, theta = np.radians(yaw), np.radians(pitch)
    ahead = [np.sin(psi) * np.cos(theta), np.sin(theta), np.cos(psi) * np.cos(theta)]
    right = [np.cos(psi), 0.0, -np.sin(psi)]
    down = [np.sin(psi) * np.sin(theta), -np.cos(theta), np.cos(psi) * np.sin(theta)]
    return np.array([right, down, ahead]).T


def in_room(view, scale=1.0):
    """The view's points in the room's frame, times its gain and `scale`, and the mask of those to trust (finite,
    inside FAR)."""
    gain = view.get("gain", 1.0) * scale
    room = np.asarray(view["points"], dtype=np.float64) * gain @ basis(view["yaw"], view["pitch"]).T
    keep = np.asarray(view["mask"], dtype=bool) & np.isfinite(room).all(-1)
    return room, keep & (np.linalg.norm(np.nan_to_num(room), axis=-1) < FAR)


def fused(views, scale=1.0):
    """(points N x 3, the view index of each) of every view turned into the room, times `scale`."""
    clouds, tags = [], []
    for index, view in enumerate(views):
        room, keep = in_room(view, scale)
        clouds.append(room[keep])
        tags.append(np.full(int(keep.sum()), index))
    return np.concatenate(clouds), np.concatenate(tags)


def measure(view, box, scale=1.0):
    """The median room point of the trusted pixels in `box` (x0, x1, y0, y1 as shares of the picture)."""
    room, keep = in_room(view, scale)
    height, width = keep.shape
    left, right, top, bottom = (int(box[0] * width), int(np.ceil(box[1] * width)), int(box[2] * height),
                                int(np.ceil(box[3] * height)))
    patch, trusted = room[top:bottom, left:right], keep[top:bottom, left:right]
    if not trusted.any():
        raise ValueError(f"{view['name']}: no trusted point in the box {box}")
    return np.median(patch[trusted], axis=0)


def span(views, between):
    """The metres between two boxes' points: between is ((view name, box), (view name, box))."""
    named = {view["name"]: view for view in views}
    first, second = (measure(named[name], box) for name, box in between)
    return float(np.linalg.norm(first - second))


def scale_of(views, known):
    """The factor that makes the known size measure its metres: known is {between, metres}."""
    measured = span(views, known["between"])
    if measured <= 0:
        raise ValueError(f"the known size measures nothing: {known}")
    return known["metres"] / measured


def extents(points):
    """{floor, ceiling, left, right, behind, ahead}: each a wall's place on its axis in metres from the eye, read in a
    band through the eye (the floor and ceiling under and over it, the walls level with it) past WALL_QUANTILE."""
    near = np.abs(points)
    upright = points[(near[:, 0] < BAND) & (near[:, 2] < BAND)]
    across = points[(near[:, 1] < BAND) & (near[:, 2] < BAND)]
    along = points[(near[:, 1] < BAND) & (near[:, 0] < BAND)]
    found = {}
    for name, band, axis in (("floor", upright, 1), ("left", across, 0), ("behind", along, 2)):
        found[name] = float(np.percentile(band[:, axis], WALL_QUANTILE)) if len(band) else None
    for name, band, axis in (("ceiling", upright, 1), ("right", across, 0), ("ahead", along, 2)):
        found[name] = float(np.percentile(band[:, axis], 100 - WALL_QUANTILE)) if len(band) else None
    return found


def directions(points, degrees):
    """Each point's direction bin (latitude and longitude from the eye, `degrees` wide) and its distance."""
    distance = np.linalg.norm(points, axis=1)
    longitude = np.degrees(np.arctan2(points[:, 0], points[:, 2]))
    latitude = np.degrees(np.arcsin(np.clip(points[:, 1] / np.maximum(distance, 1e-9), -1, 1)))
    return ((latitude + 90) // degrees).astype(int) * 1000 + ((longitude + 180) // degrees).astype(int), distance


def far_wall(points):
    """One point a direction bin: the one at its SHELL_QUANTILE distance, the wall behind what stands in the room."""
    bins, distance = directions(points, SHELL_BIN)
    order = np.argsort(bins, kind="stable")
    keys, starts = np.unique(bins[order], return_index=True)
    found = []
    for chunk in np.split(order, starts[1:]):
        if len(chunk) >= SHELL_FEWEST:
            cut = np.percentile(distance[chunk], SHELL_QUANTILE)
            found.append(points[chunk[np.argmin(np.abs(distance[chunk] - cut))]])
    return np.array(found)


def ellipsoid(points):
    """(centre, semi axes x y z, median relative miss) of the axis-aligned ellipsoid fit through `points`."""
    x, y, z = points.T
    design = np.stack([x * x, y * y, z * z, x, y, z], 1)
    coef, *_ = np.linalg.lstsq(design, np.ones(len(points)), rcond=None)
    a, b, c, d, e, f = coef
    centre = np.array([-d / (2 * a), -e / (2 * b), -f / (2 * c)])
    gain = 1 + d * d / (4 * a) + e * e / (4 * b) + f * f / (4 * c)
    axes = np.sqrt(np.maximum(gain / np.array([a, b, c]), 0))
    miss = np.abs(np.sqrt(((points - centre) ** 2 / np.maximum(axes, 1e-9) ** 2).sum(1)) - 1)
    return centre, axes, float(np.median(miss))


def shell(points):
    """The room's shell in metres: its extents, wide (right - left), deep (ahead - behind) and high (ceiling - floor),
    and the ellipsoid through each direction's far wall."""
    walls = extents(points)
    sizes = {name: (round(walls[high] - walls[low], 3) if walls[high] is not None and walls[low] is not None else None)
             for name, low, high in (("wide", "left", "right"), ("deep", "behind", "ahead"),
                                     ("high", "floor", "ceiling"))}
    centre, axes, miss = ellipsoid(far_wall(points))
    return {"walls": {name: (round(value, 3) if value is not None else None) for name, value in walls.items()},
            **sizes, "ellipsoid": {"centre": centre.round(3).tolist(), "axes": (2 * axes).round(3).tolist(),
                                   "median_miss": round(miss, 3)}}


def bin_medians(points):
    bins, distance = directions(points, OVERLAP_BIN)
    order = np.argsort(bins, kind="stable")
    keys, starts = np.unique(bins[order], return_index=True)
    return dict(zip(keys.tolist(), (float(np.median(distance[chunk])) for chunk in np.split(order, starts[1:]))))


def aligned(views, held=()):
    """The views with their gains (`gain`): the first and those named in `held` keep 1; then, one at a time, the one
    sharing the most direction bins with those placed, its gain the median ratio of their distances to its own there;
    a view sharing fewer than OVERLAP_FEWEST keeps 1 (its `shared` says how many)."""
    tables = {}
    for view in views:
        room, keep = in_room({**view, "gain": 1.0})
        tables[view["name"]] = bin_medians(room[keep])
    fixed = [view for view in views if view is views[0] or view["name"] in held]
    placed = {view["name"]: 1.0 for view in fixed}
    found = {view["name"]: {**view, "gain": 1.0, "shared": None} for view in fixed}
    while len(placed) < len(views):
        known = {}
        for name, gain in placed.items():
            for key, distance in tables[name].items():
                known.setdefault(key, []).append(distance * gain)
        reference = {key: float(np.median(values)) for key, values in known.items()}
        left = [view for view in views if view["name"] not in placed]
        best = max(left, key=lambda view: len(set(tables[view["name"]]) & set(reference)))
        shared = sorted(set(tables[best["name"]]) & set(reference))
        gain = (float(np.median([reference[key] / tables[best["name"]][key] for key in shared]))
                if len(shared) >= OVERLAP_FEWEST else 1.0)
        placed[best["name"]] = gain
        found[best["name"]] = {**best, "gain": gain, "shared": len(shared)}
    return [found[view["name"]] for view in views]


def disagreement(views):
    """{"<a>~<b>": {bins, median_ratio, median_abs_log}} for each two views seeing shared directions."""
    tables = {}
    for view in views:
        room, keep = in_room(view)
        tables[view["name"]] = bin_medians(room[keep])
    found = {}
    names = list(tables)
    for index, first in enumerate(names):
        for second in names[index + 1:]:
            shared = sorted(set(tables[first]) & set(tables[second]))
            if len(shared) < OVERLAP_FEWEST:
                continue
            ratios = np.array([tables[first][key] / tables[second][key] for key in shared])
            found[f"{first}~{second}"] = {"bins": len(shared), "median_ratio": round(float(np.median(ratios)), 3),
                                          "median_abs_log": round(float(np.median(np.abs(np.log(ratios)))), 3)}
    return found


def rough_room(views, known, checks=(), held=()):
    """The rough room's record: each view's gain (aligned, `held` keeping theirs), the scale the known size sets, each
    check's measure after it ({name, between, metres} -> measured and ratio), the scaled shell, and the views'
    disagreement before and after their gains."""
    before = disagreement(views)
    views = aligned(views, held)
    scale = scale_of(views, known)
    measured = [{**check, "measured": round(span(views, check["between"]) * scale, 3),
                 "ratio": round(span(views, check["between"]) * scale / check["metres"], 3)} for check in checks]
    points, _ = fused(views, scale)
    return {"scale": round(scale, 4), "held": list(held), "gains": {view["name"]: {"gain": round(view["gain"], 3), "shared": view["shared"]}
                                                 for view in views},
            "known": known, "checks": measured, "shell": shell(points), "points": int(len(points)),
            "disagreement": {"before": spread(before), "after": spread(disagreement(views)), "pairs": before}}


def spread(pairs):
    """The median over view pairs of how far their distances part (median |log ratio|), or None with no pairs."""
    return round(float(np.median([pair["median_abs_log"] for pair in pairs.values()])), 3) if pairs else None
