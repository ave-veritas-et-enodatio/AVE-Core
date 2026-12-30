import numpy as np
from scipy.integrate import solve_ivp
# salient tank with rotor turning; own form in space vectors, lossless and lossy
def tank(LD,R=0.,r=0.,cyc=None):
    LS=1.;wd,wq=1/np.sqrt(LS+LD),1/np.sqrt(LS-LD);h=(wq-wd)/2;wm=(wd+wq)/2;Om=r*h
    T=(np.pi/(2*h)) if cyc is None else cyc*2*np.pi/wm
    D=LS**2-LD**2
    def rhs(t,y):
        lam,v=y; i=(LS*lam-LD*np.exp(2j*Om*t)*np.conj(lam))/D
        return [v-R*i,-i]
    lam0=-1j/wm;v0=1+0j
    n=int(round(T/(2*np.pi/wm)*64)); t=np.arange(n+1)*2*np.pi/wm/64
    s=solve_ivp(rhs,(0,t[-1]),[lam0,v0],t_eval=t,rtol=1e-9,atol=1e-11,method='DOP853')
    v=s.y[1];lam=s.y[0];F=v*np.exp(-1j*wm*t);B=v*np.exp(1j*wm*t)
    m=64;ff=abs(np.convolve(F,np.ones(m)/m,'valid'))**2;bb=abs(np.convolve(B,np.ones(m)/m,'valid'))**2
    i=(LS*lam-LD*np.exp(2j*Om*t)*np.conj(lam))/D;W=.5*abs(v)**2+.5*(i.conj()*lam).real
    return T*wm/2/np.pi,(bb/(ff+bb)).max(),bb[-1]/(ff[-1]+bb[-1]),W[-1]/W[0],Om/wm
print("L_delta/L_sum -> cycles to hand over, best backward share, Lq/Ld")
for LD in(.01,.005,.0476,.3):
    c,mx,en,W,_=tank(LD);print("  %.4f Lq/Ld=%.4f : %.1f cycles, backward share %.4f"%(LD,(1+LD)/(1-LD),c,mx))
print("turning rotor at r x half the split, saliency 1 %")
for r in(0,.75,2.):
    c,mx,en,W,o=tank(.01,r=r,cyc=110);print("  r=%.2f rotor/ring rate %.5f : most handed over %.4f ; 1/(1+r^2)=%.4f"%(r,o,mx,1/(1+r*r)))
print("losses: left at hand-over, own run / exp(-pi/(Q sal)) ; volts left; backward share then")
for LD,Q in((.01,1000),(.01,100),(.01,30),(.0476,29),(.3,30),(.3,10),(.1,10)):
    c,mx,en,W,_=tank(LD,R=1/Q);print("  sal %.4f Q %4d Q*sal %.2f: %.1f cycles, energy left %.2e rule %.2e, volts left %.3f, backward share %.3f"%(LD,Q,Q*LD,c,W,np.exp(-np.pi/Q/LD),W**.5,en))
print("slip pair against boost pair: ratio (1-b)/(1+b) at b=.97: slip %.6f boost %.6f"%(.03/1.97,(np.sqrt(.03/1.97))**2))
# back EMF: what a motor's field sees; |cB|=1, E = motional size b
rng=np.random.default_rng(1)
for b in(1e-3,1e-2):
    g=1/np.sqrt(1-b*b);o=[]
    for _ in range(400):
        n,E,B=(x/np.linalg.norm(x) for x in rng.normal(size=(3,3)))
        r=[]
        for Es in(1.,b):
            e=E*Es;E1=g*(e+b*np.cross(n,B))-(g-1)*(e@n)*n;B1=g*(B-b*np.cross(n,e))-(g-1)*(B@n)*n
            r+= [np.linalg.norm(E1-e-b*np.cross(n,B)),np.linalg.norm(B1-B)]
        o.append(r)
    m=np.mean(o,0);print("  b=%g: E,cB alike: miss E %.2f b^2, miss cB %.2f b | E=b cB as in a motor: miss E %.2f b^2(of %.0e), miss cB %.2f b^2"%(b,m[0]/b**2,m[1]/b,m[2]/b**2,m[2],m[3]/b**2))
