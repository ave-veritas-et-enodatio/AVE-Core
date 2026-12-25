"""Added after: six ports can keep light clean with real answers, because their left-over parts come in two families; four ports have one family only.
The six-port case is the engineers' 'symmetrical condensed node' (Johns, 1987)."""
import json
import numpy as np
from mp_lib import *
from mp_real import parts, step, N6

out = {}
PE, PH, Q = parts(N6)
one = np.eye(len(PE)); rest = one - PE - PH
# the turn that takes every port to its opposite and turns the field over: even or odd left-over parts
F = np.zeros((18, 18))
for j in range(6):
    op = int(np.argmin(np.linalg.norm(N6 + N6[j], axis=1)))
    F[3 * op:3 * op + 3, 3 * j:3 * j + 3] = -np.eye(3)
F = Q.conj().T @ F @ Q
odd, even = (one + F) / 2 @ rest, (one - F) / 2 @ rest
out['families_on_six_ports'] = [int(round(np.trace(odd).real)), int(round(np.trace(even).real))]
dd = np.vstack([dirs(60, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
for name, s1, s2 in (('+1 and -1', 1, -1), ('-1 and +1', -1, 1)):
    S = PE - PH + s1 * odd + s2 * even
    row = {}
    for kd in (0.02, 0.04, 0.08, 0.16):
        sp, n = [], 0
        for u in dd:
            l = -np.angle(np.linalg.eigvals(step(N6, S, Q, kd * u))) / kd
            run = l[(abs(l) < 3) & (abs(l) > 0.05)]
            n = max(n, len(run)); sp += list(abs(run))
        row[kd] = dict(speeds=[float(min(sp)), float(max(sp))], running_waves=n)
    miss = [max(abs(np.array(row[q]['speeds']) - .5)) for q in row]
    out[name] = dict(at=row, power=slope(list(row), miss) if min(miss) > 1e-12 else None,
                     real_answers=bool(np.abs((Q @ S @ Q.conj().T).imag).max() < 1e-12), entries=sorted(set(np.round((Q @ S @ Q.conj().T).real, 6).ravel().tolist())))
json.dump(out, open('out/real2.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
