#!/bin/sh
# All runs of section 9CQ, four at a time, about a minute and a half. AVE_SCRIPTS is the folder with twoends/ and joint/, FP_OUT the folder
# for the outputs, PY the python to use.
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY=${PY:-python3}
FP_OUT=${FP_OUT:-$PWD/out}
export FP_OUT
mkdir -p "$FP_OUT"
FOAMS="0 1 2 3 4 5 6 7 8 9"
{
  for n in $FOAMS Kelvin cubic; do echo "fp_first.py $n"; done
  for n in 0 1 2 3 kelvin; do echo "fp_halves.py $n"; done
  echo "fp_count.py"
  echo "fp_strands.py"
  echo "fp_rings.py"
} | xargs -P 4 -L 1 "$PY" || exit 1
for n in 0 1 2 3 kelvin; do echo "fp_speed.py $n"; done | xargs -P 4 -L 1 "$PY"
