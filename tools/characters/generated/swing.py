"""The hair swings as the person walks (#223 hairswing, 2026-12-02): the strands rode the Head rigidly and were slid out
of the cloth and skin each frame (`blender_body.hair_over`), so a bob or long waves never moved on their own.

Guide strands are chosen from the hair step's strands (`guides_of`: the longest strand of each GUIDE_SPACING_M cell
of the roots), each made a chain of GUIDE_POINTS particles even in arc (`arc_resampled`) and simulated on Newton
(numpy here, `swung`; Newton rods in `hair_swing.py`): its root and the point after it ride the head (the follicle clamps the
strand's way out of the scalp), the links are stretch-stiff, the chain bends with a hair fibre's stiffness and the air
drags it. Every render strand then follows the guides of its lock (`weights_of`, `offsets_on`): the guides rooted
nearest it, weighed over a lock's reach (LOCK_M), their move off the head-carried rest, in the
head's own frame, at the strand's own arc length; and each guide moves as its lock does (`locked`: its neighbours'
moves weighed the same way), the hair-on-hair friction and cohesion that hold a lock's fibres together (Petrovic,
Henne and Anderson, Volumetric Methods for Simulation and Rendering of Hair, Pixar 2005: the hair's velocities
smoothed over its neighbours). #223 hair, 2026-12-16 (owner on a's film: "hair moves as individual strands", one lock
bouncing alone): the rods meet each other only as capsules 7 mm apart, so a free tip at the hair's outside whipped
alone (a's guide tips up to 5 cm in one frame against their six nearest's 1 cm; at those whips the tip lay farther
from every other guide, 5.6 mm against 2.2 mm, and from the puffer, 3% within 2 cm against 9%: no contact), and each
strand followed its three nearest guides by inverse distance, most of its weight on the guide by its root, so the
strands of one groomed lock followed different guides and parted (`lock_jumps`: a strand's tip's step a frame past
its lock's mean step).

The fibre: Young's modulus HAIR_YOUNG_PA, radius HAIR_RADIUS_M, density HAIR_DENSITY (Robbins, Chemical and Physical
Behavior of Human Hair, 5th ed., 2012: some 3.9 GPa at 65% humidity, 50 to 100 micrometre fibres, 1.32 g/cm3); a guide
is a lock of SCALP_HAIRS over the guides' count (Robbins: 100 000 to 150 000 scalp hairs), its fibres sliding past
each other, so its bending stiffness and its mass are the fibre's times their count (Bertails et al., Super-Helices
for Predicting the Dynamics of Natural Hair, SIGGRAPH 2006, the same law). Bent as a discrete chain, a lock's energy
is EI/(2 l^3) |x[i+1] - 2 x[i] + x[i-1] - rest|^2 per inner point (l the link's length; `bending_forces`), its rest
carried by the head's turn. The rest is sag-free (Twigg and Kacic-Alesic, Optimization for Sag-Free Simulations,
SCA 2011): the groom as made is the shape the hair hangs in under gravity at the walk's first frame, so the hair keeps
the model's shape standing and swings off it as the head moves (`sag_free_rest`). The air drags a lock as a cylinder
across its flow (DRAG_COEFFICIENT, a cylinder's at Reynolds numbers 30 to 100; White, Fluid Mechanics, fig. 7.16) of
the lock's diameter at LOCK_PACKING.

A guide is no free chain: a groomed lock lies in the mass of the hair, its neighbours' contact and friction holding
the style, so every free point is drawn toward its head-carried groom place (`hold_forces`), a spring of HOLD_HZ
damped at HOLD_DAMPING of critical: the style's hold of real-time hair (Han and Harada, Real-Time Hair Simulation
with Efficient Hair Style Preservation, VRIPHYS 2012: TressFX's global shape constraints). Without it (#223 hairswing,
2026-12-02) the sag-free rest held the groom by bending alone, so the links carried no tension and the chain had no
pendulum stiffness against gravity: its softest mode was the lock's bending (some 0.3 Hz on a 40 cm guide), and the
head's walk (0.3 m/s, 6 degrees of turn) drifted the tips 20 to 35 cm off the groom; the film's hair burst into a puff.

The run's measures (`swing_measures`): how far the tips swing off the head-carried rest, how they settle after a
step, and the jitter (the tips' frame-to-frame second difference off the rest, which a smooth swing keeps small).
"""
import numpy as np

GUIDE_SPACING_M = 0.007  # one guide per cell this wide of the roots (some 1500 on a head)
GUIDE_POINTS = 16  # particles along a guide, even in arc
CLAMPED = 2  # the root and the point after it ride the head: the follicle holds the strand's way out
HAIR_YOUNG_PA = 3.9e9  # a hair fibre's Young's modulus (Robbins 2012, 65% RH)
HAIR_RADIUS_M = 35e-6  # a fibre's radius (Robbins: 50 to 100 micrometres across)
HAIR_DENSITY = 1320.0  # kg/m3 (Robbins: 1.32 g/cm3)
SCALP_HAIRS = 100000  # hairs on a head (Robbins: 100 000 to 150 000)
LOCK_PACKING = 0.5  # the share of a lock's cross-section its fibres fill
AIR_DENSITY = 1.2  # kg/m3
DRAG_COEFFICIENT = 1.4  # a cylinder across the flow at Re 30 to 100 (White, Fluid Mechanics, fig. 7.16)
DRAG_ALONG = 0.1  # the drag along a lock, a share of the drag across it
GRAVITY = 9.81
PASSES = 12  # the links' projection passes a substep
STABLE_SHARE = 0.5  # a substep is at most this share of the explicit bending's stable step (2 / its top frequency)
HOLD_HZ = 1.5  # the style's hold: a free point's spring toward its groom place (a lock's sway in a walk, a few cm)
HOLD_DAMPING = 0.5  # its damping, a share of critical: the lock swings and settles within a stride
HOOK_DEG = 120.0  # a guide turning back by more than this is simulated only up to the turn (`unhooked`)
HELD_RAD = 0.1  # the most a rod joint bends under the weight past it (the hair's mass carries a lock near the scalp)
LOCK_GUIDES = 16  # a render strand and a guide are weighed against this many nearest guides (32 drew a frame of a's
# 246k strands in 16.6 s against 8.9, the old three 2.0)
LOCK_M = 0.015  # a lock's reach: hair.py's LOCK_REACH_M (its strands drawn together within it), the weight's sigma
PARTING_M = 0.02  # a guide whose way out differs counts this much farther per unit of (1 - cosine)


def arc_resampled(strands, count):
    """`strands` (S x P x 3) resampled to `count` points even in arc length; (resampled, each strand's length)."""
    steps = np.linalg.norm(np.diff(strands, axis=1), axis=2)
    arcs = np.concatenate([np.zeros((len(strands), 1)), np.cumsum(steps, axis=1)], axis=1)
    lengths = arcs[:, -1]
    wanted = np.linspace(0.0, 1.0, count)[None, :] * lengths[:, None]
    out = np.empty((len(strands), count, 3))
    for axis in range(3):
        out[:, :, axis] = [np.interp(row, arc, strand[:, axis]) for row, arc, strand in
                           zip(wanted, arcs, strands)]
    return out, lengths


def unhooked(strands, count, most=HOOK_DEG, rounds=4):
    """`strands` (S x P x 3) up to the first point where they turn back by more than `most` degrees (a hook: the
    groom's ends curled back into the hair's volume), resampled to `count` points even in arc; (resampled, each one's
    length). Read again on the resampled chain `rounds` times (resampled coarser, a wave's two bends can fold into one
    hook). A rod cannot bend round a hairpin (its curvature binormal is singular at 180 degrees) and a render strand
    past it follows the guide's end (`offsets_on`), so the hook rides the lock it ends."""
    kept = strands
    for _ in range(rounds):
        kept = hook_cut(kept)
        kept, lengths = arc_resampled(kept, count)
    return kept, lengths


def hook_cut(strands, most=HOOK_DEG):
    """`strands` (S x P x 3) with every point past its first turn over `most` degrees laid on that turn's point."""
    ways = np.diff(strands, axis=1)
    ways = ways / np.maximum(np.linalg.norm(ways, axis=2, keepdims=True), 1e-12)
    turns = np.degrees(np.arccos(np.clip(np.sum(ways[:, 1:] * ways[:, :-1], axis=2), -1.0, 1.0)))
    hooked = turns > most
    ends = np.maximum(np.where(hooked.any(axis=1), hooked.argmax(axis=1) + 1, strands.shape[1] - 1), 2)
    after = np.arange(strands.shape[1])[None, :] > ends[:, None]
    return np.where(after[:, :, None], strands[np.arange(len(strands)), ends][:, None], strands)


def guides_of(strands, spacing=GUIDE_SPACING_M):
    """Indices of the guide strands of `strands` (S x P x 3): the longest strand rooted in each `spacing` cell."""
    lengths = np.linalg.norm(np.diff(strands, axis=1), axis=2).sum(axis=1)
    cells = np.floor(strands[:, 0] / spacing).astype(np.int64)
    _, cell = np.unique(cells, axis=0, return_inverse=True)
    cell = cell.ravel()
    order = np.lexsort((-lengths, cell))  # by cell, the longest first
    first = np.r_[True, cell[order][1:] != cell[order][:-1]]
    return np.sort(order[first])


def lock_of(count):
    """A guide's lock when `count` guides share the head: (fibres in it, its bending stiffness EI in N m^2, its mass
    per metre in kg/m, its diameter in m)."""
    fibres = SCALP_HAIRS / count
    area = np.pi * HAIR_RADIUS_M ** 2
    stiffness = fibres * HAIR_YOUNG_PA * np.pi * HAIR_RADIUS_M ** 4 / 4.0
    return fibres, stiffness, fibres * HAIR_DENSITY * area, 2.0 * np.sqrt(fibres * area / LOCK_PACKING / np.pi)


def second_differences(points):
    """Each inner point's x[i+1] - 2 x[i] + x[i-1] along the chains `points` (G x K x 3): G x (K-2) x 3."""
    return points[:, 2:] - 2.0 * points[:, 1:-1] + points[:, :-2]


def bending_forces(points, rest, coefficient):
    """The bending force on each point of the chains `points` (G x K x 3) whose second differences rest at `rest`
    (G x (K-2) x 3): -dE/dx of E = coefficient (G) * sum |second difference - rest|^2."""
    off = second_differences(points) - rest
    scale = (2.0 * coefficient)[:, None, None]
    forces = np.zeros_like(points)
    forces[:, :-2] -= scale * off
    forces[:, 1:-1] += 2.0 * scale * off
    forces[:, 2:] -= scale * off
    return forces


def bending_coefficient(stiffness, link):
    """E's coefficient per guide for a lock of bending stiffness `stiffness` with links `link` long (G): EI/(2 l^3)."""
    return stiffness / (2.0 * np.asarray(link, float) ** 3)


def sag_free_rest(points, coefficient, mass, gravity):
    """The bending rest (G x (K-2) x 3) under which the chains `points` (G x K x 3, the first CLAMPED held) hang still
    under `gravity` (3,) with `mass` (G) on each free point: each free point's bending force carries its weight."""
    count = points.shape[1]
    inner = count - 2
    operator = np.zeros((inner, count))  # D: second differences of the points
    for row in range(inner):
        operator[row, row:row + 3] = (1.0, -2.0, 1.0)
    free = operator.T[CLAMPED:]  # D^T's rows of the free points: (K - CLAMPED) x (K - 2), square when CLAMPED is 2
    load = mass[:, None, None] * np.asarray(gravity, float)[None, None, :] / (2.0 * coefficient)[:, None, None]
    load = np.broadcast_to(load, (len(points), count - CLAMPED, 3))
    off = np.linalg.solve(free[None], load)  # D^T off = m g / (2 c) on the free points
    return second_differences(points) - off


def drag_forces(points, velocities, coefficient):
    """The air's drag on each point of the chains (G x K x 3) moving at `velocities` through still air: quadratic,
    across the lock at `coefficient` (G: 1/2 rho Cd D l) and DRAG_ALONG of that along it."""
    ways = np.gradient(points, axis=1)
    ways /= np.maximum(np.linalg.norm(ways, axis=2, keepdims=True), 1e-12)
    along = np.sum(velocities * ways, axis=2, keepdims=True) * ways
    across = velocities - along
    scale = coefficient[:, None, None]
    return -scale * (np.linalg.norm(across, axis=2, keepdims=True) * across
                     + DRAG_ALONG * np.linalg.norm(along, axis=2, keepdims=True) * along)


def hold_forces(points, velocities, targets, target_velocities, mass):
    """The style's hold on each point of the chains (G x K x 3): a spring of HOLD_HZ toward `targets` (the groom
    carried by the head), damped at HOLD_DAMPING of critical against `target_velocities`, on `mass` (G) a point."""
    rate = 2.0 * np.pi * HOLD_HZ
    return mass[:, None, None] * (rate ** 2 * (targets - points)
                                  + 2.0 * HOLD_DAMPING * rate * (target_velocities - velocities))


def swung(rest, matrices, fps, coefficient, mass, drag, substeps, iterations=PASSES, kept=None):
    """The chains `rest` (G x K x 3 in the head's frame) swung through the head's `matrices` (F x 4 x 4) at `fps` in
    numpy: the first CLAMPED carried, the bending toward the sag-free rest turned by the
    head, the hold, the drag and gravity laid on the rest, the links held to their length by `iterations`
    Gauss-Seidel passes a substep, then the free points kept off the surfaces by `kept` (`kept_off`'s, given the
    frame and the substep's share of the way to the next; none: no surfaces), the push moving them but never setting
    their speed (taken as speed over the substep, a 2 cm push was 150 m/s and a puffer's collar threw locks 38 cm
    in three still frames, #223 head8). Pushed before the links, or before and after, the walk's puffer threw 3
    locks over 15 cm (11 over 8 cm) where pushed after them none was (7 over 8 cm; one 8 cm lock held against the
    collar stretched 160%, its strands with it). The points at each frame (F x G x K x 3,
    in the scene)."""
    gravity = np.array([0.0, 0.0, -GRAVITY])
    first = rest @ matrices[0][:3, :3].T + matrices[0][:3, 3]
    lengths = np.linalg.norm(np.diff(first, axis=1), axis=2)
    bend = sag_free_rest(first, coefficient, mass, gravity) @ np.linalg.inv(matrices[0][:3, :3]).T
    damping = 1.0 / top_frequency(coefficient, mass)
    dt = 1.0 / fps / substeps
    points, speeds = first.copy(), np.zeros_like(first)
    out = [first.copy()]
    for frame in range(len(matrices) - 1):
        for number in range(substeps):
            at = matrices[frame] + (matrices[frame + 1] - matrices[frame]) * (number / substeps)
            then = matrices[frame] + (matrices[frame + 1] - matrices[frame]) * ((number + 1) / substeps)
            targets = rest @ at[:3, :3].T + at[:3, 3]
            ahead = rest @ then[:3, :3].T + then[:3, 3]
            moving = (ahead - targets) / dt
            points[:, :CLAMPED], speeds[:, :CLAMPED] = targets[:, :CLAMPED], moving[:, :CLAMPED]
            rate = second_differences(speeds)
            force = (bending_forces(points, bend @ at[:3, :3].T, coefficient)
                     + bending_forces(np.zeros_like(points), -rate * damping[:, None, None], coefficient)
                     + hold_forces(points, speeds, targets, moving, mass) + drag_forces(points, speeds, drag))
            speeds[:, CLAMPED:] += dt * (force[:, CLAMPED:] / mass[:, None, None] + gravity)
            before = points.copy()
            points[:, CLAMPED:] += dt * speeds[:, CLAMPED:]
            points[:, :CLAMPED] = ahead[:, :CLAMPED]
            for _ in range(iterations):
                for link in range(CLAMPED - 1, points.shape[1] - 1):
                    way = points[:, link + 1] - points[:, link]
                    long = np.maximum(np.linalg.norm(way, axis=1, keepdims=True), 1e-12)
                    fix = (long - lengths[:, link, None]) * way / long
                    if link >= CLAMPED:  # both ends free: each moves half
                        points[:, link] += 0.5 * fix
                        points[:, link + 1] -= 0.5 * fix
                    else:
                        points[:, link + 1] -= fix
            speeds[:, CLAMPED:] = (points[:, CLAMPED:] - before[:, CLAMPED:]) / dt
            if kept is not None:  # placed, never sped: a push's whole length over one substep threw locks off
                points[:, CLAMPED:] = kept(points[:, CLAMPED:], frame, (number + 1) / substeps)
        out.append(points.copy())
    return np.array(out)


def transported_frames(chains):
    """Each segment's material frame of the chains `chains` (G x K x 3) as xyzw quaternions (G x (K-1) x 4): local +Z
    along the segment, the first frame the shortest turn of +Z onto it, each next carried by parallel transport (the
    shortest turn of the segment before onto the next), as Newton's rods take them."""
    from scipy.spatial.transform import Rotation
    ways = np.diff(chains, axis=1)
    ways = ways / np.maximum(np.linalg.norm(ways, axis=2, keepdims=True), 1e-12)
    up = np.array([0.0, 0.0, 1.0])
    frames = [shortest_turn(np.broadcast_to(up, ways[:, 0].shape), ways[:, 0])]
    for segment in range(1, ways.shape[1]):
        frames.append(shortest_turn(ways[:, segment - 1], ways[:, segment]) * frames[-1])
    return np.stack([Rotation.as_quat(frame) for frame in frames], axis=1)


def shortest_turn(before, after):
    """The shortest rotations (scipy) turning the unit vectors `before` onto `after` (N x 3 each)."""
    from scipy.spatial.transform import Rotation
    axes = np.cross(before, after)
    sines = np.linalg.norm(axes, axis=1)
    angles = np.arctan2(sines, np.sum(before * after, axis=1))
    lone = sines < 1e-12  # parallel: no turn (a reversal never happens along a hair)
    axes[lone] = 0.0
    axes[~lone] /= sines[~lone, None]
    return Rotation.from_rotvec(axes * angles[:, None])


def held_bending(chains, masses, stiffness, held=None):
    """Each rod joint's bending stiffness (G x (K-2), N m/rad) for the chains `chains` (G x K x 3 at the walk's first
    frame, the first segment carried) with `masses` (G x (K-1), kg a segment): the lock's own `stiffness` (G, N m/rad),
    or where the weight past a joint would bend it more than `held` (rad) at that, the stiffness that holds it to
    `held` (HELD_RAD when None, read at the call). A lock lies in the mass of the hair, which carries its weight near the scalp (a single fibre holds itself
    out some 5 cm, (EI / (rho A g))^(1/3) with Robbins' numbers); its tip, carrying almost nothing, keeps the lock's
    own and swings free. The weight's moment about each inner node: sum over the segments past it of (their middle -
    the node) x (their mass) g; and where the lock past the node stands over it, the weight's rise (g times the sum of
    their mass times their height over the node) is added: gravity turns a lock standing up further the further it
    leans (an inverted pendulum's stiffness), so a lock combed up off the scalp is held as hard as one laid out
    sideways. Held by its tiny moment alone (its weight acts along it), a's 12 to 20 cm locks combed up at the temple
    and crown fell over in the settle, 17 to 27 cm off their groom (#223 hair26). A hanging lock's rise is below the
    node and adds nothing: it swings free."""
    held = HELD_RAD if held is None else held
    middles = 0.5 * (chains[:, 1:] + chains[:, :-1])
    weights = masses[:, :, None] * np.array([0.0, 0.0, -GRAVITY])
    moments = np.zeros((len(chains), chains.shape[1] - 2))
    for joint in range(1, chains.shape[1] - 1):
        arms = middles[:, joint:] - chains[:, joint, None]
        moments[:, joint - 1] = np.linalg.norm(np.cross(arms, weights[:, joint:]).sum(axis=1), axis=1)
        moments[:, joint - 1] += np.maximum(GRAVITY * np.sum(masses[:, joint:] * arms[:, :, 2], axis=1), 0.0)
    return np.maximum(np.asarray(stiffness, float)[:, None], moments / held)


def top_frequency(coefficient, mass):
    """The explicit bending's top angular frequency per guide (rad/s): the chain's stiffest mode, 32 c / m."""
    return np.sqrt(32.0 * coefficient / mass)


def substeps_for(frame_seconds, frequency):
    """Substeps a frame needs for the explicit bending at angular `frequency` to stay stable."""
    return int(np.ceil(frame_seconds / (STABLE_SHARE * 2.0 / float(np.max(frequency)))))


def lock_weights(roots, ways, guide_roots, guide_ways, count=LOCK_GUIDES, reach=LOCK_M, chunk=2048):
    """The guides each root (with its way out, unit) moves with: its `count` nearest guides by root, a guide whose way
    out differs counted PARTING_M farther per unit of (1 - cosine), so a strand never follows a guide across a
    parting, weighed by a Gaussian of `reach`, a lock's (indices N x count, weights N x count summing to 1, the
    nearest first)."""
    count = min(count, len(guide_roots))
    indices = np.empty((len(roots), count), np.int64)
    weights = np.empty((len(roots), count))
    for start in range(0, len(roots), chunk):
        part = slice(start, start + chunk)
        distance = np.linalg.norm(roots[part, None] - guide_roots[None], axis=2)
        distance += PARTING_M * (1.0 - ways[part] @ guide_ways.T)
        near = np.argpartition(distance, count - 1, axis=1)[:, :count]
        found = np.take_along_axis(distance, near, axis=1)
        order = np.argsort(found, axis=1)
        near, found = np.take_along_axis(near, order, axis=1), np.take_along_axis(found, order, axis=1)
        weight = np.exp(-0.5 * (found ** 2 - found[:, :1] ** 2) / reach ** 2)
        indices[part], weights[part] = near, weight / weight.sum(axis=1, keepdims=True)
    return indices, weights


def weights_of(strands, guides, count=LOCK_GUIDES, reach=LOCK_M):
    """The guides each strand (S x P x 3) follows: the guides (G x K x 3) of its lock (`lock_weights`). Its three
    nearest by inverse distance put most of a strand's weight on the guide by its root, so neighbouring strands of
    one lock followed different guides and parted as those swung (#223 hair, 2026-12-16)."""
    return lock_weights(strands[:, 0], ways_of(strands), guides[:, 0], ways_of(guides), count, reach)


def ways_of(strands):
    """Each strand's way out of its root (unit): its root to its fourth point."""
    ways = strands[:, min(3, strands.shape[1] - 1)] - strands[:, 0]
    return ways / np.maximum(np.linalg.norm(ways, axis=1, keepdims=True), 1e-12)


def offsets_on(strands, guide_offsets, guide_lengths, indices, weights):
    """Each point of `strands` (S x P x 3) moved as its guides moved (`guide_offsets`, G x K x 3, even in arc over
    `guide_lengths`): each guide's move at the point's own arc length from the root (its tip's past its end), mixed
    by `weights`. The moves (S x P x 3)."""
    steps = np.linalg.norm(np.diff(strands, axis=1), axis=2)
    arcs = np.concatenate([np.zeros((len(strands), 1)), np.cumsum(steps, axis=1)], axis=1)
    count = guide_offsets.shape[1]
    moves = np.zeros_like(strands)
    for column in range(indices.shape[1]):
        guide = indices[:, column]
        place = np.clip(arcs / np.maximum(guide_lengths[guide], 1e-9)[:, None], 0.0, 1.0) * (count - 1)
        low = np.minimum(np.floor(place).astype(np.int64), count - 2)
        share = (place - low)[:, :, None]
        rows = guide[:, None]
        moved = guide_offsets[rows, low] * (1.0 - share) + guide_offsets[rows, low + 1] * share
        moves += weights[:, column, None, None] * moved
    return moves


def locked(guides, offsets, lengths, follow):
    """The guides' moves (`offsets`: G x K x 3, one frame) as their locks move: each guide's move the mean of its
    lock's (`lock_weights` among the guides, itself the nearest, worked once into `follow` under "locks"), each read
    at the guide's own arc length (`offsets_on`). A guide alone (none within its reach) keeps its own move."""
    if "locks" not in follow:
        follow["locks"] = lock_weights(guides[:, 0], ways_of(guides), guides[:, 0], ways_of(guides))
    indices, weights = follow["locks"]
    return offsets_on(guides, offsets, lengths, indices, weights)


def strands_swung(strands, record, frame, follow):
    """The strands (S x P x 3 in the groom's Blender space) moved as their locks swung at `frame` (swing.npz's
    `record`: offsets, guides, lengths): the guides moved as their locks (`locked`), each strand following its lock's
    guides (`weights_of`), both worked once into the dict `follow`."""
    guides = record["guides"].astype(np.float64)
    lengths = record["lengths"].astype(np.float64)
    if "weights" not in follow:
        follow["weights"] = weights_of(strands, guides)
    indices, weights = follow["weights"]
    moves = locked(guides, record["offsets"][frame].astype(np.float64), lengths, follow)
    return strands + offsets_on(strands, moves, lengths, indices, weights)


def lock_jumps(tips, roots, reach=LOCK_M):
    """How far each strand's tip steps a frame past its lock's mean step (`tips`: F x N x 3 over frames; its lock
    every strand rooted within `reach` of its `roots`, itself too): F-1 x N, in metres. A lock swinging moves its
    strands together and reads near 0; a strand or a guide whipping alone reads its own step."""
    from scipy.sparse import csr_matrix  # here alone: the Newton pod runs this module without scipy's sparse use
    from scipy.spatial import cKDTree
    pairs = cKDTree(roots).query_pairs(reach, output_type="ndarray")
    rows = np.concatenate([pairs[:, 0], pairs[:, 1], np.arange(len(roots))])
    columns = np.concatenate([pairs[:, 1], pairs[:, 0], np.arange(len(roots))])
    near = csr_matrix((np.ones(len(rows)), (rows, columns)), shape=(len(roots), len(roots)))
    counts = np.asarray(near.sum(axis=1)).ravel()
    steps = np.diff(tips, axis=0)
    mean = np.stack([near @ step / counts[:, None] for step in steps])
    return np.linalg.norm(steps - mean, axis=2)


def oriented(triangles):
    """`triangles` (T x 3) wound one way across every edge two of them share, piece by piece (a generated garment is
    wound either way, and the side a strand keeps is read off a face's normal); a non-orientable piece keeps the first
    winding reached. The triangles."""
    out = np.array(triangles, np.int64)
    edges = {}
    for face, corners in enumerate(out):
        for start in range(3):
            key = tuple(sorted((int(corners[start]), int(corners[(start + 1) % 3]))))
            edges.setdefault(key, []).append(face)
    seen = np.zeros(len(out), bool)
    for first in range(len(out)):
        if seen[first]:
            continue
        seen[first], queue = True, [first]
        while queue:
            face = queue.pop()
            corners = out[face]
            for start in range(3):
                low, high = int(corners[start]), int(corners[(start + 1) % 3])
                for other in edges[tuple(sorted((low, high)))]:
                    if seen[other]:
                        continue
                    theirs = [int(value) for value in out[other]]
                    same = any(theirs[step] == low and theirs[(step + 1) % 3] == high for step in range(3))
                    if same:  # the shared edge runs the same way in both: the other is wound the other way
                        out[other] = out[other][::-1]
                    seen[other] = True
                    queue.append(other)
    return out


def rim_edges(triangles):
    """Per triangle a mask of its edges no other triangle shares (bit 0: corners 0-1, bit 1: 1-2, bit 2: 2-0)."""
    keys = np.sort(np.stack([triangles[:, [0, 1]], triangles[:, [1, 2]], triangles[:, [2, 0]]], axis=1), axis=2)
    flat = keys.reshape(-1, 2)
    _, inverse, counts = np.unique(flat, axis=0, return_inverse=True, return_counts=True)
    alone = (counts[inverse.ravel()] == 1).reshape(-1, 3)
    return (alone * np.array([1, 2, 4])).sum(axis=1).astype(np.int32)


def swing_measures(offsets, lengths, fps, start):
    """The tips' swing off the head-carried rest from frame `start` on (`offsets`: F x G x K x 3, in metres; the
    guides' `lengths`): the swing's 95th percentile and most (m), the jitter (the tips' second difference over frames,
    its 99th percentile, m) and the swing's mean speed (m/s), the long guides' alone (over half the longest)."""
    long = lengths > 0.5 * lengths.max()
    tips = offsets[start:, long, -1]
    swing = np.linalg.norm(tips, axis=2)
    jitter = np.linalg.norm(tips[2:] - 2.0 * tips[1:-1] + tips[:-2], axis=2)
    speed = np.linalg.norm(np.diff(tips, axis=0), axis=2) * fps
    return {"swing_p95_m": float(np.percentile(swing, 95)), "swing_most_m": float(swing.max()),
            "jitter_p99_m": float(np.percentile(jitter, 99)), "speed_mean_m_s": float(speed.mean()),
            "guides": int(long.sum())}


SHORT_M = 0.06  # a guide shorter than this rides the head whole (short hair barely swings, and its fine links would
# need a hundred times the substeps)
FPS = 30.0  # the garment run's frames a second (the layered job's rate)
SETTLE_S = 0.5  # the walk's first frame held this long before it plays (the sag-free rest hangs still already)
REACH_M = 0.05  # a surface keeps a point off it only within this of its nearest point there
PASSED_M = 0.005  # a point this far behind its nearest place's plane was never pushed through it in one substep: its
# nearest place is across a thin part or a fold (#223 hairswing: held there, points leapt through ears and folds)
LAY_LEAST_M = 1e-6  # a laid step shorter than this along the surface is left as groomed (it has no way along it)
LAY_TRIES = 3  # a groom's step laid on a garment (`laid_on`) is set out this often where the garment curves under it
CONTACT_ROOM = 3.0  # a rod run's broad phase, contacts and per-capsule contact lists hold this many times what its laid
# groom's collision has (`contact_room`): a's full head at its laid groom, 9.2M pairs, 5.5M contacts, 1219 on one capsule
SKIN_CLEAR_M = 0.003  # a guide point stays this far off the skin (a lock is a millimetre thick)
TO_BLENDER = np.array(((1.0, 0, 0, 0), (0, 0, -1.0, 0), (0, 1.0, 0, 0), (0, 0, 0, 1.0)))  # glTF (y up) to Blender


def head_carried(guides, matrices):
    """The chains `guides` (G x K x 3 in the groom's space) carried rigidly by the head through the groom's space at
    each frame (`matrices` F x 4 x 4, `groom_frames`): F x G x K x 3 in the scene."""
    return np.einsum("fij,gkj->fgki", matrices[:, :3, :3], guides) + matrices[:, None, None, :3, 3]


def groom_frames(worlds, joints, head, head_to_rig, hair_scale):
    """The groom's space (Blender's z-up copy of the groom's own, as blender_body.hair_dressed lays the strands) in
    Blender's scene at each of the run's frames (`worlds`: F x J x 4 x 4 joint worlds, glTF; `joints` their binds;
    `head` the Head's index): the Head's move from its bind times body.npz's head_to_rig over its hair_scale."""
    scaled = np.diag([1.0 / hair_scale] * 3 + [1.0])
    inverse = np.linalg.inv(TO_BLENDER)
    moves = worlds[:, head] @ np.linalg.inv(joints[head])
    return TO_BLENDER @ moves @ head_to_rig @ scaled @ inverse


def point_normals(points, triangles):
    """Each point's normal (unit; area-weighted over its triangles as wound) of the surfaces `points` (F x V x 3)."""
    corners = points[:, triangles]
    faces = np.cross(corners[:, :, 1] - corners[:, :, 0], corners[:, :, 2] - corners[:, :, 0])
    normals = np.zeros_like(points)
    for corner in range(3):
        np.add.at(normals, (slice(None), triangles[:, corner]), faces)
    return normals / np.maximum(np.linalg.norm(normals, axis=2, keepdims=True), 1e-12)


def kept_off(surfaces):
    """A keep-off for `swung`: [(points F x V x 3 in the scene, their normals, the clearance)] per surface. At each
    frame every point finds its nearest surface point (scipy's KD-tree); through the frame a point within REACH_M of
    it and less than the clearance in front of its tangent plane is set the clearance in front of it, unless it is
    more than PASSED_M behind the plane (its nearest place is across a thin part or a fold). A point is held by a
    surface only from the side it came within REACH_M of it on: one that came within the clearance or behind it (a
    lock lying in the hair's mass on the scalp at the start, a lock the collar comes up behind in the walk) is never
    held by it until it leaves that reach. Held from where each point first lay, every frame's slightly other nearest
    place pushed the still hair outward frame after frame (13 cm in 12 still frames, #223 head8); judged only at the
    start, locks the walking puffer's collar came up to from inside were pushed through it two centimetres a substep
    and back by their links, and flew 20 to 35 cm. The plane moves between the frame's place and the next's by the
    substep's share. A guide's links then hold its length, so a lock slides over a shoulder rather than through it."""
    from scipy.spatial import cKDTree
    state = {"frame": None, "nearest": None, "sides": None}

    def kept(points, frame, share):
        flat = points.reshape(-1, 3)
        if state["frame"] != frame:
            state["frame"] = frame
            state["nearest"] = [cKDTree(places[frame]).query(flat)[1] for places, _, _ in surfaces]
        if state["sides"] is None:
            state["sides"] = [np.zeros(len(flat), np.int8) for _ in surfaces]
        out = flat.copy()
        for number, (places, normals, clear) in enumerate(surfaces):
            nearest, side = state["nearest"][number], state["sides"][number]
            after = min(frame + 1, len(places) - 1)
            on = places[frame, nearest] * (1.0 - share) + places[after, nearest] * share
            normal = normals[frame, nearest]
            off = np.einsum("pi,pi->p", out - on, normal)
            near = np.linalg.norm(out - on, axis=1) < REACH_M
            side[~near] = 0
            coming = near & (side == 0)
            side[coming] = np.where(off[coming] >= clear, 1, -1)
            pushed = near & (side == 1) & (off < clear) & (off > -PASSED_M)
            out[pushed] += ((clear - off)[:, None] * normal)[pushed]
        return out.reshape(points.shape)

    return kept


def guide_numbers(first):
    """The lock's numbers for the chains `first` (G x K x 3 in the scene at the first frame): (links, mass, bending
    coefficient, drag coefficient) per guide."""
    links = np.linalg.norm(np.diff(first, axis=1), axis=2).mean(axis=1)
    _, stiffness, per_metre, diameter = lock_of(len(first))
    return (links, per_metre * links, bending_coefficient(stiffness, links),
            0.5 * AIR_DENSITY * DRAG_COEFFICIENT * diameter * links)


def crossing(chains, places, triangles, centre, reach=REACH_M, passed=PASSED_M):
    """Which of the chains `chains` (G x K x 3, the walk's first frame) pass through the sheet `places` (V x 3,
    `triangles`): a node within `reach` of the sheet's nearest point and more than `passed` behind it, its outward side
    the one most of its faces turn away from `centre` (a garment is wound either way). A lock the groom laid through
    the collar is never pushed out of it by a solver that takes the sheet's far side for its inside."""
    from scipy.spatial import cKDTree
    normals = outward_normals(places, triangles, centre)
    flat = chains.reshape(-1, 3)
    distance, nearest = cKDTree(places).query(flat)
    signed = np.einsum("pi,pi->p", flat - places[nearest], normals[nearest])
    behind = (distance < reach) & (signed < -passed)
    return behind.reshape(chains.shape[:2]).any(axis=1)


def outward_normals(places, triangles, centre):
    """The sheet `places` (V x 3, `triangles`)'s point normals turned to the side most of its faces turn away from
    `centre` on (a garment is wound either way)."""
    normals = point_normals(places[None], oriented(triangles))[0]
    return normals * (np.sign(np.sum(normals * (places - centre), axis=1).sum()) or 1.0)


def laid_on(chains, sheets, reach=REACH_M, tries=LAY_TRIES):
    """The chains `chains` (G x K x 3, the walk's first frame, the first CLAMPED on the head) groomed to lie on the
    surfaces `sheets` [(places V x 3, their outward normals, clearance)] from the start: followed from the root, each
    free node is its groom's step taken from the node before (the step carried along, as `over_cloth` lays a strand),
    and where that lands within `reach` of a surface's nearest point and less than its clearance out of it, or behind
    it (a lock the groom laid through the puffer or the skin), it is set the clearance out along that point's normal
    and the step given its length back, `tries` times. Left in, the solver pushed those locks out during the settle
    and the push turned the whole lock (#223 hair26: a's locks in the puffer's 15 mm clearance and her front locks
    groomed 2 to 13 mm into her cheek and neck, up to 12 cm off their groom at the walk's first frame). A laid step
    never turns back from the step before it by more than HOOK_DEG (`turned_at_most`), as `unhooked` keeps the groom:
    a lock groomed through a garment had each step set out to the clearance from the one before, and where the
    groom's way along the sheet turned round past it (a lock heading straight through c's scarf) the laid lock went
    along the sheet and back, a hairpin; 1401 of her 3457 guides turned over 120 degrees (201 over 170) against 3 as
    groomed, and the rods round a hairpin settled to NaN (#223 hair, 2026-12-12: every NaN rod of a subset turned 170
    degrees or more, none under 120). (the laid chains, each node's move G x K)."""
    from scipy.spatial import cKDTree
    found = [(cKDTree(places), places, normals, clear) for places, normals, clear in sheets]
    steps = np.diff(chains, axis=1)
    links = np.linalg.norm(steps, axis=2)
    laid = chains.copy()
    for node in range(CLAMPED, laid.shape[1]):
        before = laid[:, node - 1]
        coming = before - laid[:, node - 2]
        landed = before + steps[:, node - 1]
        for _ in range(tries):
            for tree, places, normals, clear in found:
                distance, nearest = tree.query(landed)
                signed = np.einsum("pi,pi->p", landed - places[nearest], normals[nearest])
                inside = (distance < reach) & (signed < clear)
                landed[inside] += ((clear - signed)[:, None] * normals[nearest])[inside]
            way = landed - before
            across = np.linalg.norm(way, axis=1) < LAY_LEAST_M  # a step straight into the surface has no way along
            way[across] = steps[across, node - 1]  # it: it is left as groomed, for the solver
            way = turned_at_most(way, coming, HOOK_DEG)
            landed = before + links[:, node - 1, None] * way / np.maximum(np.linalg.norm(way, axis=1, keepdims=True),
                                                                          1e-12)
        laid[:, node] = landed
    return laid, np.linalg.norm(laid - chains, axis=2)


def turned_at_most(ways, coming, most):
    """The steps `ways` (N x 3) each turned toward the step before it, `coming` (N x 3), until it turns from it by at
    most `most` degrees, its length kept; a step turning straight back is turned about any axis across `coming`."""
    unit = coming / np.maximum(np.linalg.norm(coming, axis=1, keepdims=True), 1e-12)
    lengths = np.linalg.norm(ways, axis=1, keepdims=True)
    cosines = np.sum(ways * unit, axis=1) / np.maximum(lengths[:, 0], 1e-12)
    side = ways / np.maximum(lengths, 1e-12) - cosines[:, None] * unit
    spare = np.cross(unit, np.where(np.abs(unit[:, :1]) < 0.9, [[1.0, 0.0, 0.0]], [[0.0, 1.0, 0.0]]))
    side = np.where(np.linalg.norm(side, axis=1, keepdims=True) > 1e-9, side, spare)
    side /= np.linalg.norm(side, axis=1, keepdims=True)
    angle = np.radians(most)
    over = cosines < np.cos(angle)
    turned = (np.cos(angle) * unit + np.sin(angle) * side) * lengths
    return np.where(over[:, None], turned, ways)


def contact_room(pairs, shape0, shape1, shape_body, moving, room=CONTACT_ROOM):
    """The room a rod run's contacts need, from one collision of its laid groom as Newton counts it: (`pairs`, the
    broad phase's candidate pairs; `shape0`, `shape1`, its contacts' shapes; `shape_body` each shape's body, -1 a
    static surface; `moving` each body's flag, False a kinematic root) to (candidate pairs, contacts, the most contacts
    on one moving body), each `room` times its measure. A contact is listed under each moving body it touches, never
    under a surface or a root (SolverVBD's per-body lists): sized by what touches, not by every two shapes (a's 47 448
    capsules are 1.03e9 pairs, 8.2 GB a buffer, and the explicit list's two copies overran the 24 GB card; #223
    hairfit29)."""
    bodies = np.concatenate([shape_body[shape0], shape_body[shape1]])
    bodies = bodies[bodies >= 0]
    held = np.bincount(bodies[moving[bodies]], minlength=len(moving)).max(initial=0)
    return tuple(int(np.ceil(room * max(int(value), 1))) for value in (pairs, len(shape0), held))


def stretch_of(points, rest_lengths):
    """Each link's stretch over its rest length through the frames (`points` F x G x K x 3): (99th percentile, most)."""
    stretch = np.linalg.norm(np.diff(points, axis=2), axis=3) / np.maximum(rest_lengths[None], 1e-12) - 1.0
    return float(np.percentile(np.abs(stretch), 99)), float(np.abs(stretch).max())


def walked(guides, matrices, fps, surfaces):
    """The guide chains `guides` (G x K x 3 in the groom's space) swung through the walk (`matrices`, the groom's
    space at each frame, `groom_frames`) at `fps`, kept off the `surfaces` (`kept_off`'s, at the same frames), the walk's
    first frame held SETTLE_S first: (each guide point's move off its head-carried rest in the groom's space, F x G x K
    x 3; the measures). A guide shorter than SHORT_M rides the head whole (its moves none)."""
    settle = int(round(SETTLE_S * fps))
    held = np.concatenate([np.repeat(matrices[:1], settle, axis=0), matrices])
    first = guides @ matrices[0][:3, :3].T + matrices[0][:3, 3]
    lengths = np.linalg.norm(np.diff(first, axis=1), axis=2).sum(axis=1)
    long = lengths >= SHORT_M
    links, mass, coefficient, drag = guide_numbers(first[long])
    rest = guides[long].copy()
    substeps = substeps_for(1.0 / fps, top_frequency(coefficient, mass))
    held_surfaces = [(np.concatenate([np.repeat(places[:1], settle, axis=0), places]),
                      np.concatenate([np.repeat(normals[:1], settle, axis=0), normals]), clear)
                     for places, normals, clear in surfaces]
    kept = kept_off(held_surfaces) if held_surfaces else None
    points = swung(rest, held, fps, coefficient, mass, drag, substeps, kept=kept)[settle:]
    carried = np.einsum("fij,gkj->fgki", matrices[:, :3, :3], rest) + matrices[:, None, None, :3, 3]
    inverse = np.linalg.inv(matrices[:, :3, :3])
    offsets = np.zeros((len(matrices),) + guides.shape)
    offsets[:, long] = np.einsum("fij,fgkj->fgki", inverse, points - carried)
    rest_links = np.linalg.norm(np.diff(first[long], axis=1), axis=2)
    measures = swing_measures(offsets, lengths, fps, 0)
    measures.update(zip(("stretch_p99", "stretch_most"), stretch_of(points, rest_links)))
    measures.update(substeps=int(substeps), swinging=int(long.sum()), riding=int((~long).sum()))
    return offsets, measures


def near_head(places, centre, reach):
    """Which points of the surfaces `places` (F x V x 3) lie within `reach` of `centre` at the first frame."""
    return np.linalg.norm(places[0] - centre, axis=1) < reach


def surface_of(places, triangles, clear, centre, reach):
    """One surface for `kept_off` in Blender's scene (`places` F x V x 3 glTF, its triangles wound one way): its points
    within `reach` of `centre` at the first frame, their normals, `clear`."""
    places = places @ TO_BLENDER[:3, :3].T
    normals = point_normals(places, oriented(triangles))
    kept = near_head(places, centre, reach)
    return places[:, kept], normals[:, kept], clear


def main(argv=None):
    """python -m tools.characters.generated.swing <body folder> <groom folder> <led_in.npz> <run.npz> <out folder>
    [<garment>=<clear m> ...]: the hair's guides swung through the run's walk (`walked`) kept off the skin and the
    named garments' sheets, to <out>/swing.npz (`offsets` F x G x K x 3 in the groom's Blender space, as
    `strands_swung` reads them; `guides`, `lengths`) and <out>/swing.json (the measures)."""
    import argparse
    import json
    import pathlib
    parser = argparse.ArgumentParser()
    for name in ("body", "groom", "led_in", "run", "out"):
        parser.add_argument(name)
    parser.add_argument("garments", nargs="*")
    given = parser.parse_args(argv)
    record = np.load(pathlib.Path(given.body) / "body.npz")
    groom = np.load(pathlib.Path(given.groom) / "groom.npz")
    led, run = np.load(given.led_in), np.load(given.run)
    start, count = int(led["clip_start"]), min(len(run[name.split("=")[0]]) for name in given.garments) \
        if given.garments else len(led["frames"]) - int(led["clip_start"])
    names = [str(name) for name in led["names"]]
    matrices = groom_frames(led["worlds"][start:start + count], led["joints"], names.index("Head"),
                            record["head_to_rig"], float(record["hair_scale"]))
    strands = groom["points"].astype(np.float64).reshape(len(groom["counts"]), -1, 3) @ TO_BLENDER[:3, :3].T
    guides, lengths = arc_resampled(strands[guides_of(strands)], GUIDE_POINTS)
    placed = guides @ matrices[0][:3, :3].T + matrices[0][:3, 3]
    centre = matrices[0][:3, 3]
    reach = float(np.linalg.norm(placed - centre, axis=2).max()) + REACH_M
    surfaces = [surface_of(led["frames"][start:start + count].astype(np.float64), led["faces"], SKIN_CLEAR_M, centre,
                           reach)]
    for item in given.garments:
        name, clear = item.split("=")
        surfaces.append(surface_of(run[name].astype(np.float64), run[f"{name}/faces"], float(clear), centre, reach))
    offsets, measures = walked(guides, matrices, FPS, surfaces)
    out = pathlib.Path(given.out)
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "swing.npz", offsets=offsets.astype(np.float32), guides=guides.astype(np.float32),
                        lengths=lengths.astype(np.float32))
    measures.update(guides_all=int(len(guides)), frames=int(count), surfaces=[int(len(each[0][0])) for each in surfaces])
    (out / "swing.json").write_text(json.dumps(measures, indent=1))
    print(f"swing: {json.dumps(measures)}", flush=True)
    print("HAIR SWING DONE", flush=True)


if __name__ == "__main__":
    main()
