import numpy as np, itertools
np.set_printoptions(precision=4,suppress=True)
hbarc=1.973269804e-7 # eV m
me=0.51099895e6; a=1e-31
print("== 1. miss of the electron's curve, parts 1e-31 m")
k=me/hbarc; x=k*a
print("k=mc/hbar",k,"ka",x,"(ka)^2/24",x*x/24)
print("time smooth, at rest (p=0): 0 exactly; at p=mc: dE/E=(ka)^2/48",x*x/48)
print("time stepped too, at rest: 2 asin(m tau/2)/(m tau)-1 = (ka)^2/24, check at ka=1e-3:",2*np.arcsin(5e-4)/1e-3-1,1e-6/24)
# check of /48 at a coarse net
def E(p,m,a): return np.sqrt(m*m+(2/a*np.sin(p*a/2))**2)
for A in (1e-1,1e-2): print("  coarse check ka=",A, 1-E(1,1,A)/np.sqrt(2), A*A/48)
for name,En in (("light 500 nm",2*np.pi*hbarc/5e-7),("light 1 PeV",1e15),("Crab electron 2.3 PeV",2.3e15)):
    y=En/hbarc*a; print(name,"ka",y,"(ka)^2/24",y*y/24)
print("own rest weight in the 2.3 PeV electron: (m/E)^2/2",(me/2.3e15)**2/2)
print("cubic net light 500nm: along an edge /24, along the long diagonal /72:",(2*np.pi/5e-7*a)**2/24,(2*np.pi/5e-7*a)**2/72)

print("== 2. copies: electron stepping on a cubic net")
# naive two-part wave: H=sum sigma_i sin k_i : zeros at k_i in {0,pi}
print("two-part wave, plain steps: meeting points",2**3,"-> 4 left + 4 right = 4 four-part electrons")
# one state per place, half-turn flux per square (staggered): 8-site cell
def H(kv):
    h=np.zeros((8,8),complex); idx=lambda s:s[0]+2*s[1]+4*s[2]
    for s in itertools.product((0,1),repeat=3):
        eta=[1,(-1)**s[0],(-1)**(s[0]+s[1])]
        for d in range(3):
            t=list(s); t[d]^=1
            # hops +1 and -1 along d, i*eta*(..)/2 antihermitian difference -> hermitian
            h[idx(t),idx(s)]+=0.5j*eta[d]*(np.exp(-1j*kv[d])-np.exp(1j*kv[d]))
    return h
e=np.linalg.eigvalsh(H((0,0,0))); print("one state a place, half-turn flux: zero levels at k=0:",sum(abs(e)<1e-12),"-> four-part waves:",sum(abs(e)<1e-12)//4)
print("levels at k=(.1,.05,.02):",np.linalg.eigvalsh(H((.1,.05,.02))),"|sin k|",np.sqrt(sum(np.sin(np.array((.1,.05,.02)))**2)))

print("== 3. how many color waves out of three pieces")
def free(t):
    # traceless hermitian generators commuting with diag(t)
    n=len(t); return sum(t[i]==t[j] for i in range(n) for j in range(n))-1
print("all three alike, every mix as good:",free([1,1,1])," two alike:",free([1,1,2])," none alike / counts kept one by one:",free([1,2,3]))
rng=np.random.default_rng(1); q,_=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))); q/=np.linalg.det(q)**(1/3)
print("electron = f1 f2 f3: under any SU(3) mix it changes by det =",np.linalg.det(q))

print("== 4. spin-one pair: conserved one-place operators against the knob angle")
s=1/np.sqrt(2); Sx=s*np.array([[0,1,0],[1,0,1],[0,1,0]]); Sy=s*np.array([[0,-1j,0],[1j,0,-1j],[0,1j,0]]); Sz=np.diag([1,0,-1]).astype(complex)
SS=sum(np.kron(A,A) for A in (Sx,Sy,Sz)); I=np.eye(3)
for deg in (0,20,44,45,46,60):
    h=np.cos(np.radians(deg))*SS+np.sin(np.radians(deg))*SS@SS
    rows=[]
    for i in range(3):
        for j in range(3):
            A=np.zeros((3,3),complex);A[i,j]=1
            G=np.kron(A,I)+np.kron(I,A); rows.append((h@G-G@h).ravel())
    r=np.linalg.matrix_rank(np.array(rows),tol=1e-9); print(deg,"deg: kept, without the trivial one:",9-r-1)

print("== 5. full turn of a charge-flux pair (switch net): string of Z through a loop of X")
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
print("moving the charge once round the flux: ZXZX =",(Z@X@Z@X)[0,0]," twice:",(Z@X@Z@X@Z@X@Z@X)[0,0])
print("== 6. step 15's own boxes")
import csv,collections
c=collections.defaultdict(list)
for r in csv.DictReader(open('/home/user/audit62/src/local-bulk/cells-local-bulk.tsv'),delimiter='\t'): c[r['line']].append((r['kind'],r['where'],r['from']))
for l in ('2','4','5','7','8','12'): print(l,dict(collections.Counter(x[2] for x in c[l])))
for l in ('3','9','10','11'): print(l,[(x[0],x[1],x[2]) for x in c[l]])
