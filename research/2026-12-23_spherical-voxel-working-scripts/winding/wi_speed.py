"""Q2617. The speeds of the two hands at long waves against the closed forms, on three nets and at all settings; does the slow one ever stop? Writes out/speed.json."""
import numpy as np
from wi_net import ANGLES, INNER, NETS, TIES, Net, order, save, spin

rng = np.random.default_rng(5)
out = {}
for name in NETS:
    net = Net(name)
    z = net.z
    worst, slow, least, count, helper, others = {'one': 0., 'both': 0.}, {'one': [], 'both': []}, [], *({'one': set(), 'both': set()} for _ in range(3))
    for deg in ANGLES:
        for g in TIES:
            for E0 in INNER:
                x = np.radians(deg)
                y, q = z * g * g * np.sin(x) / E0, z * g * g * np.sin(2 * x) / E0
                want = {'one': [z / 3 * abs(1 + s * y * np.exp(1j * x)) ** 2 / (1 + (y / g) ** 2) for s in (1, -1)],
                        'both': [z / 3 / ((1 + s * q) ** 2 + 2 * (y / g) ** 2) for s in (1, -1)]}
                n = rng.normal(size=3)
                n /= np.linalg.norm(n)
                for sort, kind in (('one', 'one opposite'), ('both', 'both, plus and minus against each other')):
                    # the speeds are read from the change of the levels between k = nought and a small k, in the space of the levels at nought (first order, exact)
                    on, d, M = net.table(order(net, kind, x, g, E0))
                    H0 = on + M.sum(0) + M.sum(0).conj().T
                    dH = 1j * np.tensordot(d @ n, M, 1)
                    dH = dH + dH.conj().T
                    e, v = np.linalg.eigh(H0)
                    v = v[:, abs(e) < 1e-9 * max(1, abs(e).max())]
                    count[sort].add(v.shape[1])
                    w, u = np.linalg.eigh(v.conj().T @ dH @ v)
                    up = [i for i in range(len(w)) if w[i] > 0]
                    t = np.sort(want[sort])[::-1]
                    mine = []                                       # the two waves of the closed form; the mirror net has more weightless waves at this point
                    for c in t:
                        mine.append(min((i for i in up if i not in mine), key=lambda i: abs(w[i] - c)))
                    worst[sort] = max(worst[sort], float(np.max(np.abs(w[mine] - t) / t)))
                    slow[sort].append(float(w[mine[1]] / w[mine[0]]))
                    others[sort] |= {round(float(w[i]) / (z / 3), 6) for i in up if i not in mine}
                    if sort == 'one':
                        least.append(slow[sort][-1] / np.tan(x / 2) ** 2)
                    # which hand is the fast one: the spin along the way of the wave with energy above nought
                    m = v @ u
                    turn = np.kron(np.eye(len(m) // 2), spin(n))
                    helper[sort].add(tuple(int(np.sign(np.real(m[:, i].conj() @ turn @ m[:, i]))) for i in mine))
    out[name] = {'settings': len(slow['one']), 'weightless levels at the long-wave point': {k: sorted(v) for k, v in count.items()},
                 'largest miss of the closed form, as a share: one level, both levels': [worst['one'], worst['both']],
                 'slow over fast, one level: least, middle, most': [min(slow['one']), float(np.median(slow['one'])), max(slow['one'])],
                 'slow over fast, both levels: least, middle, most': [min(slow['both']), float(np.median(slow['both'])), max(slow['both'])],
                 'one level: least of (slow over fast) over tan^2(x/2)': float(min(least)),
                 'more weightless waves there, speed against a bare wave': {k: sorted(v) for k, v in others.items()},
                 'spin along the way, fast and slow wave: signs found': {k: sorted(v) for k, v in helper.items()}}
save('speed', out)
