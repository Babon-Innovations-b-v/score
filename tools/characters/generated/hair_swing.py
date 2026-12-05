"""On a card (the newton-mj4 image, or Newton's wheel in a `uv run` on this PC): the hair's guides simulated through the
walk as Newton rods (#223 hair10, 2026-12-04; owner on a's film: the hair "feels a bit like a wig", "the hair is just
not hairing"). swing.py has the lock's numbers and the render strands' following.

    python hair_swing.py <body folder> <groom folder> <led_in.npz> <run.npz> <out folder> [<garment>=<clear m> ...]
        [--every N] [--frames N]

The inputs are swing.main's: the guides (`swing.guides_of`, `swing.arc_resampled`) carried by the run's Head
(`swing.groom_frames`), the body's skin and the named garments' sheets near the head. `--every` keeps every N-th guide
and `--frames` the first N frames (a short local look; the film's run takes them all).

Each guide is a Newton rod (`newton.Rod`, `ModelBuilder.add_rod`: one capsule body a segment joined by rod joints
that resist stretch, shear, bend and twist) on SolverVBD. Its first segment is kinematic and rides the head (the
follicle holds the strand's way out of the scalp); the others are free under gravity. A joint's bending is the lock's
own (`swing.lock_of`'s EI over the segment's length) or, nearer the root where the weight past it would bend it more,
held to `swing.HELD_RAD` (`swing.held_bending`): the root holds the groom, the tip swings free. Twist is EI over
(1 + Poisson's ratio) (HAIR_POISSON). The rest shape is sag-free, found by Newton itself (`sag_freed`: the head held
at the walk's first frame, each joint's rest turned by what the settled lock lacks of the groom, SAG_ROUNDS times;
Twigg and Kacic-Alesic, Optimization for Sag-Free Simulations, SCA 2011), so the groom stands still where it was made
and moves off it only as the head moves. The guides' capsules touch the skin and the garments (the body's skin and
each garment's sheet a Newton mesh at every substep, its clearance its shape's margin; a capsule is the lock's own
thickness; a lock the groom laid through a garment meets the skin alone) and the locks of one kind each other. The
groom is first laid on the skin and the garments (`swing.laid_on`, `laid_sheets`): a lock groomed into a surface's
clearance or through it starts lying on it, so the settle never pushes it out and turns it whole. A short guide rides
the head whole (`swing.head_carried`). The air
drags each segment as a cylinder across its flow (`dragged`, swing.py's drag on the lock's diameter).

Writes <out>/swing.npz as swing.py's (`offsets` F x G x K x 3 off the head-carried groom in the groom's space,
`guides`, `lengths`) and <out>/swing.json (the measures: swing.swing_measures, the links' stretch, the free tips' lag
behind the head, the guides' share moved as one with the head). Last line "HAIR SWING DONE".
"""
import argparse
import json
import pathlib
import sys
import time

import numpy as np
import warp as wp

import newton

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import swing  # noqa: E402

SUBSTEPS = 80  # VBD substeps a frame: its block descent reaches a 15-segment lock's balance only in small steps (an
# 8-segment chain sagged 36 times its stiffness's allowance at 1/240 s with 16 passes, 1.5 times at 1/2400 s with 4)
ITERATIONS = 4  # VBD's passes a substep
SETTLE_S = 2.0  # the walk's first frame held this long before it plays (at 0.5 s the long tips still settled
# until about the walk's frame 30, a second in: the hold is 1.5 s of settling with room to spare)
SAG_SHARES = (0.25, 0.5, 0.75, 1.0, 1.0, 1.0)  # gravity's share in each round the rest is turned toward the groom
SAG_STEPS = 1200  # substeps each round settles with the head held
SAG_DAMPING_S = 0.3  # each joint's bending damped as its stiffness times this (s) while it settles
STRETCH_KE = 50.0  # N/m: a 2 cm segment of a 3 mg lock stretches some 0.1% under the lock's weight
HAIR_POISSON = 0.35  # a hair fibre's Poisson's ratio (keratin; the twist's G = E / (2 (1 + nu)), J = 2 I)
BEND_DAMPING_S = 0.02  # each joint's bending damped as its stiffness times this (s): a lock's inner friction
HAIR_FRICTION = 0.3  # hair on hair and on cloth (Robbins: 0.2 to 0.4 dry)
WORN_GROUP = 2  # the locks that meet the garments, and the garments (Newton: a positive group meets itself and -1)
THROUGH_GROUP = 3  # the locks the groom laid through a garment: they meet the skin (-1) alone
SKIN_CLEAR_M = swing.SKIN_CLEAR_M
CONTACT_KE = 50.0  # N/m: the contacts' stiffness (a lock of a few mg settles some 0.1 mm into what it rests on)
SCALED = 1000.0  # every mass, stiffness, damping and drag is this many times the lock's: the motion is the same, and
# Newton's solver keeps absolute floors a milligram lock falls under (a 5-segment chain at a lock's numbers sagged 33
# times what its stiffness allows; at a thousand times both, as it allows)
INERTIA_FLOOR = 1e-20  # kg m2: a 2 cm segment of a lock turns about its axis with some 1e-13 (Newton's default floor,
# 1e-10 plus a 1e-6 shift, gave each segment a thousand times its own and the locks turned as if in syrup)
CELL_M = 0.006  # the skin's collision mesh is no finer than this (`clustered`)
TRIANGLE_PAIRS = 1 << 22  # the mid phase's room for capsule and triangle pairs (its default overflowed on the skin)
GAP_M = 0.004  # how far past touching a contact is looked for: a substep moves a lock under 2 mm (Newton's 0.1 m
# default put every triangle within 10 cm of a capsule in the mid phase: 29.6M pairs, contacts dropped)
PROBE_PAIRS = 1 << 24  # the first measuring collision's room for pairs (`measured_room`; raised to what it counts)
PROBE_CONTACTS = 1 << 23  # and for contacts
LAID_SLACK_M = 0.001  # a lock groomed into a garment is laid this far past where the contact starts (its clearance and
# the capsule's radius), so the settle starts with no push (`swing.laid_on`)
REACH_M = 0.08  # the skin and garments kept reach this far past the farthest guide point from the head


@wp.kernel
def carried(local: wp.array[wp.transform], before: wp.mat44, after: wp.mat44, share: float, ahead: float,
            dt: float, scale: float, bodies: wp.array[int], body_q: wp.array[wp.transform],
            body_qd: wp.array[wp.spatial_vector]):
    """Each guide's first segment set where the head carries it now, moving to where it carries it a substep on."""
    guide = wp.tid()
    now = before * (1.0 - share) + after * share
    then = before * (1.0 - ahead) + after * ahead
    held = local[guide]
    here = wp.transform_point(now, wp.transform_get_translation(held))
    there = wp.transform_point(then, wp.transform_get_translation(held))
    turn = wp.quat_from_matrix(wp.mat33(now[0, 0], now[0, 1], now[0, 2], now[1, 0], now[1, 1], now[1, 2],
                                        now[2, 0], now[2, 1], now[2, 2]) / scale)
    turned = wp.quat_from_matrix(wp.mat33(then[0, 0], then[0, 1], then[0, 2], then[1, 0], then[1, 1], then[1, 2],
                                          then[2, 0], then[2, 1], then[2, 2]) / scale)
    spin = turned * wp.quat_inverse(turn)
    axis = wp.vec3(0.0)
    angle = float(0.0)
    wp.quat_to_axis_angle(spin, axis, angle)
    body = bodies[guide]
    body_q[body] = wp.transform(here, turn * wp.transform_get_rotation(held))
    body_qd[body] = wp.spatial_vector((there - here) / dt, axis * angle / dt)


@wp.kernel
def peaked(pairs: wp.array[wp.int32], contacts: wp.array[wp.int32], held: wp.array[wp.int32],
           peaks: wp.array[wp.int32]):
    """The most candidate pairs, contacts and contacts on one body (`held`, a body each thread) a substep has had."""
    body = wp.tid()
    if body == 0:
        wp.atomic_max(peaks, 0, pairs[0])
        wp.atomic_max(peaks, 1, contacts[0])
    wp.atomic_max(peaks, 2, held[body])


@wp.kernel
def lerped(before: wp.array[wp.vec3], after: wp.array[wp.vec3], share: float, points: wp.array[wp.vec3]):
    """A surface's points between two drawn frames."""
    index = wp.tid()
    points[index] = before[index] * (1.0 - share) + after[index] * share


@wp.kernel
def dragged(body_q: wp.array[wp.transform], body_qd: wp.array[wp.spatial_vector], across: wp.array[float],
            along: float, body_f: wp.array[wp.spatial_vector]):
    """The air's drag on each free segment moving through still air: quadratic, `across` (1/2 rho Cd D l) across its
    axis and `along` of that along it (swing.drag_forces)."""
    body = wp.tid()
    if across[body] == 0.0:
        return
    way = wp.quat_rotate(wp.transform_get_rotation(body_q[body]), wp.vec3(0.0, 0.0, 1.0))
    speed = wp.spatial_top(body_qd[body])
    tangent = wp.dot(speed, way) * way
    side = speed - tangent
    force = -across[body] * (wp.length(side) * side + along * wp.length(tangent) * tangent)
    body_f[body] = wp.spatial_vector(force, wp.vec3(0.0))


class Surface:
    """The skin or a garment near the head as a Newton mesh, its points laid at each substep from its drawn frames."""

    def __init__(self, frames, triangles, clear):
        self.frames = [wp.array(frame.astype(np.float32), dtype=wp.vec3) for frame in frames]
        self.mesh = newton.Mesh(frames[0].astype(np.float32), np.asarray(triangles, np.int32).ravel(),
                                compute_inertia=False)
        self.clear = clear
        self.lowest, self.highest = frames.min(axis=(0, 1)), frames.max(axis=(0, 1))

    def at(self, frame, share):
        after = min(frame + 1, len(self.frames) - 1)
        wp.launch(lerped, dim=len(self.frames[0]), inputs=[self.frames[frame], self.frames[after], share,
                                                            self.mesh.mesh.points])
        self.mesh.mesh.refit()


def near_part(places, triangles, centre, reach):
    """The faces of a surface (`places` F x V x 3) with every corner within `reach` of `centre` at the first frame,
    and their points: (places F x V' x 3, triangles reindexed)."""
    near = np.linalg.norm(places[0] - centre, axis=1) < reach
    kept = near[triangles].all(axis=1)
    used = np.unique(triangles[kept])
    index = np.full(len(places[0]), -1, np.int64)
    index[used] = np.arange(len(used))
    return places[:, used], index[triangles[kept]]


def clustered(places, triangles, cell=CELL_M):
    """A surface (`places` F x V x 3, `triangles`) made coarser by vertex clustering (Rossignac and Borrel, 1993): its
    points at the first frame binned in `cell` cubes, each bin one point at its members' mean in every frame, the
    triangles left with three bins. The body's refined neck and head (1 to 2 mm) put hundreds of triangles in each
    capsule's box and overran Newton's mid phase (an illegal memory access in its mesh triangle overlaps); a lock
    needs the skin no finer than its own thickness. (places F x B x 3, triangles)."""
    bins = np.floor(places[0] / cell).astype(np.int64)
    _, member = np.unique(bins, axis=0, return_inverse=True)
    member = member.ravel()
    count = member.max() + 1
    sums = np.zeros((len(places), count, 3))
    np.add.at(sums, (slice(None), member), places)
    means = sums / np.bincount(member, minlength=count)[None, :, None]
    faces = member[triangles]
    whole = (faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) & (faces[:, 0] != faces[:, 2])
    faces = np.unique(np.sort(faces[whole], axis=1), axis=0, return_index=True)[1]
    return means, member[triangles][whole][np.sort(faces)]


def inputs(given):
    """The guides (G x K x 3 in the groom's space), their lengths, the groom's space at each frame (F x 4 x 4) and the
    surfaces [(places F x V x 3 in the scene, triangles, clearance)], as swing.main reads them."""
    record = np.load(pathlib.Path(given.body) / "body.npz")
    groom = np.load(pathlib.Path(given.groom) / "groom.npz")
    led, run = np.load(given.led_in), np.load(given.run)
    start = int(led["clip_start"])
    count = min(len(run[item.split("=")[0]]) for item in given.garments) if given.garments \
        else len(led["frames"]) - start
    count = min(count, given.frames or count)
    names = [str(name) for name in led["names"]]
    matrices = swing.groom_frames(led["worlds"][start:start + count], led["joints"], names.index("Head"),
                                  record["head_to_rig"], float(record["hair_scale"]))
    strands = groom["points"].astype(np.float64).reshape(len(groom["counts"]), -1, 3) @ swing.TO_BLENDER[:3, :3].T
    picked = swing.guides_of(strands)[::given.every]
    guides, lengths = swing.unhooked(strands[picked], swing.GUIDE_POINTS)
    placed = guides @ matrices[0][:3, :3].T + matrices[0][:3, 3]
    centre = matrices[0][:3, 3]
    reach = float(np.linalg.norm(placed - centre, axis=2).max()) + REACH_M
    to_scene = swing.TO_BLENDER[:3, :3].T
    surfaces = [clustered(*near_part(led["frames"][start:start + count].astype(np.float64) @ to_scene, led["faces"],
                                     centre, reach)) + (SKIN_CLEAR_M,)]
    for item in given.garments:
        name, clear = item.split("=")
        surfaces.append(near_part(run[name][:count].astype(np.float64) @ to_scene, run[f"{name}/faces"], centre,
                                  reach) + (float(clear),))
    return guides, lengths, matrices, surfaces


def laid_sheets(surfaces, centre, radius):
    """The surfaces at the walk's first frame as `swing.laid_on` takes them: (places, outward normals, the clearance
    where a capsule of `radius` starts to touch plus LAID_SLACK_M). The skin's normals as it is wound (a closed body
    wound outward; `swing.oriented` on its clustered mesh, joined at single points, turned 4 in 10 of them inward), a
    garment's turned away from the head's `centre` (`swing.outward_normals`: a garment is wound either way)."""
    sheets = []
    for number, (places, triangles, clear) in enumerate(surfaces):
        normals = (swing.point_normals(places[:1], triangles)[0] if number == 0
                   else swing.outward_normals(places[0], triangles, centre))
        sheets.append((places[0], normals, clear + radius + LAID_SLACK_M))
    return sheets


def lock_numbers(first, count):
    """Per guide of the chains `first` (G x K x 3 in metres at the first frame), with `count` guides on the head:
    (segment lengths G x S, segment masses G x S, bending G x (S-1) N m/rad, twist G x (S-1), drag across G x S)."""
    links = np.linalg.norm(np.diff(first, axis=1), axis=2)
    _, stiffness, per_metre, diameter = swing.lock_of(count)
    masses = per_metre * links
    mean = links.mean(axis=1)
    bending = swing.held_bending(first, masses, stiffness / mean)
    twist = bending / (1.0 + HAIR_POISSON)  # a round fibre's G J = E I / (1 + nu), held as its bending is
    drag = 0.5 * swing.AIR_DENSITY * swing.DRAG_COEFFICIENT * diameter * links
    return links, masses, bending, twist, drag


def built(first, numbers, surfaces, radius, centre):
    """The model: a rod a guide (its first segment kinematic), the surfaces' meshes, the first the skin. Every lock
    meets the skin; a lock meets the garments unless the groom laid it through one (`swing.crossing`): those ride
    over them as the drawing lays them (`blender_body.hair_over`). Locks of one kind may touch each other. (model,
    the rods' bodies G x S, their joints G x (S-1), the surfaces)."""
    links, masses, bending, twist, _ = numbers
    builder = newton.ModelBuilder(up_axis=newton.Axis.Z, gravity=(0.0, 0.0, -swing.GRAVITY))
    builder.inertia_absolute_tolerance, builder.inertia_correction = INERTIA_FLOOR, 0.0
    builder.rigid_gap = GAP_M
    frames = swing.transported_frames(first)
    through = np.zeros(len(first), bool)
    for places, triangles, _ in surfaces[1:]:
        through |= swing.crossing(first, places[0], triangles, centre)
    rods, joints = [], []
    for guide in range(len(first)):
        cfg = builder.default_shape_cfg.copy()
        cfg.collision_group = THROUGH_GROUP if through[guide] else WORN_GROUP
        cfg.mu, cfg.ke, cfg.kd = HAIR_FRICTION, CONTACT_KE * SCALED, 0.0
        rod = newton.Rod(first[guide], quaternions=frames[guide], radius=radius)
        bodies, linked = builder.add_rod(rod=rod, cfg=cfg, total_mass=float(masses[guide].sum() * SCALED),
                                         stretch_stiffness=STRETCH_KE * SCALED, bend_stiffness=1.0,
                                         twist_stiffness=1.0, label=f"guide{guide}")
        for number, joint in enumerate(linked):
            dof = builder.joint_qd_start[joint]
            for axis, value in ((3, bending[guide, number]), (4, bending[guide, number]), (5, twist[guide, number])):
                builder.joint_target_ke[dof + axis] = float(value * SCALED)
                builder.joint_target_kd[dof + axis] = float(value * SCALED * BEND_DAMPING_S)
        root = bodies[0]
        builder.body_flags[root] = int(newton.BodyFlags.KINEMATIC)
        builder.body_mass[root], builder.body_inv_mass[root] = 0.0, 0.0
        builder.body_inv_inertia[root] = wp.mat33(0.0)
        rods.append(bodies)
        joints.append(linked)
    meshes = []
    for number, (places, triangles, clear) in enumerate(surfaces):
        surface = Surface(places, triangles, clear)
        cfg = builder.default_shape_cfg.copy()
        cfg.collision_group = -1 if number == 0 else WORN_GROUP  # the skin meets every lock, a garment only its own
        cfg.mu, cfg.ke, cfg.kd, cfg.margin = HAIR_FRICTION, CONTACT_KE * SCALED, 0.0, clear
        cfg.has_particle_collision = False
        builder.add_shape_mesh(body=-1, mesh=surface.mesh, cfg=cfg)
        meshes.append(surface)
    builder.color()
    model = builder.finalize()
    lower, upper = model.shape_collision_aabb_lower.numpy(), model.shape_collision_aabb_upper.numpy()
    for number, surface in enumerate(meshes):  # a moving surface's room is everywhere its frames go
        shape = model.shape_count - len(meshes) + number
        lower[shape], upper[shape] = surface.lowest - REACH_M, surface.highest + REACH_M
    model.shape_collision_aabb_lower.assign(lower)
    model.shape_collision_aabb_upper.assign(upper)
    return model, np.array(rods), np.array(joints), meshes


def model_through(model, rods):
    """How many locks meet the skin alone (their shapes in THROUGH_GROUP)."""
    groups = model.shape_collision_group.numpy()
    bodies = model.shape_body.numpy()
    by_body = np.zeros(model.body_count, np.int64)
    by_body[bodies[bodies >= 0]] = groups[bodies >= 0]
    return (by_body[rods[:, 1]] == THROUGH_GROUP).sum()


def nodes_of(body_q, rods, links):
    """The chains' nodes (G x K x 3) from the rods' capsule poses (G x S bodies; a body's origin is its segment's
    middle, its +Z the segment's way): each inner node the mean of the two segment ends meeting there."""
    poses = body_q[rods]
    middles, quaternions = poses[..., :3].astype(np.float64), poses[..., 3:].astype(np.float64)
    from scipy.spatial.transform import Rotation
    ways = Rotation.from_quat(quaternions.reshape(-1, 4)).apply([0.0, 0.0, 1.0]).reshape(middles.shape)
    half = 0.5 * links[..., None] * ways
    starts, ends = middles - half, middles + half
    nodes = np.empty((len(rods), rods.shape[1] + 1, 3))
    nodes[:, 0], nodes[:, -1] = starts[:, 0], ends[:, -1]
    nodes[:, 1:-1] = 0.5 * (ends[:, :-1] + starts[:, 1:])
    return nodes


def relative_turns(body_q, rods):
    """Each joint's child segment turned in its parent's frame (scipy Rotations, G x (S-1) flat)."""
    from scipy.spatial.transform import Rotation
    quaternions = body_q[rods][..., 3:].astype(np.float64)
    parents = Rotation.from_quat(quaternions[:, :-1].reshape(-1, 4))
    children = Rotation.from_quat(quaternions[:, 1:].reshape(-1, 4))
    return parents.inv() * children


def collision_pipeline(model, room):
    """The contacts' pipeline: the kinematic roots never meet the skin they grow from (static against kinematic pairs
    left out), room for every triangle a lock's capsules may near (TRIANGLE_PAIRS), and the sweep-and-prune broad
    phase with room for `room`'s pairs and contacts (`swing.contact_room`): Newton's explicit list holds every two
    shapes that may ever meet, and its narrow phase a buffer of that length (a's 1.03e9 pairs, 8.2 GB each)."""
    return newton.CollisionPipeline(model, include_static_kinematic_pairs=False, max_triangle_pairs=TRIANGLE_PAIRS,
                                    broad_phase="sap", shape_pairs_max=room[0], rigid_contact_max=room[1])


def measured_room(model, meshes):
    """The room the contacts need (`swing.contact_room`) from one collision of the laid groom with every surface at
    the walk's first frame, its room raised until nothing it counts is past it."""
    for surface in meshes:
        surface.at(0, 0.0)
    room = (PROBE_PAIRS, PROBE_CONTACTS)
    while True:
        pipeline = collision_pipeline(model, room)
        contacts = pipeline.contacts()
        pipeline.collide(model.state(), contacts)
        counted = (int(pipeline.broad_phase_pair_count.numpy()[0]), int(contacts.rigid_contact_count.numpy()[0]))
        if counted[0] <= room[0] and counted[1] <= room[1]:
            break
        room = (max(room[0], counted[0]), max(room[1], counted[1]))
    return swing.contact_room(counted[0], contacts.rigid_contact_shape0.numpy()[:counted[1]],
                              contacts.rigid_contact_shape1.numpy()[:counted[1]], model.shape_body.numpy(),
                              model.body_inv_mass.numpy() > 0.0)


def room_kept(peaks, room, stage):
    """The most pairs, contacts and contacts on one body `stage` had (`peaks`); a stop naming them when one passed
    its room (a contact Newton had no room for was lost)."""
    most = [int(value) for value in peaks.numpy()]
    if any(value > limit for value, limit in zip(most, room)):
        raise SystemExit(f"{stage}: contacts past their room (pairs, contacts, on one body) {most} > {list(room)}")
    return most


def settled(model, meshes, steps, dt, room=None):
    """The model's bodies after `steps` substeps with every kinematic segment and surface held where it starts, and
    the most pairs, contacts and contacts on one body it had; the surfaces met only with a `room` (None: [])."""
    solver = newton.solvers.SolverVBD(model, iterations=ITERATIONS,
                                      rigid_body_contact_buffer_size=room[2] if room else 1)
    pipeline = collision_pipeline(model, room) if room else None
    contacts = pipeline.contacts() if room else None
    peaks = wp.zeros(3, dtype=wp.int32)
    now, after, control = model.state(), model.state(), model.control()
    for surface in meshes:
        surface.at(0, 0.0)
    for _ in range(steps):
        now.clear_forces()
        if room:
            pipeline.collide(now, contacts)
        solver.step(now, after, control, contacts, dt)
        if room:
            wp.launch(peaked, dim=model.body_count, inputs=[pipeline.broad_phase_pair_count,
                                                            contacts.rigid_contact_count,
                                                            solver.body_body_contact_counts, peaks])
        now, after = after, now
    return now.body_q.numpy(), room_kept(peaks, room, "the settle") if room else []


def sag_freed(model, meshes, rods, joints, dt, room):
    """The rods' rest turned until each lock, settled with the head held, stands in its groom: each round every
    joint's rest is turned by what its settled turn lacks of the groom's, under gravity raised to its whole over the
    rounds (SAG_SHARES: turned at once under the whole weight, the soft locks' fixed point ran away), each settle
    damped SAG_DAMPING_S (its equilibrium is the same, reached sooner) and meeting no surface (met, a lock the groom
    laid inside a garment's clearance had the push out turned into its rest, and fought it the whole walk: 3.8 cm
    drift, links stretched 10%); a lock settled to NaN keeps its rest that round (turned by NaN, its rest was lost
    for good: a 27 cm front lock folding back at its end walked 13 cm off its groom, #223 hair26). Each round's node
    drift off the groom (m, its 95th centile and most over the finite ones), the last settled touching the
    surfaces with `room`, and the most pairs, contacts and contacts on one body that last settle had."""
    from scipy.spatial.transform import Rotation
    groom = relative_turns(model.body_q.numpy(), rods)
    starts = np.array([[model.joint_q_start.numpy()[joint] for joint in row] for row in joints]).ravel()
    slots = starts[:, None] + np.arange(3, 7)
    rest = model.joint_rest_q.numpy()
    links = link_lengths(model, rods)
    first = nodes_of(model.body_q.numpy(), rods, links)
    walking_kd = model.joint_target_kd.numpy()
    angular = np.zeros(len(walking_kd), bool)
    for dof in model.joint_qd_start.numpy()[joints.ravel()]:
        angular[dof + 3:dof + 6] = True
    damped = walking_kd.copy()
    damped[angular] = model.joint_target_ke.numpy()[angular] * SAG_DAMPING_S
    model.joint_target_kd.assign(damped)
    drifts = []
    for share in SAG_SHARES:
        model.set_gravity((0.0, 0.0, -swing.GRAVITY * share))
        body_q, _ = settled(model, meshes, SAG_STEPS, dt)
        drift = np.linalg.norm(nodes_of(body_q, rods, links) - first, axis=2)
        drifts.append([float(np.nanpercentile(drift, 95)), float(np.nanmax(drift))])
        finite = np.isfinite(drift).all(axis=1)
        turned = slots.reshape(len(rods), -1, 4)[finite].reshape(-1, 4)
        lacking = groom[np.repeat(finite, joints.shape[1])] * relative_turns(body_q, rods[finite]).inv()
        rest[turned] = (lacking * Rotation.from_quat(rest[turned])).as_quat()
        model.joint_rest_q.assign(rest)
    model.set_gravity((0.0, 0.0, -swing.GRAVITY))
    model.joint_target_kd.assign(walking_kd)
    body_q, peaks = settled(model, meshes, SAG_STEPS, dt, room)
    drift = np.linalg.norm(nodes_of(body_q, rods, links) - first, axis=2)
    drifts.append([float(np.percentile(drift, 95)), float(drift.max())])
    return drifts, peaks


def link_lengths(model, rods):
    """Each rod segment's length (G x S): its capsule's full length, half heights read off the shapes."""
    heights = model.shape_scale.numpy()[:, 1]  # a capsule's (radius, half height, 0)
    bodies = model.shape_body.numpy()
    by_body = np.zeros(model.body_count)
    by_body[bodies[bodies >= 0]] = heights[bodies >= 0]
    return 2.0 * by_body[rods]


def walked(model, meshes, rods, numbers, matrices, fps, room):
    """The rods through the walk: the head's frame held SETTLE_S, then each frame's to the next in SUBSTEPS, the
    contacts given `room`. The chains' nodes at each walk frame (F x G x K x 3 in the scene), and the most pairs,
    contacts and contacts on one body the walk had."""
    links = link_lengths(model, rods)
    scale = float(np.linalg.norm(matrices[0][:3, 0]))
    roots = model.body_q.numpy()[rods[:, 0]].astype(np.float64)
    inverse = np.linalg.inv(matrices[0])
    turn = matrices[0][:3, :3] / scale
    from scipy.spatial.transform import Rotation
    local = np.concatenate([roots[:, :3] @ inverse[:3, :3].T + inverse[:3, 3],
                            (Rotation.from_matrix(turn).inv() * Rotation.from_quat(roots[:, 3:])).as_quat()], axis=1)
    local = wp.array(local.astype(np.float32), dtype=wp.transform)
    root_bodies = wp.array(rods[:, 0].astype(np.int32), dtype=int)
    across = np.zeros(model.body_count, np.float32)
    across[rods[:, 1:]] = numbers[4][:, 1:] * SCALED
    across = wp.array(across, dtype=float)
    solver = newton.solvers.SolverVBD(model, iterations=ITERATIONS, rigid_body_contact_buffer_size=room[2])
    pipeline = collision_pipeline(model, room)
    contacts = pipeline.contacts()
    peaks = wp.zeros(3, dtype=wp.int32)
    now, after, control = model.state(), model.state(), model.control()
    mats = [wp.mat44(*matrix.astype(np.float32).ravel()) for matrix in matrices]
    dt = 1.0 / fps / SUBSTEPS
    held = int(round(SETTLE_S * fps))
    plan = [0] * held + list(range(len(matrices) - 1))
    out = []
    for step, frame in enumerate(plan):
        moving = step >= held
        following = frame + 1 if moving else frame
        for number in range(SUBSTEPS):
            share, ahead = (number / SUBSTEPS, (number + 1) / SUBSTEPS) if moving else (0.0, 0.0)
            wp.launch(carried, dim=len(rods), inputs=[local, mats[frame], mats[following], share, ahead, dt, scale,
                                                      root_bodies, now.body_q, now.body_qd])
            for surface in meshes:
                surface.at(frame, share if moving else 0.0)
            now.clear_forces()
            wp.launch(dragged, dim=model.body_count, inputs=[now.body_q, now.body_qd, across, swing.DRAG_ALONG,
                                                             now.body_f])
            pipeline.collide(now, contacts)
            solver.step(now, after, control, contacts, dt)
            wp.launch(peaked, dim=model.body_count, inputs=[pipeline.broad_phase_pair_count,
                                                            contacts.rigid_contact_count,
                                                            solver.body_body_contact_counts, peaks])
            now, after = after, now
        wp.launch(carried, dim=len(rods), inputs=[local, mats[frame], mats[following], 1.0, 1.0, dt, scale,
                                                  root_bodies, now.body_q, now.body_qd])
        if step >= held - 1:  # the settled first frame, then each frame the walk reaches
            body_q = now.body_q.numpy()
            if not np.isfinite(body_q).all():
                raise SystemExit(f"the hair blew up at frame {frame}")
            out.append(nodes_of(body_q, rods, links))
    return np.array(out), room_kept(peaks, room, "the walk")


def measured(points, guides, matrices, lengths, rest_links, fps):
    """The offsets off the head-carried groom (F x G x K x 3 in the groom's space) and the run's measures."""
    inverse = np.linalg.inv(matrices[:, :3, :3])
    offsets = np.einsum("fij,fgkj->fgki", inverse, points - swing.head_carried(guides, matrices))
    scale = float(np.linalg.norm(matrices[0][:3, 0]))
    measures = swing.swing_measures(offsets * scale, lengths * scale, fps, 0)
    measures.update(zip(("stretch_p99", "stretch_most"), swing.stretch_of(points, rest_links)))
    measures["shell_share"] = shell_share(offsets, guides, lengths)
    return offsets, measures


def shell_share(offsets, guides, lengths):
    """The median share over frames of the long guides' tip moves (off the head-carried groom) that one affine map of
    their groom places explains: near 1, the hair moves as one shell; a real head of hair moves lock by lock."""
    long = lengths > 0.5 * lengths.max()
    places = np.c_[guides[long, -1], np.ones(long.sum())]
    shares = []
    for frame in offsets[:, long, -1]:
        fitted, *_ = np.linalg.lstsq(places, frame, rcond=None)
        left = frame - places @ fitted
        shares.append(1.0 - float((left ** 2).sum()) / max(float((frame ** 2).sum()), 1e-20))
    return float(np.median(shares[1:])) if len(shares) > 1 else 0.0


def main(argv=None):
    parser = argparse.ArgumentParser()
    for name in ("body", "groom", "led_in", "run", "out"):
        parser.add_argument(name)
    parser.add_argument("garments", nargs="*")
    parser.add_argument("--every", type=int, default=1)
    parser.add_argument("--frames", type=int, default=0)
    given = parser.parse_args(argv)
    started = time.time()
    guides, lengths, matrices, surfaces = inputs(given)
    first = guides @ matrices[0][:3, :3].T + matrices[0][:3, 3]
    scale = float(np.linalg.norm(matrices[0][:3, 0]))
    long = lengths * scale >= swing.SHORT_M
    count = int(len(guides) * given.every)  # the head's whole count: a lock is its share of the hair
    radius = 0.5 * swing.lock_of(count)[3]
    first[long], moved = swing.laid_on(first[long], laid_sheets(surfaces, matrices[0][:3, 3], radius))
    print(f"guides laid on the skin and garments: {int((moved.max(axis=1) > 1e-4).sum())}, their nodes moved p95 "
          f"{np.percentile(moved, 95):.4f} m, most {moved.max():.4f} m", flush=True)
    numbers = lock_numbers(first[long], count)
    model, rods, joints, meshes = built(first[long], numbers, surfaces, radius, matrices[0][:3, 3])
    print(f"locks laid through a garment (meeting the skin alone): {int(model_through(model, rods))}", flush=True)
    print(f"guides {int(long.sum())} rods of {rods.shape[1]} segments, {model.body_count} bodies, "
          f"{sum(len(surface.frames[0]) for surface in meshes)} surface points, {len(matrices)} frames", flush=True)
    room = measured_room(model, meshes)
    print(f"contact room (pairs, contacts, on one body): {list(room)}, {swing.CONTACT_ROOM} times the laid groom's",
          flush=True)
    drifts, settle_peaks = sag_freed(model, meshes, rods, joints, 1.0 / swing.FPS / SUBSTEPS, room)
    print(f"sag-free rounds' worst drift (m): {np.round(drifts, 4).tolist()}; the settle's most (pairs, contacts, on "
          f"one body): {settle_peaks}", flush=True)
    points = swing.head_carried(guides, matrices)  # a short guide rides the head whole (held at the first frame's
    # place, a's 81 short guides drifted up to 6.3 cm off her head as she walked and dragged the strands round them)
    points[:, long], walk_peaks = walked(model, meshes, rods, numbers, matrices, swing.FPS, room)
    rest_links = np.linalg.norm(np.diff(first, axis=1), axis=2)
    offsets, measures = measured(points, guides, matrices, lengths, rest_links, swing.FPS)
    measures.update(guides_all=int(len(guides)), swinging=int(long.sum()), frames=int(len(matrices)),
                    sag_drift_m=drifts, laid_guides=int((moved.max(axis=1) > 1e-4).sum()),
                    laid_p95_m=float(np.percentile(moved, 95)), laid_most_m=float(moved.max()),
                    contact_room=list(room), settle_peaks=settle_peaks, walk_peaks=walk_peaks,
                    seconds=time.time() - started,
                    engine=f"newton {newton.__version__} SolverVBD rods on warp {wp.__version__}")
    out = pathlib.Path(given.out)
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / "swing.npz", offsets=offsets.astype(np.float32), guides=guides.astype(np.float32),
                        lengths=lengths.astype(np.float32))
    (out / "swing.json").write_text(json.dumps(measures, indent=1))
    print(f"swing: {json.dumps(measures)}", flush=True)
    print("HAIR SWING DONE", flush=True)


if __name__ == "__main__":
    main()
