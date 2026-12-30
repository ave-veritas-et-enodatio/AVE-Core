"""Two dials a port at right angles, positron's = r x electron's, r = +-1 at each port: electron step s, positron step s r_i r_j, pair (e at i, p at j) s r_j, pair (e at j, p at i) s r_i. Very many kinds. Lowest over s and r (greedy from many starts)."""
import sys; from whole import nets; from ff import *
import ff, itertools
_o=ff.FF.__init__
def _i(s,*a,**k): k['tp']=.75; _o(s,*a,**k)
ff.FF.__init__=_i   # the author's sign of the positron's step everywhere
f=nets(sys.argv[1]); NC,NS=f.NC,len(f.seams); rng=np.random.default_rng(0)
parts=[]
for ix,L in f.loc:
    m=[np.zeros((8,8),complex) for _ in range(4)]; m[0][0:4,0:4]=L[0:4,0:4]; m[1][4:8,4:8]=L[4:8,4:8]; m[2][0:2,6:8]=L[0:2,6:8]; m[2][6:8,0:2]=L[6:8,0:2]; m[3][2:4,4:6]=L[2:4,4:6]; m[3][4:6,2:4]=L[4:6,2:4]; assert abs(sum(m)-L).max()<1e-12; parts.append(m)
def E(s,ri,rj):
    h=np.zeros((2*f.n,2*f.n),complex); h[np.arange(f.n),np.arange(f.n)]=f.x; h[np.arange(f.n,2*f.n),np.arange(f.n,2*f.n)]=-f.x
    for e,(ix,_) in enumerate(f.loc): m=parts[e]; h[np.ix_(ix,ix)]+=s[e]*(m[0]+ri[e]*rj[e]*m[1]+rj[e]*m[2]+ri[e]*m[3])
    w=np.linalg.eigvalsh(h); return (w[:f.n].sum()+f.n*f.x)/NC
best=9; one=9
for t in range(int(sys.argv[2])):
    y=rng.choice([1.,-1.],(3,NS)); 
    if t%2: y[1:]=1
    e=E(*y); ch=1; mv=[(a,k) for a in (range(1) if t%2 else range(3)) for k in range(NS)]
    while ch:
        ch=0
        for q in rng.permutation(len(mv)):
            a,k=mv[q]; y[a,k]*=-1; g=E(*y)
            if g<e-1e-10: e=g; ch=1
            else: y[a,k]*=-1
    if t%2: one=min(one,e)
    else: best=min(best,e)
print(sys.argv[1],"one dial %.5f"%one,"two dials, signs free %.5f"%best,"share of ports turned over %.2f"%((y[1:]<0).mean()))
