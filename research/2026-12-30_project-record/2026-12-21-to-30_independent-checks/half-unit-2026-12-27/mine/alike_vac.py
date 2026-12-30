"""Two (or more) ALIKE at one corner allowed, with the flicker on: does a light electron's vacuum stay put? Two corners joined by four seams, half unit at each (120 degrees), minus between unlike ends at one corner.
alike ends at one corner: things that share, at most nmax of a kind, cost U for each couple alike. Seam marks: ring signs taken by hand (all 8 patterns). python3 alike_vac.py"""
import numpy as np, itertools, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/3**.5
def corner(nmax,U,phi,o):
    n=nmax+1; a=sp.diags(np.sqrt(np.arange(1,n)),1,format='csr'); k=sp.diags((-1.)**np.arange(n),format='csr'); I=sp.identity(n,format='csr')
    def K(l):
        r=l[0]
        for x in l[1:]: r=sp.kron(r,x,format='csr')
        return r
    A=[K([k]*q+[a]+[I]*(3-q)) for q in range(4)]            # eu ed pu pd : unlike ones change sign
    N=[K([I]*q+[sp.diags(np.arange(n)*1.,format='csr')]+[I]*(3-q)) for q in range(4)]
    ntot=sum(N); P=(-1.)**ntot.diagonal(); ev=sp.diags((1+P)/2); od=sp.diags((1-P)/2)
    T=[]
    for q in range(4):
        row=[]
        for t in tet:
            u=np.cos(phi/2)*np.eye(2)-1j*np.sin(phi/2)*np.tensordot(o*t,sig,1)
            row.append(sp.kron(A[q]@ev,u,format='csr')+sp.kron(A[q]@od,u.conj().T,format='csr'))   # before: even forward, odd back
        T.append(row)
    n2=[sp.kron(x,np.eye(2),format='csr') for x in N]
    cost=sum(U*x.multiply(x-sp.identity(x.shape[0]))/2 for x in n2)
    return T,sum(n2),n2,cost
def build(nmax,U,x,t,s,phi=2*np.pi/3):
    A,na,ka,ca=corner(nmax,U,phi,1); B,nb,kb,cb=corner(nmax,U,phi,-1); D=na.shape[0]; I=sp.identity(D,format='csr')
    H=sp.kron(x*na+ca,I)+sp.kron(I,x*nb+cb); V=0
    for a in range(4):
        m=np.tensordot(tet[a],sig,1)@isy
        for q in range(4): V=V+(-t*s[a])*sp.kron(A[q][a].conj().T,B[q][a])          # step B -> A
        for i in range(2):
            for j in range(2):
                V=V+s[a]*m[i,j]*sp.kron(A[i][a].conj().T,B[2+j][a].conj().T)+s[a]*(-m[i,j])*sp.kron(A[2+j][a].conj().T,B[i][a].conj().T)
    H=(H+V+V.conj().T).tocsr(); q=(sp.kron(ka[0]+ka[1]-ka[2]-ka[3],I)+sp.kron(I,kb[0]+kb[1]-kb[2]-kb[3])).diagonal().round().astype(int); return H,q,(sp.kron(na,I)+sp.kron(I,nb)).diagonal()
if __name__=="__main__":
    t=.75
    for x in (6.,3.):
        for U in (0.,.1):
            for nmax in (1,2,3,4):
                out=[]
                for s in ((1,1,1,1),(1,1,1,-1),(1,1,-1,-1)):
                    H,q,n=build(nmax,U,x,t,s); r=[]
                    for Q in (0,2):
                        k=np.flatnonzero(q==Q); h=H[k][:,k]; w,v=eigsh(h,k=1,which='SA',tol=1e-6); r.append((w[0],(abs(v[:,0])**2*n[k]).sum()))
                    out.append(r)
                print("price %g cost alike %.1f at most %d alike:"%(x,U,nmax),"  ".join("vacuum %.4f (%.2f ends) +2 %.4f"%(r[0][0],r[0][1],r[1][0]) for r in out),flush=True)
