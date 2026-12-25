#!/bin/sh
# Runs every script of this folder, some 15 seconds on two or more cores. ur_port.py and ur_more.py read ../halves/ha_lib.py.
cd "$(dirname "$0")" || exit 1
pids=""
for f in ur_equation ur_rows ur_port ur_more ur_machine ur_line ur_power; do python3 "$f.py" > /dev/null & pids="$pids $!"; done
for p in $pids; do wait "$p" || exit 1; done
python3 ur_mknote.py ../../..
