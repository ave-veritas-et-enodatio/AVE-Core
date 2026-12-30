# Q6 on rows. The two waves that a slow pattern can make sit where two levels of one matrix meet; (difference)^2 is a smooth curve in k,
# its lowest value is -4 growth^2. Nothing stepped in time.
import numpy as np, importlib.util as iu
from math import pi,sin,log10,ceil
sp=iu.spec_from_file_location("L","/home/user/audit61/sk/V2/q6_lean.py"); L=iu.module_from_spec(sp)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(L)
two=2*pi
def place(n,K,W):
    q=np.linspace(0,two,200001); f=2*abs(np.sin(q/2))+2*abs(np.sin((n*K-q)/2))-n*W
    i=np.where(f[:-1]*f[1:]<0)[0]; return [q[j] for j in i]
def D2(k,K,b,a,z,M,w0):
    e=np.linalg.eigvals(L.mat(k,K,b*K,a,z,M,True)); e=e[np.argsort(abs(e-w0))[:2]]; return ((e[0]-e[1])**2).real,(e[0]+e[1]).real/2
def growth(n,K,b,a,z):
    M=n+7; r=0
    for q in place(n,K,b*K):
        c=q; w0=2*abs(sin(q/2)); h=.6*max(a,z)**2+1e-6
        for _ in range(7):
            x=np.array([-1,-.5,0,.5,1])*h; y=np.array([D2(c+v,K,b,a,z,M,w0)[0] for v in x]); p=np.polyfit(x,y,2)
            s=-p[1]/2/p[0] if p[0]>0 else 0; c+=np.clip(s,-3*h,3*h); w0=D2(c,K,b,a,z,M,w0)[1]; h=max(h/4,3e-7)
        r=max(r,np.sqrt(max(0,-D2(c,K,b,a,z,M,w0)[0]))/2)
    return r
first=lambda b,Lp:next((n for n in range(1,400) if n*b*two/Lp>=2*abs(sin(n*pi/Lp))-1e-12),None)
if __name__=="__main__":
    print("growth at the first number n of pump beats that can make a pair; growth/W=(r z)^n")
    for lab,A in (("ohms swing",0),("matched pace",1)):
        for b,Lp in ((.5,3),(.5,4),(.5,5),(.5,6),(.7,4),(.7,6),(.9,6)):
            K=two/Lp; n=first(b,Lp); v=(.02,.04) if b==.9 or n<4 else (.08,.16)
            y=[growth(n,K,b,x if A else 0,0 if A else x) for x in v]
            print("  %-13s b=%.1f Lp=%d n=%d growth %.2e %.2e power %.2f r=%.2f"%(lab,b,Lp,n,*y,np.log2(y[1]/y[0]) if y[0]>0 else 0,(y[1]/(b*K))**(1/n)/v[1]))
    print("how long must the pattern be so that the Earth isn't hotter than it is? s=1e-31 m, 4.3e-8 W/m3 at most, lean = drag of the turning Earth")
    hb=1.0546e-34;c=2.998e8;s=1e-31;P0=hb*(c/s)**5/(pi*c**3); drag=2*6.674e-11*5.86e33/(c**3*6.371e6**2); cap=4.7e13/(4/3*pi*6.371e6**3)
    print("  P0 %.2e W/m3, drag %.2e (pace there minus back = twice that), cap %.1e"%(P0,drag,cap))
    for b in (.01,.1,.3,.5,.6,.7,.8,.9,.95,.99):
        z2=2*drag*(1-b*b)/b; out=[]
        for r in (.2,.4,1.):
            nmin=next(n for n in range(1,99) if P0*(r*r*z2)**n<cap); Lp=next(x for x in range(2,999) if first(b,x)>=nmin); out.append((nmin,Lp))
        print("  b=%.2f swing %.1e  (beats needed, parts needed) for r=0.2, 0.4, 1: %s  pump's beat there %.2f c/s"%(b,z2**.5,out,b*two/out[1][1]))
