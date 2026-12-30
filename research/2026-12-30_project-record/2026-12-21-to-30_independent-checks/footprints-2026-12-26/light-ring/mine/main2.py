# as main.py, mu searched over a wide range; also at mu = 3/4 F'(<x>), and with the old law for comparison
import sys
from ring import *; import darkF
def stat(S,P0,F,m0):
    g=np.linspace(.35,1.25,7)*m0; e=np.array([S.ring(P0+u,u,F,mx=4)['ring'] for u in g]); c=CubicSpline(g,e); u=np.linspace(g[0],g[-1],2001); r=c.derivative().roots(extrapolate=False); mins=[x for x in r if c(x,2)>0]
    return (mins[0] if mins else np.nan),e
def solve(S,name,F,Fp):
    P0=10.75; x=4.6
    for it in range(5):
        m0=.75*Fp(x); mu,e=stat(S,P0,F,m0); u=mu if mu==mu else m0
        a=S.ring(P0+u,u,F,mx=4,level=True); b=S.ring(P0+.2+u,u,F,mx=4,level=True); P1=P0-a['lvl']*.2/(b['lvl']-a['lvl']); x=a['L2']; done=abs(P1-P0)<.004; P0=P1
        if done: break
    m0=.75*Fp(x); mu,e=stat(S,P0,F,m0); o1=S.ring(P0+mu,mu,F,mx=5) if mu==mu else None; o2=S.ring(P0+m0,m0,F,mx=5); l2=S.ring(P0+m0,m0,F,mx=4,level=True)['lvl']; d=darkF.dark(S.area,S.r,P0,F,most=6)
    print("area " if S.area else "alike",name,"| bare %.3f (level at other mu %.3f) | mu/hop %.3f and %.3f | <L2> %.2f and %.2f | RINGS %.2f and %.2f | DARK %.2f | LEAD %.2f and %.2f"%(P0,l2,mu/S.hop,m0/S.hop,o1['L2'] if o1 else np.nan,o2['L2'],o1['ring'] if o1 else np.nan,o2['ring'],d['all'],d['all']-o1['ring'] if o1 else np.nan,d['all']-o2['ring']),flush=True)
if __name__=="__main__":
    area=sys.argv[1]=="area"; S=Side(area,.849 if area else .85); h=S.hop
    for I in (1.065 if area else 1.035,): solve(S,"flywheel %.3f"%I,lambda x:h/I*np.asarray(x,float),lambda x:h/I)
    for m in (0.,.5,1.,2.,4.,8.): solve(S,"m %.1f"%m,lambda x:2*h*(np.sqrt(m*m+4*np.asarray(x,float))-m),lambda x:4*h/np.sqrt(m*m+4*x))
