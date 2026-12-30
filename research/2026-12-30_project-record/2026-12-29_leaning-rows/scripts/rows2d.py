"""Tools for the levels of leaning rows. Levels only, nothing is stepped in time.
Model (the old work's): energy = sum pi^2/2 + sum over links [ d^2/2 + v d (pi_i+pi_j)/2 ],  d = phi_j - phi_i,
v = lean of the link = (inward stream speed at the link's middle) x (cosine to the outward direction), so v>0 along +r means: runs inward more easily.
Straight rows: a square grid, the same everywhere, the lean's pattern laid round one middle.
Rings: shells round the middle, one chain for each count m of waves round the ring, as fine as one likes along the ring.
Rate of a level: phi ~ exp(lam t); Re lam > 0 grows."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def lean(r,R,vmax=1.5,core=0.3,t0=1.5,t1=2.5):
    """sqrt(R/r) outside the edge R, at most vmax, falling in a straight line to 0 inside core*R, taken to 0 smoothly between t0*R and t1*R"""
    r=np.asarray(r,float); v=np.minimum(np.sqrt(R/np.maximum(r,1e-9)),vmax)
    v=np.where(r<core*R,vmax*r/(core*R),v)
    x=np.clip((r/R-t0)/(t1-t0),0,1)
    return v*(0.5+0.5*np.cos(np.pi*x))
def absorb(r,R,t1=2.5,L=6.0,g=None):
    """soft absorber, from t1*R out to L*R, rubs on pi (there is no lean there)"""
    g=(6.0/R) if g is None else g
    x=np.clip((np.asarray(r,float)/R-t1)/(L-t1),0,1)
    return g*x**2
def quad(R,m,L=6.0,vmax=1.5,core=0.3,off=0.5,t0=1.5,t1=2.5,flat=None,g=None):
    """one quarter of the square grid with the middle at the middle of a square; phi(turned by 90 deg) = i^m phi"""
    n=int(round(L*R)); a=np.arange(n)+0.5
    X,Y=np.meshgrid(a,a,indexing='ij'); idx=np.arange(n*n).reshape(n,n)
    ph=1j**m
    I=[];J=[];Wd=[];Vl=[];C=[]  # links i->j with phase: phi_j_true = C*phi[J]
    def add(i,j,c,xm,ym,ex,ey):
        r=np.hypot(xm,ym); v=(lean(r,R,vmax,core,t0,t1) if flat is None else flat(r))*(xm*ex+ym*ey)/np.maximum(r,1e-12)
        I.append(i.ravel());J.append(j.ravel());C.append(np.full(i.size,c));Vl.append(v.ravel())
    add(idx[:-1,:],idx[1:,:],1.0,X[:-1,:]+0.5,Y[:-1,:],1,0)
    add(idx[:,:-1],idx[:,1:],1.0,X[:,:-1],Y[:,:-1]+0.5,0,1)
    # links over the axis x=0: from (1/2,y) to (-1/2,y): true phi(-1/2,y) = i^m phi(y,1/2)
    add(idx[0,:],idx[:,0],ph,0*Y[0,:],Y[0,:],-1,0)
    I=np.concatenate(I);J=np.concatenate(J);C=np.concatenate(C);v=np.concatenate(Vl); nl=len(I); nn=n*n
    l=np.arange(nl)
    # G phi = d on links; A pi = mean pi on links
    G=sp.csr_matrix((np.concatenate([-np.ones(nl),C]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,nn))
    A=sp.csr_matrix((0.5*np.concatenate([np.ones(nl),C]),(np.concatenate([l,l]),np.concatenate([I,J]))),shape=(nl,nn))
    # energy = pi*pi/2 + d*d/2 + v Re(d* A pi)
    V=(A.conj().T@sp.diags(v)@G).tocsr(); Lp=-(G.conj().T@G).tocsr(); gam=absorb(np.hypot(X,Y).ravel(),R,t1,L,g)
    if m%2==0: V=V.real.tocsr(); Lp=Lp.real.tocsr()
    return V,Lp,gam,np.hypot(X,Y).ravel()
def ring(R,m,L=6.0,vmax=1.5,core=0.3,t0=1.5,t1=2.5,dim=2,flat=None,g=None):
    """rings (dim=2) or shells (dim=3), one part wide; m = waves round the ring (dim=3: l)"""
    n=int(round(L*R)); r=np.arange(n)+0.5; rm=np.arange(1,n)*1.0; p=dim-1
    w=r**p; wl=rm**p; cen=(m*m if dim==2 else m*(m+1))
    v=(lean(rm,R,vmax,core,t0,t1) if flat is None else flat(rm))
    l=np.arange(n-1)
    G=sp.csr_matrix((np.concatenate([-np.ones(n-1),np.ones(n-1)]),(np.concatenate([l,l]),np.concatenate([l,l+1]))),shape=(n-1,n))
    A=abs(G)*0.5
    # energy = sum w pi^2/2 + w cen phi^2/(2 r^2) + sum wl [d^2/2 + v d mean(pi)], momentum of phi is w*pi
    W=sp.diags(1/w)
    V=(W@A.T@sp.diags(wl*v)@G).tocsr()                   # phidot = pi + V phi
    Lp=(-(W@G.T@sp.diags(wl)@G)-sp.diags(cen/r**2)).tocsr()
    Vt=(W@G.T@sp.diags(wl*v)@A).tocsr()                  # pidot = Lp phi - Vt pi
    return V,Lp,absorb(r,R,t1,L,g),r,Vt
def dense(V,Lp,gam,Vt=None):
    V=V.toarray(); Lp=Lp.toarray(); Vt=V.conj().T if Vt is None else Vt.toarray(); n=len(gam)
    M=np.block([[V,np.eye(n)],[Lp,-Vt-np.diag(gam)]]); return M
def near(V,Lp,gam,sigma,k=20,Vt=None,vecs=False,tol=1e-9):
    n=len(gam); Vt=V.conj().T.tocsr() if Vt is None else Vt; E=sp.identity(n,format='csr')
    B=(Vt+sp.diags(gam)+sigma*E).tocsr(); Vs=(V-sigma*E).tocsr()
    Q=(Lp+B@Vs).tocsc().astype(complex); lu=sla.splu(Q,permc_spec='COLAMD')
    def f(x):
        a=x[:n]; b=x[n:]; ph=lu.solve(b+B@a); return np.concatenate([ph,a-Vs@ph])
    op=sla.LinearOperator((2*n,2*n),matvec=f,dtype=complex)
    out=sla.eigs(op,k=k,which='LM',tol=tol,return_eigenvectors=vecs,ncv=min(max(2*k+10,40),2*n-2))
    if vecs: mu,U=out; return sigma+1/mu,U
    return sigma+1/out
