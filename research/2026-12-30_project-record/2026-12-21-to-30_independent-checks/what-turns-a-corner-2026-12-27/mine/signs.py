"""as whole.py, but the lit seams' own kept signs X_e (+1/-1, one a seam) chosen by energy at the start: q = X_e e0 (sign put on the i end), nearly no turn"""
from whole import *
nm=sys.argv[1]; n=int(sys.argv[2]); rng=np.random.default_rng(8); f=nets(nm); NC,NS=f.NC,len(f.seams); ex,sg=bestsigns(f,rng,3); cnt={}
b0=9
for z in range(n):
    best=None
    for t in range(30 if NC<12 else 10):
        X=rng.choice([-1.,1.],NS); q=start(NC,rng,0); 
        for e,(i,j,a,b) in enumerate(f.seams): q[i,a]*=X[e]
        r=relax(f,q,rng.normal(size=NS)*.4)
        if best is None or r[0]<best[0]-1e-9: best=(r[0],r[1],q)
    b0=min(b0,best[0]); q=best[2]+.03*rng.normal(size=best[2].shape); q/=np.linalg.norm(q,axis=-1,keepdims=True); r=follow(f,q,best[1],rate=.3,steps=2500); g=gram(r[2]).max(); key="%.4f -> %.4f%s"%(best[0]/NC,r[1]/NC,'' if g<.01 else ' (not all at right angles, %.2f)'%g); cnt[key]=cnt.get(key,0)+1
print(nm,"exclude %.5f, no turn lowest seen %.5f"%(ex/NC,b0/NC),cnt,flush=True)
