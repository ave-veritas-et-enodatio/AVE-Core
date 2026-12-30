"""Flat wall of six, all states; and a flat wall of five with one more seam hanging on a corner (what neighbours do to a wall)."""
from lce import *
x=float(sys.argv[1]); d=lambda L,k: np.array([np.cos(2*np.pi*k/L),np.sin(2*np.pi*k/L),0])
out=np.array([-(d(5,0)-d(5,4))]); a=(d(5,4)-d(5,0)); a/=np.linalg.norm(a)      # at corner 0 the ring's seams leave along d0 and -d4; the two others go outward, up and down
b=(-d(5,0)+d(5,4)); b/=np.linalg.norm(b); leg=np.array([0,0,1])*np.sqrt(2/3)+b*np.sqrt(1/3)
for w in FAIR:
    t0=time.time(); r=[(k,(k+1)%5,d(5,k)) for k in range(5)]; e5=[level(5,r,[u,1,1,1,1],w,x,.75,1,0,1e-8) for u in (1,-1)]; g=[level(6,r+[(0,5,leg)],[u]+[1]*5,w,x,.75,1,0,1e-8) for u in (1,-1)]
    print("x %g %s wall of five, odd part alone %+.5f, with one seam hanging on %+.5f, so each of ten seams changes it by %+.1f %% | %.0f s"%(x,nm(w),(e5[0]-e5[1])/2,(g[0]-g[1])/2,100*((g[0]-g[1])/(e5[0]-e5[1])-1),time.time()-t0),flush=True)
    r=[(k,(k+1)%6,d(6,k)) for k in range(6)]; e6=[level(6,r,[u]+[1]*5,w,x,.75,1,0,1e-8) for u in (1,-1)]; p6=level(6,r[:5],[1]*5,w,x,.75,1,0,1e-8); p5=level(5,r[:4],[1]*4,w,x,.75,1,0,1e-8)
    print("     wall of six beyond its open pieces: %+.5f %+.5f | %.0f s"%(e6[0]-6*(p6-p5),e6[1]-6*(p6-p5),time.time()-t0),flush=True)
