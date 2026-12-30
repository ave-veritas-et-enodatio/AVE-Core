"""Forward/back by the NUMBER of ends there (even: forward, odd: back) against forward when an end comes IN and back when it goes OUT. Same thing for one end at a corner. Two corners, four seams, 120 degrees."""
import numpy as np, scipy.sparse as sp, itertools
import alike_vac as A
from scipy.sparse.linalg import eigsh
def corner2(nmax,U,phi,o):
    T,n,n2,c=orig(nmax,U,phi,o); 
    n1=nmax+1; a=sp.diags(np.sqrt(np.arange(1,n1)),1,format='csr'); k=sp.diags((-1.)**np.arange(n1),format='csr'); I=sp.identity(n1,format='csr')
    def K(l):
        r=l[0]
        for x in l[1:]: r=sp.kron(r,x,format='csr')
        return r
    AA=[K([k]*q+[a]+[I]*(3-q)) for q in range(4)]
    u=[np.cos(phi/2)*np.eye(2)-1j*np.sin(phi/2)*np.tensordot(o*t,A.sig,1) for t in A.tet]
    return [[sp.kron(AA[q],m.conj().T,format='csr') for m in u] for q in range(4)],n,n2,c
orig=A.corner
for x in (3.,6.):
    for name,f in (("by number",orig),("in/out",corner2)):
        A.corner=f; r=[]
        for s in ((1,1,1,1),(1,1,1,-1),(1,1,-1,-1)):
            H,q,n=A.build(1,0.,x,.75,s); e=[np.linalg.eigvalsh(H[np.flatnonzero(q==Q)][:,np.flatnonzero(q==Q)].toarray())[:2].round(4) for Q in (0,1,2)]; r.append(e)
        print("price",x,name,*[" vac %s +1 %s +2 %s"%tuple(map(str,e)) for e in r],sep="\n   ")
