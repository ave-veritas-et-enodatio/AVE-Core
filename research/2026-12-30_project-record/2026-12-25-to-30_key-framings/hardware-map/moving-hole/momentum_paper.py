# Quoted numbers of leaning-rows/momentum/result.md, again by hand formulas. Usage: python3 -I momentum_paper.py
import math
hbar=1.054571817e-34; h=2*math.pi*hbar; c=299792458.; G=6.67430e-11; mp=1.67262192e-27; e=1.602176634e-19; Msun=1.98847e30
s=1e-31; lp=math.sqrt(hbar*G/c**3)
print('whole turn h/s = %.4f kg m/s'%(h/s))
Eb=hbar*c/s; print('hbar c/s = %.0f J; proton turn per part %.2e; cosmic ray 51 J %.2e'%(Eb,mp*c*c/Eb,51/Eb))
q=hbar/(c*s); print('hbar/(c s) = %.3e kg; x0.72, x0.99 = %.2e, %.2e kg = %.2e, %.2e protons'%(q,.72*q,.99*q,.72*q/mp,.99*q/mp))
M=68*Msun; print('hole 68 suns off by 1%% after %.1e kg of protons'%(0.01*M/(0.85*q)*mp))
E37=3.7e15*e; smax=2*hbar*c/E37; print('widest rows that carry 3.7 PeV light (beats up to 2c/s): %.2e m'%smax)
for w,n in((s,'1e-31'),(lp,'Planck'),(smax,'widest')):
    trim=(0.85*hbar/(c*w)/mp)/0.01
    stiff=0.71*hbar*c/w**4/22e9
    print('  %-7s trim of a moving hole %.1f digits | noise stiffness over 22 GPa %.1f digits'%(n,math.log10(trim),math.log10(stiff)))
v=3.7e5; print('proton lost, 370 km/s: %.2e J; wrong inertia %.3f to %.3f J'%(.5*mp*v*v,-.5*.72*q*v*v,-.5*.99*q*v*v))
n=math.log(M/mp); print('e-folds from a proton to the whole hole %.0f: %.0f to %.0f ms'%(n,n*.1,n*.7)); 
n=math.log(hbar/(mp*c)/s); print('e-folds from a proton\'s length to a part %.0f: %.0f to %.0f ms'%(n,n*.1,n*.7))
eta=2e8; print('gravity waves fade: 16 pi G eta/c^2 = %.2e 1/s, time %.1e years'%(16*math.pi*G*eta/c**2,c**2/(16*math.pi*G*eta)/3.156e7))
print('stiffness of light\'s noise x light time across a part: %.1e Pa s'%(0.71*hbar*c/s**4*s/c))
# sine momentum: two waves k1,k2 -> k3,k4 with sum modulo a whole turn; how much sin misses at small turns: k^3/6 terms
for k in(.05,.2,.6): print('turn %.2f: sin(k)/k - 1 = %.1e'%(k,math.sin(k)/k-1))
