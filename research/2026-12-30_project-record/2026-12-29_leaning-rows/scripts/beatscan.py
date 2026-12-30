"""Does anything grow faster away from beat 0? Round holes in space (cubefast.py's class of 1 in 48), searched near several beats.
A complex shift, solved as a real system of twice the size (MKL PARDISO takes real numbers only)."""
import sys, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from pypardiso import PyPardisoSolver
from cubefast import sym48
def near_c(V,Lp,gam,s,k,tol=1e-6):
    n=len(gam); E=sp.identity(n,format='csr'); B=(V.T.tocsr()+sp.diags(gam)+s*E).tocsr(); Vs=(V-s*E).tocsr(); Q=(Lp+B@Vs).tocsr()
    M=sp.bmat([[Q.real,-Q.imag],[Q.imag,Q.real]],format='csr'); M.sort_indices(); so=PyPardisoSolver(mtype=11); so.factorize(M)
    def solve(b):
        y=so.solve(M,np.concatenate([b.real,b.imag])); return y[:n]+1j*y[n:]
    def f(x):
        a=x[:n]; b=x[n:]; ph=solve(b+B@a); return np.concatenate([ph,a-Vs@ph])
    mu=sla.eigs(sla.LinearOperator((2*n,2*n),matvec=f,dtype=complex),k=k,which='LM',tol=tol,return_eigenvectors=False,ncv=2*k+20); so.free_memory(everything=True); return s+1/mu
if __name__=='__main__':
    R=float(sys.argv[1]); v=float(sys.argv[2]); k=int(sys.argv[3]); xs=[float(x) for x in sys.argv[4].split(',')]; V,Lp,g=sym48(R,vmax=v)
    for x in xs:
        t=time.time(); s=(0.05+1j*x)/R; z=near_c(V,Lp,g,s,k); gr=sorted([w for w in z if w.real*R>1e-4],key=lambda w:-w.real)
        print('%g parts, largest lean %g, near beat %.2f c/R: %s | growing %d of %d found, from beat %.2f to %.2f  %.0fs'%(R,v,x,'  '.join('%.4f at %.2f'%(w.real*R,w.imag*R) for w in gr[:3]) or 'nothing grows',len(gr),len(z),z.imag.min()*R,z.imag.max()*R,time.time()-t),flush=True)
