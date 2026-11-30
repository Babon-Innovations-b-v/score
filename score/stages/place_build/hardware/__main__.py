"""python -m score.stages.place_build.hardware build <kind> <entry> --size W,D,T --out <folder> --words W --material M
[--option key=json ...] [--picture close-up.png] [--take-in]: one product built (hardware.made) and, with
--take-in, committed to score_lib as the draft `model/<entry>`; one summary line, the record in <out>/<entry>.json.
python -m score.stages.place_build.hardware take-in <work> <out folder>=<title> ...: products built before (each
folder named for its entry) committed to score_lib in one take-in; one line of their addresses.
python -m score.stages.place_build.hardware decals <out> <entry>=<words> ... [--cap M] [--take-in]: stencil decals
(cockpit.decal_listed: Jost, white ink) drawn under <out>, with --take-in committed as draft `surface/<entry>`.
python -m score.stages.place_build.hardware code <rows.json> <work> [--take-in] [--jobs N]: code-built pieces
(code.py: a kit piece, blocks or a dome, each row {source, piece, entry, sizes, role, words, material, title}) made
under <work>/<entry> side by side, with --take-in committed in one take-in as draft `model/<entry>`; a row whose
parameters the library already holds (code.kept) is its entry, made again never; one line of their addresses."""
import argparse
import json
import pathlib
import sys

from score.stages.place_build import hardware
from score.stages.place_build.hardware import cockpit, code


def options_of(pairs):
    """{key: value} of `key=json` pairs (a bare word kept as text)."""
    found = {}
    for pair in pairs or []:
        key, _, value = pair.partition("=")
        try:
            found[key] = json.loads(value)
        except json.JSONDecodeError:
            found[key] = value
    return found


def code_row(row, work):
    """One row of `code` made under <work>/<entry>; (entry, record, title, folder)."""
    folder = work / row["entry"]
    record = code.made(row["source"], row["piece"], row.get("sizes") or {}, row["role"], folder, row["entry"],
                       row["words"], row["material"])
    return row["entry"], record, row["title"], folder


def code_made(rows, work, take_in, jobs):
    """The rows' pieces made side by side (`jobs` at once), those whose parameters the library holds kept; with
    `take_in` the made ones committed in one take-in. {entry: address (None untaken), ...} and the counts."""
    import concurrent.futures
    held = {row["entry"]: code.kept(row["entry"], code.key(row["source"], row["piece"], row.get("sizes") or {},
                                                          row["role"])) for row in rows}
    asked = [row for row in rows if held[row["entry"]] is None]
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, jobs)) as pool:
        items = list(pool.map(code_row, asked, [work] * len(asked)))
    made = dict(zip([item[0] for item in items], code.taken_in(items, work) if take_in and items else
                    [None] * len(items)))
    return {"addresses": {row["entry"]: held[row["entry"]] or made[row["entry"]] for row in rows},
            "made": len(items), "kept": len(rows) - len(asked)}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m score.stages.place_build.hardware")
    steps = parser.add_subparsers(dest="step", required=True)
    build = steps.add_parser("build")
    build.add_argument("kind", choices=sorted(hardware.KINDS))
    build.add_argument("entry")
    build.add_argument("--size", required=True)
    build.add_argument("--out", required=True)
    build.add_argument("--words", required=True)
    build.add_argument("--material", required=True)
    build.add_argument("--option", action="append")
    build.add_argument("--picture")
    build.add_argument("--title")
    build.add_argument("--take-in", action="store_true")
    taking = steps.add_parser("take-in")
    taking.add_argument("work")
    taking.add_argument("made", nargs="+")
    drawing = steps.add_parser("decals")
    drawing.add_argument("out")
    drawing.add_argument("words", nargs="+")
    drawing.add_argument("--cap", type=float, default=0.004)
    drawing.add_argument("--take-in", action="store_true")
    coding = steps.add_parser("code")
    coding.add_argument("rows")
    coding.add_argument("work")
    coding.add_argument("--take-in", action="store_true")
    coding.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args(argv)
    if args.step == "code":
        print(json.dumps(code_made(json.loads(pathlib.Path(args.rows).read_text()), pathlib.Path(args.work),
                                   args.take_in, args.jobs)))
        return 0
    if args.step == "decals":
        rows = [(pair.partition("=")[0], pair.partition("=")[2].replace("|", "\n"), args.cap) for pair in args.words]
        out = pathlib.Path(args.out)
        if not args.take_in:
            listed = cockpit.decals_listing(rows, out, "0" * 40)
            print(json.dumps({"drawn": len(listed["entries"]), "out": str(out)}))
            return 0
        addresses = hardware.committed(lambda commit: cockpit.decals_listing(rows, out, commit),
                                       [f"surface/{entry}" for entry, _, _ in rows], out)
        print(json.dumps({"addresses": addresses}))
        return 0
    if args.step == "take-in":
        items = []
        for pair in args.made:
            folder, _, title = pair.partition("=")
            folder = pathlib.Path(folder)
            items.append((folder.name, json.loads((folder / f"{folder.name}.json").read_text()), title, folder))
        print(json.dumps({"addresses": hardware.taken_in(items, args.work)}))
        return 0
    size = [float(side) for side in args.size.split(",")]
    record = hardware.made(args.kind, size, args.out, args.entry, args.words, args.material, args.picture,
                           options_of(args.option))
    address = None
    if args.take_in:
        title = args.title or f"{args.words[:1].upper()}{args.words[1:]} (built, {args.entry.split('.')[-1]})"
        address = hardware.taken_in([(args.entry, record, title, args.out)], args.out)[0]
    print(json.dumps({"entry": args.entry, "address": address, "size_m": record["size_m"], "parts": record["parts"],
                      "mass_kg": record["physics"]["mass_kg"], "faces": record["faces"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
