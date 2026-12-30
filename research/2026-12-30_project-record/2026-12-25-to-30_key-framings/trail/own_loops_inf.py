# The same small model on an endless foam: what one wall's half turn of b costs the filled vacuum, from the wave table alone (no box walls).
# dE = -(1/pi) * integral over w>0 of log|det(1 - G(iw) V)|, V = the change on that one wall.
import numpy as np
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1])]; I2=np.eye(2); tz=np.diag([1.,-1]); tx=np.array([[0,1.],[1,0]])
six=[np.array(v,float) for v in np.array(np.meshgrid([1,-1],[1,-1],[1,-1])).T.reshape(-1,3)]; four=[2.*s*np.eye(3)[a] for a in range(3) for s in (1,-1)]; NB=six+four
hat=lambda v: v/np.linalg.norm(v)
T=lambda v: -(np.kron(tz,I2)+1j*np.kron(tx,sum(hat(v)[c]*S[c] for c in range(3))))        # end goes from X to X+v
def run(P,n,nw=48):
    # wave numbers: all k with exp(ik.r) on the body-centered points, shifted off the point of rest
    b=np.pi*np.array([[0,1,1],[1,0,1],[1,1,0]],float); g=(np.arange(n)+.5)/n; K=np.array(np.meshgrid(g,g,g)).T.reshape(-1,3)@b
    cs=sum(np.cos(K@v) for v in NB); vec=sum(np.sin(K@v)[:,None]*hat(v)[None] for v in NB)
    def G(w,s,r):                                                                        # (iw - H)^-1 between X+r and X, for H = P tz + s * steps
        a=P-s*cs; q=-s*vec*(-1)                                                          # H_k = (P - s cs) tz + (sign) tx sigma.vec ; checked below against the direct sum
        den=-(w*w+a*a+(q**2).sum(1)); ph=np.exp(1j*K@r)
        M=1j*w*np.eye(4)*(ph/den).mean()+np.kron(tz,I2)*(ph*a/den).mean()+sum(np.kron(tx,S[c])*(ph*qs[:,c]*s/den).mean() for c in range(3))
        return M
    # direct table for the check of signs
    k0=np.array([.3,-.4,.7]); H0=P*np.kron(tz,I2)+sum(T(v)*np.exp(-1j*k0@v) for v in NB)
    sg=None
    for s0 in (1,-1):
        H1=(P-sum(np.cos(k0@v) for v in NB))*np.kron(tz,I2)+s0*np.kron(tx,sum(sum(np.sin(k0@v)*hat(v)[c] for v in NB)*S[c] for c in range(3)))
        if abs(H0-H1).max()<1e-12: sg=s0
    assert sg is not None
    qs=sg*vec
    x,wt=np.polynomial.legendre.leggauss(nw); u=(x+1)/2; wts=wt/2; scale=6.; w=scale*u/(1-u); dw=scale/(1-u)**2*wts
    out=[]
    for v in (six[0],four[0]):
        res=[]
        for phi in (np.pi,np.pi/2):
            tot=0
            for ww,d in zip(w,dw):
                g0=[[None]*2 for _ in range(2)]
                full=np.zeros((16,16),complex)                                           # order: (X,wire1),(X,wire2),(Y,wire1),(Y,wire2)
                for i,ri in enumerate((0*v,v)):
                    for j,rj in enumerate((0*v,v)):
                        e,o=G(ww,1,ri-rj),G(ww,-1,ri-rj)
                        for s in (0,1):
                            for t in (0,1): full[8*i+4*s:8*i+4*s+4,8*j+4*t:8*j+4*t+4]=(e+o)/2 if s==t else (e-o)/2
                V=np.zeros((16,16),complex)
                for s in (0,1):
                    z=np.exp(1j*phi*(1 if s==0 else -1))-1
                    V[8+4*(1-s):12+4*(1-s),4*s:4*s+4]+=z*T(v); V[4*s:4*s+4,8+4*(1-s):12+4*(1-s)]+=np.conj(z)*T(v).conj().T
                tot+=d*np.linalg.slogdet(np.eye(16)-full@V)[1]
            res.append(-tot/np.pi)
        out.append(res)
    return out
if __name__=='__main__':
    import time
    for P,n in ((14.,12),(14.,20),(14.,28),(20.,20),(8.,20)):
        t=time.time(); (a,b),(c,d)=run(P,n); print('price %.1f, %d^3 waves: six-sided wall half turn %.5f, quarter %.5f | four-sided %.5f, %.5f steps | %.0f s'%(P,n,a,b,c,d,time.time()-t),flush=True)
