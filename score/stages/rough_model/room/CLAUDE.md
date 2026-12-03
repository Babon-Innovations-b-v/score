# score/stages/rough_model/room/

The rough room (CONTEXT.md "rough model", 2099 #270, owner 2026-12-03): an inside place's rough model measured from a
view set of its locked concept, never shipped and never laid. Its shell in metres is what the place's plan is drawn
to (the wall line by height, the floor and ceiling against the eye, wide and deep).

- **The view set is drawn by the concept review, never here** (`score/review/concepts.py`, a view draw: `view` and
  `from` in the request, one Nano Banana Pro call each under the owner's spend yes, its yaw, pitch and lens kept in
  its record under `concepts/<place>/views/`). Every view turns round one eye in the first sent draw's frame: yaw
  degrees to the right, pitch degrees up, fov across the picture. A set: a level ring, 45-degree rows up and down, a
  floor view.
- **Metric depth by DA3METRIC-LARGE only** (`depth.py`, Apache-2.0). DA3-GIANT, DA3-LARGE and the Nested models are
  CC BY-NC 4.0 and never used (the owner on 2099 #270). It runs in its own environment on this PC's card
  (`{PROPS_HOME}/envs/da3`, through tools/props/card.py), free; never in the framework's Python.
- **Fused by the recorded turns alone**, never by poses a model guesses (2099 #270: DA3-BASE given no turns got the
  behind view wrong). A generated view's metric scale is its own, so each view gets one gain against the views
  placed before it; the anchor (the first) and the `--hold` views keep theirs: the locked pictures whose metres a
  known size holds.
- **Scaled by one known size, checked by another** (the capsule: the seat's 0.5 m in front3, the hatch door's 0.52 m
  in behind3 and in the aligned ring_b). The checks are reported, never a threshold made up; the views' disagreement
  before and after their gains is reported too (a generated set is not one room).
- Run: `$PROPS_HOME/envs/da3/bin/python score/stages/rough_model/room/depth.py <set>` then `python -m
  score.stages.rough_model.room <set> --known ... --check ... --hold ...` (`__main__.py`'s docstring). Test:
  `test_a_rough_room_is_fused_by_its_turns_and_sized_by_one_known_size.py` (a drum drawn exactly, no model).
