#!/bin/bash
# Builds a private copy of the sweep with the two new materials and runs the thirteen tests on them and on neat rows.
set -e; W=${1:-/tmp/work/sweep}; HERE=/mnt/project-files/one-tile-order; PY=${PY:-/tmp/venv/bin/python}
[ -d $W ] || cp -r /mnt/project-files/calibrate-or-calculate $W
mkdir -p $W/../map; cp /mnt/project-files/key-framings/hardware-map/{cells,local-bulk}.tsv $W/../map/; $PY $HERE/sweep/marks.py $W/../map
cp $HERE/sweep/onetile.py $W/materials/onetile.py; cp $HERE/sweep/run_tests.py $W/run_tests.py
cd $W && HARDWARE_MAP=$W/../map $PY run_tests.py
