#!/bin/sh
# Works the seven lines Q1824 to Q1830 from the start, four jobs at a time, and writes all numbers to $TR_OUT.
# Usage: TR_OUT=<folder> tr_all.sh <python> [reverse]
set -eu
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHON="$1" HERE="$here"
mkdir -p "$TR_OUT"
jobs() {
  echo tr_limits.py
  for f in "Kelvin 3 alike 20" "Kelvin 3 area 20" "Weaire-Phelan 2 alike 20" "Weaire-Phelan 2 area 20" "1 60 alike 20" "left 2 alike 1" "right 2 alike 1" "left 2 area 1" "left-screw 4 alike 1" "right-screw 4 alike 1"; do echo tr_way.py $f; done
  for s in 0.28 0.1 0.2 0.05 0.15 0.4; do
    for f in "1 4000" "2 4000" "3 4000" "4 4000" "Kelvin 3456"; do echo tr_place.py $f $s 40; done
  done
  for s in 0.28 0.1 0.2 0.05 0.15; do for k in 2 3 4; do echo tr_place.py Kelvin 3456 $s 40 $k; done; done
}
if [ "${2:-}" = reverse ]; then order="tac"; else order="cat"; fi
jobs | $order | xargs -P 4 -L 1 sh -c '"$PYTHON" -B "$HERE/$0" "$@" > "$TR_OUT/$(echo "$0" "$@" | tr " " "_" | sed s/.py//).txt"'
