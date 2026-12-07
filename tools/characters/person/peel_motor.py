"""The peel's MOTOR layer on a card pod (BREATH, #254): MOTOR run on the walk's job (`peel.py made`), then MOTOR's own
prepare step (paper/motor/figures/teaser/prepare.py: the bones, muscle paths, activations and SOMA skin of the asked
frames, from the run's saved results only) for the film's frames.

    newton-run peel_motor.py <MOTOR source> <job folder> <frames.json> <clip.npz>

<MOTOR source> is a `git archive` of a MOTOR commit (its motor/, vendor/ and paper/motor/figures/), run in the
newton-mj4 image's Python, which holds MOTOR's pins. The job folder is named as the job's person (prepare.py reads
<folder>/<name>.xml, written by the run beside out.json). Last line PEEL MOTOR DONE.
"""
import importlib.util
import json
import pathlib
import sys


def main():
    source, folder, frames, clip = (pathlib.Path(argument) for argument in sys.argv[1:5])
    sys.path.insert(0, str(source))
    from motor import run
    run.run(folder / "job.json", folder / "out.json")
    spec = importlib.util.spec_from_file_location("prepare", source / "paper/motor/figures/teaser/prepare.py")
    prepare = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prepare)
    prepare.main(folder, clip, json.loads(frames.read_text()))
    print("PEEL MOTOR DONE", flush=True)


if __name__ == "__main__":
    main()
