"""part 5 c,d with the whole net's body: new corners (nearly no turn, their seams' strengths by lot) in a wound-up vacuum; old ones may give way"""
from whole import *
nm=sys.argv[1]; which=sys.argv[2]; ks=[float(x) for x in sys.argv[3].split(',')]; n=int(sys.argv[4]); rng=np.random.default_rng(5); f=nets(nm); NC=f.NC; NS=len(f.seams)
near={c:set() for c in range(NC)}
for i,j,a,b in f.seams: near[i].add(j); near[j].add(i)
d={0:0}; fr=[0]
while fr:
    nx=[]
    for c in fr:
        for x in sorted(near[c]):
            if x not in d: d[x]=d[c]+1; nx.append(x)
    fr=nx
new=sorted(d,key=lambda c:(d[c],c))[:{'one':1,'two':2,'five':5,'fifteen':15}[which]]; new=np.array(new)
inner=[e for e,(i,j,a,b) in enumerate(f.seams) if i in new and j in new]; rim=[e for e,(i,j,a,b) in enumerate(f.seams) if (i in new)!=(j in new)]
print(nm,NC,which,"new, seams between new ones",len(inner),"to old ones",len(rim),flush=True)
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3); fr4=np.c_[np.full(4,.5),T*np.sqrt(.75)]
for k in ks:
    r0=follow(f,np.array([fr4]*NC),np.ones(NS),k=k,rate=.4,steps=200); q0,kp0,t0=r0[2],r0[3],r0[0]; out=[]
    for z in range(n):
        q=q0.copy(); s=np.zeros((len(new),4,4)); s[...,0]=1; s+=.03*rng.normal(size=s.shape); q[new]=s/np.linalg.norm(s,axis=-1,keepdims=True); kp=kp0.copy()
        b=None
        for y in range(6):
            kp[inner+rim]=rng.normal(size=len(inner+rim))*.6; e=relax(f,q,kp,200)
            if b is None or e[0]<b[0]-1e-9: b=e
        r=follow(f,q,b[1],k=k,rate=.4,steps=1500,tol=1e-8); a=2*np.degrees(np.arccos(np.clip(r[2][new][...,0],-1,1))); kk=r[3]
        out.append("start +%.3f end +%.4f turns %.0f-%.0f new-new %s new-old %.2f-%.2f (%d)"%(b[0]+k*(1-q[...,0]).sum()-t0,r[0]-t0,a.min(),a.max(),"%d of %d lit"%((abs(kk[inner])>.5).sum(),len(inner)) if inner else '-',kk[rim].min(),kk[rim].max(),r[4]))
    print("k=%.3f level %.4f |"%(k,t0/NC),' | '.join(out),flush=True)
