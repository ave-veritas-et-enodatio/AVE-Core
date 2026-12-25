"""Section 9HC, the second ways. Writes out/check.json. Run as: python3 tw_check.py
1 the seam: 4 voxels a side, all levels of the whole coat at once, against the levels tw_seam.py finds with its short way
2 one voxel: eight kinds that act alike are eight quanta in five boxes, 495 states, all levels
3 the price: the same small turn on whole nets of 8 and 10 voxels a side, against the cell of 2 x 2 x 2; and the cost of the round against the price of a small turn
4 how far the round takes the lowest waves of either hand off their level (behind the right-handed clause of Q830)"""
import importlib.util, itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tw_seam, tw_price
res = {}

# 1
S = tw_seam.S
def whole(N, U, y):
    """The coat written out place by place: sheet, hand (0 left, 1 right), voxel, spin, label value."""
    ns, n = tw_seam.NS, N**3
    X, nb = tw_seam.box(N)
    T = [np.eye(n)[b] for b in nb]
    kin = sum(np.kron((t - t.T) / 2j, s) for t, s in zip(T, S))
    m = np.kron(3 * np.eye(n) - sum((t + t.T) / 2 for t in T), np.eye(4))
    kin = np.kron(kin, np.eye(2))
    H = np.zeros((2 * ns * 4 * n,) * 2, complex)
    b = lambda s, h: slice((2 * s + h) * 4 * n, (2 * s + h + 1) * 4 * n)
    M = [U[i, 0] * np.eye(2) + 1j * sum(U[i, j + 1] * S[j] for j in range(3)) for i in range(n)]
    for s in range(ns):
        H[b(s, 0), b(s, 0)], H[b(s, 1), b(s, 1)] = -kin, kin
        H[b(s, 0), b(s, 1)] = H[b(s, 1), b(s, 0)] = m
        t = (s + 1) % ns
        link = np.eye(4 * n, dtype=complex)
        if s == tw_seam.NA - 1:
            link = np.zeros((4 * n, 4 * n), complex)
            for i in range(n):
                link[4 * i:4 * i + 4, 4 * i:4 * i + 4] = y * np.kron(np.eye(2), M[i])
        H[b(s, 1), b(t, 0)] = link
        H[b(t, 0), b(s, 1)] = link.conj().T
    return H
q = tw_seam.Seam(4)
worst = 0.
for kind in ('step', '0', '0.4'):
    U = tw_seam.field(4, kind, 0, q.nb, q.X)
    for y in (.5, 1.5, 4.):
        q.put(U, y)
        a = np.sort(abs(q.low()[0]))
        b = np.sort(abs(np.linalg.eigvalsh(whole(4, U, y))))[:len(a)]
        m = 1 if kind == 'step' else len(a)                    # in step many levels coincide, and the short way does not list every copy
        worst = max(worst, abs(a - b)[:m].max())
        print('seam, 4 voxels,', kind, 'grip', y, 'short way', a[:3].round(6), 'all levels', b[:3].round(6))
res['seam_worst_difference'] = float(worst)

# 2
st = [s for s in itertools.product(range(9), repeat=5) if sum(s) == 8]
ix = {s: i for i, s in enumerate(st)}
H = np.zeros((len(st),) * 2)
for a in range(4):
    P = np.zeros_like(H)
    for s, i in ix.items():
        for x, z in ((a, 4), (4, a)):                          # a quantum from box z to box x
            if s[z]:
                t = list(s)
                t[z] -= 1
                t[x] += 1
                P[ix[tuple(t)], i] += np.sqrt(s[z] * (s[x] + 1))
    H -= P @ P
lv, ct = np.unique(np.round(np.linalg.eigvalsh(H), 8), return_counts=True)
res['voxel'] = dict(states=len(st), levels=[(float(a), int(b)) for a, b in zip(lv, ct)][:5])
print('one voxel, 495 states:', res['voxel']['levels'])

# 3 and 4
res['price'], res['round'], res['pull'] = [], [], []
kap = json.load(open(os.path.join(HERE, 'out', 'price.json')))['W']['stiffness']
for N in (8, 10, 12):
    sys.argv = ['x', str(N)]
    spec = importlib.util.spec_from_file_location(f'sp{N}', os.path.join(HERE, 'tw_spread.py'))
    sp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sp)
    tw = sp.tw
    n = N**3
    # whole net with the same small turn at every contact along the first side: build D and G by hand from the free ones
    def turned(w):
        T = []
        for j in range(3):
            e = np.zeros(3, int)
            e[j] = 1
            t = np.zeros((n, n), complex)
            t[np.arange(n), tw.IDX(tw.X + e)] = np.where(tw.X[:, j] == N - 1, -1, 1) * np.exp(1j * w * (j == 0))
            T.append(t)
        eta = [np.ones(n), (-1.) ** tw.X[:, 0], (-1.) ** (tw.X[:, 0] + tw.X[:, 1])]
        D = sum(eta[j][:, None] * (-.5j * (T[j] - T[j].conj().T)) for j in range(3))
        C = [(t + t.conj().T) / 2 for t in T]
        om = tw_price.OM[[tw_price.IX[tuple(x % 2)] for x in tw.X]]
        return D, om[:, None] * sum(C[p[0]] @ C[p[1]] @ C[p[2]] for p in tw_price.PERM) / 6
    D0, G0 = turned(0.)
    I = np.eye(n)
    PR = (I + G0) / 2
    def sea(w):
        t = 0.
        for s in (1, -1):
            D, G = turned(s * w)
            PL = (I - G) / 2
            e = np.linalg.eigvalsh(PL @ D @ PL + PR @ D0 @ PR)
            t += e[e < 0].sum()
        return t / n
    for w in {8: (.1, .2), 10: (.1,), 12: ()}[N]:
        a, b = sea(w) - sea(0.), tw_price.sea(N // 2, w, True) - tw_price.sea(N // 2, 0., True)
        res['price'].append(dict(N=N, w=w, whole_net=a, cell=b))
        print('price, net', N, 'w', w, ': whole net', a, 'cell', b)
    # cost of the round against half the price times the sum of all turns squared
    a, b = tw.lump(tw_spread_kind := sp.KIND)
    s2 = 0.
    for j in range(3):
        e = np.zeros(3, int)
        e[j] = 1
        y = tw.IDX(tw.X + e)
        A = a * a[y] + (b * b[y]).sum(1)
        s2 += (np.arccos(np.clip(A, -1, 1)) ** 2).sum()
    d = json.load(open(os.path.join(HERE, 'out', f'spread_{N}.json')))
    cost = d['spread'][-1][2] - d['spread'][0][2]
    res['round'].append(dict(N=N, cost=cost, by_the_price=kap / 2 * s2, back_on_the_voxel=d['on_voxel'][-1][2] - d['on_voxel'][0][2]))
    print('round, net', N, ': cost', cost, ', half the price times all turns squared', kap / 2 * s2, ', label on the voxel', res['round'][-1]['back_on_the_voxel'])
    # lowest waves of either hand: how much of H - E0 they feel at the end of the round
    H0, G, _ = sp.spread(0.)
    e, v = np.linalg.eigh(H0)
    low = v[:, abs(e - e[e > 0].min()) < 1e-6]
    h, u = np.linalg.eigh(low.conj().T @ (G @ low))
    low = low @ u
    for l in (.5, 1.):
        H1 = sp.spread(l)[0]
        r = np.linalg.norm(H1 @ low - low * e[e > 0].min(), axis=0)
        row = dict(N=N, lam=l, left=float(np.sqrt((r[h < -.5]**2).mean())), right=float(np.sqrt((r[h > .5]**2).mean())))
        res['pull'].append(row)
        print('pull on the lowest waves', row)
json.dump(res, open(os.path.join(HERE, 'out', 'check.json'), 'w'), indent=1)
