# syntax=docker/dockerfile:1.7
# platforms: linux/amd64
# score-newton-mj4: the newton image on MuJoCo 4 (MOTOR #15, the owner, 2026-12-01: "go ahead"): MOTOR's pins
# (Newton's development branch at 4430544f, MuJoCo 4.0.1, warp-lang 1.19.0, MOTOR's vendored MuJoCo Warp 4.0.1 with
# its deterministic-mode fix), every dependency resolved and hashed (requirements.txt from requirements.in), in
# /opt/newton. Newton's commit and MOTOR's MuJoCo Warp come as the wheels in wheels/ (a git or folder source cannot be
# hashed), installed by their hashes like every other pin. The `newton` kind stays as it was for the runs using it.
# amd64 only. `newton-run` (run.sh) runs a script in that Python.
ARG BASE
FROM ${BASE}

ARG PYTHON=3.12.13
COPY wheels/ /opt/newton-wheels/
COPY requirements.txt /opt/newton-requirements.txt
RUN uv venv --python ${PYTHON} /opt/newton \
 && uv pip sync --python /opt/newton --require-hashes /opt/newton-requirements.txt \
 && /opt/newton/bin/python -c "import fcl, newton, mujoco, pxr, mink, warp; print('newton', newton.__version__, 'mujoco', mujoco.__version__)"
COPY --chmod=755 run.sh /usr/local/bin/newton-run
