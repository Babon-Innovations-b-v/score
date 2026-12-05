# tools/characters/generated/judge/

The people round's judge (#223; the people plateau report's rank 1): every round's renders beside the photo and the
best earlier round at one scale and framing, and a DreamSim distance from the photo per region (the whole person,
each garment, the face, eyes and hair), red where the new round moved away from the photo by more than the region's
own noise. Free, on this PC's processor. `__init__.py`'s docstring has the steps.

- **The photo is the reference, never the last round alone.** A region is red against the best earlier round only
  past its noise; the sheets (`<out>/sheets/<region>.png`, photo, best, new at full size) are what the owner judges
  by, the numbers only point at where to look.
- **The noise is measured, not set.** `noise` scores renders of one unchanged scene (its first render and two drawn
  again on this PC's card with Cycles seeds 0 and 1); its spread per region and mask kind is the floor. Remeasure it
  when the render route, its light or the photo set changes.
- **One mask for best and new.** A region is cut by the photo's mask, united with the renders' own mask passes only
  when both renders have them (`region_mask`); a round against a route without mask passes is judged by the photo's
  alone, and its noise read under that kind.
- **Laid by the photo's own subject.** The whole person is laid on a render by colour (the photo's person against
  the render's backdrop strips), each garment then near that place by its own colours, a head pupil on pupil
  (MediaPipe's irises off photo and render alike, `marks.py`). Look at the sheet before trusting a number: a crop
  laid off its garment scores the misplacement, not the garment.
- **The light needs no balls**: both routes draw under the score_lib sky with an incident meter's exposure and white
  balance (`../../whole/render.place`, `meter.py`); `judge.LIGHT` goes into every record.
- **DreamSim stays out of the repo's environment**: `distance.py` runs under `uv run --no-project` (torch 2.11,
  dreamsim 0.2.1, the DINOv2 ViT-B/14 backbone: MIT heads, Apache-2.0 weights; its default ensemble's CLIP and
  OpenCLIP weights are not used), the weights in `~/.cache/score/dreamsim` under a 2 GB cap.
- Run: `python -m tools.characters.generated.judge noise <person.json> <out> <renders>...` (some 3 minutes for three
  renders), then `python -m tools.characters.generated.judge round <person.json> <best renders> <new renders>
  <noise.json> <out>` (about a minute); <person.json> as `__main__.py`'s docstring. Test:
  `test_a_region_turns_red_only_past_the_renders_own_noise.py`, a row per step on small made pictures, under 2 s.
