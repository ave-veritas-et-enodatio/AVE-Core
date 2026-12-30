"""Checks on the straight-row sum: other beats, other outer ends, a smooth lean, a lean that stops at one."""
import sys, numpy as np, time
import rows2d
from rows2d import *
import full as F
what=sys.argv[1]; R=float(sys.argv[2]); t=time.time()
def top(V,Lp,g,xs,k=40):
    out=[]
    for x in xs:
        for z in near(V,Lp,g,(0.05+1j*x)/R,k=k,tol=1e-7):
            if all(abs(z-y)>1e-7/R for y in out): out.append(z)
    gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real); return gr,len(out)
def show(tag,gr,n): print('%-46s R=%g: growing %d of %d found, fastest %s  %.0fs'%(tag,R,len(gr),n,' '.join('%.4f@%.2f'%(z.real*R,abs(z.imag)*R) for z in gr[:4]) or 'none',time.time()-t),flush=True)
if what=='beats':
    V,Lp,g,r=F.full(R)
    for a in ([0,0.7],[1.4,2.1],[2.8,3.5],[4.2,4.9],[5.6,6.3]):
        gr,n=top(V,Lp,g,a); show('beats near %s c/R'%a,gr,n)
if what=='outer':
    for L in (2.8,3.5,5.0):
        V,Lp,g,r=F.full(R,L=L); gr,n=top(V,Lp,g,[0,0.7]); show('outer end at %g R'%L,gr,n)
if what=='smooth':
    # lean with no corners: v = 1.5 * smooth bump that crosses one at R and at 0.2 R
    def lean_s(r,R,vmax=1.5,core=0.3,t0=1.5,t1=2.5):
        x=np.asarray(r,float)/R; a=vmax*np.tanh((x/0.2)*np.arctanh(1/vmax)); b=1/(1+((x)**4)*0.0+np.exp((x-1)/0.35)*(vmax-1)/(1+0*(x)))*vmax
        return a*b/vmax*1.0
    old=F.lean; F.lean=lean_s; V,Lp,g,r=F.full(R); xx=np.linspace(0.02,2,100)*R; v=lean_s(xx,R); print('smooth lean: largest %.3f, one at r/R = %s'%(v.max(),np.round(xx[1:][np.diff(np.sign(v-1))!=0]/R,2)))
    gr,n=top(V,Lp,g,[0,0.7]); show('smooth lean',gr,n)
if what=='one':
    for vm in (1.0,0.98,1.05,1.1,1.2):
        V,Lp,g,r=F.full(R,vmax=vm); gr,n=top(V,Lp,g,[0,0.7]); show('lean at most %g'%vm,gr,n)
