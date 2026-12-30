import re,numpy as np,itertools
src=open('/home/user/audit77/src/step3/luck.py').read()
pre=src.split("real = np.array")[0]
exec(pre)
nd=60000;M=m[:nd]
def run(F,w,lab):
    def near(x):
        i=np.clip(np.searchsorted(F,x),1,len(F)-1); return np.minimum(abs(x-F[i-1]),abs(x-F[i]))
    tot=np.zeros(nd);pl=np.zeros(nd);one=np.zeros(nd)
    for name,x in family(M):
        h=near(x)<w; tot+=h; 
        if name[2]==(1,1,1): pl+=h
        one+=(abs(x-1)<w)
    print(lab,'w %.2e: at least one %.3f, plus signs %.3f, hits at 1: %.3f'%(w,np.mean(tot>0),np.mean(pl>0),np.mean(one>0)))
run(F,w,'as frozen'); F2=F[F<1-1e-12]; run(F2,w,'without 1')
# planted exact ring: closeness = uncertainty of tau alone
mt0=1776.969; wp=abs(K(me,mm,mt0+dt)-2/3); run(F,wp,'ring exactly true'); run(F2,wp,'exactly true, without 1')
for f in (10,100,1e4): run(F,abs(K(me,mm,mt0+dt/f)-2/3),'true, tau read %g x better'%f)
# self-scale load
al0=1/137.035999; 
for a_tau_inv in (133.5,133.47):
    d={}
    for n,M0,ainv in(('e',me,137.036),('m',mm,136.0),('t',mt0,a_tau_inv)): d[n]=M0*(1-1/(ainv*np.pi))
    k=K(d['e'],d['m'],d['t'])
    from scipy.optimize import brentq
    t=brentq(lambda x:K(d['e'],d['m'],x)-2/3,1500,2000); print('ring kept at own-rate weights: tau own-rate %.3f, at rest %.3f, shift %.3f MeV'%(t,t/(1-1/(a_tau_inv*np.pi)),t/(1-1/(a_tau_inv*np.pi))-mt0))
