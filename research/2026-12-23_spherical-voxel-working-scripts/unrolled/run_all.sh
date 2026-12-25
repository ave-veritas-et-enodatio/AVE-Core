#!/bin/sh
# Runs every script of this folder in order, about 25 seconds on one core. ur_port.py and ur_more.py read ../halves/ha_lib.py.
cd "$(dirname "$0")" || exit 1
for f in ur_equation ur_rows ur_port ur_more ur_machine ur_line; do python3 "$f.py" > /dev/null || exit 1; done
python3 ur_mknote.py ../../..
