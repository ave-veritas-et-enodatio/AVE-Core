"""My own route: every term that the turns of Kelvin's foam, a film run backward in a mirror (PT), the trade of the second line's
charges (C2) and the trade of light's charges (CL) allow for double ends, for four kinds of filling. What is light at rest?
Species: s = +-1 (double end / its opposite), q = -+1 (light's charge). q-conserving table on (a_s, i sy b_s^dagger)."""
import sys, itertools
import numpy as np
s0=np.eye(2);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
def kron(*a):
    m=np.eye(1)
    for x in a:m=np.kron(m,x)
    return m
# order: rho (a / hole of b), tau (s), sigma (spin)
P=lambda r,t,s:kron(r,t,s)
sites=[(2,1,0),(2,3,0),(1,2,0),(3,2,0),(0,2,1),(0,2,3)]
def home(p):
    """BCC translation that brings p to one of the six"""
    p=np.array(p)
    for i,q in enumerate(sites):
        d=p-np.array(q)
        if all(d%4==0) or all((d-2)%4==0): return i,tuple(d)
    raise ValueError(p)
def rots():
    out=[]
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product([1,-1],repeat=3):
            m=np.zeros((3,3),int)
            for a in range(3): m[a,perm[a]]=sg[a]
            if round(np.linalg.det(m))==1:
                par=round(np.linalg.det(np.abs(m)))
                out.append((m,par))
    return out
def su2(R):
    t=np.trace(R); c=(t-1)/2; th=np.arccos(np.clip(c,-1,1))
    if th<1e-9: return np.eye(2,dtype=complex)
    if abs(th-np.pi)<1e-6:
        w,v=np.linalg.eigh((R+R.T)/2.); n=v[:,2]
    else:
        n=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])/(2*np.sin(th))
    return np.cos(th/2)*np.eye(2)-1j*np.sin(th/2)*(n[0]*sx+n[1]*sy+n[2]*sz)
RT=rots(); assert len(RT)==24
G=P(sz,1j*sz,s0)          # a_s -> i s a_s , hole -> -i s
isy=1j*sy
def generators(etaL,etaR):
    ops=[]
    for R,par in RT:
        U=P(s0,s0,su2(R).astype(complex))
        if par==-1 and etaR==-1: U=U@G
        ops.append((R,U))
    # CL
    if etaL==1: Mc=P(np.array([[0,-1],[1,0]]),s0,isy)
    else: Mc=P(np.array([[0,-1j],[-1j,0]]),sz,isy)
    return ops,Mc
def bonds(maxd2):
    """all pairs (i in the home cell, site p') up to a distance"""
    out=[]
    rng=range(-6,8)
    allp=[p for p in itertools.product(rng,repeat=3) if any(np.all((np.array(p)-np.array(q))%4==0) or np.all((np.array(p)-np.array(q)-2)%4==0) for q in sites)]
    for i,q in enumerate(sites):
        for p in allp:
            d=np.array(p)-np.array(q)
            if d@d<=maxd2: out.append((i,p))
    return out
def symmetrize(M,etaL,etaR,BL):
    ops,Mc=generators(etaL,etaR)
    def key(p,pp):
        i,d=home(p); return (i,tuple(np.array(pp)-np.array(d)))
    pos=lambda i:np.array(sites[i])
    # turns
    N={b:np.zeros((8,8),complex) for b in BL}
    for (i,pp),m in M.items():
        for R,U in ops:
            N[key(R@pos(i),R@np.array(pp))]+=U@m@U.conj().T/24
    M=N
    # PT
    Th=P(s0,s0,isy); N={b:np.zeros((8,8),complex) for b in BL}
    for (i,pp),m in M.items():
        N[(i,pp)]+=m/2; N[key(-pos(i),-np.array(pp))]+=Th@m.conj()@Th.T/2
    M=N
    # C2
    X=P(s0,sx,s0); M={b:(m+X@m@X)/2 for b,m in M.items()}
    # hermitian
    N={b:np.zeros((8,8),complex) for b in BL}
    for (i,pp),m in M.items():
        N[(i,pp)]+=m/2; N[key(pp,pos(i))]+=m.conj().T/2
    M=N
    # CL : h = - (Mc^+ h Mc)^T , sites swapped by the transpose
    N={b:np.zeros((8,8),complex) for b in BL}
    for (i,pp),m in M.items():
        N[(i,pp)]+=m/2; N[key(pp,pos(i))]+=-(Mc.conj().T@m@Mc).T/2
    return N
def table(M,k):
    H=np.zeros((48,48),complex)
    for (i,pp),m in M.items():
        j,_=home(pp); d=np.array(pp)-np.array(sites[i])
        H[8*i:8*i+8,8*j:8*j+8]+=m*np.exp(1j*(d@k)/4)
    return H
def plain(BL):
    M={}
    for (i,pp) in BL:
        d=np.array(pp)-np.array(sites[i])
        M[(i,pp)]=-P(sz,s0,s0)*(1.0 if d@d==2 else 0)
    return M
if __name__=="__main__":
    BL=bonds(4)
    print("pairs of corners used, per corner:",sorted(set((sum((np.array(p)-np.array(sites[i]))**2)) for i,p in BL)),len(BL)/6)
    rng=np.random.default_rng(1)
    base=plain(BL)
    for etaL,etaR in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        rows=[]
        for trial in range(6):
            M={b:rng.normal(size=(8,8))+1j*rng.normal(size=(8,8)) for b in BL}
            for _ in range(8): M=symmetrize(M,etaL,etaR,BL)
            Mx=symmetrize(M,etaL,etaR,BL); err=max(np.abs(Mx[b]-M[b]).max() for b in BL)
            e2=max(np.abs(symmetrize(base,etaL,etaR,BL)[b]-base[b]).max() for b in BL)
            nrm=max(np.abs(M[b]).max() for b in BL)
            H0=table(base,np.zeros(3)); H1=table(M,np.zeros(3)); Z=np.kron(np.eye(6),P(sz,s0,s0))
            C2=np.kron(np.eye(6),P(s0,sx,s0))
            lam=0.15/nrm
            def lev(E,k=np.zeros(3)):
                return np.linalg.eigvalsh(table(base,k)+E*Z+lam*table(M,k))
            Es=np.linspace(2,6,801)
            L=np.array([np.sort(np.abs(lev(E)))[:8] for E in Es])
            j=L[:,0].argmin()
            from scipy.optimize import minimize_scalar
            f=lambda E:np.abs(lev(E)).min()
            r=minimize_scalar(f,bounds=(Es[max(j-1,0)],Es[min(j+1,800)]),method="bounded",options=dict(xatol=1e-10))
            E=r.x; l=np.sort(np.abs(lev(E)))[:10]
            rows.append((err,e2,E,l))
        print("\nfilling: light's trade %+d, half turn %+d"%(etaL,etaR))
        for err,e2,E,l in rows:
            print("  sym %.0e %.0e  price %.4f  least levels at rest"%(err,e2,E),np.round(l,4))
