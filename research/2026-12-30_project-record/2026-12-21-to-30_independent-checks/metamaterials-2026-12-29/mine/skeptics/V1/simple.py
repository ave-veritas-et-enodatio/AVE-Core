from math import *
hc=1.973269804e-7; s=1e-31; gr=hc/s; me=.51099895e6; c=299792458.; H=67.7e3/3.0857e22; yr=3.15576e7
N=lambda m,w,g=gr:(log(g/m)+log(1-w*w))/-log(w)
print('stages at 6 dB: e %.1f mu %.1f tau %.1f top %.1f'%tuple(N(m,.5) for m in (me,105.658e6,1776.9e6,172.6e9)))
v=246.22e9/sqrt(2); print('Higgs tie 174 GeV at full strength, right half stages away: %.1f (0.54: %.1f)'%(N(me,.5,v),N(me,.54,v)))
for n in (61,70,80,82,85): print('stack of %d stages, straight tie left half to its partner: %.2e eV (0.50), %.2e eV (0.54)'%(n,gr*.75*.5**n,gr*(1-.54**2)*.54**n))
for lim in (.45,.05): print('stages for a tie under %.2f eV: %.1f at 0.50, %.1f at 0.54'%(lim,N(lim,.5),N(lim,.54)))
for n,db in ((61.3,20*log10(2)),(73.7,5),(91.8,4)):
    w=10**(-db/20); L=-log(w); sens=n*L-2*w*w*L/(1-w*w)
    print('%.1f stages at %.2f dB: share off for a quarter %.2f in 1000; d ln weight/d ln(dB) %.1f; dB off by 3 in 1000 -> weight %.1f percent; dB off for a quarter %.2f percent'%(n,db,1000*log(1.25)/(n-2*w*w/(1-w*w)),sens,100*(exp(.003*sens)-1),100*log(1.25)/sens))
print('13 percent more or less loss per stage would change the weight by e^%.1f = %.0f times'%(.13*42.4,exp(.13*42.4)))
mp=938.27e6; print('ln(part/proton) %.1f'%log(gr/mp)); mt=172.6e9
ia=1/.1085+7/(2*pi)*log(gr/mt); print('1/strong strength at the part %.1f; 2pi/(7a) %.1f, 2pi/(9a) with heavy quarks held %.1f'%(ia,2*pi*ia/7,2*pi*ia/9))
print('oldest light part %.2e m; first minutes (z 3.4e8) %.1e m, Planck/that %.0f'%(s/1090,s/3.4e8,1.616e-35/3e-40))
print('H c^2 per year %.2e J/kg'%(H*yr*c*c))
print('swap 1e-3 against 1e-21, 1e-20: %.0f %.0f digits'%(log10(1e-3/1e-21),log10(1e-3/1e-20)))
# skew at next order at a corner of centered cubes: pace differs by 1.155*(turn)*(a) between (111) and back; plus-minus half of it. a = cell; part width s: nearest neighbours a*sqrt(3)/2=s
a=2/sqrt(3)*s
for n,E in (('LEP 1e11 eV',1e11),('electrons behind 1 PeV light, 2e15 eV',2e15)):
    print('%s: E a/hc=%.1e, pace off by +-%.1e; light shed if faster by more than m^2/2E^2=%.1e'%(n,E*a/hc,.577*E*a/hc,(me/E)**2/2))
print('hydrogen electron, 3.7 keV: %.1e'%(.577*3.7e3*a/hc))
