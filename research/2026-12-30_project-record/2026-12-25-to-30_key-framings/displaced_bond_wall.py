# Does a wall between two displacement patterns on a four-port net hold the two halves?
# Published model (Fu, Kane, Mele 2007): one electron wave on the diamond net, steps of size t,
# second-neighbor steps that turn the spin (lam), and one of the four contacts made shorter or
# longer (dt > 0 or < 0). Slab along that contact's direction, periodic, two walls: +dt | -dt.
import numpy as np
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
sig=[sx,sy,sz]
# diamond: sites A at R, B at R + d_i ; d_1 = (1,1,1)/4 is the displaced contact
d=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4.
a1,a2,a3=d[1]-d[2],d[2]-d[3],d[0]-d[3]      # a1,a2 lie in the plane normal to 111; a3 steps one layer
def H(k2,N,t,dt_layer,lam):
    """layers n=0..N-1, each with A and B, spin. k2 = in-plane crystal momentum (2 components along b1,b2)
    A_n joined to B_n by three plain contacts (d1..d3 shifts) and to B by the displaced contact."""
    k=k2
    dim=4*N; M=np.zeros((dim,dim),complex)
    ix=lambda n,s:4*(n%N)+2*s
    # bookkeeping: position of cell (m1,m2,n): m1 a1 + m2 a2 + n a3. A at cell, B at cell + d[3] (so contact d[3] is inside the cell)
    # contact d[i]: A(cell)->B(cell + (d[i]-d[3]))
    def lat(v):
        c=np.linalg.solve(np.array([a1,a2,a3]).T,v); r=np.rint(c); assert np.allclose(c,r,atol=1e-9); return r.astype(int)
    for n in range(N):
        for i in range(4):
            m=lat(d[i]-d[3]); amp=t+(dt_layer[n] if i==0 else 0.)
            ph=np.exp(1j*(k[0]*m[0]+k[1]*m[1]))
            a=ix(n,0); b=ix(n+m[2],1)
            M[a:a+2,b:b+2]+=amp*ph*s0; M[b:b+2,a:a+2]+=amp*np.conj(ph)*s0
        # second neighbors: A->A by d_i - d_j via B, B->B by -d_i + d_j via A
        for i in range(4):
            for j in range(4):
                if i==j: continue
                v=d[i]-d[j]; m=lat(v); ph=np.exp(1j*(k[0]*m[0]+k[1]*m[1]))
                # i (8 lam /a^2) s.(d1 x d2), d1,d2 the two contacts traversed in order; a=1
                cA=np.cross(d[i],-d[j]);  # A -> B along d_i, then B -> A along -d_j
                cB=np.cross(-d[j],d[i]);  # B -> A along -d_j, then A -> B along d_i   (net same v)
                SA=sum(cA[q]*sig[q] for q in range(3)); SB=sum(cB[q]*sig[q] for q in range(3))
                a=ix(n,0); a2_=ix(n+m[2],0); b=ix(n,1); b2_=ix(n+m[2],1)
                M[a:a+2,a2_:a2_+2]+=1j*8*lam*SA*ph
                M[b:b+2,b2_:b2_+2]+=1j*8*lam*SB*ph
    assert np.allclose(M,M.conj().T,atol=1e-9)
    return M
if __name__=="__main__":
    t,lam=1.,0.125; N=48
    half=N//2
    for dt in (0.4,):
        prof=np.array([dt if n<half else -dt for n in range(N)])
        # the three points where the bulk gap closes at dt=0 project to three edge middles of the surface zone
        pts={'M1':(np.pi,0.),'M2':(0.,np.pi),'M3':(np.pi,np.pi),'center':(0.,0.)}
        for nm,k in pts.items():
            w=np.linalg.eigvalsh(H(k,N,t,prof,lam)); w=np.sort(abs(w))
            print('walls +%.1f|-%.1f'%(dt,dt),nm,'lowest rates',np.round(w[:10],5))
        flat=np.full(N,dt)
        for nm,k in pts.items():
            w=np.sort(abs(np.linalg.eigvalsh(H(k,N,t,flat,lam))))
            print('no wall, all +',nm,np.round(w[:4],4))
        # no turning of the spin
        for nm,k in pts.items():
            w=np.sort(abs(np.linalg.eigvalsh(H(k,N,t,prof,0.))))
            print('walls, steps leave spin alone',nm,np.round(w[:6],4))
