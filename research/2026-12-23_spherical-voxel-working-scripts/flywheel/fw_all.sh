#!/bin/bash
# All numbers of question 259's fourth part, some half an hour on four cores. Usage: fw_all.sh [folder for the output]
set -e
cd "$(dirname "$0")"
export FW_OUT="${1:-$PWD/out}" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$FW_OUT"
{ echo "fw_rim.py"
  for w in alike area; do
    for m in 0 2 1 4 .5 8 3 1.5 12.4; do echo "fw_weight.py $w ring $m"; done
    for m in 2 1 4 .5 3 8 6 12.4; do echo "fw_weight.py $w stiff $m"; done
    for m in 12.4 2 6; do echo "fw_weight.py $w shell $m"; done
    for i in 1.414 2.067; do echo "fw_weight.py $w slow $i"; done
    echo "fw_weight.py $w wave 0"
    for x in .826 1.066; do echo "fw_weight.py $w cap $x"; done
    for n in 20 16; do echo "fw_weight.py $w ring 0 $n"; done
    for n in 18 12; do echo "fw_weight.py $w ring 2 $n"; done
    for n in 10 7; do echo "fw_weight.py $w shell 12.4 $n"; done
  done
  echo "fw_weight.py alike slow 1.045"
  echo "fw_weight.py area slow 1.028"
  echo "fw_alone.py alike 1 15,20,30,40,50"
  echo "fw_alone.py area 1 15,20,30,40,50"
  for f in 0 1 2; do for w in alike area; do echo "fw_foams.py $f $w 2.067"; done; echo "fw_foams.py $f alike 1.414"; done
  for w in alike area; do echo "fw_foams.py kelvin $w 2.067"; done
  for m in slow 0 2; do echo "fw_corner.py $m"; done
} | xargs -P 4 -L 1 sh -c 'python3 "$0" "$@" > "$FW_OUT/$(echo ${0%.py} $* | tr " ," "__").txt"'
python3 fw_shares.py "$FW_OUT" > "$FW_OUT/fw_shares.txt"
echo "all done"
