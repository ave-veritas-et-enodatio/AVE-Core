# The simple numbers of the metamaterials check (12:01 Pacific, 2026-12-29), worked again by hand formulas.
# Own script, nothing taken from the check's programs. Parts s = 1e-31 m unless said.
import math, sys
sys.dont_write_bytecode=True
import numpy as np
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; G=6.6743e-11; yr=3.15576e7
s=1e-31; E1=hbar*c/s; EeV=E1/e; lP=math.sqrt(hbar*G/c**3)
print('one part: %.3e J = %.3e eV; Planck length %.3e m'%(E1,EeV,lP))
w4=lambda dB:10**(-dB/20)
m=lambda N,w:EeV*(1-w*w)*w**N
stages=lambda M,w:math.log(EeV*(1-w*w)/M)/-math.log(w)
print('\n1 STAGES')
for dB in (20*math.log10(2),5,4):
    w=w4(dB); print('  %.2f dB, share %.4f: electron %.1f stages'%(dB,w,stages(510998.95,w)))
print('  light shifts the share to 0.54: %.1f stages; to 0.47 (no tie of its own): %.1f'%(stages(510998.95,.54),stages(510998.95,.47)))
print('  left neutrino with its own partner: 70 stages at 6 dB %.0f eV; 81: %.2f, 82: %.2f eV; share 0.54: 91: %.2f, 92: %.2f eV (limit 0.45)'%(m(70,.5),m(81,.5),m(82,.5),m(91,.54),m(92,.54)))
for dB in (20*math.log10(2),5,4):
    w=w4(dB);N=stages(510998.95,w); L=-math.log(w)
    print('  %.2f dB: d ln m / d ln loss = %.1f; loss off 3/1000: %.1f %%; share off 3/1000: +%.0f / -%.0f %%'%(dB,-N*L,100*(math.exp(N*L*.003)-1),100*((1.003)**N-1),100*(1-(.997)**N)))
print('  proton, d ln m / d ln strength = ln(E/m) = %.1f (with 0.938 GeV), %.1f (with 0.3 GeV)'%(math.log(EeV/.938e9),math.log(EeV/.3e9)))
print("  174 GeV in its square: %.1e"%((174e9/EeV)**2))
print('  a tie from end to end that weighs as much as an electron: %.1e of a part'%(510998.95/EeV))
print('\n2 EMPTY LEVEL of one electron kind, in hbar c/s per place, minus the sum of the levels under zero (two spins)')
rng=np.random.default_rng(1)
k=rng.uniform(-math.pi,math.pi,(400000,4))
def level(N_large=True,w=.5):
    S=(np.sin(k[:,:3])**2).sum(1); M=w+(1-np.cos(k[:,:3])).sum(1)
    E=np.sqrt(S+M*M+1-2*M*np.cos(k[:,3]))
    return 2*E.mean()
one=level()
Mp=510998.95/EeV+(1-np.cos(k[:,:3])).sum(1); plain=2*np.sqrt((np.sin(k[:,:3])**2).sum(1)+Mp**2).mean()
print('  per stage %.2f, 61 stages %.0f = %.2e J a cube; plain rows (Wilson) %.2f = %.2e J; ratio %.0f'%(one,61*one,-61*one*E1,plain,-plain*E1,61*one/plain))
print('\n3 THREE FAMILIES: skew against the electron\'s even pace')
for name,sk in (('light even, tau',5.2e-16),('light skewed along, electron',3.0e-19)):
    for lim in (1e-21,1e-20): print('  %-29s %.1e against %.0e: %.0f times over, parts finer than %.1e m'%(name,sk,lim,sk/lim,s*lim/sk))
print('\n4 A SHARED HAND')
full=1e9/EeV; print('  a full hand shifts each hand\'s pace by k s = %.2e at 1 GeV'%full)
b=[8e-34,2e-34,9e-34,4e-34]
for x in b: print('  burst %.0e per GeV -> pace %.1e at 1 GeV -> share of a full hand %.1e'%(x,x/math.sqrt(4*math.pi),x/math.sqrt(4*math.pi)/full))
print('  width of a full hand that would just pass: %.1e to %.1e m'%tuple(s*x/math.sqrt(4*math.pi)/full for x in (min(b),max(b))))
def turn(nu,z): # radians a full hand turns light over the oldest light's way: integral k^2 s dl (each hand +- k s /1 ...)
    Om=.315;H0=67.4e3/3.0857e22
    zz=np.linspace(0,z,200001); f=(1+zz)**2/((1+zz)*np.sqrt(Om*(1+zz)**3+1-Om+9.2e-5*(1+zz)**4))
    k0=2*math.pi*nu/c; I=((f[1:]+f[:-1])/2*np.diff(zz)).sum()*c/H0
    return k0*k0*s*I
t=turn(150e9,1090); print('  oldest light at 150 GHz: %.0f rad for a full hand; 0.34 degrees leave %.1e of it'%(t,math.radians(.34)/t))
print('\n5 A FIXED NUMBER OF PARTS THAT STRETCH')
for n,z in (('oldest light',1090),('first minutes',3e8),('first minutes',4e8)): print('  %-14s part %.1e m = %.1e Planck lengths (1 over %.0f)'%(n,s/z,s/z/lP,lP*z/s))
H0=67.4e3/3.0857e22
print('  settings that stay put: atoms stretch along, no redshift; gravity (size squared) by %.1e since the oldest light, 4 since half size'%(1090**2))
print('  matter gains %.1e J a kilogram a year on the rows'%(c*c*H0*yr))
print('  1/137 with the parts\' own setting put: 0.58 per e-fold of 137.036 -> %.2f %% since half size, against 1e-8 to 1e-6 measured'%(100*.58*math.log(2)/137.036))
print('  light noise per volume, our units: one part 1/a, number 1/a^3 -> 1/a^4')
print('\n6 SLOW PATTERN NEAR THE EARTH: lean %.2e (both ways), a quarter %.1e, against 2e-18: %.0f times'%(2*7.2e-16,2*7.2e-16/4,2*7.2e-16/4/2e-18))
print('\n7 OLDEST SKY SWING: 1/sqrt(4e3)=%.3f, sqrt(4e3..2e5) = %.0f to %.0f'%(1/math.sqrt(4e3),math.sqrt(4e3),math.sqrt(2e5)))
