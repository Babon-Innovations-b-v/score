"""tools/cloud/people_cloud.py: a people render or cloth spec becomes one cluster job a pod, each with the same command,
inputs and outputs and its own SCORE_SHARE, and the shares cover every item exactly once; after the run every expected
output not here is named, and a spec expecting nothing is refused.

Breaks (each applied once, seen red, reverted), in people_cloud.py: every pod given share "0/n" (items rendered n
times, others never); the script's folder left out of the inputs (its sibling imports missing up there); the newton
engine run in Blender's command (no newton-run); the kernel cache dropped from Blender's pods (a cold OptiX compile a
pod); `missing` returning [] (a short return reported as done, the run of 2026-11-30 that was blamed for it).
"""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import people_cloud  # noqa: E402


@pytest.mark.parametrize("engine, pods, first_word, kernels, expect, made", [
    ("blender", 4, "/opt/blender/blender", True, ["out/a.png", "out/film/000.png", "out/film/001.png"],
     ["out/film/000.png"]),
    ("newton", 1, "newton-run", False, ["out/cloth.npz"], ["out/cloth.npz"]),
    ("blender", 2, "/opt/blender/blender", True, [], []),
])
def test_people_pods_each_take_one_share_of_the_same_job(tmp_path, engine, pods, first_word, kernels, expect, made):
    script = tmp_path / "scripts" / "render.py"
    script.parent.mkdir()
    script.write_text("")
    spec = {"engine": engine, "script": str(script), "args": ["/in/frames.npz", "/out"], "inputs": ["/in/frames.npz"],
            "outputs": ["/out"], "pods": pods, "minutes": 12}
    jobs = people_cloud.jobs_of(spec)
    assert len(jobs) == pods
    assert {tuple(job["command"]) for job in jobs} == {tuple(jobs[0]["command"])}
    assert jobs[0]["command"][0] == first_word and str(script) in jobs[0]["command"]
    assert all(job["inputs"] == [str(script.parent), "/in/frames.npz"] and job["outputs"] == ["/out"] for job in jobs)
    assert all(("kernel_cache" in job) == kernels for job in jobs)
    owners = [[share for share in (job["env"]["SCORE_SHARE"] for job in jobs) if people_cloud.in_share(item, share)]
              for item in range(105)]
    assert all(len(owner) == 1 for owner in owners)
    for name in made:
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_bytes(b"made")
    spec["expect"] = [str(tmp_path / name) for name in expect]
    if not expect:
        with pytest.raises(SystemExit, match="expect"):
            people_cloud.missing(spec)
        return
    assert people_cloud.missing(spec) == [tmp_path / name for name in expect if name not in made]
