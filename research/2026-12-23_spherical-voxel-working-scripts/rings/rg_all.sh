#!/bin/bash
# All numbers of question 259, about a minute and a half on four cores. Usage: rg_all.sh [folder for the output]
set -e
cd "$(dirname "$0")"
export RG_OUT="${1:-$PWD/out}" OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
mkdir -p "$RG_OUT"
python3 rg_leash.py                 | tee "$RG_OUT/leash.txt"
python3 rg_mixed.py                 | tee "$RG_OUT/mixed.txt"
python3 rg_ends.py 3                | tee "$RG_OUT/ends_3.txt"
python3 rg_ends.py 4                | tee "$RG_OUT/ends_4.txt"
python3 rg_count.py                 | tee "$RG_OUT/count.txt"
python3 rg_tipping.py               | tee "$RG_OUT/tipping.txt"
for part in tied table walk; do
    python3 rg_corner.py $part      | tee "$RG_OUT/corner_$part.txt"
done
python3 rg_blind.py                 | tee "$RG_OUT/blind.txt"
python3 rg_pull.py                  | tee "$RG_OUT/pull.txt"
python3 rg_reader.py                | tee "$RG_OUT/reader.txt"
