#!/bin/sh
# Everything for Q2098 to Q2099c, about a minute on four cores. Run in this folder.
set -e
python3 pm_pairs.py 4 > out/pairs.txt
python3 pm_rest.py > out/rest.txt
python3 pm_between.py > out/between.txt
