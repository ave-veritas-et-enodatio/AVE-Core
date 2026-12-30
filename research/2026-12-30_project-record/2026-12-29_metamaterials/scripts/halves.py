# Which copies of a half does each trick leave? Counting at the points where the two levels meet.
import itertools, numpy as np
pi=np.pi
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex); S=[sx,sy,sz]
# ---- A. pumped rows with one winding: U(k) = (n0 + i n.sigma)/|n|, n_i = sin k_i, n0 = m + sum cos k_i (textbook map with winding one for 1<|m|<3)
def U(k,m):
    n0=m+sum(np.cos(k)); n=[np.sin(q) for q in k]; N=np.sqrt(n0**2+sum(x*x for x in n))
    return (n0*s0+1j*sum(n[i]*S[i] for i in range(3)))/N
def hand(k,m,eps=1e-4):
    # near a meeting point U = z (1 + i h), h = sum_ij dk_j V_ij sigma_i ; hand = sign det V
    U0=U(np.array(k,float),m); z=U0[0,0]
    V=np.zeros((3,3))
    for j in range(3):
        dk=np.zeros(3); dk[j]=eps
        h=(U(np.array(k)+dk,m)/z-U(np.array(k)-dk,m)/z)/(2*eps)/1j
        for i in range(3): V[i,j]=np.real(np.trace(S[i]@h))/2
    return z.real, int(np.sign(np.linalg.det(V)))
def winding(m,n=60):
    # degree of the map = signed count of the points that give one chosen direction; done here as an integral over the zone
    q=(np.arange(n)+0.5)/n*2*pi-pi; tot=0
    K=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1)
    n0=m+np.cos(K).sum(-1); v=np.sin(K); N2=n0**2+(v**2).sum(-1)
    # det of (n, dn/dk1, dn/dk2, dn/dk3) / |n|^4 / (2 pi^2)
    c=np.cos(K); 
    M=np.zeros(K.shape[:3]+(4,4)); M[...,0,0]=n0
    for i in range(3):
        M[...,0,i+1]=v[...,i]; M[...,i+1,0]=-v[...,i]; M[...,i+1,i+1]=c[...,i]
    return np.linalg.det(M).__truediv__(N2**2).sum()*(2*pi/n)**3/(2*pi**2)
for m in (-2.0,-1.5,-2.7):
    zero=[];half=[]
    for p in itertools.product((0,pi),repeat=3):
        z,h=hand(p,m); (zero if z>0 else half).append(h)
    print("m=%.1f winding %.3f | halves at rest beat: %s net %+d | at half the pump's beat: %s net %+d"%(m,winding(m),zero,sum(zero),half,sum(half)))
# ---- B. rows with depth: H = sum sin k_a G_a + (m + sum_a cos k_a) G_0, four directions, wall across the fourth (Qi, Hughes, Zhang, c=1)
print("\nrows with one direction of depth: copies on one wall")
for m in (-3.5,-3.0,-2.5,-1.5,-1.0,-0.5,0.5,1.0,1.5,2.5,3.0,3.5):
    cop=[]
    for p in itertools.product((0,1),repeat=3):
        M=m+sum(1-2*q for q in p)
        if abs(M)<1: cop.append(((-1)**sum(p),round(abs(M),2)))
    print("  m=%+.1f copies %d, hands %s, share kept per layer %s"%(m,len(cop),[c[0] for c in cop],sorted(set(c[1] for c in cop))))
# the same with the slab written out: 24 layers, levels nearest nought at the corner points, both walls
def G():
    tx,ty,tz=sx,sy,sz
    return [np.kron(tx,sx),np.kron(tx,sy),np.kron(tx,sz),np.kron(ty,s0),np.kron(tz,s0)]
Gm=G()
def slab(k,m,N):
    H=np.zeros((4*N,4*N),complex); on=sum(np.sin(k[i])*Gm[i] for i in range(3))+(m+sum(np.cos(k)))*Gm[4]
    hop=0.5*Gm[4]+(1/(2j))*Gm[3]
    for i in range(N):
        H[4*i:4*i+4,4*i:4*i+4]=on
        if i+1<N: H[4*i:4*i+4,4*i+4:4*i+8]=hop; H[4*i+4:4*i+8,4*i:4*i+4]=hop.conj().T
    return np.linalg.eigvalsh(H)
print("\nslab written out, m=-1.0-0.5 (three copies) and m=-2.5 (one copy): smallest level at each corner of the zone")
for m in (-1.5,-2.5):
    r={}
    for p in itertools.product((0,1),repeat=3):
        e=min(abs(slab(np.array(p)*pi,m,24))); r.setdefault(sum(p),[]).append(e)
    print("  m=%.1f:"%m,{k:("%.1e"%min(v),len(v)) for k,v in r.items()})
print("  weight against depth at m=-2.5 (share per layer 0.5):",["%d layers %.3e"%(N,min(abs(slab(np.zeros(3),-2.5,N)))) for N in (6,10,14,18)])
