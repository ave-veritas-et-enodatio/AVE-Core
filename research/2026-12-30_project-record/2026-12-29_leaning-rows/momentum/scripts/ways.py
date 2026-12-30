"""How much inertia does a wave lost in a moving hole add?  Every way of laying the moving hole on the rows that is exact for long waves.
Hole at rest: rain form, ds^2 = -dT^2 + |dX - V dT|^2, V = inward lean.  Rows' clock and places:
   t = g T + g u Z [f + (1-f) w(r)],   y_z = z - u t = Z [ 1/g on the squeezed part, 1 on the unsqueezed part ],   g = 1/sqrt(1-u^2)
 w = 0 inside (r < r0), 1 outside (r > r1).  f = share of the boost's tilt of the clock that is kept inside (1 = boosted, 0 = rain time inside),
 sq = 1: squeezed inside as the boost asks, 0: not squeezed inside.  Outside it's always the boosted hole.  Units c = s = hbar = 1. Nothing is stepped in time."""
import numpy as np
from scipy.stats import qmc, norm as nd
def lean(r,vmax=1.5,core=0.3):
    v=np.minimum(1/np.sqrt(np.maximum(r,1e-9)),vmax); return np.where(r<core,vmax*r/core,v)
def step(r,r0=1.06,r1=1.5):
    x=np.clip((r-r0)/(r1-r0),0,1); return x*x*x*(10-15*x+6*x*x), np.where((r>r0)&(r<r1),30*x*x*(1-x)**2/(r1-r0),0.0)
def fields(y,u,f=1.0,sq=1.0,vmax=1.5,core=0.3,r0=1.06,r1=1.5):
    dim=y.shape[1]; g=1/np.sqrt(1-u*u); X=y.copy(); z=dim-1; un=(1-sq)*(1-1/g)                      # y_z = Z (1/g + un (1-w))
    if un!=0:
        Z=y[:,z].copy()
        for _ in range(30):
            X[:,z]=Z; r=np.sqrt((X**2).sum(1)); w,_d=step(r,r0,r1); Z=y[:,z]/(1/g+un*(1-w))
        X[:,z]=Z
    else: X[:,z]=y[:,z]*g
    r=np.sqrt((X**2).sum(1)); n=X/np.maximum(r,1e-12)[:,None]; V=-n*lean(r,vmax,core)[:,None]; w,dw=step(r,r0,r1); Z=X[:,z]
    dH=(g*u*(1-f)*Z*dw)[:,None]*n; dH[:,z]+=g*u*(f+(1-f)*w)                                        # gradient of the clock's tilt
    J=np.zeros((len(y),dim,dim)); 
    for i in range(z): J[:,i,i]=1.0
    J[:,z,:]=(-un*Z*dw)[:,None]*n; J[:,z,z]+=1/g+un*(1-w)                                            # J[i,a] = d y_i / d X_a
    A=g+(V*dH).sum(1); gtt=-A*A+(dH**2).sum(1); JV=np.einsum('nia,na->ni',J,V); gty=-A[:,None]*JV+np.einsum('nia,na->ni',J,dH)
    gyy=np.einsum('nia,nja->nij',J,J)-JV[:,:,None]*JV[:,None,:]; N2=-1/gtt; by=-N2[:,None]*gty; G=gyy+by[:,:,None]*by[:,None,:]/N2[:,None,None]
    b=by.copy(); b[:,z]+=u; return N2,b,G
# --- links: S = how the lean takes hold of a wave, H = light's own links, C = slanting links
def near(k): S=np.sin(k); return S,2*np.sin(k/2),S
def bend(k,k1=2.6):
    x=np.clip((np.abs(k)-k1)/(np.pi-k1),0,1); return 1-x*x*x*(10-15*x+6*x*x)
def whole(k,L=2.2): S=k*bend(k); return S,k*np.sqrt(1+(k/L)**2),S                                       # lean holds the whole momentum up to 2.6 per part; short waves outrun light (h/k = 1.5 at 2.46)
def capk(k): return k,k*np.sqrt(1+(k/2.2)**2),k                                                         # smooth space with a state of rest, no rows at all
def K(F,k,u,links):
    N2,b,G=F; S,H,C=links(k); q=np.einsum('ni,nij,nj->n',C,G,C)+np.einsum('nii,ni->n',G,H*H-C*C); return (b*S).sum(1)+np.sqrt(N2*np.maximum(q,0))-u*k[:,-1]
def shell(u,m=14,dim=3,links=near,seed=1,du=1e-3,grid=80,rmax=1.03,**kw):
    n=2**m; Q=qmc.Sobol(2*dim+1,seed=seed).random(n); r=rmax*Q[:,0]**(1/dim); e=nd.ppf(np.clip(Q[:,1:1+dim],1e-12,1-1e-12)); y=r[:,None]*e/np.linalg.norm(e,axis=1)[:,None]
    d=nd.ppf(np.clip(Q[:,1+dim:],1e-12,1-1e-12)); d/=np.linalg.norm(d,axis=1)[:,None]; out=[]; xs=np.linspace(0,1,grid+1)[1:]
    for s in (1,-1):                                                                                     # mirror pair with the same dice, so noise at u = 0 cancels
        Y=y*s; D=d*s; F=fields(Y,u,**kw); top=np.pi/np.abs(D).max(1); prev=K(F,D*1e-4,u,links); R=[]
        for i,x in enumerate(xs):
            v=K(F,D*(x*top)[:,None],u,links); hit=np.nonzero((prev<0)!=(v<0))[0]; x0=xs[i-1] if i else 0.0
            if len(hit): R.append((hit,(x0*top)[hit]+(1e-4 if i==0 else 0),(x*top)[hit],np.where(prev[hit]<0,1,-1)))
            prev=v
        I,a,b,sg=[np.concatenate([q[j] for q in R]) for j in range(4)]; I=I.astype(int); FF=tuple(t[I] for t in F); DD=D[I]
        for _ in range(42):
            c=0.5*(a+b); v=K(FF,DD*c[:,None],u,links)*sg; a=np.where(v<0,c,a); b=np.where(v<0,b,c)
        kk=0.5*(a+b); h=1e-5; dK=(K(FF,DD*(kk+h)[:,None],u,links)-K(FF,DD*(kk-h)[:,None],u,links))/(2*h); w=kk**(dim-1)/np.maximum(np.abs(dK),1e-6)
        YY=Y[I]; p=-(K(fields(YY,u+du,**kw),DD*kk[:,None],u+du,links)-K(fields(YY,u-du,**kw),DD*kk[:,None],u-du,links))/(2*du); out.append((w,p,(np.abs(DD)*kk[:,None]).max(),(prev<0).mean()))
    W=out[0][0].sum()+out[1][0].sum(); P=(out[0][0]*out[0][1]).sum()+(out[1][0]*out[1][1]).sum(); P2=(out[0][0]*out[0][1]**2).sum()+(out[1][0]*out[1][1]**2).sum()
    area={3:4*np.pi,2:2*np.pi}[dim]; vol={3:4/3*np.pi*rmax**3,2:np.pi*rmax**2}[dim]
    return P/W, P2/W, W/2/n*area*vol/(2*np.pi)**dim, max(out[0][2],out[1][2]), out[0][3]
def inertia(u=0.05,seeds=4,**kw):
    r=[shell(u,seed=s,**kw) for s in range(1,seeds+1)]; p=np.array([x[0] for x in r])/u; return p.mean(),p.std()/max(seeds-1,1)**.5,np.sqrt(np.mean([x[1] for x in r])),np.mean([x[2] for x in r]),max(x[3] for x in r)
if __name__=='__main__':
    print('inertia of a lost wave in hbar/(c s), pace 0.05 c, in space; in brackets the size of the single push P, root mean square, in hbar/s')
    for nm,links in (('nearest neighbors',near),('whole momentum, short waves outrun light',whole)):
        for wy,kw in (('boosted all the way',dict(f=1,sq=1)),('rain time inside, squeezed',dict(f=0,sq=1)),('rain time inside, not squeezed',dict(f=0,sq=0))):
            line=[]
            for vm in (1.5,1.2,1.05):
                m,e,p2,rho,km=inertia(links=links,vmax=vm,m=13,**kw); line.append('lean %.2f: %+.3f +- %.3f (%.3f)'%(vm,m,e,p2))
            print('%-42s %-32s'%(nm,wy),'; '.join(line),' largest turn per part %.2f'%km,flush=True)
