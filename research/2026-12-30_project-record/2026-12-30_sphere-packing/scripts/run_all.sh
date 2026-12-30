#!/bin/sh
# Runs every script one after the other, from this folder. PY needs numpy, scipy, mpmath and (for several_exact.py) sympy. About two minutes.
cd "$(dirname "$0")" || exit 1; OUT="${1:-../out}"; PY="${PY:-python3}"; export OPENBLAS_NUM_THREADS=2; mkdir -p "$OUT"
for s in constants circuit gauss_proof ties lp_bound ours sort_ours netnumbers srs_check pushing directions longer_links several_voxels several_exact light_on_kelvin light_exact light_next_step counter_case bench_try t9_faults lag_on_bench lag_faults t9_now coil_share; do
  a=$(date +%s); "$PY" $s.py > "$OUT/$s.txt" 2>&1; echo "$s: exit $? in $(( $(date +%s) - a )) s"
done
