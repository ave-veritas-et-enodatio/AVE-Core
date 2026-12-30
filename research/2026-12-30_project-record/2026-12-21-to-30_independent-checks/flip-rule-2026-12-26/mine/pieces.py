"""Closed pieces of the net of four ports: 2, 4 or 6 corners (det 1,2,3 of the box), all ring signs, all ways. Level per corner."""
import sys, time
from big import *
def hnfs(d):
    for a in range(1,d+1):
        if d%a: continue
        for b in range(1,d//a+1):
            if (d//a)%b: continue
            c=d//a//b
            for p in range(b):
                for q in range(c):
                    for r in range(c): yield np.array([[a,p,q],[0,b,r],[0,0,c]])
def cluster(H):
    Hi=np.linalg.inv(H); d=int(round(np.linalg.det(H))); key=lambda v: tuple(np.round(np.mod(np.array(v)@Hi+1e-9,1),6)); ids={}
    for v in itertools.product(range(d),repeat=3): ids.setdefault(key(v),len(ids))
    assert len(ids)==d; reps={}
    for v in itertools.product(range(d),repeat=3): reps.setdefault(ids[key(v)],np.array(v))
    s=[]
    for i,v in reps.items():
        for l in range(4):
            w=v.copy(); 
            if l: w[l-1]-=1
            s.append((2*i,2*ids[key(w)]+1,tet[l]))
    return 2*d,s
def patterns(N,s):
    par=list(range(N))
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    fr=[]
    for k,(i,j,_) in enumerate(s):
        a,b=find(i),find(j)
        if a==b: fr.append(k)
        else: par[a]=b
    for z in itertools.product((1.,-1.),repeat=len(fr)):
        u=np.ones(len(s)); u[fr]=z; yield u
if __name__=="__main__":
    d=int(sys.argv[1]); x,t=float(sys.argv[2]),float(sys.argv[3]); room=int(sys.argv[4]) if len(sys.argv)>4 else 0; seen=set()
    for H in hnfs(d):
        N,s=cluster(H); U=list(patterns(N,s)); fr={eta:np.array([free(N,s,u,x,t,eta)[0] for u in U])/N for eta in (1,-1)}
        key=tuple(np.round(np.sort(fr[1]),6)); 
        if key in seen: continue
        seen.add(key); t0=time.time()
        dbl=len(s)-len({(i,j) for i,j,_ in s}); print("box",H.tolist(),"corners",N,"seams",len(s),"(doubled %d)"%dbl,"sign patterns",len(U),"free lowest %.5f / other sign %.5f"%(fr[1].min(),fr[-1].min()),flush=True)
        for eta in (1,-1):
            row={}
            for w in WAYS:
                E=np.array([level(N,s,u,w,x,t,eta,room,tol=1e-6)[0] for u in U])/N; row[w]=E.min()
                if w==(-1,-1,-1) and not room: assert abs(E.min()-fr[eta].min())<1e-4 or print("!! odd charge or count",E.min(),fr[eta].min())
            print("   eta %+d "%eta," ".join("%s %.4f"%("".join("+-"[q<0] for q in w),row[w]) for w in WAYS),"  (%.0f s)"%(time.time()-t0),flush=True)
