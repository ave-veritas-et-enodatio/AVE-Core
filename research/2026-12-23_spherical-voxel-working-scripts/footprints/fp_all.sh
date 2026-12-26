#!/bin/bash
# All numbers of question 259's second part, about five minutes on four cores. Usage: fp_all.sh [folder for the output]
set -e
cd "$(dirname "$0")"
export FP_OUT="${1:-$PWD/out}" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$FP_OUT"
xargs -P 4 -L 1 sh -c 'python3 "$0" "$@" > "$FP_OUT/$(echo ${0%.py} $* | tr " " "_").txt"' <<'LIST'
fp_balance.py alike 1 kinds
fp_balance.py area 1 kinds
fp_balance.py alike 1 inertia
fp_balance.py area 1 inertia
fp_balance.py alike .5 inertia
fp_balance.py alike 1.5 inertia
fp_balance.py alike 2 inertia
fp_balance.py area .5 inertia
fp_balance.py area 1.5 inertia
fp_balance.py area 2 inertia
fp_full.py
fp_limit.py 4
fp_limit.py 2
fp_corner.py
fp_small.py seam
fp_small.py hands
fp_small.py footprints
fp_dark.py
fp_foams.py
fp_foams.py kelvin 0
fp_foams.py kelvin 1
fp_foams.py 0 0
fp_foams.py 0 1
fp_foams.py 1 0
fp_foams.py 1 1
fp_foams.py 2 0
fp_foams.py 2 1
LIST
echo "all done"
