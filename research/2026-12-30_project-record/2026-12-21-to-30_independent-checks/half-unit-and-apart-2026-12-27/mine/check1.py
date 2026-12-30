"""Part 1, checks: (a) units 0 and 1 together (half x half): excluding, along the seam with the first half only: one speed? alike in all directions? (b) speeds for S = 1/2, 1, 3/2; (c) with (S.n)^2 in the step of sharing plain ends S = 1."""
import numpy as np
from share import spin, net, ho
from energy import blocks, F, L, N, a, b
import energy
k0=np.array([.3,.5,-.81]); k0/=np.linalg.norm(k0)
def lev(D,E,share): 
    M=len(E); H=np.block([[E,D],[D.conj().T,E if share else -E]]); 
    if not share: return np.sort(np.abs(np.linalg.eigvalsh(H)))
    g=np.r_[np.ones(M),-np.ones(M)]; return np.sort(np.abs(np.linalg.eigvals(g[:,None]*H)))
for S in (.5,1.,1.5):
    out=[]
    for q in (.01,.02):
        T,D,d=blocks(q*k0,S,0,1); out.append(lev(D,3*np.eye(N*d)-T,False)[:2*d]/q)
    print("exclude, along, S",S,"level/k at k=.01,.02:",np.round(out,4).tolist())
for S in (.5,1.):
    for cs in (0,1):
        q=.02; T,D,d=blocks(q*k0,S,1,cs); r=lev(D,(7+1e-12)*np.eye(N*d)-T,True)[:2*d]/q; print("share, plain, S",S,"with a pull along the seam in step" if cs else "alone","level/k",np.round(r,3))
# (a)
s=spin(.5)*2; J1=np.array([np.kron(x,np.eye(2)) for x in s])/2; J2=np.array([np.kron(np.eye(2),x) for x in s])/2; J=J1+J2
print("units inside the four-state end: S(S+1) =",np.round(np.linalg.eigvalsh(sum(j@j for j in J)),6),"| pull turns with the end: |[J_i,V_j]-i e V_k| =",max(abs(J[i]@(2*J1[j])-(2*J1[j])@J[i]-1j*sum((0,(i-j)*(j-k)*(k-i)/2)[1]*2*J1[k] for k in range(3))).max() for i in range(3) for j in range(3)))
q=.02; ph=np.exp(1j*L@(q*k0))[:,None,None]; d=4; T=np.zeros((N,d,N,d),complex); D=T.copy(); B=F["t"][:,None,None]*np.eye(d)*ph; V=np.einsum("ej,juv->euv",F["n"],2*J1); G=F["g"][:,None,None]
np.add.at(T,(a,slice(None),b),B); np.add.at(T,(b,slice(None),a),B.conj().transpose(0,2,1)); np.add.at(D,(a,slice(None),b),G*V*ph); np.add.at(D,(b,slice(None),a),-G*V*ph.conj()); print("exclude, units 0 and 1 together, level/k",np.round(lev(D.reshape(N*d,-1),3*np.eye(N*d)-T.reshape(N*d,-1),False)[:8]/q,4))
