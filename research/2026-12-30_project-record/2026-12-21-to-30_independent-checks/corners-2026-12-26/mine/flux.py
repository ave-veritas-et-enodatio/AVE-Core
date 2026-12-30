# Other even patterns of ring signs on Kelvin's net of corners: is all-plus the lowest for the sea at P = 4r and near it? Signs with period of the box; patterns: squares minus, hexagons minus, all minus.
from q2a import *
n=2; X,e=box(n); N0=len(X); ix={}
seamid={}
for k,(i,j,u) in enumerate(e): seamid[(i,j)]=seamid[(j,i)]=k
nb=[[] for _ in range(N0)]
for i,j,u in e: nb[i].append((j,u)); nb[j].append((i,-u))
# walls: closed flat rings. find 4-rings and 6-rings that are flat
rings=set()
def walk(p,vecs,L):
    if len(p)==L:
        for j,u in nb[p[-1]]:
            if j==p[0]:
                v=vecs+[u]
                if np.linalg.norm(sum(v))<1e-6:
                    M=np.array(v); 
                    if np.linalg.matrix_rank(M,tol=1e-6)==2: rings.add(frozenset(seamid[(p[a],p[(a+1)%L])] for a in range(L)))
        return
    for j,u in nb[p[-1]]:
        if j not in p: walk(p+[j],vecs+[u],L)
for L in (4,6):
    for i in range(N0): walk([i],[],L)
sq=[r for r in rings if len(r)==4]; hx=[r for r in rings if len(r)==6]; print("corners",N0,"seams",len(e),"squares",len(sq),"hexagons",len(hx))
def solve(target):        # GF(2) solve for seam signs with given ring signs
    R=list(sq)+list(hx); A=np.zeros((len(R),len(e)+1),np.uint8)
    for a,rg in enumerate(R): A[a,list(rg)]=1; A[a,-1]=target(a<len(sq),a)
    row=0; piv=[]
    for c in range(len(e)):
        p=np.flatnonzero(A[row:,c]); 
        if len(p)==0: continue
        A[[row,row+p[0]]]=A[[row+p[0],row]]; o=np.flatnonzero(A[:,c]); o=o[o!=row]; A[o]^=A[row]; piv.append(c); row+=1
        if row==len(A): break
    if A[row:,-1].any(): return None
    x=np.zeros(len(e)); x[piv]=A[:row,-1]; return 1-2*x
r=.75; rng=np.random.default_rng(0)
free=None
pats=dict(plus=lambda s,a:0,squares=lambda s,a:1 if s else 0,hexagons=lambda s,a:0 if s else 1,both=lambda s,a:1)
for P in (2.4,2.7,3.,3.2,3.6,4.5):
    o=[]
    for nm,t in pats.items():
        x=solve(t); 
        if x is None: o.append(nm+" impossible"); continue
        # average over the box's three ways round: twist by signs on planes -> take minimum
        best=9
        for tw in itertools.product((1,-1),repeat=3):
            y=x.copy()
            for k,(i,j,u) in enumerate(e):
                for a in range(3):
                    if tw[a]<0 and abs(X[i][a]-X[j][a])>n/2: y[k]*=-1
            best=min(best,E(q0(N0,e,P,r,y),P)/N0)
        o.append("%s %.3f"%(nm,24*best))
    print("P %.1f, x24 a corner:"%P," | ".join(o),flush=True)
# single-corner state of the sea: is it a product of independent places?
q=q0(N0,e,3.05,r); U,sv_,Vh=np.linalg.svd(q); G=U@Vh     # h=[[0,q],[q+,0]]: <..> = (1 -+ sign)/2
print("own-place blocks: deviation from a multiple of one %.1e; off the diagonal %.1e"%(max(np.abs(np.diag(G[2*i:2*i+2,2*i:2*i+2])-G[0,0]).max() for i in range(N0)),max(abs(G[2*i,2*i+1]) for i in range(N0))))
