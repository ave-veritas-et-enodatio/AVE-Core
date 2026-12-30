# two checks of moving_hole.py: (a) smooth space with a cutoff that moves along with the hole must give no inertia beyond the energy,
# (b) the closed second-order formula m = (1/rho) d/dK [rho <q^2>] + <d2w/du2>, q = kz - dw/du, on the grid
import numpy as np,time,importlib.util,sys
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location("mh","/mnt/project-files/key-framings/hardware-map/moving-hole/moving_hole.py"); sys.argv=["x","1.5","1e5","7"]; mh=importlib.util.module_from_spec(spec); spec.loader.exec_module(mh)
rng=np.random.default_rng(11); Lb=1.25; t0=time.time()
def dice(n):
    y=(rng.random((n,3))*2-1)*Lb; y=y[(y**2).sum(1)<1.45]; return y
# (a)
lam=3.0; box=3.6; A=[]
for b in range(8):
    y=dice(200000); k=(rng.random((len(y),3))*2-1)*box
    def count(u):
        g=1/np.sqrt(1-u*u); K=mh.K(y,k,u,grid=False); w=K+u*k[:,2]; Kz=g*(k[:,2]-u*w); inside=(k[:,0]**2+k[:,1]**2+Kz**2)<lam**2
        return ((K<0)&inside).sum(), ((np.abs(K)<0.05)&inside).sum()/0.1
    c0,r0=count(0.0); row=[]
    for u in (0.1,0.2): cp=count(u)[0]; cm=count(-u)[0]; row.append((0.5*(cp+cm)-c0)/r0*2/u**2)
    A.append(row)
A=np.array(A); print("(a) smooth, cutoff moving along: inertia at pace 0.1: %+.3f +- %.3f, at 0.2: %+.3f +- %.3f (should be 0)"%(A[:,0].mean(),A[:,0].std()/8**.5,A[:,1].mean(),A[:,1].std()/8**.5))
# (b)
d=0.02; Q=[]; dK=0.06
for b in range(8):
    y=dice(200000); k=(rng.random((len(y),3))*2-1)*np.pi
    K0=mh.K(y,k,0.0); Kp=mh.K(y,k,d); Km=mh.K(y,k,-d)
    q=-(Kp-Km)/(2*d)          # = kz - dw/du
    c=(Kp+Km-2*K0)/d**2       # d2w/du2
    hi=(K0>0)&(K0<dK); lo=(K0<0)&(K0>-dK); mid=np.abs(K0)<dK
    rho=mid.sum()/(2*dK)
    slope=((q[hi]**2).sum()-(q[lo]**2).sum())/dK**2   # d/dK of the summed q^2 density
    Q.append((slope/rho, -0+ -(-c[mid]).mean()*1.0, slope/rho - c[mid].mean(), (q[mid]**2).mean()))
Q=np.array(Q); print("(b) formula: first part %+.2f +- %.2f, second part -<K_uu> = %+.2f, sum = %+.2f +- %.2f; mean q^2 %.3f"%(Q[:,0].mean(),Q[:,0].std()/8**.5,-Q[:,1].mean(),Q[:,2].mean(),Q[:,2].std()/8**.5,Q[:,3].mean()))
print("%.0f s"%(time.time()-t0))
