# (b),(c),(g) two-number electron: i f'= (ck) f + w0 b ; i b' = -ck b + w0 f. hbar=c=w0=1, E in E_c: kdot=E
import numpy as np
from scipy.integrate import solve_ivp
# real form: b = i B.  f'=-w0... check real/imag axes are uncoupled at k=0 and exchange strength only inside an axis
w0=1.
def rhs0(t,y,k,x0=0):
    f,b=y; return [-1j*(k*f+b),-1j*(-k*b+f)]
# at rest
f0=b0=1/np.sqrt(2); 
t=np.linspace(0,2*np.pi,9)
s=solve_ivp(rhs0,(0,2*np.pi),[f0+0j,b0+0j],t_eval=t,args=(0.,),rtol=1e-11,atol=1e-12)
f,b=s.y; B=-1j*b
print("rest: t/T, axis1 f^2, axis1 b^2, sum1 | axis2 f^2 b^2 sum2 | whole f b flow")
for i in range(len(t)):
    print("%.3f  %.4f %.4f %.4f | %.4f %.4f %.4f | %.4f %.4f %.1e"%(t[i]/2/np.pi,f[i].real**2,B[i].real**2,f[i].real**2+B[i].real**2,f[i].imag**2,B[i].imag**2,f[i].imag**2+B[i].imag**2,abs(f[i])**2,abs(b[i])**2,abs(f[i])**2-abs(b[i])**2))
# other choice: both plain real parts (no turn by a quarter for b)
print("plain real parts of f and b: f^2,b^2 ->",[(round(x.real**2,3),round(y.real**2,3)) for x,y in zip(f,b)])
# phase choice alpha
for al in(0,np.pi/4,np.pi/2):
    F=f*np.exp(1j*al);BB=B*np.exp(1j*al);print("alpha",round(al,3),"axis1 forward share vs t",np.round(F.real**2/(F.real**2+BB.real**2),3))
# in motion at .6c: flow of one axis
beta=.6;F=np.sqrt((1+beta)/2);Bb=np.sqrt((1-beta)/2);th=np.linspace(0,np.pi,7)
print("axis1 flow",F**2*np.cos(th)**2-Bb**2*np.sin(th)**2,"formula",.5*(beta+np.cos(2*th)))
print("axis1 strength",F**2*np.cos(th)**2+Bb**2*np.sin(th)**2)
# continuity inside one axis for a travelling wave: d_t rho1 + d_x j1 =0?
x=.3;tt=.7;gam=1.25;w=gam;k=gam*beta;h=1e-5
rho=lambda x,t:F**2*np.cos(k*x-w*t)**2+Bb**2*np.sin(k*x-w*t)**2
j=lambda x,t:F**2*np.cos(k*x-w*t)**2-Bb**2*np.sin(k*x-w*t)**2
print("continuity of ONE axis alone",(rho(x,tt+h)-rho(x,tt-h))/2/h+(j(x+h,tt)-j(x-h,tt))/2/h," rho1 swing term size",.5*beta*2*w)
# single axis at rest = half electron half positron
u=np.array([f0,b0]); # axis 1 only as complex wave: f=cos(t)/sqrt2 , b=i*(-?)...
fa=f.real+0j;ba=1j*B.real
pos=np.array([1,1])/2**.5;neg=np.array([1,-1])/2**.5
print("axis 1 alone: share electron level, positron level",[ (round(abs(pos@np.array([p,q]))**2/(abs(p)**2+abs(q)**2),3),round(abs(neg@np.array([p,q]))**2/(abs(p)**2+abs(q)**2),3)) for p,q in zip(fa,ba)])
# lone half with momentum p
for beta in(0,.6,.9):
    g=1/np.sqrt(1-beta**2);k=g*beta;T=2*np.pi/g
    s=solve_ivp(rhs0,(0,T),[1+0j,0j],args=(k,),rtol=1e-10,atol=1e-12,max_step=T/400,dense_output=True)
    tt=np.linspace(0,T,4001);bb=abs(s.sol(tt)[1])**2
    n=np.sum((bb[1:-1]>bb[:-2])&(bb[1:-1]>=bb[2:]))
    print("lone half beta",beta,"max handed",bb.max(),"1-b^2",1-beta**2,"maxima per beat",n)
