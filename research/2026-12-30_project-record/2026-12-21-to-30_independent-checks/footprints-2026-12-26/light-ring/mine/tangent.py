# Road 1: F is concave in x=J(J+1); the touching line is over it. Rings: plain flywheel of hop A_r=F'(x0) and offset F(x0)-x0F'(x0), x0 = the vacuum's own <L(L+1)>. Dark: J=0 or 1, plain flywheel A_d=F(1)/2. One bare price.
import sys,numpy as np
sys.path.insert(0,'/home/user/audit25/chk')
from own_balance import run,Sea,foam,dark
from fp_full import Answers,full
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
f=foam("kelvin",3)
def go(area,m,r,verbose=True):
    sea=Sea(f,area,r); hop=sea.hop; F=lambda x:2*hop*(np.sqrt(m*m+4*x)-m); Fp=lambda x:4*hop/np.sqrt(m*m+4*x)
    x0=4.
    for it in range(4):
        A=Fp(x0); Es=np.array((11.4,12.0,12.6,13.4)); R=[run(area,E,24,A=A,r=r) for E in Es]
        own=CubicSpline(Es,[o["rule"]+o["full_scatter"]+o["own"]-e for o,e in zip(R,Es)]); L2=CubicSpline(Es,[o["L2"] for o in R]); e2=brentq(own,Es[0]-.5,Es[-1]+.5); xn=float(L2(e2))
        if abs(xn-x0)<.01: break
        x0=xn
    ring=float(CubicSpline(Es,[o["ring"] for o in R])(e2)); off=F(x0)-x0*Fp(x0); P0=e2-.75*A
    a=full(Answers(sea,e2),24,A); rounds=a["upper_limit"]+a["walls_give"]+a["voxel_gives_all_rounds"]+a["ends_halves_all_rounds"]
    Ad=F(2.)/2; Ed=P0+.75*Ad; d=dark(sea,Ed,24,Ad)
    print("area " if area else "alike","m",m,"| x0 %.3f A_r %.2f hop (inertia %.2f) offset %.2f | E_r %.3f bare %.3f | rings %.2f+%.2f=%.2f (author's parts %.2f, rounds %.2f) | dark A_d %.2f hop E_d %.2f: %.2f (one %.2f more %.2f rings %.2f voxel %.2f) | LEAD %.2f (author's parts %.2f, rounds %.2f)"%(x0,A/hop,hop/A,off,e2,P0,ring,off,ring+off,a["best"]+off,rounds+off,Ad/hop,Ed,d["best"],d["one_wall"],d["more_walls"],d["rings"],d["voxel"],d["best"]-ring-off,d["best"]-a["best"]-off,d["best"]-rounds-off),flush=True)
if __name__=="__main__":
    for area,r in ((False,.85),(True,.849)):
        for m in (0,1,2,4,8): go(area,float(m),r)
