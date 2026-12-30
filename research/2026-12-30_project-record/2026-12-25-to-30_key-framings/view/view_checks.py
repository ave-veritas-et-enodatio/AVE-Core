# Quick numbers for the table of open contentions, read in the motor and transformer view.
import numpy as np
c=2.99792458e8; h=6.62607015e-34; hb=h/2/np.pi; e=1.602176634e-19; me=9.1093837e-31; m=me*c*c/e
dB=lambda r:20*np.log10(r)
# 1. ratio front to back = e^rapidity (field), 0.6 c -> 2
f=lambda v:np.sqrt((1+v)/(1-v)); print('0.6c',dB(f(.6)),' 2.3 PeV',dB(2*2.3e15/m),' 3.7 PeV on the same scale',dB(2*3.7e15/m))
# 2. falling: the slope of the shared beat turns the ratio, d(rapidity)/dt = g/c
g=9.81; print('fall: dB a second',dB(np.exp(g/c)),' a year',dB(np.exp(g/c*3.15576e7)))
# check by integrating an electron's two halves in a beat that changes with height: E(z)=m(1+g z/c^2); front F=E+pc, back B=E-pc
z=0.;p=0.;dt=1e-3
for i in range(1000): p+=-me*g*dt; z+=p/me*dt
E=np.hypot(me*c*c,p*c); print('   by steps after 1 s: dB',dB(np.sqrt((E-p*c)/(E+p*c)))) 
# product F*B far away: m^2 (1-u)^2; ground of Earth u=GM/rc^2
print('ground: beat slower by',6.96e-10,' product front x back lower by',2*6.96e-10)
# 3. match of the two top speeds that 2.3 PeV electrons ask for
gam=2.3e15/m; print('1/(2 gamma^2)',1/(2*gam*gam),' in dB',10*np.log10(2*gam*gam))
# 4. swing that a wrong share of 1e-3 allows (share=0.029 s^2) and ceiling law
for w in (1e-3,7e-4,2e-2): print('wrong share',w,'dB',10*np.log10((1-w)/w),' swing',np.sqrt(w/0.029))
# 5. rails with the weak label: W weight = g/2 * rms level (v/sqrt2 = 174 GeV -> 80.4)
for d in (3.5e-29,1e-31): 
    beat=hb*c/d/e/1e9; print('spacing',d,'beat GeV',beat,' W at a swing of one beat',80.4*beat/174.1,'GeV, times',beat/174.1,' swing allowed',174.1/beat,'beats')
# 6. level at which a state of rest shows, eight equal ties: speed miss kap (E d/hbar c)^2 = 1/2 (m/E)^2, kap~1/8..1/24
for d in (3.5e-29,1e-31,1.616e-35):
    Ed=hb*c/d/e; print('spacing',d,[round(dB(2*np.sqrt(m*Ed)/(2*k)**.25/m),1) for k in (1/8,1/24,.5)])
# 7. noise seen by a moving detector: only w^3 looks alike at every speed (1-D check of the angle average)
def seen(n,v,w=1.):
    mu=np.linspace(-1,1,200001); ga=1/np.sqrt(1-v*v); D=1/(ga*(1-v*mu))   # w'=w seen; source frequency w/D ; rho'(w)=<rho(w/D) D^3>... intensity I/w^3 invariant
    return np.trapezoid((w/D)**n*D**3,mu)/2
print('noise rising as f^n seen at 0.6c, against at rest:',{n:round(seen(n,.6),4) for n in (2,3,4)})
