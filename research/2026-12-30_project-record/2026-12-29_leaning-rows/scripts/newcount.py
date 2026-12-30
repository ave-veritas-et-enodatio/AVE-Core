"""The count with both edges in it. growth g = beta2(beat + i g)/(2 pi rho), largest over the beat; beta2 from loopcut.py with the grids' own frame, rho = levels of one sign for each c/R.
First a check of loopcut.py at growing beats: on shells a level is where the loop closes on itself, det(1 - T) = 0."""
import numpy as np, sys
from scipy.optimize import brentq, root
from loopcut import loop, beta2
def shell_check(W,z0):
    f=lambda x: (lambda d:[d.real,d.imag])(np.linalg.det(np.eye(2)-loop(W,0,x[0]+1j*x[1]))); s=root(f,z0,tol=1e-10); return s.x,s.success
def growth(W,rho,dim=3,outer='soft',beats=(0,.05,.1,.2,.3,.45,.6,.8,1.0,1.3,1.6),full=False,**kw):
    best=(0,0)
    for b in beats:
        f=lambda lg: np.log(max(beta2(loop(W,0,b+1j*np.exp(lg),dim=dim,outer=outer,**kw)),1e-12)/(2*np.pi*rho))-lg
        gs=np.log(np.geomspace(3e-4,1.2,14)); v=[f(x) for x in gs]
        for i in range(len(gs)-1,0,-1):
            if v[i-1]>0>=v[i]:
                g=np.exp(brentq(f,gs[i-1],gs[i],xtol=1e-4)); best=max(best,(g,b)); break
    return best
if __name__=='__main__':
    from rows2d import ring,near
    for W in (24,50,100):
        V,Lp,ga,r,Vt=ring(W,0,L=1.7,vmax=1.5,t0=1.05,t1=1.4,dim=3); out=[]
        for x in (0,.3,.6,1.0): out+=[z for z in near(V,Lp,ga,(0.05+1j*x)/W,k=8,Vt=Vt,tol=1e-9)]
        z=max(out,key=lambda z:z.real)*W; zz=abs(z.imag)+1j*z.real; print('shells W=%d: level found %.4f at %.4f ; loop there: |det(1-T)| = %.1e'%(W,z.real,abs(z.imag),abs(np.linalg.det(np.eye(2)-loop(W,0,zz)))),flush=True)
