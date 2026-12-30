"""My own check of the audit's numbers (independent-audit/circuit-template-2026-12-30/CHECK.md) before I took them over. 2026-12-30.
Nothing fitted. Units GeV unless said."""
from math import *
import sys; sys.path.insert(0,'/mnt/project-files/ee-map/template')
import circuit_law as L
from particle import Particle
GF=1.1663788e-5; HB=6.582119569e-25
W=Particle.from_pdgid(24); print('W in the PDG package: weight %.4f, width %.4f'%(W.mass/1e3,W.width/1e3))
# 1. the W's own door together with the muon's constant gives the corner
for G,dG,src in ((W.width/1e3,(W.width_upper or 0)/1e3,'package'),(2.137,0.050,'as in the template')):
    d=G*.1086; M=(6*sqrt(2)*pi*d/GF)**(1/3); dM=M/3*hypot(dG/G,.0009*10/1.086); print('corner from muon life + W door: %.2f +- %.2f GeV (%s), found 80.36'%(M,dM,src))
# 2. top quark
mt,mw=172.6,80.3625; x=(mw/mt)**2; g0=GF*mt**3/(8*pi*sqrt(2))*(1-x)**2*(1+2*x)
one,all9=L.w_width_gev(246.21967/sqrt(2),mw)
full=L.leak_rate_full(mt*1e3,L.BIAS)*HB*1e3*(all9/one)   # the law's own function, which had taken the measured width of the W below the line and the summed one above it
al=.108; col=1-2*al/(3*pi)*(2*pi**2/3-5/2)
print('top: W at one weight %.0f MeV, W spread over its own width %.0f MeV, with color %.0f'%(g0*1e3,full,full*col), '; lengthwise share %.3f'%(1/(1+2*x)))
# 3. slope between muon and tau
me,mm,mta=.51099895069e-3,.1056583755,1.77693
f=lambda x:1-8*x+8*x**3-x**4-12*x*x*log(x)
rmu=1/2.1969811e-6; rta=.1782/2.903e-13; drta=rta*hypot(.0004/.1782,.005/2.903)
corr=(f((me/mta)**2)/f((me/mm)**2))*(1+3/5*(mta/mw)**2)/(1+3/5*(mm/mw)**2)*(1-.00432)/(1-.00424)
p=log(rta/rmu/corr)/log(mta/mm); print('power between muon and tau: %.4f +- %.4f'%(p,drta/rta/log(mta/mm)))
# 4. luck of the ring
K=lambda a,b,c:(a+b+c)/(sqrt(a)+sqrt(b)+sqrt(c))**2
e,m,t,dt=.51099895069,105.6583755,1776.93,.09
r=K(e,m,t); s=abs(K(e,m,t+dt)-r); print('ratio %.7f +- %.7f, off 2/3 by %.1e'%(r,s,r-2/3))
for n,w in (('as close as it is',2*abs(r-2/3)),('within one uncertainty',2*s)):
    q=w/(2/3); print('  one formula, one number fixed beforehand, %s: 1 in %.0f ; a thousand of them: 1 in %.0f ; a thousand with 32 fractions each: %.2f'%(n,1/q,1/(1-(1-q)**1000),1-(1-q)**32000))
# 5. the ring at one common rate (weights at 91 GeV, arXiv 0712.1419 gives .486570, 102.718, 1746.24 MeV)
r2=K(.486570,102.718,1746.24); print('at one common rate (91 GeV): %.6f, off by %.2f %%, %.0f uncertainties'%(r2,100*(r2*1.5-1),(r2-2/3)/s))
# 6. first row
for vud,d1 in ((.97367,.00032),): 
    S=vud**2+.22431**2+.00382**2; print('first row adds to %.4f +- %.4f'%(S,hypot(2*vud*d1,2*.22431*.00085)))
# 7. slow leaks and the corner: hold strength/corner^2, move the corner from 80 to 60
for n,M in (('tau',1.77693),('bottom',4.65)):
    print(n,'moves by %.2f %% when the corner goes 80.4 -> 60 at the same constant'%(100*((1+.6*(M/60)**2)/(1+.6*(M/80.4)**2)-1)))
# 8. ringing of a hole without spin, against 18/49
print('18/49 over 0.37367 = %.3f'%(18/49/.37367))
# 9. what is left after the known loads: muonium
memu,memp=4.83633169e-3,5.446170214889e-4; r2=(1+memp)/(1+memu); d2=2455528941.0-2466061413.187*r2   # unrounded, as the audit thread asked
print('T2 miss: ratio from weights %.10f, measured minus that %.1f MHz, %.0f of its 9.8 MHz uncertainties'%(r2,d2,d2/9.8))
