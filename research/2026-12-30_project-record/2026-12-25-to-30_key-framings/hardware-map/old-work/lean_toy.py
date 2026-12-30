# The leaning chain again, propagated to machine accuracy (Taylor series of the exact propagator).
# Positive and negative parts of the energy are counted apart, so a drift can be judged against them.
import numpy as np, time, sys
def rhs(phi,pi,v):
    d=np.diff(phi); s=0.5*(pi[:-1]+pi[1:])
    dphi=pi.copy(); h=0.5*v*d; dphi[:-1]+=h; dphi[1:]+=h
    f=d+v*s
    dpi=np.empty_like(pi); dpi[1:-1]=f[1:]-f[:-1]; dpi[0]=f[0]; dpi[-1]=-f[-1]
    return dphi,dpi
def prop(phi,pi,v,dt,order=36):
    a,b=phi.copy(),pi.copy(); s,t=phi,pi
    for n in range(1,order+1):
        s,t=rhs(s,t,v); s=s*(dt/n); t=t*(dt/n); a+=s; b+=t
    return a,b
def edens(p,q,v,ends=True):
    d=np.diff(p); e=0.5*d*d+0.25*(q[:-1]**2+q[1:]**2)+v*0.5*(q[:-1]+q[1:])*d
    if ends: e[0]+=0.25*q[0]**2; e[-1]+=0.25*q[-1]**2   # the end parts have one link only
    return e
def run(vfun,edge,n,start,width,k0,T,dt,marks,name):
    x=np.arange(n+1).astype(float); xl=x[:-1]+0.5; v=vfun(xl)
    phi=np.exp(-((x-start)/width)**2/2)*np.cos(k0*x); pi=np.gradient(phi)*(1.0)
    lim=edge*1.25; E0=None; print(name); 
    for i in range(int(round(T/dt))+1):
        t=i*dt
        if i%int(round(marks/dt))==0:
            e=edens(phi,pi,v)
            if E0 is None: E0=e[xl>lim].sum(); w0=e.sum()
            print('  t %5.0f  outside %9.4f  inside %10.4f  whole %9.6f  sum of sizes %.3g'%(t,e[xl>lim].sum()/E0,e[xl<=lim].sum()/E0,e.sum()/E0,np.abs(e).sum()/E0))
        phi,pi=prop(phi,pi,v,dt)
t0=time.time()
run(lambda x:np.sqrt(210/(x+10)),200,1600,700,60,0.15,1300,0.5,100,'steep lean, up to 4.6 times the pace of a wave in the middle')
print('%.0f s'%(time.time()-t0)); t0=time.time()
# gentle: rises to 1.5 inside, falls to 0 in the middle, as it must if the middle is a place like any other
def gentle(x):
    out=np.sqrt(200/np.maximum(x,1e-9)); u=x/200.
    vin=1.5*np.sin(np.pi*np.clip(u/1.0,0,1)*0.5+0)  # placeholder shape, joined below
    return np.where(x>=200,out,np.where(x>=200/2.25,np.minimum(out,1.5),1.5*np.minimum(1,x/60.)))
run(gentle,200,1600,700,60,0.15,1300,0.5,100,'gentle lean, 1.5 at most, falling to nothing in the middle')
print('%.0f s'%(time.time()-t0))
