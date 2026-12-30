"""threshold k from 'corners in twos' against the start's own turn"""
from whole import *
nm=sys.argv[1]; rng=np.random.default_rng(1); f=nets(nm); NC=f.NC; q=start(NC,rng,0); b=None
for t in range(40):
    r=relax(f,q,rng.normal(size=len(f.seams)),400,1e-12)
    if b is None or r[0]<b[0]-1e-9: b=r
print(nm,"lowest at no turn %.5f"%(b[0]/NC),flush=True)
for noise in (.003,.01,.03,.1,.3):
    d=rng.normal(size=(NC,4,4)); out=[]
    for k in (.0003,.001,.003,.01,.02,.04,.07,.1,.15,.2,.3,.45,.6):
        q=np.zeros((NC,4,4)); q[...,0]=1; q+=noise*d; q/=np.linalg.norm(q,axis=-1,keepdims=True); r=follow(f,q,b[1],k=k,rate=.4,steps=2500,tol=1e-9); out.append("%.4f:%.2f"%(k,(np.abs(r[3])>.5).mean()))
    print("  start's own turn about %.0f degrees; k: share of seams lit in the end |"%np.degrees(2*noise*3**.5),' '.join(out),flush=True)
