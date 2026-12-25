"""Line Q822 (section 9HB): the node on rings of 4, 6 and 8 voxels, a stand-in in one dimension. Writes out/ring_L_g_sector.json.
Four strands, one state a voxel on each, hop 1, half filled; the node takes one wave from each strand on one voxel, or gives them back.
Exact lowest levels. A sector is the number of waves each strand has beyond the least filled one. The ring closes with a minus for 4 and 8 voxels.
Run as: python3 gr_ring.py 6 2 0000 (voxels, node in hops, sector), or: python3 gr_ring.py all 4 (every sector of a small ring)"""
import itertools, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


class Strand:
    """All fillings of one strand on a ring: hops, ripple of the hops, ripple of the filling, and taking a wave out at a voxel."""

    def __init__(self, L, dtype):
        self.L, close = L, -1 if L % 4 == 0 else 1
        self.b = [[s for s in range(1 << L) if bin(s).count('1') == n] for n in range(L + 1)]
        ix = [{s: i for i, s in enumerate(b)} for b in self.b]
        self.hop, self.wavy, self.rip, self.out = [], [], [], []
        for n, b in enumerate(self.b):
            K, Kw = np.zeros((len(b),) * 2, dtype), np.zeros((len(b),) * 2, dtype)
            for j, s in enumerate(b):
                for x in range(L):
                    y = (x + 1) % L
                    if s >> x & 1 and not s >> y & 1:
                        t = s ^ (1 << x) ^ (1 << y)
                        sg = 1. if y else close * (-1.) ** (n - 1)
                        i = ix[n][t]
                        K[i, j] -= sg; K[j, i] -= sg
                        Kw[i, j] += (-1) ** x * sg; Kw[j, i] += (-1) ** x * sg
            self.hop.append(K); self.wavy.append(Kw)
            self.rip.append(np.array([sum((-1) ** x for x in range(L) if s >> x & 1) for s in b], float))
            self.out.append([] if n == 0 else [tuple(np.array(q) for q in zip(*[(j, ix[n - 1][s ^ (1 << x)], (-1) ** bin(s & ((1 << x) - 1)).count('1')) for j, s in enumerate(b) if s >> x & 1])) for x in range(L)])


class Ring:
    def __init__(self, L, g, sector, dtype=np.float64):
        self.S, self.L, self.g, self.dt = Strand(L, dtype), L, g, dtype
        self.fill = [tuple(n + d for d in sector) for n in range(L + 1 - max(sector))]
        self.shape = [tuple(len(self.S.b[N]) for N in f) for f in self.fill]
        self.cut = np.cumsum([0] + [int(np.prod(s)) for s in self.shape])
        self.size = int(self.cut[-1])

    def parts(self, v):
        return [v[a:b].reshape(s) for a, b, s in zip(self.cut, self.cut[1:], self.shape)]

    def along(self, which, v, out):
        """Act with a table on each strand in turn and add up."""
        for f, T, R in zip(self.fill, self.parts(v), self.parts(out)):
            for s in range(4):
                K = which[f[s]]
                if K.shape[0] == 1 and not K.any():
                    continue
                pre, c, post = int(np.prod(T.shape[:s])), T.shape[s], int(np.prod(T.shape[s + 1:]))
                if s == 3:
                    R += (T.reshape(-1, c) @ K).reshape(T.shape)
                else:
                    R += np.matmul(K, T.reshape(pre, c, post)).reshape(T.shape)
        return out

    def H(self, v):
        out = self.along(self.S.hop, v, np.zeros_like(v))
        P, Q = self.parts(v), self.parts(out)
        for k in range(1, len(self.fill)):
            for x in range(self.L):
                o = [self.S.out[N][x] for N in self.fill[k]]
                a, b = np.ix_(*[q[0] for q in o]), np.ix_(*[q[1] for q in o])
                sg = self.g * np.einsum('i,j,k,l->ijkl', *[q[2].astype(self.dt) for q in o])
                Q[k - 1][b] += sg * P[k][a]
                Q[k][a] += sg * P[k - 1][b]
        return out


def dot(a, b):
    return float(sum(np.dot(a[i:i + 2 ** 20].astype(np.float64), b[i:i + 2 ** 20].astype(np.float64)) for i in range(0, len(a), 2 ** 20)))


def lowest(R, seed=0, away=(), vector=False, most=160, tol=2e-6):
    """Lowest level of a sector (three-term Lanczos), kept clear of the given states; with its state on request (second pass)."""
    def start():
        v = np.random.default_rng(seed).normal(size=R.size).astype(R.dt)
        return clean(v)

    def clean(v):
        for u in away:
            v -= np.asarray(dot(u, v), R.dt) * u
        n = np.sqrt(dot(v, v))
        v /= np.asarray(n, R.dt)
        return v
    if R.size - len(away) < 2:
        v = start()
        return dot(v, R.H(v)), v, 1
    a, b, old = [], [], 9e9
    for go in range(2 if vector else 1):
        v, last = start(), None
        if go:
            c = np.linalg.eigh(np.diag(a) + np.diag(b[:len(a) - 1], 1) + np.diag(b[:len(a) - 1], -1))[1][:, 0]
            G = np.zeros_like(v)
        for m in range(most if not go else len(a)):
            if go:
                G += np.asarray(c[m], R.dt) * v
                if m == len(a) - 1:
                    break
            w = R.H(v)
            al = dot(v, w) if not go else a[m]
            w -= np.asarray(al, R.dt) * v
            if last is not None:
                w -= np.asarray(b[m - 1], R.dt) * last
            for u in away:
                w -= np.asarray(dot(u, w), R.dt) * u
            be = float(np.sqrt(dot(w, w)))
            if not go:
                a.append(al); b.append(be)
                e = float(np.linalg.eigvalsh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))[0])
                if be < 1e-7 or (m > 6 and abs(e - old) < tol * .02):
                    break
                old = e
            last, v = v, w / np.asarray(be, R.dt)
    if vector:
        G /= np.asarray(np.sqrt(dot(G, G)), R.dt)
    return e, (G if vector else None), len(a)


def ripples(R, G):
    """Squares of the shares of the three ripples with a period of two voxels, per voxel: filling alike on all strands, filling odd between two strands, hops."""
    alike = odd = 0.
    for f, T in zip(R.fill, R.parts(G)):
        m = [R.S.rip[N] - (0 if R.L % 2 == 0 else .5) for N in f]
        p = T.astype(np.float64) ** 2
        tot = m[0][:, None, None, None] + m[1][:, None, None] + m[2][:, None] + m[3]
        alike += float((p * tot ** 2).sum())
        odd += float((p.sum((2, 3)) * (m[0][:, None] - m[1]) ** 2).sum())
    B = R.along(R.S.wavy, G, np.zeros_like(G))
    return dict(filling=alike / R.L ** 2, filling_odd=odd / R.L ** 2, hops=dot(B, B) / R.L ** 2)


def work(L, g, sector, dtype=np.float64):
    t0 = time.time()
    R = Ring(L, g, sector, dtype)
    out = dict(L=L, g=g, sector=sector, states=R.size)
    if sector == (0, 0, 0, 0):
        e, G, steps = lowest(R, vector=True)
        out.update(lowest=e, steps=steps, **{'ripple_' + k: v for k, v in ripples(R, G).items()})
        r = R.H(G)
        out['miss'] = float(np.sqrt(max(0., dot(r, r) - 2 * e * dot(G, r) + e * e)))
        e2, _, s2 = lowest(R, seed=1, away=(G,))
        out.update(second=e2, steps_second=s2)
    else:
        e, _, steps = lowest(R)
        out.update(lowest=e, steps=steps)
    out['seconds'] = round(time.time() - t0, 1)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'all':
        L = int(sys.argv[2])
        top = int(sys.argv[3]) if len(sys.argv) > 3 else L
        rows = []
        for g in (0., 2., 4.):
            for d in itertools.product(range(top + 1), repeat=4):
                if min(d) == 0 and list(d) == sorted(d, reverse=True):
                    rows.append(work(L, g, d))
        json.dump(rows, open(os.path.join(HERE, 'out', f'ring_{L}_all.json'), 'w'), indent=1)
        for g in (0., 2., 4.):
            r = [x for x in rows if x['g'] == g]
            e0 = [x for x in r if x['sector'] == (0, 0, 0, 0)][0]
            print(L, g, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in e0.items()})
            print('  cost', sorted([(round(x['lowest'] - e0['lowest'], 4), ''.join(map(str, x['sector']))) for x in r if x is not e0] + [(round(e0['second'] - e0['lowest'], 4), '0000 next')])[:9])
    else:
        L, g, d = int(sys.argv[1]), float(sys.argv[2]), tuple(int(c) for c in sys.argv[3])
        r = work(L, g, d, np.float32 if L == 8 else np.float64)
        json.dump(r, open(os.path.join(HERE, 'out', f'ring_{L}_{g:g}_{sys.argv[3]}.json'), 'w'), indent=1)
        print(r)
