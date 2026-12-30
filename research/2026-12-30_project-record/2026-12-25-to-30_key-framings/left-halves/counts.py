"""Counts for one family, and how long a proton lasts if a net ties three quarks to a lepton.
Everything is written as left-handed waves (right halves as their mirror partners with opposite charge)."""
from fractions import Fraction as F
import math
# name: (color copies, weak copies, Y)
fam = {
 'quark pair, left':   (3, 2, F(1,6)),
 'up, right':          (3, 1, F(-2,3)),
 'down, right':        (3, 1, F(1,3)),
 'lepton pair, left':  (1, 2, F(-1,2)),
 'electron, right':    (1, 1, F(1)),
}
nu = {'neutrino, right': (1, 1, F(0))}
def sums(f):
    n   = sum(c*w for c,w,y in f.values())
    y1  = sum(c*w*y for c,w,y in f.values())
    y3  = sum(c*w*y**3 for c,w,y in f.values())
    ww  = sum(c*y for c,w,y in f.values() if w==2)          # weak force squared with Y
    cc  = sum(w*y for c,w,y in f.values() if c==3)          # color squared with Y
    ccc = 2 - 1 - 1                                          # color cubed: left pair 2, two right ones -1 each
    dbl = sum(c for c,w,y in f.values() if w==2)             # number of weak pairs, has to be even
    return n,y1,y3,ww,cc,ccc,dbl
print('waves, sum Y, sum Y^3, weak^2 Y, color^2 Y, color^3, weak pairs')
print('one family             ', *sums(fam))
print('with neutrino, right   ', *sums({**fam,**nu}))
print('electron and its neutrino alone', *sums({k:v for k,v in fam.items() if 'lepton' in k or 'electron' in k}))
# quark number and lepton number against the weak force and against Y
B = {'quark pair, left':F(1,3),'up, right':F(-1,3),'down, right':F(-1,3),'lepton pair, left':F(0),'electron, right':F(0)}
L = {'quark pair, left':F(0),'up, right':F(0),'down, right':F(0),'lepton pair, left':F(1),'electron, right':F(-1)}
for nm,q in (('quark number',B),('lepton number',L)):
    w2 = sum(c*q[k] for k,(c,w,y) in fam.items() if w==2)
    yy = sum(c*w*q[k]*y*y for k,(c,w,y) in fam.items())
    print(nm,'with weak force squared',w2,', with Y squared',yy)
print('difference of the two: weak',1-1,', Y squared',F(-1,2)-F(-1,2))
# layers of four: a+b, b-a, -b, -b
for name,a,b in (('lepton strand',F(1,2),F(1,2)),('quark strand',F(1,2),F(-1,6))):
    print(name,[a+b,b-a,-b,-b],'a^2 b =',a*a*b)
print('sum of a^2 b over one lepton and three quark strands:',F(1,4)*F(1,2)+3*F(1,4)*F(-1,6))
# proton -> positron + pion, dimension six, coefficient 1/M^2 with M = hbar c / a
hbarc = 1.973269804e-16  # GeV m
hbar  = 6.582119569e-25  # GeV s
mp, mpi = 0.93827, 0.13498
# How strongly three quarks in a proton turn into a pion and a positron, by computer at the physical pion weight:
# Yoo, Aoki, Boyle, Izubuchi, Soni, Syritsyn, arXiv 2111.01608 (read in the copy par.nsf.gov/servlets/purl/10335894)
W_LL, W_RL, dW = 0.107, 0.112, 0.03   # GeV^2, left-left and right-left, spread about 0.03
yr = 3.15576e7
def life(a, c=1.0, A=1.0, W=0.11):
    M = hbarc/a                       # a = size of a part, tie of strength c/M^2
    G = mp/(32*math.pi)*(1-(mpi/mp)**2)**2*(c*A*W/M**2)**2
    return hbar/G/yr
lim, lim_next = 2.4e34, 6.3e34        # years: Super-Kamiokande today (2010.16098), Hyper-Kamiokande after ten years
for A,txt in ((1.0,'as it is'),(2.5,'with the usual growth on the way out')):
    for W,wt in ((0.11,'0.11'),(0.08,'0.08'),(0.14,'0.14')):
        t = life(1e-31,1,A,W)
        print(f'{txt}, W0 = {wt}: parts of 1e-31 m, natural strength: {t:.2e} years, {lim/t:.1f} times too short; '
              f'size at the limit {1e-31*(t/lim)**0.25:.2e} m, after ten years of the next detector {1e-31*(t/lim_next)**0.25:.2e} m; '
              f'strength allowed at 1e-31 m {math.sqrt(t/lim):.2f}, then {math.sqrt(t/lim_next):.2f}')
for a,txt in ((3.5e-29,'widest voxel'),(3.4e-34,'21 Planck lengths'),(1.616e-35,'one Planck length')):
    t=life(a); print(f'{txt} {a:.3g} m, as it is: {t:.2e} years; strength allowed {math.sqrt(t/lim):.1e}')
# energy out when a proton ends
print('energy out: %.0f MeV per proton = %.2e J'%((mp)*1e3, mp*1.602176634e-10))
