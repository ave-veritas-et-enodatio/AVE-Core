from nc import *
def loops(b,mx=4):
    """closed ways through different corners, up to mx seams: list of (corner,seam-in,seam-out) as slots"""
    out=[]; seen=set(); adj={c:[] for c in range(b.NC)}
    for q,(i,j,ai,aj) in enumerate(b.seams): adj[i].append((q,j)); adj[j].append((q,i))
    def rec(path,cs):
        c=cs[-1]
        for q,d in adj[c]:
            if q in path: continue
            if d==cs[0] and len(path)>=1:
                k=frozenset(path+[q])
                if k not in seen: seen.add(k); out.append((path+[q],cs[:]))
            elif d not in cs and len(path)+1<mx: rec(path+[q],cs+[d])
    for c in range(b.NC): rec([],[c])
    return out
def ringop(b,v,loop):
    """expectation of the ring sign: trip of a test end round the loop, on the bodies and marks alone"""
    path,cs=loop; V=v.reshape(b.shape); par=np.zeros(len(b.occ),int)
    for c in range(b.NC): par|=(np.array([bin(x).count('1')&1 for x in (b.occ>>(4*c))&15]))<<c
    nnt=[q for q in range(b.NS) if b.bit[q]>=0]; mask=sum(1<<b.bit[q] for q in path if b.bit[q]>=0); h=np.arange(1<<b.NC); tot=0; sl={}
    for q,(i,j,ai,aj) in enumerate(b.seams): sl[q,i]=ai; sl[q,j]=aj
    E={}
    for p in np.unique(par):
        S=b.lit[p].astype(int); sg=np.ones((1<<b.nb,1<<b.NC))
        for k,c in enumerate(cs):
            qi,qo=path[k-1],path[k]; a,o=sl[qi,c],sl[qo,c]; L=sum(((S>>b.seamof[c,z])&1)<<z for z in range(4)); e=b.eps[c,a,L]*b.eps[c,o,L^(1<<a)]; sg*=np.where((h[None]>>c)&1,e[:,None],1)
        w=V[par==p]; W=w[:,np.arange(1<<b.nb)^mask]   # value at source n^mask -> n ; sign evaluated at source
        s2=sg[np.arange(1<<b.nb)^mask]; tot+=np.vdot(w,W*s2)
    return tot
if __name__=="__main__":
    b=Piece(*ports(2,(0,0,1,1)),Q=0,mx=4); x=float(sys.argv[1]); LP=loops(b,4); print(len(LP),"rings",[len(l[0]) for l in LP])
    for T in (0.,.05,.1,.2,.3,.4,.5,.7,1.,1.5,3.):
        w,u=b.low(T,x,F=15 if T==0 else None,k=2,tol=1e-7); r=[abs(ringop(b,u[:,0],l)) for l in LP]; print("x %g T %.2f E %.5f gap %.4f plain %.4f  rings of 2: %s  rings of 4: %.4f..%.4f"%(x,T,w[0],w[1]-w[0],b.share(u[:,0]).mean(),np.round([z for z,l in zip(r,LP) if len(l[0])==2],3),*(lambda z:(min(z),max(z)))([z for z,l in zip(r,LP) if len(l[0])==4])),flush=True)
