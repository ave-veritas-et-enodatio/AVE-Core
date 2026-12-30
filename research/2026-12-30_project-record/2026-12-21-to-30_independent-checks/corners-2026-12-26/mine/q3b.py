from q3a import *
hc=4/3*s
Sm,W0,D=parts(np.zeros(3))
def lev(P,r,g,k): 
    S,W,_=parts(k); return np.linalg.svd(P*np.eye(48)-r*S-g*W+D,compute_uv=False)
rng=np.random.default_rng(1); dirs=[np.array(v)/np.linalg.norm(v) for v in ((1,0,0),(1,1,0),(1,1,1))]
print("speed of the (V,v) wave over light's, along 100,110,111, at the price where it is light; other levels at k=0 (p); fastest over the zone along random lines")
for r in (.5,.7,.85,1.):
    for g in (.35,.36,.38,.4,.45,.5,.6,.7,.85,1.,1.3):
        w=np.linalg.eigvals(r*Sm+g*W0-D); re=np.sort(w[abs(w.imag)<1e-6].real)[::-1]
        if len(re)==0: print(r,g,"never light at rest"); continue
        P=re[0]; q=.02; v=[lev(P,r,g,q*n)[-1]/q/hc for n in dirs]; top=0; mn=9
        for _ in range(12):
            n=rng.normal(size=3); n/=np.linalg.norm(n); ks=np.linspace(0,2*np.pi,61); L=np.array([np.sort(lev(P,r,g,k*n))[:4:2] for k in ks]); top=max(top,(np.diff(L[:,0])/np.diff(ks)).max()/hc); mn=min(mn,L[6:,0].min())
        print("r %.2f g %.2f P %.3f"%(r,g,P),"v/c",np.round(v,4),"next level at rest %.3f"%np.sort(lev(P,r,g,np.zeros(3)))[4],"steepest of the lowest band %.2f"%top,"lowest away from k=0 %.3f"%mn,flush=True)
print("bare charge with plain steps g on the 14 walls, no pairs: fastest over light's per g:",end=" ")
ks=rng.uniform(-2*np.pi,2*np.pi,(200000,3)); V=np.zeros((200000,3))
for b in B: V+=np.sin(ks@b)[:,None]*b
print("%.2f g/p"%(np.linalg.norm(V,axis=1).max()/hc))
