#!/bin/sh
# Everything of this step, some 30 minutes on four cores, four parts at a time. Each part takes two to three minutes at most.
# LP_OUT=<folder> puts the outputs elsewhere.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "${LP_OUT:-out}"
{
  echo "lp_image.py kelvin"; echo "lp_image.py wp"; echo "lp_image.py uneven 0 5"; echo "lp_image.py uneven 5 10"
  for s in 1 2; do echo "lp_exact.py 2 1000 $s pull"; echo "lp_exact.py 3 150 $s pull"; done
  for s in 1 2 3 4; do echo "lp_exact.py 4 5 $s pull"; done
  echo "lp_exact.py 2 1000 1 room"; echo "lp_exact.py 3 40 1 room"
  echo "lp_first.py kelvin"
  for s in 0 1 2 3 4 5; do for p in voxel corner quarter whole; do echo "lp_first.py $s $p"; done; done
  echo "lp_room.py kelvin 4 5 6.5"; echo "lp_room.py kelvin 3 3.5 4.5"; echo "lp_room.py kelvin 4 6.5 bare"
  for s in 0 1 2 3 4 5; do echo "lp_room.py $s 3 3.5 4"; echo "lp_room.py $s 4.5 5 6.5"; done
  for s in kelvin 0 1 2 3 4 5; do echo "lp_turning.py $s 6.5"; done
  for g in 14 16; do
    for k in right "'right late'" image like anything; do echo "lp_far.py turning $g 4 $k"; done
    for k in right "'right late'" anything; do echo "lp_far.py turning $g 6 $k"; done
  done
  for k in right "'right late'" image like anything; do echo "lp_far.py dear 1.3 4 $k"; done
  for k in right image; do echo "lp_far.py dear 1.3 6 $k"; done
  # added after the lines were fixed
  echo "lp_room.py kelvin 3 3.5 4 5 6.5 kinds"
  for s in 0 1 2 3 4 5; do echo "lp_updown.py $s"; done; echo "lp_updown.py 0 corner"; echo "lp_updown.py 1 corner"
  for k in quadrature like right; do echo "lp_rest.py $k"; done
  for s in 0 1 2 3; do echo "lp_room_uneven.py $s 4"; done
  echo "lp_cover.py kelvin"; echo "lp_cover.py 0"      # a quick look at the next question
} | xargs -d '\n' -P 4 -I {} sh -c 'python3 {}'
[ -n "$LP_OUT" ] || python3 lp_picture.py
