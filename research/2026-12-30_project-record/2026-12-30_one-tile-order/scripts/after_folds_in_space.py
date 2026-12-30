"""WHAT DOES A FOLD IN SPACE COST? The independent check's way out of light's noise lays folds in all four directions, evenly spaced (independent-audit/one-tile-electron-fold-noise-2026-12-30/CHECK.md, point 3).
A fold in time belongs to how the law is read, and what runs keeps its energy exactly from fold to fold. A fold in space is a wall in the net: across it nothing keeps its momentum.
1. How much of an electron does one fold in space throw back? 24 links, layers along x, a fold laid as in after_one_level.py. My own program. The check's reader L1 has 1.6e-2 (k link)^4 straight on, and
   8.7e-4 (k link)^6 for a plain wave in light's place.
2. Even spacing helps a single wave, because its thrown-back bits only add up at sharp lengths of wave. Does it help what has a SPREAD of momenta inside: light, which is part of the time an electron and its
   opposite, and a nucleus with its quarks? For those one adds up over the spread. Here: the chance for a spread of waves on 1 to 400 even folds, and on uneven ones.
3. So how far apart must such folds be? And how close, if no known ray is to fit half a wave between two?
4. On paper, with light's noise: by the check each fold in time sets an electron back against light by C/137 of a layer. The swap that makes the way out gives a fold in space the same step. So the pair that light
   is part of the time falls out of step with it at each such fold, by k x C/137 x a layer, and comes loose with (1/137)/(2 pi) x 2/3 x log((k/m)^2) x that squared (textbook, as for light leaving glass).
Borrowed: the electron's step rule, how often light is a pair (textbook, first order), how quarks share a proton's momentum (rough moments, run to high energy by the textbook rule), distances of the sources.
Free waves on a lumped, lossless net at small signal, plus one textbook step. Checked by nobody.   python3 after_folds_in_space.py"""
import sys, numpy as np, itertools
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from scipy.linalg import eig
from after_electron_in_time import G
I = np.eye(4); A0 = 2**.5 / 3; X, Y, Z, T = G[0], G[1], G[2], G[3]; hbc = 1.97327e-7
def layers(p, el):
    """hops up x, down x, and what stays in a layer, for the wave p = (y, z, t) in steps of a layer (a link is root 2). Walls slantwise root 2/3; in a layer root 2/6 a side, root 2/4 on a fold's side"""
    g, one = ([Y, Z, T], I) if el else (None, np.eye(1)); s2 = 2**.5; up = 0; dn = 0; inn = 0
    for i in range(3):
        for s in (1, -1):
            f = np.exp(1j * s * p[i]); up = up + ((X + s * g[i]) / s2 - I if el else -one / s2 * 2) * f; dn = dn + ((-X - s * g[i]) / s2 - I if el else -one / s2 * 2) / f
    for i, j in itertools.combinations(range(3), 2):
        for s, t in itertools.product((1, -1), repeat=2): inn = inn + ((s * g[i] + t * g[j]) / s2 - I if el else -one / s2 * 2) * np.exp(1j * (s * p[i] + t * p[j]))
    return up / 2, dn / 2, inn / 2, one * (0.5 if el else 1 / s2)          # last: what each link leaves at its own part (electron: wall/2; plain wave: wall/length)
def fold(k, d, el):
    """shares thrown back and let through at ONE fold, for a wave with energy k running along d"""
    d = np.array(d, float) / np.linalg.norm(d); up, dn, inn, own = layers(np.array([k * d[1], k * d[2], 1j * k]), el); n = len(own); U, D = A0 * up, A0 * dn
    B = A0 * (12 * own + inn) + A0 * 12 * own                                                                                                     # a layer away from the fold: 12 links in it, 6 up, 6 down
    F = 2**.5 * 5 / 12 * (12 * own + inn) + A0 * 6 * own + (I if el else 2 * np.eye(1)); UF, DF = ((X - I), (-X - I)) if el else (-2 * np.eye(1),) * 2      # a layer at the fold; the link through it has wall 2 and is one step long
    lam, v = eig(np.block([[np.zeros((n, n)), np.eye(n)], [-D, -B]]), np.block([[np.eye(n), np.zeros((n, n))], [np.zeros((n, n)), U]])); v = v[:n] / np.linalg.norm(v[:n], axis=0)
    run = np.abs(np.abs(lam) - 1) < 1e-7; to = np.where(run & (np.angle(lam) > 0))[0]; fro = np.where(run & (np.angle(lam) < 0))[0]; die = np.where(~run & (np.abs(lam) < 1))[0]; grow = np.where(~run & (np.abs(lam) > 1))[0]
    L, R = np.r_[fro, grow], np.r_[to, die]; assert len(L) + len(R) == 2 * n; f = lambda q, l: v[:, q] * lam[q]**l                                      # layers ..., -1, 0 | 1, 2, ...
    M = np.block([[D @ f(L, -1) + F @ f(L, 0), UF @ f(R, 1)], [DF @ f(L, 0), F @ f(R, 1) + U @ f(R, 2)]]); c = np.linalg.solve(M, -np.vstack([D @ f(to, -1) + F @ f(to, 0), DF @ f(to, 0)]))
    m = T if el else np.eye(1); cur = lambda q, C: (lambda J: np.trace((J - J.conj().T) / 2j).real)((f(q, 0) @ C).conj().T @ m @ U @ (f(q, 1) @ C)); i0 = cur(to, np.eye(len(to))); return abs(cur(fro, c[:len(fro)]) / i0), abs(cur(to, c[len(L):len(L) + len(to)]) / i0)
def main():
    print('1. One fold in space, 24 links: share thrown back')
    for el in (True, False):
        for nm, d in (('straight on', (1, 0, 0)), ('along 1,1,0', (1, 1, 0)), ('along 1,1,1', (1, 1, 1))):
            r = [fold(k, d, el) for k in (.0125, .025, .05, .1)]; p = 4 if el else 6; print('   %-10s %-12s over (k link)^%d: %s   sum less 1: %.0e' % ('electron' if el else 'plain wave', nm, p, ' '.join('%.3g' % (x[0] / (k * 2**.5)**p) for x, k in zip(r, (.0125, .025, .05, .1))), max(abs(sum(x) - 1) for x in r)), flush=True)
    r0 = fold(.0125, (1, 0, 0), True)[0] / (.0125 * 2**.5)**4; g0 = fold(.0125, (1, 0, 0), False)[0] / (.0125 * 2**.5)**6; print('   So an electron\'s wave comes back with (k link)^2 / %.3f straight on, and less by the square of the cosine at a slant' % r0**-.5)
    print('2. Chance to be thrown back, over (number of folds x chance at one), first order. Folds 1,000 layers apart on the average')
    rng = np.random.default_rng(3); gap = 1000.0
    for nf in (1, 10, 100, 400):
        ev = gap * np.arange(nf); un = np.cumsum(gap * rng.uniform(.5, 1.5, nf)); one = 0.037; q = np.linspace(.02, .06, 400001); add = lambda pos, q: np.abs(np.exp(2j * np.outer(q, pos)).sum(1))**2 / nf
        sp = lambda pos: np.mean([add(pos, z).mean() for z in np.array_split(q, 200)]); print('   %3d folds: one wave, even %.2g, uneven %.2g; a spread of waves (momenta from 1 to 3), even %.3f, uneven %.3f' % (nf, add(ev, np.array([one]))[0], add(un, np.array([one]))[0], sp(ev), sp(un)), flush=True)
    print('3. How far apart?'); a = 1 / 137.036; far = 8.95e3 * 3.0857e16; K = 3.05e15 / hbc
    sh = 1 / 5 - 2 / 6 + 2 / 7; pair = a / (2 * np.pi) * 2 * sh * np.log((3.05e15 / 0.511e6)**2) * r0                                               # sh: mean of (x^2 + (1-x)^2) x^4 over the share x
    print('   Light turns into an electron and its opposite at one fold with the chance %.1e (k link)^4, straight on (first order, the large logarithm only)' % pair)
    a0, a1 = 0.30, 0.037; run = (a1 / a0)**1.055; val = 56 * 0.0175 * run; print('   A nucleus of iron: quarks\' shares to the 4th power add up to %.3f for each of 56 (0.0175 at 2 GeV, run up by %.2f)' % (0.0175 * run, run)); kN = 3.2e20 / 56 / hbc
    for l in (2.1e-27, 2e-29, 1e-31, 1e-32):
        st = l / 2**.5; dl = far * pair * (K * l)**4 / 3; di = [s * val * r0 * (kN * l)**4 / 3 for s in (1e21, 1e23)]; lag = [(l / (x * 1.616e-35))**2 for x in (.9, .1)]
        print('   links of %.1e m: light of 3e15 eV from Cygnus X-3 needs folds in space %.0e m apart (%.0e layers); iron of 3.2e20 eV %.0e m if it crossed our galaxy, %.0e m if it came 3 million parsecs (%.0e and %.0e layers).' % (l, dl, dl / st, di[0], di[1], di[0] / st, di[1] / st))
        print('      Light itself, thrown back by uneven folds 1e9 layers apart on the same way: %.0e times' % (g0 * (K * l)**6 * far / (1e9 * st)))
        print('      Or so close that no half wave fits between two: below %.0e layers for iron\'s quarks, %.0e for that light. But the ray\'s own lag asks for more than %.0e to %.0e' % (np.pi / kN / st, np.pi / K / st, *lag))
    w = [(np.pi / kN * 2**.5 / 1e-31 / (1e-31 / (x * 1.616e-35))**2)**(1 / 3) * 1e-31 for x in (.1, .9)]; print('   The two fit together for links below %.0e to %.0e m, some %.0e layers apart there' % (w[0], w[1], np.pi / kN * 2**.5 / w[1]))
    print('   Folds in time only, by the check: 1.4 to 1.8e17 layers. That is %.0e m over light\'s pace at links of 1e-31 m, %.0e at 2.1e-27 m. No fold in space, so momentum is kept' % (1.8e17 * 1e-31 / 2**.5, 1.8e17 * 2.1e-27 / 2**.5))
    print('4. With light\'s noise, on paper'); c = a / (2 * np.pi) * 2 / 3 * np.log((3.05e15 / 0.511e6)**2) * (1.37 / 137.036)**2 / 2
    for l in (2.1e-27, 1e-31, 1e-32): D = far * c * (K * l)**2; print('   links of %.1e m: chance %.1e (k link)^2 a fold. Light of 3e15 eV from Cygnus X-3 needs folds in space %.0e m apart (%.0e layers), or closer than %.0e layers, evenly' % (l, c, D, D / l * 2**.5, np.pi / K / l * 2**.5))
    print('Energy: kept at every fold. Momentum isn\'t: a fold in space takes up to twice a wave\'s own, and the net has to hold that.')
if __name__ == '__main__': main()
