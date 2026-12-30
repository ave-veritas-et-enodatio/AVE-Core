"""Dark energy as a response of the material: one circuit element after the other, held against the measured growth of space.

The current is the pace of growth, H. A form says what the level u answers to. Everything is in units of (100 km/s/Mpc)^2, so
that h^2 = matter + light + level today. The data, the distances and the fitting come from dr_sky.py, another thread's tool
(AVE-Core branch analysis/voxel-pitch-kill-tests, folder research/2026-12-23_spherical-voxel-working-scripts/drift, commit
2de842f). It gives the same figures here as there: 15.01, 1424.51, 45.69 and 1650.18 for a steady level.

  battery     u stays                                                   (steady)
  resistor    u goes as H            E^2 = rest + share E                (late, power 1)
  power       u goes as H to a free power                               (late)
  square      u goes as H^2: a coil's stored energy                     only changes how strongly the rest pulls
  coil        only changes of H answer: dH/dt = -4 pi G (weight + pressure). Its sum is the battery's law with the level as a start value
  coil_leaky  u = g (2 H^2 + dH/dt), the leaky coil that is in print as Ricci dark energy
  past        u = c^2 / (H0 L)^2, L how far light has come, with a head start
  future      the same with L how far light will ever come
  age         the same with the vacuum's own age as light counts it
  transformer dark matter hands the share d of itself to the level at each e of growth (fed)
  friction    dark matter's pressure is -z H: it warms as space grows. No level at all
  switched    a steady level that isn't there before one redshift, and is switched on within a hundredth of a step of growth (version 8, after the check of version 7)
  shared      the two dark parts share the energy 2 k sqrt(dark matter x level), as two coils do that sit side by side
  remembers, remembers_square, two_coils   a second coil with a resistor of its own (second.py): its current, its own energy, the energy it shares with the first
  one number  w, and two numbers w0, wa: the surveys' yardsticks, no make
"""
import functools, math, os, sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dr_sky as D, second as Se
_space = D.space
N = np.linspace(math.log(1e-9), 0, 6001); A = np.exp(N)                        # one grid in ln(size), start to today
def rest(a, wbc): return wbc*a**-3 + D.OG*a**-4 + D.neutrinos(a)
_light = lambda a: D.OG*a**-4 + D.neutrinos(a)
def drawn(y, a): return np.exp(CubicSpline(N, np.log(np.maximum(y, 1e-300)))(np.log(a)))
def rk(f, y0, n0, n1, steps):
    """classical fourth-order steps for dy/dn = f(n, y). gives n and y"""
    d = (n1 - n0)/steps; y, n = y0, n0; out = [(n, y)]
    for _ in range(steps):
        a = f(n, y); b = f(n + d/2, y + d/2*a); c = f(n + d/2, y + d/2*b); e = f(n + d, y + d*c); y = y + d/6*(a + 2*b + 2*c + e); n += d; out.append((n, y))
    q = np.array(out); return q[np.argsort(q[:, 0])]
@functools.lru_cache(maxsize=64)
def horizon(sign, c, h, wbc, steps=700):
    """u' = u (-2 + sign (2/c) sqrt(u)/E): + future, - past. from today back to a = 1e-5, before that as it was thinning"""
    ol = h*h - wbc - D.OREST; r = lambda n: float(rest(math.exp(n), wbc))
    f = lambda n, l: -2 + sign*2/c*math.sqrt(math.exp(l)/(r(n) + math.exp(l)))
    return rk(f, math.log(ol), 0.0, math.log(1e-5), steps)
def _horizon(sign, dials, a, h, wbc):
    q = horizon(sign, float(dials[0]), float(h), float(wbc)); n = np.log(a); l = CubicSpline(q[:, 0], q[:, 1])(np.clip(n, q[0, 0], 0)); s = (q[1, 1] - q[0, 1])/(q[1, 0] - q[0, 0])
    return np.exp(np.where(n < q[0, 0], q[0, 1] + s*(n - q[0, 0]), l))
@functools.lru_cache(maxsize=64)
def age(h, wbc):
    """u = n^2/(H0 eta)^2, eta the age as light counts it: u(today) sets n, then eta and u are brought into line"""
    ol = h*h - wbc - D.OREST; r = rest(A, wbc); u = np.full_like(A, ol)
    for _ in range(60):
        eta = A[0]/np.sqrt(r[0]*A[0]**4) + cumulative_simpson(1/(A*np.sqrt(r + u)), x=N, initial=0); v = ol*(eta[-1]/eta)**2
        if np.max(np.abs(v/u - 1)) < 1e-10: break
        u = v
    return u, math.sqrt(ol)*eta[-1]
@functools.lru_cache(maxsize=64)
def friction(h, wbc, wb, steps=500):
    """dark matter with the pressure -z H and no level: z is hunted until the early sky's amount comes out"""
    now = h*h - wb - D.OREST; n1 = math.log(1e-4)
    def go(z):
        f = lambda n, x: 3*z*math.sqrt(max(1e-12, wb*math.exp(-3*n) + float(_light(math.exp(n))) + x*math.exp(-3*n)))*math.exp(3*n)          # x = amount times size cubed
        return rk(f, now, 0.0, n1, steps)
    miss = lambda z: go(z)[0, 1] - (wbc - wb); lo, hi = 0.0, 0.8*h
    if miss(lo) < 0: return go(0.0), 0.0
    z = brentq(miss, lo, hi, xtol=1e-10) if miss(hi) < 0 else hi; return go(z), z
def early_share(form, dials, h, wbc):
    """what the level adds to the matter and to the light long ago, over what's really there"""
    if form == 'coil_leaky': g = dials[0]; return 2/(2 - g), 1.0
    if form == 'square': k = h*h/(wbc + D.OREST); return k, k
    return 1.0, 1.0
def space(make, dials, a, h, wbc, wb):
    ol = h*h - wbc - D.OREST
    if isinstance(make, tuple):                                                 # a second coil: which energy, how it starts, and when, unless that's fitted, too
        u = Se.level(make[0], tuple(dials) + tuple(make[2:]), a, h, wbc, make[1]); return (np.full_like(a, -1.0), a*0, wbc) if u is None else (rest(a, wbc) + u, u, wbc)
    if make == 'switched': u = ol*0.5*(1 + np.tanh((np.log(a) + math.log1p(float(dials[0])))/0.01)); return rest(a, wbc) + u, u, wbc
    if make in ('future', 'past'): u = _horizon(1 if make == 'future' else -1, dials, a, h, wbc); return rest(a, wbc) + u, u, wbc
    if make == 'age': u = drawn(age(float(h), float(wbc))[0], a); return rest(a, wbc) + u, u, wbc
    if make == 'square': e2 = rest(a, wbc)*h*h/(wbc + D.OREST); return e2, e2 - rest(a, wbc), wbc
    if make == 'coil_leaky':                                                    # E^2 = 2/(2-g) matter + light + C a^s, s = 2/g - 4
        g = dials[0]; km = 2/(2 - g); s = 2/g - 4; heavy = D.ONU*D.WARM*a**-3; e = wbc*a**-3*km + _light(a) + heavy*(km - 1)*(D.WARM*a > 1); c = h*h - (wbc*km + D.OREST + D.ONU*D.WARM*(km - 1))
        e2 = e + c*a**s; return e2, e2 - rest(a, wbc), wbc*(km if READ == 'growth' else 1.0)
    if make == 'shared':                                                        # the level by itself stays, L. What the two share thins as the square root of the dark matter
        k, dm = dials[0], max(wbc - wb, 1e-9); L = max(math.sqrt(max(k*k*dm + ol, 0.0)) - k*math.sqrt(dm), 0.0)**2; u = L + 2*k*np.sqrt(dm*L*a**-3); return rest(a, wbc) + u, u, wbc
    if make == 'friction':
        q, z = friction(float(h), float(wbc), float(wb)); n = np.log(a); x = CubicSpline(q[:, 0], q[:, 1])(np.clip(n, q[0, 0], 0)); e2 = wb*a**-3 + _light(a) + x*a**-3; return e2, x*a**-3 - (wbc - wb)*a**-3, wbc
    return _space(make, dials, a, h, wbc, wb)
READ = 'growth'                                                                  # what the early sky's amount of matter reads: 'growth' (all that thins like matter) or 'clumps'
D.space = space
class Sky(D.Sky):
    def compare(self, e2, dm, make, dials, h, wbc, wb, early):
        """as in dr_sky, but the sound's way that galaxies keep knows of what the level did long ago"""
        if make not in ('square', 'coil_leaky'): return super().compare(e2, dm, make, dials, h, wbc, wb, early)
        y = D.yard; km, kr = early_share(make, dials, h, wbc)
        D.yard = (lambda b, m: y(b, m)/math.sqrt(kr)) if make == 'square' else (lambda b, m: y(b, wbc*km))      # square: everything grew faster by one factor. leaky coil: as with that much more matter
        try: return super().compare(e2, dm, make, dials, h, wbc, wb, early)
        finally: D.yard = y
def pace(make, dials, p):
    """slowing (+) or speeding up (-) today, and the redshift where it turned"""
    x = np.linspace(-0.9, 0.05, 2000) if False else np.linspace(-1.6, 0, 3201); a = np.exp(x); e2 = space(make, dials, a, *p)[0]; q = -1 - 0.5*np.gradient(np.log(e2), x)
    turn = np.flatnonzero((q[:-1] > 0) & (q[1:] <= 0)); return float(q[-1]), (float(1/a[turn[-1]] - 1) if len(turn) else None)
