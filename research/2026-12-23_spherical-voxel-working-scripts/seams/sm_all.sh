#!/bin/sh
# Runs everything again, four at a time; usage: sh sm_all.sh [folder for the outputs]      two to three minutes on four cores
set -e
cd "$(dirname "$0")"
[ -n "$1" ] && export SM_OUT="$1"
PY=${PY:-python3}
OUT=${SM_OUT:-out}
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1}
mkdir -p "$OUT"
$PY -B sm_rings.py > "$OUT/rings.txt" &
$PY -B sm_foam.py breakup > "$OUT/breakup.txt" &
$PY -B sm_small.py voxel > "$OUT/voxel.txt" &
$PY -B sm_small.py rules > "$OUT/rules.txt" &
wait
$PY -B sm_small.py phases > "$OUT/phases.txt" &
$PY -B sm_foam.py heads > "$OUT/heads.txt" &
$PY -B sm_foam.py vacuum > "$OUT/vacuum.txt" &
(for part in balance; do $PY -B sm_small.py $part > "$OUT/$part.txt"; done; $PY -B sm_foam.py turned > "$OUT/turned.txt"; $PY -B sm_picture.py) &
wait
