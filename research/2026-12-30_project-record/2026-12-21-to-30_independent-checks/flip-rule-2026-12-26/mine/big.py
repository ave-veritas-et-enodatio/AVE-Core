import ctypes, numpy as np, scipy.sparse.linalg as sla, itertools, os
from ed import *
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"mv.so"))
def matvec(N,seams,u,way,x,t,eta=1,room=0):
    I=np.array([s[0] for s in seams],np.int32); J=np.array([s[1] for s in seams],np.int32); M=np.array([np.tensordot(np.array(s[2],float),sig,1)@isy for s in seams],complex).reshape(-1).copy(); U=np.array(u,float)
    D=16**N; P=ctypes.c_void_p
    def f(v):
        v=np.ascontiguousarray(v.reshape(-1),complex); y=np.empty(D,complex)
        lib.mv(N,len(seams),I.ctypes.data_as(P),J.ctypes.data_as(P),U.ctypes.data_as(P),M.ctypes.data_as(P),ctypes.c_double(t),ctypes.c_double(eta),ctypes.c_double(x),way[0],way[1],way[2],room,v.ctypes.data_as(P),y.ctypes.data_as(P)); return y
    return D,f
def level(N,seams,u,way,x,t,eta=1,room=0,k=1,tol=1e-8,ncv=None):
    D,f=matvec(N,seams,u,way,x,t,eta,room)
    if D<=256:
        H=np.array([f(e) for e in np.eye(D,dtype=complex)]).T; assert np.allclose(H,H.conj().T); return np.linalg.eigvalsh(H)[:k]
    v0=np.zeros(D,complex); v0[0]=1                       # charge 0: start from the empty state and what it reaches
    for _ in range(3): v0=v0-.15*f(v0); v0/=np.linalg.norm(v0)
    op=sla.LinearOperator((D,D),matvec=f,dtype=complex)
    return np.sort(sla.eigsh(op,k=k,which="SA",v0=v0,tol=tol,return_eigenvectors=False,ncv=ncv or max(12,2*k+4)))
def free(N,seams,u,x,t,eta=1):
    """exclusion, exact: h = [[x - t S, B],[B+, -(x - eta t S)]]"""
    S=np.zeros((N,2,N,2),complex); B=S.copy()
    for (i,j,n),s in zip(seams,u):
        S[i,:,j,:]+=s*np.eye(2); S[j,:,i,:]+=s*np.eye(2); m=np.tensordot(np.array(n,float),sig,1)@isy; B[i,:,j,:]+=s*m; B[j,:,i,:]-=s*m
    n=2*N; S=S.reshape(n,n); B=B.reshape(n,n); h=np.block([[x*np.eye(n)-t*S,B],[B.conj().T,-(x*np.eye(n)-eta*t*S.T)]])
    w=np.linalg.eigvalsh(h); return w[w<0].sum()+np.trace(x*np.eye(n)-eta*t*S).real, (w>1e-9).sum()
if __name__=="__main__":
    two=[(0,1,n) for n in tet]
    print("two corners, four seams (diamond's own cell)")
    for u in itertools.product((1,-1),repeat=3):
        print(u,"free",free(2,two,(1,)+u,3.,.75)[0], "ed",level(2,two,(1,)+u,(-1,-1,-1),3.,.75)[0])
