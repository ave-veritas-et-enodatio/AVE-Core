"""Charged waves live on the spheres only. How much of the net's hand do they hand back to light?
Free exclusion waves hop between touching spheres (strength t=1), the two halves of the net are held apart by +-m
(so there is a gap 2m), lower half filled. Second order in the contact number a, exact in frequency and wave vector.
Everything per cubic cell: 8 spheres, 12 contacts. Checks: re-zeroing a sphere costs nothing."""
import itertools, pickle, sys, numpy as np
from srsnet import *
d=1/(2*np.sqrt(2))
S=[np.array(v) for v in V8]                       # eighths
idx={tuple(v%8):i for i,v in enumerate(S)}
# two-colouring
col={0:1}; stack=[0]; 
cont=[]                                            # contacts i -> j (+cell shift)
# colour by walking in the infinite net with cubic translations (cubic cell is two-colourable)
while stack:
    i=stack.pop()
    for w in neighbours(tuple(S[i])):
        j=idx[tuple(np.array(w)%8)]
        if j not in col: col[j]=-col[i]; stack.append(j)
        else: assert col[j]==-col[i]
for i in range(8):
    if col[i]==1:
        for w in neighbours(tuple(S[i])):
            j=idx[tuple(np.array(w)%8)]; cont.append((i,j,(np.array(w)-S[j])/8.0,(S[i]/8.0),(np.array(w)/8.0)))
assert len(cont)==12
mid=np.array([(c[3]+c[4])/2 for c in cont]); vec=np.array([c[4]-c[3] for c in cont])
# --- bare line on the same 12 contacts (rings from M.pkl, any translation)
cm,cv,M,verts=pickle.load(open("M.pkl","rb"))
X=np.array(cm)/16.0
def six_to_twelve():
    out=[]
    for m_,v_ in zip(mid,vec):
        rep,T=reduce_pt(tuple(int(round(16*x)) for x in m_)); j=cm.index(rep)
        s=int(np.sign(np.array(cv[j])@v_)); out.append((j,s))
    return out
MAP=six_to_twelve()
def Mk(k):
    A=np.zeros((6,6),complex)
    for (i,j,T),s in M.items(): A[i,j]+=s*np.exp(1j*(k@(X[j]+np.array(T)/16.0+X[i])))
    return A
def bare(k):
    m=Mk(k); u,sv,vh=np.linalg.svd(m); V=vh.conj().T[:,:2]
    W=np.zeros((12,2),complex)
    for e,(j,s) in enumerate(MAP): W[e]=s*V[j]
    return sv[0]**2,sv[1]**2,W/np.sqrt(2)           # two equal waves, unit vectors per cubic cell
def ham(p,m,t):
    n=len(p); H=np.zeros((n,8,8),complex)
    for i in range(8): H[:,i,i]=m*col[i]
    for (i,j,T,ri,rj) in cont:
        ph=-t*np.exp(1j*(p@(rj-ri))); H[:,i,j]+=ph; H[:,j,i]+=ph.conj()
    return H
def response(k,om,m,t=1.0,L=24):
    g=(np.arange(L)+0.5)/L*2*np.pi; P=np.array(list(itertools.product(g,g,g)))
    E0,U0=np.linalg.eigh(ham(P,m,t)); E1,U1=np.linalg.eigh(ham(P+k,m,t))
    # current on contact e, wave vector k (position gauge): J = -i t (c_i^+ c_j - c_j^+ c_i)
    J=np.zeros((len(P),12,8,8),complex); K=np.zeros(12)
    for e,(i,j,T,ri,rj) in enumerate(cont):
        # a(x)=a exp(ik.x_e): takes p to p+k ; c_i^+(p+k) c_j(p) carries exp(i p.(rj-ri)) exp(i k.(x_e-ri))
        x=mid[e]
        A=-1j*t*np.exp(1j*(P@(rj-ri)))*np.exp(1j*(k@(x-ri)))      # <i,p+k| ... |j,p>
        Bm= 1j*t*np.exp(1j*(P@(ri-rj)))*np.exp(1j*(k@(x-rj)))      # <j,p+k| ... |i,p>
        J[:,e]=A[:,None,None]*(U1[:,i,:].conj()[:,:,None]*U0[:,j,:][:,None,:])+Bm[:,None,None]*(U1[:,j,:].conj()[:,:,None]*U0[:,i,:][:,None,:])
        rho=(U0[:,i,:4].conj()*U0[:,j,:4]).sum(1)                  # <c_i^+ c_j>
        K[e]=np.mean(2*np.real(t*np.exp(1j*(P@(rj-ri)))*rho))
    f=np.array([1]*4+[0]*4)
    D=E1[:,:,None]-E0[:,None,:]                                    # final (p+k) minus initial (p)
    w=(f[None,None,:]-f[None,:,None])/(np.where(abs(f[None,None,:]-f[None,:,None])>0,D-om,1.0))
    chi=np.einsum('pemn,pmn,pfmn->ef',J.conj(),w,J)/len(P)
    return chi-np.diag(K)
if __name__=="__main__":
    q=float(sys.argv[1]) if len(sys.argv)>1 else 0.1
    for m in (0.5,1.0,2.0,4.0):
        for u in (np.array([1,0,0.]),np.array([1,1,1.])/np.sqrt(3),np.array([1,1,0.])/np.sqrt(2),np.array([.3,.5,.81])/np.linalg.norm([.3,.5,.81])):
            res=[]
            for L in (16,24):
                k=u*q/d; s1,s2,W=bare(k)
                P0=response(k,0.0,m,L=L); om=1e-0*0.05*q           # a slow light: frequency far below the gap
                P1=response(k,om,m,L=L)
                g=np.zeros(12,complex)
                for e,(i,j,T,ri,rj) in enumerate(cont): 
                    ch=np.array([0.3,1.1,-0.7,0.2,0.9,-1.3,0.4,0.8]); g[e]=ch[j]*np.exp(1j*(k@(rj-mid[e])))-ch[i]*np.exp(1j*(k@(ri-mid[e])))
                gauge=np.abs(P0@g).max()
                st=np.linalg.eigvalsh(W.conj().T@(-P0)@W)                      # stiffness the loads add for the two waves
                el=np.linalg.eigvalsh(W.conj().T@(P1-P0)@W)/om**2               # store the loads add on the contact side
                res.append((gauge,st,el))
            g0,st,el=res[-1]; conv=max(abs(res[0][1]-res[1][1]).max()/abs(st).max(),abs(res[0][2]-res[1][2]).max()/abs(el).max())
            print(f"m={m:3.1f} dir={np.round(u,2)}  re-zero {g0:.0e}  conv {conv:.0e}  ring-side add/bare {st.mean()/s1:.5f} its split/(kd) {(st[1]-st[0])/st.mean()/q:+.4f}   contact-side add {el.mean():.5f} its split/(kd) {(el[1]-el[0])/el.mean()/q:+.4f}")
