"""Part 4: level of the flicker (one kind, free ends that exclude, all wall signs plus) in foams without order of 24 voxels, before and after a swap / a new voxel, at the very moment (same middles: areas and rooms from the blocks between middles; the lengths of the inner seams are nought then).
pull g = area/2/root(rooms) in Kelvin's units; step 0.75 g elsewhere; inner seams: step 0.75 g times 'boost', pull times 'gin'. An end costs at each corner what its own steps give back."""
import sys; sys.path.insert(0,'/home/user/audit39/mine')
from foams import ho, K_G, K_L
import numpy as np, itertools
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); isy=np.array([[0,1],[-1,0]])
def blocks(kind,vox,seed):
    f=ho.foam(kind,vox,seed); r=f["raw"]; V=f["V"]; return r["x"].copy(),r["t"].copy(),r["side"],f
def table(T,side):
    """T: list of (4 points (4,3), 4 names). faces matched by names and places up to the box"""
    F={}; vol=[]
    for c,(x,nm) in enumerate(T):
        vol.append(abs(np.linalg.det(x[1:]-x[:1]))/6)
        for k in range(4):
            tri=[m for m in range(4) if m!=k]; p=x[tri]; w=np.cross(p[1]-p[0],p[2]-p[0])/2; 
            if w@(p[0]-x[k])<0: w=-w
            cen=np.mod(np.round(p.mean(0)/side,7),1); cen=np.where(cen>1-2e-7,0,cen); F.setdefault(tuple(sorted(int(nm[m]) for m in tri)),[]).append((c,w,cen))
    S=[]
    for key,L in F.items():
        L=L[:]
        while L:
            c,w,cen=L.pop(0); 
            for q,(d,w2,c2) in enumerate(L):
                df=np.abs(cen-c2); df=np.minimum(df,1-df)
                if df.max()<1e-5: assert np.abs(w+w2).max()<1e-9; S.append((c,d,w)); L.pop(q); break
            else: raise ValueError("face without partner")
    return np.array(vol),S
def level(vol,S,inner=(),boost=1.,gin=1.,fac=1.,tlaw=.75,L=None):
    N=len(vol); H=np.zeros((4*N,4*N),complex); x=np.zeros(N); r=np.sqrt(vol)
    for k,(a,b,w) in enumerate(S):
        A=np.linalg.norm(w); g=A/2/(r[a]*r[b])/K_G; t=tlaw*g*(boost if k in inner else 1.); g*=gin if k in inner else 1.; M=g*np.tensordot(w/A,sig,1)@isy
        x[a]+=t*r[b]/r[a]; x[b]+=t*r[a]/r[b]
        for p in range(2): H[4*a+p,4*b+p]-=t; H[4*b+p,4*a+p]-=t; H[4*a+2+p,4*b+2+p]+=t; H[4*b+2+p,4*a+2+p]+=t
        H[4*a:4*a+2,4*b+2:4*b+4]+=M; H[4*b+2:4*b+4,4*a:4*a+2]+=M.conj().T; H[4*b:4*b+2,4*a+2:4*a+4]-=M; H[4*a+2:4*a+4,4*b:4*b+2]-=M.conj().T
    x*=fac; H[np.arange(4*N),np.arange(4*N)]+=np.repeat(x,4)*np.tile([1,1,-1,-1],N)
    w=np.linalg.eigvalsh(H); return -np.abs(w).sum()/2+2*x.sum(),np.abs(w).min()          # the 2N lowest plus 2 x a corner
def innerof(S,new): return {k for k,(a,b,_) in enumerate(S) if a in new and b in new}
def run(kind,seed,vox=24,boosts=(1.,1e2,1e4,1e6),fac=1.,maxs=14,tlaw=.75):
    x,t,side,f=blocks(kind,vox,seed); T=[(x[c],t[c]) for c in range(len(t))]; vol,S=table(T,side); E0,low=level(vol,S,fac=fac,tlaw=tlaw); print(kind,"seed",seed,"voxels",vox,"corners",len(T),"level %.5f a corner, whole %.4f, lowest wave %.1e"%(E0/len(T),E0,low),flush=True)
    rng=np.random.default_rng(seed); out={}
    # two to three
    n=0
    for k in rng.permutation(len(S)):
        a,b,w=S[k]; na,nb=list(T[a][1]),list(T[b][1]); xa,xb=T[a][0],T[b][0]
        # move b next to a: match the common wall
        ok=False
        for tri in itertools.combinations(range(4),3):
            for tr2 in itertools.permutations(range(4),3):
                if [na[m] for m in tri]==[nb[m] for m in tr2]:
                    sh=xa[list(tri)]-xb[list(tr2)]; 
                    if np.abs(sh-sh[0]).max()<1e-6: ok=True; p=[m for m in range(4) if m not in tri][0]; q=[m for m in range(4) if m not in tr2][0]; X=xa[list(tri)]; names=[na[m] for m in tri]; P,Qp=(xa[p],na[p]),(xb[q]+sh[0],nb[q])
                if ok: break
            if ok: break
        if not ok: continue
        new=[]; v=0
        for i,j in ((0,1),(1,2),(2,0)): y=np.array([P[0],Qp[0],X[i],X[j]]); new.append((y,[P[1],Qp[1],names[i],names[j]])); v+=abs(np.linalg.det(y[1:]-y[:1]))/6
        if abs(v-vol[a]-vol[b])>1e-9: continue                  # the two blocks together must be convex
        T2=[z for c,z in enumerate(T) if c not in (a,b)]+new; vol2,S2=table(T2,side); inn=innerof(S2,set(range(len(T2)-3,len(T2))))
        old=[level(vol,S,{k},B,fac=fac,tlaw=tlaw)[0] for B in boosts]; nw=[level(vol2,S2,inn,B,fac=fac,tlaw=tlaw)[0] for B in boosts]; out.setdefault('swap',[]).append([y-z for y,z in zip(nw,old)]); n+=1
        if n>=maxs: break
    # one to four
    for c in rng.permutation(len(T))[:maxs]:
        y,nm=T[c]; z=np.append(y,np.ones((4,1)),1); lam=rng.dirichlet([3]*4); cen=lam@y; new=[]
        for k in range(4): q=y.copy(); q[k]=cen; m=list(nm); m[k]=vox; new.append((q,m))
        T2=[u for d,u in enumerate(T) if d!=c]+new; vol2,S2=table(T2,side); inn=innerof(S2,set(range(len(T2)-4,len(T2)))); out.setdefault('new voxel',[]).append([level(vol2,S2,inn,B,fac=fac,tlaw=tlaw)[0]-E0 for B in boosts])
    for nm,z in out.items():
        z=np.array(z); print("  ",nm,len(z),"tried; step inner = 0.75 g x",boosts,": change mean",np.round(z.mean(0),6)," from",np.round(z.min(0),5),"to",np.round(z.max(0),5),flush=True)
if __name__=="__main__":
    for kind in ("evened","fell"):
        for fac in (1.,2.): print("price x",fac); run(kind,0,fac=fac)
