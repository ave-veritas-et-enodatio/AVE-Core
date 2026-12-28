#!/bin/sh
# All runs of lines Q2655 to Q2673 and of what came of the check, some 30 minutes on four cores, and of section 17, some 25 more; stops at the first script that fails.
# Needs numpy, scipy and matplotlib; the first argument is the interpreter. bending/out/bend_thrown.json comes from bending/bd_bend.py thrown, some 9 minutes, not run from here.
# Uses bending/bd_lib.py, bd_bend.py, bd_slide.py and bending/out/bend_thrown.json, walllaw/wl_lib.py and wl_other.py, settling/se_lib.py and hold/hd_lib.py beside this folder.
P=${1:-python3}
cd "$(dirname "$0")" || exit 1
mkdir -p out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
set -e
for k in 0 60 35 10 200; do "$P" gs_even.py $k; done                          # walls, light's noise and a plain wave on foams in flat and in bent space, corners moved k times
"$P" gs_exact.py                                                              # foams in good order, one ball, pure chance
"$P" gs_rest.py                                                               # the static law from the balance alone, and what the room of a settled voxel changes
"$P" gs_tremble.py bent 100 60 8                                              # the voxels' own trembling, a guide
"$P" gs_tremble.py flat 125 40 6
"$P" gs_tremble.py bent 200 32 6
"$P" gs_tremble.py read
"$P" gs_slide.py 60 32                                                        # light's part in sliding, once more
"$P" gs_slide.py 200 24
"$P" gs_slide.py 35 48
"$P" gs_slide.py 20 48
"$P" gs_slide.py 10 32
"$P" gs_shares.py                                                             # everything together
"$P" gs_check.py cone                                                         # after the independent check (section 18): how a wall law is tied to bending, and the rest
"$P" gs_check.py light 60
"$P" gs_check.py read
"$P" gs_picture.py
"$P" gs_spread.py chance                                                      # section 17, asked after the result: how much voxels in one foam differ in width, some 25 minutes more
"$P" gs_spread.py loose
for w in room:2.6667 room:10 film:0.85 film:1 film:2 film:4 film:7 spring:6.25 spring:10; do "$P" gs_spread.py settle $w 8; done
for w in film:1 film:7 spring:10; do "$P" gs_spread.py even $w 8; done
"$P" gs_spread.py read
"$P" gs_spread_picture.py
