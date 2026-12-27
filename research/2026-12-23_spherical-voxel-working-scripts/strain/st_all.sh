#!/bin/sh
# Runs this step again, four processes at a time. Outputs go to out/. PYTHON picks the interpreter (numpy, scipy, matplotlib). LAST=no leaves the longest box out, 512 bubbles, 7 minutes.
cd "$(dirname "$0")" && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P="${PYTHON:-python3}"
$P st_even.py && $P st_light.py && $P st_log.py
$P st_uneven.py 64 96 && $P st_uneven.py 125 32 && $P st_uneven.py 216 16 1 nopattern
$P st_waves.py 64 128 && $P st_waves.py 125 96 && $P st_waves.py 216 32 && $P st_waves.py 343 24
for r in 0.02 0.25 0.5 1.5; do $P st_waves.py 125 48 $r; done
[ "$LAST" = no ] || $P st_waves.py 512 48
$P st_limits.py && $P st_picture.py
