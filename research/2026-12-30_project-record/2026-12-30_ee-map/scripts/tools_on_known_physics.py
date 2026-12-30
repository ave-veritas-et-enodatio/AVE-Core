"""Grant's circuit tools, each put on known physics and checked with a number. Constants: CODATA 2022 / PDG.
Energy: every line that moves energy prints it in and out."""
import numpy as np, math
from math import pi,sqrt,log,exp
from scipy.integrate import quad,dblquad
al=1/137.035999177; hbar=6.582119569e-22; hc=197.3269804; h=6.62607015e-34;e=1.602176634e-19
me,mm,mt=0.51099895069,105.6583755,1776.93
print('--- A. star and delta inside the electron magnet (one loop)')
# delta of three resistors x,y (electron lines) and z (light line); its star equivalent; external "currents" are the momenta
def star(x,y,z):
    s=x+y+z; return x*z/s,y*z/s,x*y/s
def kirchhoff_power(x,y,z,p1,p2):
    # corners 1,2 (electron in, out) 3 (magnet field): delta resistors: x between 1 and 3, y between 2 and 3, z between 1 and 2
    G=np.array([[1/x+1/z,-1/z],[-1/z,1/y+1/z]]); I=np.array([p1,p2]); V=np.linalg.solve(G,I)  # corner 3 grounded
    return V@I
rng=np.random.default_rng(1)
for _ in range(3):
    x,y,z=rng.dirichlet([1,1,1]); p1,p2=rng.normal(size=2); a,b,c=star(x,y,z)
    print('  delta power %.12f  star power %.12f'%(kirchhoff_power(x,y,z,p1,p2),a*p1**2+b*p2**2+c*(p1+p2)**2))
# each electron leg carries momentum with square m^2, the field leg nothing: star power = (xz+yz) m^2 ; leftover = (1-z)^2 m^2
f=lambda y,z: 2*z*(1-z)/((1-z)-z*(1-z))      # numerator from the spin algebra, denominator from the star
val=dblquad(lambda y,z: z*(1-z)/(((1-z))-(z*(1-z))),0,1,lambda z:0,lambda z:1-z)[0]
print('  magnet excess from the network integral: alpha/pi * %.6f = %.10f ; alpha/2pi = %.10f ; measured 0.00115965218059'%(val,al/pi*val,al/2/pi))
print('--- B. Kramers-Kronig: loss steps of the three charged leptons give the drift of light line ohms')
MZ=91187.9
def step(s,m): 
    r=4*m*m/s; return 0 if r>=1 else al/3*(1+r/2)*sqrt(1-r)
tot=0
for n,m in(('e',me),('mu',mm),('tau',mt)):
    # Delta alpha = (M^2/pi) P int ds Im/(s(M^2-s)) with Im = step
    g=lambda t,m=m: step(exp(t),m)
    F=lambda t,m=m: MZ**2/(MZ**2-exp(t))*g(t,m)
    L=log(MZ**2); eps=1e-4
    a=quad(F,log(4*m*m),L-1,limit=400)[0]; 
    b=quad(lambda u: F(L-u)+F(L+u),1e-9,1,limit=400)[0]; c=quad(F,L+1,L+60,limit=400)[0]
    kk=(a+b+c)/pi; exact=al/3/pi*(log(MZ**2/m**2)-5/3)
    print('  %-4s loss step %.5f (alpha/3), from Kramers-Kronig %.6f, textbook %.6f'%(n,al/3,-kk if kk<0 else kk,exact)); tot+=exact
print('  sum of leptons %.5f; all measured 1-137.036^-1.../(1/127.95) total %.5f'%(tot,1-127.95/137.036))
print('  light line: 377 ohm at rest -> %.1f ohm at 91 GeV'%(376.730*137.036/127.95))
print('--- C. leak: one filter')
MW=80369.;GF=1.1663788e-11; g2=8*MW**2*GF/sqrt(2)
print('  g^2/4pi = 1/%.1f against light 1/%.1f ; ratio %.3f'%(4*pi/g2,127.95,(4*pi/g2)/127.95))
print('  amplitude let through at the muon weight (m/MW)^2 = %.3e = %.1f dB ; corner %.4e Hz'%((mm/MW)**2,20*math.log10((mm/MW)**2),MW*1e6*e/h))
print('  1/Q muon = aw^2/(384 pi) (m/MW)^4 = %.4e -> Q %.4e'%((g2/4/pi)**2/384/pi*(mm/MW)**4,1/((g2/4/pi)**2/384/pi*(mm/MW)**4)))
print('--- D. muon decay ledger (Michel spectrum, electron weight left out)')
x=lambda p: quad(p,0,1)[0]
fe=lambda t:2*t*t*(3-2*t); fn=lambda t:12*t*t*(1-t)
Ee=x(lambda t:t*fe(t))/x(fe)*mm/2; En=x(lambda t:t*fn(t))/x(fn)*mm/2
print('  in %.3f MeV ; out: electron %.2f, muon neutrino %.2f, electron antineutrino %.2f, sum %.2f ; neutrinos carry %.0f %%'%(mm,Ee,Ee,En,2*Ee+En,100*(Ee+En)/mm))
print('  most the electron can carry %.3f MeV'%((mm**2+me**2)/2/mm))
print('--- E. loads in parallel')
GW=GF*MW**3/(6*sqrt(2)*pi); as_=0.1202
print('  one W load %.1f MeV; nine loads with color correction %.0f MeV ; Q %.1f ; one share %.2f %%'%(GW,GW*(3+6*(1+as_/pi)),MW/(GW*(3+6*(1+as_/pi))),100/(3+6*(1+as_/pi))))
s2=0.23122; GZ=GF*91187.6**3/(6*sqrt(2)*pi)*1.0
def z(T,q,N,k=1): gv=T-2*q*s2; ga=T; return N*k*GZ*(gv**2+ga**2)
nu=z(.5,0,1); l=z(-.5,-1,1); up=z(.5,2/3,3,1+0.118/pi); dn=z(-.5,-1/3,3,1+0.118/pi)
print('  Z: neutrino %.1f, charged lepton %.1f, up %.1f, down %.1f, total %.0f MeV with three neutrinos, Q %.1f'%(nu,l,up,dn,3*nu+3*l+2*up+3*dn,91187.6/(3*nu+3*l+2*up+3*dn)))
print('--- F. balanced modes: neutral kaons')
tS,tL=0.8954e-10,5.116e-8
print('  life ratio %.0f = %.1f dB ; leak of the balanced mode into the common-mode load, amplitude 2.228e-3 = %.1f dB'%(tL/tS,10*math.log10(tL/tS),20*math.log10(2.228e-3)))
print('--- G. damping of four pairs of coupled resonators: beat angle per lifetime x = dm/Gamma')
Gk=(hbar/tS+hbar/tL)/2
print('  K0 %.3f ; B0 %.3f ; Bs %.1f ; D0 0.004'%(3.484e-12/Gk,0.5069*1.517,17.765*1.520))
print('--- H. withstand: field that makes pairs')
Ec=(me*1e6)**2*e**2/(e*(h/2/pi)*299792458)/1
Ec=(9.1093837139e-31)**2*299792458**3/(e*h/2/pi)
print('  electron pairs %.4e V/m ; muon pairs %.3e ; leak exponent pi*Ec/E'%(Ec,Ec*(mm/me)**2))
sig=0.18 # GeV^2
print('  color string pull %.2f GeV/fm = %.2e N'%(sig/0.1973269804,sig/0.1973269804*1.602176634e-10/1e-15))
print('--- I. same ohms, other rate: hydrogen and muonium')
mp=938.27208943
r=(1+me/mp)/(1+me/mm); print('  ratio of the 1S-2S beats predicted by weight alone %.8f ; measured %.8f'%(r,2455528941.0/2466061413.187))
print('  magnet ratio electron/muon: weights %.6f, measured 206.7669881, gap %.2f ppm; known loads %.2f ppm'%(mm/me,(mm/me/206.7669881-1)*1e6,((1+0.00116592071)/(1+0.00115965218)-1)*1e6))
print('--- J. heavy partners share of light line bend: (me/mmu)^4 = %.2e'%((me/mm)**4))
