"""fitting: a sheet fitted at rest lands on its model's outer wall, keeps its room off the body and under the garment
over it (a hood's `over` points over it), never takes a step that adds a crossing, and is refused when it was born
crossed; the outer wall is the model's outermost faces wound outward; the card's conjugate-gradient step is the
processor's factorized one. Small grids and spheres whose answers are worked by hand (planes, so a distance is a
height). It runs in Newton's own Python (warp 1.18; score/stages/physics/inside/newton_env.sh, built at the real
home's envs/newton_env, only its interpreter used): with none built it prints `skipped`.

Breaks (each applied once, seen red, reverted), 2026-12-01:
- `_data_term`'s residual made zero (`projector * 0`): the sheet stays off its turned wall ("on its wall").
- `_shape_term`'s gradient signs swapped: the sheet never reaches its wall ("on its wall").
- `_rotations` made every turn the identity: the shape term holds the sheet flat, off its wall ("on its wall").
- `_body_term`'s `side` swapped (inside read as outside): the sheet is left within the room ("off the body").
- `_contact_rows`' `layered` made all False: the outer sheet stays 2 mm over the inner ("under the outer").
- `_contact_rows`' `side` made 1 everywhere (the hood's `over` ignored): the hood stays 2 mm over ("hood over").
- `solved`'s `and trial_crossings <= crossings` dropped: the sheet is pulled through the other ("never through").
- `fitted`'s `refused` made `> 10**9`: a born-crossed pair is not refused ("born crossed").
- `outer_wall`'s `turned` made all False: faces stay wound inward ("outer wall"); its `covered` test dropped: the
  inner wall is kept ("outer wall").
- `fitted` starting at `problem.rest` (a sheet's `start` ignored): the pair given a start apart starts crossed
  ("started apart").
- `_card_step`'s right side made `gradient` (not its negative): the card's step points the other way ("card step").

Run: .venv/bin/python tools/characters/garments/inside/fitting/test_a_fit_lands_on_its_wall_and_never_adds_a_crossing.py
(a script: pytest would import this package, and warp, in the score venv)
"""
import os
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[5]
IN_ENV = "FITTING_TEST_IN_NEWTON"
REAL_HOME = pathlib.Path(os.environ.get("SCORE_REAL_HOME", pathlib.Path.home() / ".farm-factory-props"))
SPACING = 0.01  # a grid's edge (m)
THICK = 0.001  # every fixture's fabric (m)


def grid(count, height, turn_deg=0.0, size=None):
    """A square grid of `count` x `count` points SPACING apart round the origin at `height`, wound to look up (+z),
    turned `turn_deg` about the x axis: (points, faces)."""
    import numpy as np
    side = (np.arange(count) - (count - 1) / 2.0) * (size or SPACING)
    xs, ys = np.meshgrid(side, side, indexing="ij")
    points = np.stack([xs.ravel(), ys.ravel(), np.zeros(count * count)], axis=1)
    turn = np.radians(turn_deg)
    points = points @ np.array([[1, 0, 0], [0, np.cos(turn), np.sin(turn)], [0, -np.sin(turn), np.cos(turn)]])
    points[:, 2] += height
    faces = []
    for row in range(count - 1):
        for column in range(count - 1):
            first = row * count + column
            faces += [[first, first + count, first + count + 1], [first, first + count + 1, first + 1]]
    return points, np.array(faces)


def box(top):
    """A closed box 2 m across with its top face at `top`, wound outward: (points, faces)."""
    import numpy as np
    points = np.array([[x, y, z] for x in (-1.0, 1.0) for y in (-1.0, 1.0) for z in (top - 2.0, top)])
    faces = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6],
                      [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    return points, faces


def sphere(radius, rings=10, segments=20):
    """A UV sphere round the origin (faces wound outward): (points, faces)."""
    import numpy as np
    points = [[0.0, 0.0, radius]]
    for ring in range(1, rings):
        polar = np.pi * ring / rings
        for segment in range(segments):
            turn = 2 * np.pi * segment / segments
            points.append([radius * np.sin(polar) * np.cos(turn), radius * np.sin(polar) * np.sin(turn),
                           radius * np.cos(polar)])
    points.append([0.0, 0.0, -radius])
    faces = [[0, 1 + segment, 1 + (segment + 1) % segments] for segment in range(segments)]
    for ring in range(rings - 2):
        for segment in range(segments):
            first = 1 + ring * segments + segment
            second = 1 + ring * segments + (segment + 1) % segments
            faces += [[first, first + segments, second + segments], [first, second + segments, second]]
    last, base = len(points) - 1, 1 + (rings - 2) * segments
    faces += [[last, base + (segment + 1) % segments, base + segment] for segment in range(segments)]
    return np.array(points), np.array(faces)


def sheet(points_faces, wall, over=None):
    """A fitted sheet's entry: its points and faces, THICK, its wall."""
    points, faces = points_faces
    entry = {"points": points, "faces": faces, "thickness_m": THICK, "wall_points": wall[0], "wall_faces": wall[1]}
    if over is not None:
        entry["over"] = over
    return entry


def inner_part(count, rings):
    """The point numbers of a `count` grid at least `rings` steps in from its rim."""
    import numpy as np
    row, column = np.divmod(np.arange(count * count), count)
    return np.flatnonzero((row >= rings) & (row < count - rings) & (column >= rings) & (column < count - rings))


def on_its_wall():
    """A grid whose wall is itself turned 20 degrees about the y axis and lifted 3 mm lands on it, unstretched (the
    turn is the shape term's own: each point's fitted turn, never a pull)."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    made = grid(10, 0.0)
    turn = np.radians(20.0)
    lifted = made[0] @ np.array([[np.cos(turn), 0, np.sin(turn)], [0, 1, 0], [-np.sin(turn), 0, np.cos(turn)]]).T
    wall = (lifted + [0.0, 0.0, 0.003], made[1])
    points, record = fitting.fitted([sheet(made, wall)], {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [])
    normal = np.array([np.sin(turn), 0.0, np.cos(turn)])
    off = np.abs((points[0] - [0.0, 0.0, 0.003]) @ normal)
    lengths = (np.linalg.norm(points[0][made[1][:, 0]] - points[0][made[1][:, 1]], axis=1)
               / np.linalg.norm(made[0][made[1][:, 0]] - made[0][made[1][:, 1]], axis=1))
    return [] if off.max() < 5e-4 and np.abs(lengths - 1.0).max() < 0.05 else \
        [f"{off.max() * 1000:.2f} mm off its wall, edges {lengths.min():.3f} to {lengths.max():.3f} of their rest"]


def off_the_body():
    """A grid laid 2 mm over the body's top stands CLEAR_M plus half its thickness off it (to SHORT_KEPT_M)."""
    from tools.characters.garments.inside import fitting
    made = grid(10, 0.002)
    points, record = fitting.fitted([sheet(made, made)], {"points": box(0.0)[0], "faces": box(0.0)[1]}, [])
    least = points[0][:, 2].min()
    need = fitting.CLEAR_M + THICK / 2 - fitting.SHORT_KEPT_M
    return [] if least >= need else [f"least room {least * 1000:.2f} mm under {need * 1000:.2f}"]


def under_the_outer():
    """An outer grid laid 2 mm over the inner one is fitted RUN_GAP_M plus both half thicknesses over it, both
    moving (away from the rims, which the layers leave)."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    inner, outer = grid(12, 0.010), grid(12, 0.012)
    points, _ = fitting.fitted([sheet(inner, inner), sheet(outer, outer)],
                               {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [(0, 1)])
    kept = inner_part(12, 3)
    gap = np.median(points[1][kept, 2] - points[0][kept, 2])
    need = fitting.RUN_GAP_M + THICK - fitting.SHORT_KEPT_M
    both = points[0][kept, 2].mean() < 0.010 and points[1][kept, 2].mean() > 0.012
    return [] if gap >= need and both else [f"gap {gap * 1000:.2f} mm (need {need * 1000:.2f}), both moved {both}"]


def hood_over():
    """An inner grid whose points lie `over` (a hood) 2 mm over the outer one is kept over it by the gap."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    inner, outer = grid(12, 0.012), grid(12, 0.010)
    over = np.ones(len(inner[0]), bool)
    points, _ = fitting.fitted([sheet(inner, inner, over), sheet(outer, outer)],
                               {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [(0, 1)])
    kept = inner_part(12, 3)
    gap = np.median(points[0][kept, 2] - points[1][kept, 2])
    need = fitting.RUN_GAP_M + THICK - fitting.SHORT_KEPT_M
    return [] if gap >= need else [f"hood over by {gap * 1000:.2f} mm (need {need * 1000:.2f})"]


def never_through():
    """A grid pulled toward a wall 2 cm up, with a plate turned 20 degrees over its middle (not a layer pair, its
    lowest edge 5 mm up), is never stepped through it: no crossing at the end and every point under the plate under
    it."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    pulled, held = grid(12, 0.0), grid(5, 0.012, turn_deg=20.0)
    wall = (pulled[0] + [0.0, 0.0, 0.02], pulled[1])
    points, record = fitting.fitted([sheet(pulled, wall), sheet(held, held)],
                                    {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [])
    reach = 2 * SPACING * np.cos(np.radians(20.0))
    under = np.flatnonzero(np.all(np.abs(points[0][:, :2]) < [2 * SPACING, reach], axis=1))
    plate = 0.012 + np.tan(np.radians(20.0)) * points[0][under, 1]
    over = int((points[0][under, 2] >= plate).sum())
    return [] if record["end"]["crossings"] == 0 and over == 0 else \
        [f"crossings {record['end']['crossings']}, {over} points under the plate came through it"]


def born_crossed():
    """A grid turned 20 degrees through another is counted crossed at the start and refused."""
    from tools.characters.garments.inside import fitting
    flat, turned = grid(10, 0.0), grid(10, 0.0, turn_deg=20.0)
    _, record = fitting.fitted([sheet(flat, flat), sheet(turned, turned)],
                               {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [])
    return [] if record["start"]["crossings"] > 0 and record["refused"] else \
        [f"start crossings {record['start']['crossings']}, refused {record['refused']}"]


def started_apart():
    """The same crossed pair given a start apart (the turned grid laid flat 5 mm over the other) starts and ends with
    no crossing and is not refused, its rest still the turned grid as given."""
    from tools.characters.garments.inside import fitting
    flat, turned = grid(10, 0.0), grid(10, 0.0, turn_deg=20.0)
    outer = sheet(turned, turned)
    outer["start"] = grid(10, 0.005)[0]
    _, record = fitting.fitted([sheet(flat, flat), outer], {"points": box(-0.5)[0], "faces": box(-0.5)[1]}, [(0, 1)])
    return [] if record["start"]["crossings"] == 0 and record["end"]["crossings"] == 0 and not record["refused"] else \
        [f"start crossings {record['start']['crossings']}, end {record['end']['crossings']}, refused {record['refused']}"]


def outer_wall_kept():
    """Two spheres 3 mm apart, faces wound at random, round a body: the outer one's faces alone, wound outward."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    outer, inner = sphere(0.12), sphere(0.117)
    points = np.concatenate([outer[0], inner[0]])
    faces = np.concatenate([outer[1], inner[1] + len(outer[0])])
    flipped = np.random.default_rng(0).random(len(faces)) < 0.5
    faces = np.where(flipped[:, None], faces[:, ::-1], faces)
    kept = fitting.outer_wall(points, faces, *sphere(0.1))
    middles = points[kept].mean(axis=1)
    normals = np.cross(points[kept[:, 1]] - points[kept[:, 0]], points[kept[:, 2]] - points[kept[:, 0]])
    outward = (np.einsum("ij,ij->i", normals, middles) > 0).all()
    only_outer = len(kept) == len(outer[1]) and kept.max() < len(outer[0])
    return [] if outward and only_outer else [f"{len(kept)} faces kept of {len(outer[1])}, outward {outward}"]


def card_step():
    """The card's conjugate-gradient step (run on Warp's processor device) equals the factorized one."""
    import numpy as np
    from tools.characters.garments.inside import fitting
    inner, outer = grid(8, 0.010), grid(8, 0.012)
    wall = (inner[0] + [0.0, 0.0, 0.004], inner[1])
    problem = fitting._Problem([sheet(inner, wall), sheet(outer, outer)], {"points": box(0.0)[0],
                                                                          "faces": box(0.0)[1]}, [(0, 1)], "cpu")
    measured = fitting._measured(problem, problem.rest)
    card, factored = (fitting._step(problem, measured, 1e-3, card=on) for on in (True, False))
    miss = np.abs(card - factored).max() / np.abs(factored).max()
    return [] if miss < 1e-4 else [f"the card's step off the factorized one by {miss:.2e} of its largest move"]


ROWS = (on_its_wall, off_the_body, under_the_outer, hood_over, never_through, born_crossed, started_apart,
        outer_wall_kept,
        card_step)


def in_newton():
    """Every row, in Newton's own Python: 0 when all hold."""
    sys.path.insert(0, str(REPO))
    import warp
    warp.config.quiet = True
    failures = [f"{row.__name__}: {problem}" for row in ROWS for problem in row()]
    print("\n".join(failures) or "ok")
    return 1 if failures else 0


def test_a_fit_lands_on_its_wall_and_never_adds_a_crossing():
    env = REAL_HOME / "envs/newton_env"
    if not list(env.glob(".built-*")):
        print(f"skipped: no Newton env built at {env} (score/stages/physics/inside/newton_env.sh)")
        return
    ran = subprocess.run([str(env / "bin/python"), "-B", __file__], env={**os.environ, IN_ENV: "1"},
                         capture_output=True, text=True)
    assert ran.returncode == 0, ran.stdout[-3000:] + ran.stderr[-3000:]


if __name__ == "__main__":
    import runpy
    runpy.run_path(str(pathlib.Path(__file__).resolve().parents[4] / "conftest.py"))["refuse_outside_sandbox"]()
    if os.environ.get(IN_ENV):
        sys.exit(in_newton())
    test_a_fit_lands_on_its_wall_and_never_adds_a_crossing()
    print("ok")
