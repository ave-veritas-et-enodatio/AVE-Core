#!/bin/bash
# Everything for test 11 of the plan (Q2747 to Q2758) from nothing, some three and a half minutes on four cores.
# PY=<python with numpy, scipy, matplotlib> ./cr_all.sh
# Reads the saved outputs of ../strain, ../clear, ../stages and ../handoff, and uses programs of ../foamcell, ../flowing_net, ../twoends and ../handoff.
cd "$(dirname "$0")" && mkdir -p out && PY=${PY:-python3}
set -e
$PY cr_light.py order > out/light.txt
$PY cr_light.py evened >> out/light.txt
$PY cr_light.py dual >> out/light.txt
$PY cr_light.py walls >> out/light.txt
$PY cr_pull.py > out/pull.txt
$PY cr_limits.py > out/limits.txt
$PY cr_picture.py
rm -rf __pycache__
