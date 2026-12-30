"""A second coil beside the growth of space, shorted through a resistor of its own (offered by the independent check of version 5, worked out here again from the loop law).

The pace H is the current in the first coil. The second coil feels only changes of it:   L di/dt + R i = -M dH/dt.
With s = R/L and the current counted in units of (M/L) it reads   di/dt = -s i - dH/dt.   Put phi = i + H, and phi is the pace that the coil remembers:
      dphi/dt = s (H - phi),   i = phi - H     remembered pace less present pace. 1/s is the coil's own time.
What the level goes as:
  remembers         u = A i          the current
  remembers_square  u = A i^2        the energy that the second coil stores by itself
  two_coils         u = A H i        the energy that two coils share: the textbook's mutual inductance
A is set so that today's level comes out. The start is a number, too: either no current at the redshift zs ('rest'), or no flux ('flux': a current that cancels the whole pace)."""
import ctypes, functools, hashlib, math, os, subprocess, sys, tempfile
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dr_sky as D
MAKES = ('remembers', 'remembers_square', 'two_coils')
START = 'rest'
def _program():
    """second.c, built once into the temporary folder"""
    src = os.path.join(HERE, 'second.c'); so = os.path.join(tempfile.gettempdir(), 'second_%s.so' % hashlib.sha256(open(src, 'rb').read()).hexdigest()[:12])
    if not os.path.exists(so): subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-o', so + '.%d' % os.getpid(), src, '-lm'], check=True); os.replace(so + '.%d' % os.getpid(), so)
    f = ctypes.CDLL(so).march; d = ctypes.c_double; v = np.ctypeslib.ndpointer(float, flags='C'); f.restype = d; f.argtypes = [ctypes.c_int, d, d, ctypes.c_int, v, d, ctypes.c_int, v, v]; return f
MARCH = _program()
@functools.lru_cache(maxsize=64)
def solve(make, s, zs, h, wbc, start, steps=None):
    """gives ln(size) from the start on, the level, the pace, the remembered pace and the strength A. None: no strength gives today's pace"""
    n0 = -math.log1p(zs); steps = steps or max(400, int(-n0/0.004)); dn = -n0/steps; n = np.linspace(n0, 0, 2*steps + 1); a = np.exp(n); k = MAKES.index(make)
    r = np.ascontiguousarray(wbc*a**-3 + D.OG*a**-4 + D.neutrinos(a)); F, P = np.empty(steps + 1), np.empty(steps + 1); miss = lambda A: MARCH(k, A, s, steps, r, dn, int(start == 'flux'), F, P) - h
    x0, old = 0.0, miss(0.0)
    if old >= 0: return None                                                    # no level needed
    for x in np.geomspace(1e-9, 1e3, 240):                                      # the smallest strength that gives today's pace
        new = miss(x)
        if new >= 0: break
        x0, old = x, new
    else: return None
    A = brentq(miss, x0, x, xtol=1e-300, rtol=1e-14, maxiter=200) if new > 0 else x; miss(A); H, f = P.copy(), F.copy(); i = f - H
    return n[::2], {'remembers': A*i, 'remembers_square': A*i*i, 'two_coils': A*H*i}[make], H, f, A
def level(make, dials, a, h, wbc, start='rest'):
    """the level at the sizes a, times h^2. Before the coil begins there's none. None: nothing gives today's pace"""
    s, zs = float(dials[0]), float(dials[1]); q = solve(make, s, zs, float(h), float(wbc), start)
    if q is None: return None
    n = np.log(a); return np.where(n < q[0][0], 0.0, CubicSpline(q[0], q[1])(np.clip(n, q[0][0], 0)))
if __name__ == '__main__':                                                      # two limits that can be done by hand, and finer steps
    h, w = 0.68, 0.142
    n, u, H, f, A = solve('remembers', 1e-9, 1100.0, h, w, 'rest'); print('no resistor: the remembered pace stays where it was, to %.1e' % np.max(np.abs(f/f[0] - 1)))
    for s in (100.0, 400.0, 1600.0):
        n, u, H, f, A = solve('remembers', s, 3.0, h, w, 'rest', 60000); d = -np.gradient(H, n)*H/s; k = slice(30000, -4); print('resistor %5.0f: current = -(dH/dt)/s, to %.1e (has to fall like 1/s)' % (s, np.max(np.abs((f - H)[k]/d[k] - 1))))
    for m in MAKES:
        a, b = (solve(m, 0.4, 3.5, h, w, 'rest', k) for k in (400, 3200)); x = np.linspace(a[0][0], 0, 50); print('%-17s eight times finer steps move the level by %.1e of today\'s' % (m, np.max(np.abs(CubicSpline(a[0], a[1])(x) - CubicSpline(b[0], b[1])(x)))/b[1][-1]))
