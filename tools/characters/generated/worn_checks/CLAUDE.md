# tools/characters/generated/worn_checks/

The checks every worn garment must pass (#223 garment foundation, build step 1): one gate per fault the full-size
frames showed (self crossings, crossings between garments, inner cloth outside the outer, tears and tiny faces, open
edge past the sheet's rims, walls per ray and thickness, the sleeve-to-side gap on a picture, underarm squeeze, the
neck, the hem against the shoe, the forearm in its sleeve). The docstring of `__init__.py` names each gate and its
limit (`TARGETS`, `judged`).

- **Gates read plain arrays**, never a route's own files: a Newton run's sim mesh, a drawn mesh exported from Blender,
  a picture's alpha and a built body are all judged by the same function, so a new route is measured by the same
  numbers as the old one. A drawn glTF mesh is welded first (`welded`): its seam copies are no crossing.
- **Gates are measures, not fixes.** A gate never moves a point; a red gate goes back to the step that made the fault.
- **Fixed seeds, no tuning to pass.** A limit comes from the plan on #223 (real fabric 0.5 to 4 mm, 0 crossings
  between garments, the hem 2 cm under the shoe's top); one is changed only with its reason on the issue.
- **Normals out.** `outside_share`, `walls` and `forearm_bare` cast along the guide's or the skin's normals: the sheet
  and the body are wound with their normals out (a mesh wound inward reads every point as outside).
- **The neck reads body.npz's `chin_level`**; the shoulder's top is the body's highest point NECK_OUT_M out under the
  chin, both sides' mean (a bearded jaw or an off-centre face reaching that far reads as a shoulder on one side).
- Run: `python -m tools.characters.generated.worn_checks run <run.npz> <out.json>` (the sim gates, a few minutes on a
  three-garment run, under 2 GB). Test: `test_each_cloth_gate_turns_red_on_its_own_fault.py`, a row per gate on
  small made meshes, under 2 s.
