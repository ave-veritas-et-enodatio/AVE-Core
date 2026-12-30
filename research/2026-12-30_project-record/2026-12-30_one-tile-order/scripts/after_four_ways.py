"""FOUR LIKE DIRECTIONS. The map now judges neat rows with a law that is taken from a grid on which a step of time counts like a step along the rows.
On such a grid the likeness of the four directions hides both, which way a wave runs and who is at rest. So the question of this review comes back there:
does an order that never repeats hide them longer than a grid does?   No noise, no force, free waves only. Checked by the audit thread (independent-audit/
one-tile-new-parts-2026-12-30, 19:44 UTC): the 10th power follows from symmetry, but it isn't shown for an order. Few parts have all 120 links, and a stretch that repeats brings back a lower
power, weaker the longer it is.
A: three stars of links, all alike: 8 to the sides (cubes in four directions), 24 (the densest grid, D4), 120 (the corners of the 600-cell, which no grid can have).
   At which power of the wave does a direction first show? That is a sum over the star, so it is exact but for rounding.
B: the same law run in real time (the fourth step turned into a beat): by how much does light's pace differ from one at rest, for a wave of k steps, and with which power?
In print: the grid D4 (there called F4) forbids the fourth power, so what shows a direction or a state of rest falls with the fourth power of the width and not with the second
(hep-lat/9209012, section 2). An order without repeats whose symmetry is that of the 600-cell was made by Elser and Sloane in 1987 (cond-mat/9809100, page 1: H4, order 14,400).
There no part has all 120 links, but each direction comes equally often. NOT ASKED HERE, but in after_clock.py and after_mirror.py: does a wave keep its energy there, though
the steps in time are uneven? With one law for a whole stretch it does, step by step it doesn't.
C: a light half of an electron on the same stars (step from part to part along each link, spin along the link). Does it keep light's pace? Lengths of links, one law, no force, no noise.
   HOW LONG A LINK MAY BE is asked in after_width.py. Till 2026-12-30, 19:40Z this part answered it with one number for all three orders (2.3e-31, 1.1e-26, 1.6e-23 m). That was wrong
   for 24 links, where light runs ahead and not behind.   python3 after_four_ways.py"""
import numpy as np, itertools
def stars():
    e = np.eye(4); s8 = np.vstack([e, -e])
    s24 = np.array([np.add(a * e[i], b * e[j]) for i, j in itertools.combinations(range(4), 2) for a in (1, -1) for b in (1, -1)]) / 2**0.5
    f = (1 + 5**0.5) / 2; s = [tuple(v) for v in np.vstack([e, -e])] + [tuple(np.array(t) / 2) for t in itertools.product((1, -1), repeat=4)]
    even = [p for p in itertools.permutations(range(4)) if np.linalg.det(np.eye(4)[list(p)]) > 0]
    for a, b, c in itertools.product((1, -1), repeat=3):
        v = np.array([a * f, b * 1, c / f, 0]) / 2
        s += [tuple(v[list(p)]) for p in even]
    s120 = np.unique(np.round(np.array(s), 12), axis=0)
    return {'cubes in four directions, 8 links': s8, 'the densest grid (D4), 24 links': s24, 'the 600-cell, 120 links': s120}
r = np.random.default_rng(0); U = r.normal(size=(4000, 4)); U /= np.linalg.norm(U, axis=1)[:, None]
print('A. spread of the sum of (link x direction)^power over 4,000 directions, as a share of its mean')
for n, S in stars().items():
    assert np.allclose(np.linalg.norm(S, axis=1), 1) and len(S) == int(n.split(',')[1].split()[0]); t = S.T @ S
    row = []
    for p in (2, 4, 6, 8, 10, 12):
        q = ((U @ S.T)**p).sum(1); row.append(np.ptp(q) / q.mean())
    print('  %-34s' % n, ' '.join('%d: %.1e' % (p, x) for p, x in zip((2, 4, 6, 8, 10, 12), row)), '| first shows at the power', next(p for p, x in zip((2, 4, 6, 8, 10, 12), row) if x > 1e-9))
print('B. real time: share by which the beat misses pace times k, k in units of one over the length of a link, lowest and highest of five directions in space')
from mpmath import mp, mpf, cos as mcos, cosh as mcosh, findroot; mp.dps = 40
def exact(S):
    """the corners once more with forty digits, because the misses are tiny"""
    f = (1 + mp.sqrt(5)) / 2; table = {0: mpf(0), 1: mpf(1), 2: mpf(1) / 2, 3: f / 2, 4: 1 / (2 * f), 5: 1 / mp.sqrt(2)}
    return [[mp.sign(mpf(float(x))) * min(table.values(), key=lambda t: abs(t - abs(mpf(float(x))))) for x in v] for v in S]
def beat(S, k):
    """the law on the star is the sum of 1 - cos(k x link), with the fourth part of k turned into a beat: cos(a + i b) + cos(a - i b) = 2 cos a cosh b"""
    def law(w): return sum(1 - mcos(v[0] * k[0] + v[1] * k[1] + v[2] * k[2]) * mcosh(v[3] * w) for v in S)
    m = mp.sqrt(sum(y * y for y in k)); return findroot(law, (m * (1 - mpf('1e-6')), m * (1 + mpf('1e-6'))), tol=mpf('1e-65')) / m - 1
dirs = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 1, 0), (2, 5, 1)]
for n, S in stars().items():
    E = exact(S); out = []
    for m in (mpf('0.4'), mpf('0.2')):
        got = [beat(E, [m * mpf(int(c)) / mp.sqrt(sum(x * x for x in d)) for c in d]) for d in dirs]; out.append(got)
    big = max(abs(x) for x in out[0]); small = max(abs(x) for x in out[1])
    print('  %-34s' % n, 'k = 0.4: %s to %s, k = 0.2: at most %s | falls with the power %.2f of k' % (mp.nstr(min(out[0]), 3), mp.nstr(max(out[0]), 3), mp.nstr(small, 3), float(mp.log(big / small) / mp.log(2))))
print('C. a light half of an electron: share by which its pace misses light\'s at the same k (lowest and highest of the five directions)')
from mpmath import sin as msin, sinh as msinh
def half(S, k):
    """the half's law: the vector sum of link x sin(k x link) has length nought. With the fourth part of k turned into i w that is |space part|^2 = |time part|^2"""
    def law(w):
        a = [v[0] * k[0] + v[1] * k[1] + v[2] * k[2] for v in S]; sp = [sum(v[i] * msin(x) * mcosh(v[3] * w) for v, x in zip(S, a)) for i in range(3)]; t = sum(v[3] * mcos(x) * msinh(v[3] * w) for v, x in zip(S, a))
        return sum(x * x for x in sp) - t * t
    m = mp.sqrt(sum(y * y for y in k)); return findroot(law, (m * (1 - mpf('1e-6')), m * (1 + mpf('1e-6'))), tol=mpf('1e-65')) / m - 1
for n, S in stars().items():
    E = exact(S); out = []
    for m in (mpf('0.4'), mpf('0.2')):
        ks = [[m * mpf(int(c)) / mp.sqrt(sum(x * x for x in d)) for c in d] for d in dirs]; out.append([beat(E, k) - half(E, k) for k in ks])
    big, small = (max(abs(x) for x in o) for o in out)
    print('  %-34s' % n, 'k = 0.4: light ahead by %s to %s | falls with the power %.2f of k' % (mp.nstr(min(out[0]), 3), mp.nstr(max(out[0]), 3), float(mp.log(big / small) / mp.log(2))))
