#!/bin/sh
# Runs both quick looks again; usage: sh hd_all.sh [folder for the outputs]
set -e
cd "$(dirname "$0")"
[ -n "$1" ] && export HD_OUT="$1"
PY=${PY:-python3}
mkdir -p "${HD_OUT:-out}"
$PY -B hd_across.py | tee "${HD_OUT:-out}/across.txt"
$PY -B hd_quiet.py | tee "${HD_OUT:-out}/quiet.txt"
