#!/usr/bin/env bash
# Runs on the rented machine, once, before library_bake.py's jobs: Blender 5.0.1 (the version tools/blender pins,
# checked against blender.org's sha256 list), the system libraries a headless Blender still links, and pandas for
# ProcFunc in a folder of its own beside Blender (tools/props/library/inside/runtime.py reads it from PROPS_HOME).
set -euo pipefail

# A machine parked by an earlier run of its kind (park.py) is set up already: this file wrote the mark last.
done_mark=/root/.library-setup-done
if [ -f "$done_mark" ]; then
  echo "set up already (a parked machine)"
  exit 0
fi

# A processor machine (--classes cpu-32c-128gb) has no card; Cycles then bakes on its processor.
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || nproc
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libsm6 libxkbcommon0 libx11-6 libegl1 \
  xz-utils >/dev/null
# OptiX: a card machine's driver is Ubuntu's headless compute set (libnvidia-compute-<branch>-server), which has no
# libnvoptix, so Cycles' OptiX failed with 7804 (library not found) and rendered on CUDA (2026-10-11). The same
# version's libnvidia-gl package carries OptiX (libnvoptix, libnvidia-rtcore, nvoptix.bin).
compute=$(dpkg-query -W -f='${db:Status-Abbrev} ${Package} ${Version}\n' 'libnvidia-compute-*' 2>/dev/null \
  | awk '$1 == "ii" {print $2 "=" $3; exit}' || true)  # a processor machine has none: dpkg-query fails, pipefail
# A machine image can carry a driver version the archive has since dropped (pl-waw-2's L4, 580.178.04, 2026-12-03:
# apt exit 100 failed the whole set-up); OptiX is then left out and Cycles renders on CUDA, as before 2026-10-11.
if [ -n "$compute" ]; then
  apt-get install -y -qq --no-install-recommends "${compute/compute/gl}" >/dev/null \
    || echo "OptiX: ${compute/compute/gl} is not in the archive; Cycles renders on CUDA"
fi

version=5.0.1
tarball="blender-$version-linux-x64.tar.xz"
cd /root
curl -fsSL -o "$tarball" "https://download.blender.org/release/Blender${version%.*}/$tarball"
curl -fsSL "https://download.blender.org/release/Blender${version%.*}/blender-$version.sha256" | grep " $tarball\$" \
  > "$tarball.sha256"
sha256sum -c "$tarball.sha256"
# A pool card set up before, its mark since removed by another kind's clean-up (park.py), still holds a Blender:
# mv would put the new one inside it, and fail the next time (fault, 2026-10-25: set-up exit 1 on two parked L4s).
rm -rf /root/blender "blender-$version-linux-x64"
tar xJf "$tarball"
mv "blender-$version-linux-x64" /root/blender
rm "$tarball" "$tarball.sha256"

/root/blender/5.0/python/bin/python3.11 -m pip install --quiet --upgrade --target /root/props/blender-mcp/pf-site \
  "pandas>=1.5,<2.3" "numpy==1.26.4"
/root/blender/blender -b -setaudio None --python-expr "import bpy; print('blender ok', bpy.app.version_string)"
touch "$done_mark"
