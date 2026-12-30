"""Energy handed over through links (Hotta 2008; smallest case, two parts). Exact 4 x 4 matrices.
H = h Z_A + h Z_B + 2k X_A X_B + constants, so that the resting state has zero energy, and zero in each of the three terms.
A is read (X), which costs energy. The outcome goes to B by an ordinary signal. B turns accordingly and gives energy up."""
import numpy as np
from scipy.optimize import minimize_scalar
I=np.eye(2); X=np.array([[0,1],[1,0.]]); Z=np.diag([1.,-1.]); Y=np.array([[0,-1j],[1j,0]])
def run(h,k):
    q=np.sqrt(h*h+k*k)
    HA=np.kron(h*Z,I)+h*h/q*np.eye(4); HB=np.kron(I,h*Z)+h*h/q*np.eye(4); V=2*k*np.kron(X,X)+2*k*k/q*np.eye(4); H=HA+HB+V
    e,U=np.linalg.eigh(H); g=U[:,0]; r0=np.outer(g,g.conj())
    chk=[np.trace(r0@O).real for O in (H,HA,HB,V)]
    P=[np.kron((I+s*X)/2,I) for s in (1,-1)]
    EA=sum(np.vdot(p@g,H@(p@g)).real for p in P)
    def after(th,sig=(1,-1)):
        R=np.zeros((4,4),complex)
        for p,s in zip(P,sig):
            u=np.kron(I,np.cos(th)*I-1j*s*np.sin(th)*Y); v=u@p@g; R+=np.outer(v,v.conj())
        return R
    f=lambda th:np.trace(after(th)@H).real
    best=min((minimize_scalar(f,bounds=b,method='bounded',options=dict(xatol=1e-12)) for b in ((-1.6,0),(0,1.6))),key=lambda s:s.fun)
    EB=EA-best.fun; R=after(best.x); eb=np.trace(R@(HB+V)).real
    blind=min(np.trace(after(t,(1,1))@H).real for t in np.linspace(-1.6,1.6,641))   # B acts without the signal
    rA=r0.reshape(2,2,2,2).trace(axis1=1,axis2=3); lam=np.linalg.eigvalsh(rA); S=-sum(x*np.log2(x) for x in lam if x>1e-15)
    formula=(np.sqrt((h*h+2*k*k)**2+h*h*k*k)-h*h-2*k*k)/q
    return EA,EB,formula,eb,blind-EA,S,max(map(abs,chk)),e[1]-e[0]
print("  k/h    in at A   out at B  (formula)   at B after   B without the signal   links   out/in")
for t in (0.05,0.2,0.5,1,2,5,20):
    EA,EB,F,eb,bl,S,c,gap=run(1.0,t); print(f"{t:5.2f}  {EA:9.5f}  {EB:9.5f} {F:9.5f}   {eb:9.5f}      {bl:+9.5f}         {S:6.4f}   {EB/EA:7.4f}")
r=lambda t:np.sqrt((1+2*t*t)**2+t*t)-1-2*t*t
print("out/in by formula, k/h=1,10,100,1000:",[round(float(r(np.float64(t))),5) for t in (1,10,100,1000)],"-> never above 1/4 here")
print("Books: in at A = what is given up at B + what stays in the two parts. B ends BELOW its resting level (column 'at B after' < 0).")
