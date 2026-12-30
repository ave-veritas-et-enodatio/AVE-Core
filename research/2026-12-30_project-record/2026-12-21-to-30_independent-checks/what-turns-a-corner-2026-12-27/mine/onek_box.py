from onek import *
np.set_printoptions(precision=3,suppress=True,linewidth=170)
piece=sys.argv[1]; x=float(sys.argv[2]); n=int(sys.argv[3]); plus=len(sys.argv)>4 and sys.argv[4]=='plus'
if piece=='box': b=OneK(*ports(2,(0,0,1,1)),mx=4,x=x,tp=-.75 if len(sys.argv)>5 else .75,plus=plus)
elif piece=='five': N,S,t,C=five(False); b=OneK(N,S,t,carr=C,quarter=True,mx=4,x=x,tp=.75,plus=plus)
elif piece=='three': S=[(0,1,a,a) for a in range(4)]; b=OneK(2,S,[tet,-tet],mx=8,x=x,plus=plus)
NC,NS=b.NC,len(b.seams); rng=np.random.default_rng(7)
# ring classes: tree seams +
seen={0}; tree=set(); ch=True
while ch:
    ch=False
    for e,(i,j,_,_) in enumerate(b.seams):
        if (i in seen)!=(j in seen): seen|={i,j}; tree.add(e); ch=True
nt=[e for e in range(NS) if e not in tree]
def best(q):
    r=[]
    for m in range(1<<len(nt)):
        s=np.ones(NS)
        for z,e in enumerate(nt):
            if m>>z&1: s[e]=-1
        r.append((b.low(q,s,tol=1e-4)[0][0],m,s))
    return min(r,key=lambda a:a[0])
print(piece,"x",x,"plus" if plus else "minus","dim",b.dim,"ring classes",1<<len(nt),flush=True)
q=np.zeros((NC,4,4)); q[...,0]=1; B0=best(q); print("no turn at all, best rings: %.6f"%B0[0],flush=True)
q=np.zeros((NC,4,4)); q[...,0]=.5; q[...,1:]=np.sqrt(.75)*np.array([np.asarray(t) for t in (ports(2,(0,0,1,1))[2] if piece=='box' else five(False)[2] if piece=='five' else [tet,-tet])]); B1=best(q); print("120 degrees about the seams, best rings: %.6f"%B1[0],flush=True)
w,q1,st,mv,v=b.follow(q.copy(),B1[2]); print("  follows to %.6f after %d; products of dials"%(w,st),np.round([np.abs(z@z.T-np.eye(4)).max() for z in q1],3),flush=True)
for start in ('nearly none','by lot'):
    for z in range(n):
        q=np.zeros((NC,4,4)); q[...,0]=1; q+=(.05 if start=='nearly none' else 9)*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True); bb=best(q)
        w,q,st,mv,v=b.follow(q,bb[2],steps=300); g=[np.abs(z@z.T-np.eye(4)).max() for z in q]; lv=b.low(q,bb[2],k=3)[0]; again=best(q)
        print("%s: start %.5f, end %.6f after %d (pull %.5f), rings searched anew %.6f, next level +%.4f; largest product of two dials at each corner"%(start,bb[0],w,st,mv,again[0],lv[1]-lv[0]),np.round(g,3),flush=True)
        if z==0: print(np.array([c@c.T for c in q]))
