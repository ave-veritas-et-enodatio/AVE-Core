"""Where does the fastest growing level sit? cubes without symmetry."""
import sys, numpy as np, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
import cubelop as C
R=float(sys.argv[1]); seed=int(sys.argv[2]); k=int(sys.argv[3]); L=1.7
V,Lp,g=C.grid(R,seed); n=len(g); E=sp.identity(n,format='csr'); s=0.05/R
B=(V.T.tocsr()+sp.diags(g)+s*E).tocsr(); Vs=(V-s*E).tocsr(); lu=sla.splu((Lp+B@Vs).tocsc(),permc_spec='COLAMD')
def f(x):
    a=x[:n]; b=x[n:]; ph=lu.solve(b+B@a); return np.concatenate([ph,a-Vs@ph])
mu,U=sla.eigs(sla.LinearOperator((2*n,2*n),matvec=f,dtype=float),k=k,which='LM',tol=1e-7,ncv=2*k+20); z=s+1/mu
rng=np.random.default_rng(seed); q=np.linalg.qr(rng.normal(size=(3,3)))[0]; sc=np.exp(rng.uniform(-.12,.12,3)); sc/=sc.prod()**(1/3); mid=rng.uniform(-.5,.5,3)
N=int(round(2*L*R)); a=np.arange(N)-(N-1)/2; X=np.stack(np.meshgrid(a-mid[0],a-mid[1],a-mid[2],indexing='ij'),-1).reshape(-1,3); r=np.linalg.norm(X,axis=1); keep=r<L*R; X=X[keep]; r=r[keep]; re=np.linalg.norm((X@q)*sc,axis=1)
o=np.argsort(-z.real)
for i in o[:3]:
    p=abs(U[n:,i])**2; p/=p.sum(); h=np.histogram(re/R,bins=[0,.1,.2,.3,.4,.5,.6,.8,1,1.3,1.7],weights=p)[0]
    F=np.zeros((N,N,N),complex); F[keep.reshape(N,N,N)]=U[n:,i]; K=abs(np.fft.fftn(F))**2; K/=K.sum(); kk=np.fft.fftfreq(N)*2*np.pi; kr=np.sqrt(sum(x**2 for x in np.meshgrid(kk,kk,kk,indexing='ij'))); hk=np.histogram(kr,bins=[0,.25,.5,1,1.5,2,2.5,3,5.5],weights=K)[0]
    jp=np.argsort(-p)[:4]; dirs=X[jp]/r[jp][:,None]
    print('rate %.3f beat %.2f | share by radius (0,.1,.2,.3,.4,.5,.6,.8,1,1.3,1.7 R): %s | by count k (0,.25,.5,1,1.5,2,2.5,3,5.5): %s | top part holds %.3f at r=%.2fR dir %s'%(z[i].real*R,abs(z[i].imag)*R,' '.join('%.2f'%x for x in h),' '.join('%.2f'%x for x in hk),p.max(),r[jp[0]]/R,np.round(dirs[0],2)))
