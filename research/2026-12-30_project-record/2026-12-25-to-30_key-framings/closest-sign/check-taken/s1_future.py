import numpy as np, sys
from s1_own import *
import s1_own as m
rng=np.random.default_rng(47)
# 1. size the supernova set: Omega_m +-0.015 alone in the steady model
def snfis(f):
    e=1e-4; p=np.array([0.33,0.68,0.0223,-1,0.]); q=p.copy(); q[0]+=e
    d=(model(q)[4]-model(p)[4])/e; d=d/sig*np.sqrt(n)*f; u=np.sqrt(n)*f/sig; d=d-u*(d@u)/(u@u); return 1/np.sqrt(d@d)
f=snfis(1.0)/0.015; print("supernovae: Om alone +-%.4f before, factor %.2f in each error"%(snfis(1.0),1/f))
# 2. supernova readings: steady shape with some Om of their own, chosen so that today's total is 3.2 sigma
def total(omsn):
    data=dict(real); data['S']=model(np.array([omsn,0.68,0.0223,-1,0.]))[4]
    a=fit(data,'BCS',False,f); b=fit(data,'BCS',True,f); return data,a,b
for om in (0.320,0.330,0.340,0.352):
    data,a,b=total(om); print("SN like steady Om %.3f: gain %.2f = %.2f sigma, w0 %.3f+-%.3f wa %.2f+-%.2f"%(om,a[0]-b[0],S(a[0]-b[0]),b[1][3],b[2][3],b[1][4],b[2][4]))
def solve(target):
    lo,hi=0.30,0.42
    for _ in range(18):
        mid=0.5*(lo+hi); d,a,b=total(mid)
        if S(a[0]-b[0])<target: lo=mid
        else: hi=mid
    return mid,d,a,b
def lin(data,use,p,f):
    # residuals and their slopes at p (all five numbers), by set
    sc=np.array([1e-4,1e-4,1e-6,1e-3,3e-3]); out={}
    def R(p):
        dv,dM,dH,t,mu=model(p); o={'B':baoresid(dv,dM,dH,data['B']),'C':cL@(t-data['C'])}
        if 'S' in use: o['S']=snresid(mu,data['S'],f)
        return o
    r0=R(p); J={k:np.zeros((len(r0[k]),5)) for k in r0}
    for i in range(5):
        q=p.copy(); q[i]+=sc[i]; q2=p.copy(); q2[i]-=sc[i]; a=R(q); b=R(q2)
        for k in r0: J[k][:,i]=(a[k]-b[k])/(2*sc[i])
    return r0,J
def futures(name,data,a,b,use,g=47/30.,N=40000,spread=True):
    p=b[1]; r0,J=lin(data,use,p,f)
    F=sum(J[k].T@J[k] for k in use); G=sum(J[k].T@r0[k] for k in use); c0=sum(r0[k]@r0[k] for k in use)
    FB=J['B'].T@J['B']; g1=g-1
    def best(F,G,c,idx,off):     # min over steps d on idx, others fixed at off
        o=np.array(off,float); c1=c+2*G@o+o@F@o; G1=(G+F@o)[idx]; F1=F[np.ix_(idx,idx)]; d=-np.linalg.solve(F1,G1); return c1+G1@d, d
    L=[0,1,2]; A=[0,1,2,3,4]; off=np.zeros(5); off[3]=-1-p[3]; off[4]=0-p[4]
    now=best(F,G,c0,L,off)[0]-best(F,G,c0,A,np.zeros(5))[0]
    CF=np.linalg.cholesky(np.linalg.inv(F)); CL=np.linalg.cholesky(np.linalg.inv(F[np.ix_(L,L)]))
    dl=best(F,G,c0,L,off)[1]; res={}
    for truth in ("drift real","steady"):
        s=[]
        for _ in range(N):
            if truth=="drift real": t=CF@rng.normal(size=5) if spread else np.zeros(5)
            else: t=off.copy(); t[L]=dl+(CL@rng.normal(size=3) if spread else 0)
            e=rng.normal(size=J['B'].shape[0]); Jx=np.sqrt(g1)*J['B']   # new readings: residual = Jx (d - t) - e
            Fx=g1*FB; r=-Jx@t-e; Gx=Jx.T@r; cx=r@r
            s.append(best(F+Fx,G+Gx,c0+cx,L,off)[0]-best(F+Fx,G+Gx,c0+cx,A,np.zeros(5))[0])
        s=np.array(s); z=np.array([S(v) for v in s[:6000]]); res[truth]=z
        print("%-34s today %.2f | %-10s : %.2f +- %.2f sigma, over 5: %.2f %%, over 3.4: %.0f %%, under 3: %.0f %%, went up: %.0f %%"%(name,S(now),truth,np.median(z),z.std(),100*(z>5).mean(),100*(z>3.4).mean(),100*(z<3).mean(),100*(z>S(now)).mean()))
    return res
if __name__=="__main__":
    d0=dict(real); a=fit(d0,'BC',False); b=fit(d0,'BC',True); futures("no supernovae",d0,a,b,'BC')
    om,data,a,b=solve(3.2); print("SN Om %.3f for 3.2 today; w0 %.3f+-%.3f wa %.2f+-%.2f"%(om,b[1][3],b[2][3],b[1][4],b[2][4]))
    futures("with today's supernovae",data,a,b,'BCS')
    futures("same, DESI's data tripled",data,a,b,'BCS',g=3.0)
