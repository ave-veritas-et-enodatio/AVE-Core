import sys,time; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/user/audit63/src3')
import numpy as np
from engine import nets, stack, vacuum as V, software as S
from mpmath import mp, mpf, matrix, svd_r
for nm,f in ():
    a=f(); b=f(coil=1.1,cap=1/1.1); 
    la,lb=nets.light(a),nets.light(b); pa,pb=nets.push(a,reach=24),nets.push(b,reach=24)
    ea,eb=[np.trace(nets.field_strength(x))/3 for x in (a,b)]
    # push in absolute units = strength/(4 pi eps r^2): alpha goes as 1/(eps*pace)
    print(nm,'same drawing',a.fingerprint()==b.fingerprint(),'pace',la['pace'],lb['pace'],'waves',la['waves'],lb['waves'],'push strength ratio',(pb['strength']/eb)/(pa['strength']/ea), 'powers',pa['power'],pb['power'])
s=V.parts_settings(1e-31,__import__('materials.rows',fromlist=['WORDS']).WORDS,61); sh={x.id:x.value for x in s if x.id.startswith('share_')}
q=stack.check(list(sh.values()),1.0); print('stack.check',q)
mp.dps=60
def small(w,N):
    # at p=0 the stack splits: 2 bidiagonal ladders, w on the spot and 1 to the next; lowest = smallest singular value
    # via inverse: smallest sv by power iteration on (B^T B)^-1
    w=mpf(w); x=[mpf(1)]*N
    for _ in range(12):
        # solve B^T y = x (lower), then B z = y (upper), B[i,i]=w,B[i,i+1]=-1
        y=[mpf(0)]*N
        for i in range(N): y[i]=(x[i]+(y[i-1] if i else 0))/w
        z=[mpf(0)]*N
        for i in reversed(range(N)): z[i]=(y[i]+(z[i+1] if i<N-1 else 0))/w
        n=mp.sqrt(sum(t*t for t in z)); lam=n/mp.sqrt(sum(t*t for t in x)); x=[t/n for t in z]
    return 1/mp.sqrt(lam)
loc=V.local(1e-31)
print('check against stack.py at 12 stages, w=.5:',float(small(.5,12)),stack.lowest([0,0,0],.5,1.0,12))
for k,w in sh.items():
    m=small(w,61); m2=small(w*1.0114297,61); print('%-8s share %.4f  weight/amount needed %.12f   share up 1.143%%: weight x %.4f   GeV at one part %.3e'%(k,w,float(m/mpf(loc['amount'][k[6:]])),float(m2/m),float(m)*loc['q']))
