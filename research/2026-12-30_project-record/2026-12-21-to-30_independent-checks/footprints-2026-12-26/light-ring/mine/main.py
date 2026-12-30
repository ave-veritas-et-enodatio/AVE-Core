import sys
from ring import *; import darkF
from scipy.optimize import brentq,minimize_scalar
def solve(S,m,mx=5,scale=1.,show=True):
    hop=S.hop; F=lambda x:scale*2*hop*(np.sqrt(m*m+4*np.asarray(x,float))-m)
    # stationary mu at fixed bare price P0; then P0 from the electron's own level
    def stat(P0,mu0):
        g=np.array([.8,.95,1.1,1.25])*mu0; e=[S.ring(P0+u,u,F,mx=4)['ring'] for u in g]; c=np.polyfit(g,e,3); r=np.roots(np.polyder(c)); r=r[np.isreal(r)].real; r=r[(r>.6*mu0)&(r<1.5*mu0)]
        return (float(r[np.argmin(abs(r-mu0))]) if len(r) else np.nan),np.array(e)
    mu=.75*scale*4*hop/np.sqrt(m*m+4*4.6); P0=10.7
    for it in range(4):
        mu1,e=stat(P0,mu); mu1=mu if np.isnan(mu1) else mu1
        a=S.ring(P0+mu1,mu1,F,mx=4,level=True); b=S.ring(P0+.2+mu1,mu1,F,mx=4,level=True); P1=P0-a['lvl']*.2/(b['lvl']-a['lvl'])
        if show: print("   it",it,"mu/hop %.3f"%(mu1/hop),"ring over mu",np.round(e,3),"lvl %.3f -> bare %.3f"%(a['lvl'],P1),flush=True)
        done=abs(P1-P0)<.004 and abs(mu1-mu)<.02*hop; P0,mu=P1,mu1
        if done: break
    o=S.ring(P0+mu,mu,F,mx=mx); a=S.ring(P0+mu,mu,F,mx=4,level=True); d=darkF.dark(S.area,S.r,P0,F)
    print(("area " if S.area else "alike"),"m",m,"scale",scale,"| mu %.3f hop, bare %.3f, E %.3f (first %.3f pull %.3f/%.3f own %.3f) X %s <L2> %.2f <F> %.2f F at mean %.2f | RINGS %.2f DARK %.2f (one %.2f more %.2f rings %.2f voxel %.2f) LEAD %.2f"%(mu/hop,P0,P0+mu,a['first'],a['pull'],a['pull2'],a['own'],np.round(o['X'],3),o['L2'],o['mF'],F(o['L2']),o['ring'],d['all'],d['one'],d['more'],d['rings'],d['voxel'],d['all']-o['ring']),flush=True)
    return P0,mu,o,d
if __name__=="__main__":
    area=sys.argv[1]=="area"; S=Side(area,.849 if area else .85)
    for m in [float(x) for x in sys.argv[2].split(",")]: solve(S,m)
