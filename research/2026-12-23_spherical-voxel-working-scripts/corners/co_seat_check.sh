#!/usr/bin/env bash
# Question 157w after the independent check of 28 December, its points K1, K2, K3 and K5 (section 9MJ): CO_OUT=/some/new/place bash co_seat_check.sh [python]
# Some six minutes on four cores, one run after the other; the last one takes 6 GB. A run that is there already is left out, so it can be started again after a stop.
cd "$(dirname "$0")"; export PY="${1:-python3}" OMP_NUM_THREADS=1 CO_OUT="${CO_OUT:?a place for the outputs}"; mkdir -p "$CO_OUT/log"
job() { L="$CO_OUT/log/seat_check_$(echo "$*" | sed 's/ /_/g')"; [ -e "$L.done" ] || { "$PY" -B co_seat_check.py "$@" > "$L.txt" 2>&1 && touch "$L.done" || echo "failed: $*"; }; }
job check
for net in ports kelvin; do
    job lone charge $net 4 4 .75 3=.2 2.25=.3 2=.3 1.75=.3 1.5=.3
    job count charge $net 4 4 .75 3=.2 2=.3 1.8=.3
    job lone kind $net 4 4 .75 3=.6 2=.7 1.377=.8 .49=.9
done
job lone charge ports 4 4 .75 2=.2 2=.4
job lone kind ports 4 4 1 1.75=.8 1.5=.8 1.25=.8
job lone kind kelvin 4 4 1 1.25=.8 1=.9 .75=.9
job lone kind kelvin 4 4 .85 .5=.9 .25=.9 0=1
job count kind ports 4 4 1 1.5=.8 1=.9
job count kind kelvin 4 4 1 1=.9
job box charge .75 3 2.5 2.45 2.4 2.35 2.3 2
job nostep
cat "$CO_OUT"/log/seat_check_*.txt
