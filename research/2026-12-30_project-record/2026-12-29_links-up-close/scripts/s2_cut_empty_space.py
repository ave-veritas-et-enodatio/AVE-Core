"""A plain wave on a cubic grid (side a, hbar=c=a=1), at rest. A plane cuts the grid in two.
How many links does the empty state share across it, and what does it cost to have none?
Along the plane everything is even, so each sideways wave number gives one chain:
   H = 1/2 sum p^2 + 1/2 w0^2 x^2 + 1/2 (x_i - x_{i+1})^2,  w0^2 = 4 sin^2(kx/2) + 4 sin^2(ky/2).
Links: (A) from the matrix of noise of a finite open chain, (B) from the closed corner formula (Peschel, Chung 1999).
Cost:  (A) from the sums over the levels of finite chains, (B) from the closed formulas for the endless chain.
Exact ground states; nothing is stepped in time."""
import numpy as np, json, os
from scipy.special import ellipk
from scipy.integrate import quad
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out'); os.makedirs(OUT,exist_ok=True)

def chain(w0,N,left_free=False,right_free=False):
    K=np.diag(np.full(N,w0**2+2.0))-np.diag(np.ones(N-1),1)-np.diag(np.ones(N-1),-1)
    if left_free:  K[0,0]-=1
    if right_free: K[-1,-1]-=1
    return K
def ground(K):
    e,U=np.linalg.eigh(K); w=np.sqrt(e)
    return 0.5*(U/w)@U.T, 0.5*(U*w)@U.T, 0.5*w.sum()
def ent(X,P):
    # symplectic values from the symmetric form sqrt(X) P sqrt(X)
    e,U=np.linalg.eigh(X); s=(U*np.sqrt(np.clip(e,0,None)))@U.T
    nu=np.sqrt(np.clip(np.linalg.eigvalsh(s@P@s),0.25,None)); nu=nu[nu>0.5+1e-13]
    return float(((nu+.5)*np.log(nu+.5)-(nu-.5)*np.log(nu-.5)).sum())
# ---- links across the middle of one chain
def S_matrix(w0,N):
    X,P,_=ground(chain(w0,2*N)); return ent(X[:N,:N],P[:N,:N])
def S_corner(w0,odd=True):
    r=w0**2                       # K/w0^2 = k/(1-k)^2
    k=1+r/2-np.sqrt(r*r/4+r)
    eps=np.pi*ellipk(1-k*k)/ellipk(k*k)     # K(k')/K(k), scipy takes m=k^2
    l=np.arange(0,4000); e=(2*l+1)*eps/1.0
    e=e[e<600]; 
    return float((-np.log1p(-np.exp(-e))+e/np.expm1(e)).sum()), eps
print("one chain: links (nats) across the middle, matrix of noise against the corner formula")
print("   w0      N   matrix        corner(e=pi K'/K)   corner(e=pi K'/2K)")
for w0,N in ((2.0,40),(1.0,60),(0.5,100),(0.2,220),(0.1,420)):
    a=S_matrix(w0,N); b,eps=S_corner(w0)
    l=np.arange(0,4000); e=(2*l+1)*eps/2; e=e[e<600]; b2=float((-np.log1p(-np.exp(-e))+e/np.expm1(e)).sum())
    print(f"{w0:6.2f} {N:5d}   {a:.8f}    {b:.8f}          {b2:.8f}")

# ---- what a cut costs, one chain
def closed_costs(w0):
    w=lambda k: np.sqrt(w0**2+4*np.sin(k/2)**2)
    m=quad(w,0,np.pi,limit=400)[0]/np.pi                      # mean of w
    mi=quad(lambda k:1/w(k),0,np.pi,limit=400)[0]/np.pi       # mean of 1/w
    wp=np.sqrt(w0**2+4)
    x01=quad(lambda k:np.cos(k)/(2*w(k)),0,np.pi,limit=400)[0]/np.pi   # noise shared by next neighbors
    return dict(raw=x01, best=0.5*m-0.25*(w0+wp), switch=0.25*(wp-w0-m+w0**2*mi), spring=0.25*(m-w0**2*mi))
def matrix_costs(w0,N):
    X,P,E=ground(chain(w0,2*N)); raw=X[N-1,N]
    _,_,Ew=ground(chain(w0,N)); best=2*Ew-E                   # best state without links: both ends tied to a wall at rest
    _,_,Ef=ground(chain(w0,N,right_free=True))
    spring=0.5*(X[N-1,N-1]+X[N,N]-2*X[N-1,N])                 # energy that sits in the spring that is taken out
    switch=(E-spring)-2*Ef                                    # what is left over in the two halves
    return dict(raw=raw,best=best,switch=switch,spring=spring)
print("\none chain: energy to have no links across the middle, finite chain against closed formula (hbar c/a)")
for w0,N in ((2.0,40),(0.5,120),(0.1,600)):
    a=matrix_costs(w0,N); b=closed_costs(w0)
    print(f" w0={w0}: "+"  ".join(f"{n} {a[n]:.7f}/{b[n]:.7f}" for n in ('raw','best','switch','spring')))

# ---- whole plane: mean over sideways wave numbers (midpoint grid, checked by two grids)
def plane(n):
    k=(np.arange(n)+0.5)*np.pi/n; kx,ky=np.meshgrid(k,k); w0=np.sqrt(4*np.sin(kx/2)**2+4*np.sin(ky/2)**2).ravel()
    u,inv=np.unique(np.round(w0,12),return_inverse=True); cnt=np.bincount(inv)
    tot=dict(S=0,raw=0,best=0,switch=0,spring=0)
    for w,ct in zip(u,cnt):
        s,_=S_corner(w); d=closed_costs(w); tot['S']+=ct*s
        for q in d: tot[q]+=ct*d[q]
    return {q:v/n**2 for q,v in tot.items()}
print("\nwhole plane, one plain wave, for each square of the grid")
r={}
for n in (24,48,96):
    r[n]=plane(n); print(f" grid {n:3d}: "+"  ".join(f"{q} {v:.6f}" for q,v in r[n].items()))
# Richardson step for the last digits (midpoint error falls as 1/n^2 log at worst)
R={q:(4*r[96][q]-r[48][q])/3 for q in r[96]}
print(" best value: "+"  ".join(f"{q} {v:.5f}" for q,v in R.items()))
# independent: real-space sheet, small periodic grid sideways, matrix method for each sideways wave
def plane_matrix(n,N):
    k=(np.arange(n)+0.5)*2*np.pi/n; S=raw=best=0
    for kx in k:
        for ky in k:
            w0=np.sqrt(4*np.sin(kx/2)**2+4*np.sin(ky/2)**2); S+=S_matrix(w0,N); m=matrix_costs(w0,N); raw+=m['raw']; best+=m['best']
    return S/n**2,raw/n**2,best/n**2
a=plane_matrix(12,60); b=plane(6)
print(f" cross-check, 12 x 12 sideways waves by matrices: S {a[0]:.6f} raw {a[1]:.6f} best {a[2]:.6f};  by formulas: S {b['S']:.6f} raw {b['raw']:.6f} best {b['best']:.6f}")
ln2=np.log(2)
print(f"\n plain wave: {R['S']:.4f} nats = {R['S']/ln2:.4f} links a square; cheapest state without links {R['best']:.4f} hbar c/a a square")
print(f" light, counted as two plain waves: {2*R['S']:.4f} nats = {2*R['S']/ln2:.4f} links, {2*R['best']:.4f} hbar c/a")
print(f" energy for each link that is cut: {R['best']*ln2/R['S']:.3f} hbar c/a;   cost = {R['best']/ (R['S']/ln2)**1.5:.2f} hbar c x (links per area)^1.5 for one plain wave")
json.dump(dict(scalar_nats=R['S'],scalar_best=R['best'],scalar_raw=R['raw'],scalar_switch=R['switch'],scalar_spring=R['spring'],
               light_nats=2*R['S'],light_cost=2*R['best']),open(os.path.join(OUT,'cut.json'),'w'),indent=1)
