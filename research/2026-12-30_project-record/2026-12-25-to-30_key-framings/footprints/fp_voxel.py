# What halves on one voxel give back when they turn against each other: one voxel with its 14 walls counted in full.
# A wall is dark (0), holds a tied pair (s) or an untied one (t, three ways). By symmetry the lowest state is one of 14 alike
# bosons with total turning nought, so it's a small matrix in (n0, ns, nt).
import numpy as np
from fp_quick import *
def bond(M, s):                     # strength with which one kind pulls on a wall's flip, per wall (ends kept as they are)
    h=1e-4; return -(sea(M,s+h)-sea(M,s-h))/(2*h)/7
def voxel(h, z=14, couple=True):
    # H = -h sum(flip) + lit*n_lit(both sides) + hop*[ (sum of near halves)^2 - 3/4 n_lit ]
    B=[(z-ns-nt,ns,nt) for nt in range(0,z+1,2) for ns in range(z+1-nt)]
    ix={b:i for i,b in enumerate(B)}; H=np.zeros((len(B),)*2)
    for (n0,ns,nt),i in ix.items():
        H[i,i]+=lit*(ns+nt)
        if couple: H[i,i]+=hop*(.25*(2*ns*nt+3*ns+nt)-.75*(ns+nt))
        if n0>0:
            j=ix[(n0-1,ns+1,nt)]; H[i,j]-=h*np.sqrt(n0*(ns+1)); H[j,i]=H[i,j]
        if couple and nt>=2:
            j=ix[(n0,ns+2,nt-2)]; H[i,j]+=hop*.25*np.sqrt(nt*(nt+1))*np.sqrt((ns+1)*(ns+2)); H[j,i]=H[i,j]
    w,v=np.linalg.eigh(H); g=v[:,0]
    nl=sum(g[i]**2*(ns+nt) for (n0,ns,nt),i in ix.items())/z
    return w[0], nl
if __name__=="__main__":
    for N in (14,18,22.5,24,30):
        M=light(N); x,E=best(N,M); s=2*np.sqrt(x*(1-x)); h=N*bond(M,s)
        e0,l0=voxel(h,couple=False); e1,l1=voxel(h)
        # check: without coupling the 14 walls give the same share of lit walls as the trial state
        print(f"{N} kinds: price {M:.2f}, pull on a wall {h:.2f}, lit {x:.3f} = {l0:.3f}, halves give back {e0-e1:.2f} a voxel (author 1.79 at 24)",
              f"-> rings lower than dark by {N*dark(M)-E+(e0-e1):+.2f}")
