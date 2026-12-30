"""As uneven2.py, film alone, but each bit of wall pulls by the way it itself looks: cost = area * (1 + d nz^2), nz of that bit. Box held, then box free at the same room."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('uneven2.py').read().split("E,K,A,t=mats(x0); print")[0])
def cost(x,M,d):
    pr=prim@M; b=x[:3*nb].reshape(-1,3); m=x[3*nb:].reshape(-1,3); c=0
    for w,(l,ids) in enumerate(W):
        q=np.array([b[k]+s@pr for k,s in ids]); r=np.roll(q,-1,0); t=np.cross(q-m[w],r-m[w])/2; a_=np.linalg.norm(t,axis=1); c+=(a_*(1+d*(t[:,2]/a_)**2)).sum()
    return c
def go(M,d,x):
    f=lambda x:cost(x,M,d)
    def g(x,h=1e-5):
        r=np.zeros_like(x)
        for i in range(len(x)):
            e=np.zeros_like(x);e[i]=h; r[i]=(f(x+e)-f(x-e))/(2*h)
        return r
    r=minimize(f,x,jac=g,method='BFGS',options=dict(gtol=1e-8,maxiter=300)); return r.x,r.fun
def start(M): return np.concatenate([(x0[:3*nb].reshape(-1,3)@M).ravel(),(x0[3*nb:].reshape(-1,3)@M).ravel()])
def B(s): return np.diag([s**-.5,s**-.5,s])
from scipy.optimize import minimize_scalar
def say(name,x,M):
    E,K,A,t=mats(x,M); mu=np.linalg.inv(K); e=E[False]
    print(name,'tilt',t.round(3).max(),'eps-1 %',np.round(100*(np.diag(e)-1),3),'mu-1 %',np.round(100*(np.diag(mu)-1),3),'pace z %',np.round(100*(pace(e,K,[0,0,1])-1),3),'pace x %',np.round(100*(pace(e,K,[1,0,0])-1),3),
     '\n    ohms: along z %.4f %%; along x with E on z %+.3f %%, with E on y %+.3f %%'%(100*(np.sqrt(mu[0,0]/e[1,1])-1),100*(np.sqrt(mu[1,1]/e[2,2])-1),100*(np.sqrt(mu[2,2]/e[1,1])-1)))
for d in (.01,):
    M=np.eye(3); x,_=go(M,d,start(M)); say('box held, by the way each bit looks, %+.2f:'%d,x,M)
    r=minimize_scalar(lambda s:go(B(s),d,start(B(s)))[1],bounds=(.98,1.02),method='bounded',options=dict(xatol=1e-6)); s=r.x; M=B(s); x,_=go(M,d,start(M)); print('box free: stretch z %.3f %%'%(100*(s-1))); say('box free,',x,M)
# tied by name to the square z walls
nzz=(np.abs(n[:,2])>.99).astype(float)
def go2(T,M): return settle(T,M,start(M))
T=1+.01*nzz; M=np.eye(3); say('box held, square z walls by name:',go2(T,M),M)
r=minimize_scalar(lambda s:(T*mats(go2(T,B(s)),B(s))[2]).sum(),bounds=(.97,1.03),method='bounded',options=dict(xatol=1e-6)); M=B(r.x); print('box free by name: stretch z %.3f %%'%(100*(r.x-1))); say('box free by name,',go2(T,M),M)
