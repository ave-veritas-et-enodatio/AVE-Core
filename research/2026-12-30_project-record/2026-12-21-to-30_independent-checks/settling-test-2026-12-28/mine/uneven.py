"""Own small sum. One Kelvin voxel, repeated without end (bcc, box held, room of all voxels alike by symmetry). Corners and one middle point of each wall are free.
Cost: film on the walls' true area, strength T for each wall. Walls that look along z (square) pull d harder. What does the port sum eps = sum C l x l / V do, C = A/l,
with A the true area or the area seen along the span? Nothing stepped in time."""
import os
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, itertools
from scipy.optimize import minimize
from scipy.spatial import Voronoi
a=2**(1/3); prim=np.array([[-.5,.5,.5],[.5,-.5,.5],[.5,.5,-.5]])*a
P=np.array([np.array(n)@prim for n in itertools.product(range(-3,4),repeat=3)])
c0=np.argmin((P**2).sum(1)); V=Voronoi(P)
faces=[]
for (i,j),r in zip(V.ridge_points,V.ridge_vertices):
    if c0 in (i,j):
        o=j if i==c0 else i; faces.append((P[o],V.vertices[r]))
# keep one of each pair +-l
F=[]
for l,v in faces:
    if not any(np.allclose(l,-m) for m,_ in F): F.append((l,v))
print(len(F),'walls a voxel')
inv=np.linalg.inv(prim)
base=[]; 
def idx(x):
    f=x@inv
    for k,b in enumerate(base):
        d=f-b
        if np.allclose(d,np.round(d),atol=1e-6): return k,np.round(d)
    base.append(f); return len(base)-1,np.zeros(3)
W=[]
for l,v in F:
    ids=[idx(x) for x in v]
    # order given by scipy is cyclic
    W.append((l,ids))
nb=len(base); x0=np.concatenate([(np.array(base)@prim).ravel(),np.array([v.mean(0) for _,v in F]).ravel()])
print(nb,'corners a voxel')
def geo(x):
    b=x[:3*nb].reshape(-1,3); m=x[3*nb:].reshape(-1,3); A=[];S=[]
    for w,(l,ids) in enumerate(W):
        q=np.array([b[k]+s@prim for k,s in ids]); r=np.roll(q,-1,0); t=np.cross(q-m[w],r-m[w])/2
        s=t.sum(0); sg=np.sign(s@l); A.append(np.linalg.norm(t,axis=1).sum()); S.append(sg*s)
    return np.array(A),np.array(S)
Ls=np.array([l for l,_ in W]); ln=np.linalg.norm(Ls,axis=1); n=Ls/ln[:,None]
def eps(x,true):
    A,S=geo(x); a_=A if true else (S*n).sum(1)
    return np.einsum('i,ij,ik->jk',a_*ln,n,n)
A,S=geo(x0); print('walls',np.round(A,4),'eps0',np.diag(eps(x0,True)),'identity',np.abs(S.T@Ls-np.eye(3)).max())
kind=np.array([abs(l[2])/np.linalg.norm(l)>.99 for l in Ls]); print('z walls',kind.sum())
def rest(T,x):
    f=lambda x:(T*geo(x)[0]).sum()
    def g(x,h=1e-5):
        r=np.zeros_like(x)
        for i in range(len(x)):
            e=np.zeros_like(x);e[i]=h; r[i]=(f(x+e)-f(x-e))/(2*h)
        return r
    r=minimize(f,x,jac=g,method='BFGS',options=dict(gtol=1e-9,maxiter=400)); return r.x,r.fun,np.abs(g(r.x)).max()
xs,e,gm=rest(np.ones(7),x0); print('even film: area a voxel flat',A.sum(),'settled',e,gm)
for t in (True,False): print(' eps',t,np.round(eps(xs,t),7).tolist())
for name,h in (('z squares',lambda n:np.abs(n[:,2])>.99),('all walls by nz^2',None)):
    for d in (.01,-.01,.05):
        T=1+d*(h(n).astype(float) if h else n[:,2]**2)
        y,e,gm=rest(T,xs)
        for t in (True,False):
            E=eps(y,t)-eps(xs,t); print(name,'pull %+.2f'%d,'true area' if t else 'seen area','change of eps x,y,z in per cent',np.round(100*np.diag(E),4),'off',np.abs(E-np.diag(np.diag(E))).max().round(9),'g',gm)
        A,S=geo(y); print('   tilt deg',np.round(np.degrees(np.arccos(np.clip((S*n).sum(1)/np.linalg.norm(S,axis=1),-1,1))),3),'identity',np.abs(S.T@Ls-np.eye(3)).max())
