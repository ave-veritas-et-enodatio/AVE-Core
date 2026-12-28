#!/bin/sh
# All runs of the settling test, some four and a half minutes on four cores; stops at the first script that fails. Needs numpy, scipy and matplotlib; the first argument is the interpreter.
# Uses hold/hd_lib.py, walllaw/wl_lib.py and, for se_lean2.py, gravitysize/gs_lib.py and bending/bd_lib.py beside this folder, and walllaw's tables for boxes of 16 and 54 voxels, which it makes if they are missing (they are too big to keep in the repository).
P=${1:-python3}
cd "$(dirname "$0")" || exit 1
mkdir -p out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(
set -e
many() { xargs -P 4 -L 1 "$P"; }                                              # one line, one run; fails if any of them fails
for n in 16 54; do [ -f ../walllaw/out/hess_$n.npz ] || "$P" ../walllaw/wl_grip.py make $n; done
rm -f out/skin2_*.json
many <<'RUNS'
se_skin.py
se_skin2.py 7 heat 12
se_skin2.py 7 heat 9
se_skin2.py 2 heat 9
se_skin2.py 1.5 heat 9
se_skin2.py 1.5 heat 6
se_skin2.py 2 heat 6
se_skin2.py 3 heat 6
se_skin2.py 5 heat 6
se_skin2.py 7 heat 6
se_skin2.py 1.5 wave 6
se_skin2.py 2 wave 6
se_skin2.py 3 wave 6
se_skin2.py 5 wave 6
se_skin2.py 7 wave 6
se_books.py
se_net.py
se_ports.py 16
se_ports.py 54
se_ohms.py
se_step.py
RUNS
"$P" se_skin2.py read
many <<'RUNS'
se_left.py left
se_left.py survey
se_check.py books
se_check.py skin
se_check.py ports
se_check.py ohms
se_check.py echo
RUNS
many <<'RUNS'
se_lean.py
se_lean2.py kelvin
se_lean2.py a15
RUNS
"$P" se_lean2.py loose 0 1 2 3 4 5 6 7                                        # its own four at a time
"$P" se_ledger.py
"$P" se_picture.py
) > out/all.log 2>&1
s=$?
cat out/all.log
exit $s
