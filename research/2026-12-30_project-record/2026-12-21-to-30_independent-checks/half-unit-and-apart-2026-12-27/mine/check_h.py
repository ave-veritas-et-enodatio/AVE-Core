"""List H, own checks. (a) S = 3/2 on Kelvin's ordered net: a pull a S.n + b (S.n)^3 on the seams, ends that exclude: one speed? (b) sharing ends, pull along the seam: from what weight on is rest the lowest state? (c) S = 0 with signs round the walls"""
import sys, itertools, numpy as np
T="/home/user/audit41/tree/research/2026-12-23_spherical-voxel-working-scripts/"
sys.path+=[T+"handoff",T+"corners"]
from co_uneven import skewed, LONG
from co_sorts import spin, cell
net,(step,pair,price),length=skewed(0,"area"); n=np.array(net.way,float); n/=np.linalg.norm(n,axis=1)[:,None]; a,b=np.array(net.seams).T; N=net.n
def mats(k,f,S,extra=0.):
    s,_=spin(S); d=len(s[0]); ph=np.exp(1j*(n*length[:,None])@k); A=np.kron(np.diag(price+extra),np.eye(d)).astype(complex); K=np.zeros((N*d,N*d),complex)
    for e in range(len(a)):
        F=f(np.einsum('x,xij->ij',n[e],s)); i,j=a[e]*d,b[e]*d
        A[i:i+d,j:j+d]-=step[e]*ph[e]*np.eye(d); A[j:j+d,i:i+d]-=step[e]*np.conj(ph[e])*np.eye(d)
        K[i:i+d,j:j+d]+=pair[e]*ph[e]*F; K[j:j+d,i:i+d]-=pair[e]*np.conj(ph[e])*F
    return A,K
def excl(k,f,S,x=0): A,K=mats(k,f,S,x); return np.sort(np.linalg.svd(A+K,compute_uv=False))      # K antihermitean, one hand; the other is A-K, same levels
rng=np.random.default_rng(1)
print("a) S=3/2, long waves of 1e-3, speeds over the fastest, five directions")
for name,f in (("S.n",lambda x:x/1.5),("7/3 S.n - 4/3 (S.n)^3",lambda x:7/3*x-4/3*x@x@x)):
    for u in ((1,0,0),(1,1,0),(1,1,1),(.36,.48,.8)):
        u=np.array(u,float);u/=np.linalg.norm(u); w=excl(1e-3*u,f,1.5)[:4]/1e-3; print("  ",name,np.round(u,2),np.round(w,4))
best=None
from scipy.optimize import minimize_scalar
us=rng.normal(size=(6,3)); us/=np.linalg.norm(us,axis=1)[:,None]
def spread(q): w=np.array([excl(1e-3*u,lambda x:x+q*x@x@x,1.5)[:4] for u in us]); return w.std()/w.mean()
qs=np.linspace(-3,3,121); v=[spread(q) for q in qs]; i=int(np.argmin(v)); r=minimize_scalar(spread,bounds=(qs[max(i-1,0)],qs[min(i+1,120)]),method='bounded',options=dict(xatol=1e-9)); print("   best pull S.n + q (S.n)^3: q = %.5f, spread of the four speeds over six directions %.1e of their mean"%(r.x,r.fun))
others=[(round(q,2),round(x,3)) for q,x,l,h in zip(qs[1:-1],v[1:-1],v[:-2],v[2:]) if x<l and x<h]; print("   all minima",others)
print("b) sharing ends, pull along the seam: price above the steps x; lowest level over a grid of waves against the level at rest")
def share(k,S,x):
    A,K=mats(k,lambda y:y/S,S,x); w=np.linalg.eigvals(np.block([[A,K],[K,-A]]) if False else np.block([[A,K],[-K.conj().T,-A]])); return np.sort(abs(w.real))[0],abs(w.imag).max()
G=cell(length); grid=[np.array(u)@G/8 for u in itertools.product(range(8),repeat=3)]; rays=[t*np.array(u)/np.linalg.norm(u) for u in ((1,0,0),(1,1,0),(1,1,1)) for t in np.linspace(.05,1.5,12)]
for S in (.5,1.,1.5):
    for x in (1.05 if S<1.5 else .8,1.4,1.8,1.85,1.9,1.95,2.0):
        rest=share(np.zeros(3),S,x)[0]; q=[share(k,S,x) for k in grid+rays]; print("   S=%g x=%.2f at rest %.4f, lowest of all waves %.4f, largest unreal %.0e"%(S,x,rest,min(z[0] for z in q),max(z[1] for z in q)),flush=True)
