# own check: do uneven SECOND neighbors alone (six pairs, each with its own spin direction) take the first-order skew out? whole 4x4 rule, numeric
import numpy as np, itertools as it
P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
D=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4.; X=2*np.pi*np.eye(3); pr=list(it.combinations(range(4),2)); sg=np.array([[np.sin(x@d) for d in D] for x in X]).round(12)
base=np.array([np.cross(D[p],-D[q]) for p,q in pr])
def H(k,t,L):
    f=sum(tp*np.exp(1j*k@d) for tp,d in zip(t,D)); g=sum(2*np.sin(k@(D[p]-D[q]))*L[i] for i,(p,q) in enumerate(pr))
    G=sum(g[i]*P[i] for i in range(3)); return np.block([[G,f*np.eye(2)],[np.conj(f)*np.eye(2),-G]])
def E2(k,t,L): 
    w=np.linalg.eigvalsh(H(k,t,L)); return w[2]**2
def M(x,t,L,h=2e-3):
    e=np.eye(3)*h; A=np.zeros((3,3))
    for i in range(3):
        for j in range(3): A[i,j]=(E2(x+e[i]+e[j],t,L)-E2(x+e[i]-e[j],t,L)-E2(x-e[i]+e[j],t,L)+E2(x-e[i]-e[j],t,L))/(8*h*h)
    return A
def res(y,t): L=y.reshape(6,3); return np.concatenate([(M(x,t,L)-np.eye(3)*s0)[np.triu_indices(3)] for x in X])
t0=np.ones(4); 
# even rule: scale L so that along = across
from scipy.optimize import brentq,least_squares
s0=0
def ani(l): A=M(X[0],t0,l*base); return A[0,0]-A[1,1]
l=brentq(ani,.1,20); s0=M(X[0],t0,l*base)[0,0]; print('ratio of hops',l,'pace^2',s0)
for sc in (1e-2,3e-3,1e-3):
    m=sc*np.array([.1,.4,1.]); t=t0+np.linalg.pinv(sg)@m
    a=abs(res(l*base.ravel(),t)).max()
    r=least_squares(res,l*base.ravel(),args=(t,),xtol=1e-15,ftol=1e-15,gtol=1e-15)
    print('weights',m,'skew before %.1e after second neighbors alone %.1e, hops moved %.1e; levels at X %s'%(a/s0,abs(r.fun).max()/s0,abs(r.x-l*base.ravel()).max()/l,[np.sqrt(E2(x,t,r.x.reshape(6,3))).round(9) for x in X]))
