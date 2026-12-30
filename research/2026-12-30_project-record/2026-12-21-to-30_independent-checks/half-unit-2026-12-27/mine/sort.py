"""Very many kinds at once, net of four ports, L^3 cells closed on themselves. The half units' state is any orthogonal matrix O (4 vectors a corner, A to B); seam strength chi = v_a.O.v_a.
Find the lowest level a corner and kind from many random starts: does it stay 'all seams alike' as the angle leaves 120? cost: f = chi^2 (costly electron, level -const*sum chi^2) or the light electron's full level."""
import numpy as np, sys
from many import V,tet,sig,isy,s,E as Eu
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
L=int(sys.argv[1]); x=float(sys.argv[2]); t=.75; nst=int(sys.argv[3]); N=L**3
idx=lambda c:(c[0]%L)*L*L+(c[1]%L)*L+c[2]%L
cells=[(i,j,k) for i in range(L) for j in range(L) for k in range(L)]
R=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
sm=np.array([(idx(c),idx(tuple(np.add(c,r))),a) for c in cells for a,r in enumerate(R)])   # A, B, a
bm=[np.tensordot(n,sig,1)@isy for n in tet]
def level(chi):
    if x>50: return -(chi**2).sum()/(2*N), -2*chi
    H=np.zeros((8*N,8*N),complex)
    for (A,B,a),c in zip(sm,chi):
        ea,eb=slice(4*A,4*A+2),slice(4*N+4*B,4*N+4*B+2); pa,pb=slice(4*A+2,4*A+4),slice(4*N+4*B+2,4*N+4*B+4)
        H[ea,eb]+=-t*c*np.eye(2); H[pa,pb]+=t*c*np.eye(2); H[ea,pb]+=c*bm[a]; H[pa,eb]+=(-c*bm[a]).conj().T
    H+=H.conj().T; H[np.diag_indices(8*N)]=np.tile([x,x,-x,-x],2*N)
    w,u=np.linalg.eigh(H); u=u[:,w<0]; P=u@u.conj().T   # <i|P|j>
    g=np.empty(len(chi))
    for q,((A,B,a),c) in enumerate(zip(sm,chi)):
        ea,eb=slice(4*A,4*A+2),slice(4*N+4*B,4*N+4*B+2); pa,pb=slice(4*A+2,4*A+4),slice(4*N+4*B+2,4*N+4*B+4)
        g[q]=2*np.real(-t*np.trace(P[eb,ea])+t*np.trace(P[pb,pa])+np.trace(bm[a]@P[pb,ea])+np.trace((-bm[a]).conj().T@P[eb,pa]))
    return (w[w<0].sum()+4*x*N)/(2*N), g
def field(g,v):
    M=np.zeros((4*N,4*N))
    for (A,B,a),q in zip(sm,g): M[4*A:4*A+4,4*B:4*B+4]+=q*np.outer(v[a],v[a])
    return M
def chi(O,v): return np.array([v[a]@O[4*A:4*A+4,4*B:4*B+4]@v[a] for A,B,a in sm])
def run(v,O,mx=400):
    e0=9
    for it in range(mx):
        c=chi(O,v); e,g=level(c)
        if abs(e-e0)<1e-9: break
        e0=e; U,W,Vt=np.linalg.svd(field(g,v)); O=-U@Vt
    return e,c,W.min()
if __name__=="__main__":
    print("L",L,"price",x)
    for d in (1,20,30,40,50,60,70,80,90,105,120,135,150,165):
        v=V(np.radians(d)); out=[]
        # start 1: all alike
        e,c,w=run(v,-np.linalg.svd(field(-np.ones(4*N),v))[0]@np.linalg.svd(field(-np.ones(4*N),v))[2]); al=(e,np.abs(c).min(),np.abs(c).max())
        for k in range(nst):
            q=np.linalg.qr(rng.normal(size=(4*N,4*N)))[0]; e,c,w=run(v,q); out.append((e,np.abs(c).min(),np.abs(c).max(),(c<0).mean()))
        out.sort(); print("phi %4d  alike %.5f (seams %.3f..%.3f)   best of %d starts %.5f (seams %.3f..%.3f)  next %.5f"%(d,*al,nst,*out[0][:3],out[min(2,nst-1)][0]),flush=True)
