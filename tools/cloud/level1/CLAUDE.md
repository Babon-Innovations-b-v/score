# tools/cloud/level1/

Sim body's level 1 (#70, `score/stages/sim_body/inside/evaluation/level1.py`) on a rented card machine instead of this
PC (owner, 2026-11-02: "give it a pretty strong system, so progress speeds up"). `cloud.py` runs here and drives the
batches; `on_machine.py` is the job the machine runs. Their docstrings are the contract.

- **One renting path.** A batch is one blender_cloud.py job (its `env` newton_env.sh, its `bring_every` minutes, its
  `--kind sim-body-l1`): the owner's limits, the clearance, the watchdog, the self-delete, the delete and the ledger
  are blender_cloud's and batch.py's. Never rent from here.
- **Paid.** Every batch rents a card machine (capacity.py `sim-body-l1`: `gpu-80gb-x2-48c` first, Scaleway's
  H100-2-80G with 48 cores) and needs the owner's yes; it rents only under a cleared run, as any renting call.
- **The run runs its own code.** The machine runs `<run>/src`, the copy frozen when the run began; a run frozen before
  2026-11-02 has the card queue fixed at this PC's 13.5 GB and no `--processes`, so it runs as wide as on this PC.
  A run whose src is a MOTOR commit (`git archive`, holding `motor/level1/__main__.py`; MOTOR #23, 2026-12-03) runs
  MOTOR's level 1: on_machine.py builds MOTOR's own Python from its lock file (`uv sync --frozen`: MOTOR pins MuJoCo 4
  and its own Newton, newton_env.sh's are older), seeds with MOTOR's code on the cases' body, then `python -m
  motor.level1`; the tuned segment end shifts come back as result_shifts.json.
- **Seeds on the machine, never on the owner's PC** (owner, 2026-11-02). A seeds root lacking a case's angles.npz is
  built by on_machine.py as the batch's first step (levels 2 and 3 from the run's own src), inside the batch's minutes;
  the job brings the seeds root back, so later batches carry it up built.
- **What the machine makes goes into SCORE's store** (#70, owner 2026-11-03): the machine keeps every seed,
  evaluation and block in the run's slice, <run>/home/store (SCORE_LEVEL1_STORE, `evaluation.stored`); before a
  batch `cloud.sliced` gives the slice the store's marks of the seeds root's cases, so the machine makes only what is
  missing, and after it `brought_back` puts every piece into this PC's store (the first make of a key stands) and
  removes the slice. evals/ is no longer brought back: its pieces come in the slice.
- **Resume, never restart.** Level 1 is stopped at its batch's minutes with its whole process group and the next batch
  resumes from checkpoint.jsonl's best (`tuning.resumed`); a chain ends on held_out.json, a failed batch or a batch
  that added no checkpoint line.
- **The cases come from `caseset/`**: level 1's case set made on a rented card and kept in the store
  (`caseset/cloud.py`), a run folder laid from it for one MOTOR commit and body (`caseset/run_folder.py`); its overlay.
- Test: `test_a_rented_batch_carries_the_run_stops_in_time_and_resumes_from_its_checkpoint.py` (nothing rented).
