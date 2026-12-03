# tools/cloud/level1/caseset/

Level 1's case set (#70): 41 SOMA bodies x 15 Kimodo clips, each case a job.json and targets.npz, with cases.json,
split.json and the template rig.npz, made on a rented card and kept in SCORE's store, its blobs in the store bucket;
and a level 1 run folder laid from it. `recipe.py` is what the set is made from, `on_machine.py` makes it up there,
`cloud.py` drives it here, `run_folder.py` lays a run. Their docstrings are the contract.

- **The recipe is the set.** The sentences, the seeds, the body targets and the split rule live in `recipe.py` and
  nowhere else (the set of 2026-11-01 was made by scratch scripts and lost with them). A changed word, seed or target
  is a new set, kept beside the old one under its own key.
- **One renting path.** The make is one characters.py make folder (`characters.PROGRAMS` `level1_cases.py`): its
  machine, set-up, limits, clearance, watchdog, delete and ledger are characters.py's and batch.py's. Never rent from
  here. Paid: it needs the owner's spend yes (`SCORE_SPEND_TICKET="override level1-caseset"`); `--dry-run` prices it.
- **No run's paths in the set.** A stored job.json names no model, no body and its targets as `targets.npz`;
  `run_folder.py` writes each run's model (its frozen MOTOR's vendor/myofullbody), body (research or commercial, one a
  run) and targets' path.
- **Kept, not left here.** The make folder is the store's making folder and goes once its out/ is stored and pushed;
  a failed make keeps it for its log only.
- Test: `test_every_case_lands_once_in_its_run_with_its_model_body_and_targets.py` (nothing rented, no soma or torch).
