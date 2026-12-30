"""Step 1, the electron: two lossless halves tied all along by a constant reactance. What comes out, what is told, where it stops. 2026-12-30.
Model: distributed, lossless, small signal (one electron). Units: SI at the ends, beats and pushes in units of the rest beat inside.
Known physics in circuit words. Nothing fitted. EE sign of time (e^{+jwt}).
Energy: every steady state below has in = through + back (printed). At rest: in = the weight, out = nothing while it lasts."""
import numpy as np
from math import *
ok=[0,0]
def check(name,got,want,tol):
    good=abs(got-want)<=tol; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+name+': %.10g (wanted %.10g)'%(got,want)); return good
h,e,c=6.62607015e-34,1.602176634e-19,299792458.0; hb=h/2/pi; eps0=8.8541878188e-12; Z0=376.730313412; a=1/137.035999177
m=0.51099895069e6*e/c**2; f0=m*c*c/h; w0=2*pi*f0; lb=hb/m/c
print('1. ONE PROTOTYPE, SCALED BY THE BEAT'); print('  rest beat %.6e Hz, one turn of the tie %.3f fm, tie per meter %.4e'%(f0,lb*1e15,1/lb))
P={'neutrino, 0.05 eV':0.05e-6,'electron':0.51099895069,'muon':105.6583755,'tau':1776.93,'proton, from outside':938.27208943}
print('  %-22s %11s %12s %12s %12s %12s'%('','beat Hz','width m','pair step V','field V/m','magnet T'))
for n,M in P.items():
    mm=M*1e6*e/c**2; print('  %-22s %11.4e %12.4e %12.4e %12.4e %12.4e'%(n,mm*c*c/h,hb/mm/c,2*M*1e6,mm**2*c**3/e/hb,mm**2*c**2/e/hb))
print('2. SMITH CHART')
G=lambda E:(E-np.sqrt(E*E-1+0j)*(1 if E>0 else -1)) if abs(E)>=1 else E+1j*sqrt(1-E*E)      # reflected over forward half, wave running to the right
Z=lambda E:(1+G(E))/(1-G(E))
for E in (1.0001,1.1547,2.294,7.0888): b=sqrt(1-1/E**2); print('  beat %.4f, speed %.3f c: G = %.4f, Z/Z0 = %.4f'%(E,b,G(E).real,Z(E).real)); 
check('fast electron, G at 0.9 c = sqrt((1-b)/(1+b))',G(1/sqrt(1-.81)).real,sqrt(.1/1.9),1e-12)
check('Z/Z0 = sqrt((E+1)/(E-1)) at 1.25',Z(1.25).real,3,1e-12)
check('mid stop band: a pure reactance of +j Z0',Z(0.0).imag,1,1e-12); check('  and no resistance',Z(0.0).real,0,1e-12)
check('whole stop band sits on the rim: |G| at 0.3',abs(G(0.3)),1,1e-12)
check('positron at rest, G',G(-1.0000000001).real,-1,2e-5)
print('3. A LINE WITH A VOLTAGE ON IT: march V and I through any profile')
def march(E,U,x):
    """V' = -j(E-U+1) I, I' = -j(E-U-1) V (units of rest beat, Z0 = 1). Returns share passed and share back for a wave from the left."""
    def side(E):                                                  # wave leaving to the right: energy flow Re(V I*) > 0
        z=Z(E) if abs(E)>1 else None; return z
    zR=side(E-U[-1]); V,I=(zR,1+0j) if zR is not None else (1j*sqrt((1+E-U[-1])/(1-E+U[-1])),1+0j)
    out=(V*np.conj(I)).real; dx=x[1]-x[0]
    for u in U[::-1]:                                             # exact step for constant u, backwards
        A,B=E-u+1,E-u-1; k=np.sqrt(A*B+0j); s=np.sin(k*dx)/k if abs(k)>1e-14 else dx; co=np.cos(k*dx)
        V,I=V*co+1j*A*s*I, I*co+1j*B*s*V
    z=side(E-U[0]); f=(V+z*I)/2; b=(V-z*I)/2; Pin=abs(f)**2/z.real; return out/Pin, abs(b)**2/z.real/Pin
x=np.linspace(0,1,3)
for U,wT in ((.4167,.96),(1.0,0.),(2.0,0.),(2.5,.36),(3.0,4*5.74456/(6.74456)**2)):
    T,R=march(1.25,np.r_[0,U,U],x) if False else march(1.25,np.r_[np.zeros(1),np.full(2,U)],x); 
    if U==.4167: wT=4*3*2.0/(5.0)**2 if False else None
    z2=Z(1.25-U) if abs(1.25-U)>1 else None; w=0 if z2 is None else 4*3*z2.real/(3+z2.real)**2
    check('step of %.3f weights: passed'%U,T,w,1e-9); check('   books: passed + back',T+R,1,1e-9)
check('SPICE bench 3 at 2.5 weights',march(1.25,np.r_[0,2.5,2.5],x)[0],.36,1e-9); check('SPICE bench 3 at 3 weights',march(1.25,np.r_[0,3.,3.],x)[0],.50514,1e-5)
print('  blocked while the step lies between %.3f and %.3f MV for this electron: a window of 1.022 MV'%((1.25-1)*.511,(1.25+1)*.511))
print('4. BREAKDOWN IN A STEADY FIELD: a ramp of voltage, no law typed in')
for F in (1.0,0.7,0.5):                                           # field in units of the critical one
    top=8.; L=top/F; n=60000; xx=np.linspace(0,L,n); s=np.linspace(0,1,n)
    U=top*s; T,R=march(4.0,U,xx); print('  field %.1f: passed %.5f, Zener law exp(-pi/F) %.5f, books %.9f'%(F,T,exp(-pi/F),T+R)); check('   ratio at %.1f'%F,T/exp(-pi/F),1,.06)
Ec=m**2*c**3/e/hb; print('  critical field %.4e V/m'%Ec)
print('5. MAGNET: the tied halves in a magnetic field, levels by brute force')
def levels(B,N=60):
    A=np.diag(np.sqrt(np.arange(1,N)),1); S=sqrt(2*B)*np.block([[np.zeros((N,N)),A.T],[A,np.zeros((N,N))]])      # sigma.pi for motion across the field
    I=np.eye(2*N); H=np.block([[I,S],[S,-I]]); w=np.linalg.eigvalsh(H); return np.sort(w[w>0])
for B in (1e-3,.3):
    w=levels(B); check('field %.3g: lowest level stays at the rest beat'%B,w[0],1,1e-9); check('   next pair at sqrt(1+2B)',w[2],sqrt(1+2*B),1e-9)
    print('     levels',np.round(w[:6],6),': spin and orbit tones fall on each other, so the magnet is 1 (g = 2)')
ap=1/137.035999206/pi; acs=1/137.035999046/pi
ser=lambda x:.5*x-.328478965579*x**2+1.181241456587*x**3-1.912245764*x**4+5.873*x**5+2.7475719e-12+1.923e-12-.22e-12-.02e-12+.03053e-12   # QED, muon+tau loops, hadrons (lead, next, light by light), weak
print('  light\'s load, my sum: rubidium 1/137 -> %.14f ; cesium -> %.14f ; measured 0.00115965218059(13)'%(ser(ap),ser(acs)))
check('   rubidium sum against the published 0.00115965218023(9)',ser(ap)*1e12,1159652180.23,.6)
print('   first load alone alpha/2pi %.8f = %.2f %% of the whole'%(ap/2,100*ap/2/.00115965218059))
print('   in the trap: orbit tone 149 GHz at %.2f T, difference tone %.1f MHz'%(149e9*2*pi*m/e,149e3*.00115965218))
print('6. SLOW ELECTRON: Kelvin\'s cable with a j on its resistor')
XC=2*m/hb; print('  X\'C\' = 2m/hbar = %.4e s/m^2'%XC)
for v in (a,.01,.1): k=v/sqrt(1-v*v); full=sqrt(1+k*k)-1; print('  speed %.4f c: tone over the rest beat %.8e, cable gives %.8e, off by %.1e'%(v,full,k*k/2,k*k/2/full-1))
print('7. ITS FIELD, ITS LOAD, ITS SIZE')
frac=lambda r:e**2/(8*pi*eps0*r)/(m*c*c)
check('field energy beyond one width, share of the weight',frac(lb),a/2,1e-9)
r1=e**2/(8*pi*eps0*m*c*c); print('  all of the weight sits beyond %.4f fm; no size seen above 2.8e-19 m, where the field alone would weigh %.0f electrons'%(r1*1e15,frac(2.8e-19)))
for n,d in (('voxel 1e-31 m',1e-31),('voxel 3.5e-29 m',3.5e-29),('Planck',1.616255e-35)):
    Lam=hb*c/d; print('  light\'s load on the weight up to the rate of a %s: %.1f %%'%(n,100*3*a/4/pi*(2*log(Lam/(m*c*c))+.5)))
print('  contact forces: none up to 8.2 TeV, that is %.1e m'%(hb*c/(8.2e12*e)))
print('8. LIFE AND TIE'); yr=3.15576e7; print('  over 6.6e28 years: Q above %.1e'%(w0*6.6e28*yr))
y=.51099895069e-3/(246.21967/sqrt(2)); print('  tie to the bias %.4e = %.2f dB'%(y,20*log10(y)))
MH,GH=125.2,4.1e-3; Gee=1.1663788e-5*MH*(.51099895069e-3)**2/(4*pi*sqrt(2)); print('  Higgs into electron pairs expected %.2e, seen under 3.0e-4: the tie could be up to %.0f times what the weight says'%(Gee/GH,sqrt(3.0e-4/(Gee/GH))))
print('9. LINKED PAIRS: electron spins 2.42 +- 0.20, %.1f uncertainties over 2; superconducting circuits 2.0747 +- 0.0033, %.0f'%(.42/.2,.0747/.0033))
print('\n%d of %d checks pass'%tuple(ok))
