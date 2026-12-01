"""A woman's shape over SOMA's neutral mean (#223, the clean foundation's body): Anny's female body less its
gender-neutral one, and her bust (Anny's largest cup less its average), all made on SOMA's own mid topology, laid on
SOMA's mean at its height. `body.py` adds it to
the mean before fitting a woman (person.PEOPLE's "sex"), so her fit starts from a woman's chest, waist and hips.

    uv run --no-project -p 3.12 --with anny==0.6.2 --with numpy python -m tools.characters.generated.sex_field \
        <SOMA_neutral.npz> <out.npz>

Why: SOMA_neutral's mean is the SizeUSA scans' mean of both sexes, flat-chested (the bust 0.8 cm over the underbust)
and straight-hipped, and none of its shape directions is a sex: each standard deviation moves the bust under 0.7 cm.
A woman in a puffer or a long coat says almost nothing of the body under it, so her fit came back at that mean, a
man's build (women round 1, 2026-12-01). Anny (NAVER, Apache-2.0; its MakeHuman targets CC0) has a gender phenotype
and ships SOMA's topology ("soma"), so its two bodies differ point for point by sex alone (age, muscle, weight,
height, proportions and cup size all at its defaults). Its gender moves the waist, hips and shoulders but hardly the
bust (9.4 mm of breast over the sternum at its average cup, the male's 10.7; its largest cup 41.7): the bust is its
cup size, written apart, and body.py fits how much of it a woman has. Anny is not one of the repo's dependencies (it
brings torch), so this one reading runs in its own throwaway environment, like marks.py, and writes a small file
body.py reads.

Writes <out.npz>: `field` and `bust` (SOMA's mid points, 3) in SOMA's frame and metres (y up, z front), and `rms_m`,
how far Anny's neutral trunk, legs and head lie from SOMA's mean once laid on it (a topology that is not SOMA's would
lie far off)."""
import pathlib
import sys

import numpy as np

LAID_MOST = 0.03  # m: Anny's neutral trunk must lie this close to SOMA's mean (rms), or the topologies differ
CORE_HALF = 0.2  # m: the trunk, legs and head, SOMA's mean points this near its middle across (the arms out at their
# own angle: Anny's rest arms hang lower than SOMA's, so laid on every point its neutral body stood 5.1 cm off)


def laid_on(source, target):
    """The similarity (scale, rotation, shift) laying `source` points on `target` (Umeyama, least squares)."""
    source_middle, target_middle = source.mean(0), target.mean(0)
    covariance = (target - target_middle).T @ (source - source_middle) / len(source)
    left, singular, right = np.linalg.svd(covariance)
    sign = np.eye(3)
    sign[2, 2] = np.sign(np.linalg.det(left @ right)) or 1.0
    rotation = left @ sign @ right
    scale = float(np.trace(np.diag(singular) @ sign) / (source - source_middle).var(0).sum())
    return scale, rotation, target_middle - scale * rotation @ source_middle


def field_of(changed, neutral, mean):
    """Each `changed` body's shape on SOMA's mean: (changed - neutral) turned and scaled as the neutral body's trunk,
    legs and head (CORE_HALF) lie on `mean`'s; (the fields, the laid neutral's rms off the mean there)."""
    core = np.abs(mean[:, 0] - np.median(mean[:, 0])) < CORE_HALF
    scale, rotation, shift = laid_on(neutral[core], mean[core])
    laid = scale * neutral @ rotation.T + shift
    rms = float(np.sqrt(((laid - mean)[core] ** 2).sum(1).mean()))
    return [scale * (body - neutral) @ rotation.T for body in changed], rms


def anny_bodies():
    """Anny's female, gender-neutral and largest-cup female rest bodies on SOMA's topology, in its own metres and
    frame."""
    import anny
    import torch
    model = anny.create_fullbody_model(topology="soma", all_phenotypes=True)
    bodies = []
    for gender, cup in ((1.0, 0.5), (0.5, 0.5), (1.0, 1.0)):  # Anny's gender runs from male (0) to female (1)
        found = model(phenotype_kwargs={"gender": torch.tensor([gender]), "cupsize": torch.tensor([cup])})
        bodies.append(found["rest_vertices"][0].detach().double().numpy())
    return bodies


def main():
    soma_path, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    mean = np.load(soma_path)["mean"].astype(float) / 100.0
    female, neutral, bust = anny_bodies()
    (field, full), rms = field_of([female, bust], neutral, mean)
    if rms > LAID_MOST:
        raise SystemExit(f"Anny's neutral body lies {rms:.3f} m from SOMA's mean: not SOMA's topology")
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out, field=field.astype(np.float32), bust=(full - field).astype(np.float32), rms_m=rms)
    print(f"sex_field: {out}, laid rms {rms:.4f} m, field most {np.linalg.norm(field, axis=1).max():.4f} m")


if __name__ == "__main__":
    main()
