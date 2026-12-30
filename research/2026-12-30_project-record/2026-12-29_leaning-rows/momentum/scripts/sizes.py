"""Numbers for the note, by hand formulas."""
import numpy as np
h=1.054571817e-34; c=2.99792458e8; G=6.6743e-11; e=1.602176634e-19; mp=1.67262192e-27; Ms=1.98847e30; yr=3.15576e7
print('whole-turn kick 2 pi hbar/s: '+', '.join('s=%.3g m: %.3g kg m/s'%(s,2*np.pi*h/s) for s in (1.616e-35,1e-31,3.7e-31,1.07e-22)))
M=67.9*Ms; R=2*G*M/c**2
print('68 suns: R %.4g m, R/c %.3g s, energy %.3g J'%(R,R/c,M*c*c))
print('--- moving hole')
for s in (1.616e-35,1e-31,3.5e-29,1.07e-22):
    m=h/(c*s); print('s=%.3g m: hbar/(c s) = %.3g kg = %.2g proton weights; hole off by 1 percent after %.2g lost waves (at -0.7), %.2g kg of protons; digits to trim (all of a star in protons, 1 percent): %.1f'%(s,m,m/mp,.01*M/(.7*m),.01*M/(.7*m)*mp,np.log10(.7*m/(mp*.01))))
print('parts would have to be wider than a proton wave: 0.7 hbar/(mp c)/0.01 = %.2g m'%(.7*h/(mp*c)/.01))
print('energy of speeding up to 370 km/s: a proton %.3g J ; a lost wave, -0.7 hbar/(c s): %.3g J, -1.0: %.3g J at 1e-31 m'%(.5*mp*3.7e5**2,-.35*h/(c*1e-31)*3.7e5**2,-.5*h/(c*1e-31)*3.7e5**2))
print('--- hardest light seen 3.7e15 eV: widest rows that carry it, 2 hbar c/E = %.3g m ; hbar c/E = %.3g m'%(2*h*c/(3.7e15*e),h*c/(3.7e15*e)))
lim=c**4/(16*np.pi*G)*(1.92e-23*e/(h*c))**2; print('most resistance to a stretch allowed: %.3g Pa'%lim)
for s in (1.616e-35,1e-31,3.7e-31,3.5e-29,2*h*c/(3.7e15*e),h*c/(3.7e15*e)): r=.71*h*c/s**4; print('   s=%.3g m: noise resists by %.2g J/m^3, over the limit by 10^%.1f'%(s,r,np.log10(r/lim)))
print('--- squeeze at an inner edge if there is no shortest wave: momentum grows as exp(kappa t)')
E0=mp*c*c; n=np.log(M*c*c/E0)
for k in (1.,5.): print('   slope %g c/R: one fold %.3g s, %.0f folds till one proton holds what the hole weighs: %.3g s'%(k,R/c/k,n,n*R/c/k))
s=1e-31; n2=np.log(1/(s*E0/(h*c))); print('   on rows 1e-31 m the squeeze ends at the width of a part, after %.0f folds, %.3g s; energy of such a wave in the rows frame up to %.3g J'%(n2,n2*R/c/5,2*h*c/s))
