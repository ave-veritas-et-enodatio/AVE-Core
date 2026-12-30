"""Shells at real widths: the loop closes on itself every round, so growth = ln(gain of one round)/(2 x time of one round), and the time grows as the logarithm of the width.
Growth here = where the larger eigenvalue of the loop T has size 1 (levels lie close enough together there), straight-in waves, open outside. Fitted to 2 g (b ln(W/g) + c) = ln(4 x 6.33/g^2) and carried on to real holes."""
import numpy as np
from scipy.optimize import brentq, curve_fit
from loopcut import loop
def env(W,l=0,beats=(0.02,.1,.2,.35,.5)):
    best=0
    for b in beats:
        f=lambda lg: np.log(abs(np.linalg.eigvals(loop(W,l,b+1j*np.exp(lg),outer='open'))).max())
        gs=np.log(np.geomspace(5e-3,1.0,12)); v=[f(x) for x in gs]
        for i in range(len(gs)-1,0,-1):
            if v[i-1]>0>=v[i]: best=max(best,np.exp(brentq(f,gs[i-1],gs[i],xtol=1e-4))); break
    return best
Ws=np.array([300,1000,3000,10000,30000,100000,300000]); g=[]
for W in Ws: g.append(np.exp(np.mean([np.log(env(W*f)) for f in ((.96,1.,1.04) if W<=30000 else (1.,))]))); print('shells W=%7d growth %.4f'%(W,g[-1]),flush=True)
g=np.array(g)
def solve(W,b,c): return np.array([brentq(lambda x: 2*x*(b*np.log(w/x)+c)-np.log(4*6.33/x**2),1e-4,3.) for w in np.atleast_1d(W)])
(b,c),_=curve_fit(solve,Ws,g,p0=(2.2,3.)); print('fit: time of one round = %.2f ln(W/g) + %.1f in R/c ; by hand 1/kap1 + 1/kap2 = 2.2'%(b,c), 'fit gives',np.round(solve(Ws,b,c),4))
for M in (10,67.9,4.3e6):
    r=2*6.6743e-11*M*1.98847e30/2.99792458e8**2; W=r/1e-31; x=solve(W,b,c)[0]; print('   %g suns: growth %.4f c/R, 2.7 times more every %.3g s'%(M,x,r/2.99792458e8/x))
