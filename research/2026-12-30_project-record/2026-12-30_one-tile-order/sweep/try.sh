#!/bin/bash
# Builds a private copy of the sweep with the two new kinds and runs all its tests on them and on neat rows.
# Nothing in the sweep's or the map's folder is written to. The map's tables are the ones that the sweep itself took its marks from.
# bash try.sh [FOLDER]
set -e; W=${1:-/tmp/one-tile-try}; HERE=/mnt/project-files/one-tile-order; PY=${PY:-/tmp/venv/bin/python}
[ -d $W/sweep ] || { mkdir -p $W; cp -r /mnt/project-files/calibrate-or-calculate $W/sweep; }
rm -rf $W/map; mkdir -p $W/map; cp $W/sweep/laws/hardware-map/*.tsv $W/map/; $PY $HERE/sweep/marks_by_reading.py $W/map
cp $HERE/sweep/onetile.py $W/sweep/materials/onetile.py; cp $HERE/sweep/run_tests.py $W/sweep/run_tests.py
cd $W/sweep && HARDWARE_MAP=$W/map $PY run_tests.py
