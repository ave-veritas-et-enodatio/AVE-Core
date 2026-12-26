#!/bin/sh
# All runs of section 9CR, four at a time, some four minutes. AVE_SCRIPTS is the folder with twoends/ and joint/, MG_OUT the folder
# for the outputs, PY the python to use. With 'small' or 'large' only that part is run, with 'last' only what collects them.
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY=${PY:-python3}
MG_OUT=${MG_OUT:-$PWD/out}
export MG_OUT
mkdir -p "$MG_OUT"
part=${1:-all}
count() { i=0; while [ $i -lt "$1" ]; do echo $i; i=$((i + 1)); done; }
if [ "$part" != last ]; then
  {
    if [ "$part" != small ]; then
      for s in $(count 4); do echo "mg_uneven.py uneven 240 $s"; done
      for s in $(count 8); do echo "mg_uneven.py uneven 120 $s"; done
      for s in $(count 4); do echo "mg_wires.py uneven 120 $s"; done
    fi
    if [ "$part" != large ]; then
      echo "mg_check.py"
      for w in price strengths pushed; do echo "mg_kelvin.py $w"; done
      for s in 1 2; do echo "mg_uneven.py own 60 $s direct"; echo "mg_field.py own 60 $s .05"; done
      for s in 1 2 3; do echo "mg_field.py own 30 $s .05"; done
      for s in 1 2 3 4 5 6; do echo "mg_uneven.py own 30 $s direct"; done
      for w in alike ends wires; do for k in own uneven; do echo "mg_unlike.py $k 30 1 $w"; done; done
      for s in $(count 12); do echo "mg_uneven.py uneven 60 $s"; done
      for s in $(count 4); do echo "mg_uneven.py uneven 30 $s direct"; echo "mg_uneven.py image 30 $s"; done
      for s in 4 5 6 7 8 9 10 11 12 13 14 15; do echo "mg_uneven.py uneven 30 $s"; done
      for f in 25 50 100; do echo "mg_uneven.py screw 2 $f"; echo "mg_uneven.py screw-m 2 $f"; done
      echo "mg_uneven.py Kelvin 2 0"
      for f in "Kelvin 2 0" "own 30 1" "uneven 30 1" "uneven 60 0"; do echo "mg_wires.py $f"; done
      for h in 0.01 0.001; do echo "mg_unlike.py own 30 1 wires $h"; done
      for f in "30 1" "30 2" "60 1"; do echo "mg_push.py own $f .01"; done
      for s in 1 2 3; do echo "mg_hands.py 30 $s"; done
    fi
  } | xargs -P 4 -L 1 "$PY" || exit 1
fi
if [ "$part" = all ] || [ "$part" = last ]; then "$PY" mg_trend.py; fi
