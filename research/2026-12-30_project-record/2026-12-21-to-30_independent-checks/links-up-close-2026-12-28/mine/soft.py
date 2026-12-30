"""My own second program for the soft cut (written without the reader's modular Hamiltonian).
Pure Gaussian states X=W^-1/2, P=W/2 of a chain K. Energy above rest E(W)=tr(W+K W^-1)/4 - tr(w)/2.
Count S(W) of the right half. (1) numeric gradient of S at rest -> cheapest direction, E = N^2/(4 X). (2) full search by L-BFGS over W = A A^T
for a given loss. Then the plane by averaging over sideways waves."""
import numpy as np, sys
from scipy.optimize import minimize
def K_(w0,n): return np.diag(np.full(2*n,w0**2+2.0))-np.diag(np.ones(2*n-1),1)-np.diag(np.ones(2*n-1),-1)
def SandG(W,n):
    Wi=np.linalg.inv(W); XA=Wi[n:,n:]/2; PA=W[n:,n:]/2
    e,U=np.linalg.eigh(XA); r=(U*np.sqrt(e))@U.T; ri=(U/np.sqrt(e))@U.T
    n2,O=np.linalg.eigh(r@PA@r); nu=np.sqrt(np.clip(n2,.25,None)); good=nu>.5+1e-10; g=nu[good]
    S=np.sum((g+.5)*np.log(g+.5)-(g-.5)*np.log(g-.5))
    f=np.zeros(n); f[good]=np.log((g+.5)/(g-.5))/(2*g)      # dS = sum f d(nu^2)
    # d(nu_k^2)= o^T (r dP r) o + (r^-1 o)^T dX (r^-1 o) nu^2
    V=r@O; Y=ri@O*nu
    GP=(V*f)@V.T; GX=(Y*f)@Y.T                                 # dS = tr(GP dP)+tr(GX dX)
    full=np.zeros_like(W); full[n:,n:]=GX; G=-Wi@full@Wi/2     # dX=-Wi dW Wi/2 restricted
    G[n:,n:]+=GP/2
    return S,(G+G.T)/2
def chi(w0,n):
    K=K_(w0,n); e,U=np.linalg.eigh(K); w=np.sqrt(e); W=(U*w)@U.T
    S,G=SandG(W,n); g=U.T@G@U
    c=(w[:,None]+w[None,:])/(8*w[:,None]*w[None,:])            # E = sum c d^2
    return S,np.sum(g**2/c)/4                                   # E=N^2/(4X), X=sum g^2/c /4
if __name__=="__main__":
    # gradient check
    n=12; K=K_(.5,n); e,U=np.linalg.eigh(K); W=(U*np.sqrt(e))@U.T; S,G=SandG(W,n); rng=np.random.default_rng(0); D=rng.normal(size=W.shape); D=(D+D.T)*1e-6
    print("gradient check",(SandG(W+D,n)[0]-SandG(W-D,n)[0])/2,np.sum(G*D))
    for w0 in (.2236,.7071,1.732): print(w0,[tuple(np.round(chi(w0,n),6)) for n in (15,30,60)])
    for m in (12,24):
        k=(np.arange(m)+.5)*np.pi/m; tS=tX=0
        for a in k:
            for b in k:
                s,x=chi(np.sqrt(4*np.sin(a/2)**2+4*np.sin(b/2)**2),40); tS+=s; tX+=x
        print("plane",m,"S",tS/m**2,"X",tX/m**2)
