"""On a cluster pod (the newton-mj4 image): the hair's guide strands swung through a walk on Newton (#223 hairswing;
swing.py has the model and its sources).

    python hair_swing.py <export.npz> <out folder>

<export.npz> (`blender_swing.py export`): `guides` (G x K x 3, the guide chains in the head's own frame, even in
arc), `matrices` (F x 4 x 4, the head's frame in the scene at each drawn frame), `times` (F, s), the skin near the
head (`skin_points` F x S x 3, `skin_triangles`) and the worn garments near it (`cloth_points`, `cloth_triangles`).

Newton's XPBD holds the links stretch-stiff (springs at STRETCH_KE) and integrates the chains under gravity; each
substep first keeps every free point CLEAR_M off the skin and the garments on the side it was on (a garment's faces
wound one way first, `swing.oriented`; across a rim the side may change, through a face never; a point farther past
than PASSED_M is left), then lays the forces swing.py derives (the style's hold toward the groom carried by the head,
the lock's bending toward its sag-free rest carried by the head's turn, its damping and the air's drag) and steps, so
the links' projection has the last word. stretch_most is each link against its own rest length (against the guide's
mean link, a kinked guide's short links read as 300% stretched). The run holds the first frame SETTLE_S, then plays
the frames.

Writes <out>/swing.npz (`offsets`: F x G x K x 3, each guide point's move off the head-carried rest in the head's own
frame; `guides`, `lengths` in that frame) and <out>/swing.json (the measures). Last line "HAIR SWING DONE".
"""
import json
import pathlib
import sys
import time

import numpy as np
import warp as wp

import newton
import swing

SETTLE_S = 1.0  # the first frame held this long before the walk plays
STRETCH_KE = 1.0e6  # the links' spring stiffness (N/m): stiff against a lock's weight of millinewtons
ITERATIONS = swing.PASSES  # XPBD's passes a substep
CLEAR_M = 0.003  # a guide point stays this far off the skin and the garments (a lock is a millimetre thick)
REACH_M = 0.05  # how far a point looks for the skin or a garment
FRICTION = 0.3  # the share of a touching point's speed along the surface it loses each substep
PASSED_M = 0.005  # a point past a surface by more than this was never pushed through it in one substep (#223
# hairswing: kept off by the far wall's normal, points leapt up to REACH_M through ears and folds, links to 2.6 times)
RIM_EPS = 1e-4  # a closest place within this (barycentric) of a rim edge is on the rim
SHORT_M = 0.06  # a guide shorter than this rides the head whole (short hair barely swings, and its fine links would
# need a hundred times the substeps)


@wp.kernel
def carried(rest: wp.array2d[wp.vec3], before: wp.mat44, after: wp.mat44, share: float, ahead: float, dt: float,
            count: int, clamped: wp.array[int], q: wp.array[wp.vec3], qd: wp.array[wp.vec3]):
    """The clamped points of each chain set where the head carries them now and moving to where it carries them a
    substep on (`ahead` the share then)."""
    guide, point = wp.tid()
    if point >= clamped[guide]:
        return
    local = rest[guide, point]
    now = wp.transform_point(before * (1.0 - share) + after * share, local)
    then = wp.transform_point(before * (1.0 - ahead) + after * ahead, local)
    index = guide * count + point
    q[index] = now
    qd[index] = (then - now) / dt


@wp.kernel
def forces(q: wp.array[wp.vec3], qd: wp.array[wp.vec3], rest: wp.array2d[wp.vec3], turn: wp.mat33,
           coefficient: wp.array[float], damping: wp.array[float], drag: wp.array[float], count: int,
           along: float, groom: wp.array2d[wp.vec3], before: wp.mat44, after: wp.mat44, share: float, ahead: float,
           dt: float, mass: wp.array[float], hold_rate: float, hold_damping: float, f: wp.array[wp.vec3]):
    """Each chain's style hold (toward its groom carried by the head between `before` and `after`), its bending
    (toward its rest second differences turned by the head, `turn`), its damping and the air's drag, laid on its points
    (swing.hold_forces, swing.bending_forces, swing.drag_forces)."""
    guide = wp.tid()
    first = guide * count
    now = before * (1.0 - share) + after * share
    then = before * (1.0 - ahead) + after * ahead
    for point in range(count):
        target = wp.transform_point(now, groom[guide, point])
        moving = (wp.transform_point(then, groom[guide, point]) - target) / dt
        f[first + point] = mass[guide] * (hold_rate * hold_rate * (target - q[first + point])
                                          + 2.0 * hold_damping * hold_rate * (moving - qd[first + point]))
    scale = 2.0 * coefficient[guide]
    slow = 2.0 * coefficient[guide] * damping[guide]
    for inner in range(count - 2):
        low = first + inner
        off = q[low + 2] - 2.0 * q[low + 1] + q[low] - turn * rest[guide, inner]
        rate = qd[low + 2] - 2.0 * qd[low + 1] + qd[low]
        push = scale * off + slow * rate
        f[low] = f[low] - push
        f[low + 1] = f[low + 1] + 2.0 * push
        f[low + 2] = f[low + 2] - push
    for point in range(count):
        low = wp.max(point - 1, 0)
        high = wp.min(point + 1, count - 1)
        way = wp.normalize(q[first + high] - q[first + low])
        speed = qd[first + point]
        tangent = wp.dot(speed, way) * way
        across = speed - tangent
        f[first + point] = f[first + point] - drag[guide] * (wp.length(across) * across
                                                             + along * wp.length(tangent) * tangent)


@wp.kernel
def lerped(before: wp.array[wp.vec3], after: wp.array[wp.vec3], share: float, rate: float,
           points: wp.array[wp.vec3], speeds: wp.array[wp.vec3]):
    """A surface's points between two drawn frames, and their speed."""
    index = wp.tid()
    points[index] = before[index] * (1.0 - share) + after[index] * share
    speeds[index] = (after[index] - before[index]) * rate


@wp.func
def face_normal(points: wp.array[wp.vec3], triangles: wp.array[wp.int32], face: int):
    first = points[triangles[face * 3]]
    return wp.normalize(wp.cross(points[triangles[face * 3 + 1]] - first, points[triangles[face * 3 + 2]] - first))


@wp.kernel
def kept_off(mesh: wp.uint64, points: wp.array[wp.vec3], speeds: wp.array[wp.vec3], triangles: wp.array[wp.int32],
             rims: wp.array[wp.int32], count: int, clamped: wp.array[int], clear: float, reach: float, friction: float,
             eps: float, passed: float, side: wp.array[float], q: wp.array[wp.vec3], qd: wp.array[wp.vec3],
             touched: wp.array[int]):
    """Each free point kept `clear` off the surface on its `side` (+1 or -1 of its closest face's normal; 0 not yet
    read): a point past a face by less than `passed` is put back on its side, one at a rim only kept off the rim, its
    side read again. A point farther past is left: across a thin part (an ear, a fold) its closest face turns to the
    far wall, whose normal reads the point's own side as the other, and put back there it leapt through the part."""
    index = wp.tid()
    if index % count < clamped[index // count]:
        return
    x = q[index]
    found = wp.mesh_query_point_no_sign(mesh, x, reach)
    if not found.result:
        return
    face = found.face
    at = wp.mesh_eval_position(mesh, face, found.u, found.v)
    w = 1.0 - found.u - found.v
    rim = rims[face]
    on_rim = ((rim & 1) != 0 and w < eps) or ((rim & 2) != 0 and found.u < eps) or ((rim & 4) != 0 and found.v < eps)
    normal = face_normal(points, triangles, face)
    away = x - at
    push = wp.vec3(0.0)
    signed = wp.dot(away, normal)
    if on_rim:
        gap = wp.length(away)
        if gap >= clear:
            side[index] = wp.sign(signed)
            return
        way = normal * side[index]
        if gap > 1e-9:
            way = away / gap
        q[index] = at + way * clear
        push = way
    else:
        if side[index] == 0.0:
            side[index] = wp.sign(signed)
        depth = signed * side[index]
        if depth >= clear or depth < -passed:  # deeper than a substep's pass: the closest face's side misread
            return
        push = normal * side[index]
        q[index] = x + push * (clear - depth)
    surface = speeds[triangles[face * 3]] * found.u + speeds[triangles[face * 3 + 1]] * found.v \
        + speeds[triangles[face * 3 + 2]] * w
    relative = qd[index] - surface
    into = wp.dot(relative, push)
    if into < 0.0:
        relative = relative - into * push
    normal_part = wp.dot(relative, push) * push
    qd[index] = surface + normal_part + (relative - normal_part) * (1.0 - friction)
    wp.atomic_add(touched, 0, 1)


class Surface:
    """A moving surface the hair is kept off: its points at every drawn frame, as a Warp mesh refitted each substep."""

    def __init__(self, frames, triangles, wind):
        self.frames = [wp.array(frame.astype(np.float32), dtype=wp.vec3) for frame in frames]
        triangles = swing.oriented(triangles) if wind else np.asarray(triangles, np.int64)
        self.flat = wp.array(triangles.astype(np.int32).ravel(), dtype=wp.int32)
        self.rims = wp.array(swing.rim_edges(triangles), dtype=wp.int32)
        self.speeds = wp.zeros(len(frames[0]), dtype=wp.vec3)
        self.mesh = wp.Mesh(points=wp.array(frames[0].astype(np.float32), dtype=wp.vec3), indices=self.flat,
                            velocities=self.speeds)

    def at(self, frame, share, rate):
        after = min(frame + 1, len(self.frames) - 1)
        wp.launch(lerped, dim=len(self.speeds), inputs=[self.frames[frame], self.frames[after], share, rate,
                                                         self.mesh.points, self.speeds])
        self.mesh.refit()


def world_of(matrix, local):
    return local @ matrix[:3, :3].T + matrix[:3, 3]


def setup(export):
    """The chains in the scene at the first frame and the lock's numbers per guide."""
    guides, matrices = export["guides"].astype(np.float64), export["matrices"].astype(np.float64)
    first = world_of(matrices[0], guides.reshape(-1, 3)).reshape(guides.shape)
    links = np.linalg.norm(np.diff(first, axis=1), axis=2).mean(axis=1)
    short = links * (first.shape[1] - 1) < SHORT_M
    clamped = np.where(short, first.shape[1], swing.CLAMPED).astype(np.int32)
    fibres, stiffness, per_metre, diameter = swing.lock_of(len(guides))
    mass = per_metre * links
    coefficient = swing.bending_coefficient(stiffness, links)
    frequency = swing.top_frequency(coefficient, mass)
    frequency[short] = 0.0  # carried whole: never integrated
    gravity = np.array([0.0, 0.0, -swing.GRAVITY])
    rest_world = swing.sag_free_rest(first, coefficient, mass, gravity)
    turn = matrices[0][:3, :3]
    rest_local = rest_world @ np.linalg.inv(turn).T
    drag = 0.5 * swing.AIR_DENSITY * swing.DRAG_COEFFICIENT * diameter * links
    return {"first": first, "links": links, "clamped": clamped, "mass": mass, "coefficient": coefficient, "frequency": frequency,
            "rest_local": rest_local, "drag": drag,
            "damping": np.divide(1.0, frequency, out=np.zeros_like(frequency), where=frequency > 0), "gravity": gravity,
            "lock": {"fibres": float(fibres), "bending_N_m2": float(stiffness), "kg_per_m": float(per_metre),
                     "diameter_m": float(diameter)}}


def built(numbers, device):
    """The chains as Newton particles and stretch springs (the first CLAMPED of each massless: the head moves them)."""
    first = numbers["first"]
    count = first.shape[1]
    builder = newton.ModelBuilder(up_axis=newton.Axis.Z, gravity=(0.0, 0.0, -swing.GRAVITY))
    masses = np.repeat(numbers["mass"][:, None], count, axis=1)
    masses[np.arange(count)[None, :] < numbers["clamped"][:, None]] = 0.0
    places = first.reshape(-1, 3)
    builder.add_particles([tuple(float(value) for value in place) for place in places], [(0.0, 0.0, 0.0)] * len(places),
                          masses.ravel().tolist(), radius=[0.0] * len(places))  # radius 0: no hair-hair contact
    for guide in range(len(first)):
        for point in range(count - 1):
            builder.add_spring(guide * count + point, guide * count + point + 1, STRETCH_KE, 0.0, 0.0)
    return builder.finalize(device=device)


def bending_checked(numbers, guides, matrix, device):
    """The kernel's forces on the first frame's chains pushed off their groom (`guides` in the head's frame carried by
    `matrix`), still, against swing.py's own bending and hold (they must agree)."""
    first = numbers["first"]
    count = first.shape[1]
    pushed = first + np.random.default_rng(0).normal(0.0, 1e-3, first.shape)
    q = wp.array(pushed.reshape(-1, 3).astype(np.float32), dtype=wp.vec3, device=device)
    qd = wp.zeros(len(q), dtype=wp.vec3, device=device)
    f = wp.zeros(len(q), dtype=wp.vec3, device=device)
    rest = wp.array(numbers["rest_local"].astype(np.float32), dtype=wp.vec3, device=device)
    turn = wp.mat33(*np.eye(3).ravel())  # the rest as given: the check compares the kernel's arithmetic alone
    held = wp.mat44(*matrix.astype(np.float32).ravel())
    wp.launch(forces, dim=len(first), inputs=[q, qd, rest, turn, wp.array(numbers["coefficient"], dtype=float),
                                              wp.array(numbers["damping"], dtype=float),
                                              wp.array(numbers["drag"], dtype=float), count, swing.DRAG_ALONG,
                                              wp.array(guides.astype(np.float32), dtype=wp.vec3), held, held, 0.0,
                                              0.0, 1.0, wp.array(numbers["mass"], dtype=float),
                                              2.0 * np.pi * swing.HOLD_HZ, swing.HOLD_DAMPING, f],
              device=device)
    still = np.zeros_like(first)
    wanted = (swing.bending_forces(pushed, numbers["rest_local"], numbers["coefficient"])
              + swing.hold_forces(pushed, still, first, still, numbers["mass"]))
    got = f.numpy().reshape(first.shape)[numbers["frequency"] > 0]  # a guide carried whole feels no force
    wanted = wanted[numbers["frequency"] > 0]
    scale = np.abs(wanted).max()
    return float(np.abs(got - wanted).max() / max(scale, 1e-30))


def run(export, out):
    device = wp.get_device()
    numbers = setup(export)
    matrices, times = export["matrices"].astype(np.float64), export["times"].astype(np.float64)
    fps = 1.0 / float(np.median(np.diff(times)))
    substeps = swing.substeps_for(1.0 / fps, numbers["frequency"])
    dt = 1.0 / fps / substeps
    agree = bending_checked(numbers, export["guides"].astype(np.float64), matrices[0], device)
    print(f"guides {numbers['first'].shape}, lock {numbers['lock']}, top frequency "
          f"{numbers['frequency'].max():.0f} rad/s, {substeps} substeps a frame at {fps:.1f} fps, "
          f"kernel against swing.py {agree:.2e}", flush=True)
    if not agree <= 1e-3:  # a NaN disagrees too
        raise SystemExit(f"the bending kernel disagrees with swing.bending_forces ({agree:.2e})")
    model = built(numbers, device)
    solver = newton.solvers.SolverXPBD(model, iterations=ITERATIONS)
    now, after = model.state(), model.state()
    count = numbers["first"].shape[1]
    guides = len(numbers["first"])
    rest_points = wp.array(export["guides"].astype(np.float32), dtype=wp.vec3)
    rest_bend = wp.array(numbers["rest_local"].astype(np.float32), dtype=wp.vec3)
    coefficient = wp.array(numbers["coefficient"].astype(np.float32), dtype=float)
    damping = wp.array(numbers["damping"].astype(np.float32), dtype=float)
    drag = wp.array(numbers["drag"].astype(np.float32), dtype=float)
    clamped = wp.array(numbers["clamped"], dtype=int)
    masses = wp.array(numbers["mass"].astype(np.float32), dtype=float)
    surfaces = [Surface(export["skin_points"], export["skin_triangles"], False)]
    if len(export["cloth_triangles"]):
        surfaces.append(Surface(export["cloth_points"], export["cloth_triangles"], True))
    sides = [wp.zeros(model.particle_count, dtype=float) for _ in surfaces]
    touched = wp.zeros(1, dtype=int)
    mats = [wp.mat44(*matrix.astype(np.float32).ravel()) for matrix in matrices]
    settle = int(round(SETTLE_S * fps))
    plan = [0] * settle + list(range(len(times) - 1))  # held, then each frame to the next
    record = []
    stretch = 0.0
    rest_lengths = np.maximum(np.linalg.norm(np.diff(numbers["first"], axis=1), axis=2), 1e-9)
    started = time.time()
    for step, frame in enumerate(plan):
        moving = step >= settle
        after_frame = min(frame + 1, len(times) - 1) if moving else frame
        for number in range(substeps):
            share, ahead = number / substeps, (number + 1) / substeps
            turn_matrix = matrices[frame] * (1.0 - share) + matrices[after_frame] * share
            wp.launch(carried, dim=(guides, count), inputs=[rest_points, mats[frame], mats[after_frame], share,
                                                            ahead, dt, count, clamped, now.particle_q,
                                                            now.particle_qd])
            for surface, side in zip(surfaces, sides):  # before the step: its link projection has the last word
                surface.at(frame, share if moving else 0.0, fps if moving else 0.0)
                wp.launch(kept_off, dim=model.particle_count,
                          inputs=[surface.mesh.id, surface.mesh.points, surface.speeds, surface.flat, surface.rims,
                                  count, clamped, CLEAR_M, REACH_M, FRICTION, RIM_EPS, PASSED_M, side, now.particle_q,
                                  now.particle_qd, touched])
            wp.launch(forces, dim=guides, inputs=[now.particle_q, now.particle_qd, rest_bend,
                                                  wp.mat33(*turn_matrix[:3, :3].astype(np.float32).ravel()),
                                                  coefficient, damping, drag, count, swing.DRAG_ALONG,
                                                  rest_points, mats[frame], mats[after_frame], share, ahead, dt,
                                                  masses, 2.0 * np.pi * swing.HOLD_HZ, swing.HOLD_DAMPING,
                                                  now.particle_f])
            solver.step(now, after, None, None, dt)
            now, after = after, now
        wp.launch(carried, dim=(guides, count), inputs=[rest_points, mats[after_frame], mats[after_frame], 0.0, 0.0,
                                                        dt, count, clamped, now.particle_q, now.particle_qd])
        if not moving and step != settle - 1:
            continue
        placed = now.particle_q.numpy().astype(np.float64).reshape(guides, count, 3)
        if not np.isfinite(placed).all():
            raise SystemExit(f"the hair blew up at frame {frame}")
        held = matrices[after_frame]
        local = (placed - held[:3, 3]) @ np.linalg.inv(held[:3, :3]).T
        record.append(local - export["guides"])
        lengths = np.linalg.norm(np.diff(placed, axis=1), axis=2)
        stretch = max(stretch, float(np.abs(lengths / rest_lengths - 1.0).max()))  # each link against its own
    offsets = np.array(record, np.float32)
    scale = float(np.linalg.norm(matrices[0][:3, 0]))  # the head frame's unit in metres
    local_lengths = np.linalg.norm(np.diff(export["guides"], axis=1), axis=2).sum(axis=1)
    measures = swing.swing_measures(offsets * scale, local_lengths * scale, fps, 0)
    measures.update({"guides": guides, "points": count, "substeps": substeps, "fps": fps, "settle_s": SETTLE_S,
                     "stretch_most": stretch, "touches": int(touched.numpy()[0]),
                     "carried_whole": int((numbers["clamped"] == count).sum()), "lock": numbers["lock"],
                     "kernel_agrees": agree, "seconds": time.time() - started,
                     "engine": f"newton {newton.__version__} SolverXPBD on warp {wp.__version__}"})
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "swing.npz", offsets=offsets, guides=export["guides"].astype(np.float32),
                        lengths=local_lengths.astype(np.float32))
    (out / "swing.json").write_text(json.dumps(measures, indent=1))
    print(json.dumps(measures), flush=True)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    export = dict(np.load(sys.argv[1]))
    run(export, pathlib.Path(sys.argv[2]))
    print("HAIR SWING DONE", flush=True)


if __name__ == "__main__":
    main()
