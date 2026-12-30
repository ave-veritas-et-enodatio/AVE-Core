# Energy of the trail: (1) counted in full on small pieces, (2) by the wave formula, (3) the formula on boxes up to 4,394 voxels.
import numpy as np, itertools, sys, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
from trail import foam,cost,mean,HOP
hold=mean/(2*np.sqrt(2))                                    # a seam's coil: length over area of its loop of three voxels
def resistances(walls,push): return np.array([cost(k,push) for _,_,k in walls])
def R_eff(N,walls,r,pairs):
    a=np.array([w[0] for w in walls]); b=np.array([w[1] for w in walls]); g=1/r
    Lp=sp.coo_matrix((np.r_[-g,-g,g,g],(np.r_[a,b,a,b],np.r_[b,a,a,b])),shape=(N,N)).tocsc()
    lu=sla.splu(Lp[1:,1:]); out=[]
    for p,q in pairs:
        I=np.zeros(N); I[p]+=1; I[q]-=1; x=np.r_[0,lu.solve(I[1:])]; out.append(x[p]-x[q])
    return np.array(out)
def straight(L,steps,v,pos):                                  # voxels met on a straight walk with step v
    at={p:n for n,p in enumerate(pos)}; p=np.array(pos[0]); w=[0]
    for _ in range(steps): p=(p+v)%(2*L); w.append(at[tuple(p)])
    return w
# ---- (1) a full count on a small piece: whole numbers on every link, every seam's coil raising or lowering its three walls
def count(P,walk,swap,push,R,coil=1.):
    P=np.array(P,float); n=len(P); W=[]
    for i,j in itertools.combinations(range(n),2):
        dd=((P[i]-P[j])**2).sum()
        if dd in (3.,4.): W.append((i,j,6 if dd==3. else 4))
    ix={(i,j):k for k,(i,j,_) in enumerate(W)}; c=resistances(W,push); nb=[{j for j in range(n) if (min(i,j),max(i,j)) in ix} for i in range(n)]
    S=[t for t in itertools.combinations(range(n),3) if all(p in ix for p in itertools.combinations(t,2))]
    def ring(t):
        e=np.zeros(len(W),int)
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): e[ix[(min(a,b),max(a,b))]]+=1 if a<b else -1
        return e
    rings=[ring(t) for t in S]; B=[]                          # a basis of rings among the seams
    for r in rings:
        if np.linalg.matrix_rank(np.array(B+[r]))>len(B): B.append(r)
    B=np.array(B); g=len(B); assert g==len(W)-n+1,'seams do not span all loops'
    co=[np.linalg.lstsq(B.T.astype(float),r,rcond=None)[0].round().astype(int) for r in rings]; assert all((x@B==r).all() for x,r in zip(co,rings))
    lines=np.zeros((len(W),2),int); w=0                       # laid by the walk
    for a,b in zip(walk[:-1],walk[1:]):
        k=ix[(min(a,b),max(a,b))]
        if a<b: lines[k,w]+=1
        else: lines[k,(1-w) if swap else w]-=1
        w=1-w if swap else w
    f=np.array(list(itertools.product(range(-R,R+1),repeat=g)),dtype=np.int16); base=(2*R+1)**np.arange(g)[::-1]
    X=f@B
    e=sum(((lines[:,u]+X)**2)@c for u in ((0,1) if swap else (0,)))   # on a net that swaps a coil raises both links of a wall alike
    if not swap: assert (lines[:,1]==0).all()
    H=sp.diags(e.astype(float)).tocsr(); mv=coil*hold/(4*np.pi*push)/(2 if swap else 1)     # same light speed on both nets
    num=(f+R)@base
    for x in co:
        m=f+x; ok=(abs(m)<=R).all(1); T=sp.coo_matrix((-mv*np.ones(ok.sum()),((m[ok]+R)@base,num[ok])),shape=H.shape).tocsr(); H=H+T+T.T
    E=sla.eigsh(H,k=1,which='SA',tol=1e-8)[0][0]
    # wave formula: half the resistance between the walk's ends for the sum, plus half a line's cost for the odd difference on each wall
    r=R_eff(n,W,c,[(walk[0],walk[-1])])[0] if walk[0]!=walk[-1] else 0.
    d=lines[:,0]-lines[:,1]
    return E,(r/2+(c/2)@d**2 if swap else r),len(W),len(S),g
if __name__=='__main__':
    corner=[(0,0,0),(1,1,1),(2,0,0),(1,1,-1)]                  # 0-1, 1-2, 2-3, 3-0 six-sided; 0-2 and 1-3 four-sided
    five=corner+[(1,-1,1)]                                    # touches 0, 2 six-sided and 1 four-sided
    p=1/137.036
    for name,P,walks,R in (('one corner, 4 voxels',corner,([0],[0,1],[0,1,2],[0,1,2,3]),9),('two corners, 5 voxels',five,([0],[0,1],[0,1,2],[0,1,2,3],[4,0,1,2,3],[4,2,1,0,3]),5 if len(sys.argv)<2 else int(sys.argv[1]))):
        for swap in (True,False):
            t=time.time(); e0=None; row=[]
            for w in walks:
                E,F,nw,ns,g=count(P,w,swap,p,R)
                if e0 is None: e0=E
                else: row.append((len(w)-1,HOP*(E-e0),HOP*F))
            print(name,'(%d walls, %d seams)'%(nw,ns),'every wall swaps' if swap else 'walls keep the wire','| walls crossed: counted J, wave formula J:',', '.join('%d: %.1f, %.1f'%x for x in row),'| %.0f s'%(time.time()-t),flush=True)
