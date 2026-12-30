"""Sum over connected pieces. Open pieces of a net with four seams a corner at 109.47 degrees, all with up to 5 seams, all states (charge 0), four ways, positron's step both signs; flat walls.
Which way the seams at the two ends of a seam are turned: tested (path3)."""
import ctypes, sys, itertools, collections, functools, time
from ed import *
lib=ctypes.CDLL('./mvq.so'); FAIR=[(-1,-1,-1),(1,-1,1),(-1,-1,1),(1,-1,-1)]; nm=lambda w: "".join("+-"[z<0] for z in w)
@functools.lru_cache(None)
def states(N):
    pc=np.array([bin(k).count("1")-0 for k in range(16)]); q=np.array([(k&1)+(k>>1&1)-(k>>2&1)-(k>>3&1) for k in range(16)]); s=np.arange(16**N,dtype=np.uint32); c=np.zeros(len(s),np.int8)
    for i in range(N): c+=q[(s>>(4*i))&15].astype(np.int8)
    st=s[c==0]; at=np.full(16**N,-1,np.int32); at[st]=np.arange(len(st)); return st,at
def level(N,seams,u,way,x,t,eta,quarter=0,tol=1e-9):
    st,at=states(N); D=len(st); I=np.array([s[0] for s in seams],np.int32); J=np.array([s[1] for s in seams],np.int32); M=np.array([np.tensordot(np.array(s[2],float),sig,1)@isy for s in seams],complex).ravel().copy(); U=np.array(u,float); P=ctypes.c_void_p; p=lambda z: z.ctypes.data_as(P); d=ctypes.c_double
    def f(v):
        v=np.ascontiguousarray(v.reshape(-1),complex); y=np.empty(D,complex); lib.mvq(ctypes.c_long(D),p(st),p(at),N,len(seams),p(I),p(J),p(U),p(M),d(t),d(eta),d(x),*way,quarter,p(v),p(y)); return y
    if D<=70: H=np.array([f(e) for e in np.eye(D,dtype=complex)]).T; assert np.allclose(H,H.conj().T); return np.linalg.eigvalsh(H)[0]
    v=np.zeros(D,complex); v[0]=1; v=f(f(v))*.02/x-.2*f(v)/x*3+v; v/=np.linalg.norm(v); al,be=[],[]; w0=np.zeros(D,complex); e0=9
    for k in range(120):                                              # plain Lanczos, ground level only
        w=f(v); a=np.vdot(v,w).real; w-=a*v+(be[-1] if be else 0)*w0; al.append(a); b=np.linalg.norm(w); e=np.linalg.eigvalsh(np.diag(al)+np.diag(be,1)+np.diag(be,-1))[0]
        if abs(e-e0)<tol: break
        e0=e; be.append(b); w0,v=v,w/b
    return e
def tree_dirs(edges,N,twist=0.):
    """directions for a tree with four seams a corner: every corner a rotated or mirrored tetrahedron; cis (twist 0) at every seam"""
    nb=collections.defaultdict(list)
    for a,b in edges: nb[a].append(b); nb[b].append(a)
    legs={0:[np.array(v) for v in tet]}; used={0:{}}; out={}; todo=[0]; seen={0}
    while todo:
        a=todo.pop(0)
        for b in nb[a]:
            if b in seen: continue
            l=next(k for k in range(4) if k not in used[a].values()); used[a][b]=l; n=legs[a][l]; out[a,b]=n
            c,s=np.cos(twist),np.sin(twist); R=lambda v: v*c+np.cross(n,v)*s+n*(n@v)*(1-c)
            legs[b]=[R(v-2*(v@n)*n) for v in legs[a]]; used[b]={a:l}; seen.add(b); todo.append(b)
    return [(a,b,n) for (a,b),n in out.items()]
def canon(edges):
    nb=collections.defaultdict(list)
    for a,b in edges: nb[a].append(b); nb[b].append(a)
    enc=lambda v,p: "("+"".join(sorted(enc(w,v) for w in nb[v] if w!=p))+")"
    return min(enc(v,None) for v in nb)
def tree_counts(nmax):
    """pieces per corner of the endless tree, by shape: all pieces holding the root, each counted 1/(its corners)"""
    cnt=collections.defaultdict(float); ex={}; level_=[frozenset()]; nbr=lambda v: ([v+(k,) for k in range(4 if v==() else 3)]+([v[:-1]] if v else []))
    cur={frozenset([frozenset([(),(k,)])]) for k in range(4)}
    for n in range(1,nmax+1):
        for g in cur:
            e=[tuple(x) for x in g]; c=canon(e); cnt[n,c]+=1/(n+1)
            if c not in ex:
                ids={}; [ids.setdefault(v,len(ids)) for x in e for v in x]; ex[c]=[(ids[a],ids[b]) for a,b in e]
        if n==nmax: break
        new=set()
        for g in cur:
            for v in {v for x in g for v in x}:
                for w in nbr(v):
                    x=frozenset([v,w])
                    if x not in g: new.add(g|{x})
        cur=new
    return cnt,ex
def subtrees(edges):
    """all connected proper pieces, by shape"""
    c=collections.Counter(); E=list(edges)
    for r in range(1,len(E)):
        for sub in itertools.combinations(E,r):
            vs={v for x in sub for v in x}
            if len(vs)!=r+1: continue
            seen={sub[0][0]}; go=True
            while go:
                go=False
                for a,b in sub:
                    if (a in seen)!=(b in seen): seen|={a,b}; go=True
            if len(seen)==len(vs): c[r,canon(sub)]+=1
    return c
def sums(nmax,way,eta,x,t,say=False,store={}):
    cnt,ex=CE; W={}; out=[]
    for n in range(1,nmax+1):
        tot=0
        for (m,c),k in cnt.items():
            if m!=n: continue
            e=ex[c]; E=level(n+1,tree_dirs(e,n+1),[1]*n,way,x,t,eta); W[n,c]=E-sum(W[z]*q for z,q in subtrees(e).items()); tot+=k*W[n,c]
        out.append(tot)
    return out,W
if __name__=="__main__":
    x,t,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); CE=tree_counts(n); print("shapes and pieces a corner:",{k[0]:round(sum(v for q,v in CE[0].items() if q[0]==k[0]),3) for k in CE[0]},flush=True)
    e=[(0,1),(1,2),(2,3)]
    for w in FAIR: print("path of three seams, end seams in line or turned by 60 degrees:",nm(w),*["%.7f"%level(4,tree_dirs(e,4,tw),[1]*3,w,x,t,1) for tw in (0,np.pi/3)],flush=True)
    for w in FAIR:
        for eta in (1,-1):
            t0=time.time(); o,W=sums(n,w,eta,x,t); print("x %g %s eta %+d by number of seams"%(x,nm(w),eta),np.round(o,5),"sum %.5f"%sum(o),"%.0f s"%(time.time()-t0),"| shapes of most seams",{k[1]:round(v,5) for k,v in W.items() if k[0]==n},flush=True)
