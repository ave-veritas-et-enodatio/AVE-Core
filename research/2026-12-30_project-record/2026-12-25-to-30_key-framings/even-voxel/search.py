# Downhill search over wall signs on Kelvin's foam, one kind. Gain a voxel = (sum of singular values of q - 2nE)/n ; higher = lower energy.
import numpy as np, itertools, time, sys
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
def net(L):
    pos=[(2*i+c,2*j+c,2*k+c) for i in range(L) for j in range(L) for k in range(L) for c in (0,1)]
    ix={p:i for i,p in enumerate(pos)}; W=[]
    half=[d for d in itertools.product((1,-1),repeat=3) if d[0]>0]+[(2,0,0),(0,2,0),(0,0,2)]
    for p,i in ix.items():
        for d in half:
            j=ix[tuple((np.array(p)+d)%(2*L))]; W.append((i,j,np.array(d,float),0 if abs(d[0])==1 else 1))
    return len(pos),W
def mats(n,W,r,t):
    T=[]
    for i,j,d,c in W:
        nn=d/np.linalg.norm(d); S=nn[0]*sx+nn[1]*sy+nn[2]*sz
        T.append((i,j,t[c]*(-r*np.eye(2)+S),t[c]*(-r*np.eye(2)-S)))     # j<-i and i<-j
    return T
def build(n,T,s,E):
    q=E*np.eye(2*n,dtype=complex)
    for (i,j,a,b),x in zip(T,s):
        q[2*j:2*j+2,2*i:2*i+2]+=x*a; q[2*i:2*i+2,2*j:2*j+2]+=x*b
    return q
def gain(q,n,E): return (np.linalg.svd(q,compute_uv=False).sum()-2*n*E)/n
def grad(q,T,n):
    U,S,V=np.linalg.svd(q); P=(U@V).conj()          # d(sum sv) = Re tr((UV)^H dq)
    g=np.array([np.real((P[2*j:2*j+2,2*i:2*i+2]*a).sum()+(P[2*i:2*i+2,2*j:2*j+2]*b).sum()) for i,j,a,b in T])
    return S.sum(),g
if __name__=='__main__':
    L=int(sys.argv[1]); r=.85; t=(1.,1.); E=14*r; seed=int(sys.argv[2]); n,W=net(L); T=mats(n,W,r,t); w=len(W)
    t0=time.time(); one=np.ones(w); base=gain(build(n,T,one,E),n,E); print('voxels',n,'walls',w,'all right',round(base,4))
    for c,name in ((0,'hexagon'),(1,'square')):
        k=[x for x in range(w) if W[x][3]==c][0]; s=one.copy(); s[k]=-1; print('one',name,'turned over costs',round((base-gain(build(n,T,s,E),n,E))*n,4),'pairs a kind')
    rng=np.random.default_rng(seed)
    print('random signs',np.round([gain(build(n,T,rng.choice([-1.,1.],w),E),n,E) for _ in range(4)],4))
    # downhill: turn over the walls that the slope says gain most, keep only if the sum really goes up
    seams=None
    for trial in range(int(sys.argv[3])):
        s=rng.choice([-1.,1.],w); cur,g=grad(build(n,T,s,E),T,n)
        while True:
            order=np.argsort(g*s)          # turning wall k over changes the sum by about -2 s g
            done=False
            for m in (64,32,16,8,4,2,1):
                s2=s.copy(); ks=[k for k in order[:m] if g[k]*s[k]<0]
                if not ks: continue
                s2[ks]*=-1; new,g2=grad(build(n,T,s2,E),T,n)
                if new>cur+1e-9: s,cur,g=s2,new,g2; done=True; break
            if not done:
                for k in order[:40]:       # one at a time, second order counts
                    s2=s.copy(); s2[k]*=-1; new=np.linalg.svd(build(n,T,s2,E),compute_uv=False).sum()
                    if new>cur+1e-9: s=s2; cur,g=grad(build(n,T,s,E),T,n); done=True; break
            if not done: break
            if time.time()-t0>100: break
        print('downhill',trial,'gain',round((cur-2*n*E)/n,4),'under the right one by',round(base-(cur-2*n*E)/n,4),f'{time.time()-t0:.0f}s',flush=True)
        if time.time()-t0>95: break
