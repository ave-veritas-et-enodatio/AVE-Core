"""Line Q825 (section 9HC): a coat of cubic sheets whose far sheet is sealed voxel by voxel. Which weightless waves are left on the far side, and of which hand?
H(k) = tau_z sigma.sin k, and between the two hands sum(1 - cos k) on a sheet and one hop from the right-handed part of a sheet to the left-handed part of the next.
Weightless waves can sit only where all three sines vanish. Writes out/seal.json. Run as: python3 tw_seal.py"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
NS = 12
CASES = {'open': [], 'right-handed part sealed': [(NS - 1, 1)], 'whole far sheet sealed': [(NS - 1, 0), (NS - 1, 1)]}


def links(k, ns=NS):
    """The row of links at wave number k; places are (sheet, hand), hand 0 = left, 1 = right."""
    m = sum(1 - np.cos(k))
    C = np.zeros((2 * ns, 2 * ns))
    for s in range(ns):
        C[2 * s, 2 * s + 1] = C[2 * s + 1, 2 * s] = m
        if s + 1 < ns:
            C[2 * s + 1, 2 * s + 2] = C[2 * s + 2, 2 * s + 1] = 1
    return C


def hamiltonian(k, gone, ns=NS):
    keep = [i for i in range(2 * ns) if (i // 2, i % 2) not in gone]
    hand = np.diag([-1., 1.] * ns)
    H = np.kron(hand, sum(np.sin(k[i]) * S[i] for i in range(3))) + np.kron(links(k, ns), np.eye(2))
    ix = [2 * i + a for i in keep for a in (0, 1)]
    return H[np.ix_(ix, ix)], keep


def weightless(corner, gone):
    """Weightless waves at one corner: for each, its hand (from the three velocities) and its mean sheet."""
    k = np.array(corner, float)
    H, keep = hamiltonian(k, gone)
    e, v = np.linalg.eigh(H)
    z = v[:, abs(e) < 1e-6]
    if not z.shape[1]:
        return [], float(np.sort(abs(e))[0])
    sheet = np.repeat([i // 2 for i in keep], 2).astype(float)
    w, u = np.linalg.eigh(z.conj().T @ (sheet[:, None] * z))
    z, out = z @ u, []
    for j in range(0, z.shape[1], 2):
        b = z[:, j:j + 2]
        V = []
        for i in range(3):
            d = np.zeros(3)
            d[i] = 1e-4
            V.append(b.conj().T @ ((hamiltonian(k + d, gone)[0] - hamiltonian(k - d, gone)[0]) / 2e-4) @ b)
        c = np.trace(V[0] @ V[1] @ V[2]) / 2j
        assert abs(c.imag) < 1e-6 and abs(abs(c.real) - 1) < 1e-3, c
        out.append(dict(hand='right' if c.real > 0 else 'left', sheet=float(w[j:j + 2].mean()) + 1))
    return out, 0.


if __name__ == '__main__':
    res = dict(sheets=NS, cases={})
    for name, gone in CASES.items():
        rows = []
        for n in itertools.product((0, 1), repeat=3):
            w, low = weightless(np.pi * np.array(n), gone)
            rows.append(dict(corner=n, waves=w, lowest_if_none=low))
        far = [w for r in rows for w in r['waves'] if w['sheet'] > NS / 2]
        near = [w for r in rows for w in r['waves'] if w['sheet'] <= NS / 2]
        cnt = lambda l: dict(right=sum(w['hand'] == 'right' for w in l), left=sum(w['hand'] == 'left' for w in l))
        at0 = [w for w in rows[0]['waves'] if w['sheet'] > NS / 2]
        # nothing weightless elsewhere: lowest level over a grid that avoids the corners
        g = 2 * np.pi * (np.arange(12) + .5) / 12
        els = min(float(abs(np.linalg.eigvalsh(hamiltonian(np.array(k), gone)[0])).min()) for k in itertools.product(g[:6], repeat=3))
        res['cases'][name] = dict(rows=rows, near=cnt(near), far=cnt(far), far_at_nought=at0, lowest_on_the_grid=els, sine_there=float(np.sqrt(3) * np.sin(g[0])))
        print(name, '| near', cnt(near), '| far', cnt(far), '| far at wave number nought', at0)
        for r in rows:
            print('   ', r['corner'], [(w['hand'], round(w['sheet'], 2)) for w in r['waves']])
    # second way: a small coat in plain space (4 voxels a side, 6 sheets), levels near nought simply counted
    n, ns = 4, 6
    X = np.array(list(itertools.product(range(n), repeat=3)))
    ix = lambda p: (p[:, 0] % n) * n * n + (p[:, 1] % n) * n + p[:, 2] % n
    T = []
    for i in range(3):
        t = np.zeros((n**3, n**3))
        t[np.arange(n**3), ix(X + np.eye(3, dtype=int)[i])] = 1
        T.append(t)
    sinp = [(t - t.T) / 2j for t in T]
    m = sum(np.eye(n**3) - (t + t.T) / 2 for t in T)
    up, L, R = np.eye(ns, k=1), np.diag([1., 0]), np.diag([0, 1.])
    lr = np.array([[0, 1.], [0, 0]])
    hop = np.kron(np.kron(up.T, lr), np.eye(n**3))                         # left part of the next sheet from the right part of this one
    H = np.kron(np.kron(np.kron(np.eye(ns), R - L), np.eye(n**3)), np.eye(2)) @ np.kron(np.eye(2 * ns), sum(np.kron(sinp[i], S[i]) for i in range(3)))
    H = H + np.kron(np.kron(np.kron(np.eye(ns), lr + lr.T), m), np.eye(2)) + np.kron(hop + hop.T, np.eye(2))
    assert abs(H - H.conj().T).max() < 1e-12
    who = np.array([(s, h) for s in range(ns) for h in (0, 1) for _ in range(2 * n**3)])
    res['plain_space'] = {}
    for name, gone in (('open', []), ('right-handed part sealed', [(ns - 1, 1)]), ('whole far sheet sealed', [(ns - 1, 0), (ns - 1, 1)])):
        ok = np.array([tuple(w) not in gone for w in who])
        e = np.sort(abs(np.linalg.eigvalsh(H[np.ix_(ok, ok)])))
        c = int((e < .05).sum())
        res['plain_space'][name] = dict(levels_below_0_05=c, next=float(e[c]))
        print('plain space,', name, ':', c, 'levels below 0.05, the next at', round(float(e[c]), 3))
    json.dump(res, open(os.path.join(HERE, 'out', 'seal.json'), 'w'))
