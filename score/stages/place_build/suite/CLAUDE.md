# score/stages/place_build/suite/

Suite 1 (#246, PRD #243): the one template suite every place passes in SCORE before take-in to score_lib, and the
`take-in` it gates. CLI: `suite <folder> [--among place=folder ...] [--plans <folder>]` writes `<folder>/suite.json`
{"pass", "failures": [{"check", "object", "why"}], "ran", "scene_sha", "among"} (exit 3 on a fail); `take-in <folder>`
refuses a folder whose suite.json is missing, failing or of another scene (`scene_sha`), or that has no script.json.
Take-in then writes the piece list (`pieces/`, pieces.py: what 2099 loads) from the passed scene, its `rests` from the
suite's own ready.json, and refuses it unless `rests` is [] (none, or no check of this scene); score-lib takes it in.

- **A place is judged among its whole join chain** (`area joins`, unjudged_joins): every place it or a neighbour it
  is judged among joins is given with `--among`; a neighbour seated without the place it joins stands elsewhere, and
  so does every seat taken from it (flat@51/@52: 7.6 m off the game's stairwell, turned).
- **Nothing is skipped.** Every check of CHECKS runs on every place; a check that cannot run (no plan, no settle
  Python, no SCORE_LIB_ROOT, a join with no neighbour given) is a failure, never a pass. Never add a switch that turns
  one off; `check --no-settle` stays a quick tool, the suite is the gate.
- **The game's limits count** (ready.PLAYER_STEP, PLAYER_HEIGHT, PLAYER_RADIUS from 2099's Walker.cs and walker.tscn):
  change them only when the game's player changes.
- **Suite 1 judges an edge and a door as suite 2 does** (pad@34, 12-01: suite 1 passed 28 open edges and an
  unreached door the game's suite 2 failed): an edge's fall is to the floor a step off lands on within suite 2's
  look past its rim, never a deck or roof over it, and a guard is what stops the player's body stepping out over the
  edge (`stopped`: its radius to either side, from its step to its height), as suite 2 sweeps it: a handrail and
  knee rail of thin tubes guard, a kerb or posts wider apart than the body do not. Every opening door is walked
  through from suite 2's ways in (`door through`). A limit taken from 2099's suite changes with it.
- **No marks exempt a walking fault**: drop edges, ridges and floor outside the plan honour no `score:lattice`,
  `score:ways` or role; a new exemption needs the owner's yes on #243, with the fault it was proven right on.
- A fault is told by the object it stands on (`owners`), a neighbour's (`--among`) left to its own suite.
- `plan row` reads `score:plan_row` (the relation step's, and the kit, blocks, pipe and dome steps' `row`); by name
  for a piece laid without one. `relation`
  fails a piece set by hand (`put`) rather than placed by a relation (the plan's own roles, walls and dressings aside).
- **A holder holds what the plan puts in or on it** (`held`, 2099 playtest 12-01: the flat's bucket "under wash
  stand" on the floor beside it): the relations come from score/review/holders over the kept plan and reading
  (`--plans`), never a copy; a place with no reading kept has none, one with a reading and no kept plan fails.
- **Where no one may go is one definition** (plan_fit.keep_out): `outside the plan` judges by the same boxes the plan's
  take-in (and each `join`) writes as place.json `keep_out`, which the game's suite 2 (`no_go`) reads.
- Test: `test_a_place_passes_suite_one_only_with_every_check_run_and_clean.py` (one function, a row a check; small
  laid places, no Blender, no library).
- **A backdrop is drawn in the game** (2099 only keeps the player off it): `backdrop` fails one standing inside a
  seated neighbour's solid (the square's terraces in the stairwell and the street's west row, 12-01). A place lays
  only what its plan names; a stand-in where its area seats a neighbour is not laid, never hidden behind `backdrop`.
