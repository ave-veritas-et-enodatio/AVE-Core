#!/bin/sh
# all runs of test 12, a minute and a half on four cores; stops at the first script that fails. Python with numpy, scipy and matplotlib; the first argument is the interpreter
P=${1:-python3}
cd "$(dirname "$0")" || exit 1
mkdir -p out
( set -e
$P ns_fall.py
$P ns_flash.py
$P ns_index.py
$P ns_polar.py
$P ns_teams.py
$P ns_offset.py
$P ns_check.py
$P ns_lines.py
$P ns_picture.py ) > out/all.log 2>&1
s=$?
cat out/all.log
exit $s
