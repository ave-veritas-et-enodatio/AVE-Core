from clicks import *
print("\n---- phases and slipping")
hs=lambda phi: 0
for phi in (120,118,113,107,92):
    A,B=T(n[0],phi),T(n[1],phi); x,y=A@B@A,A@B; r=A.copy()
    print("turn %d: off by: braid rule %.3f, (ABA)^2 against (AB)^3 %.3f, three clicks against a full turn %.3f, exclusion (a then b back, real part) %.3f"%(phi,np.abs(A@B@A-B@A@B).max(),np.abs(x@x-y@y@y).max(),np.abs(A@A@A+I).max(),np.trace(D(A)@B).real/2))
print("both rules at once, exclusion cos g = -cot^2(phi/2) and braid cos g = cos phi/(1-cos phi):",[p for p in range(1,360) if abs(-1/np.tan(np.radians(p)/2)**2-np.cos(np.radians(p))/(1-np.cos(np.radians(p))))<1e-9])
# what paths can an end run at a corner: forward and back in turn. Elements and their orders
G=group([D(Q[a])@Q[b] for a,b in itertools.permutations(range(4),2)]); od=lambda g: next(k for k in range(1,30) if eq(np.linalg.matrix_power(g,k),I)); print("orders of all closed-parity paths",sorted(od(g) for g in G),"| of all 24 turns",sorted(od(g) for g in group(Q)))
# three ports: every pair obeys the braid rule, none commute
print("pairs that commute among the four clicks:",sum(eq(Q[a]@Q[b],Q[b]@Q[a]) for a,b in itertools.combinations(range(4),2)))
# two whole lines through one corner on four different ports, for each split; and as steps of an end
for (a,b),(c,d) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
    X,Y=D(Q[a])@Q[b],D(Q[c])@Q[d]; print("split",a,b,"|",c,d,"product",np.round((X@Y)[0,0],6),"commute",eq(X@Y,Y@X))
# flow of a half unit about a seam on its own three-sphere: rates 1:-1
print("a half unit turning about a seam: its two numbers turn at rates", np.round(np.angle(np.linalg.eigvals(T(n[0],1.)))/np.radians(1.),3))
# Kauffman bracket, trefoil against plain ring at A=1 and A=i
import itertools as it
def bracket(pd,A):
    tot=0; d=-A**2-A**-2
    for s in it.product((0,1),repeat=len(pd)):
        par={}
        def f(x):
            par.setdefault(x,x)
            while par[x]!=x: x=par[x]
            return x
        for (i,j,k,l),z in zip(pd,s):
            for p,q in (((i,j),(k,l)) if z==0 else ((i,l),(j,k))): par[f(p)]=f(q)
        loops=len({f(x) for c in pd for x in c}); tot+=A**(len(pd)-2*sum(s))*d**(loops)
    return tot
tre=[(1,5,2,4),(3,1,4,6),(5,3,6,2)]; curl=[(1,2,2,1)]
for A in (1,-1,1j,np.exp(1j*np.pi/12)): print("A",np.round(A,3),"ring",np.round(-A**2-A**-2,3),"curl / ring",np.round(bracket(curl,A)/(-A**2-A**-2),3),"knotted ring / ring",np.round(bracket(tre,A)/(-A**2-A**-2),3))
