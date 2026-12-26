#!/bin/sh
# Everything for Q2098 to Q2099c, about two minutes on four cores. Run in this folder. pm_between, pm_hand, pm_sorts and pm_picture were added after the fixed lines, pm_every_price after the result.
set -e
python3 pm_pairs.py 4 > out/pairs.txt
python3 pm_rest.py > out/rest.txt
python3 pm_between.py > out/between.txt
python3 pm_hand.py > out/hand.txt
python3 pm_sorts.py > out/sorts.txt
python3 pm_every_price.py > out/every_price.txt
python3 pm_picture.py
