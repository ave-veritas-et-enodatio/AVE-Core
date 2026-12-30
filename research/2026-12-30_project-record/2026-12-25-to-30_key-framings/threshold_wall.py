"""Does a wall with a threshold keep field lines bundled?  Energy per volume, D = field through the walls:
  plain capacitor  U = D^2/2
  forward drop     U = E0 D + D^2/2        (weak field blocked, E starts at E0)
  latch            U = B (if D>0) + D^2/2  (a fixed price to open, then a plain capacitor)
Units: charge 1, E0 = 1, eps = 1.  Two opposite charges a distance L apart, round about the axis.
Stream function psi(r,z): flux through the disc of radius r.  D = |grad psi|/(2 pi r).
Energy = int dr dz [ E0 |grad psi| + |grad psi|^2/(4 pi r) ],  psi(0,z)=1 between the charges, 0 outside.
Solved by reweighted least squares.  Reads: energy against L, and the radius that holds half the flux at mid-length."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, sys
def solve(L,E0,h,R,Zpad,it=60,eta=1e-4):
    nr=int(round(R/h)); nz=int(round((L/2+Zpad)/h))      # half space z>=0 by symmetry (dpsi/dz=0 at z=0)
    # nodes: r_i=i h (i=0..nr), z_j=j h (j=0..nz); psi=0 at r=R and z=zmax; psi(0,z)=1 for z<L/2 else 0
    N=(nr+1)*(nz+1); idx=lambda i,j:i*(nz+1)+j
    I,J=np.meshgrid(np.arange(nr+1),np.arange(nz+1),indexing='ij')
    fixed=np.zeros((nr+1,nz+1),bool); val=np.zeros((nr+1,nz+1))
    fixed[0,:]=True; val[0,:]=(np.arange(nz+1)*h<=L/2+1e-9)*1.0
    fixed[-1,:]=True; fixed[:,-1]=True
    # cell-centred gradients
    ci,cj=np.meshgrid(np.arange(nr),np.arange(nz),indexing='ij'); ci=ci.ravel(); cj=cj.ravel(); M=len(ci)
    a=idx(ci,cj); b=idx(ci+1,cj); c=idx(ci,cj+1); d=idx(ci+1,cj+1); rows=np.arange(M); o=np.ones(M)/(2*h)
    Gr=sp.csr_matrix((np.r_[-o,o,-o,o],(np.r_[rows]*1 if False else np.r_[rows,rows,rows,rows],np.r_[a,b,c,d])),(M,N))
    Gz=sp.csr_matrix((np.r_[-o,-o,o,o],(np.r_[rows,rows,rows,rows],np.r_[a,b,c,d])),(M,N))
    r=(ci+0.5)*h
    free=~fixed.ravel(); x=val.ravel().copy()
    w=1/(2*np.pi*r)+E0/1.0
    for k in range(it):
        W=sp.diags(w*h*h)
        A=(Gr.T@W@Gr+Gz.T@W@Gz)
        # tiny hourglass control
        Aff=A[free][:,free]+1e-12*sp.eye(free.sum()); rhs=-A[free][:,~free]@x[~free]
        xn=sl.spsolve(Aff.tocsc(),rhs); dx=np.abs(xn-x[free]).max(); x[free]=xn
        g=np.sqrt((Gr@x)**2+(Gz@x)**2+eta**2)
        w=1/(2*np.pi*r)+E0/g
        if dx<1e-6 and k>10: break
    g=np.sqrt((Gr@x)**2+(Gz@x)**2)
    E=2*np.sum((E0*g+g**2/(4*np.pi*r)))*h*h              # both halves
    psi=x.reshape(nr+1,nz+1)[:,0]
    rh=np.interp(-0.5,-psi,np.arange(nr+1)*h)
    return E,rh,k
if __name__=='__main__':
    h=0.1
    print('forward drop, E0=1:   L   energy   (energy at 2L - energy)/L   half-flux radius   radius/sqrt(L)')
    prev=None
    for L in (2,4,8,16,32):
        E,rh,k=solve(L,1.0,h if L<=8 else 0.2,max(4,2.2*np.sqrt(L)),3.0)
        print(f'{L:22.0f} {E:8.3f} {"" if prev is None else "%8.3f"%((E-prev[1])/(L-prev[0])):>10} {rh:14.3f} {rh/np.sqrt(L):14.3f}   ({k} rounds)')
        prev=(L,E)
    print('plain capacitor, E0=0')
    prev=None
    for L in (2,4,8,16):
        E,rh,k=solve(L,0.0,0.1 if L<=8 else 0.2,4*L,3*L)
        print(f'{L:22.0f} {E:8.3f} {"" if prev is None else "%8.3f"%((E-prev[1])/(L-prev[0])):>10} {rh:14.3f} {rh/L:14.3f}   ({k} rounds)')
        prev=(L,E)
    # latch: long tube of area A: B A + 1/(2A)  -> A = 1/sqrt(2B), pull = sqrt(2B)
    for B in (0.5,):
        A=np.linspace(0.2,5,20000); e=B*A+1/(2*A); i=e.argmin(); print('latch, B=0.5: best area %.3f (1/sqrt(2B)=%.3f), pull %.3f (sqrt(2B)=%.3f), the same at every length'%(A[i],1/np.sqrt(2*B),e[i],np.sqrt(2*B)))
