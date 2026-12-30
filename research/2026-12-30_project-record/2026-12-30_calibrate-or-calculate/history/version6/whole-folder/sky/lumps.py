"""Lumps: space that grows unevenly, as in Wiltshire's timescape (tracker solution, arXiv 1306.3208 and 1706.07236). No level at all.
One number, the share of empty regions today, stands where a steady level has the share of matter. The sound's way that galaxies keep is left
free here for both, and the early sky is left out, because nobody has a ready sum for it on lumps. So only the shape is compared."""
import math, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dr_sky as D
def timescape(fv, z):
    """across and along over c/H0 (dressed), at redshifts z"""
    hb = 2*(2 + fv)/(4*fv*fv + fv + 4); b = 2*(1 - fv)*(2 + fv)/(9*fv*hb); t0 = (2 + fv)/(3*hb)                 # H0 = 1
    t = np.geomspace(t0*1e-3, t0, 6000); zz = 2**(4/3)*t**(1/3)*(t + b)/(fv**(1/3)*hb*t*(2*t + 3*b)**(4/3)) - 1
    q = b**(1/3); u = t**(1/3); F = 2*u + q/6*np.log((u + q)**2/(u*u - q*u + q*q)) + q/math.sqrt(3)*np.arctan((2*u - q)/(math.sqrt(3)*q))
    da = t**(2/3)*(F[-1] - F); f = 3*fv*hb*t/(3*fv*hb*t + (1 - fv)*(2 + fv)); H = (4*f*f + f + 4)/(6*t); o = np.argsort(zz)
    return CubicSpline(zz[o], ((1 + zz)*da)[o])(z), 1/CubicSpline(zz[o], H[o])(z), float(zz[-1]), float(H[-1])
def steady(om, z):
    x = np.linspace(0, math.log(1 + 3.0), 3001); a = np.exp(-x); e = np.sqrt(om*a**-3 + 8.5e-5*a**-4 + 1 - om - 8.5e-5); from scipy.integrate import cumulative_simpson
    d = CubicSpline(x, cumulative_simpson(1/a/e, x=x, initial=0)); return d(np.log1p(z)), 1/CubicSpline(x, e)(np.log1p(z)), 0.0, 1.0
def fit(make, sn=None, start=(0.3, 30.0), bao=True):
    bz, bv, bk, root = D.bao(); r = D.rooted(sn, 0.0, 0.0) if sn else None
    def miss(p):
        m, k, *_ = make(p[0], bz); out = []
        if bao: out.append(root @ (p[1]*np.array([{'DV_over_rs': (z*x*x*y)**(1/3), 'DM_over_rs': x, 'DH_over_rs': y}[q] for z, x, y, q in zip(bz, m, k, bk)]) - bv))
        if r: c = make(p[0], D.POSTS)[0]; out += [r[1] @ (5*np.log10(c/D.POSTS)) - r[2], np.array([r[3]])]
        return np.concatenate(out)
    s = least_squares(miss, start, x_scale=(0.05, 1.0), bounds=((0.02, 5), (0.98, 60))); cov = np.linalg.pinv(s.jac.T @ s.jac); return dict(chi2=float(2*s.cost), dial=float(s.x[0]), err=float(math.sqrt(cov[0, 0])), scale=float(s.x[1]), count=(13 if bao else 0) + (len(r[0]) if r else 0))
