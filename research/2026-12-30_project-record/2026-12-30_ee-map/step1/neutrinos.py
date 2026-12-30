"""Step 1, neutrinos: three lines with nearly the same small step-up and no port on light's line. One phase or two? 2026-12-30.
Distributed, lossless, small signal, bulk (4e25 voxels of 1e-31 m a width). Known physics in circuit words, nothing fitted.
Settings: JUNO 2026 (arXiv 2609.37895) for the first pair, others as in scripts/three_coupled_lines.py.
Energy: the swap moves the wave between lines and keeps its energy (rows and columns sum to 1, printed)."""
import numpy as np, io, contextlib, sys
from math import *
sys.path.insert(0,'/mnt/project-files/ee-map/scripts')
with contextlib.redirect_stdout(io.StringIO()): import three_coupled_lines as T
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.8g (wanted %.8g)'%(g,w))
def inside(n,g,m,s): good=abs(g-m)<=3*s; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+'%s: circuit %.3f, measured %.3f +- %.3f, %.1f uncertainties'%(n,g,m,s,(g-m)/s))
h,e,c=6.62607015e-34,1.602176634e-19,299792458.; hb=h/2/pi
print('1. THE BEATS'); m3=sqrt(T.d31); m2=sqrt(T.d21)
for n,m in (('second, at least',m2),('third, at least',m3),('any, at most (KATRIN 2024)',.45)): print('  %-28s %.4f eV: %.3g THz, one turn of the tie %.3g micrometers'%(n,m,m*e/h/1e12,hb*c/(m*e)*1e6))
print('  the three together: at least %.4f eV'%(m2+m3))
print('2. THE SWAP: rate offset weight^2/(2 energy). Beat lengths at 1 GeV: %.0f and %.0f km'%(4*pi*1e9/T.d31*hb*c/e/1e3,4*pi*1e9/T.d21*hb*c/e/1e3))
check('  energy kept, all exits',sum(T.P(1,b,.6,295,2.6) for b in range(3)),1,1e-12)
for (n,Em,r),(m,s) in zip((('sun, pp',0.27,68),('sun, 7Be',0.862,87),('sun, pep',1.44,80),('sun, 8B, SNO',10.,93)),((.57,.09),(.53,.05),(.43,.11),(.317,.018))): inside(n,T.sun(Em,r),m,s)
print('  without the sun\'s load on the electron\'s line all four would read %.3f'%sum(abs(T.u[0,i])**4 for i in range(3)))
print('3. ONE PHASE OR TWO. The real form of the line in three directions: four real amounts a phase')
s0=np.eye(2); X=np.array([[0,1.],[1,0]]); Z=np.diag([1.,-1]); Y=np.array([[0,1.],[-1,0]])
al=[np.kron(X,s0),np.kron(Z,X),np.kron(Z,Z)]; M=np.kron(Z,Y)                    # d psi/dt = -al.d psi - M psi, all real: one phase is enough to run and to have a weight
beta=1j*M; assert abs(beta@beta-np.eye(4)).max()<1e-12 and all(abs(a@beta+beta@a).max()<1e-12 for a in al)
Sig=[-1j*(al[1]@al[2]),-1j*(al[2]@al[0]),-1j*(al[0]@al[1])]                      # the turn's three parts
volt=-1j*np.eye(4); mag=[-1j*beta@s for s in Sig]                              # what a voltage adds to d psi/dt ; what a magnet in a field adds (Pauli's part)
el=[-1j*(1j*beta@a) for a in al]                                                  # and an electric dipole, beta gamma5 Sigma is the same set
print('  a voltage would add a part that is all imaginary: real part %.1e. A magnet of its own the same: real part %.1e'%(abs(volt.real).max(),max(abs(x.real).max() for x in mag)))
check('  so in one phase there is no place for charge',abs(volt.real).max(),0,1e-12); check('  nor for a magnet of its own',max(abs(x.real).max() for x in mag),0,1e-12)
print('  the j is the second phase. In one phase neither can grip: no whole charge, no magnet, and forward and backward turning are one and the same')
print('  measured: charge of the electron\'s kind between -1.3 and +6.4e-13 e (arXiv 2208.06415), magnet under 6.4e-12 of the electron\'s (XENONnT). Two phases would give %.1e of it at 0.05 eV, far below'%(3.2e-19*.05))
print('4. THE TEST THAT TELLS: two electrons out, no neutrinos. Only a one-phase line lets one nucleus\' neutrino be swallowed as its opposite')
def mee(m1,order):
    if order=='normal': a,b,c_=m1,sqrt(m1**2+T.d21),sqrt(m1**2+T.d31)
    else: c_=m1; a=sqrt(m1**2+2.482e-3); b=sqrt(a*a+T.d21)
    s12,s13=T.s12,T.s13; x=[(1-s12)*(1-s13)*a,s12*(1-s13)*b,s13*c_]; x.sort(); return max(0,x[2]-x[1]-x[0])*1e3,sum(x)*1e3
for o in ('normal','inverted'): print('  %-8s order, lightest at nought: %.1f to %.1f meV'%(o,*mee(0,o)))
print('  KamLAND-Zen: over 3.8e26 years, under 28 to 122 meV (arXiv 2406.11438). The inverted order is being cut into, the normal one lies some ten times lower, so a hundred times longer')
A=136e-3; print('  that is under one such leak a year in %.0f kg of xenon-136'%(3.8e26/log(2)*A/6.022e23))
print('5. HOW SMALL A TIE'); bias=174.1036e9
print('  as a plain step-up on the bias: %.2e = %.1f dB ; through two links of the bias and one stiff stage: stage at %.1e GeV'%(m3/bias,20*log10(m3/bias),bias**2/m3/1e9))
print('6. COUNT OF SETTINGS: three beats + three angles + one twist = 7 with two phases ; with one phase two more twists = 9')
print('7. PACE'); print('  a 10 MeV wave of 0.45 eV lags light by %.0e ; measured within 2e-9 (supernova 1987A)'%(.5*(.45/1e7)**2))
print('8. KINDS: the Z\'s door counts 2.9963 +- 0.0074 of them (arXiv 1912.02067)')
print('9. ENERGY at rest %.1e J for 0.05 eV. Beta decay\'s missing energy, 1930, is how it was found'%(.05*e))
print('\n%d of %d checks pass'%tuple(ok))
