"""part 5 with the whole net's body. (a) nearly none, noise .003 .03 .3 ; (b) by lot"""
from whole import *
nm=sys.argv[1]; n=int(sys.argv[2]); rng=np.random.default_rng(11); f=nets(nm); NC=f.NC; ex=f.E(np.ones(len(f.seams)))if nm[:7]=='diamond' else bestsigns(f,rng)[0]; b0=lowest(f,start(NC,rng,0),rng,12)
print(nm,"exclude %.5f; no turn at all %.5f"%(ex/NC,b0[0]/NC),flush=True)
def one(q,k,steps=900):
    b=lowest(f,q,rng,6); r=follow(f,q,b[1],k=k,rate=.4,steps=steps,tol=1e-8); a=2*np.degrees(np.arccos(np.clip(r[2][...,0],-1,1))); return "%.4f/%.4f lit %.2f turn %.0f-%.0f (%d)"%(r[0]/NC,r[1]/NC,(np.abs(r[3])>.5).mean(),a.min(),a.max(),r[4])
for noise in (.003,.03,.3):
    for k in (0,.001,.003,.01,.03,.1,.2,.3,.45,.6): print(nm,"start noise",noise,"k=%.3f |"%k,' | '.join(one(start(NC,rng,noise),k) for z in range(n)),flush=True)
for k in (.03,.1,.2,.3,.45,.6,.8,1.,1.3): print(nm,"by lot k=%.3f |"%k,' | '.join(one(start(NC,rng,9),k) for z in range(n)),flush=True)
