"""One corner of a foam whose every wall sends wire 1 to (minus) wire 2. Nodes (voxel, wire); links (v,1)-(w,2) only: the double cover of four mutual neighbors, a cube graph.
Lines E on 12 links, whole numbers plus an offset laid by the gyrators.  Coils only at the 4 seams: rings of six links, twice round a seam.
H = (g/2) sum E^2 - (1/g') sum cos(ring).  Film run backwards: E -> -(E with wires traded).  Is the lowest state of an end single?"""
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sl
V=range(4); links=[(a,b) for a in V for b in V if a!=b]            # link (a,1)->(b,2)
idx={l:i for i,l in enumerate(links)}
def walk(nodes):                                                    # closed or open walk of (voxel,wire)
    e=np.zeros(12)
    for (a,i),(b,j) in zip(nodes[:-1],nodes[1:]):
        assert i!=j and a!=b
        if i==1: e[idx[(a,b)]]+=1
        else: e[idx[(b,a)]]-=1
    return e
def ring(b,c,d): return walk([(b,1),(c,2),(d,1),(b,2),(c,1),(d,2),(b,1)])
seams=[(0,1,2),(0,3,1),(1,3,2),(0,2,3)]
R=np.array([ring(*s) for s in seams])
print("sum of the four rings:",R.sum(0).astype(int),"rank",np.linalg.matrix_rank(R))
Tm=np.zeros((12,12))                                                # film backwards: E(a1->b2) -> -E(a2->b1) = +E(b1->a2)
for (a,b),i in idx.items(): Tm[i,idx[(b,a)]]=1
print("rings under a film run backwards:",[int(x) for x in (R@Tm.T*R).sum(1)/6],"(each goes to itself up to the sense in which E counts)")
odd=lambda E: np.array([E[idx[(a,b)]]+0 - (-E[idx[(b,a)]])*1 for a,b in itertools.combinations(V,2)])   # e1 - e2 on a wall
print("change of the two wires' difference on each wall by a ring:",np.abs(np.array([odd(r) for r in R])).max(), "(by the sum:",np.abs(np.array([[r[idx[(a,b)]]-r[idx[(b,a)]] for a,b in itertools.combinations(V,2)] for r in R])).max(),")")
def levels(E0,g,N=7,k=4):
    rng=range(-N,N+1); st=[m+(0,) for m in itertools.product(rng,repeat=3)]
    pos={m:i for i,m in enumerate(st)}; n=len(st)
    M=np.array(st,float); E=E0+M@R; diag=g/2*(E**2).sum(1)
    r=[];c=[]
    for m,i in pos.items():
        for s in range(3):
            q=list(m); q[s]+=1; j=pos.get(tuple(q))
            if j is not None: r.append(i);c.append(j)
        j=pos.get((m[0]-1,m[1]-1,m[2]-1,0))                          # fourth ring = minus the other three
        if j is not None: r.append(i);c.append(j)
    J=1/g; A=sp.coo_matrix((-J/2*np.ones(len(r)),(r,c)),shape=(n,n)); H=(A+A.T+sp.diags(diag)).tocsr()
    return np.sort(sl.eigsh(H,k=k,which="SA")[0])
f=walk([(0,1),(1,2),(2,1),(0,2)]); b=walk([(0,1),(2,2),(1,1),(0,2)])
print("one way minus the other = ring of the seam:",np.allclose(f-b,R[0]), "; backwards film trades them:",np.allclose(Tm@f,b))
for name,E0 in (("offset a half (two ways alike)",f),("offset nought (one way)",(f+b)/2)):
    for g in (3.0,1.5,0.8,0.4):
        l=levels(E0,g); print("%-32s push %.2f : lowest two part by %.4f , next %.4f"%(name,g,l[1]-l[0],l[2]-l[0]))
