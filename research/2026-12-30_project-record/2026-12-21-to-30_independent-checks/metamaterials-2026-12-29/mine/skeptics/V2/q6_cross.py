# Smooth space: two slower-than-light patterns running against each other (a standing swing), z cos(Kx)cos(Wt). Levels only.
import numpy as np
def A(k,K,W,z,M=7):
    m=[(i,j) for i in range(-M,M+1) for j in range(-M,M+1)]  # i counts runs one way, j the other: turn (i-j)K, beat (i+j)W
    n=len(m); ix={v:i for i,v in enumerate(m)}; IE=np.eye(n); IM=np.eye(n)
    # 1/eps = Z, 1/mu = 1/Z ~ 1 - f + f^2, f=(z/2)(two running waves)
    F=np.zeros((n,n))
    for (i,j),r in ix.items():
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            s=ix.get((i+d[0],j+d[1])); 
            if s is not None: F[r,s]=z/4
    IE=IE+F; IM=np.linalg.inv(IE); q=np.array([k+(i-j)*K for i,j in m]); B=np.zeros((2*n,2*n))
    B[:n,n:]=q[:,None]*IM; B[n:,:n]=q[:,None]*IE; w=np.array([(i+j)*W for i,j in m]); return B-np.diag(np.r_[w,w])
for b in (.5,.7):
    for z in (.1,.2):
        c=b; w=.05; 
        for _ in range(4):
            x=c+np.linspace(-w,w,15); y=[np.abs(np.linalg.eigvals(A(v,1.,b,z)).imag).max() for v in x]; i=int(np.argmax(y)); c=x[i]; w/=5
        print("b=%.1f z=%.1f growth of the wave at the pattern's own beat %.3e, over z^2 W: %.3f"%(b,z,y[i],y[i]/z/z/b))
