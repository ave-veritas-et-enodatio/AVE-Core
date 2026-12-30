"""A weight on every fold in time: what it does to an electron, and whether rarer folds help.

Asked by the audit thread's finding of 2026-12-30, 22:34 UTC (its two readers' number, taken over, not worked again here): light's noise lays a weight c = 0.0103 on each fold (weight times thickness, no unit).
Put in: a free electron with the textbook law (Dirac), one even net between folds, the weight c laid on each fold by hand, a fade on the net read as a beat. Lumped at the folds, lossless, small signal.
One stretch from fold to fold: T = K exp(-L H) K, H = p a + m b, K = exp(-c b/2), a b = -b a, a^2 = b^2 = 1. Both factors have determinant 1, so half the trace of T is cosh(E L):
   cosh(E L) = cosh(c) cosh(E0 L) + sinh(c) (m/E0) sinh(E0 L),   E0^2 = p^2 + m^2.      At rest E = m + c/L = M, the weight one measures.
Not worked: where the 0.0103 comes from, light tied on beyond that, quarks with the color force's noise. Energy: a fold puts nothing in and takes nothing out of a free wave, E is the same from fold to fold.
Top speed as slow electrons show it: rest energy over (inertia times light's speed squared) -> C2 = M d2E/dp2 at p = 0
"""
import numpy as np, mpmath as mp
mp.mp.dps = 60
c0 = mp.mpf('0.0103')
def E(p, m, L, c):
    e0 = mp.sqrt(p*p + m*m); s = L if e0 == 0 else mp.sinh(e0*L)/e0
    return mp.acosh(mp.cosh(c)*mp.cosh(e0*L) + mp.sinh(c)*m*s)/L
def C2(y, c):
    """closed form, y = M L"""
    x = y - c
    return (y/x)*(1 - mp.sinh(c)*mp.sinh(x)/(x*mp.sinh(y)))
def by_matrix(p, m, L, c):
    H = mp.matrix([[m, p], [p, -m]]); K = mp.matrix([[mp.exp(-c/2), 0], [0, mp.exp(c/2)]]); T = K*mp.expm(-L*H)*K
    return mp.acosh((T[0, 0] + T[1, 1])/2)/L
print('1. the short formula against the matrices themselves')
for p, m, L, c in ((0.3, 0.1, 5, 0.0103), (0.01, -0.002, 5, 0.0103), (1.1, 0.4, 2, 0.5)):
    p, m, L, c = map(mp.mpf, (p, m, L, c)); print('   p %s m %s L %s c %s: %s, off by %s' % (mp.nstr(p, 4), mp.nstr(m, 4), mp.nstr(L, 4), mp.nstr(c, 4), mp.nstr(E(p, m, L, c), 12), mp.nstr(abs(E(p, m, L, c) - by_matrix(p, m, L, c)), 2)))
print('2. long waves of an electron with no weight left (the net\'s own weight set to -c/L): its speed over light\'s, less 1')
for L in (3, 100, 10**6):
    L = mp.mpf(L); p = mp.mpf(10)**-12/L; print('   L %-8s %s   (sinh c / c - 1 = %s)' % (mp.nstr(L, 7), mp.nstr(E(p, -c0/L, L, c0)/p - 1, 6), mp.nstr(mp.sinh(c0)/c0 - 1, 6)))
print('3. other arrangements of folds, all with no weight left on the average: speed^2 = <exp 2W><exp -2W>, W the weight added up along time. Never under 1')
g = np.random.default_rng(1)
def comb(places, weights):
    t = np.sort(np.array(places, float)); w = np.array(weights, float); bulk = -w.sum(); edges = np.r_[0, t, 1]; W = 0.0; a = b = 0.0            # W runs down (or up) evenly between folds and jumps at them
    for i in range(len(edges) - 1):
        d = edges[i + 1] - edges[i]; s = 2*bulk*d
        f = lambda z: np.expm1(z)/z if abs(z) > 1e-12 else 1.0
        a += np.exp(2*W)*d*f(s); b += np.exp(-2*W)*d*f(-s); W += bulk*d
        if i < len(w): W += w[i]
    return np.sqrt(a*b) - 1
c = 0.0103; print('   even, all alike %.3e; alike in weight, uneven places %.3e to %.3e; every second fold with the opposite weight %.3e; of two kinds, c and c/3 %.3e; random weights of size c, 1,000 draws of 6: least %.1e' % (
    comb([0.5], [c]), *(lambda v: (min(v), max(v)))([comb(g.random(6), [c]*6) for _ in range(1000)]), comb([0.25, 0.75], [c, -c]), comb([0.25, 0.75], [c, c/3]), min(comb(g.random(6), c*g.normal(size=6)) for _ in range(1000))))
print('4. a real electron, with its rest beat: how far its top speed is off light\'s, by how many of its own lengths (3.862e-13 m) lie from fold to fold')
for y in ('0.001', '0.0466', '0.3', '1', '3', '10', '100', '1e4', '1e8', '1e11'):
    y = mp.mpf(y); print('   M L %-8s off by %-12s  c^2/6 = %s, c^2/(2 M L) = %s' % (mp.nstr(y, 5), mp.nstr(mp.sqrt(C2(y, c0)) - 1, 5), mp.nstr(c0**2/6, 4), mp.nstr(c0**2/(2*y), 4)))
print('   check by differences at M L = 3: %s' % mp.nstr((lambda L, m, h: mp.sqrt((m + c0/L)*2*(E(h, m, L, c0) - E(mp.mpf(0), m, L, c0))/h**2) - 1)(mp.mpf(3), 1 - c0/3, mp.mpf(10)**-15), 6))
print('5. fast electrons, from M L = 0.0466 (folds 1.8e17 layers of 1e-31 m apart): E less sqrt(p^2 + M^2), over p')
L = mp.mpf('0.0466'); m = 1 - c0/L
for p in ('0.1', '1', '10', '21.5', '100', '1e3', '1e6', '1e9'):
    p = mp.mpf(p); print('   momentum %-8s of the electron\'s weight: %s' % (mp.nstr(p, 4), mp.nstr((E(p, m, L, c0) - mp.sqrt(p*p + 1))/p, 4)))
print('6. so how far apart, with nothing set on the folds? Limit: ions whose electrons stand at right angles agree to some 1e-20 to 1e-21 (arXiv 1809.10742). A top speed off by d (alike in all directions where the net rests)')
print('   shows them d times the square of our speed through the net: 1e-4 of light\'s is the least (the Earth\'s own way round the Sun), 1.23e-3 if the net rests where the sky\'s old glow looks alike all round')
lam = 3.8615926796e-13; cc = float(c0)
for ion in (1e-20, 1e-21):
    for b in (1e-4, 1.23e-3):
        lim = ion/b**2; d = cc**2*lam/(2*lim); print('   ions to %.0e, our speed %.2e: off by at most %.1e; folds %.1e m of light\'s way apart (%.1e s), %.1e layers of 1e-31 m or %.1e of 2.1e-27 m; or 1.8e17 layers and the weight on the fold set to %.1f digits' % (ion, b, lim, d, d/2.99792458e8, d/1e-31, d/2.1e-27, np.log10(cc/np.sqrt(6*lim))))
print('7. the same weight on a fold in SPACE is a wall, c (hbar c) delta(x): it lifts a hydrogen atom\'s electron by c (hbar c)/(2 a0) = %.1f eV, wherever a fold is, however far the next one. The atom is held by 13.6 eV' % (cc*197.3269804/(2*0.0529177)))
print('   a fast electron is thrown back at each by tanh(c)^2 = %.2e, whatever its wavelength (waves far longer than the stretch between even folds aside)' % np.tanh(cc)**2)
