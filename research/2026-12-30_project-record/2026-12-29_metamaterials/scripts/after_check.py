# The points of the independent check (independent-audit/metamaterials-2026-12-29/CHECK.md), worked again here apart from its programs.
# Closed formulas and small matrices, one wave at a time. Nothing stepped in time.
import numpy as np, itertools as it
from math import log,log10,exp,sqrt,pi
hb=1.054571817e-34; c0=299792458.; e0=1.602176634e-19; s=1e-31; grain=hb*c0/s/e0

print("1 DEPTH (line 7): weight = grain (1-w^2) w^N, grain %.3e eV"%grain)
N=lambda m,w:(log(grain/m)+log(1-w*w))/(-log(w)); W=lambda n,w:grain*(1-w*w)*w**n
print("  electron at share 0.50: %.1f stages, at 0.54: %.1f"%(N(.511e6,.5),N(.511e6,.54)))
print("  loss in dB off by 3 in 1000: weight off by %.0f percent; share off by 3 in 1000: up %.0f to %.0f percent (61 to 92 stages)"%(100*(exp(.003*log(grain/.511e6))-1),100*(1.003**61-1),100*(1.003**92-1)))
print("  a neutrino tied through 70 stages at 0.50: %.0f eV; under 0.45 eV from stage %d on at 0.50, %d at 0.54"%(W(70,.5),next(n for n in range(1,200) if W(n,.5)<.45),next(n for n in range(1,200) if W(n,.54)<.45)))

print("\n2 MATCHED PACE IN AN UNEVEN PATTERN (class 2): n = 1 + a cos(Kz - Wt), ohms still. Growth of a slanted pair, c = 1")
def growth(a,K,W_,p,kz,M=4):
    m=np.arange(-M,M+1); L=len(m); x=np.linspace(0,2*pi,256,endpoint=False); f=np.fft.fft(1/(1+a*np.cos(x)))/256
    A=np.zeros((3*L,3*L),complex)
    for i in range(L):
        k=np.array([p,0,kz+m[i]*K]); C=1j*np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
        A[3*i:3*i+3,3*i:3*i+3]-=m[i]*W_*np.eye(3)
        for j in range(L): A[3*i:3*i+3,3*j:3*j+3]+=C*f[m[i]-m[j]].real
    return np.linalg.eigvals(A).imag.max()
for K in (0.,.3,.6,.9,1.1):
    a=.02; best=0
    if K<1:
        for p in np.sqrt(max(0,.25-K*K/4))*np.linspace(.985,1.015,121): best=max(best,growth(a,K,1.,p,-K/2))
    else:
        for p in np.linspace(.01,1.2,60):
            for kz in np.linspace(-1.2,1.2,25): best=max(best,growth(a,K,1.,p,kz))
    print("  pattern %s: growth %.2e a unit of time, rule (aW/4)(cK/W)^2 = %s"%("in step everywhere" if K==0 else "at %.2f times light's pace"%(1/K),best,"%.2e"%(a/4*K*K) if K<1 else "none, too slow for a pair"))
# along the pattern's own line nothing couples
print("  straight along the pattern (p = 0), K = 0.6: %.1e"%max(growth(.02,.6,1.,0.,kz) for kz in np.linspace(-.6,.6,61)))

print("\n3 A SLOW, LONG PATTERN (line 9): exact averages over one pattern, against (z^2 - a^2) b/(1 - b^2)")
def slow(p_,q_,b,n=4096):       # ln eps = p cos, ln mu = q cos; ohms swing z=(q-p)/2, pace swing a=(p+q)/2
    x=np.linspace(0,2*pi,n,endpoint=False); ep=np.exp(p_*np.cos(x)); mu=np.exp(q_*np.cos(x)); ep/=sqrt(np.mean(ep)*np.mean(1/ep)**-1)*0+1
    D=1-b*b*ep*mu; P=np.mean(ep/D); Mm=np.mean(mu/D); X=np.mean(b*ep*mu/D); ie=np.mean(1/ep); im=np.mean(1/mu)
    Z=np.array([[0,-1,0],[1,0,0],[0,0,0]],float); T=np.diag([1.,1,0]); Zz=np.diag([0,0,1.])
    # unknowns U=(e_t,d_z ; h_t,b_z); averages of D,B,E,H as maps of U
    DU=np.hstack([P*T+Zz,-X*Z]); BU=np.hstack([X*Z,Mm*T+Zz]); EU=np.hstack([T+ie*Zz,0*T])-b*Z@BU; HU=np.hstack([0*T,T+im*Zz])+b*Z@DU
    def paces(k):
        K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]],float)
        w=np.linalg.eigvals(np.linalg.solve(np.vstack([BU,DU]),np.vstack([K@EU,-K@HU]))); w=np.sort(w.real); return w[-2:],w[:2]
    f,g=paces([0,0,1.]); ax,_=paces([1.,0,0]); vp,vm=f[1],abs(g[0]); return (vp-vm), 2/(1/vp+1/vm), ax
for p_,q_,b in ((.02,-.02,.5),(.02,.02,.5),(.03,-.01,.5),(.02,-.02,.1),(.02,-.02,.8),(.02,-.02,.95)):
    L,tw,ax=slow(p_,q_,b); z=(q_-p_)/2; a=(p_+q_)/2
    print("  ohms %+.3f pace %+.3f, pattern at %.1f c: lean %+.4e, rule %+.4e; there-and-back pace along minus across, for light's two sideways waves, over the lean: %s (1/4b = %.2f)"%(z,a,b,L,(z*z-a*a)*b/(1-b*b),["%.2f"%((tw-v)/L) for v in ax],1/(4*b)))

print("\n4 THREE COPIES ON CENTERED CUBES WITH DEPTH (line 13), own rule: nearest hops A = 1, second ones B = -1/3")
A_,B_,R=1.,-1/3,8.; r1,r2,m0=2*R,-R,.5-R
sn,cs=np.sin,np.cos
def S(k): h=np.asarray(k)/2; return np.array([A_*sn(h[i])*cs(h[(i+1)%3])*cs(h[(i+2)%3])+B_*sn(k[i]) for i in range(3)])
def Mk(k,eta=0.): h=np.asarray(k)/2; return m0+r1*np.prod(cs(h))+r2*np.mean(cs(np.asarray(k)))+eta*np.prod(sn(h))
def J(k,d=1e-5): return np.array([(S(k+d*u)-S(k-d*u))/(2*d) for u in np.eye(3)]).T
G=[2*pi*np.array(v,float) for v in it.product(range(-2,3),repeat=3) if sum(v)%2==0]
rng=np.random.default_rng(3); Zs=[]
for _ in range(4000):
    k=rng.uniform(-2*pi,2*pi,3)
    for _ in range(40):
        j=J(k)
        if abs(np.linalg.det(j))<1e-9: break
        st=np.linalg.solve(j,S(k)); k=k-st*min(1,1/np.linalg.norm(st)) if np.linalg.norm(st)>0 else k
    if np.linalg.norm(S(k))<1e-10 and abs(np.linalg.det(J(k)))>1e-6:
        k=min((k-g for g in G),key=lambda v:(round(np.linalg.norm(v),6),tuple(np.round(-v,6))))
        if not any(min(np.linalg.norm(k-z-g) for g in G)<1e-5 for z in Zs): Zs.append(k)
on=[(np.round(z/pi,3)+0.,int(np.sign(np.linalg.det(J(z)))),Mk(z)) for z in Zs]
print("  places where all three hops vanish: %d, hands add up to %d (must be 0)"%(len(on),sum(o[1] for o in on)))
for o in on:
    if abs(o[2])<1: print("   copy at %s times pi, hand %+d, share a stage %.2f"%(o[0],o[1],abs(o[2])))
print("   nearest miss among the others: |M| = %.2f (a copy needs under 1)"%min(abs(o[2]) for o in on if abs(o[2])>=1))
for nm,k in (("center",np.zeros(3)),("corner",pi*np.ones(3)),("other corner",-pi*np.ones(3))):
    g=J(k).T@J(k); print("   %-12s pace squared matrix: diagonal %s, off it %.1e; share with one hop that breaks time reversal: %.2f"%(nm,np.round(np.diag(g),4),abs(g-np.diag(np.diag(g))).max(),abs(Mk(k,.1))))
s0=np.eye(2); P_=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
Gm=[np.kron(P_[0],q) for q in P_]+[np.kron(P_[1],s0),np.kron(P_[2],s0)]
def slab(k,L=20):
    H=np.zeros((4*L,4*L),complex); o=sum(S(k)[i]*Gm[i] for i in range(3))+Mk(k)*Gm[4]; h=.5*Gm[4]+Gm[3]/2j
    for i in range(L):
        H[4*i:4*i+4,4*i:4*i+4]=o
        if i+1<L: H[4*i:4*i+4,4*i+4:4*i+8]=h; H[4*i+4:4*i+8,4*i:4*i+4]=h.conj().T
    return np.linalg.eigvalsh(H)
g=np.linspace(-1,1,17)*pi; far=9
for k in it.product(g,g,g):
    k=np.array(k);
    if min(np.linalg.norm(k-c_-q) for c_ in (np.zeros(3),pi*np.ones(3),-pi*np.ones(3)) for q in G)>.9: far=min(far,abs(slab(k,8)).min())
print("   stack of 20 written out: lowest level at the three places %s; farther than 0.9 from all three never under %.2f"%(["%.0e"%abs(slab(k)).min() for k in (np.zeros(3),pi*np.ones(3),-pi*np.ones(3))],far))

print("\n5 FOUR PORTS (line 13): longer hops that set the skew to nought, for three unlike weights. E^2 = m^2 + q G q near each X place")
Dp=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/4; pr=list(it.combinations(range(4),2)); X=2*pi*np.eye(3)
R3=np.array([Dp[p]+Dp[q]-Dp[r] for p,q in pr for r in range(4) if r not in (p,q)])       # the 12 third neighbors
sg=np.array([[np.sin(x@d) for d in Dp] for x in X]).round(12); s3=np.array([[np.sin(x@d) for d in R3] for x in X]).round(12)
d2=np.array([Dp[p]-Dp[q] for p,q in pr]); c2=np.array([[np.cos(x@d) for d in d2] for x in X]).round(12); base=np.array([np.cross(Dp[p],-Dp[q]) for p,q in pr])
def metric(y):                  # y: 4 ports, 12 third neighbors, 6 second-neighbor pairs x 3 spin directions
    t,u,lam=y[:4],y[4:16],y[16:].reshape(6,3); out=[]
    for r in range(3):
        a=np.concatenate([t*sg[r],u*s3[r]]); D=np.vstack([Dp,R3]); V=a@D; Wm=(c2[r][:,None]*lam).T@d2
        out.append(np.outer(V,V)-a.sum()*(a[:,None]*D).T@D+Wm.T@Wm)
    return out
def F(y,mw): return np.concatenate([(g-np.eye(3))[np.triu_indices(3)] for g in metric(y)]+[sg@y[:4]+s3@y[4:16]-np.array(mw)])
def solve(mw,free,y):
    for _ in range(60):
        r=F(y,mw); Jm=np.array([(F(y+1e-3*u,mw)-F(y-1e-3*u,mw))/2e-3 for u in np.eye(34)[free]]).T
        y=y.copy(); y[free]-=np.linalg.pinv(Jm,rcond=1e-6)@r
    return y,abs(F(y,mw)).max()
y0=np.concatenate([np.ones(4),np.zeros(12),(4*base).ravel()]); print("  even rule: the three pace matrices alike to %.0e"%max(abs(g-np.eye(3)).max() for g in metric(y0)))
for mw in ((1e-3,2e-3,4e-3),(1e-2,3e-2,8e-2)):
    y=y0.copy(); y[:4]+=np.linalg.pinv(sg)@np.array(mw); b4=max(abs(g-np.diag(np.diag(g))).max() for g in metric(y))
    y2,l2=solve(mw,np.r_[0:4,16:34],y); y3,l3=solve(mw,np.r_[0:34],y)
    print("  weights %s of a hop: skew %.0e with even longer hops; %.0e with second neighbors uneven, too; %.0e with third ones as well (hops changed by up to %.0e); weights kept %s"%(mw,b4,l2,l3,abs(y3-y0).max(),np.round(sg@y3[:4]+s3@y3[4:16],9)))
hop=grain*sqrt(3)/4
print("  skew left by the electron's own weight 3.0e-19: parts under %.0e m if the limit reads 1e-20, %.0e m if 1e-21"%(s*1e-20/3.0e-19,s*1e-21/3.0e-19))

print("\n6 A HANDED PART (class 7)")
tq=s*1e9/(hb*c0/e0); print("  a full hand at 1 GeV: turn per part %.1e; bursts leave 2 to 9e-34 per GeV over the root of 4 pi: %.1e to %.1e, so a share under %.0e to %.0e of a full hand"%(tq,2e-34/sqrt(4*pi),9e-34/sqrt(4*pi),2e-34/sqrt(4*pi)/tq,9e-34/sqrt(4*pi)/tq))
print("\n7 PARTS THAT STRETCH: 1e-31 m today were %.0e m at the oldest light and %.0e m when the first nuclei were made (a billion kelvin), Planck's length 1.6e-35"%(s/1091,s*2.725/1e9))

print("\n8 HOW LONG A STEADY PATTERN HAS TO BE ON ROWS (class 2): beats a pair of waves takes at once, nearest neighbors, one line along the pattern")
wq=lambda q: 2*abs(np.sin(q/2)); qs=np.linspace(-pi,pi,4001)
def beats(L,b):                 # energy n b K must reach the least sum of two waves whose turns add up to n K, whole turns not counted
    K=2*pi/L
    return next(n for n in range(1,3000) if n*b*K>=(wq(qs)+wq(n*K-qs)).min()-1e-12)
for b,Ls in ((.05,(11,)),(.1,(11,)),(.5,(15,)),(.7,(21,)),(.9,(32,36)),(.99,(100,))):
    print("  pattern at %.2f of light's pace: %s"%(b,', '.join('%d parts long, %d beats'%(L,beats(L,b)) for L in Ls)))
