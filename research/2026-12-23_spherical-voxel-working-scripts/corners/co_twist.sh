#!/usr/bin/env bash
# Question 157i, first part: what may a corner cost that is wound up by a full turn, and does a new one take on the rule? (section 9CZ): bash co_twist.sh [python]
# Some three quarters of an hour on four cores. A run that is there already is left out, so it can be started again after a stop. Two kinds on one wall and the limits on the
# net of four ports take 3 to 4 GB each, so two at a time.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:-$PWD/out}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/twist_$(echo "$*" | sed 's/[ :]/_/g')"; [ -e "$L.done" ] || { "$PY" -B co_twist.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }; export -f job
side() { grep . | xargs -P "$1" -I{} bash -c 'job {}'; }
side 4 <<< "check four
$(for n in wall four whole ports4; do echo "ties $n"; done)
$(for n in wall four ports4; do echo "wrong $n"; done)
$(for l in cos square; do echo "cost $l four 0.25 0.5 1 2 4 8"; echo "trade $l four 0.25 0.5 1 2 4 8"; echo "cost $l ports4 0.5 1 0.25 2 4"; echo "kinds $l wall 1 0.125 0.25 0.5 1 2 4 8"; echo "bound $l four 0.25"; done)
kinds long wall 1 0.25 1 4 16 64"
side 2 <<< "$(for l in cos square; do echo "kinds $l wall 2 1 0.5"; echo "bound $l four 0.25 blind"; echo "bound $l ports4 0.5"; echo "bound $l ports4 0.5 blind"; done)"
"$PY" -B co_twist_picture.py; { "$PY" -B co_table.py twist; echo "   checks"; cat "$CO_OUT"/log/twist_{check,ties}_*.txt; } | tee "$CO_OUT/table_twist.txt"
# points of the blind check, tried again (27 December): three minutes, up to 3 GB
{ for a in corner "rings ports 3" "rings kelvin 2" kinds; do "$PY" -B co_twist_check.py $a; done; } | tee "$CO_OUT/table_twist_check.txt"
