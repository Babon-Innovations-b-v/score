"""One script a place version (#250): the version's whole build from empty, kept with it, so a new version is made by
editing the script and building it again from an empty folder, never by fix rounds on an old folder.

    <folder>/script.json  {"place": <id>, "concept": <address or path>, "plan": <address or path>,
                           "steps": [<batch steps, as place_build.batch takes them>]}

`build(script, out)` starts `out` (empty or absent) from the concept, takes the plan in, runs every step in order as
one batch (all or nothing: a refused step stops the build, naming its number and why, and `out` is removed), and
copies the script in, a concept or plan it named by path pointed at the version's own concept.png and plan.json, so
the version (its folder, or its library entry, which keeps both) builds again from its own script. A path in the
script, its steps' too, is read from the script's own folder; an address is a library entry
(`concept/<id>@<version>`'s picture, a place entry's plan.json). The same script builds the same scene.
"""
import contextlib
import json
import pathlib
import shutil

from score.stages import place_build

SCRIPT = "script.json"
FIELDS = ("place", "concept", "plan", "steps")
# The file a library address names for each field: a concept entry's picture, a place entry's plan.
ENTRY_FILES = {"concept": "concept.png", "plan": "plan.json"}


def script_of(script):
    """The script at `script` read and its shape checked; Refused naming what it lacks."""
    try:
        read = json.loads(pathlib.Path(script).read_text())
    except (OSError, ValueError) as why:
        raise place_build.Refused(f"{script}: no script ({why})") from why
    missing = [field for field in FIELDS if not read.get(field)] if isinstance(read, dict) else list(FIELDS)
    if missing:
        raise place_build.Refused(f"{script}: a script names its {', '.join(missing)}")
    if not isinstance(read["steps"], list):
        raise place_build.Refused(f"{script}: its steps are a list of batch steps")
    return read


def source_file(here, field, given):
    """The file a script's `field` names: `given` as a path from the script's folder `here`, else as a library
    address, its entry's ENTRY_FILES file."""
    path = pathlib.Path(here) / given
    if path.is_file():
        return path.resolve()
    if "/" not in given:
        raise place_build.Refused(f"{field} {given}: neither a file beside the script nor a library address")
    address = place_build.resolved_address(given, place_build.library_root())
    record = place_build.entry_of(address)
    name = ENTRY_FILES[field]
    found = (place_build.library_files.resolve(place_build.library_files.reference(address, name))
             if name in record["files"] else None)
    if found is None:
        raise place_build.Refused(f"{field} {address}: the library holds no {name} of it")
    return pathlib.Path(found)


def kept(script, read, out):
    """The script copied into the version `out`, a concept or plan it named by path pointed at the version's own copy
    (concept.png, plan.json), so the version, in its folder or as its library entry, builds again from itself."""
    own = {field: ENTRY_FILES[field] for field in ENTRY_FILES
           if (script.parent / read[field]).is_file() and read[field] != ENTRY_FILES[field]}
    if not own:
        shutil.copyfile(script, out / SCRIPT)
        return
    (out / SCRIPT).write_text(json.dumps({**read, **own}, indent=1) + "\n")


def build(script, out):
    """The place version `script` describes built from empty in `out` (empty or absent); {place, folder, steps}.
    Refused when `out` holds anything, or naming the step that refused, `out` then removed."""
    script = pathlib.Path(script).resolve()
    out = pathlib.Path(out).resolve()
    if out.exists() and any(out.iterdir()):
        raise place_build.Refused(f"{out}: not empty; a version is built from an empty folder")
    read = script_of(script)
    here = script.parent
    try:
        place_build.start(out, read["place"], source_file(here, "concept", read["concept"]))
        try:
            place_build.plan(out, source_file(here, "plan", read["plan"]))
        except place_build.Refused as why:
            raise place_build.Refused(f"plan: {why}") from why
        with contextlib.chdir(here):
            place_build.batch(out, read["steps"])
    except BaseException:
        shutil.rmtree(out, ignore_errors=True)
        raise
    kept(script, read, out)
    return {"place": read["place"], "folder": str(out), "steps": len(read["steps"])}
