"""The other way round: line ends held in the two voxels of a wall, two partner's ends free on the corners of both voxels."""
import numpy as np, itertools
from pair import chi, ph, S, eps
def corners(V):
    out=[]
    for t in itertools.permutations((2,1,0)):
        for s1 in (1,-1):
            for s2 in (1,-1):
                v=np.zeros(3); v[t.index(2)]=.5*s1; v[t.index(1)]=.25*s2
                out.append(tuple(np.round(np.array(V)+v,6)))
    return sorted(set(out))
def run(V2,name,Us):
    V1=np.zeros(3);V2=np.array(V2,float); n=(V2-V1)/np.linalg.norm(V2-V1)
    R=sorted(set(corners(V1))|set(corners(V2))); N=len(R); P=np.array(R)
    c1=np.array([r in set(corners(V1)) for r in R]);c2=np.array([r in set(corners(V2)) for r in R])
    h=np.zeros((N,N),complex); X=[np.array([chi(V-p) for p in P]) for V in (V1,V2)]
    for i in range(N):
        for j in range(N):
            if i!=j and abs(np.linalg.norm(P[i]-P[j])-np.sqrt(2)/4)<1e-6:
                h[i,j]=-np.prod([ph(np.vdot(x[i],x[j])) for x in X])
    w,u=np.linalg.eigh(h)
    # half turn that swaps the two voxels: pick an axis across n through the middle that maps the corners onto themselves
    for ax in ([1,-1,0],[0,1,-1],[1,1,0],[0,1,0],[0,1,1],[0,0,1]):
        a=np.array(ax,float);a/=np.linalg.norm(a)
        if abs(a@n)>1e-9: continue
        Rm=2*np.outer(a,a)-np.eye(3); mid=(V1+V2)/2
        Q=[tuple(np.round(mid+Rm@(p-mid),6)+0.0) for p in P]
        if set(Q)==set(R): break
    U2=-1j*sum(a[k]*S[k] for k in range(3)); idx={r:i for i,r in enumerate(R)}
    T=np.zeros((N,N),complex)
    for i in range(N):
        j=idx[Q[i]]; T[j,i]=np.vdot(X[1][j],U2@X[0][i])*np.vdot(X[0][j],U2@X[1][i])
    assert np.allclose(T@h@T.conj().T,h)
    print("\n%s wall: %d corners, %d on the rim, levels of one partner's end %s, half turn squared %s"%(name,N,(c1&c2).sum(),np.round(w[:5],3),set(np.round(np.diag(T@T).real,5))))
    # symmetric space of two partner's ends
    ij=[(i,j) for i in range(N) for j in range(i,N)]; k={p:q for q,p in enumerate(ij)}
    # apply H by dense build in the N^2 space, projected on the even states
    H0=np.kron(h,np.eye(N))+np.kron(np.eye(N),h)
    B=np.zeros((N*N,len(ij)))
    for q,(i,j) in enumerate(ij):
        if i==j: B[i*N+j,q]=1
        else: B[i*N+j,q]=B[j*N+i,q]=1/np.sqrt(2)
    Hs=B.T@H0@B; dg=np.array([1.0 if i==j else 0 for i,j in ij])
    # double end states: minus at V1 with a partner's end near it, plus at V2 with the other
    x1,x2=X
    ref1=np.array([ph(np.vdot(x2[i],chi(V2-V1))) for i in range(N)])   # partner's end that goes with V1, seen from the line end at V2
    ref2=np.array([ph(np.vdot(x1[i],chi(V1-V2))) for i in range(N)])
    E=np.zeros((N*N,2,2),complex)
    for i in range(N):
        for j in range(N):
            if c1[i] and c2[j]:
                a=np.outer(x1[i].conj(),x2[j].conj())*ref1[i]*ref2[j]/12
                E[i*N+j]+=a/np.sqrt(2);E[j*N+i]+=a/np.sqrt(2)
    out=[]
    for U in Us:
        w2,v2=np.linalg.eigh(Hs+np.diag(U*dg)); Psi=B@v2[:,0]; eR=np.vdot(Psi,np.kron(T,T)@Psi)
        G4=E.reshape(N*N,4); ov=G4.conj().T@G4; F=np.linalg.solve(ov,G4.conj().T@Psi).reshape(2,2)
        G=F@np.linalg.inv(eps); al=np.trace(G)/2; be=np.array([np.trace(G@S[q])/2 for q in range(3)]); bn=be@n; tot=abs(al)**2+(abs(be)**2).sum()
        out.append((U,abs(al)**2/tot,abs(bn)**2/tot,(ov-np.eye(4)).__abs__().max(),np.linalg.norm(G4@F.reshape(4))**2,w2[1]-w2[0],eR.real))
    for o in out: print("  push %6g: plain part %.3f, half-turned along n %.3f | two-end states overlap %.2f, hold %.3f of it | next level +%.3f | half turn on the partner's ends %+.2f"%o)
if __name__=="__main__":
    Us=[0,1,5,20,-1,-5,-20,-1000]
    run((.5,.5,.5),"large",Us)
    run((1,0,0),"small",Us)
