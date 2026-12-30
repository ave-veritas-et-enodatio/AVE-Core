"""Part 2: one corner of a big net of four ports cut into four (a new voxel). Rule with a plus between corners: every way over one new seam counts +i or -i (gauge: outer seams 1), all 64 draws of hands, four kinds. How much more does an electron at rest cost? lambda_min x number of corners, box to infinity.
steps only: sum t |psi_i - e^{iA} psi_j|^2 (an end costs what its steps give back). Then with pulls, free ends (exclusion's mathematics with the walls' signs +-i, a stand-in)."""
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5; sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); isy=np.array([[0,1],[-1,0]])
def net(L):
    ix=lambda c:(c[0]%L)*L*L+(c[1]%L)*L+c[2]%L; M=L**3; S=[]
    for c in itertools.product(range(L),repeat=3):
        for l in range(4):
            d=list(c)
            if l: d[l-1]-=1
            S.append((ix(c),M+ix(d),l))
    return 2*M,S
def kinds():
    """hands of the six inner seams, one of each kind (tournaments on four), with number of draws"""
    P=list(itertools.combinations(range(4),2)); seen={}
    for s in itertools.product((1,-1),repeat=6):
        out=[0]*4
        for (i,j),z in zip(P,s): out[i if z>0 else j]+=1
        seen.setdefault(tuple(sorted(out)),[]).append(s)
    return P,seen
def cut(L,s,phase,gin=None,tin=.75,t=.75):
    """X = corner 0 (up sort) taken out; its place is taken by the first new corner, three more at the end"""
    N,S=net(L); new=[0,N,N+1,N+2]; P,_=kinds(); E=[]      # (i,j,phase,direction out of i,g,t)
    for i,j,l in S: E.append((new[l] if i==0 else i,j,1.,tet[l],1.,t))
    for (a,b),z in zip(P,s): d=tet[b]-tet[a]; E.append((new[a],new[b],phase**z if phase!=1 else 1.,d/np.linalg.norm(d),gin,tin))
    return N+3,E
def steps(n,E,v0=None):
    i=np.array([e[0] for e in E]); j=np.array([e[1] for e in E]); u=np.array([e[2] for e in E],complex); t=np.array([e[5] for e in E]); D=np.bincount(i,t,n)+np.bincount(j,t,n)
    H=sp.csc_matrix(sp.diags(D.astype(complex))+sp.csr_matrix((np.concatenate([-t*u,-t*u.conj()]),(np.concatenate([i,j]),np.concatenate([j,i]))),shape=(n,n)))
    w=sla.eigsh(H,k=1,sigma=-1e-6,which='LM',return_eigenvectors=False); return w[0]*n
def pulls(n,E):
    """lowest level of the free ends with pairs: H = [[A, D],[D+, -A']]; smallest |level| x n; A = price - steps"""
    r,c,v=[],[],[]
    def add(a,b,M):
        for p in range(2):
            for q in range(2):
                if abs(M[p,q])>1e-14: r.append(a+p); c.append(b+q); v.append(M[p,q])
    m=2*n; D=np.zeros(n)
    for i,j,u,d,g,t in E:
        D[i]+=t; D[j]+=t; M=g*np.tensordot(d,sig,1)@isy
        add(2*i,2*j,-t*u*np.eye(2)); add(2*j,2*i,-t*np.conj(u)*np.eye(2)); add(m+2*i,m+2*j,t*u*np.eye(2)); add(m+2*j,m+2*i,t*np.conj(u)*np.eye(2))
        add(2*i,m+2*j,u*M); add(m+2*j,2*i,(u*M).conj().T); add(2*j,m+2*i,-np.conj(u)*M); add(m+2*i,2*j,(-np.conj(u)*M).conj().T)
    H=sp.csc_matrix((v,(r,c)),shape=(2*m,2*m),dtype=complex)+sp.diags(np.concatenate([np.repeat(D,2),-np.repeat(D,2)])).tocsc()
    w=sla.eigsh(H,k=6,sigma=1e-7,which='LM',return_eigenvectors=False); return np.sort(np.abs(w))[0]*n,np.sort(np.abs(w))[:5]*n
if __name__=="__main__":
    P,K=kinds(); print({k:len(v) for k,v in K.items()})
    N,S=net(4); n,E=cut(4,(1,)*6,1.); print("good walls (all 1): steps only",steps(n,E))
    for nm,ss in K.items():
        o=[(L,steps(*cut(L,ss[0],1j))) for L in (4,6,8,10,12)]; L=np.array([a for a,_ in o]); W=np.array([b for _,b in o]); f=np.polyfit(1/L[1:],1/W[1:],1); print("hands",nm,"draws",len(ss),"W =",np.round(W,4),"-> big net",round(1/f[1],4),"pairs =",round(1769/f[1]),"J",flush=True)
    for z,tn in ((-1,"minus at one seam of the six"),):
        n,E=cut(12,(1,)*6,1.); E[-1]=E[-1][:2]+(-1.,)+E[-1][3:]; print(tn,steps(n,E))
