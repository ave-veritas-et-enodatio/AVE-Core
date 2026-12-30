"""T and y both on, box of four corners, bodies free to be plain (whole gear) or right (half gear) at every corner; a right one costs J. T mixes the two sorts."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/user/audit35/mine')
import numpy as np, time; from nk import PK,ports; from scipy.sparse.linalg import LinearOperator,eigsh
J=float(sys.argv[1]); b=PK(*ports(2,(0,0,1,1)),mx=4); b.sorts(range(16)); t0=time.time()
par=np.zeros(len(b.occ),int)
for c in range(b.NC): par|=(np.array([bin(int(o)>>(4*c)&15).count('1')&1 for o in b.occ])<<c)
pc=np.array([[bin(int(z)).count('1') for z in r] for r in b.lit]); L=pc[par][:,:,None]*np.ones((1,1,16)); right=np.array([bin(h).count('1') for h in b.hs]); print('J',J,'states',b.dim,'a corner right costs J',flush=True)
def e(T,y,v0=None):
    A=b.op(T,3.); d=y*L+J*right[None,None,:]; w,v=eigsh(LinearOperator(A.shape,matvec=lambda v:A@v+(d*v.reshape(b.shape)).ravel(),dtype=complex),k=2,which='SA',tol=1e-6,v0=v0,ncv=16); o=np.argsort(w); v=v[:,o[0]]; p=abs(v.reshape(b.shape))**2
    return w[o],v,(p*L).sum()/8,(p.sum((0,1))*right).sum()/4
v=None
for T,y in ((0,0),(.05,0),(.1,0),(.2,0),(.4,0),(.6,0),(.8,0),(0,.05),(0,.1),(0,.15),(.1,.05),(.2,.05),(.4,.05),(.1,.1),(.2,.1),(.4,.1)):
    w,v,l,r=e(T,y,v); print('T %.2f y %.2f level %.4f next +%.4f share of lit seams %.3f, corners right %.3f | %d s'%(T,y,w[0],w[1]-w[0],l,r,time.time()-t0),flush=True)
