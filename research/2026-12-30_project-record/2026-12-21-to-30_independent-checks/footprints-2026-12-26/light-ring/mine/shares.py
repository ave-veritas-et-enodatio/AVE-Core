# The pair on a dark wall: ends made by sigma.n (half turned about the wall's line n), footprint cancelled. Shares of (unit here, unit there), with explicit spins; then the dark vacuum with the right shares.
import numpy as np,itertools,sys
import scipy.sparse as sp, scipy.sparse.linalg as spl
from darkF import *
s=[np.array(x,complex)/2 for x in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]; I=np.eye(2); eps=np.array([[0,1],[-1,0]],complex)
def shares(n):
    ends=(np.tensordot(n,2*np.array(s),1)@eps)/np.sqrt(2); foot=eps/np.sqrt(2)          # ends[e_i,e_j], foot[f_i,f_j]
    psi=np.einsum('ab,cd->acbd',ends,foot).reshape(4,4)                                   # (e_i f_i),(e_j f_j)
    L=sum((np.kron(x,I)+np.kron(I,x))@(np.kron(x,I)+np.kron(I,x)) for x in s); w,v=np.linalg.eigh(L); P1=v[:,w>1]@v[:,w>1].conj().T; P0=np.eye(4)-P1
    f=lambda A,B:np.linalg.norm(A@psi@B.T)**2; return np.round([f(P0,P0),f(P1,P0),f(P0,P1),f(P1,P1)],6)
def one_new(P0,F,t=1.):
    modes=4*N; f1=F(2.); H=np.zeros((9,9)); H[1,1]=2*P0+f1; H[2,2]=2*P0+2*f1; H[0,1]=H[1,0]=H[0,2]=H[2,0]=t*np.sqrt(modes/2)
    more=lambda m:t*np.sqrt((m+1)*(modes-m))
    for m in range(2,8): H[m+1,m+1]=2*m*P0+2*meanF(m+m%2,F)
    H[1,3]=H[3,1]=H[2,3]=H[3,2]=more(1)*np.sqrt(.5)
    for m in range(2,7): H[m+1,m+2]=H[m+2,m+1]=more(m)
    return np.linalg.eigvalsh(H)[0]
n6=[np.array(v)/np.sqrt(3) for v in itertools.product((1,-1),repeat=3)]; n4=[np.array(v,float) for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; dirs=n6+n4
Lv=[np.array([[0,0,0],[0,0,-1j],[0,1j,0]]),np.array([[0,0,1j],[0,0,0],[-1j,0,0]]),np.array([[0,-1j,0],[1j,0,0],[0,0,0]])]
def two(P0,F,t,new):
    """a voxel with 14 walls, up to two of them with one pair each (no second pair on a wall): gain of the near units' F(L) over F(1) each. Real directions."""
    f1=F(2.); # states of one wall: 0 none(00), near only a (1..3), far only b (4..6), both ab (7..15)
    def made(n):
        v=np.zeros(16,complex)
        if new:
            v[1:4]=.5*n; v[4:7]=.5*n; e=np.zeros((3,3))
            for a,b,c in itertools.permutations(range(3)): e[a,b]+=np.linalg.det(np.eye(3)[[a,b,c]])*n[c]
            v[7:]=np.sqrt(.5)*(e/np.linalg.norm(e)).ravel()
        else: v[0]=.5; v[7:]=np.sqrt(.75)*(np.eye(3)/np.sqrt(3)).ravel()
        return v
    near=[None]+[a for a in range(3)]+[None]*3+[a for a in range(3) for b in range(3)]; nf=np.array([0]+[1]*3+[1]*3+[2]*9)
    L2=sum(np.kron(x,np.eye(3))+np.kron(np.eye(3),x) for x in Lv) if False else None
    tot=sum((np.kron(x,np.eye(3))+np.kron(np.eye(3),x))@(np.kron(x,np.eye(3))+np.kron(np.eye(3),x)) for x in Lv); w,v=np.linalg.eigh(tot); W2=(v*(F(np.maximum(np.round(w,9),0))-2*f1))@v.conj().T
    V2=np.zeros((256,256),complex); far=[0,0,0,0,1,2,3]+[1+b for a in range(3) for b in range(3)]
    for p in range(16):
        for q in range(16):
            if near[p] is None or near[q] is None: continue
            for p2 in range(16):
                for q2 in range(16):
                    if near[p2] is None or near[q2] is None or far[p2]!=far[p] or far[q2]!=far[q] or (p2>=7)!=(p>=7) or (q2>=7)!=(q>=7): continue
                    V2[p2*16+q2,p*16+q]+=W2[near[p2]*3+near[q2],near[p]*3+near[q]]
    m=[t*np.sqrt(4*N)*made(n) for n in dirs]; prs=list(itertools.combinations(range(14),2)); D=1+14*16+len(prs)*256
    d1=np.kron(np.ones(14),2*P0+nf*f1); d2=np.kron(np.ones(len(prs)),(4*P0+(nf[:,None]+nf[None])*f1).ravel())
    rows=[];cols=[];vals=[]
    for i in range(14): r=1+16*i+np.arange(16); rows.append(r);cols.append(np.zeros(16,int));vals.append(m[i])
    for k,(i,j) in enumerate(prs):
        b=1+224+256*k
        for x in range(16):
            rows.append(b+16*x+np.arange(16));cols.append(np.full(16,1+16*i+x));vals.append(m[j]); rows.append(b+16*np.arange(16)+x);cols.append(np.full(16,1+16*j+x));vals.append(m[i])
    C=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(D,D)); H=C+C.conj().T+sp.diags(np.r_[0,d1,d2])
    VV=sp.block_diag([sp.csr_matrix((225,225))]+[sp.csr_matrix(V2)]*len(prs)); st=np.r_[1.,np.full(D-1,1e-3)].astype(complex)
    lo=lambda h:spl.eigsh(h.tocsr(),k=1,which='SA',v0=st,tol=1e-10,return_eigenvectors=False)[0]; return lo(H+VV)-lo(H)
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for _ in range(3): n=rng.normal(size=3); print("shares none, here only, there only, both:",shares(n/np.linalg.norm(n)))
    for area,r in ((False,.85),(True,.849)):
        sea=Sea(f,area,r); h=sea.hop; t2=float(np.sqrt(np.mean(sea.t**2)))
        I=1.065 if area else 1.035
        cases=[("old law",10.61 if not area else 10.68,lambda x:h/I*np.asarray(x,float))]+[("m %d"%m,P,(lambda m:lambda x:2*h*(np.sqrt(m*m+4*np.asarray(x,float))-m))(m)) for m,P in zip((0,1,2,4,8),(10.77,10.84,10.92,11.08,11.31) if area else (10.70,10.77,10.86,11.04,11.30))]
        for nm,P,F in cases:
            a=sum(one_wall(P,F,x) for x in sea.t)/f.n; b=sum(one_new(P,F,x) for x in sea.t)/f.n; g0,g1=two(P,F,t2,False),two(P,F,t2,True); v=voxel(P,F,t2,most=6)
            print("area " if area else "alike",nm,"| one wall, old shares %.2f, right shares %.2f (%+.2f) | turning together, two walls at most: %.3f and %.3f; all: old %.2f, so right about %.2f | dark goes up by %.2f"%(a,b,b-a,g0,g1,v,v*g1/g0,b-a+v*(g1/g0-1)),flush=True)
