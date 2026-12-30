"""157k part 5: cost k(1-cos half angle) a port and kind. (a) from nearly no turn, (b) from any turn by lot. Judged by: where the vacuum ends, strength of the seams, level against staying at no turn"""
import wind; from wind import *
nm=sys.argv[1]; rng=np.random.default_rng(int(sys.argv[2])); f=nets(nm); ex,sg=bestsigns(f,rng); NC=f.NC
q=np.zeros((NC,4,4)); q[...,0]=1; e0=min(scf(f,sg,q,np.full((NC,4),.1)+rng.random((NC,4)),300)[0] for _ in range(12)); print(nm,"exclude %.5f, no turn at all %.5f a corner; mean pull at the wound-up end:"%(ex/NC,e0/NC),"%.4f"%np.abs(f.E(sg,True)[1]).mean(),flush=True)
for start,ks in (('nearly none',(0,.0003,.001,.003,.01,.03,.1,.3)),('by lot',(.03,.1,.2,.3,.45,.6,.8,1.,1.3,1.7))):
    for k in ks:
        out=[]
        for z in range(3):
            q=np.zeros((NC,4,4)); q[...,0]=1; q+=(.03 if start=='nearly none' else 9)*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True)
            t,e,m,h,W,q,st=run(f,sg,q,k=k,rng=rng,steps=500,seeds=8); lit=np.mean([abs(m[i,a]*m[j,b])>.5 for i,j,a,b in f.seams]); ha=2*np.degrees(np.arccos(np.clip(q[...,0],-1,1)))
            out.append("%.4f/%.4f lit %.2f turn %.0f-%.0f"%(t/NC,e/NC,lit,ha.min(),ha.max()))
        print(nm,start,"k=%.4f"%k,"| level with cost / without, share of seams lit, turns:",' | '.join(out),flush=True)
