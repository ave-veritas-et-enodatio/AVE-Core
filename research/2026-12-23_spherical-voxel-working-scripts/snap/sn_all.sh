#!/bin/sh
# Everything of this folder, some 40 seconds on four cores: sh sn_all.sh. The later ones read what the earlier ones wrote.
cd "$(dirname "$0")" && mkdir -p out
for x in hold core stop tremble; do python3 sn_$x.py > out/$x.txt & done
wait
python3 sn_check.py > out/check.txt && python3 sn_ledger.py > out/ledger.txt && python3 sn_picture.py
