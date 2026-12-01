# tools/characters/garments/inside/fitting/

The garment fit at rest (#223 step 8): every sheet a person wears fitted in one Levenberg-Marquardt solve onto its own
model's outer wall, off the body and in its layer order, never adding a crossing. `__init__.py`'s docstring has the
residuals; `python -m tools.characters.garments.inside.fitting <inputs.npz> <out.npz> <name> ...` runs it on saved
arrays.

- **Newton's Python only** (warp 1.18, numpy, scipy; `score/stages/physics/inside/newton_env.sh`): no trimesh, no
  score venv imports. The caller (generated/worn.py, in the score venv) writes the arrays and runs this as its own
  process, as it runs `../worn.py`.
- **Pieces of MOTOR, credited** (github.com/Babon-Innovations-b-v/motor at e297b04, MIT, Babon Innovations B.V.):
  `_surface.py`'s `closest_on_triangle`, `_away`, `rings` and `_ringed`'s ring search (MOTOR's `apart_of`), and
  `solved`'s accept-or-refuse loop with Banded.step's damping rule. Copied, not imported: importing motor brings in
  MuJoCo, mink and its body models. A change to a copied piece keeps its source line in the docstring.
- **The linear solve**: Warp's conjugate gradients on 3 x 3 blocks on a card; scipy's sparse factorization on the
  processor, where each Warp launch runs alone (Warp's CG spent a second a step on a 266-point sphere). The test
  holds the two steps equal.
- **Weights are set once in physical units** (DATA_SCALE_M, BARRIER, SHAPE) and recorded with each fit; never tuned
  to pass a gate. A barrier still short by more than SHORT_KEPT_M is raised BARRIER_RAISE times over and the solve
  goes on from where it stood (at most BARRIER_RAISES times).
- **No step adds a crossing**: the crossings (edges through faces of any sheet) are counted on Warp every
  CHECK_MOVE_M along a step; counted only at its end, a step jumped a sheet whole through another. A sheet born crossed
  is fitted all the same and its record says `refused`: that fault is the sheet's build's, never loosened here.
- **The outer wall** (`outer_wall`): the model's faces wound to the skin's side and kept where nothing of the model
  lies within OUTER_REACH_M out along them (the inner wall 2 to 5 mm, a lining 7 to 10 mm under). TRELLIS.2 winds its
  faces either way, so a face's own winding is never trusted.
- Test: `test_a_fit_lands_on_its_wall_and_never_adds_a_crossing.py` (grids and spheres worked by hand, a row per
  residual and rule; in Newton's Python from the real home's envs, only its interpreter).
