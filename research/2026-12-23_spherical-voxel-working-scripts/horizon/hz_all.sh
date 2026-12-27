#!/bin/bash
# Everything for test 16 of the plan (Q2772 to Q2785) from nothing, some two minutes on four cores. It uses the tools of ../drift
# DRIFT_DATA=<folder with the four public clones named in ../drift/dr_sky.py> PY=<python with numpy, scipy, matplotlib> ./hz_all.sh
cd "$(dirname "$0")" && mkdir -p out && PY=${PY:-python3}
set -e
$PY -I hz_fit.py > out/fits.txt
$PY -I hz_more.py > out/more.txt
$PY -I hz_numbers.py > out/numbers.txt
$PY -I hz_check.py > out/check.txt
$PY -I hz_picture.py
rm -rf __pycache__ ../drift/__pycache__
