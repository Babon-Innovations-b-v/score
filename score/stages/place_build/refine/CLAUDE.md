# score/stages/place_build/refine/

place_build's `refine` (#249, PRD #243; the owner's 11-30 playtest: the rocket not clean, the cockpit not yet the
quality wanted): a bounded loop that brings one laid object, or a place's most faulted objects, closer to its concept.
`__init__.py`'s docstring has the presets, the changes and the stops.

- **A round keeps its change only when its score rises** and the shape and finish checks (shapes/, finished/) find no
  more faults; otherwise scene.usda and place.json are put back as they were. A change cut short is put back too.
- **It always stops**: a preset's round limit, a plateau (PLATEAU rounds running not kept), the top score, or nothing
  left to change. Never raise a limit to get past a plateau: a plateau's shared cause is found and fixed at its source.
- **Free only**: it sets SCORE_FREE_ONLY=1 and SCORE_CLOUD=local; a remake is `make` on this PC's card through the card
  queue, the judge Claude on the subscription (EUR 0, cached by the body's hash, so the same pictures get the same
  score), its views rendered through the card queue. Run a real refinement detached (tools/cloud/detached.py).
- **A remake takes a new seed** (generate.seeds_for(round)[0]) and a new entry `<object>_r<round>`, so a round put
  back leaves the model it replaced untouched in the library and the place's assets.
- **A kept change goes into the version's script.json** (`scripted`: a remake's address on the step laying the
  object, a refinish as its own step), so the script still builds what refine kept; rebuild from it before the suite.
- **The judge's views are fixed** once per object (refine.json `views`), so rounds are compared on the same cameras.
- Test: `test_a_refinement_keeps_only_a_rising_score_and_always_stops.py` (stub tools over a scene file).
