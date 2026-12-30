"""As uneven.py, with the coils too, and a stretched box. 1/mu = sum over seams of (seam length / triangle area) * a a / V, a = area vector of the triangle of the three middles.
Pace of long light from both sums: for a wave along q and field E: solve q x (1/mu (q x E)) = w^2 eps E."""
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('uneven.py').read().split("for name,h in")[0])
# seams: each edge of the 14 walls round voxel 0, middles of three voxels
allf=[(l,v) for l,v in faces]
def seams():
    d={}
    for w,(l,v) in enumerate(allf):
        for i in range(len(v)):
            p,q=v[i],v[(i+1)%len(v)]; key=tuple(np.round((p+q)/2,6)); d.setdefault(key,[]).append((w,p,q))
    out=[]
    for k,z in d.items():
        assert len(z)==2
        (w1,p,q),(w2,_,_)=z; out.append((allf[w1][0],allf[w2][0],p,q))
    return out
SE=seams(); 
SEid=[]
for l1,l2,p,q in SE: SEid.append((l1,l2,idx(p),idx(q)))
def mats(x,M=np.eye(3)):
    """M stretches the lattice; x given in stretched space"""
    pr=prim@M; b=x[:3*nb].reshape(-1,3); m=x[3*nb:].reshape(-1,3); E={True:np.zeros((3,3)),False:np.zeros((3,3))}; At=[]; tilt=[]
    for w,(l,ids) in enumerate(W):
        l=l@M; q=np.array([b[k]+s@pr for k,s in ids]); r=np.roll(q,-1,0); t=np.cross(q-m[w],r-m[w])/2; s=t.sum(0); nn=l/np.linalg.norm(l)
        A=np.linalg.norm(t,axis=1).sum(); At.append(A); E[True]+=A*np.linalg.norm(l)*np.outer(nn,nn); E[False]+=abs(s@nn)*np.linalg.norm(l)*np.outer(nn,nn); tilt.append(np.degrees(np.arccos(min(1,abs(s@nn)/np.linalg.norm(s)))))
    K=np.zeros((3,3))
    for l1,l2,(k1,s1),(k2,s2) in SEid:
        a_=np.cross(l1@M,l2@M)/2; L=(b[k2]+s2@pr)-(b[k1]+s1@pr); na=a_/np.linalg.norm(a_); K+=np.linalg.norm(L)*np.linalg.norm(a_)*np.outer(na,na)/3
    return E,K,np.array(At),np.array(tilt)
def settle(T,M,x):
    f=lambda x:(T*mats(x,M)[2]).sum()
    def g(x,h=1e-5):
        r=np.zeros_like(x)
        for i in range(len(x)):
            e=np.zeros_like(x);e[i]=h; r[i]=(f(x+e)-f(x-e))/(2*h)
        return r
    r=minimize(f,x,jac=g,method='BFGS',options=dict(gtol=1e-8,maxiter=300)); return r.x
def pace(E,K,q):
    q=np.array(q)/np.linalg.norm(q); X=np.array([[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]]); A=X.T@K@X
    w=np.linalg.eigvals(np.linalg.solve(E,A)); return np.sqrt(np.sort(w.real)[1:])
E,K,A,t=mats(x0); print('start eps',np.diag(E[False]),'1/mu',np.diag(K))
nz=(np.abs(n[:,2])>.99).astype(float)
def show(name,T,M):
    x=np.concatenate([(x0[:3*nb].reshape(-1,3)@M).ravel(),(x0[3*nb:].reshape(-1,3)@M).ravel()]); y=settle(T,M,x); E,K,A,t=mats(y,M)
    print(name,'\n  tilt',t.round(3)); 
    for tr in (False,True): print('  ','true ' if tr else 'seen ','eps-1 %',np.round(100*(np.diag(E[tr])-1),3),'1/mu-1 %',np.round(100*(np.diag(K)-1),3),'pace-1 % along z',np.round(100*(pace(E[tr],K,[0,0,1])-1),3),'along x',np.round(100*(pace(E[tr],K,[1,0,0])-1),3),'along 45',np.round(100*(pace(E[tr],K,[1,0,1])-1),3))
show('z squares pull 1% harder',1+.01*nz,np.eye(3))
show('all by nz^2, 1%',1+.01*n[:,2]**2,np.eye(3))
s=1.01; show('box stretched 1% along z, room kept, walls all alike',np.ones(7),np.diag([s**-.5,s**-.5,s]))
s=1.001; show('box stretched 0.1% along z, room kept',np.ones(7),np.diag([s**-.5,s**-.5,s]))
