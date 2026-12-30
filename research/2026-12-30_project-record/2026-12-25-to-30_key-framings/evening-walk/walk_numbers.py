# The numbers told to Grant between 19:22 and 20:02 (Pacific) on December 26, worked again from constants.
from math import *
from scipy.integrate import quad
from scipy.stats import binom
c=299792458.;hb=1.054571817e-34;h=2*pi*hb;G=6.6743e-11;e=1.602176634e-19;me=9.1093837e-31;kB=1.380649e-23
yr=3.15576e7;Gyr=1e9*yr;Mpc=3.0857e22
d=3.5e-29; lc=hb/(me*c)
beat=hb*c/d
print('beat',beat,'J  electron length',lc,'m')
print('--- weight as a reflection a voxel',d/lc)
print('--- strong/weak: plain row, c=2td/hbar, mc2=t1-t2:',' (t1-t2)/t =',2*d/lc,'; each off the mean by',d/lc)
print('    repeat 2d =',2*d,' wave 4d =',4*d,' stop band keV',2*me*c*c/e/1e3)
# cosmology
H0=67.4e3/Mpc; Om=0.315; OL=0.685
rc=3*H0**2/(8*pi*G); print('--- critical energy density',rc*c*c,' dark energy',OL*rc*c*c,'J/m3')
zs=1090.; print('    size ratio since the oldest light',1+zs,' G ~ d^2 change',(1+zs)**2)
H=lambda a: H0*sqrt(Om/a**3+OL)
dbl=quad(lambda a:1/(a*H(a)),1,2)[0]/Gyr
print('    doubling: today\'s rate',log(2)/H0/Gyr,' next doubling',dbl,' dark energy alone',log(2)/(H0*sqrt(OL))/Gyr,'Gyr')
for z in (5.7,6.5,7,7.9): print('    z',z,'matter/dark',Om/OL*(1+z)**3,' size',1+z,' pull',(1+z)**2,' count',(1+z)**3,' age Gyr',quad(lambda a:1/(a*H(a)),1e-6,1/(1+z))[0]/Gyr)
print('    G ~ 1/count: dG/G per yr',3*H0*yr)
print('    2GM/(c2R) at c/H0:',2*G*(4/3*pi*(c/H0)**3*rc)/(c*c*(c/H0)),' at c*age:',end=' ')
t0=quad(lambda a:1/(a*H(a)),1e-9,1)[0]; print((H0*t0)**2,' age',t0/Gyr,' matter alone',Om)
# star under 500 G: no brighter than Eddington
Ms=1.989e30; k=0.034; Ledd=4*pi*500*G*Ms*c/k; E=0.007*0.7*Ms*c*c
print('--- star, 500 G: longest-lived bound',E/Ledd/yr,'years at the Eddington limit; Chandrasekhar mass down by',500**1.5)
# whirl
w=7.6e-10; R=46.3/ (c/H0/(9.4607e15*1e9)); print('--- whirl: v/c at the rim',w*R,' energy share',0.5*0.4*(w*R)**2)
# offset
rho=19000/d**3; print('--- 19,000 J a voxel:',rho,'J/m3, times what space holds',rho/(OL*rc*c*c),' collapse in',pi/sqrt(8*pi*G*rho/c**2/3),'s')
# weak force
print('--- weak reach',hb*c/(80.369e9*e),'m ; neutron decay keV',(939.56542-938.27209-0.51100)*1e3)
# spin counts
print('--- 158 vs 105: one side',binom.sf(157,263,.5),' both sides',2*binom.sf(157,263,.5))
# push to c/2
print('--- push to c/2 keV',511.0*(1/sqrt(1-.25)-1))
print('--- moon ranging ~1e-13/yr is smaller than 3H0 by',3*H0*yr/1e-13)
