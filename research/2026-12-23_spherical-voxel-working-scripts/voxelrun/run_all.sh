#!/bin/sh
# One small block of voxels stepped in time with the port rule (section 9ZB). About two minutes on four cores; gcc and numpy.
# usage: sh run_all.sh [folder for the pictures' data]
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4 OMP_WAIT_POLICY=passive
cd "$(dirname "$0")" || exit 1
python3 vb_paper.py                       # what the levels say beforehand
python3 vb_check.py || exit 1             # the stepper against known answers
for s in rest axis contact; do python3 vb_run.py coarse $s "$1"; done
for s in axis contact; do python3 vb_run.py fine $s; done
OPENBLAS_NUM_THREADS=2 python3 vb_read.py # the lines, clause by clause
