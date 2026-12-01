"""The strands laid on and over the clothes each drawn frame (#223): the hair rides the Head joint rigidly and the
cloth moves on its own, so a strand that hangs into a garment is stopped at it and lies along it. Round 14
(2026-11-28, owner's close-ups): the stairwell woman's hair passed through her puffer's high collar standing and as
she walked; it never lay on it (from whole9, af909fbfd keeping the body's own high collar, the hair ran into it).

Each strand is followed from its root (which lies on the scalp, outside every garment) to its tip, each step taken as
the strand's own (its rest shape carried along), never from the cloth's normal alone: a generated garment is a thin
two-sided shell wound either way, so the side a strand belongs on is the side it reaches the cloth from. A step whose
segment meets the cloth (or ends within its clearance) is slid along the cloth's plane there, CLEAR_M off it on the
strand's side, its length kept; TRIES times at a curved spot, then left on the plane. Only strands that come within a
voxel of the cloth at all are followed (`near`): the rest are unchanged.

Inside Blender `blender_person.hair_over_cloth` and `blender_body.hair_over` cast the rays (`caster`) on the garments'
BVH as they stand at the frame.

A strand that must never reach a place (a beard hair and the nostrils, `beard.off_nose`, `blender_body.beard_rooted`)
ends before it (`ended_before`), or is dropped when its root or first step is there.

A beard strand grown on the hair step's smoothed beard is moved whole onto the body's skin along its root's own way
out of the skin (`rooted_along`), never to the skin's closest place: its roots stand up to 21 mm off the body's skin
(the hoodie man's, median 7 mm), and the closest place of a root by the jaw's corner or under the nose was the ear
standing out beside it or the nostril's rim over it, so the roots piled there in lines (#223 beard, 2026-12-01: 1327
roots on his ears and their lobes, 523 at his nostrils; along the way 754 and 439, scattered).
"""
import numpy as np

CLEAR_M = 0.002  # a strand point lies this far (metres) off the cloth on its side
TRIES = 3  # a step slid again at most this often where the cloth curves under it
SLACK_M = 0.005  # added to the voxel past the longest step and cloth edge
NOSTRIL_CLEAR_M = 0.002  # a beard strand never comes this near the nose under its tip (`ended_before`)
ROOT_REACH_M = 0.03  # a beard root is moved at most this far along its way onto the body's skin (`rooted_along`)
ROOT_LIFT_M = 0.001  # its cast starts this far out along its way, so a root on the skin meets it
ROOT_FACING = 0.5  # the skin met faces the root's way at least this much (cosine; either side): a nostril's or an
# ear's wall met edge-on is no place for a beard root


def voxel_size(steps, edges):
    """The voxel (m) in whose neighbourhood a step that meets the cloth must start or end: the longest step, the
    longest cloth edge (a point of the cloth is that near a sample of it) and SLACK_M."""
    return float(np.max(steps, initial=0.0) + np.max(edges, initial=0.0) + SLACK_M)


def keys_of(cells):
    """Integer voxel cells (k x 3) as one int64 key each."""
    cells = cells.astype(np.int64) + (1 << 20)
    return (cells[:, 0] << 42) | (cells[:, 1] << 21) | cells[:, 2]


def cloth_keys(points, triangles, size):
    """The sorted keys of the voxels within one voxel of the cloth's corners and triangle middles."""
    samples = np.vstack([points, points[triangles].mean(axis=1)])
    cells = np.unique(np.floor(samples / size).astype(np.int64), axis=0)
    around = np.stack(np.meshgrid(*[np.arange(-1, 2)] * 3, indexing="ij"), axis=-1).reshape(-1, 3)
    return np.unique(keys_of((cells[:, None, :] + around[None]).reshape(-1, 3)))


def near(points, keys, size):
    """Whether each point (k x 3) lies in a voxel next to the cloth."""
    return np.isin(keys_of(np.floor(points / size)), keys, assume_unique=False)


def slid(start, end, location, normal, keep_length):
    """`end` slid onto the plane through `location` CLEAR_M off it on `start`'s side; with `keep_length`, the point
    on that plane at its old distance from `start`, the way it slid."""
    side = np.sign(np.einsum("ki,ki->k", start - location, normal))
    side[side == 0.0] = 1.0
    way = normal * side[:, None]
    moved = end - (np.einsum("ki,ki->k", end - location, way) - CLEAR_M)[:, None] * way
    if not keep_length:
        return moved
    length = np.linalg.norm(end - start, axis=1)
    height = np.einsum("ki,ki->k", start - location, way) - CLEAR_M
    foot = start - height[:, None] * way
    along = moved - foot
    span = np.linalg.norm(along, axis=1)
    held = span > 1e-9
    reach = np.sqrt(np.maximum(length ** 2 - height ** 2, 0.0))
    moved[held] = foot[held] + along[held] * (reach[held] / span[held])[:, None]
    return moved


def step_laid(start, end, cast):
    """Each step `start` -> `end` (k x 3) stopped at the cloth and slid along it (`slid`): the ends."""
    end = end.copy()
    chosen = np.arange(len(start))
    for attempt in range(TRIES + 1):
        if not len(chosen):
            break
        reach = end[chosen] - start[chosen]
        length = np.linalg.norm(reach, axis=1)
        live = length > 1e-9
        chosen, reach, length = chosen[live], reach[live], length[live]
        hit, location, normal = cast(start[chosen], reach / length[:, None], length + CLEAR_M)
        chosen, location, normal = chosen[hit], location[hit], normal[hit]
        end[chosen] = slid(start[chosen], end[chosen], location, normal, attempt < TRIES)
    return end


def laid_over(strands, cast, keys, size):
    """The strands (strands x points x 3, roots first) laid on and over the cloth: `cast(origins, ways, reaches)`
    gives (hit, location, normal) of the first cloth met along each ray; `keys` and `size` its voxels
    (`cloth_keys`). (the strands, how many moved)."""
    laid = strands.copy()
    chosen = np.flatnonzero(near(strands.reshape(-1, 3), keys, size).reshape(strands.shape[:2]).any(axis=1))
    if not len(chosen):
        return laid, 0
    rest = strands[chosen]
    steps = np.diff(rest, axis=1)
    done = rest.copy()
    for number in range(1, rest.shape[1]):
        start = done[:, number - 1]
        end = start + steps[:, number - 1]
        shifted = np.any(start != rest[:, number - 1], axis=1)
        looked = np.flatnonzero(shifted | near(start, keys, size) | near(end, keys, size))
        end[looked] = step_laid(start[looked], end[looked], cast)
        done[:, number] = end
    laid[chosen] = done
    return laid, int(np.any(done != rest, axis=(1, 2)).sum())


def ended_before(strands, near):
    """The strands (strands x points x 3, roots first) ended before their first point `near` (strands x points) a
    place they must not reach, their points spread evenly again along what is left; those near it at their root or
    first point dropped: (the strands, which are kept)."""
    first = np.where(near.any(axis=1), near.argmax(axis=1), strands.shape[1])
    kept = first > 1
    ended = strands.copy()
    for index in np.flatnonzero(kept & (first < strands.shape[1])):
        path = strands[index, :first[index]]
        along = np.r_[0.0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        wanted = np.linspace(0.0, along[-1], strands.shape[1])
        ended[index] = np.stack([np.interp(wanted, along, path[:, axis]) for axis in range(3)], axis=1)
    return ended, kept


def rooted_along(strands, ways, cast):
    """The strands (strands x points x 3, roots first) each moved whole along its root's way out of its skin (`ways`,
    unit) onto the skin `cast` meets (`caster`'s): in against the way first (from ROOT_LIFT_M out), out along it where
    nothing lies under the root, within ROOT_REACH_M; a root meeting nothing, or skin facing its way less than
    ROOT_FACING, is dropped: (the strands, which are kept)."""
    roots = strands[:, 0]
    reaches = np.full(len(roots), ROOT_REACH_M + ROOT_LIFT_M)
    hit, location, normal = cast(roots + ways * ROOT_LIFT_M, -ways, reaches)
    under = ~hit
    if under.any():
        hit[under], location[under], normal[under] = cast(roots[under], ways[under], reaches[under])
    lengths = np.maximum(np.linalg.norm(normal, axis=1), 1e-12)
    facing = np.abs(np.einsum("pi,pi->p", normal, ways)) / lengths >= ROOT_FACING
    kept = hit & facing
    shift = np.where(kept[:, None], location - roots, 0.0)
    return strands + shift[:, None], kept


def caster(tree):
    """`laid_over`'s cast on a BVH tree (mathutils'): (hit, location, normal) of each ray's first face."""
    def cast(origins, ways, reaches):
        hit = np.zeros(len(origins), bool)
        location, normal = np.zeros((len(origins), 3)), np.zeros((len(origins), 3))
        for number, (origin, way, reach) in enumerate(zip(origins, ways, reaches)):
            found = tree.ray_cast(tuple(origin), tuple(way), float(reach))
            if found[0] is not None:
                hit[number], location[number], normal[number] = True, found[0], found[1]
        return hit, location, normal
    return cast
