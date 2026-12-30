"""The same loop as loopgain.py, for holes of any width and for growing waves (complex beats): the hole is cut in two on the plateau of the lean, each half is solved by itself,
and the two halves are joined through the four waves that exist there (two short ones that run out, two long ones that fall in).
T = what comes back from the inner edge for each short wave sent to the outer edge. beta2 = ((sum of |T|^2) - 2)/4 = waves gained in one round. dim=3 shells, dim=2 rings, dim=1 light's own radial waves (u, no extra term; l from 1 up).
Count: a growing wave in a hole full of lost waves obeys  growth = beta2(beat + i growth) / (2 pi rho), rho = levels of one sign for each c/R of beat."""
import sys, numpy as np
from scipy.linalg import solve_banded
from rows2d import lean
def coef(W,l,om,dim,vmax,core,t0,t1,L,outer,leanf=None):
    n=int(round(L*W)); r=np.arange(n)+0.5; rm=np.arange(1,n)*1.0; p=dim-1; cen=l*(l+1) if dim in (1,3) else l*l
    v=lean(rm,W,vmax,core,t0,t1) if leanf is None else leanf(rm/W); H=np.ones(n,complex); h=np.ones(n-1,complex); rt=r+0j; rmt=rm+0j; gam=np.zeros(n)
    if outer=='open':
        G=40.0; st=lambda x: np.clip((x/W-t1)/(L-t1),0,None); s=lambda x: 1+1j*(G/(W*(L-t1)))*3*st(x)**2/om; X=lambda x: x+1j*(G/om)*st(x)**3; rt=X(r); rmt=X(rm); H=s(r); h=s(rm)
    else: gam=(6.0/W)*np.clip((r/W-t1)/(L-t1),0,1)**2
    w=rt**p; wl=rmt**p; av=wl*v/2; Z=lambda: np.zeros(n,complex); Vs,Vd,Vu,Ts,Td,Tu,Ls,Ld,Lu=(Z() for _ in range(9))
    Vd[:-1]-=av/w[:-1]; Vu[:-1]+=av/w[:-1]; Vd[1:]+=av/w[1:]; Vs[1:]-=av/w[1:]
    Td[:-1]-=av/w[:-1]; Tu[:-1]-=av/w[:-1]; Td[1:]+=av/w[1:]; Ts[1:]+=av/w[1:]
    q=wl/h; wH=w*H; Ld[:-1]-=q/wH[:-1]; Lu[:-1]+=q/wH[:-1]; Ld[1:]-=q/wH[1:]; Ls[1:]+=q/wH[1:]; Ld-=cen/rt**2
    return n,r,gam,(Vs,Vd,Vu),(Ts,Td,Tu),(Ls,Ld,Lu),cen
def half(lo,hi,om,gam,V,T,Lp,side):
    """sites lo..hi-1, unknowns (phi,pi) by turns; data at the neighbor site across the cut. Returns phi,pi at the site next to the cut for unit data."""
    m=hi-lo; ab=np.zeros((7,2*m),complex); Vs,Vd,Vu=[x[lo:hi] for x in V]; Ts,Td,Tu=[x[lo:hi] for x in T]; Ls,Ld,Lu=[x[lo:hi] for x in Lp]; g=gam[lo:hi]; bw=3
    def put(row,col,val):
        ok=(col>=0)&(col<2*m); ab[bw+row[ok]-col[ok],col[ok]]=val[ok]
    j=np.arange(m); a=2*j; b=2*j+1; one=np.ones(m,complex)
    # row a: (-i om - V) phi - pi = 0 ; row b: -Lp phi + (-i om + T + gam) pi = 0
    put(a,2*j,-1j*om-Vd); put(a,2*j-2,-Vs); put(a,2*j+2,-Vu); put(a,2*j+1,-one)
    put(b,2*j+1,-1j*om+Td+g); put(b,2*j-1,Ts); put(b,2*j+3,Tu); put(b,2*j,-Ld); put(b,2*j-2,-Ls); put(b,2*j+2,-Lu)
    rhs=np.zeros((2*m,2),complex)
    if side=='outer': rhs[0,0]=Vs[0]; rhs[1,0]=Ls[0]; rhs[1,1]=-Ts[0]; y=solve_banded((3,3),ab,rhs); return y[:2]
    rhs[-2,0]=Vu[-1]; rhs[-1,0]=Lu[-1]; rhs[-1,1]=-Tu[-1]; y=solve_banded((3,3),ab,rhs); return y[-2:]
def loop(W,l,z,dim=3,vmax=1.5,core=0.3,t0=1.05,t1=1.4,L=1.7,outer='soft',at=0.375,leanf=None):
    om=z/W; n,r,gam,V,T,Lp,cen=coef(W,l,om,dim,vmax,core,t0,t1,L,outer,leanf); c=int(round(at*W)); vloc=vmax if leanf is None else float(leanf(np.array([at]))[0])
    O=half(c,n,om,gam,V,T,Lp,'outer'); I=half(0,c,om,gam,V,T,Lp,'inner')   # O: (phi,pi)_c from data at c-1 ; I: (phi,pi)_{c-1} from data at c
    qq=cen/(r[c]-0.5)**2; a=vloc/2j; pol=np.array([a*a,2*a*om+1,om*om-2*a*a-2-qq,1-2*a*om,a*a]); k=np.log(np.roots(pol))/1j
    sp=k[np.argsort(-abs(k.real))[:2]]; lg=k[np.argsort(-abs(k.real))[2:]]; Sp=sp[np.argmax(sp.real)]; Sm=sp[np.argmin(sp.real)]; ks=[Sp,Sm,*lg]
    def vec(k):
        x=np.array([r[c]-2,r[c]-1,r[c],r[c]+1]); f=np.exp(1j*k*(x-r[c]+0.5))/(x/r[c])**((dim-1)/2); out=[]
        for i,jj in ((1,c-1),(2,c)): out+= [f[i], -1j*om*f[i]-(V[0][jj]*f[i-1]+V[1][jj]*f[i]+V[2][jj]*f[i+1])]
        return np.array(out)   # phi_{c-1},pi_{c-1},phi_c,pi_c
    B=np.stack([vec(k) for k in ks],1); Bm=B[:2]; Bp=B[2:]      # at c-1 and at c
    # outer half: Bp x = O Bm x -> long = Mo short ; inner half: Bm x = I Bp x -> short = Mi long
    E=Bp-O@Bm; Mo=-np.linalg.solve(E[:,2:],E[:,:2]); E=Bm-I@Bp; Mi=-np.linalg.solve(E[:,:2],E[:,2:]); M=Mi@Mo
    F=lambda k: 2*np.sqrt(np.sin(k/2)**2+qq/4+0j); nm=[]
    for k,s in ((Sp,1),(Sm,-1)): f=F(k); f=f if (f*s).real>0 else -f; nm.append(abs(f*(-vloc*np.cos(k)+np.sin(k)/f)))
    D=np.sqrt(np.array(nm)); return (D[:,None]*M)/D[None,:]
def beta2(M): return ((abs(M)**2).sum()-2)/4
if __name__=='__main__':
    print('check against loopgain.py, open outside, W=2000: l=0 (it had 5.38 65.91 627.7 7028), l=1 (0.0662 0.3733 0.3872 0.3885)')
    for l in (0,1,2): print('  l=%d '%l,' '.join('%.4g'%beta2(loop(2000,l,z,outer='open')) for z in (1.0,.3,.1,.03)))
    for W in (24,50,100,200,452,1000,4000): print('W=%5d  l=0, open outside, beat 1 .3 .1 .03:'%W,' '.join('%8.4g'%beta2(loop(W,0,z,outer='open')) for z in (1.0,.3,.1,.03)),'| soft absorber as in the grids:',' '.join('%8.4g'%beta2(loop(W,0,z)) for z in (1.0,.3,.1,.03)),'| l=1:',' '.join('%6.3g'%beta2(loop(W,1,z,outer='open')) for z in (1.0,.3,.1,.03)))
