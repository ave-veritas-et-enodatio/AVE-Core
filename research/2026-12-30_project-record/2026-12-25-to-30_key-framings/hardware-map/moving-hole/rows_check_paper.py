# The check's new simple numbers on neat rows (CHECK.md of 2026-12-29 18:54Z), again by hand formulas. Usage: python3 -I rows_check_paper.py
import math
hbar=1.054571817e-34; c=299792458.; G=6.67430e-11; mp=1.67262192e-27; me=9.1093837e-31; e=1.602176634e-19; Msun=1.98847e30; al=1/137.036
yr=3.156e7; s=1e-31
Eb=hbar*c/s
print('one short wave on the spot, hbar c/s = %.2e J'%Eb)
M=68*Msun; Mc2=M*c*c; n=Mc2/Eb
print('68 suns = %.2e kg, that many short waves %.1e, as protons %.1e kg'%(M,n,n*mp))
R=2*G*M/c**2; W=R/s
print('hole R = %.3e m, W = %.2e, W^2 = %.1e; count of the runaway: one e-fold in %.2e years'%(R,W,W*W,1/(2.16*c/R/W**(2/3))/yr))
t=1/(2.16*c/R/W**(2/3))/yr
print('  scatter 0.18 to 1.4 of the count: %.1e to %.1e years'%(t/1.4,t/.18))
# splitting: 4 v cos(a/4)cos(b/4)cos((a+b)/4)=1  <=> w(a+b)=w(a)+w(b), w(k)=2 sin(k/2)-v sin k
import random
random.seed(5); worst=0
for _ in range(1000):
    a=random.uniform(.05,3); b=random.uniform(.05,3)
    d=4*math.cos(a/4)*math.cos(b/4)*math.cos((a+b)/4)
    if d<=0: continue
    v=1/d; w=lambda k:2*math.sin(k/2)-v*math.sin(k)
    worst=max(worst,abs(w(a+b)-w(a)-w(b)))
print('splitting rule holds to %.1e; it opens at a lean of 1/4 for long waves'%worst)
# electrons against light
d=al/(6*math.pi); print('electron faster than light by 1/137/(6 pi) = %.2e; it sheds light from %.1f million eV on'%(d,me*c*c/e/math.sqrt(2*d)/1e6))
# digits of the noise's stiffness: 0.71 hbar c/s^4 against 22 GPa
lp=math.sqrt(hbar*G/c**3)
def digits(w): return math.log10(0.71*hbar*c/w**4/22e9)
for nm,w in (('1e-31 m',s),('Planck length',lp)): print('digits at %s: %.1f'%(nm,digits(w)))
for D in (71,73): print('%d digits stand for parts of %.1e m'%(D,s*10**((digits(s)-D)/4)))
# arrival times: neighbors-only rows carry a pulse at c cos(k s/2): lag (k s)^2/8. Limit in print as v=c(1-1.5 (E/E2)^2)
for E2 in (6e20,7.3e20): print('limit on the pace of hard light, E2 = %.1e eV: parts under %.1e m, %.1f digits'%(E2,math.sqrt(12)*hbar*c/(E2*e),digits(math.sqrt(12)*hbar*c/(E2*e))))
print('one level of the leftover noise: hbar x top beat, 1.9 to 2.6 c/s: %.1e to %.1e J a part'%(1.9*Eb,2.6*Eb))
print('stretch: 0.71/2 = %.3f h^2 hbar c/s a part'%(0.71/2))
q=hbar/(c*s); v=3.7e5
for x in (-.99,-.70,.07,.29,2.1): print('  %+.2f hbar/(c s): %+.2e protons, push to 370 km/s %+.3f J'%(x,x*q/mp,.5*x*q*v*v))
