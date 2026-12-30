"""Step 1, the proton: from outside the electron's circuit at 1836 times the beat, inside a three-phase star without a neutral wire. 2026-12-30.
From outside lumped or distributed as the electron; inside distributed, lossless, LARGE signal (color loads its own line). Nothing fitted here;
numbers for the inside come from published lattice work.
Energy: 938.27 MeV stored; in at least that much, out nothing while it lasts."""
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.8g (wanted %.8g)'%(g,w))
h,e,c=6.62607015e-34,1.602176634e-19,299792458.; hb=h/2/pi; mp,me=938.27208943,.51099895069; hc=197.3269804
print('1. FROM OUTSIDE'); print('  beat %.6e Hz, %.4f times the electron\'s; one turn of its line %.4f fm; same 4,108 ohm because it has one whole charge'%(mp*1e6*e/h,mp/me,hc/mp))
print('  a line of its own would pass pairs at %.4f GV'%(2*mp/1e3)); mpi0,mpip,mn=134.9768,139.57039,939.56542
t0=mpi0*(1+mpi0/2/mp); t1=((mn+mpip)**2-mp**2)/2/mp; print('  a real one gives way far earlier: light of %.1f MeV knocks a pion off (%.1f for a charged one), %.1f %% of that'%(t0,t1,100*t0/2/mp))
print('2. ITS MAGNET'); mu_p,mu_n=2.7928473446,-1.9130428; print('  one line gives 1, measured %.4f: that sinks one line'%mu_p)
import itertools
# three phases, wiring from the exchange rule: color takes the minus sign, so spin and kind have to match: two alike add to a whole unit, the third joins to one half
def mag(q2,q1): return (4*q2-q1)/3                                     # in units of the quark's own magnet, both quarks with the same weight
P,N=mag(2/3,-1/3),mag(-1/3,2/3); check('  proton over neutron from the wiring alone',P/N,-1.5,1e-12); print('  measured %.4f, %.1f %% off'%(mu_p/mu_n,100*(1.5*abs(mu_n)/mu_p-1)))
print('  the size of the magnet asks for quarks that act as if they weighed %.0f MeV; their own weights are 2.2 and 4.7'%(mp*P/mu_p))
for n,g,s,m in (('proton',2.739,hypot(.063,.018),mu_p),('neutron',-1.893,hypot(.039,.058),mu_n)): print('  %-7s from color\'s law on a grid %.3f +- %.3f (arXiv 2309.07491), measured %.3f: %.1f uncertainties'%(n,g,s,m,(g-m)/s))
print('3. THE STAR'); a_=1.; star=3*a_/sqrt(3); half=1.5*a_; check('  wire of a star over half the rim of the triangle, equal corners',star/half,2/sqrt(3),1e-12)
F=.9e9*e/1e-15; print('  the string: 0.9 GeV per fm = %.2e N, the weight of %.0f tonnes, however far apart the ends'%(F,F/9.80665/1e3))
print('  star fits the grid\'s three-quark energies within 1 % (arXiv hep-lat/0312031), with the same pull as between two')
print('  no neutral wire: the three phases always sum to nothing, so nothing of color shows outside. Cut one phase and a new pair closes the ends')
print('4. WHERE THE WEIGHT SITS'); sh=((9,2.2),(33,5.7),(37,6.4),(23,1.4)); print('  quarks\' own weights through the bias %d %%, their running %d %%, color\'s field %d %%, color\'s loss of scale %d %%: sum %d +- %.0f %% (arXiv 1808.08677)'%(*[x[0] for x in sh],sum(x[0] for x in sh),sqrt(sum(x[1]**2 for x in sh))))
for p in (300.,): m=3.4; print('  a quark running at %.0f MeV: power factor %.5f. Each part is nearly matched, but the three run round and add to nothing: from outside all of it is reactive'%(p,p/hypot(p,m)))
print('5. ONE SETTING, GROWN THROUGH A LOGARITHM')
print('  color\'s strength at the beat of a voxel of 1e-31 m is 1/43. One percent more strength there and the proton is a quarter smaller (color_strength.py; an earlier line here said 1/47 and 34 %, from memory)')
print('  so its weight is told by one number and doesn\'t save one: it trades the weight for the strength')
print('6. SIZE'); r=.84075; print('  %.5f(64) fm, %.3f turns of its line. Close to 4, known, no reason: not used'%(r,r/(hc/mp)))
print('7. CHARGE: proton and electron equal within 1e-21'); check('  two of 2/3 and one of -1/3',2*2/3-1/3,1,1e-15)
print('  WHY THIRDS. When the weak force\'s field twists, every left-hand line pumps out charge in proportion to its own. Charge is kept only if one family\'s pumped currents sum to nothing:')
print('  N (up + down) + (neutrino + electron) = 0, and up - down = one whole unit, the W\'s. Told: the neutrino has none, the electron -1, N phases (hep-ph/0105258 has the full proof, all four conditions)')
from fractions import Fraction as F_
def quarks(N,nu=F_(0)): s=-(nu+(nu-1))/N; return (s+1)/2,(s-1)/2      # up and down from the two rules
allone=True
for N in (1,3,5,7,9):
    u,d=quarks(N); p,n=(N+1)//2*u+(N-1)//2*d,(N-1)//2*u+(N+1)//2*d; allone&=(p==1 and n==0); print('   %d phases: up %s, down %s, the lightest star %s, its neutral twin %s'%(N,u,d,p,n))
check('  three phases give 2/3 and -1/3',float(quarks(3)[0]-F_(2,3)+quarks(3)[1]+F_(1,3)),0,1e-15); check('  a star of any odd number of phases carries exactly one whole charge',float(allone),1,0)
x=F_(1,10**6); u,d=quarks(3,x); P_,N_,E_=2*u+d,u+2*d,x-1; print('  loophole: give the neutrino a charge x and the electron has x - 1, the proton 1 - x, the neutron -x. Hydrogen stays neutral either way, so the neutron is the judge: (-0.2 +- 0.8) x 10^-21 (PDG 2026)')
check('   proton plus electron, whatever x is',float(P_+E_),0,0); check('   neutron over the neutrino\'s charge',float(N_/x),-1,1e-12)
print('7b. A PUSH: the same magnets hold protons and lead; their paces differ by the power triangle. Protons timed that way carry 3,990 +- 15 GeV at 4 TeV and 6,551 +- 45 GeV at 6.5 TeV; the magnets say 4,000 and 6,500 +- 0.1 %%: %.1f and %.1f uncertainties (Todesco and Wenninger 2017)'%((4000-3990)/hypot(15,4),(6551-6500)/hypot(45,6.5)))
print('8. TWO ALIKE AND LINKED'); print('  hydrogen gas: three of the nine-to-one kinds at room heat, ortho to para 3 to 1 (textbook) ; linked protons 2.83 +- 0.25 (Sakai 2006), %.1f uncertainties over 2'%(.83/hypot(.24,.07)))
yr=3.15576e7; print('9. LIFE over 2.4e34 years into positron and pion: Q above %.1e'%(2*pi*mp*1e6*e/h*2.4e34*yr))
g=4; M4=(1/ (2.4e34*yr) ) ; Mx=((1/25.)**2*(mp/1e3)**5/(hb/(1e9*e))*(2.4e34*yr))**.25; print('  a leak through one stiff stage would need its corner above some %.0e GeV (rough, strength 1/25), a voxel of 1e-31 m beats at %.2e GeV'%(Mx,hb*c/1e-31/(1e9*e)))
print('10. ENERGY: 1.50328e-10 J at rest = %.5e'%(mp*1e6*e))
print('\n%d of %d checks pass'%tuple(ok))
