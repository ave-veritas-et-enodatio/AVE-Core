# How long a wave stays on ONE leaning row whose lean stops where light just stands still (v = 1).
# On a net, light outward runs at c cos(k/2) and the lean carries inward at c v cos(k), k = phase from part to part.
# At v = 1 what is left is c (3/8) k^2, outward, with w = (c/s) k^3/8. So the pace is 1.5 c (w s/c)^(2/3).
# Plain arithmetic, nothing stepped in time. By hand, read by nobody.
import math
G=6.67430e-11; c=2.99792458e8; Ms=1.98847e30; hb=1.054571817e-34; eV=1.602176634e-19
yr=3.15576e7
def stay(M,s,w):
    r=2*G*M*Ms/c**2
    return r/(1.5*c*(w*s/c)**(2/3))
waves=[('250 Hz',2*math.pi*250),('visible light, 2.3 eV',2.3*eV/hb),('1 keV',1e3*eV/hb),
       ('an electron at rest',510998.95*eV/hb),('a proton at rest',938.272e6*eV/hb)]
for M in (67.9,4.3e6):
    for s in (1e-31,1.616e-35):
        print('hole of',M,'suns, parts',s,'m wide')
        for n,w in waves:
            t=stay(M,s,w)
            print('   %-22s %.2g years (%.3g days)'%(n,t/yr,t/86400))
# the lowest state: with |v| <= 1 each link's energy is a sum of squares, so nothing can grow
import random
random.seed(1)
worst=1e9
for _ in range(200000):
    v=random.uniform(-1,1); d,p,q=[random.gauss(0,1) for _ in range(3)]
    worst=min(worst, d*d/2+v*d*(p+q)/2+(p*p+q*q)/4)
print('least energy of one link in 200,000 draws with a lean of at most 1: %.2e (never below zero)'%worst)
