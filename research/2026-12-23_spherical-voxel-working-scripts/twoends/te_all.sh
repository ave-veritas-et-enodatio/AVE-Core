#!/bin/sh
# Works the eight lines Q1816 to Q1823 from the start, four jobs at a time, and writes all numbers to $TE_OUT.
# Usage: TE_OUT=<folder> te_all.sh <python> [reverse]
set -eu
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHON="$1" HERE="$here"
mkdir -p "$TE_OUT"
jobs() {
  for f in Kelvin Weaire-Phelan 1 2 3 4 5 6 7 8 9 10; do echo te_corner.py $f; done
  for f in "Kelvin 8 4" "1 1000 4" "2 1000 4" "3 1000 4" "Kelvin 13 6" "1 4000 6" "2 4000 6" "3 4000 6" "Kelvin 18 9" "1 12000 9" "2 12000 9" "3 12000 9" "Kelvin 26 13"; do echo te_swap.py $f 12; done
  echo te_rule.py 300 1
  for f in "Kelvin 7" "Weaire-Phelan 5" "1 600" "2 600" "3 600"; do echo te_light.py $f; done
  for k in alike area; do
    echo te_tie.py Kelvin 14 $k 1 4 5 6 7
    for f in 1 2 3; do echo te_tie.py $f 4000 $k 4 4 5 6; done
    echo te_hop.py $k 10 4 6
  done
  echo te_uneven.py 1 600 exact
  for f in 1 2 3 4 5 6 7 8; do echo te_uneven.py $f 8000 150; done
  for f in 1 2 3; do echo te_uneven.py $f 40000 90; done
}
if [ "${2:-}" = reverse ]; then order="tac"; else order="cat"; fi
jobs | $order | xargs -P 4 -L 1 sh -c '"$PYTHON" -B "$HERE/$0" "$@" > "$TE_OUT/$(echo "$0" "$@" | tr " " "_" | sed s/.py//).txt"'
"$PYTHON" -B "$here/te_numbers.py" > "$TE_OUT/te_numbers.txt"
