"""T and y both on, four corners with all bodies right (gear 1/2; T by lit pattern) and five corners: where is the response strongest along a ray"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/user/audit35/mine')
import numpy as np; from nk import PK,ports,five; from scipy.sparse.linalg import LinearOperator,eigsh
kind=sys.argv[1]
if kind=='box': b=PK(*ports(2,(0,0,1,1)),mx=4); b.sorts([15])
else: N,S,t,C=five(False); b=PK(N,S,t,carr=C,quarter=True,mx=4); b.sorts([31])
par=np.zeros(len(b.occ),int)
for c in range(b.NC): par|=(np.array([bin(int(o)>>(4*c)&15).count('1')&1 for o in b.occ])<<c)
pc=np.array([[bin(int(z)).count('1') for z in r] for r in b.lit]); L=pc[par][:,:,None].astype(float); print(kind,'states',b.dim,'seams',b.NS,flush=True)
def e(T,y,v0=None):
    A=b.op(T,3.); w,v=eigsh(LinearOperator(A.shape,matvec=lambda v:A@v+(y*L*v.reshape(b.shape)).ravel(),dtype=complex),k=2,which='SA',tol=1e-8,v0=v0,ncv=24); o=np.argsort(w); return w[o],v[:,o[0]]
s=np.array([0,.05,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.2,1.4,1.7,2.])
for name,d in (('y alone',(0,1)),('T alone',(1,0)),('both, T : y = 2.3 : 1',(2.3,1)),('both, 1 : 1',(1,1))):
    E=[];v=None;l=[]
    for a in s*.35:
        w,v=e(a*d[0],a*d[1],v); E.append(w); l.append((float((abs(v.reshape(b.shape))**2*L).sum())/b.NS))
    E=np.array(E); print(name,'\n  strength (of y, or T alone)',np.round(s*.35,3),'\n  level above T=y=0',np.round(E[:,0]-E[0,0],4),'\n  share of lit seams',np.round(l,3),'\n  next level',np.round(E[:,1]-E[:,0],3),flush=True)
