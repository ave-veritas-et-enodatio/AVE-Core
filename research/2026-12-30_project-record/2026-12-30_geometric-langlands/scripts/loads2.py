"""Sign-coherent version of loads.py for one gap m: the handed part of the split, right minus left, and its scaling with k.
Printed as  (right - left)/mean of the rates, divided by k d, after putting the loads on the real line (strength 1/137)."""
import sys, numpy as np
import loads as Lo
from loads import *
m=float(sys.argv[1]); mirror=len(sys.argv)>2 and sys.argv[2]=="mirror"
if mirror:                                             # the same net seen in a mirror: every position x -> -x
    Lo.mid=-Lo.mid; Lo.vec=-Lo.vec; Lo.cont=[(i,j,T,-ri,-rj) for (i,j,T,ri,rj) in Lo.cont]
kap=1/(16*np.sqrt(2)*np.pi)*137.036; rho=32*kap        # line's coil and store per contact, units hbar c/d and hbar d/c
t=0.612                                               # hop that gives the charged wave light's top speed on this net
def hand(k,W):                                        # helicity of the two waves from the contact directions
    u=k/np.linalg.norm(k); V=Lo.vec.T@W; K=np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]])
    h=V.conj().T@(1j*K)@V; n=np.trace(V.conj().T@V).real/2; return h/n
out=[]
for u in (np.array([1,1,1.])/np.sqrt(3),np.array([.3,.5,.81])/np.linalg.norm([.3,.5,.81])):
    for q in (0.1,0.05):
        k=u*q/d; 
        if mirror: s1,s2,W=bare(-k)                    # waves of the mirrored line at k are those of the net at -k
        else: s1,s2,W=bare(k)
        P0=response(k,0.0,m,L=20); om=0.05*q; P1=response(k,om,m,L=20)
        st=W.conj().T@(-P0)@W; el=W.conj().T@(P1-P0)@W/om**2; h=hand(k,W)
        xr=np.trace(st).real/2/s1*t/kap; xc=np.trace(el).real/2/(t*rho)
        gr=np.trace(h@st).real/2/s1*t/kap; gc=np.trace(h@el).real/2/(t*rho)
        g=(gr-gc)/q                                    # d(w^2)/w^2 split = 2(gr-gc)... halves: (wR-wL)/w = (gr-gc)
        out.append((q,xr,xc,gr/q,gc/q,g))
for o in out: print(f"gap 2x{m:4.2f} hop{' mirror' if mirror else ''}: kd={o[0]:.2f} loads' share ring side {o[1]:.2e} contact side {o[2]:.2e}; handed part ring {o[3]:+.3e} contact {o[4]:+.3e}; (right-left)/rate/(kd) = {o[5]:+.3e}; over the burst limit 3.2e-20 at 1e-31 m by {abs(o[5])/3.2e-20:.0e}")
