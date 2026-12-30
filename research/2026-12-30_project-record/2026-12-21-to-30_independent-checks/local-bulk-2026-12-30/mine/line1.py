# how much of light is lost over 13.8e9 years, two sorts of loss, parts s=1e-31 m
import math
c=299792458.; s=1e-31; yr=3.15576e7; T=13.8e9*yr; L=c*T
lam=500e-9; w=2*math.pi*c/lam; k=w/c
print('length %.2e m, parts on the way %.2e, wave length in parts %.1e'%(L,L/s,lam/s))
# (a) drain to ground in each part: share lost per part a -> total a*L/s <= ln2
a=math.log(2)*s/L; print('drain: share lost per part at most %.1e; per beat of light %.1e; Q of a part (w RC) at least %.1e'%(a,a*lam/s,2*math.pi/(a*lam/s)))
# relaxation rate gamma of energy: gamma*T<ln2
print('rate of energy loss at most %.1e per s, against the parts own rate c/s %.1e: ratio %.1e'%(math.log(2)/T,c/s,math.log(2)/T/(c/s)))
# (b) friction between neighbors (viscous, series resistance across the coil's rate): energy rate = nu k^2, nu = b*s*c
b=math.log(2)/T/(k*k*s*c); print('friction on differences: energy rate = b c s k^2; b at most %.2e'%b)
for E in (6.6e-10*0+1.0e15,3.7e15):   # eV, hardest light 3.7 PeV
    kk=E*1.602e-19/(1.0546e-34*c); d=1e4*3.0857e16*1.0   # within the galaxy, some 1e4 pc
    print('light of %.1e eV over 1e4 pc: b at most %.2e, k s=%.1e'%(E,math.log(2)/(d/c)/(kk*kk*s*c),kk*s))
