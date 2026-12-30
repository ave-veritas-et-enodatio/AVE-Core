"""157k part 5 c,d: new corners (dials nearly none) in a vacuum wound up at cost k. The rest free to follow, too. diamond net."""
import wind; from wind import *
nm=sys.argv[1]; which=sys.argv[2]; ks=[float(x) for x in sys.argv[3].split(',')]; rng=np.random.default_rng(5); f=nets(nm); NC=f.NC; NS=len(f.seams); sg=np.ones(NS)
# ring signs: plain is best on hexagon nets? check by single flips
e0,g0=f.E(sg,True); print(nm,NC,"corners, plain ring signs %.5f a corner; pulls %.4f"%(e0/NC,-g0.mean()),flush=True)
near={c:set() for c in range(NC)}
for i,j,a,b in f.seams: near[i].add(j); near[j].add(i)
def dist(c0):
    d={c0:0}; fr=[c0]
    while fr:
        n=[]
        for c in fr:
            for x in near[c]:
                if x not in d: d[x]=d[c]+1; n.append(x)
        fr=n
    return d
d=dist(0)
if which=='one': new=[0]
elif which=='two': new=[0,min(near[0])]
elif which=='fifteen':  # a corner, its four, and some of the next: all within reach, 1+4+10
    new=sorted(d,key=lambda c:(d[c],c))[:15]
new=np.array(new); inner=[e for e,(i,j,a,b) in enumerate(f.seams) if i in new and j in new]; rim=[e for e,(i,j,a,b) in enumerate(f.seams) if (i in new)!=(j in new)]
print(which,"new:",len(new),"seams between new ones",len(inner),"to old ones",len(rim),flush=True)
B=np.linalg.qr(np.c_[np.ones(4),np.eye(4)[:,:3]])[0]; B=B if B[0,0]>0 else -B
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3); fr=np.c_[np.full(4,.5),T*np.sqrt(.75)]
for k in ks:
    q=np.array([fr]*NC); t0,e,m,h,W,q,st=run(f,sg,q,k=k,rng=rng,steps=40,mstart=np.ones((NC,4)))
    lv=[]
    for z in range(2):
        q2=q.copy(); m2=m.copy(); q2[new]=0; q2[new,:,0]=1; q2[new]+=.03*rng.normal(size=q2[new].shape); q2/=np.linalg.norm(q2,axis=-1,keepdims=True); m2[new]=.3+.4*rng.random((len(new),4))
        s0=scf(f,sg,q2,m2,80); r=run(f,sg,q2,k=k,rng=rng,steps=160,mstart=m2); kap=np.array([r[2][i,a]*r[2][j,b] for i,j,a,b in f.seams]); ang=2*np.degrees(np.arccos(np.clip(r[5][new][...,0],-1,1)))
        lv.append("start +%.4f, end +%.4f, turns %.0f-%.0f, new-new seams %.2f-%.2f, new-old %.2f-%.2f (%d)"%(s0[0]+k*(1-q2[...,0]).sum()-t0,r[0]-t0,ang.min(),ang.max(),*( (kap[inner].min(),kap[inner].max()) if inner else (0,0)),kap[rim].min(),kap[rim].max(),r[6]))
    print("k=%.3f wound level %.4f a corner |"%(k,t0/NC),' | '.join(lv),flush=True)
