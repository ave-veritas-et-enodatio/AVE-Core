"""What a HELD charge costs on an uneven foam, with matrices. An electron is not held, so this alone does not rescue the foam.
1. Trim the walls: can every voxel hold a whole charge at the same price while light stays alike in every direction?
2. Smear the charge over many voxels: how fast does the difference between places go away?"""
import numpy as np, sys, time
from uneven import foam
def setup(n,seed):
    F=foam(n,seed); W=[(i,j,np.array(v),C) for i,j,R,v,C in F['links']]; return F,W
def G_of(n,W,c):
    K=np.zeros((n,n))
    for (i,j,v,_),x in zip(W,c):
        if i!=j: K[i,i]+=x; K[j,j]+=x; K[i,j]-=x; K[j,i]-=x
    return np.linalg.pinv(K)
def trim(n,seed):
    F,W=setup(n,seed); c0=np.array([w[3] for w in W]); c=c0.copy(); V=F['vol']; m=len(W)
    A=np.zeros((3*n+6,m)); k=0
    for l,(i,j,v,_) in enumerate(W):
        if i!=j: A[3*i:3*i+3,l]+=v; A[3*j:3*j+3,l]-=v
        A[3*n:,l]=[v[0]*v[0]/V,v[1]*v[1]/V,v[2]*v[2]/V,v[0]*v[1]/V,v[1]*v[2]/V,v[0]*v[2]/V]
    b=np.r_[np.zeros(3*n),1,1,1,0,0,0]; d0=np.diag(G_of(n,W,c0)); 
    for it in range(120):
        G=G_of(n,W,c); d=np.diag(G); J=np.zeros((n,m))
        for l,(i,j,v,_) in enumerate(W):
            if i!=j: J[:,l]=-(G[:,i]-G[:,j])**2
        J-=J.mean(0); r=np.r_[A@c-b,d-d.mean()]; M=np.vstack([A,J])
        if abs(r).max()<1e-13: break
        dl=-np.linalg.lstsq(M*c,r,rcond=1e-13)[0]; t=min(1.,1.5/abs(dl).max()); c=c*np.exp(t*dl)      # each wall by a factor, so none goes under nought
    return dict(walls=m,conditions=4*n+6,before=(d0.min(),d0.max()),spread_after=float(abs(d-d.mean()).max()/d.mean()),misfit=float(abs(r).max()),steps=it,change=(float((c/c0).min()),float(np.median(abs(c/c0-1))),float((c/c0).max())),smallest=float(c.min()))
def smear(n,seed):
    F,W=setup(n,seed); G=G_of(n,W,[w[3] for w in W]); B=F['vol']**(1/3); rng=np.random.default_rng(1)
    P=np.zeros((n,3)); seen={0}; todo=[0]                      # places of the voxels, walked along the walls
    nb={}
    for i,j,v,_ in W: nb.setdefault(i,[]).append((j,v)); nb.setdefault(j,[]).append((i,-v))
    while todo:
        a=todo.pop()
        for q,v in nb[a]:
            if q not in seen: P[q]=P[a]+v; seen.add(q); todo.append(q)
    vol=np.zeros(n)
    for i,j,v,C in W: vol[i]+=C*(v@v)/6; vol[j]+=C*(v@v)/6                    # a voxel's volume out of its walls
    assert abs(vol.sum()/F['vol']-1)<1e-9
    P%=B; X=rng.random((400,3))*B; out=[]
    for s in(.5,.7,1.,1.4):
        E=[]
        for x in X:
            d=(P-x+B/2)%B-B/2; q=vol*np.exp(-(d**2).sum(1)/(2*s*s)); q/=q.sum(); E.append(q@G@q)
        E=np.array(E); out.append((s,(4*np.pi)**1.5*s**3,E.mean(),E.std()))
    d=np.diag(G); return (d.mean(),d.std()),out
if __name__=='__main__':
    t0=time.time()
    for n,s in((40,1),(60,1),(60,2),(60,3),(60,4),(100,1)): print(n,'voxels:',trim(n,s))
    a,o=smear(400,1); print('one voxel: mean %.4f, scatter %.4f'%a)
    for s,nv,m,sc in o: print('smeared, sigma %.1f widths (about %.0f voxels): mean %.4f, scatter from place to place %.6f'%(s,nv,m,sc))
    print('%.0f s'%(time.time()-t0))
