"""Exact levels below nought of a moving hole that's carried along inside by an even extra lean (rain time kept, no squeeze), in a closed box. Nothing is stepped in time.
K = (1/g) [ V.S + h ] + u (S_z - D_z):  S = how the lean's links take hold, h = light's own links, D = true momentum along the way (stencil).
Energy form a pi^2/2 + pi B phi + phi L phi/2;  number of waves with K < 0 = half the negative squares of L - B^T B/a (Sylvester), LDL^T by PARDISO."""
import sys, time, numpy as np, scipy.sparse as sp
from mov_count import negs
from ways import bend
def fit(fun,p,odd,kc=np.pi,wt=None):
    k=np.linspace(0,kc,1500); d=np.arange(1,p+1); M=np.sin(np.outer(k,d)) if odd else 1-np.cos(np.outer(k,d)); a,*_=np.linalg.lstsq(M,fun(k),rcond=None); return a,abs(M@a-fun(k))
def links(kind,p,L=2.2,k1=2.6):
    if kind=='near': return np.array([1.0]),np.array([2.0])                                   # S = sin k, h^2 = 2(1-cos k)
    k=np.linspace(0,np.pi,1500); S=lambda k:k*bend(k,k1); top=k1*np.sqrt(1+(k1/L)**2); hh=lambda k:np.where(k<k1,k*k*(1+(k/L)**2),top**2)
    s,es=fit(S,p,True); h,eh=fit(hh,p,False); lost=k<2.47
    print('  links reach %d parts: lean misses the momentum of a lost wave by at most %.1e, light\'s own beat^2 off by at most %.1e'%(p,es[lost].max(),eh[lost].max()),flush=True); return s,h
def lean(r,vmax,core=0.3,t0=1.05,t1=1.45):
    v=np.minimum(1/np.sqrt(np.maximum(r,1e-9)),vmax); v=np.where(r<core,vmax*r/core,v); x=np.clip((r-t0)/(t1-t0),0,1); return v*(0.5+0.5*np.cos(np.pi*x))
def build(W,u,kind,dim,off,p=8,pD=10,vmax=1.5,box=1.5,cache={}):
    n=2*int(np.ceil(box*W)); sh=(n,)*dim; N=n**dim; ax=np.arange(n)-(n-1)/2.; X=np.stack(np.meshgrid(*[ax-off[i] for i in range(dim)],indexing='ij'),-1).reshape(-1,dim)/W
    e=sp.identity(n,format='csr'); T=lambda d: sp.diags(np.ones(n-d),d,shape=(n,n),format='csr')
    def on(op,i):
        M=op if i==0 else e
        for j in range(1,dim): M=sp.kron(M,op if j==i else e,format='csr')
        return M
    if (kind,p) not in cache: cache[(kind,p)]=links(kind,p)
    s,h=cache[(kind,p)]
    if 'D' not in cache: cache['D']=fit(lambda k:k,pD,True,2.5); 
    dc=cache['D'][0]; Sop=sum(c*0.5*(T(d+1)-T(d+1).T) for d,c in enumerate(s)); Dop=sum(c*0.5*(T(d+1)-T(d+1).T) for d,c in enumerate(dc)); hop=sum(c*(e-0.5*(T(d+1)+T(d+1).T)) for d,c in enumerate(h))
    r=np.sqrt((X**2).sum(1)); V=-X/np.maximum(r,1e-12)[:,None]*lean(r,vmax)[:,None]; g=1/np.sqrt(1-u*u)
    B=sum(sp.diags(V[:,i]/g)@on(Sop,i) for i in range(dim))+u*(on(Sop,dim-1)-on(Dop,dim-1)); L=sum(on(hop,i) for i in range(dim))/g; M=(L-(B.T@B)*g).tocsr(); return 0.5*(M+M.T)
if __name__=='__main__':
    dim=int(sys.argv[1]); Ws=[float(x) for x in sys.argv[2].split(',')]; kind=sys.argv[3]; us=[float(x) for x in sys.argv[4].split(',')]; no=int(sys.argv[5]); p=int(sys.argv[6]) if len(sys.argv)>6 else 8
    for W in Ws:
        rng=np.random.default_rng(int(10*W)); offs=rng.uniform(-.5,.5,(no,dim)); base=None
        for u in us:
            t=time.time(); c=[negs(build(W,u,kind,dim,o,p))[1]/2 for o in offs]; base=np.mean(c) if base is None else base
            print('%s, %s, %g parts, pace %.2f: levels below nought %s  mean %.2f  change %+.2f  (%.0fs)'%({2:'plane',3:'space'}[dim],kind,W,u,' '.join('%.1f'%x for x in c),np.mean(c),np.mean(c)-base,time.time()-t),flush=True)
