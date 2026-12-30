"""Step 2, the muon: what goes in, what comes out, and the circuit that lets it go. 2026-12-30.
The drawing: an isolation transformer at the W's port. NEAR SIDE: the muon hands its charge to the core and leaves as its own neutrino.
FAR SIDE: nothing in, an electron and an electron-antineutrino out as a pair. Nothing joins the two sides but the core, and the core is the
high-pass filter with its corner at the W (80.4 GeV). Told: the muon's weight, the electron's weight, the bias (from the muon's own life, so
the life itself is NOT a test here), "left halves only" on both sides. Everything else below comes out of the drawing.
Energy at the end: in = 105.658 MeV = out, in every row."""
from math import *
import numpy as np
from scipy.integrate import quad, dblquad
rng=np.random.default_rng(20261230)
me,mm,MW=0.51099895069,105.6583755,80362.5            # MeV, PDG 2026
hbar=6.582119569e-22; al=1/137.035999177; GF=1.1663788e-11
ok=[]
def check(name,cond): ok.append(bool(cond)); print(('  ok    ' if cond else '  FAIL  ')+name)

# ---- A. three outputs, sampled in space: the electron's weight is kept, neutrinos weightless ------------------------------------------------
N=2_000_000
def boost(p,E,bx,by,bz):
    b2=bx*bx+by*by+bz*bz; g=1/np.sqrt(1-b2); bp=bx*p[0]+by*p[1]+bz*p[2]; f=(g-1)*bp/np.where(b2>0,b2,1)+g*E
    return np.array([p[0]+f*bx,p[1]+f*by,p[2]+f*bz]), g*(E+bp)
def iso(n): c=rng.uniform(-1,1,n); f=rng.uniform(0,2*pi,n); s=np.sqrt(1-c*c); return np.array([s*np.cos(f),s*np.sin(f),c])
def sample(M,m1,n):
    """M at rest -> 1 (weight m1) + (2,3), both weightless. Flat in space, weight returned with it (MeV^2 units)."""
    m23=np.sqrt(rng.uniform(0,(M-m1)**2,n)); p1=np.sqrt(np.maximum((M*M-(m1+m23)**2)*(M*M-(m1-m23)**2),0))/2/M
    u=iso(n); P1=u*p1; E1=np.sqrt(p1**2+m1**2); E23=M-E1; k=iso(n)*m23/2; b=-P1/E23
    P2,E2=boost(k,m23/2,*b); P3,E3=boost(-k,m23/2,*b)
    return P1,E1,P2,E2,P3,E3,p1,m23
P1,E1,P2,E2,P3,E3,p1,m23=sample(mm,me,N)
# three-body space = Int dm23^2/(2 pi) * |p1|/(4 pi M) * 1/(8 pi)
jac=(mm-me)**2/(2*pi)*p1/(4*pi*mm)/(8*pi)
dot=lambda Pa,Ea,Pb,Eb: Ea*Eb-(Pa*Pb).sum(0)
s=np.zeros((3,N)); s[2]=1.0                                        # the muon's half turn points up, z
# 1 = electron, 2 = muon-neutrino (near side), 3 = electron-antineutrino (far side)
def rate(kind,turn=0):
    """|current near side x current far side|^2, all at rest frame. 'LL' left on both sides. turn=1: muon fully turned up."""
    p=np.zeros((3,N)); Em=np.full(N,mm)
    # muon four-vector minus m*spin (left half): (p - m s)
    Pt=-mm*turn*s; Et=Em
    # 64, not 128: averaged over the muon's two ways to turn (my first run had 128 and gave the closed law times 2; put right before the run of 17:36Z that is kept)
    if kind=='LL': return 64*GF**2*dot(Pt,Et,P3,E3)*dot(P1,E1,P2,E2)     # left near, left far
    if kind=='LR': return 64*GF**2*dot(Pt,Et,P1,E1)*dot(P2,E2,P3,E3)     # left near, RIGHT far
    if kind=='flat': return np.ones(N)*mm**4*GF**2
def mean(x,w): return float((x*w).sum()/w.sum())
w=rate('LL')*jac
G=w.mean()/(2*mm)                                                  # MeV
F=lambda x:1-8*x+8*x**3-x**4-12*x*x*log(x)
G0=GF**2*mm**5/(192*pi**3)*F((me/mm)**2)
print('A. OUT OF THE DRAWING, sampled in space (%d shots)'%N)
print('   whole leak %.5e MeV against the closed law %.5e : ratio %.4f'%(G,G0,G/G0)); check('the drawing gives the closed fifth-power law',abs(G/G0-1)<4e-3)
Ee,Enm,Ene=mean(E1,w),mean(E2,w),mean(E3,w)
print('   energy out: electron %.2f, muon-neutrino %.2f, electron-antineutrino %.2f MeV, sum %.4f of %.4f in'%(Ee,Enm,Ene,Ee+Enm+Ene,mm))
check('energy out equals energy in',abs(Ee+Enm+Ene-mm)<1e-6); check('0.35, 0.35 and 0.30 of the weight',abs(Ee/mm-.35)<2e-3 and abs(Enm/mm-.35)<2e-3 and abs(Ene/mm-.30)<2e-3)
# the same without dice: Michel's spread with the electron's weight kept
def closed(E): p=sqrt(max(E*E-me*me,0)); return p*(3*E*(mm*mm+me*me)-4*mm*E*E-2*mm*me*me)
Eq=quad(lambda E:E*closed(E),me,(mm*mm+me*me)/2/mm)[0]/quad(closed,me,(mm*mm+me*me)/2/mm)[0]
print('   without dice: electron %.3f MeV, the two neutrinos together %.3f'%(Eq,mm-Eq)); check('dice and closed form agree on the electron\'s share',abs(Eq-Ee)<.02)
Etop=(mm*mm+me*me)/2/mm; print('   the electron can leave with %.3f MeV at most, and the two neutrinos carry %.1f %% of the energy on average'%(Etop,100*(Enm+Ene)/mm))
g=Ee/me; b=sqrt(1-1/g**2); print('   its average pace is %.6f of light; at the top %.7f'%(mean(p1/E1,w),sqrt(1-(me/Etop)**2)))

# ---- B. the shape of the electron's energies, and what other wirings of the same transformer would give ------------------------------------
print('B. THE SPREAD OF THE ELECTRON\'S ENERGIES: one number, rho')
x=E1/Etop
def rho_fit(w):
    # spectrum per phase space of the electron: x^2 [ 3(1-x) + 2 rho/3 (4x-3) ]  -> <x> pins rho: Int x^3[..]/Int x^2[..]
    # Int x^2[3(1-x)] = 3(1/3-1/4)=1/4 ; Int x^2 (4x-3) = 1-1 = 0 ; Int x^3 3(1-x)=3(1/4-1/5)=.15 ; Int x^3(4x-3)=4/5-3/4=.05
    m=mean(x,w); return (m*.25-.15)/(2/3*.05)
r={k:rho_fit(rate(k)*jac) for k in ('LL','LR')}
print('   left on both sides: rho = %.4f. Left near, right far: %.4f. Measured 0.74979 +- 0.00026'%(r['LL'],r['LR']))
check('left on both sides gives 3/4',abs(r['LL']-.75)<4e-3); check('a far side of the other hand gives 0',abs(r['LR'])<6e-3)
leak=(0.75-0.74979+1.64*0.00026)/0.75; print('   so a far side of the other hand can have at most %.2e of the leak (rho alone, 95 %%), an amplitude of %.1f %%'%(leak,100*sqrt(leak)))

# ---- C. which way it turns, and where it goes ------------------------------------------------------------------------------------------------
print('C. WHICH WAY IT GOES AND TURNS (the muon\'s own turn points up)')
wt=rate('LL',1)*jac; c1=P1[2]/p1
asym=lambda sel: 3*mean(c1[sel],wt[sel])
allx=np.ones(N,bool); top=x>.97; low=x<.4
print('   all electrons: 1 %+.4f cos. top 3 %% of the energy: 1 %+.3f cos. slowest (under 0.4): 1 %+.3f cos'%(asym(allx),asym(top),asym(low)))
check('over all energies the slope is -1/3',abs(asym(allx)+1/3)<4e-3); check('at the top it goes almost only downward',asym(top)<-.93); check('slow ones lean the other way',asym(low)>0)
# delta: slope(x) = xi [ (1-x) + 2 delta/3 (4x-3) ] / [3(1-x)+2rho/3(4x-3)]... first moments pin it
A=lambda sel: mean(c1[sel],wt[sel])*3
num=mean(x*c1,wt)*3; den=mean(c1,wt)*3                            # Int x^3[(1-x)+2d/3(4x-3)] / Int x^2[...] = (.05+2d/3*.05)/(1/12)
delta=((num/den)/12-.05)/(2/3*.05); print('   delta = %.4f (3/4 from the drawing). Measured 0.75047 +- 0.00034; xi 1.0009 +0.0016 -0.0007'%delta); check('delta is 3/4',abs(delta-.75)<8e-3)
print('   it turns left-handed round its way, as sharply as its pace: %.5f. Measured 1.00 +- 0.04'%mean(p1/E1,w))
# mechanism: at the top both neutrinos fly together the other way; one is left, one right, so their turns cancel and the electron has to carry the muon's whole half turn
cosn=(P2*P3).sum(0)/E2/E3; print('   at the top 3 %% the two neutrinos fly together: cosine between them %.3f; against the electron %.3f'%(mean(cosn[top],w[top]),mean(((P1*(P2+P3)).sum(0)/p1/np.sqrt(((P2+P3)**2).sum(0)))[top],w[top])))

# ---- D. the core: filter, damping, and how tight the two sides are ----------------------------------------------------------------------------
print('D. THE CORE')
bias=1/sqrt(2*sqrt(2)*GF);                                             # g = sqrt2 MW/bias
a=2*(MW/bias)**2/4/pi; Q1=384*pi/a**2*(MW/mm)**4/F((me/mm)**2)
rc=1+al/2/pi*(25/4-pi**2); tau=hbar/(G0*rc*(1+.6*(mm/MW)**2))
print('   filter at the muon\'s beat: (m/MW)^2 = %.3e, %.1f dB. strength of the port 1/%.2f'%((mm/MW)**2,40*log10(mm/MW),1/a))
print('   Q = 384 pi/a^2 (corner/beat)^4 = %.3e ; from the measured life %.3e'%(Q1,mm/hbar*2.1969811e-6)); check('Q from the drawing agrees to 1 %',abs(Q1/(mm/hbar*2.1969811e-6)-1)<.01)
print('   beat %.4e a second, so it beats %.2e times before it goes. Life %.4f us (told: it set the bias)'%(mm*1.602176634e-13/6.62607015e-34,mm*1.602176634e-13/6.62607015e-34*2.1969811e-6,tau*1e6))
for n,v in (('electron and one count of light',1.5e-13),('three electrons, no neutrinos',1.0e-12)): print('   straight through, near to far, as %s: under %.1e of the leaks, %.0f dB'%(n,v,10*log10(v)))
# ---- E. opposites -----------------------------------------------------------------------------------------------------------------------------
print('E. OPPOSITES TRIED')
print('   "One neutrino would do": then the electron would always leave with %.2f MeV, one sharp line. Seen: a spread from 0.5 to 52.8, so at least two others leave.'%Etop)
for mn in (0.1,1.,5.): print('   "A neutrino can be heavy": at %.1f MeV the muon would live longer by %.2e'%(mn,1/F((mn/mm)**2)-1))
print('   the two neutrinos\' weights (under 0.45 eV) lower the electron\'s top energy by at most %.1e MeV: this decay can\'t weigh them'%((2*.45e-6)**2/2/mm))
print('ENERGY: in %.4f MeV, stored nothing once it has gone, out %.2f + %.2f + %.2f. No gap, nobody pays: the muon\'s own weight does.'%(mm,Ee,Enm,Ene))
print('%d of %d checks hold'%(sum(ok),len(ok)))
