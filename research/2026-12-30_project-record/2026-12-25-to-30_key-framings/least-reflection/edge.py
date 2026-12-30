# Walls and seams held one by one by a force that goes as 1/gap^(1+k). Own set-up on Kelvin's foam (box of m^3 cubic cells, walls alike or by area), from another side than chance sets: curvature of the total at the even state.
# Total(x,y) = hum(ln C = x, ln L = y) + sum f_w (e^(k x)-1)/k + sum f_s (e^(k y)-1)/k, f = the hum's own push at the even state (so the even state is at rest).
import numpy as np, sys, time
import one_gap2 as o
from one_gap2 import *
def EG(x,y,k):
    L=2.*np.exp(y); T=np.zeros((S,W),complex)
    for a in range(3): T[np.arange(S),R[:,a]]+=SG[:,a]*np.exp(1j*(SH[:,a]@k))/np.sqrt(L)/np.sqrt(c0[R[:,a]]*np.exp(x[R[:,a]]))
    U,s,V=np.linalg.svd(T,full_matrices=False); q=s>1e-7*s[0]; Y=np.real((U[:,q]@V[q]).conj()*T)
    return s.sum()/2,np.concatenate([-Y.sum(0),-Y.sum(1)])/4
m=o.m; d=4**(1/3)/speed(np.array((.02,.03,.01))); rng=np.random.default_rng(1)
ks=[np.array(q)*np.pi/m for q in ((.25,.25,.25),(.75,.25,.25),(.75,.75,.25),(.75,.75,.75))]; wt=np.array((1,3,3,1))/8
z=np.zeros(W+S); E0,f=[sum(w*np.asarray(e) for w,e in zip(wt,x)) for x in zip(*[EG(z[:W],z[W:],k) for k in ks])]
f=-f; print('hum a voxel',round(E0/n*d,3),'beats; push on walls, seams a voxel',np.round([f[:W].sum()/n*d,f[W:].sum()/n*d],3),'beats')
def Hv(v,h=2e-3): return sum(w*(EG(h*v[:W],h*v[W:],k)[1]-EG(-h*v[:W],-h*v[W:],k)[1])/2/h for w,k in zip(wt,ks))
# in units where each part's own push is one: lowest eigenvalue mu of F^(-1/2) Hess F^(-1/2); the total is held if mu + k > 0
F=np.sqrt(f)
v=rng.standard_normal(W+S); v/=np.linalg.norm(v); Q=[v]; al=[]; be=[]; t0=time.time()
for it in range(60):
    w=Hv(Q[-1]/F)/F; al.append(w@Q[-1])
    for q in Q: w-=(w@q)*q
    for q in Q: w-=(w@q)*q
    b=np.linalg.norm(w); ev,X=np.linalg.eigh(np.diag(al)+np.diag(be,1)+np.diag(be,-1)) if len(al)>1 else (np.array(al),np.eye(1))
    if b<1e-8 or time.time()-t0>85: break
    be.append(b); Q.append(w/b)
u=np.array(Q[:len(al)]).T@X[:,0]; print('steps',len(al),'lowest curvature over the push:',round(ev[0],5),'second',round(ev[1],5),'highest',round(ev[-1],4)); u=u/F
print('lowest pattern: walls',np.round([u[:W].mean(),u[:W].std()],4),'seams',np.round([u[W:].mean(),u[W:].std()],4),f'{time.time()-t0:.0f}s')
