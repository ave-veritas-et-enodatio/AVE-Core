"""Swap in a flat sheet: half the squares R1, half R2, thrown by chance. And the same in a block."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def conduct(shape,g1,g2,rng):
    L=shape[0]; n=int(np.prod(shape)); idx=np.arange(n).reshape(shape)
    # drive along axis 0 between two plates; other axes wrap round
    rows=[];cols=[];vals=[];b=np.zeros(n);G=0
    gin=rng.choice([g1,g2],size=shape[1:]); gout=rng.choice([g1,g2],size=shape[1:])
    D=np.zeros(n)
    D[idx[0].ravel()]+=2*gin.ravel(); b[idx[0].ravel()]+=2*gin.ravel()      # half bonds to the plates
    D[idx[-1].ravel()]+=2*gout.ravel()
    for ax in range(len(shape)):
        if ax==0: a=idx[:-1].ravel(); c=idx[1:].ravel()
        else: a=idx.ravel(); c=np.roll(idx,-1,axis=ax).ravel()
        g=rng.choice([g1,g2],size=a.size)
        rows+= [a,c]; cols+=[c,a]; vals+=[-g,-g]; np.add.at(D,a,g); np.add.at(D,c,g)
    A=sp.csr_matrix((np.concatenate(vals+[D]),(np.concatenate(rows+[np.arange(n)]),np.concatenate(cols+[np.arange(n)]))),shape=(n,n))
    if len(shape)==2: v=sl.spsolve(A.tocsc(),b)
    else:
        M=sp.diags(1/D); v,info=sl.cg(A,b,rtol=1e-9,M=M,maxiter=4000); assert info==0
    I=(2*gin.ravel()*(1-v[idx[0].ravel()])).sum()
    area=np.prod(shape[1:]); return I*L/area
rng=np.random.default_rng(5)
for r in (4.,25.,100.):
    s=[conduct((160,160),1.,r,rng) for _ in range(24)]
    ge=np.exp(np.mean(np.log(s))); err=np.std(np.log(s))/np.sqrt(len(s))
    b=[conduct((26,26,26),1.,r,rng) for _ in range(6)]
    be=np.exp(np.mean(np.log(b))); berr=np.std(np.log(b))/np.sqrt(len(b))
    print(f"parts 1 and {r:.0f}: sheet {ge:.3f} +- {ge*err:.3f}  (root of the product {np.sqrt(r):.3f}, {abs(np.log(ge/np.sqrt(r)))/err:.1f} sigma)   block {be:.3f} +- {be*berr:.3f} ({abs(np.log(be/np.sqrt(r)))/berr:.0f} sigma off)")
