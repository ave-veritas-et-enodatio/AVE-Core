#!/bin/bash
# Runs every script of this step, up to three at a time, each with one thread. Outputs go to out/. Needs python3 with numpy, scipy and matplotlib, and gcc for lr_give.c.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run() { printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 's=$(date +%s); python3 {} > /dev/null && echo "{} $(($(date +%s) - s)) s"'; }
run lr_light.py lr_hum.py lr_foam.py lr_slab.py lr_rule.py lr_give.py lr_electron.py          # the fixed lines
run lr_numbers.py lr_hum_added.py lr_rule_added.py lr_cross.py lr_balance.py lr_build.py lr_foam_added.py lr_foam_added2.py lr_soft.py     # lr_numbers.py reads foam.json
run lr_build_added.py lr_numbers_added.py lr_audit.py                                          # these read earlier outputs
run lr_audit_added.py lr_picture.py
