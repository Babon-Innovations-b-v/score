# score/stages/place_build/relation/

Placing by relation (#248, PRD #243; owner 2026-11-30: pieces placed by relations from the plan, never raw
coordinates). The batch step `place` (`__init__.py`'s docstring has every relation and how its pose is found).

- **One relation logic.** The plan side's words and measures are score/review/holders' (FACES, EYE_MOUNT,
  PIECE_GAP, side_toward, inside; its relation kinds are accepted as aliases, HOLDERS_KINDS); the laying side's are
  ready's (placed_on, mounted, penetration_faults) and plan_fit's (yaw_to, runs). Never write a second one here:
  extend the module that owns the measure.
- **Refuse, never guess.** A relation that cannot be met (no target, off its support, sticks out, too wide, collides)
  raises place_build.Refused naming why, and the piece it laid is taken out again.
- **A pipe run between two objects** (`pipe ... ends`, place_build.between_ends): its relation is "between", its
  ends' gaps to their objects judged by ready's nearest_to_surface within ready.TOLERANCE.
- **Marks.** `score:relation` ("<relation> <target>", or `put` for a hand pose) and `score:plan_row` on every piece;
  a target naming a plan row finds the object laid for it.
- Test: `test_a_piece_placed_by_relation_lands_where_its_relation_says.py` (boxes from a tiny kit library, no Blender).
