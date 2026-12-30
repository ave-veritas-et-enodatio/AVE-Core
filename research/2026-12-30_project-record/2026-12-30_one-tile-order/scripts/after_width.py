"""HOW LONG MAY A LINK BE with time as a fourth like direction? Asked on a tip from the sweep's thread. Checked at 21:54 UTC by the audit
thread (independent-audit/one-tile-electron-fold-noise-2026-12-30/CHECK.md). CHANGED THERE: the rate 5e-14 in B looks 1,000 times too high (arXiv 1705.00619, equation 10, caps it at 1.3e-16; the audit has 4.4e-17), so 24 links
allow 2.1 to 2.4e-27 m and not 1.6e-27. And 2.0e-31 m for 8 links is with the best electron one may pick; the plainest gives 6 to 7.5e-32 (after_hands_and_pull.py).
Before (after_four_ways.py, part C) I held one number, a gap of 4.2e-19 between light and the electron, against every order alike. That was wrong for the grid with 24 links. Light runs
AHEAD at short waves there, not behind, so other tests bite. Here each way out is asked by itself, with energy and push kept.
A  Light itself on the grids (24 links: loops are triangles), and an electron with the plainest step. How far does the pace miss, by which power, which way?
B  What the sky allows, with pace of a wave = 1 + C (k x link)^q.
   light behind (C < 0)  an electron of 2.3e15 eV sheds hard light. It may lag by twice the textbook's amount itself, whatever its step, as in test 11 of the plan
   light ahead  (C > 0)  hard light falls apart: into a pair, or into three softer waves. Rate 5e-14 E (E/m)^8 (2 miss)^5 and the hardest light, 3.05e15 eV (95 percent) over
                         8.95 kpc, from arXiv 2611.14028 (their formula is for q = 2, for q = 4 good to some percent of a length)
   an electron ahead     sheds soft light as soon as its own speed passes light's
C  The hardest cosmic ray, 3.2e20 eV, as a proton and as iron. light behind: it sheds hard light. light ahead: what is in it runs ahead as light does, so a hard nucleon weighs more
   than softer pieces and throws off a pion. Shares inside a proton: arXiv hep-ph/0404196, table II, 0.0008 (glue and light) and 0.0055 (quarks too) for q = 2. For q = 4 by head:
   some 3e-5 and 5e-4. Good to a factor of three.
Free waves, no noise.   python3 after_width.py"""
import numpy as np, itertools
HC, ME, MP, MPI, PL, KPC = 1.973269804e-7, 0.51099895e6, 0.938272e9, 0.1350e9, 1.616255e-35, 3.0857e19                 # eV m, eV, eV, eV, m, m
def grid(name):
    """links (one of each pair) and loops (steps in turn, that close), all links of length 1"""
    if name == 'plain':
        L = np.eye(4); return L, [((i, 1, 0 * L[0]), (j, 1, L[i]), (i, -1, L[j]), (j, -1, 0 * L[0])) for i, j in itertools.combinations(range(4), 2)]
    v = [np.add(a * np.eye(4)[i], b * np.eye(4)[j]) for i, j in itertools.combinations(range(4), 2) for a, b in ((1, 1), (1, -1))]; no = {tuple(x): i for i, x in enumerate(v)}; loops = {}
    al = [(i, s) for i in range(12) for s in (1, -1)]
    for (i, s), (j, t) in itertools.product(al, al):
        c = s * v[i] + t * v[j]
        if tuple(c) in no or tuple(-c) in no:
            m, u = (no[tuple(c)], 1) if tuple(c) in no else (no[tuple(-c)], -1); pts = [0 * c, s * v[i], c]; key = min(tuple(sorted(tuple(p - q) for p in pts)) for q in pts)
            loops.setdefault(key, tuple((a, g, p if g > 0 else p - v[a]) for a, g, p in ((i, s, pts[0]), (j, t, pts[1]), (m, -u, pts[2]))))
    return np.array(v) / 2**0.5, [tuple((a, g, x / 2**0.5) for a, g, x in l) for l in loops.values()]
def loop_law(L, loops, K4):
    def F(s):
        f = np.zeros((len(loops), len(L)), complex)
        for r, l in enumerate(loops):
            for a, g, x in l: f[r, a] += g * np.exp(1j * s * (x @ K4))
        return f
    return F(-1).T @ F(1)
def light(name, k):
    """beats of light's two waves for the wave k along space. The fourth part of the wave is i x beat. The two sideways waves are taken out of the full law, everything else is solved for"""
    L, loops = grid(name); m = np.linalg.norm(k); e1 = np.cross(k, [0.31, -0.52, 0.79]); e1 /= np.linalg.norm(e1); e2 = np.cross(k, e1); e2 /= np.linalg.norm(e2)
    def S(w):
        K4 = np.array([*k, 1j * w]); K = loop_law(L, loops, K4); side = lambda s: np.array([np.exp(1j * s * (L @ K4) / 2) * (L[:, :3] @ e) for e in (e1, e2)] + [np.exp(1j * s * (L @ K4)) - 1]).T
        R, Q = side(1), side(-1); r, l = np.linalg.svd(R.T)[2][3:].conj().T, np.linalg.svd(Q.T)[2][3:].conj().T; T, U = R[:, :2], Q[:, :2]              # sideways waves, the level that only renames the phase, the rest
        return U.T @ K @ T - (U.T @ K @ r) @ np.linalg.solve(l.T @ K @ r, l.T @ K @ T)
    w = m
    for _ in range(3): h = 1e-4 * m; A, B = S(w), (S(w + h) - S(w - h)) / (2 * h); w = w + np.linalg.eigvals(-np.linalg.solve(B, A)).mean().real
    A, B = S(w), (S(w + h) - S(w - h)) / (2 * h); return np.sort((w + np.linalg.eigvals(-np.linalg.solve(B, A))).real) / m - 1
def electron(name, k):
    """pace of an electron without weight, plainest step (1 - spin along the link)/2 on every link: arrows^2 + price^2 = 0"""
    L, _ = grid(name); A = 1 / (L[:, 0]**2).sum(); m = np.linalg.norm(k)
    def f(w): x = L @ np.array([*k, 1j * w]); F = A * (np.sin(x) @ L); W = A * (1 - np.cos(x)).sum(); return (F @ F + W * W).real
    w = m
    for _ in range(6): h = 1e-5 * m; w -= f(w) * 2 * h / (f(w + h) - f(w - h))
    return w / m - 1
def behind(C, q, p=2.3e15, m=ME, T=1.0): return ((q + 1)**(q + 1) / q**q * (1 + T) * m**2 / (2 * abs(C) * p**(q + 2)))**(1 / q) * HC      # (q+1)^(q+1)/q^q: least of 1/(x^q (1 - x)) over light's share x
def pair(C, q, k): return (2 * ME**2 / k**2 / C)**(1 / q) / k * HC
def three(C, q, k, way): return (0.5 * (HC / (5e-14 * k * (k / ME)**8 * way))**0.2 / C)**(1 / q) / k * HC
def soft(C, q, p=2.3e15): return (ME**2 / p**2 / (2 * (q + 1) * C))**(1 / q) / p * HC                                      # the electron's own speed passes light's
def pion(C, q, p, share):
    """a nucleon of push p, its insides ahead by C (x p a)^q for the share x: p goes to nucleon + pion if what it gains beats their weights"""
    x = np.linspace(0.3, 0.98, 6801); need = (MP**2 / x + MPI**2 / (1 - x) - MP**2) / (1 - x**(q + 1) - (1 - x)**(q + 1)); return (need.min() / (2 * C * share * p**2))**(1 / q) / p * HC
CRAB, CYG, RAY = (1.12e15, 2 * KPC), (3.05e15, 8.95 * KPC), 3.2e20; txt = lambda a: '%.1e m (%.2g Planck lengths)' % (a, a / PL)
def main():
    print('Checks. Light 0.01 (k s)^2 ahead, into three: %.0f Planck lengths (the one-size note has 499). Largest miss of light of 3.05e15 eV: %.2e (published limit on its scale, 1.73e26 eV, gives %.2e)' % (three(.01, 2, *CYG) / PL, 0.5 * (HC / (5e-14 * 3.05e15 * (3.05e15 / ME)**8 * CYG[1]))**0.2, 3.05e15**2 / 2 / 1.73e26**2))
    D = {'edge': (1, 0, 0), 'face': (1, 1, 0), 'body': (1, 1, 1), 'other': (3, 1, 0), 'and another': (2, 5, 1)}; got = {}
    U = np.random.default_rng(1).normal(size=(200, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    for name, q, say in (('plain', 2, 'plain grid, 8 links'), ('dense', 4, 'densest grid, 24 links')):
        L, loops = grid(name); print('A. %s: %d links and %d loops at each place. Pace of a wave = 1 + C (k x link)^%d' % (say, len(L), len(loops), q)); worst = []
        for d, u in D.items():
            u = np.array(u, float) / np.linalg.norm(u); b, a = light(name, 0.15 * u), light(name, 0.3 * u); C = b / 0.15**q; plain = -(1 + (u**4).sum()) / 24 if q == 2 else (1 - (u**6).sum()) / 720; ce = electron(name, 0.15 * u) / 0.15**q; worst.append((C[np.abs(C).argmax()], ce))
            K = loop_law(L, loops, np.array([*(0.3 * u), 0.3j * (1 + a.mean())])); sv = np.linalg.svd(K)[1]; pw = np.log(np.abs(a).max() / np.abs(b).max()) / np.log(2) if abs(C).max() > 1e-6 else float('nan')
            print('   %-12s light\'s two waves %+.2e and %+.2e, power read %.2f (a plain wave %+.2e, the plainest electron %+.2e). Check: the full law has %d levels at nought there, one is only a name' % (d, C[0], C[1], pw, plain, ce, (sv < 1e-7 * sv[0]).sum()))
        got[name] = (worst, np.mean([light(name, 0.2 * u).mean() / 0.2**q for u in U]), np.mean([electron(name, 0.2 * u) / 0.2**q for u in U])); print('   mean over 200 directions: light %+.2e, the plainest electron %+.2e' % got[name][1:])
    lo, mean = min(c for c, _ in got['plain'][0]), got['plain'][1]
    print('B. 8 links, light behind. An electron and its own hard light, whatever its step: %.1e m along an edge, %.1e m along a face, %.1e m in the mean' % (behind(lo, 2), behind(got['plain'][0][1][0], 2), behind(mean, 2)))
    hi, m, he, me = max(c for c, _ in got['dense'][0]), got['dense'][1], max(c for _, c in got['dense'][0]), got['dense'][2]
    for c, e, w in ((hi, he, 'along the body\'s diagonal'), (m, me, 'in the mean')): print('B. 24 links, light ahead, %s. Light of 1.12e15 eV: pair %.1e m, three %.1e m. Light of 3.05e15 eV: pair %.1e m, THREE %.1e m. The plainest electron ahead of light itself: %.1e m' % (w, pair(c, 4, CRAB[0]), three(c, 4, *CRAB), pair(c, 4, CYG[0]), three(c, 4, *CYG), soft(e - 0, 4)))
    o = np.array([-1.01e-13, -3.4e-14]) / 0.4**10; print('B. 120 links, a plain wave summed over directions, light behind if it does as the plain wave does: %.1e to %.1e m' % (behind(o[0], 10), behind(o[1], 10)))
    print('C. The hardest ray, 3.2e20 eV, light behind (sheds hard light). 8 links: proton %s, iron %s. 120 links: proton %s, iron %s' % tuple(txt(behind(c, q, p, MP, 0)) for c, q in ((lo, 2), (o[0], 10)) for p in (RAY, RAY / 56)))
    for share, w in ((3e-5, 'only glue ahead'), (5e-4, 'quarks ahead alike')): print('C. The hardest ray on 24 links, %s: proton %s, iron %s. With one error less energy: %.1e and %.1e m' % (w, txt(pion(m, 4, RAY, share)), txt(pion(m, 4, RAY / 56, share)), pion(m, 4, 2.26e20, share), pion(m, 4, 2.26e20 / 56, share)))
    print('   the same program for 2nd power, 0.04 ahead, iron: %.0f and %.0f Planck lengths (the one-size note has 28 and 10)' % (pion(.04, 2, RAY / 56, .0008) / PL, pion(.04, 2, RAY / 56, .0055) / PL))
if __name__ == '__main__': main()
