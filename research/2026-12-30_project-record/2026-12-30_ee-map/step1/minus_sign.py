"""Exclusion from Grant's picture: two alike that meet at a reflection of -1. Exact on a single line, not in three directions. 2026-12-30.
Two waves in a box, small signal, lossless; energies in units of pi^2 hbar^2 / (2 m side^2). Only levels are compared, no energy moves."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from math import *
from scipy.optimize import brentq
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.5g (wanted %.5g)'%(g,w))
print('1. ONE LINE. Two alike with a -1 where they meet')
def levels(n=140,k=5):                                                # grid of places x1 < x2 ; the wave is nought where they meet and at both ends
    h=1/(n+1); idx={(i,j):None for i in range(n) for j in range(i+1,n)}
    for a,key in enumerate(idx): idx[key]=a
    R,C,V=[],[],[]
    for (i,j),a in idx.items():
        R.append(a); C.append(a); V.append(4/h/h)
        for p,q in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if (p,q) in idx: R.append(a); C.append(idx[p,q]); V.append(-1/h/h)
    return np.sort(sl.eigsh(sp.csr_matrix((V,(R,C)),shape=(len(idx),)*2),k,sigma=0,which='LM')[0])/pi**2
f=sorted(a*a+b*b for a in range(1,9) for b in range(a+1,9))[:5]; b_=sorted(a*a+b*b for a in range(1,9) for b in range(a,9))[:5]
m=levels(); print('  with the -1 mirror   ',np.round(m,2)); print('  two under exclusion  ',f); check('   largest difference, share',max(abs(np.array(m)/f-1)),0,2e-3); print('  two that may share   ',b_)
print('2. THREE DIRECTIONS. A ball of diameter a round each, mirror -1 on it')
x=brentq(lambda x:sin(x)-x*cos(x),3.5,4.7); print('  the pair\'s own wave in a round box of radius R: exclusion takes the first odd wave, k R = %.4f ; the ball leaves the round one, k R = pi/(1 - a/R)'%x)
check('   so the ball would have to be this share of the box',1-pi/x,.3008,1e-4); print('  whatever the box. A ball that fits one box is wrong in the next: exclusion has no size of its own')
for a in (.001,.01,.1): print('  ball of %.3f R: %.1f %% more energy, where exclusion asks for %.0f %%'%(a,100*(1/(1-a)**2-1),100*((x/pi)**2-1)))
print('3. WHERE IT CAN GROW IN THREE DIRECTIONS: ends of strings in a net, with a sign rule (Levin and Wen, cond-mat/0302460): always in pairs, always with a field between them')
print('\n%d of %d checks pass'%tuple(ok))
