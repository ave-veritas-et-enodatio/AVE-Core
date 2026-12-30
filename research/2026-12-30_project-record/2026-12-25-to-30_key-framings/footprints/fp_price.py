# After the check (F2): how far an electron's own half unit lowers its level by turning against the halves already on its voxel,
# and what the balance is at the price put right. One voxel with its 14 walls in full, ends held as they are. Mine, not a copy.
import numpy as np
from fp_quick import *
from fp_voxel import bond, voxel
def voxel_end(h, z=14):             # the same voxel with one loose half on it, total turning 1/2: L = 0 (nt even) or L = 1 (nt odd)
    B=[(ns,nt) for nt in range(z+1) for ns in range(z+1-nt)]; ix={b:i for i,b in enumerate(B)}; H=np.zeros((len(B),)*2)
    for (ns,nt),i in ix.items():
        L=nt%2; n0=z-ns-nt; LL=L*(L+1)
        H[i,i]=lit*(ns+nt)+hop*(.25*(LL+2*ns*nt+3*ns+nt)-.75*(ns+nt)-(1. if L else 0.))
        if n0>0: j=ix[(ns+1,nt)]; H[i,j]=H[j,i]=-h*np.sqrt(n0*(ns+1))
        if nt>=2: j=ix[(ns+2,nt-2)]; H[i,j]=H[j,i]=hop*.25*np.sqrt(nt*(nt+1)-LL)*np.sqrt((ns+1)*(ns+2))
        if L==0:                    # own half dot D, from L=0 to L=1
            if ns>=1: j=ix[(ns-1,nt+1)]; H[i,j]=H[j,i]=hop*np.sqrt(ns*(nt+3)/4)
            if nt>=1: j=ix[(ns+1,nt-1)]; H[i,j]=H[j,i]=hop*np.sqrt((ns+1)*nt/4)
    return np.linalg.eigvalsh(H)[0]
# test of the table on a small voxel against a count of every state
def brute(h,z):
    s=[np.array(m)/2 for m in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
    T=np.array([0,1,-1,0])/np.sqrt(2)   # tied pair of (near, far)
    dw=5; near=[np.zeros((5,5),complex) for _ in range(3)]
    for a in range(3): near[a][1:,1:]=np.kron(s[a],np.eye(2))
    X=np.zeros((5,5),complex); X[0,1:]=T; X[1:,0]=T; n=np.diag([0,1,1,1,1.])
    def op(o,k,end): 
        M=np.eye(1)
        for w in range(z): M=np.kron(M,o if w==k else np.eye(dw))
        return np.kron(M,np.eye(2)) if end else M
    out=[]
    for end in (0,1):
        D=dw**z*(2 if end else 1); H=np.zeros((D,D),complex); S=[np.zeros((D,D),complex) for _ in range(3)]
        for w in range(z):
            H+= -h*op(X,w,end)+(lit-.75*hop)*op(n,w,end)
            for a in range(3): S[a]+=op(near[a],w,end)
        if end:
            for a in range(3): S[a]+=np.kron(np.eye(dw**z),s[a])
        H+=hop*sum(x@x for x in S)-(.75*hop if end else 0)*np.eye(D); out.append(np.linalg.eigvalsh(H)[0])
    return out
if __name__=="__main__":
    for z in (2,3,4): 
        a=brute(6.,z); print(z,"walls, every state counted:",np.round(a,6)," table:",round(voxel(6.,z)[0],6),round(voxel_end(6.,z),6))
    for N in (14,16,18,20,22.5,24,30):
        M=14.
        for _ in range(60):         # price from the electron's own level: strengths times openness, plus the pull of its own half
            x,E=best(N,M); s=2*np.sqrt(x*(1-x)); h=N*bond(M,s); pull=voxel(h)[0]-voxel_end(h); M=.5*M+.5*(14*s+pull)
        gain=voxel(h,couple=False)[0]-voxel(h)[0]
        print(f"{N:5} kinds: pull {pull:.2f}, light at {M:.2f}, rings lower than dark by {N*dark(M)-E+gain:+.2f} (without what the ends' halves add)")
