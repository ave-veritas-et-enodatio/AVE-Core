#!/bin/sh
# Works the seven lines Q1831 to Q1837 from the start, four jobs at a time, and writes all numbers to $TW_OUT.
# Usage: TW_OUT=<folder> tw_all.sh <python> [reverse]
set -eu
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHON="$1" HERE="$here"
mkdir -p "$TW_OUT"
jobs() {
  echo tw_count.py
  echo tw_pair.py
  echo tw_tie.py
  for f in "Kelvin 3" "Kelvin 4" "Kelvin 5" "Kelvin 6" 1 2 3 4 5 6 7 8 9 10 "1 400" "2 400"; do echo tw_kind.py $f; done
}
if [ "${2:-}" = reverse ]; then order="tac"; else order="cat"; fi
jobs | $order | xargs -P 4 -L 1 sh -c '"$PYTHON" -B "$HERE/$0" "$@" > "$TW_OUT/$(echo "$0" "$@" | tr " " "_" | sed s/.py//).txt"'
"$PYTHON" -B "$here/tw_limits.py" > "$TW_OUT/tw_limits.txt"
