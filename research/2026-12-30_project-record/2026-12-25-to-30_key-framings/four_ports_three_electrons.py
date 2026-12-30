"""Published model of Fu, Kane and Mele (2007) on the four-port (diamond) net: one place per voxel, two spin states,
hop t_p through port p, spin-steered hop s to second neighbors, half full.  Question: with four alike ports, how many weightless
electrons are there and where, what gives each a weight, and how even are their speeds?"""
import numpy as np, itertools
from scipy.optimize import minimize
d=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4.0      # four ports, cube edge 1
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex); S=(sx,sy,sz); I=np.eye(2)
def H(k,t,s):
    f=sum(t[p]*np.exp(1j*k@d[p]) for p in range(4))
    G=np.zeros((2,2),complex)
    for p in range(4):
        for q in range(4):
            if p==q: continue
            v=np.cross(d[p],d[q])*8            # way through port p then back through q : d_p - d_q
            G+=1j*s*np.exp(1j*k@(d[p]-d[q]))*sum(v[a]*S[a] for a in range(3))
    h=np.zeros((4,4),complex); h[:2,2:]=f*I; h[2:,:2]=np.conj(f)*I; h[:2,:2]=G; h[2:,2:]=-G
    return h
gap=lambda k,t,s: np.linalg.eigvalsh(H(np.asarray(k),t,s))[2]
X=2*np.pi*np.eye(3); L=[np.pi*np.array(v) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
t=np.ones(4); s=0.125
assert np.allclose(H(np.array([.3,.7,-1.1]),t,s),H(np.array([.3,.7,-1.1]),t,s).conj().T)
print("four alike ports: energy at the center %.3f, at the three X places %s, at the four L places %s"%(gap(np.zeros(3),t,s),[round(gap(x,t,s),12) for x in X],[round(gap(l,t,s),3) for l in L]))
rng=np.random.default_rng(1); mins=set()
for _ in range(400):
    k0=rng.uniform(-2*np.pi,2*np.pi,3); r=minimize(gap,k0,args=(t,s),method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-12,maxiter=4000))
    if r.fun<1e-5:
        k=r.x/(2*np.pi)
        # fold: X places are (odd,even,even) type up to the net's own periods (all odd or all even)
        n=np.round(k).astype(int); near=np.abs(k-n).max()<1e-3
        par=n%2; 
        if par.sum()==2: par=1-par          # (1,1,0)=(0,0,1) by a period of the net
        mins.add((near,tuple(int(v) for v in par)))
print("places without weight found from 400 starts:",sorted(mins))
print("weights with unequal ports: at each X place against the pairing |t1+t2-t3-t4|, |t1+t3-t2-t4|, |t1+t4-t2-t3|")
for _ in range(3):
    u=1+0.1*rng.normal(size=4); pr=[abs(u[0]+u[1]-u[2]-u[3]),abs(u[0]+u[2]-u[1]-u[3]),abs(u[0]+u[3]-u[1]-u[2])]
    print("   ",np.round([gap(x,u,s) for x in X],9),np.round(pr,9))
def speeds(x,s):
    e=1e-5; return [gap(x+e*np.array(v),t,s)/e for v in np.eye(3)]
for s_ in (0.05,0.125,0.25): print("steered hop %.3f: speeds at the X place along x: along its own axis %.4f, across %.4f %.4f"%((s_,)+tuple(speeds(X[0],s_))))
lo,hi=0.01,1.0
for _ in range(60):
    m=(lo+hi)/2; a=speeds(X[0],m)
    if a[1]<a[0]: lo=m
    else: hi=m
print("speeds even at a steered hop of %.6f (set by hand)"%m, np.round(speeds(X[0],m),6))
# weights of electron, muon, tau as port differences at the widest voxel
hc=1.973269804e-7; pitch=3.5e-29; beat=hc/pitch
m=np.array([0.51099895e6,105.6583755e6,1776.93e6]); a=m/beat
print("beat at 3.5e-29 m: %.3e eV ; weights in beats: %s"%(beat,a))
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4
print("ports would differ from the mean by (in beats):",T@a)
