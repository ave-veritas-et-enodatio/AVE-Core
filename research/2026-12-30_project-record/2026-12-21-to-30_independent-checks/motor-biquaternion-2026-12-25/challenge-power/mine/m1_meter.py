# which bench line reads P/S = v/c with ordinary volts and amps?
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
print("A. uniform lossless line, out-wave share .8, in-wave share .2")
F0,B0=np.sqrt(.8),np.sqrt(.2)
z=np.linspace(0,.5,4001)[:-1]
F=F0*np.exp(-2j*np.pi*z);B=B0*np.exp(2j*np.pi*z);V=F+B;I=F-B;s=V*I.conj()
print("  P %.4f..%.4f  Q %.4f..%.4f mean %.1e |V||I| %.4f..%.4f PF %.3f..%.3f"%(s.real.min(),s.real.max(),s.imag.min(),s.imag.max(),s.imag.mean(),abs(s).min(),abs(s).max(),(s.real/abs(s)).min(),(s.real/abs(s)).max()))
st=(abs(V)**2+abs(I)**2)/2; print("  stored energy x c, (|V|^2+|I|^2)/2 : %.6f..%.6f = |f|^2+|b|^2 at EVERY place; P/that = %.4f"%(st.min(),st.max(),(s.real/st).mean()))
d=(abs(V)**2-abs(I)**2)/2; print("  volt store less amp store /2: %.4f..%.4f ; at a crest = 2|f||b| = %.4f"%(d.min(),d.max(),2*F0*B0))
print("  worst PF along line (F-B)/(F+B) = %.4f ; 2r/(1+r^2) with r=SWR=%.3f : %.4f"%((.8-.2)/1,(F0+B0)/(F0-B0),2*3/(1+9)))
print("B. line whose impedance climbs as exp(2ax), c constant, cut-off w0=a c. True telegraph equations, one wave running up")
a=1.;c=1.;Z0=50.
for v in (.1,.6,.9,.99):
    w=1/np.sqrt(1-v*v); k=w*v
    L=lambda x:Z0*np.exp(2*a*x)/c; C=lambda x:np.exp(-2*a*x)/Z0/c
    # exact outgoing wave V=exp((a-ik)x): start value of I from V' = -i w L I
    V0=1+0j; I0=(a-1j*k)*V0/(-1j*w*L(0))
    rhs=lambda x,y:[-1j*w*L(x)*y[1],-1j*w*C(x)*y[0]]
    xs=np.linspace(0,3,31); sol=solve_ivp(rhs,(0,3),[V0,I0],t_eval=xs,rtol=1e-11,atol=1e-14)
    s=sol.y[0]*sol.y[1].conj()
    pf=s.real/abs(s);q=s.imag/abs(s)
    # stored energy (true) against power: energy speed
    W=.25*(C(xs)*abs(sol.y[0])**2+L(xs)*abs(sol.y[1])**2); P=.5*s.real
    print("  v/c %.2f: PF at 31 places %.6f..%.6f ; Q/|VI| %.6f..%.6f (1/gamma %.6f); Q spread %.1e ; P/(W c) %.6f"%(v,pf.min(),pf.max(),q.min(),q.max(),1/w,np.ptp(s.imag)/abs(s.imag).mean(),(P/W/c/1).mean()))
print("  same wave running DOWN the slope:")
v=.6;w=1.25;k=.75
V0=1+0j;I0=(a+1j*k)*V0/(-1j*w*Z0); sol=solve_ivp(rhs,(0,1),[V0,I0],rtol=1e-11,atol=1e-14); 
print("C. the same in numbers: normalised volts v=V/sqrtZ, amps i=I sqrtZ; f=(v+i)/2,B=(v-i)/2 obey f_t+c f_x=-w0 B, B_t-c B_x=w0 f")
rng=np.random.default_rng(3); worst=0
for _ in range(1000):
    V,I,Vx,Ix=rng.normal(size=4);x=rng.uniform(-1,1);ZZ=Z0*np.exp(2*a*x);Lx=ZZ/c;Cx=1/ZZ/c
    Vt=-Ix/Cx;It=-Vx/Lx
    r=np.sqrt(ZZ); vn,i=V/r,I*r; vx=Vx/r-a*vn; ix=Ix*r+a*i; vt=Vt/r; it=It*r
    f,B,fx,Bx,ft,Bt=(vn+i)/2,(vn-i)/2,(vx+ix)/2,(vx-ix)/2,(vt+it)/2,(vt-it)/2
    worst=max(worst,abs(ft+c*fx+a*c*B),abs(Bt-c*Bx-a*c*f))
print("   worst miss over 1000 random cases %.1e  (= ur_power.py's own equation of 'one axis')"%worst)
print("D. a ladder of real parts: N sections, L and C stepping by a factor; 50 ohm at the start")
# lumped: per section dx=.02/a ; volts and amps at section m, driven at w, terminated by matched complex load
dx=.02;N=100
for v in(.6,):
    w=1.25;k=.75
    x=np.arange(N)*dx
    ZL=1/((k+1j*a)/(w*Z0*np.exp(2*a*N*dx)))   # V/I of the outgoing wave at the end (time e^{+iwt} below)
    Zl=ZL; rows=[]
    Vv=1.;Ii=Vv/ZL
    # time convention e^{iwt}: V'=-iwL I ; outgoing exp(-ikx): V'=(a-ik)V -> I=(a-ik)V/(-iwL)=(k+ia)V/(wL)
    for m in range(N,0,-1):
        xm=(m-.5)*dx
        Iin=Ii+1j*w*np.exp(-2*a*xm)/Z0*dx/2*Vv
        Vin=Vv+1j*w*Z0*np.exp(2*a*xm)*dx*Iin
        Iin=Iin+1j*w*np.exp(-2*a*xm)/Z0*dx/2*Vin
        Vv,Ii=Vin,Iin; s=Vv*np.conj(Ii);rows.append(s.real/abs(s))
    print("   v/c .6: power factor read at %d taps: %.4f .. %.4f"%(N,min(rows),max(rows)))
print("E. note's own volts and amps in section 3, V=(f+b)/r2, ZI=(f-b)/r2, for an electron: stores and power")
for v in(0,.6,.9):
    f,b=np.sqrt((1+v)/2),np.sqrt((1-v)/2);g=1/np.sqrt(1-v*v);V,I=(f+b)/2**.5,(f-b)/2**.5
    print("   v/c %.1f: E(V^2+I^2)=%.4f  E(V^2-I^2)=%.4f (=mc^2)  E*2VI=%.4f (=pc)  PF %.3f ; halfway meter PF %.3f"%(v,g*(V*V+I*I),g*(V*V-I*I),g*2*V*I,1 if I>0 else np.nan,v))
