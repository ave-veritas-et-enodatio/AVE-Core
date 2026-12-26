#!/bin/sh
# Everything of this folder, in four parts of about a minute each: sh sb_all.sh 1, then 2, 3, 4. In this order, since the later ones read what the earlier ones wrote.
cd "$(dirname "$0")" && mkdir -p out
case "$1" in
1) python3 sb_steps.py > out/steps.txt && python3 sb_number.py > out/number.txt && python3 sb_odd.py | sort > out/odd.txt && python3 sb_ends.py > out/ends.txt && python3 sb_star.py > out/star.txt && python3 sb_slide.py > out/slide.txt ;;
2) python3 sb_rivals.py 0 -0.5 -0.6 -0.7 -0.8 -0.88 > out/rivals.txt && python3 sb_map.py > out/map.txt ;;
3) for x in fit one bare joined curve; do python3 sb_open.py $x > out/open_$x.txt || exit 1; done; python3 sb_check.py > out/check.txt ;;
4) for x in least phase leaning; do python3 sb_open.py $x > out/open_$x.txt || exit 1; done; python3 sb_cut.py > out/cut.txt && python3 sb_joint.py > out/joint.txt && python3 sb_ledger.py > out/ledger.txt && python3 sb_picture.py ;;
*) echo "part 1, 2, 3 or 4" ;;
esac
