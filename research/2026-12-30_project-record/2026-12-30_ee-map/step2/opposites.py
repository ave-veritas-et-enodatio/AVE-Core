"""Step 2: the five opposites, each tried before a "can't" is written down (list frozen 17:26Z). 2026-12-30.
a a fourth output takes some of the shares ; b right halves leak through the weak port ; c the neutron has a hidden door ;
d a circuit that goes all at once at a random moment ; e other circuits with the fifth power.
Energy: a and b move no energy, they change how often. c would send 939.6 MeV somewhere unseen. d and e: see the lines below."""
from math import *
import numpy as np
from scipy.optimize import least_squares
ok=[]
def check(n,c): ok.append(bool(c)); print(('  ok    ' if c else '  FAIL  ')+n)
db=lambda p:10*log10(p)
# ---- readings of the first quark angle -------------------------------------------------------------------------------------------------------
g,dg=1.2753,.0013; Vn=sqrt(5099.33/(878.3*(1+3*g*g)*1.03983)); dVn=Vn/2*sqrt((6*g*dg/(1+3*g*g))**2+(.4/878.3)**2+(.00027/1.03983)**2)
def data(x,dx,fkfp,dfk,f0,df0):                                      # x and fkfp have to be of one kind: both for the charged ones, or both for equal up and down
    return dict(nuclei=(.97367,.00032),neutron=(Vn,dVn),K_to_pi=(.21656/f0,.21656/f0*hypot(.00035/.21656,df0/f0)),ratio=(x/fkfp,x/fkfp*hypot(dx/x,dfk/fkfp)))
sets={'FLAG 2024 (frozen choice)':data(.27599,.00041,1.1934,.0019,.9698,.0017),'the PDG\'s own average':data(.27679,.00028,1.1978,.0022,.9698,.0017),'PACS 22 for the kaon-to-pion number':data(.27599,.00041,1.1934,.0019,.9615,.0048)}
ub=.00389
def model(p,kind):
    if kind=='sum1': ud=sqrt((1-ub**2)/(1+p[0]**2)); us=p[0]*ud; e=es=0
    if kind=='fourth': ud,us=p; e=es=0
    if kind=='right': ud=sqrt((1-ub**2)/(1+p[0]**2)); us=p[0]*ud; e,es=p[1]*1e-3,p[2]*1e-3
    if kind=='right_s': ud=sqrt((1-ub**2)/(1+p[0]**2)); us=p[0]*ud; e,es=0,p[1]*1e-3
    return dict(nuclei=ud*(1+e),neutron=ud*(1+e),K_to_pi=us*(1+es),ratio=us*(1-es)/(ud*(1-e)))
def fit(d,kind,p0):
    f=lambda p:[(model(p,kind)[k]-d[k][0])/d[k][1] for k in d]; r=least_squares(f,p0,x_scale=np.maximum(np.abs(p0),1e-3)); C=np.linalg.inv(r.jac.T@r.jac); return r.x,np.sqrt(np.diag(C)),2*r.cost,len(d)-len(p0),f(r.x)
keep={}
for nm,d in sets.items():
    print('READINGS with %s: '%nm+', '.join('%s %.5f(%.0f)'%(k,v[0],v[1]*1e5) for k,v in d.items()))
    for kind,p0,txt in (('sum1',[.23],'shares add up to 1, left halves only'),('fourth',[.9737,.2245],'a. a fourth output'),('right_s',[.23,-3.],'b1. right halves in the strange winding only'),('right',[.23,-.5,-3.],'b2. right halves in both windings')):
        x,e,c2,dof,pull=fit(d,kind,p0); keep[nm,kind]=(x,e,c2,dof)
        extra=''
        if kind=='fourth': s=1-x[0]**2-x[1]**2-ub**2; es=2*hypot(x[0]*e[0],x[1]*e[1]); extra='the fourth output takes %.2f +- %.2f %% (%.0f dB)'%(100*s,100*es,db(abs(s)))
        if kind=='right_s': extra='leak %.2f +- %.2f thousandths in amplitude (%.0f dB in power)'%(x[1],e[1],2*db(abs(x[1])*1e-3))
        if kind=='right': extra='leak %.2f +- %.2f (down) and %.2f +- %.2f (strange) thousandths'%(x[1],e[1],x[2],e[2])
        print('   %-46s chi2 %5.1f for %d free  worst pull %.1f  %s'%(txt,c2,dof,max(map(abs,pull)),extra))
F='FLAG 2024 (frozen choice)'
d=sets[F]; a_,b_=d['ratio'][0]*d['nuclei'][0],d['K_to_pi'][0]; ga=(a_-b_)/hypot(hypot(d['ratio'][1]*d['nuclei'][0],d['ratio'][0]*d['nuclei'][1]),d['K_to_pi'][1])
print('   a fourth output goes halfway: the sum closes, but the kaon\'s two readings of the strange share still differ, %.5f and %.5f, %.1f uncertainties'%(a_,b_,ga)); check('a fourth output leaves the two kaon readings more than 2 uncertainties apart',ga>2)
dc=keep[F,'sum1'][2]-keep[F,'right'][2]; print('   right halves in both windings: chi2 falls by %.1f for two settings more. By luck once in %.0f'%(dc,exp(dc/2)))
check('a leak of right halves closes it',keep[F,'right'][2]<4)
x=keep[F,'right'][0]; amp=abs(x[2])*1e-3; print('   the muon allows an amplitude of up to %.1f %% (its rate allows 8.2e-4 of right halves), the kaons ask for %.2f %%'%(100*sqrt(8.2e-4),100*amp)); check('so the muon doesn\'t shut this door',amp<sqrt(8.2e-4))
# what would have to give instead, one at a time (FLAG numbers, Vud and shares as told)
r0=.27599/1.1934; us=r0*sqrt((1-ub**2)/(1+r0**2)); need_f0=.21656/us; th=.21656/.9698; r2=th/sqrt(1-ub**2-th*th); need_fk=.27599/r2
print('   or one number gives: the kaon-to-pion number %.4f instead of 0.9698(17), %.1f of its errors ; or the ratio of grips %.4f instead of 1.1934(19), %.1f of its errors'%(need_f0,(.9698-need_f0)/.0017,need_fk,(need_fk-1.1934)/.0019))
print('   or the kaon\'s muon door is %.2f %% and not 63.56 +- 0.11, %.0f of its errors. One experiment (2006) carries most of that number'%(63.56*(r2/r0)**2,63.56*(1-(r2/r0)**2)/.11))
# ---- c. a hidden door for the neutron --------------------------------------------------------------------------------------------------------
beam,db_,bott,dt_=888.0,2.0,878.3,.4; h=1-bott/beam; dh=hypot(db_/beam,dt_/bott)
print('c. THE NEUTRON: counting protons in a beam %.1f(%.1f) s, counting what is left in a bottle %.1f(%.1f) s. A hidden door would take %.2f +- %.2f %%'%(beam,db_,bott,dt_,100*h,100*dh))
for nm,V,dV in (('told angle',.97426,.00011),('nuclei',.97367,.00032)):
    t=5099.33/(V*V*(1+3*g*g)*1.03983); dt=t*sqrt((2*dV/V)**2+(6*g*dg/(1+3*g*g))**2+(.00027/1.03983)**2)
    print('   the filter (%s) says a neutron makes a proton once in %.1f(%.1f) s: %.1f uncertainties from the beam, %.1f from the bottle'%(nm,t,dt,(beam-t)/hypot(db_,dt),(bott-t)/hypot(dt_,dt)))
check('with a hidden door the filter would be off by 1 % and more than 3 uncertainties',(beam-879.0)/hypot(2,1.5)>3)
print('   the third way of counting, electrons in a beam (Japan, 2024): 877.2 +- 1.7 +4.0 -3.6 s, with the bottle')
# ---- d. a latch that noise sets off -----------------------------------------------------------------------------------------------------------
print('d. A LATCH ON THE EDGE, WITH NOISE: dx/dt = x - x^3 + noise, 3000 copies')
rng=np.random.default_rng(7); n,dt=3000,.02
def latch(D,tmax=9000.):
    x=np.full(n,-1.); t=np.full(n,np.nan); last=np.zeros(n); go=np.full(n,np.nan); live=np.arange(n); k=0
    while live.size and k*dt<tmax:
        y=x[live]; y=y+(y-y**3)*dt+sqrt(2*D*dt)*rng.standard_normal(live.size); k+=1; x[live]=y
        last[live[y<-.7]]=k*dt; hit=y>.7; j=live[hit]; t[j]=k*dt; go[j]=k*dt-last[j]; live=live[~hit]
    return t,go
t,go=latch(.065); m,s=np.nanmean(t),np.nanstd(t); print('   mean wait %.0f, spread %.0f (ratio %.3f; 1 means it never ages), the click itself %.1f: %.0f times shorter'%(m,s,s/m,np.nanmean(go),m/np.nanmean(go)))
late=t[t>m]-m; print('   those still waiting after one mean wait: %.0f more on average (%.2f of the first)'%(late.mean(),late.mean()/m))
# hipot reading: Weibull shape by maximum likelihood
def weib(t):
    k=1.
    for _ in range(80): a=t**k; k=1/((a*np.log(t)).sum()/a.sum()-np.log(t).mean())*.5+k*.5
    return k
k=weib(t); tt=t[t>25]-25; k2=weib(tt); dk=.78/sqrt(len(tt))
print('   hi-pot reading: Weibull shape %.3f from the start, %.3f +- %.3f once it has settled (25 of its own times). 1 = no wear. The start shows because every copy begins at the very bottom of its well'%(k,k2,dk))
check('once settled it goes at a random moment, with no wear',abs(k2-1)<3*dk and abs(np.std(tt)/np.mean(tt)-1)<3/sqrt(len(tt))); check('and all at once',m/np.nanmean(go)>50)
t2,_=latch(.0715); print('   but 10 %% more noise makes it go %.2f times as fast (law: %.2f). The muon: in a magnet alloy and in quartz the same life to 2 parts in a million (2196979.9 +- 2.7 and 2196981.2 +- 3.8 ps)'%(m/np.nanmean(t2),exp(.25/.065-.25/.0715)))
print('   so the noise would have to be the same in both to %.1e'%(2.1e-6/(.25/.065))); check('a latch set off by noise of its surroundings is out; one set off by a noise that is the same everywhere is not',m/np.nanmean(t2)>1.2)
# ---- e. the fifth power without the filter ----------------------------------------------------------------------------------------------------
print('e. OTHER CIRCUITS WITH THE SAME SLOPE')
kd=np.array([.01,.02,.04])
pair=lambda z:1-1.5*(np.sin(z)/z+np.cos(z)/z**2-np.sin(z)/z**3)       # two equal short antennas side by side, fed opposite: what still gets out, per 2 single ones
P=kd**4*pair(kd); sl=np.polyfit(np.log(kd),np.log(P),1)[0]; print('   two short antennas fed opposite: power climbs as the %.3fth power of the beat, counts per second as the %.3fth'%(sl,sl-1)); check('a differential pair of antennas has the fifth power as well',abs(sl-6)<.01)
mm,mt=105.6583755,1776.93; me=.51099895; Fz=lambda x:1-8*x+8*x**3-x**4-12*x*x*log(x)
R=(.1785/290.3e-15)/(1/2.1969811e-6)*Fz((me/mm)**2)/Fz((me/mt)**2)/(1+.6*(mt/80362.5)**2)*(1+7.29735e-3/2/pi*(25/4-pi**2))/(1+1/133.5/2/pi*(25/4-pi**2))
slope=log(R)/log(mt/mm); dsl=hypot(.04/17.85,.5/290.3)/log(mt/mm); print('   from the muon to the tau the slope is %.4f +- %.4f, over a factor of %.1f in weight'%(slope,dsl,mt/mm)); check('and it is 5',abs(slope-5)<3*dsl)
print('   what tells the filter from a pair of antennas: the electron shares its energy with two others, and the slope bends to 3 above the corner (top quark). The slope alone does not.')
print('%d of %d checks hold'%(sum(ok),len(ok)))
