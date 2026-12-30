"""DOES THE FOLD HOLD WITH A FORCE ON THE LINKS, TOO? (2026-12-30) A box of 4 x 4 x 4 steps that closes on itself, 32 places in a layer, four layers, a random phase on every link of one side
and the mirror image of it on the other side (links through the mirror carry none). That's what one draw of light's noise looks like to an electron. Same question as in fold_by_hand.py: may a number
under nought turn up in the table of chances across the mirror? The old argument (Osterwalder and Seiler 1978, from memory) says no wherever every link through the mirror is square to it: what crosses
is then (1 - spin along time) / 2, half of the wave, whatever goes on beside the mirror. Borrowed: that argument, the step rule, a phase as the force.   python3 -I fold_with_a_force.py"""
import numpy as np, itertools
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1.0, -1.0]).astype(complex)
g = [np.kron(sy, s) for s in (sx, sy, sz)] + [np.kron(sz, s0)]; one = np.eye(4); r2 = 2**.5; N = 4
def half(n, area): return area * (sum(n[m] * g[m] for m in range(4)) - one) / 2
def run(kind, strength, rng):
    """kind 'fold': layers 0 1 | 1' 0', the middle joint a fold. kind 'none': layers 0 1 2 3 of the plain 24 links, mirror between 1 and 2 (its own mirror: places x go to x)"""
    par = [0, 1, 1, 0] if kind == 'fold' else [0, 1, 0, 1]; place = [(j, *x) for j in range(4) for x in itertools.product(range(N), repeat=3) if (sum(x) + par[j]) % 2 == 0]; num = {p: i for i, p in enumerate(place)}
    D = np.zeros((4 * len(place),) * 2, complex); b = lambda p: slice(4 * num[p], 4 * num[p] + 4); ph = {}
    def phase(p, q):                                               # one random phase a link, mirrored on the far side
        if kind != 'fold': return ph.setdefault((p, q), np.exp(1j * strength * rng.normal())) if (q, p) not in ph else np.conj(ph[(q, p)])
        m = lambda r: (3 - r[0], *r[1:])
        if p[0] + q[0] == 3 and p[0] != q[0]: return 1.0
        if p[0] >= 2: return phase(m(p), m(q))
        return np.conj(ph[(q, p)]) if (q, p) in ph else ph.setdefault((p, q), np.exp(1j * strength * rng.normal()))
    inl = [(si, sj, i, j) for i, j in itertools.combinations(range(3), 2) for si in (1, -1) for sj in (1, -1)]
    joint = {0: 's', 1: 'f' if kind == 'fold' else 's', 2: 's'}
    for p in place:
        j, x = p[0], p[1:]; J = (joint.get(j - 1, 'f'), joint.get(j, 'f')); area = sum(r2 / 4 if t == 'f' else r2 / 6 for t in J); D[b(p), b(p)] += sum((1.0 if t == 'f' else r2) for t in J) * one
        for si, sj, a, c in inl:
            y = list(x); y[a] = (y[a] + si) % N; y[c] = (y[c] + sj) % N; q = (j, *y); n = [0] * 4; n[a] = si / r2; n[c] = sj / r2; D[b(p), b(q)] += half(n, area) * phase(p, q); D[b(p), b(p)] += area / 2 * one
        for d in (1, -1):
            t = joint.get(j if d == 1 else j - 1, None)
            if t == 'f': q = (j + d, *x); D[b(p), b(q)] += half([0, 0, 0, d], 2) * phase(p, q)
            elif t == 's':
                for a in range(3):
                    for s in (1, -1): y = list(x); y[a] = (y[a] + s) % N; q = (j + d, *y); n = [0, 0, 0, d / r2]; n[a] = s / r2; D[b(p), b(q)] += half(n, r2 / 3) * phase(p, q)
    G = np.linalg.inv(D)
    lo = [p for p in place if p[0] <= 1]; hi = [(3 - p[0], *p[1:]) for p in lo]; T = np.block([[G[b(q), b(p)] @ g[3] for p in lo] for q in hi]); e = np.linalg.eigvalsh((T + T.conj().T) / 2); return e[0] / np.abs(e).max(), np.abs(T - T.conj().T).max() / np.abs(T).max()
rng = np.random.default_rng(1230)
for st in (0.0, 0.3, 1.0, 3.0):
    q = [run('fold', st, rng) for _ in range(3)]; print(f'phase on a link spread by {st:.1f} rad, 3 draws: lowest number over the largest {min(x[0] for x in q):+.1e}, not its own mirror by {max(x[1] for x in q):.0e}')
