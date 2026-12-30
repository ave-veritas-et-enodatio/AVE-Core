import wind; from wind import *
np.set_printoptions(precision=3,suppress=True,linewidth=170)
rng=np.random.default_rng(1); f=nets('five'); ex,sg=bestsigns(f,rng); NC=f.NC
print("seams",f.seams); cnt={}
for z in range(24):
    q=np.zeros((NC,4,4)); q[...,0]=1; q+=.1*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True)
    t,e,m,h,W,q,st=run(f,sg,q,rng=rng,steps=600); g=gram(q); key=("%.4f"%(e/NC), bool(g.max()<.01)); cnt[key]=cnt.get(key,0)+1
    if g.max()>.01 and cnt[key]==1:
        print("stuck at %.5f after %d; gram per corner"%(e/NC,st),g); print("means\n",m,"\npulls\n",h)
        for c in range(NC):
            if g[c]>.01: print("corner",c,"dial products\n",q[c]@q[c].T)
        # kick and follow
        for kick in (.01,.1,.3):
            q2=q+kick*rng.normal(size=q.shape); q2/=np.linalg.norm(q2,axis=-1,keepdims=True); r=run(f,sg,q2,rng=rng,steps=800,mstart=m+.0); print("  kicked by",kick,"follows to %.5f after %d worst %.3f"%(r[1]/NC,r[6],gram(r[5]).max()))
        b=min(scf(f,sg,q,rng.normal(size=(NC,4)),200)[0] for _ in range(30)); print("  same dials, best of 30 fresh searches %.5f"%(b/NC))
print(cnt)
