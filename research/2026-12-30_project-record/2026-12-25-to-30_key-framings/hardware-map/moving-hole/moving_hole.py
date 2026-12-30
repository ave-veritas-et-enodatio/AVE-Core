# What inertia does a wave have that is lost inside a leaning hole on straight rows?
# A hole that moves with pace u through still cubic rows (c = 1, width of a part s = 1, hbar = 1).
# At rest: lean V(X) inward, falling-rain form ds^2 = -dT^2 + |dX - V dT|^2. Moving: that form boosted exactly, then put on the grid.
# Positive-norm branch: w = lean.sin(k) + N*sqrt(g^ii 4 sin^2(ki/2) + 2 g^ij sin ki sin kj). Conserved with a moving pattern: K = w - u kz.
# A slowly pushed wave keeps the volume G(K,u) of all states below K. So K(u) = K0 - m u^2/2 with m = (d2G/du2)/(dG/dK).
# Smooth space (no grid): K = E/gamma, so m = E: the inertia is the wave's own energy, next to nothing here (E s/hbar c = 5e-16).
import numpy as np,sys,time
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
vmax=float(sys.argv[1]); n=int(float(sys.argv[2])); rin=float(sys.argv[4]) if len(sys.argv)>4 else 0.3
def lean(r):                       # sqrt(1/r) outside, at most vmax, straight line to nothing inside rin
    v=np.minimum(1/np.sqrt(np.maximum(r,1e-9)),vmax); return np.where(r<rin,vmax*r/rin,v)
def split(y,u):                    # boosted form in the rows' frame at one instant; y = x - u t
    g=1/np.sqrt(1-u*u); X=y.copy(); X[:,2]*=g
    r=np.sqrt((X**2).sum(1)); v=lean(r); V=-X/r[:,None]*v[:,None]
    # inverse form in the hole's frame: g^TT=-1, g^Ti=-V^i, g^ij=delta-V V ; boost to (t,x,y,z)
    I=np.zeros((len(y),4,4)); I[:,0,0]=-1
    for i in range(3):
        I[:,0,i+1]=I[:,i+1,0]=-V[:,i]
        for j in range(3): I[:,i+1,j+1]=(i==j)-V[:,i]*V[:,j]
    L=np.eye(4); L[0,0]=L[3,3]=g; L[0,3]=L[3,0]=g*u
    J=np.einsum('ai,nij,bj->nab',L,I,L)
    N2=-1/J[:,0,0]; b=J[:,0,1:]*N2[:,None]; gij=J[:,1:,1:]+b[:,:,None]*b[:,None,:]/N2[:,None,None]
    return np.sqrt(N2),b,gij
def K(y,k,u,grid=True):
    N,b,g=split(y,u); S=np.sin(k) if grid else k; H=2*np.sin(k/2) if grid else k
    q=(g[:,0,0]*H[:,0]**2+g[:,1,1]*H[:,1]**2+g[:,2,2]*H[:,2]**2
       +2*(g[:,0,1]*S[:,0]*S[:,1]+g[:,0,2]*S[:,0]*S[:,2]+g[:,1,2]*S[:,1]*S[:,2]))
    return -(b*S).sum(1)+N*np.sqrt(np.maximum(q,0))-u*k[:,2]   # b = g^ti N^2 = -lean
if __name__=="__main__":
    t0=time.time(); us=[0.05,0.1,0.15]; dK=0.05; Lb=1.25
    tot={('G',u):[] for u in [0]+us}; rho=[]; kz=[]; mk=[]
    for b in range(10):
        y=(rng.random((n,3))*2-1)*Lb; keep=(y**2).sum(1)<1.45; y=y[keep]
        k=(rng.random((len(y),3))*2-1)*np.pi
        # throw the same dice for every pace
        K0=K(y,k,0.0); vol=(2*Lb)**3*(1/n)   # share of the box, in units (2 pi)^3 per state cancels
        g0=(K0<0).sum()*vol; tot[('G',0)].append(g0)
        rho.append(((K0<dK).sum()-(K0<-dK).sum())*vol/(2*dK))
        for u in us: tot[('G',u)].append(0.5*((K(y,k,u)<0).sum()+(K(y,k,-u)<0).sum())*vol)
        sel=np.abs(K0)<dK; mk.append(np.abs(k[sel]).max()); 
    g0=np.array(tot[('G',0)]); rho=np.array(rho)
    print("largest lean %.2f, inside radius %.2f, %d dice: volume below beat 0 %.4f, levels per beat %.4f, largest k on a row %.2f"%(vmax,rin,10*n,g0.mean(),rho.mean(),max(mk)))
    for u in us:
        d=(np.array(tot[('G',u)])-g0)/rho*2/u**2
        print("  pace %.2f c: inertia of one lost wave = %+.3f +- %.3f times hbar/(c s)"%(u,d.mean(),d.std()/np.sqrt(len(d))))
    print("  %.0f s"%(time.time()-t0))
