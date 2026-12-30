from onek import *
from scipy.optimize import minimize
np.set_printoptions(precision=3,suppress=True,linewidth=170)
N,S,t,C=five(False)
p=PK(N,S,t,carr=C,quarter=True,mx=2)
for tp in (.75,-.75): print("old program, five, 2 ends, tp",tp,"all right",p.sorts([31]).low(0,3.,tp=tp)[0],flush=True)
b=OneK(N,S,t,carr=C,quarter=True,mx=2,x=3.,tp=.75); NC,NS=5,10; rng=np.random.default_rng(3); tree={0,1,2,3}; nt=[e for e in range(NS) if e not in tree]
def cls(m): s=np.ones(NS); s[[nt[z] for z in range(6) if m>>z&1]]=-1; return s
def descend(q,r,it=500):
    st={'v':None}
    def fun(y):
        y=y.reshape(NC,4,4); nn=np.linalg.norm(y,axis=-1,keepdims=True); q=y/nn; w,v=b.low(q,r,v0=st['v'],tol=1e-10); st['v']=v[:,0]; g=b.pull(q,r,v[:,0]); g=(g-(g*q).sum(-1,keepdims=True)*q)/nn; return w[0],g.ravel()
    z=minimize(fun,q.ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=it,ftol=1e-13,gtol=1e-7)); y=z.x.reshape(NC,4,4); return z.fun,y/np.linalg.norm(y,axis=-1,keepdims=True),z.nit
q=np.zeros((NC,4,4)); q[...,0]=1; q+=.05*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True); l=[b.low(q,cls(m),tol=1e-4)[0][0] for m in range(64)]; m=int(np.argmin(l)); e,q1,n=descend(q,cls(m)); print("first end %.7f"%e,"class",m); print(np.array([c@c.T for c in q1]))
v=b.low(q1,cls(m))[1][:,0]; print("pulls a port",np.round(np.linalg.norm(b.pull(q1,cls(m),v),axis=-1),3))
for k in (.02,.1,.3,.6,1.):
    out=[]
    for z in range(3): q2=q1+k*rng.normal(size=q1.shape); q2/=np.linalg.norm(q2,axis=-1,keepdims=True); e2,q3,n=descend(q2,cls(m)); out.append("%.7f(%.2f)"%(e2,max(np.abs(c@c.T-np.eye(4)).max() for c in q3)))
    print("kick",k,out,flush=True)
fr=np.zeros((NC,4,4)); fr[...,0]=.5; fr[...,1:]=np.sqrt(.75)*np.array(t); L=[b.low(fr,cls(m),tol=1e-8)[0][0] for m in range(64)]; m0=int(np.argmin(L)); print("right angles best %.7f"%L[m0],'worst %.7f'%max(L)); e4,q4,n=descend(fr,cls(m0)); print("follow from right angles %.7f"%e4)
for z in range(3): q2=fr+.3*rng.normal(size=fr.shape); q2/=np.linalg.norm(q2,axis=-1,keepdims=True); e2,q3,n=descend(q2,cls(m0)); print("  kicked .3 from right angles: %.7f, product %.3f"%(e2,max(np.abs(c@c.T-np.eye(4)).max() for c in q3)),flush=True)
