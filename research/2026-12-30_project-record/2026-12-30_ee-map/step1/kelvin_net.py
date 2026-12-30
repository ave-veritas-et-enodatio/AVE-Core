"""Which material carries light's circuit?  Kelvin's 1889 net, as Whittaker describes it: every ball sits in the middle
of the tetrahedron of its four nearest neighbours and is tied to them by stiff bars; each bar carries a pair of flywheels,
spinning opposite ways, axes along the bar, so a tilted bar is pushed back.  Larmor's variant puts the flywheels INSIDE the
balls, and each ball turns with the average of its four bars.
Asked here: how many waves, and are all directions alike?   Paper sum, small signal, balls of mass 1, bars of length 1."""
import numpy as np
from scipy.linalg import null_space, eigh
rng=np.random.default_rng(5); ok=[]
def check(name,cond,txt): ok.append(bool(cond)); print(("PASS " if cond else "FAIL ")+name+": "+txt)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3.)          # the four bars
P=[np.eye(3)-np.outer(a,a) for a in n]
X=[np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]) for a in n]     # n x (.)
def pieces(k):
    D=[np.hstack([-np.eye(3),np.eye(3)*np.exp(1j*k@a)]) for a in n]                                    # uB e^{ik.n} - uA
    on_bars=sum(d.conj().T@p@d for d,p in zip(D,P))
    turnA=3/8*sum(x@d for x,d in zip(X,D)); turnB=3/8*sum(x@d*np.exp(-1j*k@a) for x,d,a in zip(X,D,n))  # mean turn of the four bars
    in_balls=(turnA.conj().T@turnA+turnB.conj().T@turnB)
    return on_bars,in_balls,np.array([a@d for a,d in zip(n,D)])
def bands(k,where,stiff=None):
    b,s,C=pieces(k); K={'bars':b,'balls':s}[where]
    if stiff is None: N=null_space(C); return eigh(N.conj().T@K@N,eigvals_only=True)
    return eigh(K+stiff*C.conj().T@C,eigvals_only=True)
cnt={len(bands(rng.uniform(-3,3,3),'bars')) for _ in range(2000)}
check("count",cnt=={2},f"6 ways to move in a cell less 4 stiff bars leaves {cnt} waves, at 2000 random wavelengths")
q=1e-3; dirs=rng.normal(size=(400,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
dirs=np.vstack([dirs,[[1,0,0]],np.array([[1,1,0]])/2**.5,np.array([[1,1,1]])/3**.5]); r={}
for where in ('bars','balls'):
    V=np.array([np.sqrt(bands(q*e,where))/q for e in dirs]); r[where]=V.max()/V.min()
    print("     flywheels on the %-5s: slowest %.6f fastest %.6f, ratio %.7f"%(where,V.min(),V.max(),r[where]))
check("flywheels on the bars: directions differ",r['bars']>1.4,"light would run %.0f %% faster one way than another"%(100*(r['bars']-1)))
check("flywheels in the balls: all directions alike",abs(r['balls']-1)<1e-5,"ratio %.8f at a wavelength of %d bars"%(r['balls'],2*np.pi/q))
for q2 in (.3,.1,.03):
    V=np.array([np.sqrt(bands(q2*e,'balls'))/q2 for e in dirs[-103:]]); print("     wavelength %6.1f bars: split %.2e"%(2*np.pi/q2,V.max()/V.min()-1))
low=min(bands(rng.uniform(-3,3,3),'balls')[0]/1 for _ in range(4000)); print("     softest wave found over 4000 wavelengths: beat^2 %.4f"%low)
g=2*np.pi/(4/np.sqrt(3)); S=np.linspace(.5,.75,2501)                        # g: one step of the reciprocal net along a cube edge
w=np.array([np.sqrt(abs(bands(g*np.array([x,x,0]),'balls')[0])) for x in S]); i=w.argmin()
check("NOT FINISHED: flywheels in the balls leave soft spots",w[i]<1e-3,"beat falls to nought at a wavelength of %.3f bars along the face diagonals (12 directions)"%(2*np.pi/(g*S[i]*2**.5)))
def energy(A,where):
    w=np.linalg.lstsq(n,-np.array([a@A@a for a in n]),rcond=None)[0]; d=[A@a+w for a in n]
    if where=='bars': E=sum(((p@x)**2).sum() for p,x in zip(P,d))/2
    else: t=3/8*sum(x@y for x,y in zip(X,d)); E=2*(t@t)/2
    return E,max(abs(a@x) for a,x in zip(n,d))
W=np.array([[0,-1,0],[1,0,0],[0,0,0.]])/2**.5; S1=np.array([[0,1,0],[1,0,0],[0,0,0.]])/2**.5; S2=np.diag([1,-1,0.])/2**.5; T=np.eye(3)/3**.5
for nm,A in (("turning",W),("shear off the axes",S1),("shear along the axes",S2)):
    print("     %-22s energy, flywheels on bars %.4f, in balls %.4f"%(nm,energy(A,'bars')[0],energy(A,'balls')[0]))
check("bars can't swell",energy(T,'bars')[1]>.1,"so there's no third wave")
check("flywheels in the balls: it resists turning only",max(energy(S1,'balls')[0],energy(S2,'balls')[0])<1e-12<energy(W,'balls')[0],"MacCullagh's medium of 1839")
v=np.sqrt(np.abs(bands(q*np.array([1,0,0.]),'balls',stiff=50.)))/q
check("bars that give bring the third wave back",v[2]>1.5*v[1] and v[2]<100,"bars 50 times as stiff as the flywheels: third wave at %.1f times light's pace"%(v[2]/v[1]))
def flywheel(th,tmax,H=50.,I=1.,N=200000):                                    # spin H, gimbal inertia I:  I d(rate)/dt = H d(tilt)/dt
    t=np.linspace(0,tmax,N); TH=th(t); rate=H*(TH-TH[0])/I; return t,TH,np.cumsum(rate)*(t[1]-t[0]),-2*H*rate
t,TH,ang,tq=flywheel(lambda t:1e-3*np.sin(3*t),20.); s=np.polyfit(TH,tq,1)[0]
check("a flywheel is a gyrator with a coil behind it, and looks like a spring",abs(s/(-2*50**2)-1)<1e-6,"push back per tilt %.1f, 2H^2/I = %.1f"%(-s,5000.))
t,TH,ang,tq=flywheel(lambda t:1e-3*(t>1e-9),40.); i=np.argmax(ang>1)
check("a steady tilt runs the gimbals over",ang[-1]>1,"tilt of 0.001: gimbal past 1 radian after %.1f, I/(H tilt) = %.1f"%(t[i],1/(50*1e-3)))
print("%d of %d"%(sum(ok),len(ok)))
