"""Smallest case of energy handed over: is 1/4 a limit? Same H as the author's s5. A reads softly/rarely, B turns."""
import numpy as np
from scipy.optimize import minimize
I=np.eye(2);X=np.array([[0,1],[1,0.]]);Z=np.diag([1.,-1.]);Y=np.array([[0,-1j],[1j,0]])
def setup(k,h=1.):
    q=np.hypot(h,k); H=h*np.kron(Z,I)+h*np.kron(I,Z)+2*k*np.kron(X,X)+(2*h*h+2*k*k)/q*np.eye(4); e,U=np.linalg.eigh(H); return H,U[:,0]
def run(k,Ms):
    H,g=setup(k); Ein=Eout=0
    for M in Ms:
        v=np.kron(M,I)@g; Ein+=np.vdot(v,H@v).real
        def f(a):
            n=np.linalg.norm(a)+1e-300; u=np.cos(n)*I-1j*np.sin(n)*(a[0]*X+a[1]*Y+a[2]*Z)/n; z=np.kron(I,u)@v; return np.vdot(z,H@z).real
        best=min(minimize(f,s,method='BFGS',options=dict(gtol=1e-12)).fun for s in np.random.default_rng(1).normal(size=(12,3))); Eout+=np.vdot(v,H@v).real-best
    return Ein,Eout,Eout/Ein
for k in (1.,5.):
    print("k/h",k,"sharp X",run(k,[(I+X)/2,(I-X)/2]))
    for eps in (.3,.1,.01):
        # A's act that mirrors a turn of B: M1=eps*N, M0=sqrt(1-M1^d M1). N from the Schmidt form: (N x 1)|g> = (1 x V)|g>
        H,g=setup(k); G=g.reshape(2,2)
        V=np.cos(.7)*I-1j*np.sin(.7)*Y
        N=(G@V.T)@np.linalg.inv(G); N=N/np.linalg.norm(N,2); M1=eps*N; A=np.eye(2)-M1.conj().T@M1; e,U=np.linalg.eigh(A); M0=(U*np.sqrt(e))@U.conj().T
        print("   rarely fires, eps",eps,run(k,[M1,M0]))
