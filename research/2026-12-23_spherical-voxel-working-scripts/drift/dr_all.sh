#!/bin/bash
# Everything for test 13 of the plan (Q2759 to Q2771) from nothing, some two minutes on four cores.
# DRIFT_DATA=<folder with the four public clones named in dr_sky.py> PY=<python with numpy, scipy, matplotlib> ./dr_all.sh
cd "$(dirname "$0")" && mkdir -p out && PY=${PY:-python3}
set -e
$PY -I dr_fit.py > out/fits.txt
$PY -I dr_shape.py > out/shape.txt
$PY -I dr_numbers.py > out/numbers.txt
$PY -I dr_check.py > out/check.txt
$PY -I dr_picture.py
rm -rf __pycache__
