"""Step 4, hard spot 1. (a) Does noise on a capacitor that color's own waves shake give the 4 of 4 - 1/3? (b) The same number from little magnets (a ferrite). (c) Does a capacitor with a threshold give a string?
Borrowed: color's law (three phases, its charge per wave), noise of half a beat per way of ringing. Written 2026-12-30."""
import numpy as np, math, json, time
from scipy.integrate import quad
from scipy.optimize import minimize
t0 = time.time(); import sys; NIT = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
print('(a) NOISE ON A CAPACITOR. Color\'s own sideways waves shake the capacitor between two charges: 1/C becomes (1+x)^-2/C with x of mean nought.')
def shell(q, k=1.):      # one shell of noise at wave number q: 3 <x^2> per unit of (strength g^2 times 3 colors)
    f = lambda c: (1-c*c)/(k*k+q*q-2*k*q*c); return 3*q*q/(4*math.pi**2)*quad(f, -1, 1, epsabs=1e-13, points=[min(1, q/k, k/q)-1e-9])[0]/(2*q)
def upto(Q): return quad(lambda l: shell(math.exp(l))*math.exp(l), math.log(1e-5), math.log(Q), limit=400, epsabs=1e-11)[0]
pts = [10., 100., 1000., 1e4]; I = [upto(Q) for Q in pts]
for i in range(3): print('   noise from %6.0f to %6.0f times the wave number read: the voltage rises by %.5f x g^2 x colors, which is %.4f in the units of color\'s law (it has 4 there)' % (pts[i], pts[i+1], I[i+1]-I[i], (I[i+1]-I[i])/math.log(10)*8*math.pi**2/1))
x = np.random.default_rng(1).normal(0, .1, 4_000_000); print('   in plain numbers: shake a capacitor by +- 10 %% (up as often as down) and the mean voltage goes UP by %.4f = 3 x 0.1^2: the slack side gives more than the stiff side takes' % (np.mean((1+x)**-2)-1))
print('(b) LITTLE MAGNETS. Energy of the noise in a steady field, by the usual sum over orbits: each sway with a magnet of m units gives 4 m^2 - 1/3 (lining up minus eddy currents):')
def B2(m, s=5e-4):       # sum over orbits of (n + 1/2 + m), smoothly cut, less what is there without a field: -B2/2. Returns B2, which should be m^2 - 1/12
    v = np.arange(0, 100000)+.5+m; return -2*(np.sum(v*np.exp(-s*v))-1/s**2)
for lab, m, says in (('a sway with no magnet', 0, 'it shades'), ('an electron, half a unit', .5, 'sign turned by exclusion: it shades'), ('a wave of color, one unit', 1., 'it strengthens')):
    print('   %-28s summed %.4f, by the formula 4 m^2 - 1/3 = %.4f: %s' % (lab, 4*B2(m), 4*m*m-1/3, says))
print('(c) A CAPACITOR WITH A THRESHOLD: it carries nothing until the field gets to E0. Energy stored: E0 x D + D^2/2. Two charges +Q, -Q apart by R, on a grid round their axis (E0 = 1, Q = 4 pi, so a lone charge reaches E0 at length 1)')
h = .125; Rm, Zm = 7., 13.; nr, nz = int(Rm/h), int(Zm/h); rc = (np.arange(nr)+.5)*h; vol = 2*math.pi*rc*h*h      # phi on nodes (nr+1, nz+1), phi = 0 on the middle plane z = 0
rn = np.arange(nr+1)*h; zn = np.arange(nz+1)*h; Q = 4*math.pi; b = .45
def solve(R, thr, phi0=None):
    w = np.exp(-((rn[:, None])**2+(zn[None]-R/2)**2)/2/b/b); vn = np.zeros((nr+1, nz+1))
    for (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1)): vn[i:nr+i, j:nz+j] += vol[:, None]/4
    w = w*vn; w *= Q/w.sum()
    def fg(v):
        p = np.zeros((nr+1, nz+1)); p[:, 1:] = v.reshape(nr+1, nz); a, bb, c, d = p[:-1, :-1], p[1:, :-1], p[:-1, 1:], p[1:, 1:]
        er = (bb+d-a-c)/2/h; ez = (c+d-a-bb)/2/h; E = np.sqrt(er*er+ez*ez+1e-18); ex = np.maximum(0, E-thr); J = np.sum(w*p)-np.sum(.5*ex**2*vol[:, None])
        f = ex/E*vol[:, None]/2/h; gr, gz = f*er, f*ez; g = w.copy(); g[1:, :-1] -= gr-gz; g[1:, 1:] -= gr+gz; g[:-1, :-1] -= -gr-gz; g[:-1, 1:] -= -gr+gz
        return -J, -g[:, 1:].ravel()
    x0 = (np.minimum(zn[None, 1:], R/2)*np.ones((nr+1, 1))).ravel()*max(thr, .3) if phi0 is None else phi0
    s = minimize(fg, x0, jac=True, method='L-BFGS-B', options=dict(maxiter=NIT, maxfun=2*NIT, maxcor=30, ftol=1e-13, gtol=1e-7)); p = np.zeros((nr+1, nz+1)); p[:, 1:] = s.x.reshape(nr+1, nz)
    a, bb, c, d = p[:-1, :-1], p[1:, :-1], p[:-1, 1:], p[1:, 1:]; er = (bb+d-a-c)/2/h; ez = (c+d-a-bb)/2/h; E = np.sqrt(er*er+ez*ez+1e-18); f = np.maximum(0, E-thr)/E
    return -2*s.fun, f*er, f*ez, s.nit
Rs = [5., 7., 9., 11.]; V = []; keep = {}
for R in Rs:
    e, dr, dz, nit = solve(R, 1.); V.append(e); keep[R] = (dr, dz); mid = -dz[:, 0]; cum = np.cumsum(mid*2*math.pi*rc*h); r50 = np.interp(.5*Q, np.abs(cum), rc+h/2); r90 = np.interp(.9*Q, np.abs(cum), rc+h/2)
    print('   R = %4.0f: energy %8.3f; flux through the middle %.4f of Q; half of it within %.2f, nine tenths within %.2f   [%d steps, %.0f s]' % (R, e, abs(cum[-1])/Q, r50, r90, nit, time.time()-t0))
print('   pull = energy per length: ' + ', '.join('%.3f' % ((V[i+1]-V[i])/(Rs[i+1]-Rs[i])/Q) for i in range(3)) + ' of charge x threshold. It settles at 1: the pull doesn\'t fall off')
print('   a plain capacitor at the same distances: ' + ', '.join('%.3f' % (Q/4/math.pi*(1/Rs[i]-1/Rs[i+1])/(Rs[i+1]-Rs[i])) for i in range(3)) + ': it dies as 1/R^2')
print('   why: field lines can\'t cost less than E0 each per meter, and the shortest road is straight. That\'s exact at every distance: energy >= Q x E0 x R')
for p in (1.1, 1.25, 1.4, 1.5, 1.75, 2.): print('   a softer capacitor, energy as D^%.2f (volts as D^%.2f): energy grows as R^%.1f, the pull as R^%.1f' % (p, p-1, 3-2*p, 2-2*p))
print('   color\'s numbers: pull 0.18 GeV^2, strength 0.5, charge^2 = 4 pi x 0.5 x 4/3: a two-state medium (dark or lit) needs %.2f GeV for its fourth root and gives a string %.2f fm in radius' % ((.18**2/2/(4*math.pi*.5*4/3))**.25, math.sqrt(math.sqrt(4*math.pi*.5*4/3/2/(.18**2/2/(4*math.pi*.5*4/3)))/math.pi)*.1973))
np.savez_compressed('/tmp/s4/string.npz', dr=keep[9.][0], dz=keep[9.][1], rc=rc, h=h)
print('%.0f s' % (time.time()-t0))
