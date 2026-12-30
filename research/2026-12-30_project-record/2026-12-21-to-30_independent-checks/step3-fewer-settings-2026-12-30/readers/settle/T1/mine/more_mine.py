import numpy as np, math
from math import sqrt,hypot,sin,cos,atan,radians,degrees
from scipy.stats import norm
exec(open('/home/user/audit77/settle/T1/mine/dice_mine.py').read().split("N=400000")[0])
rng=np.random.default_rng(99)
# a) planted true ring read with a random error, frozen closeness = larger of distance and uncertainty
N=300000
def best(M,G,S):
    b=np.full(len(M),9.)
    for n,x in fam(M,S): b=np.minimum(b,dist(x,G))
    return np.sort(b)
M3=np.exp(rng.uniform(math.log(.1),math.log(1e4),(N,3)))
Mt=np.stack([np.full(N,me),np.full(N,mm),np.exp(rng.uniform(math.log(200),math.log(2e4),N))],1)
for nm,M in (('three',M3),('tau alone',Mt)):
  for sn,S in (('all',sg),('plus',sg[:1])):
    b=best(M,F1,S); wc=b[int(.01*N)]
    out=[]
    for f in (7.5,8,9,10,12,15,18,20,25):
        z=abs(rng.normal(size=200000)); out.append('%g: %.2f'%(f,np.mean(np.maximum(z,1)*s/f<wc)))
    print(nm,sn,'line at x%.1f'%(s/wc),'share of true rings that clear:',' '.join(out))
# c) top quark in the running
a0=1/137.035999
def inv(mu,fl): return 1/a0-sum(2*q/(3*math.pi)*math.log(mu/m) for m,q in fl if mu>m)
base=[(me,1.),(mm,1.),(300,4/3),(300,1/3),(300,1/3),(1273.,4/3),(mt,1.),(4183.,1/3)]
for lab,fl in (('no top (author)',base),('with top',base+[(172600.,4/3)])):
    tot=0; vox=197.327/1e-16
    for m in (me,mm,mt):
        x=np.linspace(math.log(m),math.log(vox),8001); y=np.array([1.5/math.pi/inv(math.exp(v),fl) for v in x]); tot+=m*(1-(1-1/inv(m,fl)/math.pi)*math.exp(-np.trapezoid(y,x)))
    print('light load',lab,tot)
# e) both sources moved
V={'average':(.22431,.00085),'kaon-muon .2253(5)':(.2253,.0005),'kaon-muon .2250(4)':(.2250,.0004),'kaon-pion .2233(5)':(.2233,.0005)}
R={'tables':(92.9/4.70,92.9/4.70*hypot(.7/1.645/92.9,.07/1.645/4.70)),'two ratios':(27.33*1.462/2,27.33*1.462/2*hypot(.16/1.645/27.33,.02/1.645/1.462)),'grids 4':(27.227*1.465/2,27.227*1.465/2*hypot(.081/27.227,.024/1.465)),'grids 3':(27.42*1.485/2,27.42*1.485/2*hypot(.12/27.42,.019/1.485)),'eta':(19.74,.34)}
for r,(x,dx) in R.items():
    sn=sin(atan(1/sqrt(x))); e=sn*.5*dx/x/(1+1/x)
    print('%-11s sine %.4f+-%.4f '%(r,sn,e),' '.join('%s: %.1f'%(v,(a-sn)/hypot(e,b)) for v,(a,b) in V.items()))
# neutrinos
z1,sd=2.246,4.3; n=2_000_000
def mc(turns,truth):
    t=np.where(rng.random(n)<.5,-abs(rng.normal(size=n))*hypot(26,sd),abs(rng.normal(size=n))*hypot(36,sd))+truth
    m=np.full(n,99.)
    for a in turns:
        d=(a-t+180)%360-180; m=np.minimum(m,np.where(d>0,d/hypot(26,sd),-d/hypot(36,sd)))
    z=rng.normal(size=n); q=m*m+z*z; return 1/np.mean(q>=z1**2+1.916**2)
print('pair 98/263:',mc((97.5,262.5),262.5),mc((97.5,262.5),97.5),'four:',[round(mc((74.8,97.5,262.5,285.2),t)) for t in (74.8,97.5,262.5,285.2)])
print('slope: weight per radian', .458985/.510532*180/math.pi, 'tilt 1e-3:',.458985/.510532*degrees(1e-3),'1e-4',.458985/.510532*degrees(1e-4))
# Alikhanov, neutrinos
a,b=sqrt(7.388e-5),sqrt(2.511e-3); print('Alikhanov',(a+b)/(b-a)); r=a/b; print(2/(1-r)**2*r*.5*hypot(.078/7.388,.021/2.511))
from scipy.optimize import brentq
def Kn(x,m2,m3): return (x+m2+m3)/(-sqrt(x)+sqrt(m2)+sqrt(m3))**2-2/3
f=lambda x:Kn(x,sqrt(x*x+7.388e-5),sqrt(x*x+2.511e-3)); x=brentq(f,1e-7,5e-3); print('usual',x,x+sqrt(x*x+7.388e-5)+sqrt(x*x+2.511e-3))
f=lambda x:Kn(x,sqrt(x*x+2.511e-3-7.388e-5),sqrt(x*x+2.511e-3)); x=brentq(f,1e-7,2e-2); print('other',x,x+sqrt(x*x+2.511e-3-7.388e-5)+sqrt(x*x+2.511e-3))
