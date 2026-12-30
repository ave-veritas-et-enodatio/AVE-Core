# can uneven second (spin) and third neighbours set every skew to nought at first order, for any three weights?
import numpy as np
import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
from diamond import *
t=np.ones(4);t3=np.zeros(12);lam=np.ones(6)/4
def obs(p):
    out=[]
    for r in range(3):
        f,g=f_so(X[r],p[:4],p[4:16],p[16:])
        m=(-1j*f).real
        _,G=metric(r,p[:4],p[4:16],p[16:])
        out+= [m]+[G[0,0],G[1,1],G[2,2],G[1,2],G[0,2],G[0,1]]
    return np.array(out)
p0=np.concatenate([t,t3,lam]);o0=obs(p0)
h=1e-5;J=np.array([(obs(p0+h*e)-obs(p0-h*e))/(2*h) for e in np.eye(22)]).T
print("rank of J",np.linalg.matrix_rank(J,tol=1e-6),"of",J.shape)
im=[0,7,14]
M=np.array([1e-4,3e-4,7e-4])
# conditions: masses =M, all metric entries unchanged
b=np.zeros(21); b[im]=M
sol,res,rk,sv=np.linalg.lstsq(J,b,rcond=1e-8)
print("residual of the linear problem",np.abs(J@sol-b).max())
# only ports + third neighbours ; ports+second ; ports only
for name,cols in dict(ports=range(4),ports_second=list(range(4))+list(range(16,22)),ports_third=range(16),all=range(22)).items():
    c=list(cols);s=np.linalg.lstsq(J[:,c],b,rcond=1e-8)[0]
    print("%-14s worst leftover skew/weight-unevenness %.2e"%(name,np.abs(J[:,c]@s-b).max()/M.max()))
# T2 sector by hand: component x only
b=np.zeros(21);b[0]=1.;s=np.linalg.lstsq(J,b,rcond=1e-8)[0]
print("ports",np.round(s[:4],3));print("third",[(tuple((4*v).astype(int)),round(x,3)) for v,x in zip(third,s[4:16])]);print("second",np.round(s[16:],3))
# full non-linear check, Newton
p=p0.copy();b=o0.copy();b[im]=M
for _ in range(6): p=p+np.linalg.lstsq(J,b-obs(p),rcond=1e-8)[0]
print("after Newton: worst error",np.abs(obs(p)-b).max())
from scipy.optimize import minimize
rng=np.random.default_rng(3);B=2*np.pi*np.array([[-1,1,1],[1,-1,1],[1,1,-1]])
low=set()
for _ in range(300):
    r=minimize(E2,rng.random(3)@B,args=(p[:4],p[4:16],p[16:]),tol=1e-15)
    low.add(round(np.sqrt(r.fun),6))
print("gap minima with the repair in place",sorted(low)[:8])
# own axis against across: how it moves with the ratio lam/t and t3 (A1 dial)
for e in (0,1e-3):
    _,G=metric(0,t,t3,lam*(1+e));print("ratio off by",e,"pace own/across-1 =",np.sqrt(G[0,0]/G[1,1])-1)
print("--- numbers, port length s=1e-31 m")
hc=1.973269804e-7;s=1e-31;St=np.sqrt(3)*hc/s
for n,m in dict(e=.51099895e6,mu=105.6583755e6,tau=1776.93e6).items(): print(n,"m/sum t %.3e  twice %.3e"%(m/St,2*m/St))
tau=1776.93e6/St;el=2*.51099895e6/St
for lim in (1e-21,1e-20): print("limit",lim,"light even: s<%.2e m ; light skewed along: s<%.2e m ; digits tau %.1f mu %.1f own %.1f"%(s*lim/tau,s*lim/el,np.log10(tau/lim),np.log10(105.658e6/St/lim),np.log10(el/lim)))
