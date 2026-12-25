"""Which answers of a four-port voxel without a store carry light along contacts cleanly? Added after the lines, to close mp_cells.py part (c).

Eight numbers come in at four contacts (two crosswise parts each). Light's long waves use six: they fix the answer to +1 for the three electric and -1 for the
three magnetic patterns. Two patterns are left over. A voxel without a store and with real answers may answer those two by any turn or mirror of a plane.
Every pair of such answers, one for voxel A and one for voxel B, is tried here: mirrors (alike both ways through) and turns (not alike, save by 0 and by half a turn)."""
import itertools
import json
import numpy as np
from mp_lib import *
from mp_real import parts

PE, PH, Q = parts(N4); rest = np.eye(8) - PE - PH; base = PE - PH
w, vv = np.linalg.eigh((Q @ rest @ Q.conj().T).real); b2 = Q.conj().T @ vv[:, w > .5]      # two real left-over patterns
e = [[np.outer(b2[:, i], b2[:, j].conj()) for j in range(2)] for i in range(2)]
Z, X, J = e[0][0] - e[1][1], e[0][1] + e[1][0], e[0][1] - e[1][0]
assert np.linalg.norm(J @ J + rest) < 1e-12
real = lambda S: float(abs((Q @ S @ Q.conj().T).imag).max()); recip = lambda S: float(abs((Q @ S @ Q.conj().T) - (Q @ S @ Q.conj().T).T).max())
ang = lambda n: np.arange(n) * 2 * np.pi / n
answers = [(('mirror', round(float(np.degrees(t)))), np.cos(t) * Z + np.sin(t) * X) for t in ang(12)] + [(('turn', round(float(np.degrees(t)))), np.cos(t) * rest + np.sin(t) * J) for t in ang(12)]
dd = np.vstack([dirs(10, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
kds = (0.02, 0.04, 0.08)
go = {(kd, i): Q.conj().T @ np.kron(np.diag(np.exp(-1j * kd * (N4 @ u))), np.eye(3)) @ Q for kd in kds for i, u in enumerate(dd)}


def look(MA, MB):
    SA, SB = base + MA, base + MB; n, miss, split = 0, [], []
    for kd in kds:
        a = []; s = 0
        for i in range(len(dd)):
            D = go[kd, i]
            l = -np.angle(np.linalg.eigvals(D.conj() @ SB @ D @ SA)) / (2 * kd)       # two hops, back at the same kind of voxel
            run = l[(abs(l) < 4) & (abs(l) > 0.02)]; n = max(n, len(run)); a += list(abs(run)); f = run[run > 0]; s = max(s, f.max() - f.min())
        miss.append(max(abs(np.array(a) - .5))); split.append(s)
    return n / 2, slope(kds, miss), miss[0], split[0]


if __name__ == "__main__":
    out = {}; rows = []
    for (na, MA), (nb, MB) in itertools.product(answers, repeat=2):
        w8 = look(MA, MB); rows.append((na, nb, *w8))
    two = [r for r in rows if r[2] == 2]; clean = [r for r in two if r[4] < 1e-4]
    alike = lambda q: q[0] == 'mirror' or q[1] in (0, 180)
    both = [r for r in rows if alike(r[0]) and alike(r[1])]
    out['pairs_tried'] = len(rows); out['two_waves_only'] = len(two)
    out['clean: two waves, equal in speed, miss of second order'] = [dict(A=r[0], B=r[1], power=r[3], miss_at_0_02=r[4], split_at_0_02=r[5]) for r in clean]
    out['alike_both_ways_through'] = dict(pairs=len(both), with_two_waves=len([r for r in both if r[2] == 2]), clean=len([r for r in both if r in clean]),
                                          least_miss_at_0_02_of_those_with_two_waves=min([r[4] for r in both if r[2] == 2], default=None))
    out['A keeps both, B turns both over'] = dict(zip(('waves', 'power', 'miss_at_0_02', 'split_at_0_02'), look(rest, -rest)))
    out['checks'] = dict(real=max(real(base + M) for _, M in answers), mirrors_alike=max(recip(base + M) for q, M in answers if q[0] == 'mirror'), a_turn_by_90_not=recip(base + J))
    json.dump(out, open('out/answers.json', 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1, default=float)[:6000])
