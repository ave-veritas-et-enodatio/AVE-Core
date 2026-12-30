# Road 2: one voxel in full with F(L) as it is. Walls in two sorts (8 six-sided, 6 square), near halves exact; the halves of the ends on it as n3 halves, each cancelled with one elsewhere, which cost wF to turn (exact spin algebra).
import sys,itertools,functools,numpy as np
sys.path.insert(0,'/home/user/audit25/chk')
from own_price import SeaOwn,answers,costs,band
import scipy.linalg as sl
r2=np.sqrt(.5)
# one wall or one end: states (+,-,t1,t0,t-1) for a wall, (s,t1,t0,t-1) for an end; near half s1 of two halves
up,dn=np.eye(2); sz=np.diag([.5,-.5]); sp_=np.array([[0,1.],[0,0]])
S0=r2*(np.kron(up,dn)-np.kron(dn,up)); T1=np.kron(up,up);T0=r2*(np.kron(up,dn)+np.kron(dn,up));Tm=np.kron(dn,dn); B=np.array([S0,T1,T0,Tm]).T
near=lambda o:B.T@np.kron(o,np.eye(2))@B; both=lambda o:B.T@(np.kron(o,np.eye(2))+np.kron(np.eye(2),o))@B
def wall(o):                                   # 4x4 in (s,t) to 5x5 in (+,-,t): s=(+ - -)/sqrt2, dark=(+ + -)/sqrt2
    M=np.zeros((5,5)); u=np.zeros((5,4)); u[0,0]=r2;u[1,0]=-r2;u[2,1]=u[3,2]=u[4,3]=1; return u@o@u.T
W=dict(z=wall(near(sz)),p=wall(near(sp_)),jz=wall(both(sz)),jp=wall(both(sp_))); En=dict(z=near(sz),p=near(sp_),jz=both(sz),jp=both(sp_))
lit=np.zeros((5,5)); lit[0,0]=lit[1,1]=.5; lit[0,1]=lit[1,0]=-.5; lit[2,2]=lit[3,3]=lit[4,4]=1
NO=np.diag([0,0,1.,1,1]);NM=np.diag([0,1.,0,0,0]);X=np.diag([1.,-1,0,0,0]); NT=np.diag([0,1.,1,1])
class Voxel:
    """basis: occupations of 5-state walls (8,6) with at most mx not in +, n3 ends; Jz = M. Returns matrices between the highest-weight states of spin j (with an extra spin half if spin)."""
    def __init__(s,n3,mx=6,extra=False,ns=(8,6)):
        s.n3=n3; s.ns=ns; M2=1 if extra else 0          # twice M
        occ=[o for o in itertools.product(range(mx+1),repeat=8) if sum(o)<=mx and sum(o[:4])<=ns[0] and sum(o[4:])<=ns[1]]
        ends=[e for e in itertools.product(range(n3+1),repeat=3) if sum(e)<=n3]
        sp=(1,-1) if extra else (0,)
        def jz2(o,e,q): return 2*(o[1]-o[3]+o[5]-o[7]+e[0]-e[2])+q
        by={}
        for o in occ:
            for e in ends:
                for q in sp: by.setdefault(jz2(o,e,q),[]).append((o,e,q))
        s.st=by[M2]; s.up=by.get(M2+2,[]); s.dn_=by.get(M2-2,[])
        s.ix={k:i for i,k in enumerate(s.st)}; s.iu={k:i for i,k in enumerate(s.up)}
        s.D=len(s.st)
    def op(s,mats,src,ix,rows):                 # sum of one-object operators; mats=(wall sort 1, wall sort 2, end, extra spin)
        import scipy.sparse as sps
        I=[];J=[];V=[]
        nz=[[(x,y,m[x,y]) for x,y in zip(*np.nonzero(np.abs(m)>1e-14))] if m is not None else [] for m in mats]
        for j,(o,e,q) in enumerate(src):
            for a in (0,1):
                f=[s.ns[a]-sum(o[4*a:4*a+4])]+list(o[4*a:4*a+4])
                for x,y,v in nz[a]:
                    if f[y]==0: continue
                    g=f[:]; am=np.sqrt(g[y]); g[y]-=1; am*=np.sqrt(g[x]+1); g[x]+=1
                    k=(o[:4*a]+tuple(g[1:])+o[4*a+4:],e,q); i=ix.get(k)
                    if i is not None: I.append(i);J.append(j);V.append(v*am)
            f=[s.n3-sum(e)]+list(e)
            for x,y,v in nz[2]:
                if f[y]==0: continue
                g=f[:]; am=np.sqrt(g[y]); g[y]-=1; am*=np.sqrt(g[x]+1); g[x]+=1
                i=ix.get((o,tuple(g[1:]),q))
                if i is not None: I.append(i);J.append(j);V.append(v*am)
            if q and nz[3]:
                for x,y,v in nz[3]:
                    if (y==0)==(q==1):
                        i=ix.get((o,e,1 if x==0 else -1))
                        if i is not None: I.append(i);J.append(j);V.append(v)
        return sps.csr_matrix((V,(I,J)),shape=(rows,len(src)))
    def build(s,extra=False):
        x=(sz,sp_) if extra else (None,None)
        jp=s.op((W['jp'],W['jp'],En['jp'],x[1]),s.st,s.iu,len(s.up))
        # highest-weight states: null space of J+, block by block of conserved numbers
        lab={}
        for i,(o,e,q) in enumerate(s.st): lab.setdefault((o[0],sum(o[1:4]),o[4],sum(o[5:8]),sum(e)),[]).append(i)
        cols=[]
        for L,ii in lab.items():
            a=jp[:,ii]; rr=np.flatnonzero(np.diff(a.indptr)); 
            if len(rr)==0: v=np.eye(len(ii))
            else: v=sl.null_space(a[rr].toarray(),rcond=1e-10)
            for c in v.T: z=np.zeros(s.D); z[ii]=c; cols.append(z)
        s.Q=np.array(cols).T; s.d=s.Q.shape[1]; Q=s.Q
        P=lambda m:Q.T@(m@Q)
        diag=lambda mats:P(s.op(mats,s.st,s.ix,s.D))
        O=None
        s.no=[diag((NO,O,O,O)),diag((O,NO,O,O))]; s.nm=[diag((NM,O,O,O)),diag((O,NM,O,O))]; s.lit=[diag((lit,O,O,O)),diag((O,lit,O,O))]; s.X=[diag((X,O,O,O)),diag((O,X,O,O))]; s.nt=diag((O,O,NT,O))
        # L^2 of the halves on the voxel = Lz^2 + (L+L- + L-L+)/2 ; sectors M+1, M-1 needed. L- from M to M-1, L+ from M to M+1
        idn={k:i for i,k in enumerate(s.dn_)}
        def L2(xt):
            z=s.op((W['z'],W['z'],En['z'],xt[0]),s.st,s.ix,s.D); p=s.op((W['p'],W['p'],En['p'],xt[1]),s.st,s.iu,len(s.up)); m=s.op((W['p'].T,W['p'].T,En['p'].T,None if xt[1] is None else xt[1].T),s.st,idn,len(s.dn_))
            a,b,c=z@Q,p@Q,m@Q; return a.T@a+.5*(b.T@b+c.T@c)
        s.L2=L2((None,None)); s.L2x=L2((sz,sp_)) if extra else None
        return s
def fun(M,F):
    w,v=np.linalg.eigh((M+M.T)/2); return (v*F(np.maximum(w,0)))@v.T,w
@functools.lru_cache(None)
def vox(n3,mx,extra): return Voxel(n3,mx,extra).build(extra)
if __name__=="__main__":
    import time
    for n3,mx in ((3,4),(4,4),(4,5),(4,6)):
        for ex in (False,True):
            t=time.time(); v=vox(n3,mx,ex); w=np.linalg.eigvalsh(v.L2); print(n3,mx,ex,"states",v.D,"multiplets",v.d,"L2 eig",np.round(w[:3],3),w[-1].round(3),"%.1fs"%(time.time()-t),flush=True)
