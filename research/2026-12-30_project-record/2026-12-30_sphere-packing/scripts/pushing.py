"""Which arrangement stores least when the parts push each other? Same number of parts in the same room, everything else alike.
Gaussian pushing exp(-pi t x^2) for soft (small t) to hard (large t), and charges on an even background (Ewald). Per part. Static, classical, bulk."""
import numpy as np, itertools
from math import pi, sqrt, erfc
from scipy.special import erfc as E
from ours import places, R
def unit(name):
    P, cell = places(name); s = (abs(np.linalg.det(cell))/len(P))**(-1/3); return P*s, cell*s        # room 1 for each part
def shifts(cell, rad):
    n = np.ceil(rad*np.linalg.norm(np.linalg.inv(cell), axis=0)).astype(int)+1; g = np.array(list(itertools.product(*[range(-k, k+1) for k in n])))
    return g@cell
def gauss(name, t):
    P, cell = unit(name)
    if t >= 1:
        T = shifts(cell, 6/sqrt(t)+2); d2 = ((P[None, :, None]+T[None, None]-P[:, None, None])**2).sum(-1); return (np.exp(-pi*t*d2).sum()-len(P))/len(P)
    rec = np.linalg.inv(cell).T; K = shifts(rec, 6*sqrt(t)+2); f = np.abs(np.exp(2j*pi*K@P.T).sum(1))**2/len(P)**2; return (f*np.exp(-pi*(K**2).sum(1)/t)).sum()*t**-1.5-1
def charge(name, a=1.0):
    """energy of unit charges with 1/x pushing, even background, room 1 each"""
    P, cell = unit(name); n = len(P); T = shifts(cell, 6/a); d = np.sqrt(((P[None, :, None]+T[None, None]-P[:, None, None])**2).sum(-1)); d = d[d > 1e-9]
    e = (E(sqrt(pi)*a*d)/d).sum()/(2*n); K = shifts(np.linalg.inv(cell).T, 6*a); k2 = (K**2).sum(1); m = k2 > 1e-12; f = np.abs(np.exp(2j*pi*K@P.T).sum(1))**2
    return e+(f[m]*np.exp(-pi*k2[m]/a**2)/(pi*k2[m])).sum()/(2*n**2)-a-1/(2*a**2)
names = ('fcc', 'hcp', 'bcc', 'cubes', 'diamond', 'srs')
print('GAUSSIAN PUSHING, energy per part over the best one minus 1'); print('  t (soft to hard)  '+'  '.join(f'{n:>9s}' for n in names)+'   least')
for t in (0.4, 0.7, 0.9, 1.0, 1.1, 1.5, 2.5, 4.0):
    e = {n: gauss(n, t) for n in names}; m = min(e.values()); print(f'  {t:16.2f}  '+'  '.join(f'{e[n]/m-1:9.2e}' for n in names)+'   '+min(e, key=e.get))
print('  at t = 1 the two are mirror images in the spectrum: fcc - bcc = %.1e' % (gauss('fcc', 1.0)-gauss('bcc', 1.0)))
print('  mirror rule, bcc at t against fcc at 1/t: ', ['%.1e' % ((1+gauss('bcc', t))-t**-1.5*(1+gauss('fcc', 1/t))) for t in (0.6, 1.7, 3.0)])
aw = (3/(4*pi))**(1/3)
print('CHARGES on an even background, q^2/(4 pi eps) over the radius of a part\'s room (Wigner-Seitz radius)')
c = {n: charge(n)*aw for n in names}; chk = {n: charge(n, 1.3)*aw for n in names}
for n in names: print(f'  {n:8s} {c[n]:.9f}   (other split {chk[n]:.9f})   above the best by {c[n]-min(c.values()):.3e}')
print('  in units of q^2/(4 pi eps) over the width of a part (cube root of its room): srs above bcc %.6f, diamond %.6f, cubes %.6f, fcc %.2e' % tuple((c[n]-c['bcc'])/aw for n in ('srs', 'diamond', 'cubes', 'fcc')))
