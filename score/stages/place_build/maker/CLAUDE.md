# score/stages/place_build/maker/

place_build's `make` (#128, owner 2026-11-16; TRELLIS.2 beat our picture-made models on 5 of 6 camp props): a prop's
model made with TRELLIS.2 from its picture, set in the place, graded to its palette, made sim-ready and taken into
score_lib as a draft `model/<name>_trellis.<place>` entry. `__init__.py` is the order; the steps are its own files.

- **Its own Python, built from source** (`setup.sh`, `$PROPS_HOME/envs/trellis2`): TRELLIS.2, FlexGEMM, CuMesh and
  o-voxel at pinned commits, compiled here with NVIDIA's CUDA compiler from PyPI; no prebuilt wheel from a third-party
  account. No flash-attn (`shim/flash_attn`) and no NVIDIA nvdiffrast (`shim/nvdiffrast`). Weights at pinned revisions
  and hashes. Never edit setup.sh while it runs (bash reads it as it goes).
- **The close-up picture model** (`setup.sh closeup`, `$PROPS_HOME/envs/closeup`): FLUX.2 klein 4B (Apache-2.0) at the
  revision images/pictures/models.json pins, free on this PC: it redraws a concept crop too small for TRELLIS.2 as a
  clean close-up on plain ground.
- **On a cloud card** (`cloud.made`): generate.py in the meshparts image's TRELLIS.2, weights from the node cache,
  `ROWS_A_JOB` pictures a job, one call's jobs one cluster run on `cluster_jobs.nodes_for` nodes: give it every picture
  at once (a node's start is half its billed time), a failed job's pictures again alone. Kept apart from `make`, whose
  package the finish's code version hashes. `make` itself goes through the card queue
  (tools/cloud/backends/card_queue.py), one model a process, the whole card (CARD_GB); never two makes side by side
  (each 2 to 3 times slower, #159). `make --card-only` runs only the card step, so a queue starts the next meanwhile. A
  made model is kept under `<folder>/made/<entry>/` and not made again.
- **A remake takes new seeds**: a first make is at SEED (its record's `seed`); `cloud.remade(pairs, who, attempt)`
  makes TAKES takes a picture at `generate.seeds_for(attempt)` (never SEED nor another attempt's) and lays the take
  whose outline best overlaps the close-up's (`best_take`). A remake at the failed seed only brings the failure back. On
  this PC `make(..., seed=...)` makes one take at a given seed (refine/'s remake: `seeds_for(round)[0]`).
- **Fits this PC's card, the model unchanged** (#169): `generate.lean` and `remesh.py` cut the card's peak, each bit
  for bit the code it replaces (the test's torch rows, run in the maker's Python); `generate.capped` holds torch's
  allocator to the card's free memory, so a real shortage is an out-of-memory, never WSL's driver error.
- **Thin sheets kept whole, small detail kept open** (#191, #159): the remesh's band (`generate.band_for`) is BAND only
  on a model SEE_THROUGH or more under CLEAR alpha (glass), every other at band 1, since a wide band closes gear teeth,
  pegboard holes and vents; `made` records `see_through` and `band`.
- **The decoded mesh kept beside it** (#159): generate.py writes TRELLIS.2's decoded mesh (`decoded_path`), which
  still holds the seams and vents the remesh closes; `make` sets it in the place (`decoded_placed`). Never shown and
  never taken into score_lib: the bench look and the package bake shade the model's seams from it (bake.seamed).
- **Its mesh repaired, its shape kept** (repair.py, #167): collapsed faces, membranes and crumbs (LOOSE) out, touching
  solids parted by NUDGE, each piece wound outward as TRELLIS.2's normals look, vertex normals turned to their faces
  (`facing_normals`); every attribute carried with its vertex.
- **Its faces kept as made; the cut is off by default** (owner 2026-11-28: "make sure u dont loosse all the quality
  with the simplification"): meshoptimizer caps the average error, not the worst point, so cut models stood over their
  bound. No make or budget step cuts unless called with `--cut` (`make(cut=True)`, `rebudgeted(..., cut=True)`); its
  code and test stay for a cut that holds the worst point. budget.py's docstring says what the cut does when asked.
- **Only a cut-out goes in** (#156): `concept/<n>` is refused without its SAM 3 mask, and a picture whose opaque part
  is its own rectangle is refused (`cut_out`); a missing noun is asked with `split --nouns`.
- **Lossless edits** (glb.py): the fit is a root node's matrix, the grade replaces the base colour picture only.
- **The fit** (fit.py) covers the model it replaces (`--like`), else `--size wide,deep,tall` (the row's full size, wins
  over `--height`, which stands a prop on the floor only when its row has no size), each axis at most STRETCH off the
  uniform scale (past that the row and the model disagree; the record's `off` says how far). Set at a size it is first
  turned to its close-up's heading (`fit.headed`, only the turns the row's size allows, `fit.row_yaws`), never a mirror;
  turns within FRONT_BAND of the best go to `front.picked` (one Claude ask, EUR 0).
- **`--no-take-in`** (the prop benchmark, #163) makes everything as usual and takes nothing into score_lib.
- **The grade** (grade.py) moves each colour group GRADE of the way to its nearest palette token; a large group far from
  every token is a `mismatch`: repaint it from the library (`surface`), never grade harder.
- **A graded paint is not a finish**: grade.py's `parts` names its paints, and `put` lays each as the palette variant
  nearest its colour (finished/).
- **Physics** (sim.py, #159): classes from NVIDIA's per-class table (data/physics/surface_classes.json); a part's class
  its finish's library surface's; the mass a real-world figure a part answered by Claude (`weighed`, EUR 0), never
  area or volume times density, held to NVIDIA's bulk density band and named, not refused, outside it. A part under
  UNWEIGHED of the surface is not asked and weighs 0.
- **Moving parts** (parts.py, #177): one Claude ask (EUR 0) names what moves in the close-up; it is written in
  moving_parts' node interface (`<part>__<joint>_<axis>[n]`, origin the pivot), which the glTF conversion keeps, the
  motion layer reads (`parts_of`) and the physics layer joins (`write_parted`); the record's `moving_parts` holds each.
- Test: `test_a_made_model_fits_its_place_its_paint_and_its_weight.py` (no TRELLIS.2, no CoACD; its flash-attn part
  runs where torch is).
