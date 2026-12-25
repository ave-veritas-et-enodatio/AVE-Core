"""Added after the lines were worked: (1) the tie between spin sign and strip twist in all 48 ways to make three different half turns;
(2) local lowest places on four ports away from the electron's cone."""
import json, itertools, sys
import numpy as np
from ha_lib import *
import ha_quat_fn as Q

out = {}
part = sys.argv[1]
if part == 'strip':
    n4 = ports(4); E = np.eye(3)
    view = np.array([0.31, 0.77, 0.55])
    tab = []
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            seq = [(E[a], s * np.pi) for a, s in zip(perm, sg)]
            u = s0
            for a, g in seq:
                u = Q.spin_turn(a, g) @ u
            tw = [Q.link(*Q.edges(n4[j], seq, m=700), view) for j in range(4)]
            tab.append(dict(order=''.join('xyz'[p] for p in perm), sense=list(sg), spin=float(np.real(u[0, 0])), twists=tw,
                            agree=all((abs(t) % 2 == 1) == (np.real(u[0, 0]) < 0) for t in tw)))
    out = dict(cases=len(tab), agree=sum(t['agree'] for t in tab), minus=sum(t['spin'] < 0 for t in tab), all_right_handed={t['order']: t['spin'] for t in tab if t['sense'] == [1, 1, 1]}, table=tab)
    json.dump(out, open('out/more_strip.json', 'w'), indent=1, default=float)
    print({k: v for k, v in out.items() if k != 'table'})
else:
    n4 = ports(4)
    def near(K, S):
        ph = np.repeat(np.exp(-1j * (K @ n4.T)), 2, axis=1)
        W = (ph.conj()[:, :, None] * S[None]) @ (ph[:, :, None] * S[None])
        return np.min(abs(np.angle(np.linalg.eigvals(W))), axis=1) / 2
    T = np.array([n4[0] - n4[i] for i in (1, 2, 3)])
    Bm = 2 * np.pi * np.linalg.inv(T).T
    SH = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ Bm
    shortest = lambda K: np.min(np.linalg.norm(K[:, None, :] + SH[None], axis=2), axis=1)
    rng = np.random.default_rng(1)
    rows = []
    M0 = 300
    for m in range(1, 10):
        S = S_two_part(n4, 1, -1, np.exp(1j * np.pi * 0.1 * m))
        P = rng.random((M0, 3)) @ Bm
        val = near(P, S)
        steps = [0.12] * 80 + [0.05] * 80 + [0.02] * 60 + [0.02 * 0.8 ** i for i in range(60)]
        for step in steps:                                        # each start walks downhill by itself
            q = P + rng.normal(size=P.shape) * step
            v = near(q, S); up = v < val
            P[up] = q[up]; val[up] = v[up]
        s = shortest(P)
        into = s < 0.05                                               # on the electron's own cone
        rows.append(dict(delta3_over_pi=round(0.1 * m, 1), starts=M0, ran_into_the_electron=int(into.sum()), off_the_cone=float(np.max(abs(val[into] / (s[into] / 3) - 1))), stopped_elsewhere=int((~into).sum()),
                         lowest_stop=(float(val[~into].min()) if (~into).any() else None),
                         its_kd=(float(s[~into][np.argmin(val[~into])]) if (~into).any() else None)))
    out = dict(rows=rows)
    json.dump(out, open('out/more_four.json', 'w'), indent=1, default=float)
    print(json.dumps(rows))
