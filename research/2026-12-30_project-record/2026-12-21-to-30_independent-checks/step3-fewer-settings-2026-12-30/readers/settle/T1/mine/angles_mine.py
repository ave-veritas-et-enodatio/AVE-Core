import numpy as np, math
from scipy.stats import chi2,norm
from math import sqrt,sin,cos,radians,degrees
s13,ds13=.02248,.00057; s12,ds12=.3036,.0064; s23=.470;  hi23,lo23=.017,.014
t1=1-2/(3*(1-s13)); e1=2/3/(1-s13)**2*ds13
z1=(t1-s12)/math.hypot(ds12,e1); print('TM1 s12',t1,e1,'z',z1)
# TM1: |U_mu1|^2=1/6=|U_tau1|^2 ; U_mu1 = -s12c23 - c12 s23 s13 e^{id}
def cosd(s23,s13):
    s12_=1-2/(3*(1-s13)); S12,C12=sqrt(s12_),sqrt(1-s12_);S23,C23=sqrt(s23),sqrt(1-s23);S13=sqrt(s13)
    return (1/6-(S12*C23)**2-(C12*S23*S13)**2)/(2*S12*C23*C12*S23*S13)
for x in (.470,.487,.456,.56,.55,.57):
    c=cosd(x,s13); print(x,'cosd',c, [round(degrees(math.acos(c)),1),round(360-degrees(math.acos(c)),1)] if abs(c)<=1 else None)
rng=np.random.default_rng(1)
# spread of the predicted turn
n=200000
g=rng.normal(size=n); x=np.where(g>0,s23+hi23*g,s23+lo23*g); y=rng.normal(s13,ds13,n)
c=np.array([cosd(a,b) for a,b in zip(x[:20000],y[:20000])]); c=c[abs(c)<=1]; D=360-np.degrees(np.arccos(c)); print('predicted turn',D.mean(),D.std())
sd=D.std()
near=360-degrees(math.acos(cosd(s23,s13)))
z2=(near-212)/math.hypot(26,sd); z2b=(near-212)/26
print('nearest',near,'z2',z2,z2b)
for a in (z1,z1-.0):
  for b in (z2,z2b,1.9):
    q=a*a+b*b; print('chi2',q,'2 dof p',chi2.sf(q,2),'1 in',1/chi2.sf(q,2), ' product of tails 1 in',1/(2*norm.sf(a)*2*norm.sf(b)))
# with four allowed turns: simulate truth = one of 4, reading spread +26/-36; nearest miss
T=np.array([cosd(.470,s13),cosd(.56,s13)]); turns=np.concatenate([np.degrees(np.arccos(T)),360-np.degrees(np.arccos(T))]); print('turns',np.sort(turns))
def miss(r): # nearest, in uncertainties using + side when truth is above reading
    d=turns[None,:]-r[:,None]; d=(d+180)%360-180
    return np.min(np.where(d>0,d/math.hypot(26,sd),-d/math.hypot(36,sd)),1)
for truth in turns:
    sg=np.where(rng.random(n)<.5,-abs(rng.normal(size=n))*26,abs(rng.normal(size=n))*36)
    m=miss(truth+sg); z=rng.normal(size=n); q=m**2+z**2
    p=np.mean(q>=z1*z1+z2*z2); print('truth',round(truth,1),'p of chi2-sum as big',p,'1 in',1/p,'both at least as big: 1 in',1/np.mean((m>=z2)&(abs(z)>=z1)))
# JUNO later
S=.0016; tot=math.hypot(ds12,S)
print('wrong rule lands within 2: ',norm.cdf((t1+2*S-s12)/tot)-norm.cdf((t1-2*S-s12)/tot))
# lucky ring
for S in (.012,.02,.03,.01):
    tau=1776.969; tot=math.hypot(.09,S); print('lucky ring at',S,norm.cdf((tau+2*S-1776.93)/tot)-norm.cdf((tau-2*S-1776.93)/tot), 'flat true only', norm.cdf((tau+2*S-1776.93)/.09)-norm.cdf((tau-2*S-1776.93)/.09))
# quarks
def rule(md,dd,ms,ds,v,dv):
    r=md/ms; t=sqrt(r); sn=t/sqrt(1+r); e=sn*.5/(1+r)*math.hypot(dd/md,ds/ms); return sn,e,(v-sn)/math.hypot(e,dv),sn/v-1
V={'PDG average .22431(85)':(.22431,.00085)}
for n_,(v,dv) in {**V,'Kl3 .2233(5)':(.2233,.0005),'Kl2 .2250(5)':(.2250,.0005),'tau .2207(14)':(.2207,.0014),'unitarity fit .22501(68)':(.22501,.00068)}.items():
    print(n_,'tables',rule(4.70,.07/1.645,92.9,.7/1.645,v,dv))
    # ratios: ms/mud 27.33(+.18-.14) ; mu/md .462(20) 90%
    R,dR,u,du=27.33,.16/1.645,.462,.020/1.645
    md=2/(1+u); print('    ratios',rule(md,md*du/(1+u),R,dR,v,dv))
    # FLAG 2024 2+1+1: ms/mud 27.227(81), mu/md .465(24)
    md=2/1.465; print('    FLAG 2+1+1',rule(md,md*.024/1.465,27.227,.081,v,dv))
    md=2/1.485; print('    FLAG 2+1',rule(md,md*.019/1.485,27.42,.12,v,dv))
    print('   at MZ (XZZ 2012) 2.82(48), 57(+18-12): ',rule(2.82,.48,57,15,v,dv))
r=92.9/4186; print('next pair',sqrt(r)/sqrt(1+r)/.0407, sqrt(57/2860)/sqrt(1+57/2860)/.0407)
for ud in (2.16/1272.9,1.38/638): 
    for ds_ in (4.70/92.9,2/(1.462)/27.33, 2.82/57): print('two springs missing', sqrt(ds_+ud), sqrt(ds_/(1+ds_)/(1+ud)+ud/(1+ud)/(1+ds_)))
print('Vub/Vcb',sqrt(2.16/1272.9),.00389/.0407,'miss',(.00389/.0407-sqrt(2.16/1272.9))/(.00389/.0407*math.hypot(16/389,13/407)),'Vtd/Vts',sqrt(4.7/92.9),(sqrt(4.7/92.9)-.207)/math.hypot(.003,.0011))
