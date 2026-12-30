# Does a three-phase pattern (0, 120, 240 degrees on what faces x, y, z) give an electron at rest a weight?
# Chain of halves: left1 - right1 - left2 - right2, each neighbor pair tied by the same pattern T(r).
# Units: one voxel = 1, beat = hbar c / voxel = 1. Halves: E = -s.K (left), +s.K (right).
import numpy as np, itertools, time
t0=time.time()
w=np.exp(2j*np.pi/3)
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)

def pattern(kind,n):
    g=(np.arange(n))/n
    X,Y,Z=np.meshgrid(g,g,g,indexing='ij')
    if kind=='smooth':                       # three plane waves that add up to zero, turned into each other by x->y->z
        T=np.exp(2j*np.pi*(X-Y))+w*np.exp(2j*np.pi*(Y-Z))+w**2*np.exp(2j*np.pi*(Z-X))
    else:                                    # soft square windows on the faces of a cube: thin along, wide across
        thin,wide=kind
        d=lambda u: (u+0.5)%1-0.5
        def win(a,b,c): return np.exp(-d(a-0.5)**2/(2*thin**2)-(d(b)**2+d(c)**2)/(2*wide**2))
        T=win(X,Y,Z)+w*win(Y,Z,X)+w**2*win(Z,X,Y)
    return T/np.sqrt(np.mean(abs(T)**2))     # root mean square 1

def lowest(kind,x,N):
    n=4*N+2 if kind=='smooth' else 24
    F=np.fft.fftn(pattern(kind,n))/n**3
    ks=[k for k in itertools.product(range(-N,N+1),repeat=3)]
    P=len(ks); K=np.array(ks)
    kin=np.zeros((2*P,2*P),complex)
    for i,k in enumerate(K): kin[2*i:2*i+2,2*i:2*i+2]=2*np.pi*(k[0]*sx+k[1]*sy+k[2]*sz)
    D=(K[:,None,:]-K[None,:,:])%n
    A=x*F[D[...,0],D[...,1],D[...,2]]
    A=np.kron(A,np.eye(2))
    Z0=np.zeros_like(A)
    H=np.block([[-kin,A.conj().T,Z0,Z0],[A,kin,A.conj().T,Z0],[Z0,A,-kin,A.conj().T],[Z0,Z0,A,kin]])
    e=np.linalg.eigvalsh(H)
    e=e[np.argsort(abs(e))][:8]
    return np.sort(e), abs(F[0,0,0])

print("Halves with waves finer than a voxel")
for kind,N in (('smooth',1),('smooth',2),((0.10,0.18),2),((0.06,0.25),2)):
    r=[]
    for x in (0.2,0.4):
        e,av=lowest(kind,x,N)
        r.append(max(abs(e)))
    p=np.log(r[1]/r[0])/np.log(2)
    print(f"  {str(kind):14s} waves up to {N}: mean tie {av:.1e}, tie of the electron / swing^3 = {r[0]/0.2**3:.4f}, power {p:.3f}, partners {np.sort(abs(e))[:4].max():.1e}")
a=1/np.sqrt(3); K2=2*(2*np.pi)**2
print(f"  by hand, smooth pattern: 1/(sqrt3 K^2) = {1/(np.sqrt(3)*K2):.5f}")

print("One place for each half in a voxel (the wave at rest is alike at every voxel)")
def oneplace(k,x,net):
    kin=np.zeros((2,2),complex); T=0
    if net=='cube':  nb=[(np.array(v,float)*s,w**i) for i,v in enumerate(((1,0,0),(0,1,0),(0,0,1))) for s in (1,-1)]
    if net=='kelvin': nb=[(np.array(v,float)*s,w**i) for i,v in enumerate(((1,0,0),(0,1,0),(0,0,1))) for s in (1,-1)]   # square windows; the 8 six-sided ones carry no phase and no tie
    for r,ph in nb: T+=x*ph*np.exp(1j*np.dot(k,r))/np.sqrt(6)
    if net=='cube':
        for c,s in zip(k,(sx,sy,sz)): kin+=np.sin(c)*s
    else:
        for c,s,o in ((k[0],sx,(k[1],k[2])),(k[1],sy,(k[2],k[0])),(k[2],sz,(k[0],k[1]))):
            kin+=2*np.sin(c/2)*np.cos(o[0]/2)*np.cos(o[1]/2)*s
    A=T*np.eye(2); Z0=np.zeros((2,2),complex)
    H=np.block([[-kin,np.conj(A).T,Z0,Z0],[A,kin,np.conj(A).T,Z0],[Z0,A,-kin,np.conj(A).T],[Z0,Z0,A,kin]])
    return abs(np.linalg.eigvalsh(H))
for net in ('cube','kelvin'):
    print(f"  {net:6s}: largest of the eight at rest, swing 0.07, 1 and 3 beats: "+", ".join(f"{oneplace(np.zeros(3),x,net).max():.1e}" for x in (0.07,1,3)))
x=0.07; k=np.array([0.3,0.1,-0.2])
print(f"  moving (k = 0.3, 0.1, -0.2): lowest {oneplace(k,x,'cube').min():.4f}, plain wave {np.linalg.norm(np.sin(k)):.4f}")
m=2.94e-6
print(f"Electron: weight / bias = {m:.2e} = {-20*np.log10(m):.0f} dB. Swing for 0.0070 to 0.0105: "
      f"{(m*0.0308/0.0070)**(1/3) if False else ''}")
for C in (0.0070,0.0073,0.0098,0.0105):
    s=(m/C)**(1/3); print(f"  C={C}: swing {s:.4f} beats, cube {-60*np.log10(s):.0f} dB, geometry {-20*np.log10(C):.0f} dB")
print("seconds",round(time.time()-t0,1))
