#!/bin/sh
# Works everything out again, about 25 minutes on four cores. RE_OUT names the folder for the numbers (out/ if it is not set).
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
{
  for a in 0 10 20 30 40 50 60 70 80 90; do echo "re_seam.py $a $((a + 9))"; done
  for i in 0 1 2 3 4 5 6 7 8 9; do echo "re_half.py even $i $i"; echo "re_half.py flat kelvin $i"; echo "re_half.py flat $i $i"; done
  echo "re_half.py flat kelvin 2 48 3"; echo "re_half.py flat kelvin 3 48 3"; echo "re_half.py flat 1 1 48 3"
  for i in 0 1 2 3 4 5 6 7 8 9; do echo "re_short.py flat kelvin $i 7 9 11 12 13"; echo "re_short.py flat $i $i 7 9 11 12 13"; done
  for i in kelvin 0 1 2 3 4 5 6 7 8 9; do echo "re_light.py $i"; done
  echo "re_swap.py"; echo "re_cross.py magnet 1"; echo "re_cross.py magnet 2"; echo "re_cross.py store 1"; echo "re_cross.py store 2"
  echo "re_match.py ring"; echo "re_match.py count"; echo "re_match.py over"; echo "re_ledger.py"
  echo "re_both.py six"; echo "re_both.py three"
  for i in 0 1 2 3; do echo "re_both.py corner $i"; done
  for i in 1 2 3; do echo "re_both.py five $i"; done
  echo "re_rule.py pairs"; echo "re_rule.py star"
  for i in kelvin 0 1 2 3 4 5 6 7 8 9; do echo "re_rule.py free $i alike"; echo "re_rule.py free $i area"; done
  for i in kelvin 0 1 2 3 4 5 6 7 8 9; do echo "re_brink.py $i alike"; echo "re_brink.py $i area"; done
} | xargs -P 4 -d '\n' -I{} sh -c 'python3 {}'
python3 re_sum.py
