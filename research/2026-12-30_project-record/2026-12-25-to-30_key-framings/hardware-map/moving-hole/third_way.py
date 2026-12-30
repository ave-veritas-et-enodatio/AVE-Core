# A third way to put a moving hole on the rows (named by the independent check, 2026-12-29 18:08Z), worked here with my own dice.
# Inside the hole the rows' clock runs with the hole's own rain time: x_rows = X + u T (plain shift), so on the grid
#   K = V.sin k + 2|sin(k/2)| + u (sin kz - kz)            (long waves: exactly Einstein's hole, whatever u)
# "squeezed too": z_rows = Z/g + u T, so kz -> kz/g in the hole's own law and the hole takes 1/g of the room.
# m = inertia one lost wave adds, in hbar/(c s): K(u) = K0 - m u^2/2 at a fixed number of states below.
# Control: the same with sin k -> k and 2 sin(k/2) -> k must give 0 (smooth space, energy next to nothing).
import numpy as np,time
rng=np.random.default_rng(66); t0=time.time(); Lb=1.12
def lean(r,vmax,rin=0.3):
    v=np.minimum(1/np.sqrt(np.maximum(r,1e-9)),vmax); return np.where(r<rin,vmax*r/rin,v)
def K(X,k,u,vmax,squeeze):
    g=1/np.sqrt(1-u*u) if squeeze else 1.0
    r=np.sqrt((X**2).sum(1)); V=-X/r[:,None]*lean(r,vmax)[:,None]
    S=np.sin(k); H=2*np.sin(k/2); f=np.array([1,1,1/g])
    return (V*S*f).sum(1)+np.sqrt(((H*f)**2).sum(1))+u*(S[:,2]-k[:,2]), 1/g
def closed(vmax,squeeze,nb=16,n=200000,d=0.02):
    km=2*np.arccos(1/vmax); box=min(np.pi,1.5*km); dK=0.36*km**3/8; out=[]
    for b in range(nb):
        X=(rng.random((n,3))*2-1)*Lb; X=X[(X**2).sum(1)<1.25]; k=(rng.random((len(X),3))*2-1)*box
        K0,_=K(X,k,0,vmax,squeeze); Kp,_=K(X,k,d,vmax,squeeze); Km,_=K(X,k,-d,vmax,squeeze)
        q=(Kp-Km)/(2*d); c=(Kp+Km-2*K0)/d**2; hi=(K0>0)&(K0<dK); lo=(K0<0)&(K0>-dK); mid=hi|lo; rho=mid.sum()/(2*dK)
        m=((q[hi]**2).sum()-(q[lo]**2).sum())/dK**2/rho-c[mid].mean()
        if squeeze: m+=(K0<0).sum()/rho          # the hole takes 1/g = 1 - u^2/2 of the room: G changes by -G u^2/2, so K0 goes up by +G/rho u^2/2 ... sign handled below
        out.append((m,(K0<0).sum()/rho))
    o=np.array(out); return o[:,0].mean(),o[:,0].std()/nb**.5,o[:,1].mean()
print("largest lean | plain shift | squeezed too (room 1/g counted) ")
for v in (1.8,1.5,1.2,1.05,1.02):
    a=closed(v,False); b=closed(v,True)
    # squeezed: volume below K shrinks by u^2/2 G, so to keep the number of states K rises by (G/rho) u^2/2, i.e. m gets MINUS G/rho
    msq=b[0]-2*b[2]
    print("%5.2f | %+.4f +- %.4f | %+.4f +- %.4f   (G/rho = %.3f)"%(v,a[0],a[1],msq,b[1],b[2]))
print("%.0f s"%(time.time()-t0))
