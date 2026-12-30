from kel import *
import scipy.optimize as so
# q(k) = P - r seams - g walls + pairs (sigma.n) ; levels = singular values
def parts(k):
    S=np.zeros((48,48),complex);W=S.copy();D=S.copy()
    for i,j in seam:
        n=(corner[j]-corner[i])/s; S[2*j:2*j+2,2*i:2*i+2]+=I2; D[2*j:2*j+2,2*i:2*i+2]+=np.tensordot(n,sig,1)
    for i,j,b in wall: W[2*j:2*j+2,2*i:2*i+2]+=I2*np.exp(-1j*k@b)      # Bloch in voxel gauge
    return S,W,D
def real_eigs(M,tol=1e-7):
    w=np.linalg.eigvals(M); return np.sort(w[abs(w.imag)<tol].real)[::-1]
if __name__=="__main__":
    S,W,D=parts(np.zeros(3)); print("D antihermitian",np.abs(D+D.conj().T).max(),"sum",np.linalg.norm(D@np.kron(np.ones(24),[1,0]))/np.sqrt(24))
    for r in (.5,.7,.85,1.):
        for g in (0,.05,.1,.2,.3,.35,.4,.45,.5,.7,1.):
            w=np.linalg.eigvals(r*S+g*W-D); o=np.argsort(-w.real)[:8]; print("r %.2f g %.2f"%(r,g),np.round(w[o],3))
