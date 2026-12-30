# Take the best patterns found, average over twists round the box, compare with the right one, and look at how many seams are wrong.
import numpy as np, itertools, time, sys
from search import *
def T_tw(n,W,r,t,L,th):
    T=[]
    for i,j,d,c in W:
        nn=d/np.linalg.norm(d); S=nn[0]*sx+nn[1]*sy+nn[2]*sz; ph=np.exp(1j*np.dot(th,d)/(2*L))
        T.append((i,j,ph*t[c]*(-r*np.eye(2)+S),ph.conjugate()*t[c]*(-r*np.eye(2)-S)))
    return T
def tw_gain(s,n,W,r,t,L,E,m=2):
    g=(np.arange(m)+.5)/m*2*np.pi; return np.mean([gain(build(n,T_tw(n,W,r,t,L,np.array(th)),s,E),n,E) for th in itertools.product(g,repeat=3)])
def seams(L,W):
    n=2*L**3; pos=[(2*i+c,2*j+c,2*k+c) for i in range(L) for j in range(L) for k in range(L) for c in (0,1)]; ix={p:i for i,p in enumerate(pos)}
    look={}
    for k,(i,j,d,c) in enumerate(W): look[(i,tuple(d.astype(int)))]=k; look[(j,tuple((-d).astype(int)))]=k
    dirs=[d for d in itertools.product((1,-1),repeat=3)]+[tuple(int(x) for x in s*e) for e in 2*np.eye(3,dtype=int) for s in (1,-1)]
    out=set()
    for i in range(n):
        for a in dirs:
            for b in dirs:
                c=tuple(-(np.array(a)+b))
                if c in dirs:
                    j=ix[tuple((np.array(pos[i])+a)%(2*L))]; l=ix[tuple((np.array(pos[i])+a+b)%(2*L))]
                    out.add(tuple(sorted((look[(i,a)],look[(j,b)],look[(l,c)]))))
    return np.array(sorted(out))
def descend(s,T,n,E,t0,limit):
    w=len(s); cur,g=grad(build(n,T,s,E),T,n)
    while time.time()-t0<limit:
        order=np.argsort(g*s); done=False
        for m in (64,32,16,8,4,2,1):
            ks=[k for k in order[:m] if g[k]*s[k]<0]
            if not ks: continue
            s2=s.copy(); s2[ks]*=-1; new,g2=grad(build(n,T,s2,E),T,n)
            if new>cur+1e-9: s,cur,g=s2,new,g2; done=True; break
        if not done:
            for k in order[:60]:
                s2=s.copy(); s2[k]*=-1; new=np.linalg.svd(build(n,T,s2,E),compute_uv=False).sum()
                if new>cur+1e-9: s=s2; cur,g=grad(build(n,T,s,E),T,n); done=True; break
        if not done: break
    return s,(cur-2*n*E)/n
if __name__=='__main__':
    L=int(sys.argv[1]); r=.85; t=(1.,1.); E=14*r; n,W=net(L); T=mats(n,W,r,t); w=len(W); S=seams(L,W); t0=time.time()
    print('voxels',n,'seams',len(S),'(12 a voxel:',12*n,')')
    one=np.ones(w); print('all right: periodic',round(gain(build(n,T,one,E),n,E),4),'averaged over twists',round(tw_gain(one,n,W,r,t,L,E),4))
    rng=np.random.default_rng(int(sys.argv[2])); best=None
    for trial in range(int(sys.argv[3])):
        s,g=descend(rng.choice([-1.,1.],w),T,n,E,t0,95)
        wrong=(np.prod(s[S],axis=1)<0).mean(); gt=tw_gain(s,n,W,r,t,L,E)
        print('downhill',trial,'periodic',round(g,4),'twist average',round(gt,4),'share of wrong seams',round(wrong,3),'lowest level',round(np.linalg.svd(build(n,T,s,E),compute_uv=False)[-1],3),f'{time.time()-t0:.0f}s',flush=True)
        if best is None or gt>best[0]: best=(gt,s)
        if time.time()-t0>90: break
    np.save(f'best_{L}.npy',best[1])
