#!/bin/bash
# Everything for test 7 of the plan (Q2720 to Q2735) from nothing, some five minutes on four cores.
# PY=<python with numpy, scipy, matplotlib> ./ho_all.sh
cd "$(dirname "$0")" && mkdir -p out && PY=${PY:-python3}
set -e
$PY ho_box.py > out/box.txt
$PY ho_corner.py > out/corner.txt & a=$!
$PY ho_lanes.py evened > out/lanes_evened.txt & b=$!
$PY ho_lanes.py fell > out/lanes_fell.txt & c=$!
$PY ho_fog.py kelvin > out/fog_kelvin.txt & d=$!
wait $a && wait $b && wait $c && wait $d
$PY ho_fog.py evened > out/fog_evened.txt & a=$!
$PY ho_fog.py fell > out/fog_fell.txt & b=$!
wait $a && wait $b
$PY ho_next.py > out/next.txt
$PY ho_count.py > out/count.txt
$PY ho_bent.py > out/bent.txt
$PY ho_limits.py > out/limits.txt
$PY ho_picture.py
rm -rf __pycache__
