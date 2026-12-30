"""Smallest whole foam: five corners of the regular simplex on the closed space, ten seams, spins carried along straight (or in the frame from the left). Own ed.py; levels of (- - -) and (+ - +), 'plain' signs for all (ring signs plus or minus), and the quarter form for the rival. All sets of signs, by classes of the free levels."""
import sys, itertools; sys.dont_write_bytecode=True
exec(open('closed_rival.py').read().split("f=Foam(closed=True)")[0])
SG=sig
def mul(a,b): return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def conj(a): return np.r_[a[0],-a[1:]]
M=np.eye(5)-.2; u,s_,vt=np.linalg.svd(M); P=(u[:,:4]*np.sqrt(s_[:4])); P/=np.linalg.norm(P,axis=1)[:,None]
assert np.allclose(P@P.T,np.eye(5)*1.25-.25)
th=np.arccos(-.25)
def seams(straight):
    S=[]
    for a,b in itertools.combinations(range(5),2):
        w=mul(conj(P[a]),P[b]); v=w[1:]/np.linalg.norm(w[1:]); assert abs(np.arccos(w[0])-th)<1e-9
        S.append((a,b,v,np.cos(th/2)*np.eye(2)+1j*np.sin(th/2)*np.tensordot(v,SG,1) if straight else np.eye(2)))
    return S
def seam(s,i,j,n,U,t,go=1.):
    """go: what the crossing i to j counts for an electron; the pair's two halves as in co_five.free"""
    T=np.tensordot(n,SG,1)@isy; Pm=U.conj().T@T; Q=U@T; K=sp.csr_matrix((s.D,s.D),dtype=complex)
    for x in (0,1):
        for y in (0,1):
            for m,e in ((0,1),(2,s.eta)): K=K+s.term([(j,m+x,1),(i,m+y,-1)],-t*e*np.conj(go)*U[x,y])
            K=K+s.term([(i,x,1),(j,2+y,1)],go*Pm[x,y])+s.term([(j,x,1),(i,2+y,1)],-np.conj(go)*Q[x,y])
    return K+K.getH()
rest=[k for k,(a,b) in enumerate(itertools.combinations(range(5),2)) if a!=0]; tree=[k for k in range(10) if k not in rest]
for straight in (False,True):
    S=seams(straight)
    for go,name in ((1.,'plain'),(1j,'a quarter each crossing')):
        cls={}
        for bits in itertools.product((1,-1),repeat=6):
            g=np.ones(10); g[rest]=bits; cls.setdefault(tuple(round(free(5,[(a,b,v,U,go*g[k]) for k,(a,b,v,U) in enumerate(S)],.75,3.,m),4) for m in (1,-1)),[]).append(g)
        out={}
        for w in ((1,-1,1),(-1,-1,-1)):
            for eta in (1,-1):
                s=Way(5,*w,eta=eta); N=sp.diags(s.num); K=[seam(s,a,b,v,U,.75,go) for a,b,v,U in S]
                for x in (3.,6.): out[w,eta,x]=min(low(x*N+sum(g[0][k]*K[k] for k in range(10)),1,tol=1e-7)[0]/5 for g in cls.values())
        print('straight' if straight else 'from the left',name,len(cls),'classes; free',{(m,x):round(min(free(5,[(a,b,v,U,go*g[0][k]) for k,(a,b,v,U) in enumerate(S)],.75,x,m) for g in cls.values()),5) for m in (1,-1) for x in (3.,6.)},{k:round(v,5) for k,v in out.items()},flush=True)
