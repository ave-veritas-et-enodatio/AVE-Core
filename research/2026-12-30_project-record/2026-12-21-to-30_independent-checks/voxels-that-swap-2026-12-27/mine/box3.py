"""Part 3, box of 4 and 16 corners (one corner cut into four, once and twice), a = -, good walls: what rule does the box show from outside for two ends of different sorts in it at once, if one single corner has c?
Order basis |x,y> = sort 1 at x, sort 2 at y. Sort 2's step counts a c if sort 1 stands at either end of it. Box rule: compare 'sort 1 in by port p, settles, sort 2 in by port q, settles' with the other order: +1 = as c = a, -1 = as c = -a."""
import numpy as np, itertools
def k4(): return 4,[(i,j) for i,j in itertools.combinations(range(4),2)],[0,1,2,3]
def cutagain():
    n=16; E=[]; hub=lambda c,l: 4*c+l
    for c in range(4): E+=[(4*c+i,4*c+j) for i,j in itertools.combinations(range(4),2)]
    port={c:iter([hub(c,1),hub(c,2),hub(c,3)]) for c in range(4)}
    for i,j in itertools.combinations(range(4),2): E.append((next(port[i]),next(port[j])))
    return n,E,[hub(c,0) for c in range(4)]
def swap3(): return 3,[(0,1),(1,2),(0,2)],[0,1,2]
def look(net,ac,t=.75,push=0.,out=True):
    n,E,P=net; h=np.zeros((n,n)); 
    for i,j in E: h[i,j]=h[j,i]=-t
    w,v=np.linalg.eigh(h); phi=np.abs(v[:,0]); H=np.zeros((n*n,n*n)); idx=lambda x,y:x*n+y
    for i,j in E:
        for x in range(n):
            for A,B in ((i,j),(j,i)):
                H[idx(B,x),idx(A,x)]+=-t                                    # sort 1 from A to B, sort 2 at x
                H[idx(x,B),idx(x,A)]+=-t*(ac if x in (A,B) else 1)          # sort 2 from A to B, sort 1 at x
    for x in range(n): H[idx(x,x),idx(x,x)]+=push
    W,V=np.linalg.eigh(H); deg=(W<W[0]+1e-9).sum(); r=[]
    for p in P:
        for q in P:
            A=B=0
            G=V[:,:deg]; sA=np.array([(ac if x==q else 1)*phi[x] for x in range(n)]); a=G.T@np.array([sA[x] if y==q else 0. for x in range(n) for y in range(n)])*phi[p]; b=G.T@np.array([phi[y] if x==p else 0. for x in range(n) for y in range(n)])*phi[q]
            r.append((a@b,np.linalg.norm(a)*np.linalg.norm(b)))
    r=np.array(r); same=(G[[idx(x,x) for x in range(n)]]**2).sum()/deg; return W[0]-2*w[0],deg,same,(r[:,0].min(),r[:,0].max()),(r[:,0].sum()/r[:,1].sum() if r[:,1].sum()>1e-12 else np.nan),r[:,1].mean()*n*n
one=(1,[],[0])
for nm,net in (("one corner",one),("two corners",(2,[(0,1)],[0,1])),("three round a wall",swap3()),("four",k4()),("sixteen",cutagain())):
    for ac in (1,-1):
        e,d,s,r,m,z=look(net,ac); print("%-20s c %s a: the two cost %.4f more than two alone, %d-fold, at one corner together %.3f of the time; box counts the two orders alike by %.3f (+1 as c = a; ports: %.3f to %.3f), strength against free ends %.3f"%(nm,"=" if ac>0 else "= -",e,d,s,m,r[0]/z*net[0]**2 if z else 0,r[1]/z*net[0]**2 if z else 0,z),flush=True)
