"""The judge's commands (free, this PC's processor; DreamSim in its own `uv run` environment, `distance.py`):

    python -m tools.characters.generated.judge noise <person.json> <out folder> <renders>...
    python -m tools.characters.generated.judge round <person.json> <best renders> <new renders> <noise.json> <out>

<person.json>: {"photo": the whole-person photo, "cutout": its person cut-out (an unscaled crop of it), "masks":
{garment: its photo mask (the photo's frame)}, "closeup": the head close-up photo}. A renders folder holds the front
(front.png, or the preview's standing_front.png) and the head (close_head.png), each garment's mask pass beside its
picture as <stem>_<garment>_mask.png where drawn. `noise` scores renders of one unchanged scene against the photo and
writes <out>/noise.json (each region's spread, under each mask kind); `round` writes <out>/round.json (region, best, new, noise, verdict)
and <out>/sheets/<region>.png (photo, best, new at full size). Each prints one line; the detail is in the files."""
import json
import os
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

from tools.characters.generated import eyes, judge, labels, mannequin, skin

VIEWS = {"front": ("front.png", "standing_front.png"), "head": ("close_head.png",)}
WHOLE = "full"  # the whole person's region, laid by the person's own place
EYE_HALF = (0.28, 0.14)  # an eye's region: an ellipse this share of the pupils' distance across and up
MARKS_RUN = ["uv", "run", "--no-project", "-p", "3.12", "--with", "mediapipe==1.2.3", "--with", "pillow", "python",
             "-m", "tools.characters.generated.marks"]
GLES_LIBS = pathlib.Path.home() / ".cache/score/gles/root/usr/lib/x86_64-linux-gnu"  # marks.py's libGLESv2, libEGL
CACHE = pathlib.Path.home() / ".cache/score/dreamsim"  # capped by distance.CACHE_CAP_BYTES
DREAMSIM_RUN = ["uv", "run", "--no-project", "-p", "3.11", "--index", "https://download.pytorch.org/whl/cu128",
                "--index-strategy", "unsafe-best-match", "--with", "torch==2.11.0", "--with", "torchvision==0.26.0",
                "--with", "dreamsim==0.2.1", "python", "-I"]


def person_held(spec):
    """The photo's person (0..1, the photo's frame): its cut-out laid where `mannequin.person_in_photo` finds it."""
    crown, _, middle = mannequin.person_in_photo(spec["cutout"], spec["photo"])
    alpha = np.asarray(Image.open(spec["cutout"]).convert("RGBA"))[..., 3] / 255.0
    rows, columns = np.nonzero(alpha > 0.5)
    shape = Image.open(spec["photo"]).size[::-1]
    top, left = int(crown - rows.min()), int(round(middle - columns.mean()))
    held = np.zeros(shape)
    cut = alpha[max(-top, 0):shape[0] - top, max(-left, 0):shape[1] - left]
    held[max(top, 0):max(top, 0) + cut.shape[0], max(left, 0):max(left, 0) + cut.shape[1]] = cut
    return held


def front_photo(spec, work):
    """(photo, held, {region: mask}, None): the whole-person photo, its person, the person whole and each garment
    mask; no pupils (laid by colour alone)."""
    held = person_held(spec)
    regions = {WHOLE: held > 0.5}
    regions.update({name: judge.alpha_of(path) for name, path in spec["masks"].items()})
    return judge.picture_of(spec["photo"]), held, regions, None


def eyes_mask(shape, pupils):
    """Both eyes' regions (bool): an ellipse EYE_HALF of the pupils' distance round each pupil (column, row)."""
    gap = float(np.linalg.norm(pupils[1] - pupils[0]))
    rows, columns = np.indices(shape)
    found = np.zeros(shape, dtype=bool)
    for column, row in pupils:
        found |= ((columns - column) / (EYE_HALF[0] * gap)) ** 2 + ((rows - row) / (EYE_HALF[1] * gap)) ** 2 <= 1.0
    return found


def irises_of(picture, work):
    """The two iris centres (column, row) MediaPipe's Face Landmarker reads off a picture (`marks.py`, in its own
    environment; its JSON kept in `work`)."""
    out = pathlib.Path(work) / f"marks_{abs(hash(str(picture)))}.json"
    environment = dict(os.environ)
    if GLES_LIBS.exists():
        environment["LD_LIBRARY_PATH"] = f"{GLES_LIBS}:{environment.get('LD_LIBRARY_PATH', '')}"
    done = subprocess.run(MARKS_RUN + [str(picture), str(out)], capture_output=True, text=True, env=environment,
                          cwd=pathlib.Path(__file__).parents[4])
    if done.returncode or not out.exists():
        raise RuntimeError(f"marks.py read no face off {picture}:\n{done.stderr[-3000:]}")
    return np.array([eye["iris_centre"] for eye in json.loads(out.read_text())["eyes"]], np.float64)


def head_photo(spec, work):
    """(photo, held, {region: mask}, irises): the close-up, its head (face and hair), the face (`skin.face_mask`),
    both eyes round its pupils (`eyes.photo_pupils`, column and row), the hair (`labels.photo_hair`), and its irises
    as `irises_of` reads them (the same reader as the renders')."""
    photo = judge.picture_of(spec["closeup"])
    shown = photo / 255.0
    pupils = eyes.photo_pupils(shown)
    per_m = float(np.linalg.norm(pupils[1] - pupils[0])) / eyes.PUPIL_DISTANCE_M
    face = skin.face_mask(shown, per_m, pupils) > 0.5
    hair = labels.photo_hair(shown)
    return photo, (face | hair).astype(float), {"face": face, "eyes": eyes_mask(face.shape, pupils), "hair": hair}, \
        irises_of(spec["closeup"], work)


PHOTO_VIEWS = {"front": front_photo, "head": head_photo}


def render_of(folder, view):
    """The view's picture in a renders folder, or None."""
    found = [pathlib.Path(folder) / name for name in VIEWS[view] if (pathlib.Path(folder) / name).exists()]
    return found[0] if found else None


def mask_pass(picture, region):
    """The render's own mask pass for `region` beside `picture` (<stem>_<region>_mask.png), or None."""
    path = picture.with_name(f"{picture.stem}_{region}_mask.png")
    return judge.alpha_of(path) if path.exists() else None


def region_crops(region, photo, photo_mask, drawn, places, crops, passes=True):
    """(mask kind, scale, {n: crop path}) of one region: the photo (n 0) and each drawn render (n its index + 1) laid
    in one frame at the largest render's scale, the region cut square from it, masked for DreamSim
    (<crops>/<region>_<n>.png) and whole for the sheets (<crops>/<region>_<n>_seen.png). Without `passes` the
    renders' mask passes are left out (the photo's mask alone)."""
    scale = max(place[0] for place in places.values())
    shape = (int(photo.shape[0] * scale), int(photo.shape[1] * scale))
    own = [mask_pass(path, region) for _, path, _ in drawn] if passes else []
    own = [None if mask is None else judge.laid(mask, places[index], scale, shape) > 0.5
           for mask, (index, _, _) in zip(own, drawn)]
    mask, which = judge.region_mask(judge.laid(photo_mask, (1.0, 0.0, 0.0), scale, shape) > 0.5, own)
    box = judge.square_box(mask, shape)
    cut = judge.cropped(mask.astype(np.uint8) * 255, box, fill=0) > 0
    pictures = {0: ((1.0, 0.0, 0.0), photo)}
    pictures.update({index + 1: (places[index], render) for index, _, render in drawn})
    paths = {}
    for key, (place, picture) in pictures.items():
        whole = judge.laid(picture, place, scale, shape, fill=judge.MASK_GREY)
        seen = judge.cropped(np.clip(whole, 0, 255).astype(np.uint8), box)
        Image.fromarray(seen).save(crops / f"{region}_{key}_seen.png")
        Image.fromarray(judge.masked(seen, cut)).save(crops / f"{region}_{key}.png")
        paths[key] = str(crops / f"{region}_{key}.png")
    return which, scale, paths


def view_crops(view, spec, folders, crops, passes=True):
    """{region: {view, mask, scale, photo, renders: {folder: crop or None}}} for one view: each render laid on the
    photo (the person by `judge.aligned`, each garment then by `judge.region_aligned`; a head pupil on pupil,
    `judge.pupil_place`), each region cut by `region_crops`."""
    photo, held, regions, pupils = PHOTO_VIEWS[view](spec, crops)
    pictures = [render_of(folder, view) for folder in folders]
    drawn = [(index, path, judge.picture_of(path)) for index, path in enumerate(pictures) if path is not None]
    if not drawn:
        return {}
    if pupils is not None:
        places = {index: judge.pupil_place(pupils, irises_of(path, crops)) for index, path, _ in drawn}
    else:
        places = {index: judge.aligned(photo, held, render) for index, _, render in drawn}
    found = {}
    for region, photo_mask in regions.items():
        own_places = places if pupils is not None or region == WHOLE else \
            {index: judge.region_aligned(photo, photo_mask, held > 0.5, render, places[index])
             for index, _, render in drawn}
        which, scale, paths = region_crops(region, photo, photo_mask, drawn, own_places, crops, passes)
        found[region] = {"view": view, "mask": which, "scale": round(scale, 4), "photo": paths[0],
                         "places": {str(folders[index]): [round(value, 3) for value in own_places[index]]
                                    for index in own_places},
                         "renders": {str(folders[index]): paths[index + 1] if index in places else None
                                     for index in range(len(folders))}}
    return found


def all_crops(spec, folders, crops, passes=True):
    """`view_crops` over every view, the crops folder made."""
    crops.mkdir(parents=True, exist_ok=True)
    found = {}
    for view in VIEWS:
        found.update(view_crops(view, spec, folders, crops, passes))
    return found


def dreamsim_distances(pairs, work):
    """DreamSim's distance for each [a, b] pair, run by distance.py in its own environment."""
    if not pairs:
        return []
    pairs_path, out_path = work / "pairs.json", work / "distances.json"
    pairs_path.write_text(json.dumps(pairs))
    script = pathlib.Path(__file__).with_name("distance.py")
    done = subprocess.run(DREAMSIM_RUN + [str(script), str(pairs_path), str(out_path), str(CACHE)],
                          capture_output=True, text=True, cwd=work)
    if done.returncode:
        raise RuntimeError(f"distance.py failed:\n{done.stderr[-3000:]}")
    return json.loads(out_path.read_text())


def scored(regions):
    """{region: {folder: distance or None}}: every drawn crop's DreamSim distance from the photo's."""
    keys = [(region, folder) for region, entry in regions.items() for folder, path in entry["renders"].items()
            if path is not None]
    work = pathlib.Path(next(iter(regions.values()))["photo"]).parent
    found = dreamsim_distances([[regions[region]["photo"], regions[region]["renders"][folder]]
                                for region, folder in keys], work)
    out = {region: {folder: None for folder in entry["renders"]} for region, entry in regions.items()}
    for (region, folder), distance in zip(keys, found):
        out[region][folder] = round(float(distance), 5)
    return out


def noise_command(arguments):
    """`noise <person.json> <out> <renders>...`: each region's distances over renders of one scene and their spread,
    under each mask kind a round may judge it by (the photo's mask with the renders' passes, and the photo's alone:
    a round whose renders lack a pass is judged by the photo's)."""
    spec, out, folders = json.loads(pathlib.Path(arguments[0]).read_text()), pathlib.Path(arguments[1]), arguments[2:]
    found = {"renders": folders, "light": judge.LIGHT, "regions": {}}
    for passes in (True, False):
        regions = all_crops(spec, folders, out / ("crops" if passes else "crops_photo"), passes)
        for region, by_folder in scored(regions).items():
            drawn = [value for value in by_folder.values() if value is not None]
            found["regions"].setdefault(region, {"view": regions[region]["view"]})[regions[region]["mask"]] = {
                "distances": by_folder, "noise": round(judge.noise_of(drawn), 5) if len(drawn) > 1 else None}
    judge.record(out / "noise.json", found)
    print(f"judge noise: {len(found['regions'])} regions over {len(folders)} renders; {out / 'noise.json'}")


def sheets_written(regions, distances, verdicts, best, new, out):
    """<out>/sheets/<region>.png: the photo, best and new crops side by side at full size."""
    folder = out / "sheets"
    folder.mkdir(parents=True, exist_ok=True)
    for region, entry in regions.items():
        crops = pathlib.Path(entry["photo"]).parent
        panels = [np.asarray(Image.open(crops / f"{region}_{key}_seen.png")) for key in (0, 1, 2)
                  if (crops / f"{region}_{key}_seen.png").exists()]
        labels_shown = ["photo"] + [f"{name} {distances[region][folder]}" for name, folder in
                                    (("best", best), ("new", new)) if distances[region][folder] is not None]
        title = f"{region} ({entry['view']}, mask {entry['mask']}): {verdicts[region]}"
        judge.sheet(panels, labels_shown, title).save(folder / f"{region}.png")
    return folder


def round_command(arguments):
    """`round <person.json> <best> <new> <noise.json> <out>`: each region's distance from the photo for best and
    new, its noise and verdict, and the sheets."""
    spec = json.loads(pathlib.Path(arguments[0]).read_text())
    best, new, noise, out = arguments[1], arguments[2], json.loads(pathlib.Path(arguments[3]).read_text()), \
        pathlib.Path(arguments[4])
    regions = all_crops(spec, [best, new], out / "crops")
    distances = scored(regions)
    rows, verdicts = [], {}
    for region, by_folder in distances.items():
        floor = noise["regions"].get(region, {}).get(regions[region]["mask"], {}).get("noise")
        verdicts[region] = "no noise measured" if floor is None else \
            judge.verdict(by_folder[best], by_folder[new], floor)
        rows.append({"region": region, "view": regions[region]["view"], "mask": regions[region]["mask"],
                     "best": by_folder[best], "new": by_folder[new], "noise": floor,
                     "delta": None if None in (by_folder[best], by_folder[new]) else
                     round(by_folder[new] - by_folder[best], 5), "verdict": verdicts[region]})
    sheets = sheets_written(regions, distances, verdicts, best, new, out)
    judge.record(out / "round.json", {"best": best, "new": new, "noise": arguments[3], "light": judge.LIGHT,
                                      "measure": "DreamSim dinov2_vitb14 distance from the photo", "regions": rows,
                                      "sheets": str(sheets)})
    counts = {kind: sum(row["verdict"] == kind for row in rows) for kind in ("red", "green", "same")}
    print(f"judge round: {counts['red']} red, {counts['green']} green, {counts['same']} same of {len(rows)} regions; "
          f"{out / 'round.json'}")


def main():
    commands = {"noise": noise_command, "round": round_command}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    os.nice(10)
    commands[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    main()
