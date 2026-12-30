# after the author's answer: rare shares. Slope of a nucleus's quark share beyond one nucleon's push, in powers of ten for each further nucleon: 3 (cumulative pions) to 6.5 (F2 at x>1, exp(-15 x)); chances 1e27, less 1e2 at one nucleon
import numpy as np
from scipy.special import beta
HC,MN,LP=1.973269804e-7,0.93827209e9,1.616255e-35; E,A=3.2e20,56
for s in (2.5,3.1,3.6,6.5):
    n=1+25/s
    for nm,c in (('8 grips edge',1/12),('8 grips body',1/18),('foam thrown',.0115),('foam evened',.0055)):
        y=min(n/A,2/3); d=HC/E*np.sqrt((A*MN)**2/(2*E**2)*y/(1-y)/(c*y**3)); print(f'slope {s}: up to {n:.1f} nucleons, {nm:12s} {d:.1e} m = {d/LP:.2f} Planck lengths')
# 24 grips: E=k(1+cl k^4 d'^4) light, quarks 16 times; d' one layer = d/sqrt2
u5=2*beta(5.7,4.3)/beta(.7,4.3)+beta(5.7,5.5)/beta(.7,5.5)
for A in (1,56):
    for nm,cl in (('face',1/640),('body',1/540)):
        y=np.logspace(-9,-.001,400001); gain=16*cl*u5/A**4*(1-(1-y)**5)-cl*y**5; need=(A*MN)**2/(2*E**2)*y/(1-y); ok=gain>0
        r=(need[ok]/gain[ok]); i=r.argmin(); print('24 grips',A,nm,'%.1e m at y=%.1e; largest y that can be shed %.4f (1/56=%.4f)'%(np.sqrt(2)*HC/E*r[i]**.25,y[ok][i],y[ok].max(),1/56))
