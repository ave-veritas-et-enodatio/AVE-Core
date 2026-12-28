#!/bin/sh
# All runs of lines Q2655 to Q2673, some 25 minutes on four cores; stops at the first script that fails. Needs numpy, scipy and matplotlib; the first argument is the interpreter.
# Uses bending/bd_lib.py, bd_bend.py, bd_slide.py and bending/out/bend_thrown.json, walllaw/wl_lib.py, settling/se_lib.py and hold/hd_lib.py beside this folder.
P=${1:-python3}
cd "$(dirname "$0")" || exit 1
mkdir -p out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
set -e
for k in 0 60 10 200; do "$P" gs_even.py $k; done                             # walls, light's noise and a plain wave on foams in flat and in bent space, corners moved k times
"$P" gs_exact.py                                                              # foams in good order, one ball, pure chance
"$P" gs_rest.py                                                               # the static law from the balance alone, and what the room of a settled voxel changes
"$P" gs_tremble.py bent 100 60 8                                              # the voxels' own trembling, a guide
"$P" gs_tremble.py flat 125 40 6
"$P" gs_tremble.py bent 200 32 6
"$P" gs_tremble.py read
"$P" gs_slide.py 60 32                                                        # light's part in sliding, once more
"$P" gs_slide.py 200 24
"$P" gs_shares.py                                                             # everything together
"$P" gs_picture.py
