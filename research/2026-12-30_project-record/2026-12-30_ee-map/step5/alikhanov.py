"""Step 5, section 9: Alikhanov's root of 2 for the two neutral splits (arXiv 2601.18781 v3), with dice. 2026-12-30.
x = root of (first split / second split). The rule: (1 + x)/(1 - x) = root of 2. Same formula as a standing wave ratio with x as the share of volts thrown back.
Family of rules and dice fixed in frozen-list.md before the run. No energy involved: a relation between two readings."""
import numpy as np
from math import sqrt, erfc
from fractions import Fraction
d21,e21=7.388,.078; d31,e31=250.9,2.6                                  # JUNO, 1e-5 eV2
x=sqrt(d21/d31); rel=.5*sqrt((e21/d21)**2+(e31/d31)**2); X=3-2*sqrt(2)
print('x from JUNO: %.5f +- %.5f (%.2f %%); the rule: %.6f, so %.3f uncertainties off'%(x,x*rel,100*rel,X,abs(x-X)/(x*rel)))
print('as (1+x)/(1-x): %.4f +- %.4f, root of 2 is %.4f; as 4-term ratio (D21+D31)/(sum of roots)^2: %.5f, rule 0.75'%((1+x)/(1-x),2*x*rel/(1-x)**2,sqrt(2),(d21+d31)/(sqrt(d21)+sqrt(d31))**2))
print('in the lab\'s words: %.2f %% of the volts and %.2f %% of the watts come back, load over line %.4f, tan of %.3f degrees squared'%(100*x,100*x*x,(1+x)/(1-x),np.degrees(np.arctan(sqrt(x)))))
v=sorted({float(a) for a in range(1,6)}|{sqrt(a) for a in range(1,6)}|{a/b for a in range(1,6) for b in range(1,6)}|{sqrt(a/b) for a in range(1,6) for b in range(1,6)})
inv={'x':lambda y:y,'x^2':lambda y:sqrt(y),'1/x':lambda y:1/y,'(1+x)/(1-x)':lambda y:(y-1)/(y+1),'(1+x^2)/(1-x^2)':lambda y:sqrt((y-1)/(y+1)) if y>1 else -1,'1+x':lambda y:y-1,'1-x':lambda y:1-y}
R={}
for n,f in inv.items():
    for y in v:
        q=f(y)
        if 1e-9<q<1: R.setdefault(round(q,9),[]).append((n,y))
pts=np.array(sorted(R)); inside=pts[(pts>=.01)&(pts<=1)]
print('\nfamily: %d values, 7 forms, %d different x between 0.01 and 1 (of them %d between 0.1 and 0.3)'%(len(v),len(inside),((inside>.1)&(inside<.3)).sum()))
rng=np.random.default_rng(20261230); N=200000; t=np.exp(rng.uniform(np.log(.01),0,N)); k=np.clip(np.searchsorted(pts,t),1,len(pts)-1); near=np.minimum(abs(t-pts[k-1]),abs(t-pts[k]))/(t*rel)
real=abs(x-X)/(x*rel)
print('LUCK, line as in step 3 (at least one uncertainty): %.1f %% of the throws have some rule of the family within 1.00 uncertainty'%(100*(near<=max(1,real)).mean()))
print('the same for as close as the real one, %.3f uncertainties: %.2f %%; but a true rule would lie that close only %.1f %% of the time, so that closeness says nothing for it'%(real,100*(near<=real).mean(),100*(1-erfc(real/sqrt(2)))))
near_=np.exp(rng.uniform(np.log(.12),np.log(.25),N)); k=np.clip(np.searchsorted(pts,near_),1,len(pts)-1); q=np.minimum(abs(near_-pts[k-1]),abs(near_-pts[k]))/(near_*rel); print('only throws near the real x (0.12 to 0.25): %.1f %%'%(100*(q<=1).mean()))
print('rules of the family within two uncertainties of the real x:',[(n,round(y,4),round(p,6),round((p-x)/(x*rel),2)) for p in pts if abs(p-x)<2*x*rel for n,y in R[p]])
one=2*rel/np.log(100); print('one rule fixed beforehand, a window of one uncertainty each side: %.2f %% of the throws'%(100*one))
rel6=.5*sqrt((.024/7.53)**2+(.0047/2.5283)**2); s=sqrt(rel**2+rel6**2); z=(3*rel6)/s
print('\nWHEN COULD IT SINK? JUNO after six years (2204.13249): x to %.2f %% instead of %.2f %%'%(100*rel6,100*rel)); n6=np.random.default_rng(1); true=x*(1+rel*n6.standard_normal(N)); read=true*(1+rel6*n6.standard_normal(N))
print('if the rule is false and the truth lies as today\'s reading says, six years of JUNO sink it (3 uncertainties) in %.0f of 100 cases; and luck of the family then falls to %.0f %%'%(100*(abs(read-X)>3*rel6*read).mean(),100*(near*rel/rel6<=1).mean()))
print('what it would give today: first split from the second %.3f +- %.3f, second from the first %.1f +- %.1f (1e-5 eV2)'%(d31*X*X,e31*X*X,d21/X/X,e21/X/X))
