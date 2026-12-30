# closed second-order formula for the inertia of a lost wave, for several largest leans, two ways of putting the moving form on the grid,
# and how close the lost waves come to the grid's own edge (k = pi on one row) when the hole moves fast
import numpy as np,time,importlib.util,sys
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location("mh","/mnt/project-files/key-framings/hardware-map/moving-hole/moving_hole.py"); sys.argv=["x","1.5","1e5","7"]; mh=importlib.util.module_from_spec(spec); spec.loader.exec_module(mh)
rng=np.random.default_rng(23); t0=time.time(); Lb=1.12
def dice(n):
    y=(rng.random((n,3))*2-1)*Lb; return y[(y**2).sum(1)<1.25]
def K(y,k,u,form):
    N,b,g=mh.split(y,u); S=np.sin(k); H=2*np.sin(k/2); C=S if form==0 else H   # cross terms by sin k, or by 2 sin(k/2)
    q=(g[:,0,0]*H[:,0]**2+g[:,1,1]*H[:,1]**2+g[:,2,2]*H[:,2]**2+2*(g[:,0,1]*C[:,0]*C[:,1]+g[:,0,2]*C[:,0]*C[:,2]+g[:,1,2]*C[:,1]*C[:,2]))
    return -(b*S).sum(1)+N*np.sqrt(np.maximum(q,0))-u*k[:,2]
d=0.02
print("largest lean | k per part at most (head on) | inertia of one lost wave in hbar/(c s), cross terms by sin k | by 2 sin(k/2)")
for v in (1.8,1.5,1.2,1.1,1.05,1.02):
    mh.vmax=v; km=2*np.arccos(1/v); box=min(np.pi,1.5*km); w0=km**3/8; dK=0.12*w0*3; out=[]
    for form in (0,1):
        Q=[]
        for b in range(10):
            y=dice(150000); k=(rng.random((len(y),3))*2-1)*box
            K0=K(y,k,0.0,form); Kp=K(y,k,d,form); Km=K(y,k,-d,form)
            q=(Kp-Km)/(2*d); c=(Kp+Km-2*K0)/d**2; hi=(K0>0)&(K0<dK); lo=(K0<0)&(K0>-dK); mid=hi|lo; rho=mid.sum()/(2*dK)
            Q.append(((q[hi]**2).sum()-(q[lo]**2).sum())/dK**2/rho-c[mid].mean())
        out.append((np.mean(Q),np.std(Q)/10**.5))
    print("%5.2f | %.2f | %+.4f +- %.4f | %+.4f +- %.4f | over k^3: %+.3f"%(v,km,*out[0],*out[1],out[0][0]/km**3))
print("does the shell of lost waves reach the grid's edge when the hole moves?")
for v in (1.05,1.2,1.5):
    mh.vmax=v; r=[]
    for u in (0,0.1,0.2,0.25,0.3,0.35):
        m=0; f=0
        for uu in (u,):
            y=dice(400000); k=(rng.random((len(y),3))*2-1)*np.pi
            with np.errstate(invalid='ignore'): kk=K(y,k,uu,0)
            if np.isnan(kk).any(): r.append("%.2f c: no single moment for all rows"%u); continue
            sel=kk<0; a=np.abs(k[sel]).max() if sel.any() else 0; f=(np.abs(k[sel]).max(1)>3.05).mean() if sel.any() else 0
            r.append("%.2f c: %.2f%s"%(u,a," EDGE" if a>3.1 else ""))
    print("lean %.2f, largest k at pace "%v+"; ".join(r))
print("%.0f s"%(time.time()-t0))
