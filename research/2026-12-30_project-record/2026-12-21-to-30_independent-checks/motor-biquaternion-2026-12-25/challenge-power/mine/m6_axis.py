import numpy as np
print("one axis, closed real pair f=a cos(p), B=-g sin(p); p=wt-kx; at one place")
for v in(0,.6,.9,1.):
    a,g=np.sqrt((1+v)/2),np.sqrt((1-v)/2);ga=np.inf if v==1 else 1/np.sqrt(1-v*v)
    p=np.linspace(0,np.pi/2,200001);f,B=a*np.cos(p),-g*np.sin(p)
    feed=-2*f*B*(0 if v==1 else 1/ga)                 # w0/w times 2 f |B| : strength passing f -> B per unit of phase
    tr=np.trapezoid(feed,p);mean=.5
    p2=np.linspace(0,np.pi,20001);fl=(a*np.cos(p2))**2-(g*np.sin(p2))**2;st=(a*np.cos(p2))**2+(g*np.sin(p2))**2
    print("  v/c %.1f: flow swing %.3f lowest %.3f ; forward %.2f->0 while backward 0->%.2f ; strength at the place %.2f..%.2f ; handed over per quarter beat %.4f of the axis's own %.1f = %.3f (1-v^2/c^2=%.3f)"%(v,np.ptp(fl)/2,fl.min(),a*a,g*g,st.min(),st.max(),tr,mean,tr/mean,1-v*v))
print("wave down the slope of a tapered line, v/c=.6")
a=1.;k=.75;w=1.25;V=1;I=(a+1j*k)*V/(-1j*w);s=V*np.conj(I);print("  P/|VI| %.3f Q/|VI| %.3f ; up: "%(s.real/abs(s),s.imag/abs(s)),end="")
I=(a-1j*k)*V/(-1j*w);s=V*np.conj(I);print("%.3f %.3f"%(s.real/abs(s),s.imag/abs(s)))
print("below cut-off w=.8 w0: V falls as exp((a-kap)x)");kap=.6;I=(a-kap)*V/(-1j*.8);s=V*np.conj(I);print("  P/|VI| %.3f"%(s.real/abs(s)))
hb=1.054571817e-34;m=9.1093837e-31;c=299792458.;lam=hb/m/c
print("electron: impedance climbs e^2 times per %.1f fm"%(lam*1e15))
f0=100e3;cc=2e8;print("bench: cut-off 100 kHz with c'=2e8 m/s: a=w0/c' = %.5f per m -> Z x e^2 every %.0f m ; as a ladder of LC sections at 1/20 cut-off per section, step %.1f %%"%(2*np.pi*f0/cc,cc/2/np.pi/f0,100*(np.exp(2/20)-1)))
print("transformer: f=b=1/r2, V->NV,I->I/N, N=1.414: P before/after",0.0,0.0,"; 0.6c wave:",(lambda f,b,N:((N*(f+b)+(f-b)/N)/2,(N*(f+b)-(f-b)/N)/2))(np.sqrt(.8),np.sqrt(.2),2**.5))
