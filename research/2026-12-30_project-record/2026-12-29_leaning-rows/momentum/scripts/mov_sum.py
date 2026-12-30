"""Puts the exact counts of moving holes together: inertia of a lost wave = 2 (levels moving - levels at rest)/(levels per beat x pace^2)."""
import re, numpy as np
for f,dim,rho in (('mov_count.txt',2,0.5398),('mov_count3.txt',3,0.0987)):
    d={}
    for l in open(f):
        m=re.search(r'W=([\d.]+) pace ([\d.]+): .* mean ([\d.]+)',l)
        if m: d.setdefault(float(m[1]),{})[float(m[2])]=float(m[3])
    num=den=0
    for W,x in sorted(d.items()):
        for u in sorted(x):
            if u: a=x[u]-x[0.0]; b=rho*W**dim*u*u/2; print('%s, %g parts, pace %.2f c: %.1f levels at rest, %+.1f when it moves: %+.2f hbar/(c s)'%({2:'plane',3:'space'}[dim],W,u,x[0.0],a,a/b)); num+=a; den+=b
    print('   all together %+.3f'%(num/den))
