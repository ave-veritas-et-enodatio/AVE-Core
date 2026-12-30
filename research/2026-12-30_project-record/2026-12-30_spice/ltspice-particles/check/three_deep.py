"""Sheet 16c in three directions, by sums, without a circuit: does the string's pull hang on the voxel's size?
The cross-section of an endless string: one unit of flux through the voxels of a slab, slip parts on all seams that run round the slab's walls. The wall's farads per
cubic meter and the depth (0.175 fm) are kept while the voxel shrinks. Each halving adds some 250 MeV a femtometer: a logarithm, so the string's core needs a thickness of its own."""
import numpy as np, scipy.sparse as sp
from scipy.optimize import minimize
def pull(a,lam=.1747,C0=1.32e-3,a0=.2,half=1.3):
    n=int(round(2*half/a))|1; C=C0*a/a0; k=2*(np.cosh(a/lam)-1); Vc=k/(2*np.pi*C)
    r,c,v=[],[],[]; e=0
    for i in range(n):
        for j in range(n):
            if i+1<n: r+=[i*n+j,(i+1)*n+j]; c+=[e,e]; v+=[-1.,1.]; e+=1
            if j+1<n: r+=[i*n+j,i*n+j+1]; c+=[e,e]; v+=[-1.,1.]; e+=1
    B=sp.csr_matrix((v,(r,c)),shape=(n*n,e)); Q0=np.zeros(n*n); Q0[(n//2)*n+n//2]=1.
    f=lambda s:((lambda Q:((Q*Q).sum()/2/C+Vc/2/np.pi*(1-np.cos(2*np.pi*s)).sum(),B.T@Q/C+Vc*np.sin(2*np.pi*s)))(Q0+B@s))
    s=np.zeros(e)
    for _ in range(3): R=minimize(f,s,jac=True,method='L-BFGS-B',options=dict(maxiter=40000,maxfun=80000,ftol=1e-16,gtol=1e-9,maxcor=30)); s=R.x
    return R.fun/a,n
for a in(.2,.1,.05,.025): print('voxel %.3f fm: pull %.0f MeV a femtometer (net %d wide)'%((a,)+pull(a)),flush=True)
