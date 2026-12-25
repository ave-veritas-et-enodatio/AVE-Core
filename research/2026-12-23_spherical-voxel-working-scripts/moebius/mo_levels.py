"""Exact levels of three voxels round a seam (Q2103, Q2104, Q2110, the drain of Q2116), and of a corner as a check.

Whole charges n_i on the voxels, all others left neutral. Moving one charge through a wall costs E2, a wall that asks
for half a turn adds J cos(step), which moves one charge either way with weight J/2. The seam is treated as if it were
alone, which goes against the working assumption that only the whole vacuum has a state: read for orders of size.
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import mo_lib as m
from mo_lib import HBAR, H, Q, C, ALPHA, MU0, EPS0, D

SQ = 2 / 3 / np.sqrt(3)


class Seam:
    """Three voxels with N charges in all; cost 1/2 n.G.n (J), couplings J (J), flux phi once round, units of J."""

    def __init__(self, G, J, N=0, M=6, phi=0.0, x=None):
        r = np.arange(-M, M + 1)
        a, b = np.meshgrid(r, r, indexing='ij')
        n = np.c_[a.ravel(), b.ravel(), N - a.ravel() - b.ravel()]
        self.n = n = n[abs(n[:, 2] - N // 2) <= M + 1]
        key = {tuple(v): i for i, v in enumerate(n)}
        self.cost = 0.5 * np.einsum('ia,ab,ib->i', n, G, n)
        self.sh = []
        for i, j in ((0, 1), (1, 2), (2, 0)):                      # moves one charge from i to j: e^{i(theta_j - theta_i)}
            v = n.copy()
            v[:, i] -= 1
            v[:, j] += 1
            to = np.array([key.get(tuple(y), -1) for y in v])
            ok = to >= 0
            self.sh.append(sp.csr_matrix((np.ones(ok.sum()), (to[ok], np.nonzero(ok)[0])), shape=(len(n), len(n))))
        ph = np.exp(1j * phi / 3)
        self.H = sp.diags(self.cost).astype(complex)
        for S, j in zip(self.sh, J):
            self.H = self.H + 0.5 * j * (ph * S + np.conj(ph) * S.T)
        self.hand = SQ * sum((S - S.T) / 2j for S in self.sh)
        self.flow = [j * (S - S.T) / 2j for S, j in zip(self.sh, J)]
        self.x = x

    def low(self, k=6):
        if self.H.shape[0] < 1500:
            w, v = np.linalg.eigh(self.H.toarray())
            return w[:k], v[:, :k]
        w, v = spla.eigsh(self.H, k=k, which='SA', tol=1e-14, ncv=80, maxiter=200000)
        o = np.argsort(w)
        return w[o], v[:, o]


def alike(E2):
    return E2 * np.eye(3)                                          # moving one charge costs E2 whatever the rest


res = {}
sm = m.load('seam')['foam']
E2 = 17.0                                                          # J at 3.5e-29 m, what the foams give; only ratios count
print('--- J over the cost of moving one charge, at the lock\'s edge:', {r['foam']: round(r['J_over_move'], 3) for r in sm})
rows = []
for q in (0.01, 0.0973, 0.16, 0.25, 0.35, 1.0, 3.0, 10.0, 30.0, 100.0):
    M = int(6 + 3 * q ** 0.25 * 2)
    s = Seam(alike(E2), [q * E2] * 3, 0, M)
    w, v = s.low(12 if q < 50 else 8)
    k2 = np.vdot(s.hand @ v[:, 0], s.hand @ v[:, 0]).real
    el = [abs(np.vdot(v[:, k], s.hand @ v[:, 0])) ** 2 for k in range(1, len(w))]
    k = 1 + int(np.argmax(np.array(el) > 1e-3 * k2))
    share = el[k - 1] / k2
    rows.append(dict(J_over_E2=q, hand2=k2, turn_over_J=w[k] - w[0], per_second=(w[k] - w[0]) / H, share=share, level=w[0] / E2, step=(w[1] - w[0]) / E2))
    print('  J/E2 %7.4f: mean square of the hand %.4f, turned over %.3g times a second (level %.4g E2 up, holds %.0f per cent of it)' % (
        q, k2, (w[k] - w[0]) / H, (w[k] - w[0]) / E2, 100 * share))
res['alone'] = rows

print('--- how strongly walls would have to hold to keep a hand')
pts = []
for q in (10., 15., 20., 30., 40., 50., 60., 80.):
    s = Seam(alike(1.0), [q] * 3, 0, 26)
    w, v = s.low(2)
    pts.append((q, w[1] - w[0]))
pts = np.array(pts)
S0 = 2 * np.sqrt(2) * (np.sqrt(3) - np.pi / 3)                     # by head: the known exponential's slope in sqrt(J/E2)
good = pts[:, 1] > 1e-9
c = np.log(pts[good, 1]) + S0 * np.sqrt(pts[good, 0]) - 0.75 * np.log(pts[good, 0])
print('  slope by head %.4f; what is left over after it, for J/E2 %s: %s' % (S0, pts[good, 0], c.round(3)))
cc = np.polyfit(1 / np.sqrt(pts[good, 0]), c, 1)[1]
edge = [r['J_over_move'] for r in sm]


def needs(seconds):
    y = np.linspace(1, 400, 400000)                                # sqrt(J/E2)
    ln = cc + 1.5 * np.log(y) - S0 * y + np.log(E2 / H)
    return float(y[np.argmax(ln < -np.log(seconds))] ** 2)


keep = {t: needs(s) for t, s in (('one second', 1.0), ('13.8 thousand million years', 4.35e17))}
for t, q in keep.items():
    print('  %-28s J/E2 = %.0f, that is %.0f to %.0f times the edge' % (t, q, q / max(edge), q / min(edge)))
res['keep'] = dict(points=pts, slope=S0, left=c, needs=keep, times_edge=[keep['one second'] / max(edge), keep['one second'] / min(edge)])

print('--- one or two charges more: the pair')
rows = []
for q in (0.0973, 0.16, 0.35, 3.0):
    for N in (0, 1, 2, 3):
        s = Seam(alike(E2), [q * E2] * 3, N, 8)
        w, v = s.low(4)
        rows.append(dict(J_over_E2=q, N=N, split_over_J=(w[1] - w[0]) / (q * E2)))
    print('  J/E2 %.4f: lowest two levels apart by %s of J for 0, 1, 2, 3 charges more' % (q, ['%.3g' % r['split_over_J'] for r in rows[-4:]]))
res['pair'] = rows
rows = []
for q in (0.0973, 0.16, 0.35):
    for x in (0.001, 0.01, 0.1, 0.3):
        s = Seam(alike(E2), [q * E2, q * E2, q * E2 * (1 - x)], 1, 8)
        w, v = s.low(3)
        cur = [np.vdot(v[:, k], s.hand @ v[:, k]).real for k in (0, 1)]
        rows.append(dict(J_over_E2=q, x=x, split_over_xJ=(w[1] - w[0]) / (x * q * E2), hand_left=max(map(abs, cur))))
    print('  J/E2 %.4f, one wall weaker by x: parted by %s times x J, for x = .001, .01, .1, .3; hand left on the average %.1g' % (
        q, ['%.4f' % r['split_over_xJ'] for r in rows[-4:]], max(r['hand_left'] for r in rows[-4:])))
res['unlike'] = rows
s = Seam(alike(E2), [0.16 * E2] * 3, 1, 8)
w, v = s.low(3)
hh = v[:, :2].conj().T @ (s.hand @ v[:, :2])
res['pair_hand'] = np.linalg.eigvalsh(hh)
print('  with one charge more the pair carries a hand of %s in its two turning states' % np.linalg.eigvalsh(hh).round(4))

print('--- the ways from one hand to the other: every place where the level of three phases stands still')
g = np.linspace(-np.pi, np.pi, 41)[:-1]
still = {}
for a0 in g:
    for b0 in g:
        a, b = a0 + 0.01, b0 + 0.02                                # phases 0, a, b with walls cos a + cos(b - a) + cos b
        for _ in range(100):
            F = np.array([-np.sin(a) + np.sin(b - a), -np.sin(b - a) - np.sin(b)])
            c = np.cos(b - a)
            K = np.array([[-np.cos(a) - c, c], [c, -c - np.cos(b)]])
            if abs(np.linalg.det(K)) < 1e-9:
                break
            da, db = np.linalg.solve(K, -F)
            a, b = a + np.clip(da, -.3, .3), b + np.clip(db, -.3, .3)
            if abs(da) + abs(db) < 1e-13:
                break
        if abs(F).max() < 1e-10:
            key = tuple(np.round(np.degrees([a, b]) % 360, 3) % 360)
            still[key] = (np.cos(a) + np.cos(b - a) + np.cos(b), int((np.linalg.eigvalsh(K) > 0).sum()))
kinds = {2: 'rest', 1: 'pass', 0: 'top'}
for k, (e, n) in sorted(still.items(), key=lambda t: t[1]):
    print('  %-5s phases 0, %5.1f, %5.1f: %.4f J' % (kinds[n], k[0], k[1], e))
res['still'] = [dict(kind=kinds[n], phases=[0.0, *map(float, k)], level=float(e)) for k, (e, n) in still.items()]
print('  each pass has two voxels in step, which trade phases there; so there are three ways over, one for each pair, and each is a hump of half a wall')

print('--- both ways alike: how fast does it go from one hand to the other and back')
s = Seam(alike(E2), [30 * E2] * 3, 0, 20)
w, v = np.linalg.eigh(s.H.toarray().real)
L = (v[:, 0] + 1j * v[:, 1]) / np.sqrt(2)                          # the table is real, so its levels are, and a hand is their mixture
Rr = L.conj()
res['ways'] = dict(hand_of_mixtures=[np.vdot(L, s.hand @ L).real, np.vdot(Rr, s.hand @ Rr).real], real=float(abs(s.H.imag).max()))
print('  at J/E2 = 30 the two mixtures of the lowest pair have hands %.3f and %.3f; every weight in the table is a real number, so there and back are the same' % tuple(res['ways']['hand_of_mixtures']))

print('--- a slow magnetic field through the seam')
rows = []
for q in (0.0973, 0.16, 0.25, 0.35):
    for sign, tag in ((1, 'half turn'), (-1, 'plain')):
        e = [Seam(alike(E2), [sign * q * E2] * 3, 0, 8, phi=p).low(1)[0][0] for p in (-0.3, 0, 0.3)]
        cur = (e[0] - 2 * e[1] + e[2]) / 0.09                     # J, second slope of the level in the flux phase
        light = (HBAR / Q) ** 2 / (MU0 * D * 1.26)                 # J, the same for the coil of a seam of Kelvin's foam
        rows.append(dict(J_over_E2=q, walls=tag, slope_J=cur, over_light=cur / light))
    print('  J/E2 %.4f: second slope %.3g J (half turn), %.3g J (plain), against light\'s own %.3g J: %.2g and %.2g' % (
        q, rows[-2]['slope_J'], rows[-1]['slope_J'], light, rows[-2]['over_light'], rows[-1]['over_light']))
res['flux'] = rows

print('--- light as the only drain')
rows = []
for q, h, A in ((0.0973, 1.12, 0.56), (0.16, 1.1, 0.52), (0.35, 1.1, 0.52)):
    s = Seam(alike(E2), [q * E2] * 3, 0, 8)
    w, v = s.low(9)
    pos = h * D / np.sqrt(3) * np.array([[np.cos(a), np.sin(a)] for a in 2 * np.pi * np.arange(3) / 3])
    for k in range(1, 9):
        om = (w[k] - w[0]) / HBAR
        d2 = sum(abs(np.vdot(v[:, k], (s.n @ pos[:, a]) * v[:, 0])) ** 2 for a in (0, 1)) * Q * Q
        mu = abs(np.vdot(v[:, k], sum(F @ v[:, 0] for F in s.flow))) * Q / HBAR * A * D * D / 3
        el = om ** 3 * d2 / (3 * np.pi * EPS0 * HBAR * C ** 3)
        mg = MU0 * om ** 3 * mu ** 2 / (3 * np.pi * HBAR * C ** 3)
        if el + mg > 0:
            rows.append(dict(J_over_E2=q, level=k, up_J=w[k] - w[0], by_electric=el, by_magnetic=mg, swings=om / 2 / np.pi / (el + mg) if el + mg > 1e-3 * om * 1e-18 else np.inf,
                             light_beat=om * D / C))
    r = [y for y in rows if y['J_over_E2'] == q]
    print('  J/E2 %.4f: levels %s J up; swings before light has it: %s' % (q, [round(y['up_J'], 2) for y in r], ['%.2g' % y['swings'] for y in r]))
res['drain'] = rows
res['moment'] = float(Q / HBAR * 1.4 * np.sin(np.pi / 3) * 0.56 * D * D)
print('  a hand\'s ring current as a magnet: %.2g A m^2' % res['moment'])

print('--- a corner: four voxels, six walls, no charge more')
rows = []
for q in (0.0973, 0.16, 0.35):
    M = 3
    r = np.arange(-M, M + 1)
    g = np.array(np.meshgrid(r, r, r, indexing='ij')).reshape(3, -1).T
    n = np.c_[g, -g.sum(1)]
    n = n[abs(n[:, 3]) <= M]
    key = {tuple(y): i for i, y in enumerate(n)}
    Hc = sp.diags(0.5 * E2 * (n ** 2).sum(1).astype(float)).tocsr()
    sh = {}
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            y = n.copy()
            y[:, i] -= 1
            y[:, j] += 1
            to = np.array([key.get(tuple(z), -1) for z in y])
            ok = to >= 0
            sh[i, j] = sp.csr_matrix((np.ones(ok.sum()), (to[ok], np.nonzero(ok)[0])), shape=(len(n), len(n)))
            Hc = Hc + 0.5 * q * E2 * sh[i, j]
    w, v = np.linalg.eigh(Hc.toarray())
    hand = SQ * sum((sh[a, b] - sh[b, a]) / 2j for a, b in ((0, 1), (1, 2), (2, 0)))
    k2 = np.vdot(hand @ v[:, 0], hand @ v[:, 0]).real
    el = np.array([abs(np.vdot(v[:, k], hand @ v[:, 0])) ** 2 for k in range(1, 80)])
    k = 1 + int(np.argmax(el > 1e-3 * k2))
    rows.append(dict(J_over_E2=q, hand2=k2, per_second=(w[k] - w[0]) / H))
    print('  J/E2 %.4f: mean square of one seam\'s hand %.4f, turned over %.3g times a second' % (q, k2, (w[k] - w[0]) / H))
res['corner'] = rows
m.save('levels', res)
