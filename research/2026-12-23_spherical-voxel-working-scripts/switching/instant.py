"""Q2305: in the sum, the same windows with the same steady part, acting for a duration d: at an instant (d = 0), once a beat for a while, all the time.  Small swings, sums over the pattern (as `second` in ../alike/beats.py).
Slow-down = sum of |w|^2 (2/3 k^2 - 2 k4^2)/(k^2 + k4^2)^2, k the wave number in space, k4 = 2 pi n the harmonic of the beat."""
import sys
import numpy as np
sys.path.insert(0, '../alike')
om = np.exp(2j*np.pi/3); sg = lambda q: 1 - 2*(q % 2)
def windows(b, c, top):
    r = np.arange(-top, top + 1); x, y, z = np.meshgrid(r, r, r, indexing='ij'); f = lambda q: np.exp(-2*np.pi**2*(b*b*(x*x + y*y + z*z - q*q) + c*c*q*q)); s = (x + y + z) % 2
    return sg(x + s)*f(x) + om*sg(y + s)*f(y) + om**2*sg(z + s)*f(z), x*x + y*y + z*z, s                     # s: parity of the harmonics that go with this wave
def cost(b, c, d, top=14, nmax=4000):
    W, h2, s = windows(b, c, top); a = np.abs(W)**2; steady = a[s == 0].sum(); tot = 0.
    H2, inv = np.unique(np.where(s == 0, 2*h2, 2*h2 + 1), return_inverse=True); w = np.bincount(inv.ravel(), a.ravel())
    for key, ww in zip(H2, w):
        if ww < 1e-16*steady: continue
        q, p = key // 2, key % 2; n = np.arange(-nmax, nmax + 1); n = n[(n % 2) == p]
        if q == 0: n = n[n != 0]
        g = np.exp(-(2*np.pi*d*n)**2); tail = -2*np.sum(1./np.arange(nmax + 1 + (nmax + 1 + p) % 2, 40*nmax, 2.)**2)*2 if d == 0 else 0.
        tot += ww*((g*(2/3*q - 2.*n*n)/(q + n*n)**2).sum() + tail)
    return tot/steady/4/np.pi**2                                      # per (steady part)^2
print("slow-down over the square of the steady part; minus means faster than light")
for b, c in ((.25, .25), (.2, .2), (.2, .1), (.15, .15), (.1, .1), (.1, .05), (.15, .02)):
    W, h2, s = windows(b, c, 14); a = np.abs(W)**2; m = (s == 0) & (h2 > 0); rest = (a[m]*2/3/h2[m]).sum()/a[s == 0].sum()/4/np.pi**2; o = [cost(b, c, d) for d in (0., b/2, b, 2*b)]; lo, hi = 0., .6
    for _ in range(40):
        mid = (lo + hi)/2
        if cost(b, c, mid, top=10, nmax=60 if mid > .02 else 1500) > 0: hi = mid
        else: lo = mid
    print(f"   window b = {b}, across c = {c}: at an instant {o[0]:+.5f}, d = b/2 {o[1]:+.5f}, d = b {o[2]:+.5f}, d = 2b {o[3]:+.5f}, all the time {rest:+.5f}; instant over all the time {o[0]/rest:+.1f}; right length d = {hi:.4f} = {hi/b:.3f} b", flush=True)
