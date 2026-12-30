# How far does "walls as thick as a share of the spacing" depend on what is called the middle? 25 Dec 2026, own code
# (1) generating points: exact. (2) centers of mass of the same cells. Electric half by the net of capacitors; magnetic half by P2? -> P1 triangles on the sheets, refined
import numpy as np
from scipy.spatial import Voronoi
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
def cells(n,seed,even=0):
    r=np.random.default_rng(seed); p=r.random((n,3))
    sh=np.array([(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1)]); 
    def vor(p):
        P=(p[None]+sh[:,None]).reshape(-1,3); return P,Voronoi(P)
    def centroid(P,V,base):
        C=np.zeros((n,3)); W=np.zeros(n)
        for (i,j),rv in zip(V.ridge_points,V.ridge_vertices):
            if -1 in rv: continue
            q=V.vertices[rv]
            for a in (i,j):
                if base<=a<base+n:
                    o=P[a]
                    for k in range(1,len(q)-1):
                        v=abs(np.dot(q[0]-o,np.cross(q[k]-o,q[k+1]-o)))/6; C[a-base]+=v*(o+q[0]+q[k]+q[k+1])/4; W[a-base]+=v
        return C/W[:,None],W
    base=13*n
    for _ in range(even):
        P,V=vor(p); c,W=centroid(P,V,base); p=c%1
    P,V=vor(p); c,W=centroid(P,V,base); assert abs(W.sum()-1)<1e-9
    F=[]
    for (i,j),rv in zip(V.ridge_points,V.ridge_vertices):
        if base<=i<base+n or base<=j<base+n:
            if not(base<=i<base+n): i,j=j,i
            if base<=j<base+n and j<i: i,j=j,i
            s=sh[j//n]; 
            if not(base<=j<base+n):   # count each periodic wall once
                t=tuple(s); 
                if t<(0,0,0): continue
            q=V.vertices[rv]; F.append((i-base,j%n,s,q))
    return p,c,F
def tensors(p,c,F,mode,sub=3):
    n=len(p); eps=np.zeros((3,3)); 
    X=p if mode=='points' else c
    # c is given for the base image near p: use displacement form
    A=[];d=[];D=[];I=[];J=[];Sh=[]
    for i,j,s,q in F:
        a=sum(np.cross(q[k]-q[0],q[k+1]-q[0]) for k in range(1,len(q)-1))/2
        dx=X[j]+s-X[i]; nn=a/np.linalg.norm(a); 
        if nn@dx<0: nn=-nn
        A.append(np.linalg.norm(a)); d.append(dx@nn); D.append(dx); I.append(i); J.append(j); Sh.append(s)
    A,d,D=map(np.array,(A,d,D)); I=np.array(I);J=np.array(J); 
    if mode=='equal': d=np.full(len(d),(A*d).sum()/A.sum())
    C=A/d
    L=coo_matrix((np.r_[C,C,-C,-C],(np.r_[I,J,I,J],np.r_[I,J,J,I])),shape=(n,n)).tocsr()
    B=np.zeros((n,3)); 
    for a in range(3):
        np.add.at(B[:,a],I,C*D[:,a]); np.add.at(B[:,a],J,-C*D[:,a])
    ph=np.zeros((n,3)); 
    for a in range(3): ph[1:,a]=spsolve(L[1:,1:].tocsc(),B[1:,a])
    G=D+ph[J]-ph[I]; eps=(G*C[:,None]).T@G
    # magnetic half: psi=H.x+chi on the sheets, conductivity d per wall
    key={}; pts=[]
    def idx(x):
        k=tuple(np.round((x%1)*1e7).astype(int)%10**7)
        if k not in key: key[k]=len(pts); pts.append(x%1)
        return key[k]
    rows=[];cols=[];vals=[];rhs={};M0=np.zeros((3,3))
    for (i,j,s,q),t in zip(F,d):
        cen=q.mean(0)
        for k in range(len(q)):
            tri=[(cen,q[k],q[(k+1)%len(q)])]
            for _ in range(sub):
                new=[]
                for a,b,e in tri:
                    ab,be,ea=(a+b)/2,(b+e)/2,(e+a)/2; new+=[(a,ab,ea),(ab,b,be),(ea,be,e),(ab,be,ea)]
                tri=new
            for T in tri:
                T=np.array(T); u=T[1]-T[0]; v=T[2]-T[0]; w=np.cross(u,v); ar=np.linalg.norm(w)/2; nn=w/(2*ar)
                g=np.array([np.cross(nn,T[2]-T[1]),np.cross(nn,T[0]-T[2]),np.cross(nn,T[1]-T[0])])/(2*ar)
                id_=[idx(x) for x in T]; 
                P=np.eye(3)-np.outer(nn,nn); M0+=t*ar*P
                Kl=t*ar*g@g.T
                for a in range(3):
                    rhs.setdefault(id_[a],np.zeros(3)); rhs[id_[a]]-=t*ar*g[a]
                    for b in range(3): rows.append(id_[a]);cols.append(id_[b]);vals.append(Kl[a,b])
    m=len(pts); K=coo_matrix((vals,(rows,cols)),shape=(m,m)).tocsc(); R=np.array([rhs[a] for a in range(m)])
    chi=np.zeros((m,3)); 
    for a in range(3): chi[1:,a]=spsolve(K[1:,1:],R[1:,a])
    mu=M0-chi.T@R; mu=(mu+mu.T)/2
    return eps,mu
if __name__=='__main__':
    for even in (0,3):
        for mode in ('points','centers','equal'):
            E=[];Mu=[];an=[]
            for seed in range(4):
                p,c,F=cells(40,seed,even); e,m=tensors(p,c,F,mode,sub=2); 
                ev=np.linalg.eigvalsh(e); mv=np.linalg.eigvalsh(m); E.append(np.trace(e)/3); Mu.append(np.trace(m)/3)
                # speeds for a wave along x: eps_yz, mu_yz
                an.append((ev.max()/ev.min()-1,mv.max()/mv.min()-1))
            E=np.array(E);Mu=np.array(Mu)
            print('evened' if even else 'thrown',mode,'eps',np.round(E,4),'mu',np.round(Mu,4),'eps*mu',np.round(E*Mu,4),'ohms sqrt(mu/eps)',np.round(np.sqrt(Mu/E),4),'direction spread eps,mu',np.round(np.max(an,0),4),flush=True)
