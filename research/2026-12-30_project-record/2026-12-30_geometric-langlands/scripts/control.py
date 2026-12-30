"""Control: the same response sum on nets that are their own mirror image must give no hand at all."""
import itertools, numpy as np
def response(sites,col,bonds,cell,k,om,m,L,t=1.0):
    n=len(sites); G=2*np.pi*np.linalg.inv(cell).T
    g=(np.arange(L)+0.5)/L; P=np.array(list(itertools.product(g,g,g)))@G
    def ham(p):
        H=np.zeros((len(p),n,n),complex)
        for i in range(n): H[:,i,i]=m*col[i]
        for (i,j,ri,rj) in bonds:
            ph=-t*np.exp(1j*(p@(rj-ri))); H[:,i,j]+=ph; H[:,j,i]+=ph.conj()
        return H
    E0,U0=np.linalg.eigh(ham(P)); E1,U1=np.linalg.eigh(ham(P+k)); half=n//2
    J=np.zeros((len(P),len(bonds),n,n),complex); K=np.zeros(len(bonds))
    for e,(i,j,ri,rj) in enumerate(bonds):
        x=(ri+rj)/2
        A=-1j*t*np.exp(1j*(P@(rj-ri)))*np.exp(1j*(k@(x-ri))); B=1j*t*np.exp(1j*(P@(ri-rj)))*np.exp(1j*(k@(x-rj)))
        J[:,e]=A[:,None,None]*(U1[:,i,:].conj()[:,:,None]*U0[:,j,:][:,None,:])+B[:,None,None]*(U1[:,j,:].conj()[:,:,None]*U0[:,i,:][:,None,:])
        K[e]=np.mean(2*np.real(t*np.exp(1j*(P@(rj-ri)))*(U0[:,i,:half].conj()*U0[:,j,:half]).sum(1)))
    f=np.array([1]*half+[0]*half); D=E1[:,:,None]-E0[:,None,:]; df=f[None,None,:]-f[None,:,None]
    w=df/np.where(abs(df)>0,D-om,1.0)
    return np.einsum('pemn,pmn,pfmn->ef',J.conj(),w,J)/len(P)-np.diag(K)
def handed(sites,col,bonds,cell,k,m,L):
    u=k/np.linalg.norm(k); a=np.cross(u,[0.3,-0.2,0.9]); a/=np.linalg.norm(a); b=np.cross(u,a)
    vec=np.array([rj-ri for (_,_,ri,rj) in bonds]); R=vec@((a-1j*b)/np.sqrt(2)); Lh=vec@((a+1j*b)/np.sqrt(2))
    q=np.linalg.norm(k); om=0.05*q*np.linalg.norm(vec[0])
    P0=response(sites,col,bonds,cell,k,0.0,m,L); P1=response(sites,col,bonds,cell,k,om,m,L); el=(P1-P0)/om**2
    eR=(R.conj()@el@R).real; eL=(Lh.conj()@el@Lh).real; sR=(R.conj()@(-P0)@R).real; sL=(Lh.conj()@(-P0)@Lh).real
    return (eR-eL)/(eR+eL),(sR-sL)/(sR+sL)
k=0.1*np.array([.3,.5,.81])/np.linalg.norm([.3,.5,.81])
# simple cubic, spacing 1, two-coloured
cell=np.array([[1,1,0],[1,0,1],[0,1,1.]]); o=np.zeros(3)
bonds=[(0,1,o,np.array(v,float)) for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
print("simple cubic: contact side %.1e, ring side %.1e"%handed([o,np.array([1,0,0.])],[1,-1],bonds,cell,k,0.5,24))
# four-port net (diamond), contact length 1
s=1/np.sqrt(3); cell=2*s*np.array([[1,1,0],[1,0,1],[0,1,1.]])
bonds=[(0,1,o,s*np.array(v,float)) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
print("four-port net: contact side %.1e, ring side %.1e"%handed([o,s*np.ones(3)],[1,-1],bonds,cell,k,0.5,24))
# the three-contact net through the same code
from srsnet import V8, neighbours
S=[np.array(v) for v in V8]; idx={tuple(v%8):i for i,v in enumerate(S)}; col={0:1}; st=[0]
while st:
    i=st.pop()
    for w in neighbours(tuple(S[i])):
        j=idx[tuple(np.array(w)%8)]
        if j not in col: col[j]=-col[i]; st.append(j)
d=1/(2*np.sqrt(2)); bonds=[]
for i in range(8):
    if col[i]==1:
        for w in neighbours(tuple(S[i])): bonds.append((i,idx[tuple(np.array(w)%8)],S[i]/8/d,np.array(w)/8/d))
r=handed([v/8/d for v in S],[col[i] for i in range(8)],bonds,np.eye(3)/d,k,0.5,20)
print("three-contact net: contact side %+.3e, ring side %+.3e  (divided by kd: %+.3f, %+.3f)"%(r[0],r[1],r[0]/0.1,r[1]/0.1))
