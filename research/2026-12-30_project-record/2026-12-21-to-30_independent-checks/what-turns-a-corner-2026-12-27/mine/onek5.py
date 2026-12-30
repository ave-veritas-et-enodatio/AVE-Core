"""one kind alone on five corners, all joined (no two seams side by side): (a) level of 120 about the seams for every ring pattern, (b) L-BFGS from several starts, (c) all right-angled frames with the same rings the same?"""
from onek import *
from scipy.optimize import minimize
np.set_printoptions(precision=3,suppress=True,linewidth=170)
x=float(sys.argv[1]); mx=int(sys.argv[2]); n=int(sys.argv[3]); tp=float(sys.argv[4]); N,S,t,C=five(False); b=OneK(N,S,t,carr=C,quarter=True,mx=mx,x=x,tp=tp); NC,NS=5,10; rng=np.random.default_rng(3)
tree={0,1,2,3}; nt=[e for e in range(NS) if e not in tree]
def cls(m): s=np.ones(NS); s[[nt[z] for z in range(6) if m>>z&1]]=-1; return s
fr=np.zeros((NC,4,4)); fr[...,0]=.5; fr[...,1:]=np.sqrt(.75)*np.array(t); one=np.zeros((NC,4,4)); one[...,0]=1
def levels(q): return np.array([b.low(q,cls(m),tol=1e-4)[0][0] for m in range(64)])
L=levels(fr); print("five x",x,"mx",mx,"tp",tp,"dim",b.dim,"| 120 about the seams, all 64 ring patterns, sorted:",np.unique(np.round(np.sort(L),4)),flush=True)
L0=levels(one); print("no turn, sorted:",np.unique(np.round(np.sort(L0),4)),flush=True)
# another right-angled frame at each corner, same rings: must be the same up to the hand
def lot(): return np.array([np.linalg.qr(rng.normal(size=(4,4)))[0] for _ in range(NC)])
q=lot(); LL=levels(q); print("right angles by lot, sorted:",np.unique(np.round(np.sort(LL),4)),flush=True)
def descend(q,r,it=400):
    st={'v':None}
    def fun(y):
        y=y.reshape(NC,4,4); nn=np.linalg.norm(y,axis=-1,keepdims=True); q=y/nn; w,v=b.low(q,r,v0=st['v'],tol=1e-9); st['v']=v[:,0]; g=b.pull(q,r,v[:,0]); g=(g-(g*q).sum(-1,keepdims=True)*q)/nn; return w[0],g.ravel()
    z=minimize(fun,q.ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=it,ftol=1e-12,gtol=1e-6)); y=z.x.reshape(NC,4,4); return z.fun,y/np.linalg.norm(y,axis=-1,keepdims=True),z.nit,np.abs(z.jac).max()
for name,noise in (('nearly none',.05),('by lot',9)):
    for z in range(n):
        q=np.zeros((NC,4,4)); q[...,0]=1; q+=noise*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True); l=levels(q); m=l.argmin(); e,q1,nit,gm=descend(q,cls(m)); l2=levels(q1); m2=l2.argmin(); again=''
        if l2[m2]<e-1e-4: e3,q1,nit3,gm=descend(q1,cls(m2)); again=' -> rings changed, %.6f'%e3
        g=[np.abs(c@c.T-np.eye(4)).max() for c in q1]; w=b.low(q1,cls(m if not again else m2),k=2)[0]; print(name,"start %.5f end %.6f after %d (pull %.1e)%s; next +%.3f; largest product"%(l[m],e,nit,gm,again,w[1]-w[0]),np.round(g,2),flush=True)
