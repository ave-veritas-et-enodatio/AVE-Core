"""A hole that moves with pace u through still rows: how much momentum does a wave have that's lost inside it?
My own program, written apart from hardware-map/moving-hole/. Units c = s = hbar = 1. Nothing is stepped in time.
At rest: falling-rain form with inward lean v(r). Moving along z: that form boosted exactly (closed formulas below), then read by the rows:
 beat in the rows' frame  w(x,k;u) = lean.S(k) + N sqrt( g^ii H_i^2 + sum_{i!=j} g^ij C_i C_j ),  kept in a moving pattern: K = w - u k_z.
 S = sin k, H = 2 sin(k/2), C = sin k (form 0) or 2 sin(k/2) (form 1) or a mix.
Momentum of wave plus hole beyond M u is q = -dK/du at fixed place in the pattern and fixed k (Lagrange). Lost wave = even over the shell K = 0.
So the push it adds is P(u) = <q> over the shell, weight k^2 dk dirs / |dK/dk|, and its inertia is P(u)/u."""
import numpy as np, sys
def lean(r,vmax=1.5,core=0.3):
    v=np.minimum(1/np.sqrt(np.maximum(r,1e-9)),vmax); return np.where(r<core,vmax*r/core,v)
def fields(y,u,dim=3,**kw):
    """y = place in the pattern in the rows' frame (last axis = the way it moves). Gives N^2, lean, g^ij (as dict of the needed numbers)"""
    g=1/np.sqrt(1-u*u); X=y.copy(); X[:,-1]=X[:,-1]*g; r=np.sqrt((X**2).sum(1)); V=-X*(lean(r,**kw)/r)[:,None]; Vz=V[:,-1]; Vt=V[:,:-1]
    A=1+u*Vz; N2=1/(g*g*(A*A-u*u)); b=np.empty_like(V); b[:,-1]=g*g*Vz*(1+u*u+u*Vz)*N2; b[:,:-1]=(g*Vt)*(A*N2)[:,None]      # lean = -N^2 g^ti
    G=np.empty((len(y),dim,dim)); z=dim-1
    G[:,z,z]=g*g*(1-(u+Vz)**2)
    for i in range(z):
        G[:,i,z]=G[:,z,i]=-g*Vt[:,i]*(u+Vz)
        for j in range(z): G[:,i,j]=(i==j)-Vt[:,i]*Vt[:,j]
    G+=b[:,:,None]*b[:,None,:]/N2[:,None,None]                                                                             # g^ij of the slice
    return N2,b,G
def K(f,k,u,form=0,smooth=False):
    N2,b,G=f; dim=k.shape[1]
    if smooth: S=H=C=k
    else: S=np.sin(k); H=2*np.sin(k/2); C=(1-form)*S+form*H if form in (0,1) else S*(1+(H*H)/6*form)
    q=np.einsum('ni,nij,nj->n',C,G,C)+np.einsum('nii,ni->n',G,H*H-C*C)
    return (b*S).sum(1)+np.sqrt(N2*np.maximum(q,0))-u*k[:,-1]
def shell(u,n,dim=3,form=0,seed=1,kmax=np.pi,du=1e-3,grid=80,**kw):
    """even draw of places and directions; root of K along each direction; returns <q>, levels per beat, and the volume below K = 0"""
    from scipy.stats import qmc, norm as nd                                                                              # Sobol points: place in the ball of radius 1.03 (no lost wave is further out), direction
    Q=qmc.Sobol(2*dim+1,seed=seed).random(n); r=1.03*Q[:,0]**(1/dim); e=nd.ppf(np.clip(Q[:,1:1+dim],1e-12,1-1e-12)); y=r[:,None]*e/np.linalg.norm(e,axis=1)[:,None]; m=n
    d=nd.ppf(np.clip(Q[:,1+dim:],1e-12,1-1e-12)); d/=np.linalg.norm(d,axis=1)[:,None]
    out=[]
    for s in (1,-1):                                                                                                       # mirror pair, same dice: noise at u = 0 cancels
        Y=y*s; D=d*s; f=fields(Y,u,dim,**kw); top=kmax/np.abs(D).max(1); xs=np.linspace(0,1,grid+1)[1:]; prev=K(f,D*1e-4,u,form); vol=0; edge=0; R=[]
        for i,x in enumerate(xs):                                                                                          # every change of sign along the ray, in and out
            v=K(f,D*(x*top)[:,None],u,form); hit=np.nonzero((prev<0)!=(v<0))[0]; x0=xs[i-1] if i else 0.0
            if len(hit): R.append((hit,(x0*top)[hit]+(1e-4 if i==0 else 0),(x*top)[hit],np.where(prev[hit]<0,1,-1)))
            prev=v
        edge=(prev<0).mean(); I=np.concatenate([r[0] for r in R]); a=np.concatenate([r[1] for r in R]); b=np.concatenate([r[2] for r in R]); sg=np.concatenate([r[3] for r in R]); ff=tuple(t[I] for t in f); DD=D[I]
        for _ in range(40):
            c=0.5*(a+b); v=K(ff,DD*c[:,None],u,form)*sg; a=np.where(v<0,c,a); b=np.where(v<0,b,c)
        kk=0.5*(a+b); h=1e-5; dK=(K(ff,DD*(kk+h)[:,None],u,form)-K(ff,DD*(kk-h)[:,None],u,form))/(2*h); w=kk**(dim-1)/np.maximum(np.abs(dK),1e-6)
        YY=Y[I]; q=-(K(fields(YY,u+du,dim,**kw),DD*kk[:,None],u+du,form)-K(fields(YY,u-du,dim,**kw),DD*kk[:,None],u-du,form))/(2*du)
        out.append((w,q,kk,edge,((kk**dim*sg).sum()+(top[prev<0]**dim).sum())/dim/m,w.sum()/m))
    W=out[0][0].sum()+out[1][0].sum(); P=(out[0][0]*out[0][1]).sum()+(out[1][0]*out[1][1]).sum()
    area={3:4*np.pi,2:2*np.pi}[dim]; vol={3:4/3*np.pi*1.03**3,2:np.pi*1.03**2}[dim]; norm=area*vol/(2*np.pi)**dim
    return P/W, 0.5*(out[0][5]+out[1][5])*norm, 0.5*(out[0][4]+out[1][4])*norm, max(out[0][2].max(),out[1][2].max()), out[0][3]
if __name__=='__main__':
    n=2**int(sys.argv[1]) if len(sys.argv)>1 else 2**15; dims=[int(sys.argv[2])] if len(sys.argv)>2 else (3,2); us=(0.02,0.1,0.2)
    for dim in dims:
        for form in (0,1,0.5):
            line=[]; rho=[]; g0=[]
            for u in us:
                r=[shell(u,n,dim,form,seed=s) for s in range(1,5)]; p=np.array([x[0] for x in r])/u; line.append('%.2f c: %+.3f +- %.3f'%(u,p.mean(),p.std()/3**.5)); rho.append([x[1] for x in r]); g0.append([x[2] for x in r])
            rho=np.array(rho); g0=np.array(g0)
            print('%s, slants form %g: inertia P/u of a lost wave in hbar/(c s) at pace '%({3:'space',2:'plane'}[dim],form)+'; '.join(line)+' | levels per beat %.4f +- %.4f, below nought %.5f, largest k %.2f, reaching the edge %.5f'%(rho[0].mean(),rho[0].std()/3**.5,g0[0].mean(),max(x[3] for x in r),r[0][4]),flush=True)
