"""Sums made after the independent check of December 29, 2026, to see for myself which of its points hold.
Exact ground states, closed formulas and one small integral over field lines. Nothing is stepped in time."""
import numpy as np, json, os
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import quad
hbar,c,G,kB,eV=1.054571817e-34,299792458.,6.67430e-11,1.380649e-23,1.602176634e-19
ln2=np.log(2); lP2=hbar*G/c**3; lP=np.sqrt(lP2)

print("== A. THINNING LINKS INSTEAD OF CUTTING THEM (point W2), AND MAKING NEW ONES (point W5) ==")
print("   The tie between the two halves of each chain is made weaker (or stiffer); the energy is counted with the true law.")
def ground(K):
    e,U=np.linalg.eigh(K); w=np.sqrt(e); return 0.5*(U/w)@U.T,0.5*(U*w)@U.T,0.5*w.sum()
def ent(X,P):
    e,U=np.linalg.eigh(X); s=(U*np.sqrt(np.clip(e,0,None)))@U.T
    nu=np.sqrt(np.clip(np.linalg.eigvalsh(s@P@s),0.25,None)); nu=nu[nu>0.5+1e-13]
    return float(((nu+.5)*np.log(nu+.5)-(nu-.5)*np.log(nu-.5)).sum())
def chain(w0,N):
    return np.diag(np.full(2*N,w0**2+2.0))-np.diag(np.ones(2*N-1),1)-np.diag(np.ones(2*N-1),-1)
def one(w0,eta,N):
    K=chain(w0,N); K2=K.copy(); K2[N-1,N]+=eta; K2[N,N-1]+=eta          # only the cross term: eta=1 leaves two loose halves, each still held at its end
    X0,P0,E0=ground(K); X,P,_=ground(K2)
    return ent(X0[:N,:N],P0[:N,:N]),ent(X[:N,:N],P[:N,:N]),0.5*np.trace(P)+0.5*np.sum(K*X)-E0
def plane(eta,m=8,N=40):
    k=(np.arange(m)+.5)*np.pi/m; r=np.zeros(3)
    for i,a in enumerate(k):
        for j,b in enumerate(k):
            if j<=i: r+=(1 if i==j else 2)*np.array(one(np.sqrt(4*np.sin(a/2)**2+4*np.sin(b/2)**2),eta,N))
    return r/m**2
full=plane(1.0); S0=full[0]; Ecut=full[2]
print(f"   one plain wave, a square of the grid: links {S0:.5f} nats, clean cut costs {Ecut:.5f} hbar c/a (s2 has 0.02426 and 0.01344)")
rows=[]
for eta in (0.02,0.1,0.3,0.5,0.7,0.9,1.0,-0.02):
    s0,s,e=plane(eta); rows.append((eta,1-s/s0,e/Ecut,(s0-s),e)); print(f"   tie changed by {eta:+.2f}: links lost {100*(1-s/s0):7.2f} percent, energy {100*e/Ecut:8.4f} percent of the clean cut's")
c1=rows[0][3]/0.02; c2=rows[0][4]/0.02**2
print(f"   near rest: loss = {c1:.4f} x eta, energy = {c2:.4f} x eta^2  ->  loss^2/(4 x energy) = {c1*c1/(4*c2):.4f} (the checker has 0.034 to 0.036 with the cheapest state)")
X=c1*c1/(4*c2)
n1=1/(4*lP2)                                             # nats a square meter
def soft(L,kinds,X=X):
    E=c**4*L/(4*G)                                        # 2 G E/c^4 = L/2
    # loss per area N = sqrt(4 X kinds E/(L^2 hbar c a)), a = finest grid on which the waves are still plain
    out=[]
    for a in (lP,1e-31,1e-23): out.append(np.sqrt(4*X*kinds*E/(L*L*hbar*c*a))/n1)
    return E,out
for kinds,name in ((2,"light"),(118,"all known kinds, 118")):
    E,o=soft(1.,kinds); print(f"   1 m, {E:.3g} J, {name}: share of all links lost by thinning, finest wave touched 1 Planck length / 1e-31 m / 1e-23 m: "+" / ".join(f"{v:.2g}" for v in o))
print("   'Up to' numbers: the finest grid on which the waves' own links just fill area/4 (0.02426 nats a square for each kind):")
for kinds,name in ((2,"light"),(118,"all known kinds, 118")):
    a=np.sqrt(kinds*0.02426*4)*lP; print(f"     {name}: grid {a/lP:.2f} Planck lengths, share lost by thinning {np.sqrt(4*X*kinds*c**4/(4*G)/(hbar*c*a))/n1:.2g}")
print(f"   One MORE link than empty space has, over a square meter of light on a grid of 1e-10 m: net energy (ln2)^2/(4 X x 2 kinds) hbar c a/A = {ln2**2/(4*X*2)*hbar*c*1e-10:.2g} J, against kT ln2 at 1 m = {hbar*c*ln2/(2*np.pi):.2g} J")
print(f"   An electron at rest 1 m away could count for up to {2*np.pi*9.1093837e-31*c**2/(hbar*c*ln2):.2g} links by the bound; linked spins cost it nothing.")

print("\n== B. THE BRIDGE WHEN ITS MOUTHS AREN'T CLOSE (point W7) ==")
print("   Each of the N q weightless waves runs a loop: through the throat (pi l) and back outside along its field line (length L_i).")
print("   E(l) = r_e^3/(G l^2) + N q [ 1/(24 l) - mean of pi/(6 (pi l + L_i)) ];  for L_i << l this is the paper's -N q/(8 l).")
def line(nu):
    """Length of a field line between two opposite charges at distance 1, that leaves with share nu of the flux inside it.
    Along a line cos t1 - cos t2 stays the same (t1, t2 = angles at the two charges, both from the axis 1 -> 2)."""
    a=np.arccos(1-2*nu); K=np.cos(a)+1                    # at the start t1=a, t2=pi
    def pt(t):                                            # the place seen at angle t from charge 1
        ct2=np.cos(t)-K; ct2=np.clip(ct2,-1,1); t2=np.arccos(ct2)
        r=np.sin(t2)/np.sin(t2-t); return r*np.cos(t),r*np.sin(t)
    # t runs from a (at charge 1) down to 0 (at charge 2)
    u=np.linspace(0,1,20001)[1:-1]; t=a*0.5*(1+np.cos(np.pi*u)); x,y=pt(t)
    x=np.concatenate(([0],x,[1])); y=np.concatenate(([0],y,[0])); return np.hypot(np.diff(x),np.diff(y)).sum()
gx,gw=np.polynomial.legendre.leggauss(40); nu=(gx+1)/2; Li=np.array([line(v) for v in nu]); w=gw/2
print("   lengths of lines, in mouth distances, for shares of flux 0.05, 0.5, 0.95: "+", ".join(f"{line(v):.3f}" for v in (.05,.5,.95)))
def E(y,d,L=Li): return 1/(16*y*y)+1/(24*y)-(np.pi/6)*np.sum(w/(np.pi*y+d*L))
def solve(d,L=Li):
    r=minimize_scalar(lambda t:E(np.exp(t),d,L),bounds=(np.log(.3),np.log(1e6)),method='bounded',options=dict(xatol=1e-12)); return np.exp(r.x),-16*r.fun
for d in (0.01,0.1,1,np.pi):
    y,b=solve(d); y1,b1=solve(d,np.ones_like(Li)); print(f"   distance {d:6.3f} simple throat lengths: throat {y:.3f} times the simple formula, energy that holds it {b:.3f} of the simple one, trip/way round {np.pi*y/d:.2f}   (all lines straight: {y1:.3f}, {b1:.3f})")
y,b=solve(np.pi); print(f"   so at my point: throat {y:.2f} times longer, held by {0.662812*b:.3f} J and not 0.663 J, trip {y:.2f} times the way round")
m,d=1.208,hbar*c/(173e9*eV)
print(f"   they circle and give off waves of their own field: opposite charges, pull 2 G m^2/d^2, time to merge d^3 c^3/(32 G^2 m^2) = {d**3*c**3/(32*G**2*m**2):.2g} s;  by gravity's waves alone, with that same double pull, {5*c**5*d**4/(2048*G**3*m**3):.2g} s;  one trip {np.pi*0+y*d/c:.2g} s")

print("\n== C. WHERE THE ENERGY IS WHEN B HAS BEEN PAID (point W8) ==")
I=np.eye(2); Xm=np.array([[0,1],[1,0.]]); Z=np.diag([1.,-1.]); Y=np.array([[0,-1j],[1j,0]])
h=k=1.; q=np.hypot(h,k); HA=np.kron(h*Z,I)+h*h/q*np.eye(4); HB=np.kron(I,h*Z)+h*h/q*np.eye(4); V=2*k*np.kron(Xm,Xm)+2*k*k/q*np.eye(4); H=HA+HB+V
e_,U=np.linalg.eigh(H); g=U[:,0]
def after(th):
    R=np.zeros((4,4),complex)
    for s in (1,-1):
        v=np.kron(I,np.cos(th)*I-1j*s*np.sin(th)*Y)@np.kron((I+s*Xm)/2,I)@g; R+=np.outer(v,v.conj())
    return R
f=lambda t:np.trace(after(t)@H).real; best=min((minimize_scalar(f,bounds=b,method='bounded',options=dict(xatol=1e-12)) for b in ((-1.6,0),(0,1.6))),key=lambda s:s.fun)
R0,R1=after(0.),after(best.x); show=lambda R:"  ".join(f"{n} {np.trace(R@O).real:+.4f}" for n,O in (("A's level",HA),("B's level",HB),("the tie",V),("all",H)))
print("   after A was read:  ",show(R0)); print("   after B has acted: ",show(R1))

print("\n== D. THE COUNT ON SLANTED CUTS THROUGH OUR CUBES (point W1) ==")
g2=4*np.pi/137.035999
def slant(kind,n=48,nz=256):
    """mean of 1/2 ln(2 pi e C) over the waves along a stepped sheet of walls; C from light's noise <E_i E_j> = w/(2 g^2) (delta_ij - k_i k_j/w^2), lattice form."""
    # brute force: walls listed in a periodic sheet, covariance by Fourier sum over a periodic box
    M={'100':10,'110':8,'111':8}[kind]; B=2*M if kind!='111' else 2*M
    kk=2*np.pi*(np.arange(B)+0.5)/B; KX,KY,KZ=np.meshgrid(kk,kk,kk,indexing='ij'); D=[1-np.exp(-1j*q_) for q_ in (KX,KY,KZ)]
    w=np.sqrt(sum(abs(d_)**2 for d_ in D))
    # field through the wall between x and x+e_i ; sites half way
    walls=[]                                             # (position of the voxel on the near side, direction)
    rng=range(B)
    if kind=='100': walls=[((0,y_,z_),0) for y_ in rng for z_ in rng]; area=B*B
    if kind=='110':                                       # voxels with x+y<=0 (mod box handled by using M steps and shifts)
        for s in range(B):
            for z_ in rng: walls+= [((s,-s,z_),0),((s,-s,z_),1)]
        area=B*B*np.sqrt(2)
    if kind=='111':
        for a_ in rng:
            for b_ in rng: walls+=[((a_,b_,-a_-b_),d_) for d_ in range(3)]
        area=B*B*np.sqrt(3)
    pos=np.array([p for p,_ in walls]); dr=np.array([d_ for _,d_ in walls]); n_=len(walls)
    # covariance by FFT-like tables
    tab={}
    for i in range(3):
        for j in range(3):
            S=w/(2*g2)*((i==j)-D[i]*np.conj(D[j])/w**2)
            ph=S*1.0; t=np.fft.ifftn(ph)                   # shifted momenta: multiply by half-step phase
            tab[i,j]=t
    ix=np.arange(B)
    C=np.zeros((n_,n_))
    for i in range(3):
        for j in range(3):
            a_=np.where(dr==i)[0]; b_=np.where(dr==j)[0]
            if len(a_)==0 or len(b_)==0: continue
            dd=pos[a_][:,None,:]-pos[b_][None,:,:]
            ph=np.exp(1j*np.pi*(dd.sum(-1))/B); m_=dd%B
            # t index with exp(+i k r): ifftn gives sum exp(+2 pi i n m/B)/B^3 ; half-step momenta give the extra phase, valid for the true dd
            C[np.ix_(a_,b_)]=(tab[i,j][m_[...,0],m_[...,1],m_[...,2]]*ph).real
    ev=np.linalg.eigvalsh((C+C.T)/2); ev=ev[ev>1e-9]
    return n_/area,(0.5*np.log(2*np.pi*np.e*ev)).sum()/area,len(ev),n_
for kind in ('100','110','111'):
    a_,s,ne,n_=slant(kind); print(f"   cut {kind}: {a_:.3f} walls for each square of a voxel's width, shared count {s:.3f} nats a square (kept {ne} of {n_} values) -> {np.sqrt(4*s):.2f} Planck lengths")

print("\n== E. THE TIE TO BENDING (point W1): put in after the checker's second reading saw that it was missing here ==")
print("   One plain wave without weight whose law has a tie xi to how space is bent: -(waves' law) + xi R. Cut off smoothly at eps (sum over s from eps^2 on).")
print("   1. Gravity's strength. Exact levels on a ball's surface of radius 1 (R = 2): l(l+1) + 2 xi, each 2l+1 times. The part of the sum that goes with R:")
def bend(xi,s):
    l=np.arange(0,int(12/np.sqrt(s))+10); return (((2*l+1)*np.exp(-s*(l*(l+1)+2*xi))).sum()*4*np.pi*s/(4*np.pi)-1)/(2*s)
for xi in (-0.2,0.,0.1,1/6):
    v=[bend(xi,s) for s in (4e-4,2e-4)]; print(f"      xi {xi:+.4f}: {2*v[1]-v[0]:+.8f}   and 1/6 - xi = {1/6-xi:+.8f}")
print("   2. The count. Flat space has R = 0, so its law and its links don't know xi. The tip of a cone with 1/N of the full turn, by mirror images, against (N - 1/N)/12:")
print("      "+", ".join(f"N={N}: {sum(1/(4*N*np.sin(np.pi*k/N)**2) for k in range(1,N)):.10f} / {(N-1/N)/12:.10f}" for N in (2,3,5,8)))
print("   3. Together, for a cut of area A, with integral of ds/s^2 from eps^2 on = 1/eps^2:")
tip=1/6                                                  # d/dN of (N-1/N)/12 at N=1
count=0.5*tip/(4*np.pi)                                   # times A/eps^2
print(f"      count = {count:.8f} A/eps^2 = A/(48 pi eps^2) ({1/(48*np.pi):.8f}) for every xi")
for xi in (-0.2,0.,0.1,1/6):
    v=[bend(xi,s) for s in (4e-4,2e-4)]; a1=2*v[1]-v[0]
    grav=4*np.pi*0.5*a1/(16*np.pi**2)                     # 1/(4G) = 4 pi x (coefficient of R)
    tie=-2*np.pi*xi/(16*np.pi**2)                         # -2 pi xi <phi^2>, <phi^2> = 1/(16 pi^2 eps^2)
    print(f"      xi {xi:+.4f}: 1/(4G) = {grav:+.8f}/eps^2;  count + tie = {count+tie:+.8f}/eps^2;  1/(4G) over count = {grav/count:+.4f}  (1 - 6 xi = {1-6*xi:+.4f})")
print("   So area/4 = count + tie to bending (+ whatever is put in bare). The count alone fixes the size only if somebody decrees the tie. Which tie a wall of ours has is NOT worked out here.")
