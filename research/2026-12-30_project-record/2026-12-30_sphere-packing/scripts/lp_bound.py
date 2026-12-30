"""The bound from the other side (Cohn and Elkies 2003), worked out here and not copied.
A certificate is one curve f of the distance x: f(x) <= 0 from x = r on, its spectrum never below nought. Then NO arrangement of equal balls,
orderly or not, has a share above f(0)/spectrum(0) * (room of a ball of radius r/2). Whoever doubts it needs to look at one curve only.
f = sum c_k L_k(2 pi x^2) exp(-pi x^2); each such piece is its own spectrum up to the sign (-1)^k.
Double precision, checked on a fine grid: a recomputation of what the papers say, not a proof of its own."""
import numpy as np, sys
from math import pi, sqrt, gamma
from scipy.optimize import linprog, minimize_scalar
from scipy.special import jn_zeros, spherical_jn
from scipy.optimize import brentq
from scipy.special import jv
def ball(n): return pi**(n/2)/gamma(n/2+1)
def lag(N, a, u):
    """L_k^a(u)/L_k^a(0) for k = 0..N"""
    out = np.zeros((N+1, len(u))); out[0] = 1; Lm, L = np.ones_like(u), 1+a-u; z = np.ones(N+1); z[1:] = np.cumprod([(k+a)/k for k in range(1, N+1)])
    if N >= 1: out[1] = L/z[1]
    for k in range(1, N): Lm, L = L, ((2*k+1+a-u)*L-(k+a)*Lm)/(k+1); out[k+1] = L/z[k+1]
    return out
def bound(n, N, r, pts=1500):
    a = n/2-1; top = sqrt((4*N+2*a+2)/(2*pi))*1.25
    x = np.concatenate([np.linspace(r, top, pts), np.linspace(top, 4*top, 60)]); t = np.concatenate([np.linspace(0, top, pts), np.linspace(top, 4*top, 60)])
    s = (-1.0)**np.arange(N+1); X = lag(N, a, 2*pi*x**2); Y = lag(N, a, 2*pi*t**2)*s[:, None]
    A = np.concatenate([(X/np.abs(X).max(0)).T, -(Y/np.abs(Y).max(0)).T])
    res = linprog(np.ones(N+1), A_ub=A, b_ub=np.zeros(len(A)), A_eq=[s], b_eq=[1], bounds=[(None, None)]*(N+1), method='highs-ds')
    if res.status != 0: return np.inf, None
    return res.fun*ball(n)*(r/2)**n, res.x
def best(n, N, r0):
    f = lambda r: bound(n, N, r, 700)[0]
    m = minimize_scalar(f, bounds=(r0*0.97, r0*1.03), method='bounded', options=dict(xatol=1e-5)); return bound(n, N, m.x)[0], m.x
def closed(n):
    nu = n/2; g = lambda z: jv(nu, z); z = np.linspace(nu, nu+10, 4000); v = g(z); i = np.where(v[:-1]*v[1:] < 0)[0][0]; j = brentq(g, z[i], z[i+1])
    return j**n/(gamma(nu+1)**2*4**n)
if __name__ == '__main__':
    known = {1: 1.0, 2: pi/sqrt(12), 3: pi/sqrt(18), 4: pi**2/16, 8: pi**4/384, 24: pi**12/479001600}
    print('dim  one-line certificate   my best certificate (pieces)      best arrangement     room left between them')
    for n, r0, Ns in ((1, 1.0, (9, 15)), (2, (4/3)**0.25, (11, 21)), (3, 1.1422, (11, 21)), (4, 1.2039, (11, 21)), (8, sqrt(2), (9, 15, 21)), (24, 2.0, (17, 25))):
        out = [(N, *best(n, N, r0)) for N in Ns]; b = min(o[1] for o in out)
        print(f'{n:3d}  {closed(n):.10g}  ', '; '.join(f'{o[1]:.10g} ({o[0]+1})' for o in out), f'  {known[n]:.10g}   {100*(b/known[n]-1):+.4f} percent')
