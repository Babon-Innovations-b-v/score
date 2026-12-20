"""Runs in Newton's own Python (as drape.py): ready-made garments (a generated person's TRELLIS.2 garment models, each
as its single-layer sim mesh, tools/characters/generated/worn.py) worn together over the body's run on Newton's
SolverVBD, against the body as one moving triangle mesh. Nothing is sewn or laid: each garment's triangles and hinges
rest at its worn shape as fitted (Newton reads a triangle's rest and a hinge's rest angle off its points as they are
added; rested at the model's cut before the fit's pushes, the settled cloth kept edges up to 9.5 times their rest and
blew up, 2026-11-30), so the cloth keeps its cut, and nothing is held: it hangs on the shoulders by contact and
friction.

    <env>/bin/python tools/characters/garments/inside/worn.py <job.json> <out.npz>

job.json: {"device", "rate" (frames a second), "substeps", "iterations", "gravity" (m/s2), "settle_seconds" (gravity
on, the body still at its bind, before it turns), "still_seconds" (standing at the clip's first frame before it
plays), "body": <npz as drape.py reads it: `bind`, `faces`, `frames`, `clip_start`>, "dry" (optional: build and step
this many frames on the still body only, each kept), "frames" (optional: the clip cut to so many frames), "garments": [{"name", "sim": <npz:
`points` (m, the worn shape on the bind: its rest), `faces`, optionally `made` (m, the rest its drawn model is bound
on, kept as `<name>/made`: generated/layered.py's `made_rest`), optionally `start` (m, where it begins, its rest
`points` the solver brings it to: `Worn.started`), and optionally `weights` (points x joints) and `tether` (m):
the hold, `Tether` (and `sinks`, points x joints: a yoke's sinking weights, generated/layered.py's `yoke_sinks`; `drop`, m: how far each held point may stand under its skinned place, `held_drop`), `thickness` (m, how far its drawn model stands out over it, `Layer`), and `standoff` (m, the
room each point's cloth takes off the cloth beside it: the fabric's thickness, a puffer's loft, a hood's lying-out depth;
given, it sets every `Layer` room and `thickness` is not read)>, "material": {"density" kg/m2, "mu", "lambda" N/m, "bending" N,
"radius" m, "bending_damping" (optional, N m s, Newton's edge_kd; default 0), "stretch_damping" (optional, Newton's tri_kd;
default 0)}}], innermost first,
"contact": {"mu" (cloth on cloth), "skin_mu" (optional, cloth on skin: `laying.skin_shape_mu`), "ke", "kd", "margin" (m)}, "self": {"margin", "gap" (m), "on"
(optional, default true)}, "layer_gap" (optional, m, the room each garment keeps off the one under it, `Layer`; a job
without it has no projection, its sheets made apart and kept so by self contact, generated/layered.py), "layers" (optional, "every": each
garment kept under every one worn over it, not only the next),
"layer_reach" (optional, m, how far through it a point is put back; LAYER_REACH_M), "sleeves_kept" (optional: each
sleeved garment's sleeves kept `layer_gap` off its own trunk and the trunk off them, `Layer.apart`), "floor" (optional,
m: the ground plane's height, `laying.floor_of` by default), "solver" (optional: further SolverVBD settings as
given, such as newton-mj4's soft_contact_damping_bidirectional and enable_fast_math; none on the newton image's 1.7),
"slid_m" and "part_share" (optional: each garment over the innermost stops the run, `slid`, when its top part (that
share of its rest points, highest) has sunk more than "slid_m" under where it stood settled, less the skin's own sink
under it, read after standing and every SLID_EVERY clip frames; generated/layered.py's job gives its TOP_DROP_M and
PART_SHARE)}. The body npz may carry the drawn shoes
(`laying.shoes_joined`): each collides as its outward hull, a shape of its own beside the skin
(`laying.collision_shapes`), so every collider is closed.

The cloth rests on a ground plane (the body's contact settings) at the floor the body stands on, so a hem has
something to break on (none, a hem laid low hung through where the floor is drawn). Garments are kept in their order
by `Layer` (each substep, the outer one's points kept `layer_gap` out from the inner
one's surface, a hood lying out over the outer one kept out from its drawn model: its surface and its `thickness`); VBD's self contact is off unless the job's
`self.on` says (it threw the jacket's own layers apart and him out of it, 2026-11-30), and when on, the pairs already
crossing as laid are left out of it (`laying.crossing_filters`: self contact holds a crossed pair crossed); a pair
near at rest keeps its contact (`laying.self_contact`). A point is kept off its neighbours' triangles too (`laying.self_contact`). The body's mesh points and
velocities are set each substep where the skin is at the substep's end, so the cloth meets it with its own speed. Still air
drags every cloth triangle each substep along its normal (`aired`, AIR_DRAG): VBD reads no triangle drag of its own.

out.npz: per garment `<name>` clip frames x points x 3 (m, each clip frame's end, the first the standing rest),
`<name>/rest` (the worn shape), `<name>/made` (the sim's `made`, when it has one), `<name>/settled` (after settling), `<name>/turn` (the turn's frames, one in ten, at
the body frames `turn_frames`; a run read before 2026-12-15 has neither), `<name>/faces`, `inside/<name>` clip frames x points
(each point's signed distance to the body, m, negative inside), `seconds/clip`, `engine`, `floor` (m), `blown_at` (-1, or the
body frame where the cloth went non-finite, stretched or slid: then each garment's frames are the turn's, one in ten, when it
blew up in the turn, else the clip's up to it), `blown_stage` (empty, or where it blew up: "settle" (at frame 0),
"turn", "still" or "clip", " stretched" after it when an edge passed `laying.BLOWN_STRETCH` times its rest though
finite, or "slid": a garment's top sunk past the job's "slid_m", stopped there in minutes rather
than found by the walk's gate hours later, #223; a settle's blow-up was written as -1, held, #223 garment
foundation), `<name>/slid_m` and `slid_frames` (each checked garment's top sink at each read, at those body frames),
and for a run blown non-finite `<name>/before_blown`, `<name>/last_finite`
(the last two finite states, a frame apart), `<name>/fastest` (the points that moved most between them, fastest
first), `<name>/blown` (the blown state itself) and `<name>/blown_edges`, `blown_multiple`, `blown_middle_m` (its
edges past `laying.BLOWN_STRETCH` times their rest or not finite, longest first: `laying.blown_edges`); `retried_at`
and `retried_stage` (each body frame that blew up and was stepped again from the last whole state at RETRY_SUBSTEPS
times the substeps, `Worn.stepped`).
"""
import json
import pathlib
import sys
import time

import newton
import numpy as np
import warp as wp

import drape
import laying

LAYER_REACH_M = 0.016  # how far through the other garment's surface a point is still put back on its side (at 6 cm
# the projection fought the hold: 1250 crossing points and stretch spikes to 12x in 20 frames; at 16 mm 800, 2026-11-30)
WORN_SO_FAR = {}  # each garment's frames so far and the settled points: written when the cloth blows up
SLID_EVERY = 30  # clip frames between two reads of whether a garment has slid (`slid`)
RETRY_SUBSTEPS = 2  # a frame that blows up is stepped again once at this many times the substeps (`Worn.stepped`)
AIR_DENSITY = 1.225  # kg/m3, still air at sea level, 15 C (ISO 2533 standard atmosphere)
AIR_DRAG = 1.17  # drag coefficient of a sheet broadside to the air: a square flat plate normal to the flow (Hoerner,
# Fluid-Dynamic Drag, 1965, ch. 3); a fibrous screen of high solidity (woven or knit cloth) measures at or above a
# solid plate's (Marchand et al., J. Fluid Mech. 987 A20, 2024), its open area taking drag off only where it is large
# (Steiros & Hultmark, J. Fluid Mech. 853 R3, 2018). Newton's VBD reads no triangle drag (only Style3D's tri_drag), so
# with none a kicked jacket front flew on 15 cm off the trousers and lifted its hem 5.5 cm (#223 b11): `aired`


def arguments():
    given = sys.argv[1:]
    if len(given) != 2:
        raise SystemExit(__doc__)
    return pathlib.Path(given[0]), pathlib.Path(given[1])


def masses_of(points, faces, density):
    """Each point's mass: a third of each of its triangles' area times the cloth's density (kg)."""
    corners = points[faces]
    areas = 0.5 * np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
    masses = np.zeros(len(points))
    np.add.at(masses, faces.ravel(), np.repeat(areas / 3.0 * density, 3))
    return masses


class Worn:
    """The body and every garment in one Newton model, each garment resting at its worn shape."""

    def __init__(self, job, body):
        builder = newton.ModelBuilder(up_axis=newton.Axis.Y, gravity=(0.0, 0.0, 0.0))
        self.frames, self.bind = body["frames"].astype(np.float32), body["bind"].astype(np.float32)
        self.faces = body["faces"].astype(np.int32)
        contact = job["contact"]
        shape = newton.ModelBuilder.ShapeConfig(mu=laying.skin_shape_mu(contact), ke=contact["ke"], kd=contact["kd"],
                                               margin=contact["margin"])
        self.shapes = [newton.Mesh(self.bind, faces.astype(np.int32).ravel()) for faces in laying.collision_shapes(body)]
        for collider in self.shapes:  # the skin and each drawn shoe's hull, each closed (`laying.collision_shapes`)
            builder.add_shape_mesh(body=-1, mesh=collider, cfg=shape)
        self.floor = float(job.get("floor", laying.floor_of(self.frames, int(body["clip_start"]))))
        builder.add_ground_plane(height=self.floor, cfg=shape)
        names = [str(name) for name in body.get("names", [])]
        self.garments, self.tethers = [], []
        self.worlds = np.asarray(body["worlds"], np.float64)
        self.unbound = np.linalg.inv(np.asarray(body["joints"], np.float64))
        for spec in job["garments"]:
            sim = np.load(spec["sim"])
            points, faces = sim["points"].astype(float), sim["faces"].astype(np.int64)
            material, first = spec["material"], builder.particle_count
            builder.add_particles([tuple(point) for point in points], [(0.0, 0.0, 0.0)] * len(points),
                                  masses_of(points, faces, material["density"]).tolist(),
                                  radius=[material["radius"]] * len(points))
            placed = faces + first
            before = builder.tri_count
            builder.add_triangles(placed[:, 0], placed[:, 1], placed[:, 2], tri_ke=[material["mu"]] * len(faces),
                                  tri_ka=[material["lambda"]] * len(faces), tri_kd=[material.get("stretch_damping", 0.0)] * len(faces),
                                  tri_drag=[0.0] * len(faces), tri_lift=[0.0] * len(faces))
            if builder.tri_count - before != len(faces):
                raise RuntimeError(f"{spec['name']}: a degenerate triangle left out by Newton")
            hinges = laying.contact_edges([corners for corners, _ in drape.bending_edges(faces)], faces, first)
            # rest None: each hinge rests at its worn angle; a rim edge's row (o1 -1) is contact only, never bent
            builder.add_edges(hinges[:, 0].tolist(), hinges[:, 1].tolist(), hinges[:, 2].tolist(),
                              hinges[:, 3].tolist(), rest=None, edge_ke=[material["bending"]] * len(hinges),
                              edge_kd=[material.get("bending_damping", 0.0)] * len(hinges))
            self.garments.append({"name": spec["name"], "first": first, "count": len(points), "faces": faces,
                                  "rest": points, "made": sim["made"] if "made" in sim.files else None,
                                  "over": sim["over"] if "over" in sim.files else
                                  np.zeros(len(points), bool),
                                  "depth": sim["thickness"].astype(float) if "thickness" in sim.files
                                  else np.zeros(len(points)),
                                  "standoff": sim["standoff"].astype(float) if "standoff" in sim.files else None,
                                  "sleeves": laying.sleeve_faces(faces, sim["weights"], names)
                                  if "weights" in sim.files else np.zeros(len(faces), bool)})
            if "tether" in sim.files:
                self.tethers.append(Tether(sim["weights"], sim["tether"], points, first,
                                           sim["sinks"] if "sinks" in sim.files else None,
                                           sim["drop"] if "drop" in sim.files else None))
        builder.color(include_bending=True)
        self.model = builder.finalize(device=job["device"])
        self.boxed(laying.collision_boxes(body, laying.collision_shapes(body)))
        self.model.soft_contact_mu, self.model.soft_contact_ke = contact["mu"], contact["ke"]
        self.model.soft_contact_kd = contact["kd"]
        self.meshes = [collider.mesh for collider in self.shapes]
        self.pipeline = newton.CollisionPipeline(self.model, soft_contact_gap=contact["margin"])
        self.contacts = self.pipeline.contacts()
        self.now, self.next = self.model.state(), self.model.state()
        self.started(job)
        self.control = self.model.control()
        self.kept = None  # the last two finite states of every point (`finite`)
        self.speeds = None  # every point's velocity at the last finite state
        self.blown = None  # every point at the state that blew up
        self.retried = []  # (body frame, stage) of each frame stepped again (`stepped`)
        self.edges = np.concatenate([laying.edges_of(garment["faces"]) + garment["first"] for garment in self.garments])
        rest = np.concatenate([garment["rest"] for garment in self.garments])
        self.lengths = np.linalg.norm(rest[self.edges[:, 0]] - rest[self.edges[:, 1]], axis=1)
        self.rate, self.substeps = job["rate"], job["substeps"]
        self.frames_card = wp.array(self.frames.reshape(-1, 3), dtype=wp.vec3)
        points_to, edges_to = {}, {}
        if job["self"].get("on", True):
            triangles, edges = self.model.tri_indices.numpy(), self.model.edge_indices.numpy()[:, 2:4]
            points_to, edges_to = laying.crossing_filters(self.now.particle_q.numpy(), triangles, edges)
            print(f"self contact: {len(points_to)} points of cloth crossing cloth as worn left out of it", flush=True)
        self.solver = newton.solvers.SolverVBD(
            self.model, iterations=job["iterations"], **laying.self_contact(job["self"]),
            particle_external_vertex_contact_filtering_map=points_to,
            particle_external_edge_contact_filtering_map=edges_to, **job.get("solver", {}))
        self.model.set_gravity((0.0, -job["gravity"], 0.0))
        pairs = list(zip(self.garments[:-1], self.garments[1:])) if "layer_gap" in job else []
        if pairs and job.get("layers") == "every":  # each under every garment worn over it, nearest first (#223 wdress)
            count = len(self.garments)
            pairs += [(self.garments[low], self.garments[low + step]) for step in range(2, count)
                      for low in range(count - step)]
        reach = job.get("layer_reach", LAYER_REACH_M)
        self.layers = [Layer(under, over, job["layer_gap"], reach) for under, over in pairs]
        if pairs and job.get("sleeves_kept"):
            self.layers += [Layer.apart(garment, job["layer_gap"], reach) for garment in self.garments
                            if garment["sleeves"].any() and not garment["sleeves"].all()]

    def boxed(self, boxes):
        """Each collider's box set to the one its points fill over the whole run (`laying.collision_boxes`, the
        colliders the model's first shapes), so Newton's culling never drops a contact the moving skin makes."""
        lower = self.model.shape_collision_aabb_lower.numpy()
        upper = self.model.shape_collision_aabb_upper.numpy()
        for index, (low, high) in enumerate(boxes):
            lower[index], upper[index] = low, high
        self.model.shape_collision_aabb_lower.assign(lower)
        self.model.shape_collision_aabb_upper.assign(upper)

    def started(self, job):
        """Each garment whose sim carries `start` begins there, not at its rest (a sheet made clean outside the ones
        under it, its rest its model's own size: generated/layered.py); the solver's contact brings it to rest."""
        placed = self.now.particle_q.numpy()
        for spec, garment in zip(job["garments"], self.garments):
            sim = np.load(spec["sim"])
            if "start" in sim.files:
                placed[garment["first"]:garment["first"] + garment["count"]] = sim["start"]
        self.now.particle_q.assign(placed)
        self.next.particle_q.assign(placed)

    def frame(self, frame, moving=True, capped=False, substeps=None):
        """Every substep from `frame` to the next (not `moving`: the body held at `frame`; `capped`: the cloth's
        speeds held to drape.SEW_SPEED, as GarmentCode's drape holds them while the cloth comes to rest; `substeps`
        the job's unless given)."""
        after = min(frame + 1, len(self.frames) - 1)
        substeps = substeps or self.substeps
        for number in range(substeps):
            share = (number + 1) / substeps * moving
            for mesh in self.meshes:
                wp.launch(drape.skin_at, dim=len(self.bind), inputs=[self.frames_card, len(self.bind), frame, after,
                                                                      share, self.rate * moving, mesh.points,
                                                                      mesh.velocities])
                mesh.refit()
            moves = matrices = None
            if self.tethers:  # the skinned places at the substep's end: each joint's move from the bind, eased
                worlds = self.worlds[frame] * (1.0 - share) + self.worlds[after] * share
                matrices = worlds @ self.unbound
                moves = wp.array(matrices.astype(np.float32), dtype=wp.mat44)
            self.now.clear_forces()
            wp.launch(aired, dim=self.model.tri_count, inputs=[self.model.tri_indices, self.now.particle_q,
                                                               self.now.particle_qd, 0.5 * AIR_DENSITY * AIR_DRAG,
                                                               self.now.particle_f])
            for tether in self.tethers:  # before the step, so its contact keeps the tether's move off other cloth
                tether.held(moves, matrices, self.rate * substeps, self.now.particle_q, self.now.particle_qd)
            self.pipeline.collide(self.now, self.contacts)
            self.solver.step(self.now, self.next, self.control, self.contacts, 1.0 / (self.rate * substeps))
            self.now, self.next = self.next, self.now
            if capped:
                wp.launch(drape.capped, dim=self.model.particle_count, inputs=[self.now.particle_qd, drape.SEW_SPEED])
            for layer in self.layers:  # last, so the order holds whatever the step drew back
                layer.kept(self.rate * substeps, self.now.particle_q, self.now.particle_qd)

    def points(self, garment):
        return self.now.particle_q.numpy()[garment["first"]:garment["first"] + garment["count"]].copy()

    def inside(self, frame, points):
        """Each point's signed distance to the body at `frame` (m, negative inside)."""
        mesh = wp.Mesh(points=wp.array(self.frames[frame], dtype=wp.vec3),
                       indices=wp.array(self.faces.ravel(), dtype=wp.int32), support_winding_number=True)
        found = wp.zeros(len(points), dtype=wp.float32)
        wp.launch(drape.signed_distance, dim=len(points), inputs=[mesh.id, wp.array(points, dtype=wp.vec3), 0.1,
                                                                   found])
        return found.numpy()

    def finite(self, frame, stage):
        """Raises Blown at `frame` of `stage` ("settle", "turn", "still" or "clip") when a point has gone non-finite,
        or of "<stage> stretched" when an edge has grown past `laying.BLOWN_STRETCH` times its rest (blown though
        finite: b's under run at friction 0.001 ran on to 94 cm triangles, #223), the blown state kept (`blown`).
        Else keeps the state as the last whole one, the one before it beside it (`kept`: where a blow-up began is read
        off the two, `laying.fastest`), and its velocities (`speeds`)."""
        now = self.now.particle_q.numpy()
        whole = np.isfinite(now).all()
        if whole and not laying.stretched(now, self.edges, self.lengths):
            self.kept = (self.kept[1] if self.kept else now, now.copy())
            self.speeds = self.now.particle_qd.numpy().copy()
            return
        self.blown = now.copy()
        raise Blown(frame, stage if not whole else f"{stage} stretched")

    def restored(self):
        """Every point put back at the last whole state, its positions and velocities (`finite`)."""
        for state in (self.now, self.next):
            state.particle_q.assign(self.kept[1])
            state.particle_qd.assign(self.speeds)

    def stepped(self, frame, stage, moving=True, capped=False):
        """One frame of the turn, the still or the clip stepped (`frame`) and checked (`finite`); a frame that blows
        up is stepped again once from the last whole state at RETRY_SUBSTEPS times the substeps, recorded in
        `retried`, and raises if it blows up again. b's w2 blew up in one frame at body frame 110 (its hoodie's worst edge 1.25 times rest at 109, past
        5.0 a frame later, at the collar's pinch in his hood's foot) where w1, the same job, ran on: a one-frame
        contact blow-up of a marginal state, not a tear (#223 12-18)."""
        self.frame(frame, moving, capped)
        try:
            self.finite(frame, stage)
        except Blown:
            if self.kept is None:
                raise
            self.retried.append((frame, stage))
            print(f"blown at body frame {frame} ({stage}): stepped again at {RETRY_SUBSTEPS} times the substeps",
                  flush=True)
            self.restored()
            self.frame(frame, moving, capped, self.substeps * RETRY_SUBSTEPS)
            self.finite(frame, stage)


@wp.kernel
def copied(positions: wp.array[wp.vec3], first: int, points: wp.array[wp.vec3]):
    index = wp.tid()
    points[index] = positions[first + index]


@wp.kernel
def kept_out(mesh: wp.uint64, rim: wp.array[wp.int32], particles: wp.array[wp.int32], gap: float, reach: float,
             side: float, face_depth: wp.array[wp.float32], particle_depth: wp.array[wp.float32], rate: float,
             positions: wp.array[wp.vec3], velocities: wp.array[wp.vec3]):
    """Each particle within `reach` of the mesh standing less than its room on its `side` of it (+1 out along its
    nearest face's normal, the faces wound outward, -1 in under it; the room `gap` plus the nearest face's and the
    particle's own room, `Layer`) moved to that room, its velocity carrying the move (`drape.projected`); a particle
    nearest a rim face (an open edge's) is left."""
    index = wp.tid()
    particle = particles[index]
    point = positions[particle]
    query = wp.mesh_query_point_no_sign(mesh, point, reach)
    if query.result:
        if rim[query.face] == 0:
            nearest = wp.mesh_eval_position(mesh, query.face, query.u, query.v)
            normal = wp.mesh_eval_face_normal(mesh, query.face) * side
            height = wp.dot(point - nearest, normal)
            room = gap + face_depth[query.face] + particle_depth[index]
            if height < room:
                drape.projected(positions, velocities, particle, point + normal * (room - height), rate)


def rim_faces(faces):
    """1 for each face with an edge no other face shares, else 0."""
    edges = np.sort(np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]]), axis=1)
    _, inverse, counts = np.unique(edges, axis=0, return_inverse=True, return_counts=True)
    single = (counts[inverse.ravel()] == 1).reshape(3, -1)
    return single.any(axis=0).astype(np.int32)


class Layer:
    """Two garments worn one over the other, kept in that order each substep (VBD's self contact is off: it threw the
    jacket's own layers apart, 2026-11-30): the outer garment's points kept out from the inner one's surface, looked
    for up to LAYER_REACH_M through it, the inner one's under the outer one's (a vertex alone kept out, the hoodie's own
    points still came through the jacket between them), and the inner one's points lying out over it (a hood, its
    `over`) out from the outer one's. The room is `gap` plus each side's `standoff` where both garments carry one (the
    cloth's thickness, a puffer's loft, a hood's depth: #223 garment foundation); without, the drawn depth is kept only
    under a hood lying over the outer one (kept between the garments too, the projection fought the hold, crossings
    1200 to 2100 in 20 frames and a blow-up, #223 step 2g; the fit's room over the depth holds them there instead)."""

    def __init__(self, under, over, gap, reach):
        self.gap, self.reach = gap, reach
        lying = np.asarray(under["over"], bool)
        hidden = under["faces"][~lying[under["faces"]].any(axis=1)]  # the inner surface under the outer garment
        rooms = under["standoff"] is not None and over["standoff"] is not None
        self.surfaces = [surface(garment, faces, owner, kept, side, rooms or deep, rooms, gap, reach)
                         for garment, faces, owner, kept, side, deep in (
                             (under, hidden, over, np.arange(over["count"]), 1.0, False),  # the jacket over the hoodie
                             (over, over["faces"], under, np.flatnonzero(~lying), -1.0, False),  # the hoodie under it
                             (over, over["faces"], under, np.flatnonzero(lying), 1.0, True))  # the hood out over it
                         if len(kept) and len(faces)]

    @classmethod
    def apart(cls, garment, gap, reach):
        """A sleeved garment's sleeves kept off its own trunk and its trunk off them, each out along the other's
        outward faces (both `gap` and their standoffs apart where the garment carries one): with the arms out in the
        walk the sleeve's inner side lay through the side panel under the arm, the jacket crossing itself at some 1500
        edges a frame (#223 garment foundation). The faces where the two meet are each part's rim, so the armhole's
        points are left."""
        layer = cls.__new__(cls)
        layer.gap, layer.reach = gap, reach
        sleeves = garment["sleeves"]
        rooms = garment["standoff"] is not None
        sleeve_points = np.unique(garment["faces"][sleeves])
        trunk_points = np.setdiff1d(np.unique(garment["faces"][~sleeves]), sleeve_points)
        layer.surfaces = [surface(garment, garment["faces"][~sleeves], garment, sleeve_points, 1.0, rooms, rooms, gap,
                                  reach),
                          surface(garment, garment["faces"][sleeves], garment, trunk_points, 1.0, rooms, rooms, gap,
                                  reach)]
        return layer

    def kept(self, rate, positions, velocities):
        for first, points, mesh, rim, particles, side, face_depth, particle_depth in self.surfaces:
            wp.launch(copied, dim=len(points), inputs=[positions, first, points])
            mesh.refit()
            wp.launch(kept_out, dim=len(particles), inputs=[mesh.id, rim, particles, self.gap, self.reach, side,
                                                             face_depth, particle_depth, rate, positions, velocities])


def surface(garment, faces, owner, kept, side, face_room, particle_room, gap, reach):
    """One surface `Layer` keeps points off: `garment`'s `faces` (refit from its points each substep), `owner`'s
    `kept` points kept on its `side`; the faces' room the garment's standoff (else its drawn depth) where `face_room`,
    the points' their owner's where `particle_room`, else none, cut so a point is never put past the `reach` it is
    looked for within (`laying.rooms_within`)."""
    points = wp.array(garment["rest"].astype(np.float32), dtype=wp.vec3)
    mesh = wp.Mesh(points=points, indices=wp.array(faces.astype(np.int32).ravel(), dtype=wp.int32))
    face_depth, particle_depth = laying.rooms_within(
        *laying.layer_rooms(garment, faces, owner, kept, face_room, particle_room), gap, reach)
    return (garment["first"], points, mesh, wp.array(rim_faces(faces), dtype=wp.int32),
            wp.array((owner["first"] + kept).astype(np.int32), dtype=wp.int32), side,
            wp.array(face_depth.astype(np.float32), dtype=wp.float32),
            wp.array(particle_depth.astype(np.float32), dtype=wp.float32))


@wp.kernel
def tethered(weights: wp.array2d[wp.float32], tether: wp.array[wp.float32], drop: wp.array[wp.float32],
             rest: wp.array[wp.vec3], moves: wp.array[wp.mat44], shifted: wp.array[wp.vec3], first: int, rate: float,
             positions: wp.array[wp.vec3], velocities: wp.array[wp.vec3]):
    """Each point's velocity aimed, before the solver's step, so its inertia target (its position plus its velocity's
    step, `rate` the substeps a second) lies within its tether of its skinned place at the step's end (its rest point
    moved by its joints' `moves`, then `shifted` that far, laying.held_shift) and no more than its `drop` under that
    place: the step moves it there under VBD's contact and truncation. A hold's tether is its start's distance from
    its rest and a band's slack, room for the cloth to come in from where its sheet starts to its rest; as a sphere it
    let a held waistband sink by the whole of it as gravity came on, 1.7 cm under its rest on a's jeans (1.0 and
    0.8 cm on b's and c's trousers, each its tether's median), and the worn-in rest kept the sink (#223 12-20). Its position is never set: drawn back after the step, past the solver's contact, the hoodie
    man's held jacket collar was put into the hood lying over it and through it at walk frame 130 (the collar 14.5 mm
    across, the hood 3.4 mm, #223): of the hoodie points near a jacket triangle with a corner at its tether, 5% stood
    under 2.9 mm of it (the self contact gap 3 mm, the nearest 0.6 mm); near every other, 20 in 327,000 (the nearest
    2.0 mm)."""
    index = wp.tid()
    place = wp.vec3(0.0, 0.0, 0.0)
    for joint in range(moves.shape[0]):
        weight = weights[index, joint]
        if weight > 0.0:
            place = place + weight * wp.transform_point(moves[joint], rest[index])
    place = place + shifted[index]
    particle = first + index
    off = positions[particle] + velocities[particle] / rate - place
    aimed = off
    held = False
    length = wp.length(off)
    if length > tether[index]:
        aimed = off * (tether[index] / length)
        held = True
    if aimed[1] < -drop[index]:
        aimed = wp.vec3(aimed[0], -drop[index], aimed[2])
        held = True
    if held:
        velocities[particle] = (place + aimed - positions[particle]) * rate


@wp.kernel
def aired(triangles: wp.array2d[wp.int32], positions: wp.array[wp.vec3], velocities: wp.array[wp.vec3],
          pressure: float, forces: wp.array[wp.vec3]):
    """Still air's drag on each cloth triangle, a third on each corner, added to the step's external forces (VBD's
    inertia target carries them): `pressure` (half the air's density times AIR_DRAG) times the triangle's area times
    its speed along its normal squared, against that speed; a triangle sliding along its own plane meets none."""
    index = wp.tid()
    first, second, third = triangles[index, 0], triangles[index, 1], triangles[index, 2]
    across = wp.cross(positions[second] - positions[first], positions[third] - positions[first])
    twice = wp.length(across)
    if twice == 0.0:
        return
    normal = across / twice
    speed = wp.dot((velocities[first] + velocities[second] + velocities[third]) / 3.0, normal)
    share = normal * (-pressure * 0.5 * twice * wp.abs(speed) * speed / 3.0)
    wp.atomic_add(forces, first, share)
    wp.atomic_add(forces, second, share)
    wp.atomic_add(forces, third, share)


class Tether:
    """A garment's hold, as the cloth code's tether (tools/characters/generated/cloth_tether.py, game cloth's max
    distance): each point aimed within its tether of its skinned place and its `drop` under it before each step
    (`tethered`; no drop limit without one), a point with
    `sinks` (its skin's own weights) moved with its skin off its trunk-carried place, never up (`laying.held_shift`);
    nothing pinned."""

    def __init__(self, weights, tether, rest, first, sinks=None, drop=None):
        self.weights = wp.array(np.asarray(weights, np.float32), dtype=wp.float32)
        self.tether = wp.array(np.asarray(tether, np.float32), dtype=wp.float32)
        self.drop = wp.array(np.full(len(rest), np.inf, np.float32) if drop is None else
                             np.asarray(drop, np.float32), dtype=wp.float32)
        self.rest = wp.array(np.asarray(rest, np.float32), dtype=wp.vec3)
        self.first = first
        self.sinking = np.zeros(0, np.int64) if sinks is None else np.flatnonzero(np.asarray(sinks).any(axis=1))
        self.read = None if not len(self.sinking) else (np.asarray(rest, float)[self.sinking],
                                                        np.asarray(weights, float)[self.sinking],
                                                        np.asarray(sinks, float)[self.sinking])
        self.shifts = np.zeros((len(rest), 3), np.float32)
        self.shifted = wp.array(self.shifts, dtype=wp.vec3)

    def held(self, moves, matrices, rate, positions, velocities):
        if self.read is not None:  # each sinking point's shift at these `matrices` (`moves` as numpy)
            self.shifts[self.sinking] = laying.held_shift(*self.read, matrices)
            self.shifted.assign(self.shifts)
        wp.launch(tethered, dim=len(self.rest), inputs=[self.weights, self.tether, self.drop, self.rest, moves, self.shifted,
                                                        self.first, rate, positions, velocities])


class Blown(Exception):
    """The cloth went non-finite, or stretched past `laying.BLOWN_STRETCH`, at a body frame of a stage (its
    arguments: the frame, and "settle" (the body held at frame 0), "turn", "still" or "clip", " stretched" after it
    when finite)."""


def settling(world, job, frames=None):
    """The cloth come to rest on the still body at its bind (a generator of frame numbers, `frames` of them, the job's
    `settle_seconds` by default): its speeds capped throughout and gravity off for the first half, as GarmentCode's
    drape sews (self contact pushing apart cloth laid within its gap, uncapped, threw the jacket off his shoulders into
    a heap within a second, 2026-11-30), gravity on after."""
    count = int(frames if frames is not None else job["settle_seconds"] * job["rate"])
    world.model.set_gravity((0.0, 0.0, 0.0))
    for number in range(count):
        if number == count // 2:
            world.model.set_gravity((0.0, -job["gravity"], 0.0))
        world.frame(0, moving=False, capped=True)
        yield number
    world.model.set_gravity((0.0, -job["gravity"], 0.0))


def slid_reads(world, job, settled):
    """Each garment over the innermost's `laying.top_read` on its settled points and the body at frame 0 (the job's
    "part_share"), by name; none when the job gives no "slid_m"."""
    if "slid_m" not in job:
        return {}
    return {garment["name"]: laying.top_read(settled[garment["name"]], garment["rest"], world.frames[0],
                                             job["part_share"]) for garment in world.garments[1:]}


def slid(world, job, reads, frame):
    """Raises Blown at body `frame` as "slid" when a garment's top part has sunk more than the job's "slid_m" under
    where it stood settled, less the skin's own sink under it (`laying.top_sunk`; each read kept in WORN_SO_FAR's
    "slid", so a run that holds still records them): a top sliding off its shoulders stops the run in minutes, never
    found by the walk's gate after hours (a's puffer slid 24 cm over the walk, #223)."""
    if not reads:
        return
    sunk = {garment["name"]: laying.top_sunk(world.points(garment), world.frames[frame], reads[garment["name"]])
            for garment in world.garments if garment["name"] in reads}
    WORN_SO_FAR["slid"]["frames"].append(frame)
    for name, depth in sunk.items():
        WORN_SO_FAR["slid"][name].append(depth)
    print(f"top sunk at body frame {frame}: " + ", ".join(f"{name} {depth:.4f} m" for name, depth in sunk.items()),
          flush=True)
    if max(sunk.values()) > job["slid_m"]:
        raise Blown(frame, "slid")


def worn(world, job, clip_start):
    """Settled at the bind, turned to the clip's first frame, `still_seconds` standing, then the clip, stopped as
    `slid` when a garment slides: each garment's points at each clip frame's end ({name: frames x points x 3}), the
    settled points, the turn's frames ({name: frames x points x 3}, one in ten) and the clip's wall seconds."""
    found = {garment["name"]: [] for garment in world.garments}
    WORN_SO_FAR.clear()
    WORN_SO_FAR.update(found)
    WORN_SO_FAR["settled"] = {garment["name"]: garment["rest"] for garment in world.garments}
    WORN_SO_FAR["slid"] = {"frames": [], **{garment["name"]: [] for garment in world.garments[1:]}}
    for count in settling(world, job):
        world.finite(0, "settle")  # `settling` steps it, its gravity its own: never stepped again
    settled = {garment["name"]: world.points(garment) for garment in world.garments}
    WORN_SO_FAR["settled"] = settled
    reads = slid_reads(world, job, settled)
    for frame in range(clip_start):
        world.stepped(frame, "turn")
        if frame % 10 == 0:  # the turn kept a frame in ten, so a blow-up or a slide in it can be seen
            for garment in world.garments:
                found[garment["name"]].append(world.points(garment))
    turned = {name: list(frames) for name, frames in found.items()}
    WORN_SO_FAR["turn"] = turned
    WORN_SO_FAR["turn_frames"] = [frame + 1 for frame in range(clip_start) if frame % 10 == 0]
    for garment in world.garments:
        found[garment["name"]].clear()
    for _ in range(int(job["still_seconds"] * job["rate"])):
        world.stepped(clip_start, "still", moving=False)
    for garment in world.garments:
        found[garment["name"]].append(world.points(garment))
    slid(world, job, reads, clip_start)
    wp.synchronize()
    began = time.monotonic()
    for frame in range(clip_start, len(world.frames) - 1):
        world.stepped(frame, "clip")
        for garment in world.garments:
            found[garment["name"]].append(world.points(garment))
        if (frame - clip_start) % SLID_EVERY == 0:
            print(f"clip frame {frame - clip_start} of {len(world.frames) - 1 - clip_start}, "
                  f"{time.monotonic() - began:.0f} s", flush=True)
            if frame > clip_start:  # its first frame read as it stood
                slid(world, job, reads, frame + 1)
    wp.synchronize()
    return ({name: np.asarray(value) for name, value in found.items()}, settled,
            {name: np.asarray(value) for name, value in turned.items()}, time.monotonic() - began)


def run(job_path, out_path):
    job = json.loads(job_path.read_text())
    body = laying.shoes_joined(dict(np.load(job["body"])))
    if job.get("frames"):  # a short run: the body's frames cut to this many after the clip's start
        body["frames"] = body["frames"][:int(body["clip_start"]) + int(job["frames"])]
    wp.init()
    with wp.ScopedDevice(job["device"]):
        world = Worn(job, body)
        if job.get("dry"):  # a dry build: the model made and `dry` frames stepped on the still body, each kept
            kept = {garment["name"]: [] for garment in world.garments}
            for _ in settling(world, job, int(job["dry"])):
                for garment in world.garments:
                    kept[garment["name"]].append(world.points(garment))
            moved = {name: float(np.nanmax(np.abs(frames[-1] - garment["rest"])))
                     for (name, frames), garment in zip(kept.items(), world.garments)}
            print(json.dumps({"dry": True, "particles": world.model.particle_count, "most_moved_m": moved}), flush=True)
            np.savez_compressed(out_path, **{name: np.asarray(frames) for name, frames in kept.items()})
            print("WORN DRY DONE", flush=True)
            return
        clip_start = int(body["clip_start"])
        stage = ""
        try:
            found, settled, turned, clip_seconds, blown = (*worn(world, job, clip_start), -1)
        except Blown as stop:  # the frames before it written all the same, so the run's last good state can be seen
            found = {garment["name"]: np.asarray(WORN_SO_FAR[garment["name"]]) for garment in world.garments}
            turned = {name: np.asarray(frames) for name, frames in WORN_SO_FAR.get("turn", {}).items()}
            settled, clip_seconds, blown = WORN_SO_FAR["settled"], 0.0, int(stop.args[0])
            stage = stop.args[1]
            print(f"the cloth {'slid' if stage == 'slid' else 'blew up'} at body frame {blown} ({stage})", flush=True)
        out = {"engine": np.array(f"newton {newton.__version__} SolverVBD on warp {wp.__version__} "
                                  f"({job['iterations']} iterations, {job['substeps']} substeps a frame) on "
                                  f"{wp.get_device()}"), "seconds/clip": np.array(clip_seconds)}
        for garment in world.garments:
            name = garment["name"]
            out[name], out[f"{name}/rest"], out[f"{name}/faces"] = found[name], garment["rest"], garment["faces"]
            out[f"{name}/settled"] = settled[name]
            if garment["made"] is not None:
                out[f"{name}/made"] = garment["made"]
            if name in turned:
                out[f"{name}/turn"] = turned[name]
            if name in WORN_SO_FAR["slid"]:
                out[f"{name}/slid_m"] = np.asarray(WORN_SO_FAR["slid"][name], float)
            out[f"inside/{name}"] = np.array([world.inside(min(clip_start + number, len(world.frames) - 1), points)
                                              for number, points in enumerate(found[name])])
            if stage not in ("", "slid") and world.kept:  # the last two finite states, the points fastest between
                before, last = (state[garment["first"]:garment["first"] + garment["count"]] for state in world.kept)
                out[f"{name}/before_blown"], out[f"{name}/last_finite"] = before, last
                out[f"{name}/fastest"] = laying.fastest(before, last)
            if stage not in ("", "slid") and world.blown is not None:  # the blown state and its edges past the stop
                blown_points = world.blown[garment["first"]:garment["first"] + garment["count"]]
                edges = laying.edges_of(garment["faces"])
                lengths = np.linalg.norm(garment["rest"][edges[:, 0]] - garment["rest"][edges[:, 1]], axis=1)
                found_edges, multiple, middle = laying.blown_edges(blown_points, edges, lengths)
                out[f"{name}/blown"], out[f"{name}/blown_edges"] = blown_points, edges[found_edges]
                out[f"{name}/blown_multiple"], out[f"{name}/blown_middle_m"] = multiple, middle
        out["blown_at"], out["blown_stage"] = np.array(blown), np.array(stage)
        out["retried_at"] = np.asarray([frame for frame, _ in world.retried], int)
        out["retried_stage"] = np.asarray([where for _, where in world.retried], str)
        if "turn_frames" in WORN_SO_FAR:
            out["turn_frames"] = np.asarray(WORN_SO_FAR["turn_frames"], int)
        out["slid_frames"] = np.asarray(WORN_SO_FAR["slid"]["frames"], int)
        out["floor"] = np.array(world.floor)
        np.savez_compressed(out_path, **out)
    print(json.dumps({"clip seconds": round(clip_seconds, 1), "clip frames": len(found[world.garments[0]["name"]])}),
          flush=True)
    print("WORN DONE", flush=True)


if __name__ == "__main__":
    run(*arguments())
