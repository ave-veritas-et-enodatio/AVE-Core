import networkx as nx, itertools, numpy as np
from srsnet import neighbours, V8
def ball(start,nb,r):
    G=nx.Graph(); front=[start]; seen={start}
    for _ in range(r):
        new=[]
        for p in front:
            for q in nb(p):
                G.add_edge(p,q)
                if q not in seen: seen.add(q); new.append(q)
        front=new
    return G
def diamond(p):
    s=1 if sum(p)%4==0 else -1
    return [tuple(np.add(p,(s*a,s*b,s*c))) for a,b,c in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
def cubic(p): return [tuple(np.add(p,v)) for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
def square(p): return [tuple(np.add(p,v)) for v in ((1,0),(-1,0),(0,1),(0,-1))]
for name,s,nb in (("three-contact net",V8[0],neighbours),("four-port net (diamond)",(0,0,0),diamond),("simple cubic",(0,0,0),cubic),("flat square net",(0,0),square)):
    for r in range(1,9):
        G=ball(s,nb,r)
        if not nx.check_planarity(G)[0]: print(f"{name}: can no longer be drawn flat from {r} steps out ({G.number_of_nodes()} places, {G.number_of_edges()} links)"); break
    else: print(f"{name}: flat at every size tried (8 steps)")
# counter-case: a non-flat circuit does get a swapped partner once ideal transformers are allowed
rng=np.random.default_rng(2); G=nx.complete_bipartite_graph(3,3); E=list(G.edges()); n=6
A=np.zeros((n,len(E)+1)); 
for k,(a,b) in enumerate(E): A[a,k]=1; A[b,k]=-1
A[0,-1]=1; A[3,-1]=-1                       # port across places 0 and 3
A=A[:-1]; u,s,vh=np.linalg.svd(A); B=vh[len(s):]    # rows of B: all loops
w=1.7; kinds=rng.integers(0,3,len(E)); val=rng.uniform(.3,3,len(E))
Z=np.where(kinds==0,val,np.where(kinds==1,1j*w*val,1/(1j*w*val)))
def port(M,Z):       # M i = 0 , v = M^T phi ; branch v = Z i ; unit current pushed through the port branch
    k=len(Z); Y=np.diag(1/Z); a=M[:,:k]; p=M[:,k]
    phi=np.linalg.solve(a@Y@a.T,-p*(-1.0)); return p@phi
z1=port(A,Z); z2=port(B,1/Z)
print("circuit on K3,3 (cannot be drawn flat): Z = %.4f%+.4fj ; swapped partner built with ideal transformers: Z x Z' = %.12f%+.1ej"%(z1.real,z1.imag,(z1*z2).real,(z1*z2).imag))
