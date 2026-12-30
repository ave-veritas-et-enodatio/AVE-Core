"""largest slope of the electron's levels over all waves, over its slope for long waves, flip rule, x=4t: does a strong step make short electron waves outrun light? one-body, Kelvin and four ports"""
import sys; sys.path.insert(0,'/home/user/audit43/run/sums')
from nets import *
def lev(net,k,t,x):
    # waves with positions: phase by true place
    N=net['N']; H=onebody(net,-np.ones(len(net['seams'])),x=x,t=t,k=net['A']@k); return np.sort(np.linalg.eigvalsh(H))[2*N:]
rng=np.random.default_rng(1)
for name,net in (('kelvin',kelvin_prim()),('four ports',diamond_prim())):
    B=2*np.pi*np.linalg.inv(net['A']).T
    for t in (.5,.75,1.,1.25,1.5,2.):
        x=4*t; e=1e-4; u=rng.standard_normal(3); u/=np.linalg.norm(u); c=lev(net,1e-3*u,t,x)[0]/1e-3; top=0; low=0
        for _ in range(1500):
            k=rng.random(3)@B; u=rng.standard_normal(3); u/=np.linalg.norm(u); 
            a,b=lev(net,k+e*u,t,x),lev(net,k-e*u,t,x); v=abs(a-b)/(2*e); top=max(top,v.max()); low=max(low,v[:2].max())
        # best direction: gradient of each level (sampled dirs underestimates); refine by three axes
        for _ in range(1500):
            k=rng.random(3)@B; g=np.array([(lev(net,k+e*d,t,x)-lev(net,k-e*d,t,x))/(2*e) for d in np.eye(3)]); v=np.linalg.norm(g,axis=0); top=max(top,v.max()); low=max(low,v[:2].max())
        print(name,'step',t,'price',x,'long-wave speed %.4f'%c,'fastest wave over it: any level %.2f, lowest pair of levels %.2f'%(top/c,low/c),flush=True)
