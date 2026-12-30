# (e) locked salient rotor on three equal capacitors: v = R i + d(lambda)/dt, C dv/dt = -i ; space vectors
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(3)
# table check
err=0
for _ in range(1000):
    LS=rng.uniform(1,5);LD=rng.uniform(-.9,.9)*LS;th=rng.uniform(0,2*np.pi)
    ip=rng.normal()+1j*rng.normal();im=rng.normal()+1j*rng.normal();w=1.;
    c,s=np.cos(th),np.sin(th);R=np.array([[c,-s],[s,c]]);L=R@np.diag([LS+LD,LS-LD])@R.T
    M=np.array([[LS,LD*np.exp(2j*th)],[LD*np.exp(-2j*th),LS]])@np.array([ip,np.conj(im)])
    for t in rng.uniform(0,6,3):
        i=ip*np.exp(1j*w*t)+im*np.exp(-1j*w*t); l=L@np.array([i.real,i.imag]);l=l[0]+1j*l[1]
        err=max(err,abs(l-(M[0]*np.exp(1j*w*t)+np.conj(M[1])*np.exp(-1j*w*t))))
print("table err",err, "  eigenvalues LS+-LD, both >0 for a passive machine; electron table: common +- w0, one below nought when common=0")
def sim(sal,Q,th=0.4,LS=1.,C=1.,kind="LD/LS"):
    LD=sal*LS if kind=="LD/LS" else sal*LS/2
    R=LS/np.sqrt(LS*C)/Q if Q else 0.
    c,s=np.cos(th),np.sin(th);Rt=np.array([[c,-s],[s,c]]);L=Rt@np.diag([LS+LD,LS-LD])@Rt.T;Li=np.linalg.inv(L)
    # x=(i,v): di/dt = Li(v-Ri) ; dv/dt=-i/C
    A=np.block([[-R*Li,Li],[-np.eye(2)/C,np.zeros((2,2))]])
    wd=1/np.sqrt(C*(LS+LD));wq=1/np.sqrt(C*(LS-LD));wm=(wd+wq)/2
    # start: forward rotating current, v = L-mean consistent
    Z=np.sqrt(LS/C); x0=np.array([1,0,0,Z])  # i=1 (alpha), v=+jZ i  => forward: v=jwL i
    T=np.pi/(wq-wd) if wq!=wd else 400*np.pi
    P=2*np.pi/wm
    N=int(1.5*T/P)+2; n=48; dt=P/n;U=expm(A*dt);x=x0.copy();X=[x0]
    for _ in range(N*n):
        x=U@x;X.append(x)
    X=np.array(X);i=X[:,0]+1j*X[:,1];t=np.arange(len(i))*dt
    # demod over whole cycles
    ff=[];bb=[];tt=[]
    for m in range(N):
        sl=slice(m*n,(m+1)*n);ff.append(np.mean(i[sl]*np.exp(-1j*wm*t[sl])));bb.append(np.mean(i[sl]*np.exp(1j*wm*t[sl])));tt.append(t[sl].mean())
    ff=abs(np.array(ff))**2;bb=abs(np.array(bb))**2;tt=np.array(tt);k=np.argmax(bb/(ff+bb))
    return dict(wd=wd,wq=wq,T=T,cycles=T/P,tpeak=tt[k]/T,share=(bb/(ff+bb))[k],left=(ff+bb)[k]/(ff+bb)[0],maxb=(bb.max())/(ff+bb)[0])
for sal,Q in((.01,0),(.01,1e5),(.01,1000),(.01,100),(.01,30),(.01,10),(.0,0),(.0,100),(.1,0),(.1,30),(.1,10),(.3,0),(.3,30),(.3,10),(.5,10)):
    r=sim(sal,Q);print("LD/LS",sal,"Q",Q or "inf","| T/cycles %.2f peak at %.3f T share back %.5f power left %.4g  max back/initial %.4g"%(r["cycles"],r["tpeak"],r["share"],r["left"],r["maxb"]))
