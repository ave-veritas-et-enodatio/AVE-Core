#!/bin/sh
# Everything in this folder, four jobs side by side, some five minutes in all. MO_OUT=<folder> puts the results elsewhere.
# Needs numpy and scipy (PYTHONPATH if they are not installed for all) and gcc.
cd "$(dirname "$0")" || exit 1
four() { for p in 0 1 2 3; do python3 "$1" part $p & done; wait; }
python3 -c "import mo_lib; mo_lib._lib()"
python3 mo_seam.py & python3 mo_foam.py corner & python3 mo_foam.py kelvin & python3 mo_lane.py & wait
four mo_foam.py; python3 mo_foam.py sum
four mo_frozen.py; python3 mo_frozen.py sum
python3 mo_levels.py & python3 mo_halves.py & python3 mo_facing.py turn & python3 mo_facing.py seam & wait
four mo_facing.py; python3 mo_facing.py sum
