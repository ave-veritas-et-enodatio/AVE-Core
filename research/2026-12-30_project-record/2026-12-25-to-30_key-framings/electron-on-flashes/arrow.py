# Can a half unit of turning (a spinor) be read at one flash?
#
# At a flash the reading is a two-part wave b = (b1, b2) (one half of an electron), in a space where chances are never under zero.
# Its noise N = <b b+> (and, if two alike never share, its rule A = b b+ + b+ b) is a 2 x 2 table that can't go under zero.
# Seen by somebody who moves by, b -> S b, so N -> S N S+. Such a table is an arrow in time: N = n0 + n.sigma, n0 >= |n|.
# If nothing but the throw fixes N, then the odds of N are the same for every steady observer.
# Boost along z by e: (n0+n3) -> exp(e)(n0+n3). A number that can't go under zero and has the same odds as exp(e) times itself
# for every e is nought. The same for (n0-n3) with -e. So n0 = 0, N = 0: there is no wave at that flash.
#
# Check 1: the table does turn like an arrow, and a boost multiplies n0+n3 by exp(e).
# Check 2 (dice, two directions): the arrow that the nearest flashes offer. The bigger the throw, the wider the spread of its speeds:
#          the arrow is set by the box and not by the flashes.
# Check 3: a step from flash to flash has an arrow of its own: x0 + x.sigma is never under zero for a step forward in time.
import numpy as np, math, time
rng=np.random.default_rng(43)
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex); I=np.eye(2)
def vec(N): return np.array([np.trace(N).real/2]+[np.trace(N@s).real/2 for s in (sx,sy,sz)])
worst=0
for _ in range(1000):
    M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); N=M@M.conj().T
    e=rng.normal()*2; S=np.diag([math.exp(e/2),math.exp(-e/2)])
    n=vec(N); m=vec(S@N@S.conj().T)
    want=np.array([math.cosh(e)*n[0]+math.sinh(e)*n[3],n[1],n[2],math.sinh(e)*n[0]+math.cosh(e)*n[3]])
    worst=max(worst,np.abs(m-want).max()/n[0]); assert n[0]>=np.linalg.norm(n[1:])-1e-9
print("check 1: noise table turns like an arrow in time, worst miss %.1e, always forward: PASS"%worst)
t0=time.time()
print("check 2: the SAME flashes, looked at through a box at rest and through a box of the same size that moves (speed angle 1 = 0.76 of light's speed)")
print("         arrow = sum of the steps to the nearest later flashes (none in between), two directions")
print("  flashes in the box | nearest flashes (mean) | arrow in the box at rest | arrow in the moving box | how far it moved along (1 = all the way)")
def arrow(u,v):
    o=np.argsort(u); u=u[o]; v=v[o]
    mv=np.minimum.accumulate(v); keep=np.r_[True, v[1:]<mv[:-1]]
    return 0.5*math.log(u[keep].sum()/v[keep].sum()), keep.sum()
for N in (100,1000,10000,100000):
    trials=1500 if N<=10000 else 300
    L=math.sqrt(N); A=[]; B=[]; cnt=[]
    for _ in range(trials):
        # throw over a region that holds both boxes: u up to L e, v up to L
        k=rng.poisson(N*math.e); u=rng.random(k)*L*math.e; v=rng.random(k)*L
        i=u<L; j=v<L/math.e
        if i.sum()<2 or j.sum()<2: continue
        a,c=arrow(u[i],v[i]); b,_=arrow(u[j],v[j]); A.append(a); B.append(b); cnt.append(c)
    A=np.array(A); B=np.array(B)
    print("  %9d          | %6.1f                 | %+.2f, spread %.2f       | %+.2f, spread %.2f      | %.2f +- %.2f"%(N,np.mean(cnt),A.mean(),A.std(),B.mean(),B.std(),(B-A).mean(),(B-A).std()/math.sqrt(len(A))))
print("  the arrow goes with the box and not with the flashes: they have none of their own")
print("  (%.0f s)"%(time.time()-t0))
ok=True
for _ in range(1000):
    x=rng.normal(size=3); t=np.linalg.norm(x)*(1+abs(rng.normal()))
    ok&=np.linalg.eigvalsh(t*I+x[0]*sx+x[1]*sy+x[2]*sz).min()>-1e-9
print("check 3: a step from one flash to a later one gives a table that never goes under zero:", "PASS" if ok else "FAIL")
