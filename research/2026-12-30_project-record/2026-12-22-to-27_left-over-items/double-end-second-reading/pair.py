"""My own route for how a pair of double ends is made on Kelvin's foam: partner's ends held at the two ends of a seam, two line ends
(light's minus and plus) free on the five voxels round them; or line ends held, partner's ends free. Phases: straight steps, seen from every partner's end."""
import numpy as np, itertools, sys
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex);S=np.array([sx,sy,sz])
eps=1j*sy
def chi(v):
    v=np.asarray(v,float);v=v/np.linalg.norm(v)
    if v[2]>-0.999999:
        w=np.array([1+v[2],v[0]+1j*v[1]],complex)
    else: w=np.array([0,1],complex)
    return w/np.linalg.norm(w)
def ph(z): return z/abs(z) if abs(z)>1e-12 else 0
c1=np.array([.5,.25,0]);c2=np.array([.25,.5,0])
A=np.array([0,0,0.]);B=np.array([.5,.5,.5]);C=np.array([.5,.5,-.5]);D1=np.array([1.,0,0]);D2=np.array([0,1.,0])
X=[A,B,C,D1,D2];nm=["A","B","C","D1","D2"]
def wall(d,area):
    r=np.linalg.norm(d)
    if abs(r-np.sqrt(3)/2)<1e-9: return 1.0
    if abs(r-1)<1e-9: return (1/2.598076211 if area else 1.0)
    return 0.0
def single(area,mons=(c1,c2)):
    h=np.zeros((5,5),complex)
    for i in range(5):
        for j in range(5):
            if i!=j:
                t=wall(X[i]-X[j],area)
                if t: h[i,j]=-t*np.prod([ph(np.vdot(chi(X[i]-m),chi(X[j]-m))) for m in mons])
    return h
m_ax=np.array([1,1,0])/np.sqrt(2); n=(c2-c1)/np.linalg.norm(c2-c1); zax=np.cross(n,m_ax)
U2=-1j*sum(m_ax[a]*S[a] for a in range(3))
Rm=2*np.outer(m_ax,m_ax)-np.eye(3)
mid=(c1+c2)/2
def turn():
    T=np.zeros((5,5),complex)
    for i in range(5):
        y=mid+Rm@(X[i]-mid); j=next(k for k in range(5) if np.allclose(X[k],y))
        p=1
        for a,b in ((c1,c2),(c2,c1)):
            p*=np.vdot(chi(X[j]-b),U2@chi(X[i]-a))
        T[j,i]=p
    return T
def ends(first,second,minus_first=True):
    """orthonormal states |sigma at 'first' (light's minus), sigma' at 'second' (light's plus)> on the 25 places of the two line ends"""
    nn=(second-first)/np.linalg.norm(second-first)
    out=np.zeros((25,2,2),complex)
    for i in range(5):
        for j in range(5):
            if np.linalg.norm(X[i]-first)>0.6 or np.linalg.norm(X[j]-second)>0.6: continue
            cr=ph(np.vdot(chi(X[i]-second),chi(-nn)))*ph(np.vdot(chi(X[j]-first),chi(nn)))
            out[5*i+j]=np.outer(chi(X[i]-first).conj(),chi(X[j]-second).conj())*cr/2
    return out
def split(Psi):
    """F(c1,c2): minus at c1; F(c2,c1): minus at c2; as F = (alpha + beta.sigma) i sy"""
    r=[]
    for a,b in ((c1,c2),(c2,c1)):
        E=ends(a,b); F=np.einsum("pst,p->st",E.conj(),Psi)
        G=F@np.linalg.inv(eps); al=np.trace(G)/2; be=np.array([np.trace(G@S[k])/2 for k in range(3)])
        r.append((al,be@n,be@m_ax,be@zax))
    return np.array(r)
if __name__=="__main__":
    f=lambda tri,mons:np.angle(np.prod([ph(np.vdot(chi(X[tri[(k+1)%3]]-m),chi(X[tri[k]]-m))) for k in range(3) for m in mons]))/np.pi
    print("phase round A B C, in half turns: one partner's end",round(f((0,1,2),(c1,)),4),"both",round(f((0,1,2),(c1,c2)),4))
    T=turn(); print("half turn on one line end, squared:",np.round(np.diag(T@T).real,6))
    TT=np.kron(T,T); SW=np.zeros((25,25))
    for i in range(5):
        for j in range(5): SW[5*i+j,5*j+i]=1
    E12=ends(c1,c2).reshape(25,4);print("states at the two ends orthonormal:",np.allclose(E12.conj().T@E12,np.eye(4)))
    for area in (0,1):
        h=single(area); assert np.allclose(T@h@T.conj().T,h)
        w,u=np.linalg.eigh(h); print("\nwalls","by area" if area else "alike","| levels of one line end between two partner's ends",np.round(w,4))
        for name,Uo in (("free",0),("may not share",1e6),("draw 1",-1),("draw 5",-5),("draw 20",-20),("draw 1000",-1000)):
            H=np.kron(h,np.eye(5))+np.kron(np.eye(5),h)
            for i in range(5): H[6*i,6*i]+=Uo
            w2,v2=np.linalg.eigh(H); g=np.where(w2-w2[0]<1e-8)[0]; Psi=v2[:,g[0]]
            eL=np.vdot(Psi,SW@Psi).real; eR=np.vdot(Psi,TT@Psi).real
            r=split(Psi); tot=(abs(r)**2).sum(1)
            print("  line ends %-14s lowest %9.4f (%d, next +%.3f)  light's trade %+.2f  half turn %+.2f | plain part %.3f | in the two-end states %.3f | plain at (1,2),(2,1): %s  along n %s  m %s  z %s"%(name,w2[0],len(g),w2[len(g)]-w2[0],eL,eR,abs(r[0,0])**2/tot[0],tot[0],np.round(r[:,0]*np.exp(-1j*np.angle(r[0,np.argmax(abs(r[0]))])),3),np.round(r[:,1]*np.exp(-1j*np.angle(r[0,np.argmax(abs(r[0]))])),3),np.round(abs(r[:,2]),3),np.round(abs(r[:,3]),3)))
