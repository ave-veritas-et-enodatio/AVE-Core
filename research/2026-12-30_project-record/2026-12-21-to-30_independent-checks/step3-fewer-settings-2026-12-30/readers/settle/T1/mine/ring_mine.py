import numpy as np, math
from math import sqrt,log,pi,cos,acos,radians,degrees
from scipy.optimize import brentq
me,mm,mt,dt=0.51099895069,105.6583755,1776.93,0.09
def K(a,b,c): return (a+b+c)/(sqrt(a)+sqrt(b)+sqrt(c))**2
dk=abs(K(me,mm,mt+dt)-K(me,mm,mt))
a0=1/137.035999
hbarc=197.32698 # MeV fm
MUv=hbarc/1e-16
print('voxel rate MeV %.3e'%MUv)
tau0=brentq(lambda t:K(me,mm,t)-2/3,1500,2100); print('tau ring',tau0,(tau0-mt)/dt,(tau0/mt-1)*1e6, 'dt/mt ppm',dt/mt*1e6)
# --- scheme 1: LL running, dm/dlnmu = -(3 a/2pi) m, a fixed or running with leptons (and hadrons), one-loop start value msbar(m)=M(1-a/pi) 
def alpha_run(mu, mode):
    if mode=='fixed': return a0
    inv=1/a0
    th=[(me,1),(mm,1),(mt,1)]
    if mode in('all','allSM'):
        # quarks w/ effective thresholds 
        th+= [(300,3*4/9),(300,3/9),(450,3/9),(1500,3*4/9),(4700,3/9),(172600,3*4/9)]
    for m,w in th:
        if mu>m: inv-= w*2/(3*pi)*log(mu/m)
    return 1/inv
def factor(M,mu,mode,match='msbar'):
    # msbar mass at mu of pole M
    xs=np.linspace(log(M),log(mu),4001)
    al=np.array([alpha_run(math.exp(x),mode) for x in xs])
    integ=np.trapezoid(3*al/(2*pi),xs) if mu!=M else 0
    c= (1-a0/pi) if match=='msbar' else 1
    return c*math.exp(-integ)
for mode in ('fixed','leptons','all'):
  for nm,mu in (('tau',mt),('Z',91188.),('1e16GeV',1e19),('voxel',MUv)):
    r=[M*factor(M,mu,mode) for M in (me,mm,mt)]
    k=K(*r)
    # ring set there: tau there from e, mu
    t0=brentq(lambda t:K(r[0],r[1],t)-2/3,r[2]*.8,r[2]*1.2)
    rest=brentq(lambda M:M*factor(M,mu,mode)-t0,1500,2000)
    load=(me+mm+mt)-sum(r)
    print('%-8s %-8s K %.6f miss %.3f%% %.1f unc; tau rest %.2f off %.2f; load %.1f MeV; share tau/e %.4f'%(mode,nm,k,100*(k*1.5-1),(k-2/3)/dk,rest,rest-mt,load,r[2]/mt/(r[0]/me)))
# first order
def l1(m,mu): return m*(1-a0/pi*(1+.75*log(mu*mu/m/m)))
for nm,mu in (('tau',mt),('Z',91188.),('voxel',MUv)):
    r=[l1(m,mu) for m in (me,mm,mt)]; print('first order',nm,(K(*r)-2/3)/dk, 1883.0994-sum(r))
# classical-like: M = m0(1+ first order(Lambda, bare)) 
# g
Q=me+mm+mt
def w(d,s=1): return s*(1/3)*(1/2)*(1+sqrt(2)*np.cos(np.radians(d+np.array([0,120,240]))))**2
v=np.sqrt([me,mm,mt]);A=v.mean()
c=(v[2]/A-1)/sqrt(2); d0=degrees(acos(c)); print('twist',d0)
M0=Q/6
f=lambda d:M0*(1+sqrt(2)*np.cos(np.radians(d+np.array([0,120,240]))))**2
print(f(d0),f(d0).sum()); 
s=np.sort(f(d0+1)); print('one degree more',s,s.sum(),'electron left',s[0],'freed',s[0]-np.sort(f(d0))[0], 'exact',me-s[0])
s=np.sort(f(d0-1)); print('one degree less',s)
print('14',f(14.0),'15',f(15.0),'slope per deg',(f(d0+1e-4)-f(d0-1e-4))/2e-4)
# common / ripple
P0=3*A*A; print('common',P0,'ripple',Q-P0,'ratio-1 ppm',(P0/(Q-P0)-1)*1e6)
v2=np.sqrt([me,mm,mt+dt]);P02=3*v2.mean()**2;print('err ppm',(P02/(Q+dt-P02)-P0/(Q-P0))*1e6)
print('pole ang',degrees(math.atan2(sqrt(Q-P0),sqrt(P0))), 'pf')
