# tools/casevideo/

Level 1's cases (`tools/cloud/level1/caseset`: synthetic SOMA bodies playing Kimodo clips) filmed as a phone films,
so a monocular video-to-SOMA estimator (GEM-X, `tools/cloud/gemx`) can be run on them and its output read against the
exact angles each case was made from. `_case.py` is the NumPy half (skin, timeline, look, cameras), `render_case.py`
the Blender script, `cloud.py` the whole set on rented cards. Their docstrings are the contract.

- **The skin is SOMA's.** Linear blend skinning of the targets' LOD-low mesh, each vertex its joints' moves
  (world @ inv(bind)) weighted; the rig joints not in the person's segments carry no weight (MOTOR's
  motor/landmarks `posed`). Never a second skinning, a smoothing of the motion or a retarget: the video shows exactly
  the targets.
- **The video is LabValidation's shape**: 720 x 1280 upright, 43.0 degrees across (the lab's calibration), 30 Hz,
  H.264 yuv420p in MP4 through Blender's own FFmpeg (the rented machines have no ffmpeg binary). A clip at another rate
  is sampled at 30 Hz, the skin blended between its two clip frames; each view's JSON names every video frame's clip
  frame and time.
- **Every vertex of every frame is in the picture** by `MARGIN`, from a static camera at its view's angle from the
  clip's heading, its height drawn in `HEIGHTS`, as close as that allows. A clip no distance frames raises; it is
  never cropped.
- **Cameras in OpenCV axes**, world-from-camera, in the case's own world (metres, +Y up), beside the video
  (`<view>.json`); fx, fy, cx, cy in pixels. GEM-X can be given the true field of view; the record is the truth, the
  render follows it.
- **Everything in the picture is made here**: procedural Principled materials, a floor, four walls, an overhead panel,
  a key light and the sky. No SMPL, SKEL, BEDLAM or any noncommercial asset, no downloaded texture, no model. This is
  a test film, not a place: the library rule does not reach it.
- **The look is the case's name**: its crc32 seeds the skin tone, the garments (split by skin weight: top, trousers,
  shoes, short or long), the hair, the floor, the walls, the lights and the views' side and heights. The same case is
  filmed the same everywhere.
- **No angle method here.** This folder films; it fits, calibrates and regresses nothing (`tools/labval/CLAUDE.md`).
- **Paid.** `cloud.py` rents cards through blender_cloud.py only inside a cleared run; `--dry-run` prices it
  (`--planned` before the run folder is laid). Its minutes are estimates (`FRAME_SECONDS`, `JOB_MINUTES`) until a
  batch's done.json files measured them. On this PC a proof runs through `tools/blender/session.py batch --version
  5.2.2` (the machine lock), a few frames (`--frames`), never the set.
- Test: `test_every_case_is_filmed_whole_on_its_30_hz_frames_from_cameras_its_record_names.py` (nothing rendered or
  rented).
