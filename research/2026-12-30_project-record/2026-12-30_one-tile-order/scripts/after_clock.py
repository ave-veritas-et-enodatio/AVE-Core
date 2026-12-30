"""DOES A WAVE KEEP ITS ENERGY if the steps in time never repeat? A toy for the question that the order in four like directions leaves open.
Checked by the audit thread, 2026-12-30, 19:44 UTC: what makes waves grow in way A are the ohms taken anew from each step's length, not the clock. Steps whose ohms ignore the length (own=False) don't grow. Whether
the state of rest then stays hidden is open.
One wave on one row. The law comes from cells in space and time by the wall law (time link: width over step, space link: step over width). A step of length a then has the
law T = exp(-a H), with H an oscillator whose beat and whose ohms depend a little on a. On a grid all steps are alike, so there is one H. Here two lengths of step come in
golden order (long over short = 1.618), and there are three ways to go on:
  A  each step by itself: exp(-i a H) with that step's own H, one after the other
  B  one law for a whole stretch: multiply the T of all its steps first, take one H from the product, then run that. This is how a law is taken off a grid
  C  no T at all: kick, drift, kick with that step's own length (what a machine that jumps would do)
Growth: how fast the swing gets larger, in e-folds for each full beat of the wave. Lossless, no noise put in, free waves.   python3 after_clock.py"""
import numpy as np
PHI = (1 + 5**0.5) / 2
def turn(a, k, own=True, way='A'):
    """one step of length a for the wave k. O2: how strongly the row pulls it back. own=False: the ohms are kept alike by hand, whatever the step"""
    O2 = 4 * np.sin(k / 2)**2
    if way == 'C': return np.array([[1 - a * a * O2 / 2, a + 0 * k], [-a * O2 * (1 - a * a * O2 / 4), 1 - a * a * O2 / 2]]).transpose(2, 0, 1), 2 * np.arcsin(np.minimum(a * np.sqrt(O2) / 2, 1))
    th = 2 * np.arcsinh(a * np.sqrt(O2) / 2); Z = np.sinh(th) / a if own else np.sqrt(O2); c, s, q = (np.cosh(th), np.sinh(th), 1) if way == 'B' else (np.cos(th), np.sin(th), -1)
    return np.array([[c, s / Z], [q * Z * s, c]]).transpose(2, 0, 1), th
def golden(k, m, own=True, ratio=PHI, way='A'):
    """product of the first F(m) steps, long and short in golden order, mean step 1. Returns growth for each full beat, and the number of steps"""
    s = 1 / ((ratio * PHI + 1) / (PHI + 1)); A, ta = turn(s, k, own, way); B, tb = turn(ratio * s, k, own, way)          # B(n+1) = B(n) B(n-1)
    P, Q, tp, tq = A, B, ta, tb; a1, a2 = 1, 1
    for _ in range(m): P, Q, tp, tq, a1, a2 = Q, Q @ P, tq, tq + tp, a2, a2 + a1
    t = np.abs(np.trace(Q, axis1=1, axis2=2)) / 2; g = np.where(t > 1, np.arccosh(np.maximum(t, 1)), 0); return g / tq * 2 * np.pi, a2
def stretch(k, m, ratio=PHI):
    """way B on a stretch that reads the same both ways (a golden word without its last two letters). Returns the beat of the one law, how far the product is from its own
    mirror image, and the least trace/2 (above 1 means: one real beat, no growth)"""
    a, b = 'L', 'LS'
    for _ in range(m): a, b = b, b + a
    w = b[:-2]; assert w == w[::-1]; nl, ns = w.count('L'), w.count('S'); s = len(w) / (ratio * nl + ns); A, B = turn(ratio * s, k, way='B')[0], turn(s, k, way='B')[0]
    M = np.broadcast_to(np.eye(2), (len(k), 2, 2)); lg = 0 * k
    for c in w: M = (A if c == 'L' else B) @ M; n = np.abs(M).max((1, 2)); M = M / n[:, None, None]; lg = lg + np.log(n)
    lt = np.log(np.trace(M, axis1=1, axis2=2) / 2) + lg; return (lt + np.log1p(np.sqrt(-np.expm1(-2 * lt)))) / len(w), np.abs(M[:, 0, 0] - M[:, 1, 1]).max(), lt.min(), len(w)
def main():
    k0 = np.linspace(0.02, np.pi - 1e-3, 400001)
    print('A, all steps alike:          largest growth for each beat %.1e' % golden(k0, 14, ratio=1.0)[0].max())
    print('A, golden steps, ohms alike: largest growth for each beat %.1e' % golden(k0, 14, own=False)[0].max())
    print('A, golden steps as the law gives them, and C the same steps as jumps. For waves in a range of lengths (in steps): the fastest growth for each beat, and the share of waves that grow at all')
    out = []
    for lo, hi in ((2, 3), (3, 5), (5, 8), (8, 13), (13, 21), (21, 34), (34, 55), (55, 89), (89, 144)):
        k = np.linspace(2 * np.pi / hi, 2 * np.pi / lo, 400001); k = k[k < np.pi - 1e-6]; g, N = golden(k, 14); j = g.argmax()
        kk = np.linspace(k[max(j - 2, 0)], k[min(j + 2, len(k) - 1)], 20001); gm = golden(kk, 14)[0].max(); out.append((2 * np.pi / k[j], gm)); c = golden(k, 14, way='C')[0] if lo >= 5 else None
        print('   %3d to %3d steps long: %.2e, share %.1e, fastest at %.2f steps;  C %s' % (lo, hi, gm, (g > 1e-9).mean(), 2 * np.pi / k[j], '%.2e' % c.max() if c is not None else 'not worked out (a jump this long runs away by itself)'))
    x, y = np.log([o[0] for o in out[3:]]), np.log([o[1] for o in out[3:]]); p = -np.polyfit(x, y, 1)[0]; print('   A falls with the power %.2f of step over wavelength; %d steps in the box' % (p, N))
    print('B, one law for a whole stretch that reads the same both ways:'); k = np.linspace(0.02, np.pi - 1e-3, 20001); i = np.abs(k - 0.4).argmin()
    for m in (6, 9, 12):
        om, mir, lt, n = stretch(k, m); print('   %4d steps: growth none (least trace/2 is e^%.2f, so every wave has one real beat), the product is its own mirror image to %.0e, beat over k at k = 0.4: %.6f, even steps %.6f' % (n, lt, mir, om[i] / k[i], 2 * np.arcsinh(np.sin(k[i] / 2)) / k[i]))
    return p
if __name__ == '__main__': main()
