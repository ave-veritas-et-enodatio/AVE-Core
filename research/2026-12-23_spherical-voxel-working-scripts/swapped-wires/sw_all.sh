#!/bin/sh
# Everything of this step, some four minutes on four cores. SW_OUT=<folder> puts the outputs elsewhere.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "${SW_OUT:-out}"
{
  echo "sw_slip.py"; echo "sw_maps.py"; echo "sw_corner.py"; echo "sw_signs.py"
  echo "sw_onewhirl.py kelvin 1"; echo "sw_onewhirl.py kelvin -1"; echo "sw_onewhirl.py 0"; echo "sw_onewhirl.py 1"
  for w in walls seams; do for s in 1 -1; do echo "sw_twos.py $w $s"; done; done
  echo "sw_alone.py kelvin 0.5 1"; echo "sw_alone.py kelvin 2 3"; echo "sw_alone.py kelvin 5"; echo "sw_alone.py 0"; echo "sw_alone.py 1"
} | xargs -d '\n' -P 4 -I {} sh -c 'python3 {}'
[ -n "$SW_OUT" ] || python3 sw_picture.py
