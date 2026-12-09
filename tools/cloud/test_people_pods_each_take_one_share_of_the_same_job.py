"""tools/cloud/people_cloud.py: a people render or cloth spec becomes one cluster job a pod, each with the same command,
inputs and outputs and its own SCORE_SHARE, and the shares cover every item exactly once; after the run every expected
output not here is named, and a spec expecting nothing is refused.

Breaks (each applied once, seen red, reverted), in people_cloud.py: every pod given share "0/n" (items rendered n
times, others never); the script's folder left out of the inputs (its sibling imports missing up there); the newton
engine run in Blender's command (no newton-run); the kernel cache dropped from Blender's pods (a cold OptiX compile a
pod); `missing` returning [] (a short return reported as done, the run of 2026-11-30 that was blamed for it); `resume`
bringing back no job's outputs (a finished run whose runner died, 2026-11-30, left short with its frames in the store);
a spec's `share` ignored (a rerun of one timed-out share renders every item again, or its pods miss some of it,
2026-12-01); a python step's repo paths left out of its job (the module not found up there), or its HOME left the
pod's (SOMA and the face model's caches, sent at this PC's home, not found); a render or cloth pod held to the L4
alone (no L40S when the L4s are sold out, 2026-12-01), or a python step sent to a card (numpy alone, it held one of the
quota's cards while the card pools were out of stock); a spec's `image` ignored (a newton run sent to the newton
image when it names newton-mj4, 2026-12-01), or a newton spec naming none sent to the newton image (Newton 1.7) and
not newton-mj4; a newton or blender spec's own memory and cpu dropped from its job (the co-drape's card pod held to
the 20 GiB default and OOMKilled after its lay, 2026-12-02, #223); a pod asking more cores or memory than any node of
its classes holds let through (`refuse_unplaceable` dropped from `jobs_of`: the python step asking cpu 8 of the L4
and L40S, 7.8 cores a node, sat Pending for hours, 2026-12-02); a python step's job left reserving a card (no
`cards` 0: a bind's numpy pods on the card nodes held one card each, one pod a node, #223 garm84).
"""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import people_cloud  # noqa: E402
import cluster_jobs  # noqa: E402  (people_cloud put the door's folder on the path)


class FinishedRun:
    """The door's runtime helper over a run whose jobs `done` finished: each done job's fetch writes its share's frame
    (film/00<job>.png) into the folder its output comes back to."""

    def __init__(self, done):
        self.done = done

    def cloud_store(self):
        return None

    def output_key(self, run, job, name):
        return f"runs/{run}/{job}/out/{name}"

    def state(self, store, run, job):
        return "done" if job in self.done else "failed"

    def failures(self, store, run, job):
        return []

    def fetch_outputs(self, store, run, job, destinations):
        for local in destinations.values():
            (pathlib.Path(local) / "film").mkdir(parents=True, exist_ok=True)
            (pathlib.Path(local) / "film" / f"00{job}.png").write_bytes(b"made")


@pytest.mark.parametrize("engine, pods, share, first_word, kernels, expect, made, resumed, pod", [
    ("blender", 4, None, "/opt/blender/blender", True, ["out/a.png", "out/film/000.png", "out/film/001.png"],
     ["out/film/000.png"], None, None),
    ("newton", 1, None, "newton-run", False, ["out/cloth.npz"], ["out/cloth.npz"], None, None),
    ("newton", 1, None, "newton-run", False, ["out/cloth.npz"], ["out/cloth.npz"], None,
     {"memory": "80Gi", "cpu": "6"}),
    ("python", 1, None, "/opt/score/env/bin/python", False, ["out/body.npz"], [], None, {"memory": "16Gi", "cpu": "8"}),
    ("python", 1, None, "/opt/score/env/bin/python", False, ["out/body.npz"], ["out/body.npz"], None, None),
    ("blender", 2, None, "/opt/blender/blender", True, [], [], None, None),
    ("blender", 3, None, "/opt/blender/blender", True, ["out/film/000.png", "out/film/001.png", "out/film/002.png"],
     [], ["0", "2"], None),
    ("blender", 3, "6/10", "/opt/blender/blender", True, ["out/film/006.png", "out/film/016.png"],
     ["out/film/016.png"], None, None),
])
def test_people_pods_each_take_one_share_of_the_same_job(tmp_path, monkeypatch, engine, pods, share, first_word,
                                                         kernels, expect, made, resumed, pod):
    script = tmp_path / "scripts" / "render.py"
    script.parent.mkdir()
    script.write_text("")
    named = {"module": "tools.characters.generated.body", "code": ["tools/characters"]} if engine == "python" else {
        "script": str(script)}
    spec = {"engine": engine, **named, "args": ["/in/frames.npz", "/out"], "inputs": ["/in/frames.npz"],
            "outputs": ["/out"], "pods": pods, "minutes": 12, **({"share": share} if share else {}), **(pod or {})}
    if pod and pod["cpu"] == "8":
        with pytest.raises(SystemExit, match="cpu 8 .* 7.8 cores"):
            people_cloud.jobs_of(spec)
        return
    jobs = people_cloud.jobs_of(spec)
    assert len(jobs) == pods
    assert {tuple(job["command"]) for job in jobs} == {tuple(jobs[0]["command"])}
    assert jobs[0]["command"][0] == first_word and (named.get("module") or str(script)) in jobs[0]["command"]
    sent = [] if engine == "python" else [str(script.parent)]
    assert all(job["inputs"] == [*sent, "/in/frames.npz"] and job["outputs"] == ["/out"] for job in jobs)
    assert all(job["code"] == named.get("code", []) and (job["env"].get("HOME") == str(pathlib.Path.home())) == (
        engine == "python") and (job.get("cards") == 0) == (engine == "python") for job in jobs)
    assert all(("kernel_cache" in job) == kernels for job in jobs)
    asked = pod or (people_cloud.PYTHON_POD if engine == "python" else cluster_jobs.submitter.manifests.REQUESTS["gpu"])
    assert all(cluster_jobs.submitter.manifests.resources(job, 1)["requests"] == {**asked, "nvidia.com/gpu": "1"}
               for job in jobs)
    classes = people_cloud.classes_of(spec)
    assert classes == ["gpu-24gb", "gpu-48gb"]
    assert people_cloud.image_of(spec) == people_cloud.ENGINES[engine]
    assert people_cloud.image_of({**spec, "image": "newton-mj4"}) == "newton-mj4"
    assert people_cloud.image_of({"engine": "newton"}) == "newton-mj4"
    assert cluster_jobs.one_kind(classes) == classes and people_cloud.classes_of({**spec, "classes": ["x"]}) == ["x"]
    owners = [[share for share in (job["env"]["SCORE_SHARE"] for job in jobs) if people_cloud.in_share(item, share)]
              for item in range(105)]
    assert all(len(owner) == people_cloud.in_share(item, share or "0/1") for item, owner in enumerate(owners))
    for name in made:
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_bytes(b"made")
    spec["expect"] = [str(tmp_path / name) for name in expect]
    if resumed is not None:
        monkeypatch.setattr(cluster_jobs.submitter, "runtime", lambda: FinishedRun(resumed))
        spec["outputs"] = [str(tmp_path / "out")]
        failed, run_name, _ = people_cloud.resume(spec, "people-blender-1")
        assert run_name == "people-blender-1" and failed == [job for job in range(pods) if str(job) not in resumed]
        made = [f"out/film/00{job}.png" for job in resumed]
    if not expect:
        with pytest.raises(SystemExit, match="expect"):
            people_cloud.missing(spec)
        return
    assert people_cloud.missing(spec) == [tmp_path / name for name in expect if name not in made]
