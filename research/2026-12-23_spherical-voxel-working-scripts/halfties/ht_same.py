"""Q1854: halves that exclude give the same hardware. Q1855: the trade through one voxel with one line. 25 s"""
from ht_common import *
rng = np.random.default_rng(1854); res = {}; worst = 0
for size in (4, 5):
    for make in 'ABC':
        F = Foam(size, make).space(places(size, 2)).build(); big = 0
        for _ in range(4 if size == 4 else 1):
            g = rng.uniform(.5, 1.5, len(F.se)); t = rng.uniform(.5, 1.5, len(F.w)); big = max(big, abs(np.linalg.eigvalsh(F.H(g, t).toarray())-np.linalg.eigvalsh(F.H(g, t, exclude=True).toarray())).max())
        n = int((F.ro < 0).sum()); res['%d%s' % (size, make)] = [F.D, n, len(F.ro), big]; worst = max(worst, big)
        print('%d voxels, make %s, %d states, %d of %d entries of the moves change sign: all levels, with halves that change places with a plus and with a minus, agree to %.0e' % (size, make, F.D, n, len(F.ro), big), flush=True)
print('Q1854', 'holds' if worst < 1e-9 else 'FAILS', flush=True)
def trade(d, make):
    """d: directions of three ports a, b, c. One electron s on the voxel, its line leads through b to the other electron t.
    First way: s out through a, t in from b, t out through c. Second way: s out through c, t in from b, t out through a. Then the second way backward.
    A tie of two ports is one and the same state, whichever of its two ends one reads it from: first index at the port named first."""
    a, b, c = 0, 1, 2
    def K(x, y):
        if x > y: return K(y, x).T
        v = d[y]-d[x]; return (EPS if make == 'plain' else dot(v/np.linalg.norm(v))@EPS)/np.sqrt(2)
    def leave(x, y): return np.einsum('st,tu->us', K(x, y).conj(), (EPS if make == 'plain' else dot(d[y])@EPS)/np.sqrt(2))   # half at x with spin s, wall y lit, x and y tied: spin u beyond y
    def enter(x, y): return leave(y, x).conj().T                                                                                # wall x goes dark, the half at y stays: spin beyond x to spin on the voxel
    s1 = leave(b, a); t1 = leave(a, c)@enter(b, a); s2 = leave(b, c); t2 = leave(c, a)@enter(b, c)
    S = t2.conj().T@s1; T = s2.conj().T@t1; k = np.sqrt(abs(np.linalg.det(S)*np.linalg.det(T))); return T@S/k, k                 # s ends beyond b, t ends on the voxel
bad = {}; st = {}
for make in ('plain', 'turned'):
    want = -np.eye(2) if make == 'plain' else np.eye(2); m = 0; m2 = 0; sz = []
    for a, b, c in itertools.permutations(range(Z), 3): X, k = trade(U[[a, b, c]], make); m = max(m, abs(X-want).max()); sz.append(k)
    for _ in range(2000):
        d = rng.normal(size=(3, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; X, k = trade(d, make); m2 = max(m2, abs(X-want).max()); sz.append(k)
    bad[make] = max(m, m2); st[make] = [min(sz), max(sz)]
    print('one line, %s ties: the trade is %+d for all %d choices of ports to %.0e and for 2,000 triples at random to %.0e; strength %.6f to %.6f' % (make, int(want[0, 0]), 14*13*12, m, m2, min(sz), max(sz)))
print('Q1855', 'holds' if max(bad.values()) < 1e-10 and all(b-a < 1e-10 for a, b in st.values()) else 'FAILS')
save('same', dict(levels=res, trade=bad, strength=st))
