"""120-cell: 600 corners, 1200 seams, 720 walls of five, own construction from the 120 unit icosians. Spin carried along the shortest arc without twist (Levi-Civita), written in left frames.
Exclusion exact (free ends), real wall signs and with the quarter."""
import numpy as np, itertools, scipy.linalg as la
from ed import sig, isy
ph=(1+5**.5)/2
def qm(a,b):
    a,b=np.asarray(a),np.asarray(b); return np.stack([a[...,0]*b[...,0]-(a[...,1:]*b[...,1:]).sum(-1),*[a[...,0]*b[...,i]+a[...,i]*b[...,0]+a[...,j]*b[...,k]-a[...,k]*b[...,j] for i,j,k in ((1,2,3),(2,3,1),(3,1,2))]],-1)
def cj(a): return a*np.array([1,-1,-1,-1])
def icos():
    P=[]
    for i in range(4):
        for s in (1,-1): v=np.zeros(4); v[i]=s; P.append(v)
    P+= [np.array(s)/2 for s in itertools.product((1,-1),repeat=4)]
    even=[p for p in itertools.permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
    for p in even:
        for s in itertools.product((1,-1),repeat=3):
            b=np.array([0,s[0]/ph,s[1],s[2]*ph])/2; v=np.zeros(4); v[list(p)]=b; P.append(v)
    return np.array(P)
def build():
    P=icos(); assert len(P)==120; G=P@P.T; nb=np.abs(G-ph/2)<1e-9; assert (nb.sum(1)==12).all(); T=[]
    for a in range(120):
        A=[b for b in np.flatnonzero(nb[a]) if b>a]
        for b,c,d in itertools.combinations(A,3):
            if nb[b,c] and nb[b,d] and nb[c,d]: T.append((a,b,c,d))
    assert len(T)==600; face={}
    for i,q in enumerate(T):
        for f in itertools.combinations(q,3): face.setdefault(f,[]).append(i)
    E=[tuple(v) for v in face.values()]; assert len(E)==1200 and all(len(e)==2 for e in E)
    V=np.array([P[list(q)].sum(0) for q in T]); V/=np.linalg.norm(V,axis=1)[:,None]
    wall={}
    for i,q in enumerate(T):
        for f in itertools.combinations(q,2): wall.setdefault(f,[]).append(i)
    assert len(wall)==720 and all(len(w)==5 for w in wall.values())
    adj={}
    for k,(i,j) in enumerate(E): adj[i,j]=(k,1); adj[j,i]=(k,-1)
    W=[]
    for w in wall.values():
        o=[w[0]]
        while len(o)<5: o.append(next(v for v in w if v not in o and (o[-1],v) in adj))
        W.append(o)
    return V,E,W,adj
def rot(U): return np.array([[np.trace(sig[a]@U@sig[b]@U.conj().T).real/2 for b in range(3)] for a in range(3)])
def seams(V,E):
    """for a seam i-j: unit direction n at i in i's left frame, spin transport U: psi_j(in i's frame) = U psi_j(j's frame)"""
    out=[]
    for i,j in E:
        d=qm(cj(V[i]),V[j]); th=np.arccos(d[0]); n=d[1:]/np.sin(th); out.append((i,j,n,la.expm(LC*1j*th/2*np.tensordot(n,sig,1))))
    return out
def check(V,E,W,adj,S):
    N=[{} for _ in V]
    for k,(i,j,n,U) in enumerate(S): N[i][j]=n; N[j][i]=-n                         # in left frames the arc keeps its direction
    ang=[N[i][a]@N[i][b] for i in range(len(V)) for a,b in itertools.combinations(N[i],2)]
    cis=0
    for o in W:
        for q in range(5):
            a,i,j,b=o[q],o[(q+1)%5],o[(q+2)%5],o[(q+3)%5]; k,s=adj[i,j]; U=S[k][3] if s>0 else S[k][3].conj().T; vb=rot(U)@N[j][b]; cis=max(cis,abs(np.linalg.det(np.array([N[i][a],N[i][j],vb]))))
    hol=[]
    for o in W:
        H=np.eye(2)
        for q in range(5):
            k,s=adj[o[q],o[(q+1)%5]]; H=H@(S[k][3] if s>0 else S[k][3].conj().T)
        hol.append(np.trace(H).real/2)
    return min(ang),max(ang),cis,min(hol),max(hol)
def free(N,S,u,x,t,eta=1,quarter=False):
    h=np.zeros((4*N,4*N),complex)
    for (i,j,n,U),s in zip(S,u):
        M=np.tensordot(n,sig,1)@isy; b=np.zeros((4,4),complex); hop,p1,p2=(1,1,-1) if not quarter else (1j,1j,1j)
        # psi=(e, p+). between i and j: -t conj(hop) e_i+ U e_j ; pair p1 e_i+ M (p_j+) ; p2 e_j+ .. M p_i+ -> -p2 (p_i+)... via anticommuting
        b[:2,:2]=-t*np.conj(hop)*np.eye(2); b[2:,2:]=eta*t*hop*np.eye(2); b[:2,2:]=p1*M; b[2:,:2]=(p2*M).conj().T
        WU=np.zeros((4,4),complex); WU[:2,:2]=U; WU[2:,2:]=U.conj(); b=s*b@WU; h[4*i:4*i+4,4*j:4*j+4]+=b; h[4*j:4*j+4,4*i:4*i+4]+=b.conj().T
    for i in range(N): h[4*i:4*i+4,4*i:4*i+4]+=np.diag([x,x,-x,-x])
    w=np.linalg.eigvalsh(h); return (w[w<0].sum()+2*x*N)/N, np.abs(w).min()
LC=1
if __name__=="__main__":
    import cell120 as me
    V,E,W,adj=build()
    for lc in (1,-1,0): me.LC=lc; globals()['LC']=lc; print("transport",lc,"angles between seams, out of line, half trace round a wall:",np.round(check(V,E,W,adj,seams(V,E)),5))
