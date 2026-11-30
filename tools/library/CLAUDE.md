# tools/library/

The one way a tool reaches the bytes of a made model or a sound an environment's records name: the creator's library,
score_lib (#22). `library_files.py` is the way in (its docstring has the names and the settings).

- **A record names a library reference** (`<kind>/<id>@<version>/<file in the entry>`), or a file kept in git by its
  path from the repository's root (`data/...`). Never a path into another repository or an engine (a Godot resource
  path, the game's checkout): `test_every_record_name_resolves_or_is_a_gap.py` fails on one.
- **What the library does not hold is a gap**, never a crash: `resolve` gives None, the caller leaves the thing out
  and says so once (`say_gap`), and the remake fills it (#19). An old release name (`models/...`, `sound/...`) in a
  record is such a gap. A library that is configured but cannot fetch, or hands back other bytes, is an error.
- **score never imports the library's code.** It runs the library's own command (`score-lib fetch <address> --file
  <file>`) and reads its entry records only for the sha256 it checks every file against.
- **A file a tool makes** (route.py install, the sound tools) goes to `made_folder()`; `score-lib take-in` (the
  library's) takes it in, and the records then name its reference. Nothing here writes to the library.
- **Pixal3D's takes live in the library too** (`pixal_takes.py`, 2026-10-28: work/pixal held the only copy): a take
  is one `take` entry, every file under its work/pixal name (models, record, `.svviews` close-up and camera);
  `taken_in` commits and pushes takes through `score-lib take-in --save`, `read_back` fetches them again and compares
  size and sha256, `take_back` puts a missing take back. It is in `_code.FRAMEWORK`: it never changes a take's bytes.
- **A take-in runs the code of the root it saves into** (`pixal_takes.rooted_command`, SCORE #243): every score
  worktree's library root is a detached worktree of its own while SCORE_LIB_COMMAND defaults to the main checkout's
  `.venv/bin/score-lib`, whose older code refused to save on no branch; so that environment's python runs the root's
  `src/score_lib` instead. Every place_build take-in (maker, hardware, suite) goes through `library_command`.
- **The library's store is its public Hugging Face copy** (#141; owner 2026-11-19: "agree and retire, we use the same
  lib as everyone else"): `blob_store` names it (HUB_REPO) when no store is set, read with no key; a take-in
  (`write=True`) gets its write token from the scaleway secret `hf-write-token`, in the command's environment only. The bucket the library was copied from was retired on 2026-11-22.
- **The file cache is capped** (`library_cache.py`, CACHE_GB 20, SCORE_LIB_CACHE_GB; 2026-11-24: 59 GB here and 41 GB
  in this PC's run home, no cap): after this PC's push and at the end of a prop benchmark run, the least recently read
  files go until the rest fits, each only once its bytes hash to its entry's sha256 and the public copy answers a HEAD
  for that blob with its size and sha256; never one read in the last RECENT_SECONDS, one of a withdrawn entry, or one
  linked elsewhere. Each is written to `cache/library-evicted.jsonl`, which this PC's pull names so the door does not
  send it again; a resolve fetches it back. By hand: `PROPS_HOME=<home> .venv/bin/python tools/library/library_cache.py
  cap [GB]`. A module of its own: library_files.py is in every library-reading stage's code version.
