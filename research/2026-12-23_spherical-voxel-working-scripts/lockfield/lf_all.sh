#!/bin/bash
# Everything for test 9 of the plan (Q2736 to Q2746) from nothing, some eight minutes on four cores.
# PY=<python with numpy, scipy, matplotlib> ./lf_all.sh
cd "$(dirname "$0")" && mkdir -p out && PY=${PY:-python3}
set -e
$PY lf_even.py > out/even.txt
$PY lf_box.py > out/check.txt
$PY lf_uneven.py own > out/own.txt
$PY lf_uneven.py stages > out/stages.txt
$PY lf_uneven.py level > out/level.txt
$PY lf_move.py > out/move.txt
$PY lf_cell.py 24 > out/cell.txt
$PY lf_limits.py > out/limits.txt
$PY lf_picture.py
rm -rf __pycache__
