# least action (in units of 1/e^2) of a U(1) field on an L^4 net that gives H_W=g5(D_W-M5) a zero level (closes the stack's gap)
import numpy as np, scipy.linalg as sl, sys, time
from scipy.optimize import minimize
L=4; V=L**4
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
Z=np.zeros((2,2));I2=np.eye(2)
gam=[np.block([[Z,-1j*x],[1j*x,Z]]) for x in s]+[np.block([[Z,I2],[I2,Z]]).astype(complex)]
g5=np.diag([1,1,-1,-1]).astype(complex)
assert all(np.allclose(gam[a]@gam[b]+gam[b]@gam[a],2*(a==b)*np.eye(4)) for a in range(4) for b in range(4)) and all(np.allclose(g5@x+x@g5,0) for x in gam)
idx=np.arange(V).reshape(L,L,L,L); fw=np.array([np.roll(idx,-1,mu).ravel() for mu in range(4)])
Pm=[g5@(np.eye(4)-x)/2 for x in gam]  # H hop x->x+mu : -(1-g)/2 U ; hermitian conj handles back
def H(th,M5):
    A=np.zeros((V,4,V,4),complex); r=np.arange(V)
    for mu in range(4):
        A[r,:,fw[mu],:]-= np.exp(1j*th[mu])[:,None,None]*Pm[mu]
    A=A.reshape(4*V,4*V); A=A+A.conj().T
    A[np.arange(4*V),np.arange(4*V)]+=np.tile(np.diag(g5).real*(4-M5),V)
    return A
def low(th,M5,k=3,X=None):
    A=H(th,M5); lu=sl.lu_factor(A,check_finite=False)
    rng=np.random.default_rng(0); X=rng.standard_normal((4*V,6))+0j
    for _ in range(12): X=np.linalg.qr(sl.lu_solve(lu,X,check_finite=False))[0]
    Y=X.conj().T@sl.lu_solve(lu,X,check_finite=False); q,W=np.linalg.eigh((Y+Y.conj().T)/2); i=np.argmax(abs(q)); return 1/q[i],X@W[:,i],np.sort(1/abs(q))
def grad_low(th,v):
    v=v.reshape(V,4); g=np.zeros((4,V))
    for mu in range(4):
        # d/dth of -(v_x^+ P U v_{x+mu}) + cc
        g[mu]=2*np.real(-1j*np.exp(1j*th[mu])*np.einsum('xa,ab,xb->x',v.conj(),Pm[mu],v[fw[mu]]))
    return g
def act(th,kind):
    S=0;g=np.zeros((4,V))
    for m in range(4):
        for n in range(m):
            p=th[m]+th[n][fw[m]]-th[m][fw[n]]-th[n]
            if kind=='cos': S+=np.sum(1-np.cos(p)); d=np.sin(p)
            else: S+=.5*np.sum(p*p); d=p
            g[m]+=d; np.add.at(g[n],fw[m],d); np.add.at(g[m],fw[n],-d); g[n]-=d
    return S,g
def run(seed,M5,kind,amp):
    rng=np.random.default_rng(seed); th=rng.uniform(-amp,amp,(4,V)) 
    x=th.ravel(); 
    for mu in (400,1500,6000):
        def f(x):
            th=x.reshape(4,V); S,g=act(th,kind); l,v,_=low(th,M5); return S+mu*l*l,(g+2*mu*l*grad_low(th,v)).ravel()
        r=minimize(f,x,jac=True,method='L-BFGS-B',options=dict(maxiter=150 if mu<2000 else 60)); x=r.x
        th=x.reshape(4,V); S=act(th,kind)[0]; l,v,e=low(th,M5)
        if S<.1 or abs(l)>.3: break
    ipr=np.sum(np.sum(abs(v.reshape(V,4))**2,1)**2)
    pl=max(np.max(abs((th[m]+th[n][fw[m]]-th[m][fw[n]]-th[n]+np.pi)%(2*np.pi)-np.pi)) for m in range(4) for n in range(m))
    return S,l,ipr,pl
if __name__=="__main__":
    # gradient check
    rng=np.random.default_rng(5); th=rng.uniform(-1,1,(4,V)); l,v,_=low(th,.5); g=grad_low(th,v); t2=th.copy(); t2[1,7]+=1e-5; t1=th.copy(); t1[1,7]-=1e-5
    print("grad check",g[1,7],(low(t2,.5)[0]-low(t1,.5)[0])/2e-5)
    print("free gap",low(np.zeros((4,V)),.5)[2][:3])
    t0=time.time(); M5=float(sys.argv[1]); kind=sys.argv[2]; T=float(sys.argv[3])
    seed=0
    while time.time()-t0<T:
        amp=[np.pi,2.,1.5][seed%3]
        S,l,ipr,pl=run(seed,M5,kind,amp); print("M5",M5,kind,"seed",seed,"amp",round(amp,2),"S*e2=%.3f"%S,"level %.4f"%l,"ipr %.3f"%ipr,"max plaq %.2f"%pl,"exp(-S/e2)=%.1e"%np.exp(-S*10.905),"t=%.0f"%(time.time()-t0),flush=True); seed+=1
