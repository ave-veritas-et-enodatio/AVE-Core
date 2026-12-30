"""The count for wide holes (waves run off for good outside) against its law, and what it means for real holes."""
import numpy as np
from newcount import growth
A3=0.0995; law=lambda W,cl=1: ((1/0.2)**2*5*0.5/(2*np.pi**3*A3*W**2/cl))**(1/3)
print('law: growth^3 = (R/r1)^2 kap1 kap2 / (2 pi^3 x %.4f x W^2), so growth = %.3f / W^(2/3) in c/R'%(A3,law(1)))
for W in (100,300,1000,3000,10000,30000,100000): g,b=growth(W,A3*W**2,outer='open',beats=(0,.02,.05,.1,.2)); print('   W=%7d: solved %.5f at beat %.2f, law %.5f, ratio %.3f'%(W,g,b,law(W),g/law(W)),flush=True)
G=6.67430e-11;c=2.99792458e8;Ms=1.98847e30;yr=3.15576e7
print('REAL HOLES, parts 1e-31 m')
for M in (1,3,10,67.9,4.3e6,6.5e9):
    r=2*G*M*Ms/c**2; W=r/1e-31; print('   %8.3g suns: edge %.3g m, %.1e parts, growth %.2e c/R, 2.7 times more in %.1e years (perfectly round and centered on the rows: %.1e)'%(M,r,W,law(W),r/c/law(W)/yr,r/c/law(W,48)/yr))
r=2*G*67.9*Ms/c**2
for s in (1.6e-35,1e-31,3.5e-29,1.4e-22): W=r/s; print('   68 suns, parts %.1e m: %.1e years'%(s,r/c/law(W)/yr))
age=1.38e10*yr; W=r/1e-31; need=r/c/age; print('   68 suns: quiet for the age of the universe needs growth under %.1e c/R; from 0.12 at 100 parts it has to fall at least as W^(-%.2f)'%(need,np.log(0.12/need)/np.log(W/100)))
t=r/c/law(W); print('   the inner edge: time is in proportion to r1/R (kap1 = 1/r1): age of the universe reached at r1/R = %.1e, that is %.0f m'%(0.2*age/t,0.2*age/t*r))
