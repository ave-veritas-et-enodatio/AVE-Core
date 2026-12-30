"""The marks: what each sheet should show, worked out without the circuit engine. Closed formulas where there are any, plain matrices otherwise."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from nets import rows,kelvin,bloch
from diamond import diamond
from uneven import foam
import box64
w=1e-31; Cl=299792458.; SLOW=1e39; tau=w/Cl*SLOW; Zp=471.113; Cw=tau/Zp; Ls=tau*Zp; e=1.602176634e-19
DIR={'100':((1,0,0),(0,1,0)),'110':((1,1,0),(0,0,1)),'111':((1,1,1),(1,-1,0))}
unit=lambda v:np.array(v,float)/np.linalg.norm(v)
# ------------------------------------------------------------------------------------------------ M1
def cube_waves(u,cells,s=None,gz=(0,0,0)):
    """three walls, three seams, by hand: curl twice, plus a coil across the walls listed in gz (in units of cut^2)"""
    k=2*np.pi/cells; s=2*np.sin(k*u/2) if s is None else s; K=np.array([[0,-s[2],s[1]],[s[2],0,-s[0]],[-s[1],s[0],0]]); f=np.sqrt(np.maximum(np.linalg.eigvalsh(K.T@K+np.diag(gz)),0))/k; return f
def m1(m,d,cells=20):
    """(pace of side1, pace of side2, push or None)"""
    u=unit(DIR[d][0]); k=2*np.pi/cells; plain=np.linalg.norm(2*np.sin(k*u/2))/k; cut=cells/15
    if m in('smooth','flashes'): return 1.,1.,None
    if m=='flywheels': import flywheels; f=np.sort(flywheels.pace(k*u)[0]); return f[0],f[1],None
    if m=='t13-never-repeats': return None
    if m=='t4-resonant': return np.hypot(plain,cut),np.hypot(plain,cut),cut
    if m=='t6-hyperbolic':
        f=cube_waves(u,cells,gz=(0,0,(2*np.pi/15)**2))
        return {'100':(plain,np.hypot(plain,cut),None),'110':(np.hypot(plain,cut),plain,None),'111':(plain,f[f>1e-6][0],f[f>1e-6][0])}[d]
    if m=='t8-long-links':
        n=np.arange(4); A=np.array([[(2*j+1.)**(2*r+1) for j in n] for r in n]); c=np.linalg.solve(A,[1.,0,0,0]); s=sum(c[j]*2*np.sin((2*j+1)*k*u/2) for j in n); p=np.linalg.norm(s)/k; return p,p,None
    if m=='swinging':
        D=np.zeros((3,3))
        for r in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]: h=unit(r); D+=4*np.sin(k*u@np.array(r)/2)**2*np.outer(h,h)
        v,V=np.linalg.eigh(D); a=unit(DIR[d][1]); b=np.cross(u,a); g=lambda x: np.sqrt(v[np.argmax(abs(V.T@x))])/k; return g(a),g(b),g(u)
    if m=='held':                                                                             # stiffness of a spring that pulls: k along it, t across it
        D=np.zeros((3,3))
        for r in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]: h=np.outer(unit(r),unit(r)); kl,kt=(0.,.5) if sum(map(abs,r))==1 else (-.25,.25); D+=4*np.sin(k*u@np.array(r)/2)**2*(kl*h+kt*(np.eye(3)-h))
        a=unit(DIR[d][1]); b=np.cross(u,a); q=lambda x: np.sqrt(max(0.,x@D@x))/k; assert abs(D@u-(u@D@u)*u).max()<1e-12; return q(a),q(b),q(u)
    net={'ours':lambda:kelvin(2**(1/3)),'t11b-four-ports':lambda:diamond()[0],'uneven':lambda:foam(8,5)}.get(m)
    if net is None: return plain,plain,None
    f=np.sqrt(np.abs(bloch(net(),k*u)[0]))/k; f=np.sort(f[(f>1e-4)])[:2]; return f[0],f[1],None
# ------------------------------------------------------------------------------------------------ M2
def ladder(m):
    """the forty voxels as a list of (shunt admittance fn, series impedance fn) blocks, in frequency; typed here on its own"""
    C=lambda c: (lambda s:s*c*Cw); L=lambda l:(lambda s:s*l*Ls); o=[]
    def step(cc=1,ll=1,sh=None,lean=0): o.append((cc,ll,sh,lean))
    if m in('rows','swinging','held','stretch','t11b-four-ports','t7-handed','t6-hyperbolic'): [step() for _ in range(40)]
    elif m=='uneven': [step(x,x) for _ in range(4) for x in(1.31,.72,.95,1.22,.61,1.05,1.38,.83,.77,1.16)]
    elif m in('t1-leaning','t1-back'): [step(lean=.1 if m=='t1-leaning' else -.1) for _ in range(40)]
    elif m=='t9-graded': [step(g,g) for g in 1+.2*np.exp(-.5*((np.arange(40)-19.5)/6)**2)]
    elif m=='t13-never-repeats':
        a,b='L','S'; x='L'
        while len(x)<40: x=''.join('LS' if q=='L' else 'L' for q in x)
        x=x[:40]; g=(1+5**.5)/2; l=np.array([g if q=='L' else 1. for q in x]); [step(q,q) for q in l/l.mean()]
    elif m=='t12-leaky': [step(sh=('left',.01/Zp)) for _ in range(40)]
    elif m=='t3-powered': [step(sh=('left',(.02 if i%2 else -.02)/Zp)) for _ in range(4) for i in range(10)]
    elif m=='t4-resonant': [step(sh=('coil',2*Ls*(15/2/np.pi)**2)) for _ in range(40)]
    return o
def through(m,f):
    """share of amplitude that gets through between two equal ohms, and what comes back, at the beats f"""
    f=np.minimum(f,4/(20*tau)) # the burst has next to nothing above four times its beat
    s=2j*np.pi*f; M=np.broadcast_to(np.eye(2,dtype=complex),(len(f),2,2)).copy(); one=np.ones_like(s); O=0*s
    mat=lambda a,b,c,d:np.stack([np.stack([a,b],-1),np.stack([c,d],-1)],-2)
    if m in('smooth','flashes'): p=np.exp(-s*40*tau); return p,O
    if m=='ours':
        A0=2**(1/3); Y1=s*3/16*A0*Cw; Z=s*A0/2*Ls; Ym=s*A0/8*Cw; Zb=s*A0*Ls
        T=mat(one,Z,O,one)@mat(one,O,Ym,one)@mat(one,Z,O,one)                      # tee, then the bridge in parallel (admittances add)
        a,b,c,d=T[:,0,0],T[:,0,1],T[:,1,0],T[:,1,1]; y11,y12,y22=d/b+1/Zb,-1/b-1/Zb,a/b+1/Zb; B=mat(-y22/y12,-1/y12,-(y11*y22-y12**2)/y12,-y11/y12); Lay=mat(one,O,Y1,one)@B@mat(one,O,Y1,one)
        for _ in range(64): M=M@Lay
    else:
        for cc,ll,sh,lean in ladder(m):
            Ya=s*cc*Cw/2; Yb=Ya; Z=s*ll*Ls
            if sh and sh[0]=='left': Ya=Ya+sh[1]
            if sh and sh[0]=='coil': Ya=Ya+1/(s*sh[1]); Yb=Yb+1/(s*sh[1])
            if lean:                                       # extra volts g(Va+Vb)/2 in the seam, extra amperes g I/2 at both walls, g = s lean tau
                g=s*lean*tau; # Va-Vb = Z I + g (Va+Vb)/2 ; I1 = Ya Va + g I/2 + I ; I = Yb Vb + g I/2 + I2
                va=(1+g/2)/(1-g/2); X=mat(va,Z/(1-g/2)/(1-g/2),O,(1+g/2)/(1-g/2)); M=M@mat(one,O,Ya,one)@X@mat(one,O,Yb,one)
            else: M=M@mat(one,O,Ya,one)@mat(one,Z,O,one)@mat(one,O,Yb,one)
    a,b,c,d=M[:,0,0],M[:,0,1],M[:,1,0],M[:,1,1]; D=a+b/Zp+c*Zp+d; return 2/D,(a+b/Zp-c*Zp-d)/D
def spectrum():
    Tb=20*tau; N=8192; dt=Tb/64; t=np.arange(N)*dt; ss=1.5*Tb; x=np.cos(2*np.pi*(t-4.5*ss)/Tb)*np.exp(-.5*((t-4.5*ss)/ss)**2); X=np.fft.rfft(x); f=np.fft.rfftfreq(N,dt); return Tb,N,dt,t,x,X,f
def m2_linear(m):
    Tb,N,dt,t,x,X,f=spectrum(); f=f.copy(); f[0]=f[1]*1e-3; H,G=through(m,f); y=np.fft.irfft(X*H,N); b=np.fft.irfft(X*G,N); E=(x**2).sum(); cen=lambda q:(t*q**2).sum()/(q**2).sum()
    r=dict(thru=(y**2).sum()/E,back=(b**2).sum()/E); r['late']=(cen(y)-cen(x))/(2*Tb) if r['thru']>.01 else None; r['gap']=1-r['thru']-r['back']; return r
def m2_pumped(mc,ml):
    """rows whose walls and seams swing at twice the light's beat: every beat talks to its neighbors two beats further on. Solved beat by beat"""
    Tb,N,dt,t,x,X,f=spectrum(); X=np.fft.fft(x); df=1/(N*dt); f0=1/Tb; j=int(round(2*f0/df)); assert abs(j*df-2*f0)<1e-9
    n=np.arange(-3,4); Kc=np.eye(7)+mc/2*(np.eye(7,k=1)+np.eye(7,k=-1)); Kl=np.linalg.inv(np.eye(7)+ml/2*(np.eye(7,k=1)+np.eye(7,k=-1))); Y=np.zeros(N,complex); B=np.zeros(N,complex)
    idx=[i for i in range(N) if abs(X[i])>1e-7*abs(X).max()]
    fr=np.fft.fftfreq(N,dt)
    for i in idx:
        s=2j*np.pi*(fr[i]+n*2*f0)+1e-7*f0; S=np.diag(s); Cm=S@Kc*Cw; Gm=Kl/Ls@np.diag(1/s); Z=np.zeros((7*41,7*41),complex)
        for q in range(41):
            a=slice(7*q,7*q+7); Z[a,a]+=Cm*(1 if 0<q<40 else .5)+(np.eye(7)/Zp if q in(0,40) else 0)
            if q<40: b=slice(7*q+7,7*q+14); Z[a,a]+=Gm; Z[b,b]+=Gm; Z[a,b]-=Gm; Z[b,a]-=Gm
        r=np.zeros(7*41,complex); r[3]=2*X[i]/Zp; v=np.linalg.solve(Z,r)
        for h in range(7): Y[(i+(h-3)*j)%N]+=v[7*40+h]; B[(i+(h-3)*j)%N]+=v[h]-(X[i] if h==3 else 0)
    y=np.fft.ifft(Y).real; b=np.fft.ifft(B).real; E=(x**2).sum(); cen=lambda q:(t*q**2).sum()/(q**2).sum(); r=dict(thru=(y**2).sum()/E,back=(b**2).sum()/E,late=(cen(y)-cen(x))/(2*Tb)); r['gap']=1-r['thru']-r['back']; return r
def m2(m):
    """three rows: upper line one way, the other way, lower line. Each: thru, other, back, gap, late"""
    if m=='t8-long-links': return None
    if m=='t2-pumped-ohms': r=m2_pumped(.1,-.1); return [dict(r,other=0)]*3
    if m=='t2-pumped-matched': r=m2_pumped(.1,.1); return [dict(r,other=0)]*3
    if m=='t5-nonlinear':                              # a simple wave: each point runs at 1/(1 + 3/2 bend v^2). Middle of the energy: half of 3/2 bend <v^4>/<v^2>
        r=m2_linear('rows'); b=.1; x=spectrum()[4]; r['late']+=.5*1.5*b*(x**4).sum()/(x**2).sum(); return [dict(r,other=0)]*3
    r=[m2_linear(m)]*3
    if m=='t1-leaning': r=[m2_linear('t1-leaning'),m2_linear('t1-back'),m2_linear('t1-leaning')]
    if m=='t6-hyperbolic': r=[m2_linear('rows'),m2_linear('rows'),m2_linear('t4-resonant')]
    if m=='t7-handed': return [dict(q,thru=q['thru']*np.cos(.4)**2,other=q['thru']*np.sin(.4)**2) for q in r]
    return [dict(q,other=0) for q in r]
def m2b():
    """forty cubes in a row, each coil coupled to the next by K and divided by 1 + 2 K: one matrix for every beat. Marks for sheet M2b"""
    Tb,N,dt,t,x,X,f=spectrum(); keep=np.where(abs(X)>1e-10*abs(X).max())[0]; keep=keep[(f[keep]>0)&(f[keep]<4/Tb)]; A=np.eye(41)[:,:40]-np.eye(41,k=-1)[:,:40]; Cd=np.r_[.5,np.ones(39),.5]*Cw; o=[]; E=(x**2).sum(); cen=lambda q:(t*q**2).sum()/(q**2).sum()
    for K in(0.,.1,-.1):
        G=A@np.linalg.inv((np.eye(40)+K*(np.eye(40,k=1)+np.eye(40,k=-1)))*Ls/(1+2*K))@A.T; Y=np.zeros_like(X); B=np.zeros_like(X)
        for i in keep: s=2j*np.pi*f[i]; M=np.diag(s*Cd)+G/s; M[0,0]+=1/Zp; M[40,40]+=1/Zp; b=np.zeros(41,complex); b[0]=2*X[i]/Zp; v=np.linalg.solve(M,b); Y[i]=v[40]; B[i]=v[0]-X[i]
        y,b=np.fft.irfft(Y,N),np.fft.irfft(B,N); o.append(dict(thru=(y**2).sum()/E,back=(b**2).sum()/E,late=(cen(y)-cen(x))/(2*Tb)))
    return o
# ------------------------------------------------------------------------------------------------ M3 to M6
m3=lambda m: dict(redder=1. if m=='stretch' else 1/1.1,keeps=1/1.1,paid=1-1/1.1)
m4=lambda m: 6.4e-28 if m=='flashes' else 0.
m5=lambda off: dict(one=1+off,stack=(1+off)**61,bucked=1+off/1e-9)
E1=e*e*SLOW/Cw/2                                              # joules: e^2 / (eps x width) / 2
def m6(m):
    kind={'ours':'ours','uneven':'uneven','t11b-four-ports':'t11b'}.get(m,'rows')
    if m=='t13-never-repeats':
        g=(1+5**.5)/2; x='L'
        while len(x)<40: x=''.join('LS' if q=='L' else 'L' for q in x)
        l=np.array([g if q=='L' else 1. for q in x[:40]]); l=(l/l.mean())[:4]; wl=[]; ix=lambda p:(p[0]%4)*16+(p[1]%4)*4+p[2]%4
        for p in np.ndindex(4,4,4):
            for d in range(3): q=list(p); q[d]+=1; wl.append((ix(p),ix(q),l[p[(d+1)%3]]*l[p[(d+2)%3]]/((l[p[d]]+l[q[d]%4])/2)))
        n,W,side=64,wl,l.sum()
    elif m in('smooth','flashes','swinging','held','t2-pumped-ohms','t2-pumped-matched','t3-powered','t5-nonlinear','t6-hyperbolic','t8-long-links','t9-graded'): return None
    else: n,W,side,_=box64.boxes()[kind]
    g=box64.charge(n,W,side)[1]*E1; pl=[int(x) for x in np.linspace(0,n-1,8).round()]; om=1e-3
    if m=='t4-resonant': g=g*abs(1/(1-(2*np.pi/15/tau/om)**2))
    if m=='t12-leaky': g=g*abs(1/(1+.01/tau/(1j*om)))
    return [float(g[i]) for i in pl]
if __name__=='__main__':
    from mbench import ALL
    for m in ALL:
        r=m2(m); print(m,[ {k:(None if v is None else round(float(v),5)) for k,v in q.items()} for q in (r if m in('t1-leaning','t6-hyperbolic') else r[:1])] if r else r)
# ------------------------------------------------------------------------------------------------ M7, M7b: Kelvin's net of 1889
def m7(spin=1.,turns=30.):
    """a flywheel that is given a small turn and held there. Exact: volts = cos(angle) x (as if it couldn't tip), solved as three plain equations without the circuit engine"""
    from scipy.integrate import solve_ivp; import flywheels
    C=flywheels.CF*Cw; r=spin*Zp; J=C*r*r; Tb=20*tau; Q=C*1.; I=lambda t:Q/(Tb/10) if Tb/10<t<Tb/5 else 0.
    def f(t,y): g,a=y; return [r*np.cos(a)*I(t)/J,g/(turns*Q)]                                         # gimbal's rate, gimbal's angle
    a=solve_ivp(f,(0,Tb/10),[0,0],rtol=1e-10,atol=1e-14); b=solve_ivp(f,(Tb/10,Tb/5),a.y[:,-1],rtol=1e-10,atol=1e-14); g,ang=b.y[:,-1]
    gone=Tb/5+(np.pi/2-ang)*turns*Q/g; plain=(1/r)*(Tb/20+(2.9-.2)*Tb)                                # when the volts cross nought; how far a gimbal that can't tip has turned by 2.9 Tb
    return [('volts of a flywheel after the push, over those of a plain capacitor',1.,1e-4),('how far its gimbals have turned by then, for each unit that the ball turned',plain/Q,2e-3*plain/Q),
            ('a flywheel that can tip: beats of the 20-bar wave until its push back is gone',gone/Tb-.15,1e-3),('joules left in both after the ball is turned back',0.,2e-4)]
def m7b():
    import flywheels as F; e=np.array([1,0,0.]); d=np.array([1,1,0])/2**.5; k=2*np.pi/20
    return [('pace over smooth, 20 bars along a cube\'s edge',F.pace(k*e)[0][0],3e-5),('third wave, bars 50 times as stiff as the flywheels: beat over light\'s',F.pace(k*e,50.)[0][2],3e-4),
            ('third wave, bars a million times as stiff: any under 20 times light\'s beat',None,0),('soft spot: pace over smooth, 2.8 bars along a face\'s diagonal',F.pace(2*np.pi/2.8*d)[0][0],3e-4)]
# ------------------------------------------------------------------------------------------------ M9, M9b
def m9():
    """the sink: shares by the net's matrix, the course in time by hand"""
    nx,ny=5,3; q=lambda i,j:j*nx+i; B=[(q(i,j),q(i+a,j+b)) for j in range(ny) for i in range(nx) for a,b in((1,0),(0,1)) if i+a<nx and j+b<ny]; A=np.zeros((nx*ny,)*2)
    for a,b in B: A[a,a]+=1; A[b,b]+=1; A[a,b]-=1; A[b,a]-=1
    t,d=q(1,1),q(3,1); keep=[k for k in range(nx*ny) if k!=d]; v=np.zeros(nx*ny); r=np.zeros(nx*ny); r[t]=1; v[keep]=np.linalg.solve(A[np.ix_(keep,keep)],r[keep]); sq=v[t]; mid=v[t]-v[q(2,1)]; rim=v[q(1,0)]-v[q(2,0)]
    R,Lw,Lc,Cj,Q,S=12.,1.2,.145,1e-3/1200,.1,1e-4; dt=1e-5; T=np.arange(0,1.9,dt); P=np.interp(T,[0,1e-3,1,1.001],[0,1,1,0])*Q*sq*R; I=np.zeros_like(T); a=np.exp(-dt*R/Lw)      # the water: one resistor and one coil
    for k in range(1,len(T)): I[k]=I[k-1]*a+(P[k]+P[k-1])/2/(sq*R)*(1-a)
    at=lambda x:np.interp(x,T,I)/Q; paid=np.trapezoid(P*I,T)
    return dict(squares=sq,mid=dict(water=mid*at(.9),cold=mid,jelly=mid),rim=dict(water=rim*at(.9),cold=rim,jelly=rim),later=mid*at(1.5),paid=dict(water=paid,cold=.5*sq*Lc*Q*Q,jelly=.5*sq*S*S/Cj),end=dict(water=paid,cold=0.,jelly=0.))
def m9b(grip=.8,room=1.):
    """four stand-ins for a wall's capacitor, as plain equations without the circuit engine"""
    from scipy.integrate import solve_ivp; two=2*np.pi; hand=lambda t:np.interp(t,[0,1e-3,20e-3,21e-3],[0,50,50,0]); o={}
    def go(f,y,T): 
        a=solve_ivp(f,(0,.021),y,rtol=1e-11,atol=1e-13,max_step=2e-4); return solve_ivp(f,(.021,T),a.y[:,-1],rtol=1e-11,atol=1e-13,dense_output=True)
    w=go(lambda t,y:[hand(t),y[0]],[0,0],5); o['spring']=o['wheels']=w.sol(4)[0]; o['turned']=w.sol(4)[1]
    g=go(lambda t,y:[np.cos(y[1])*hand(t),y[0]/room],[0,0],5); T=np.linspace(.021,5,200001); v=lambda t:np.cos(g.sol(t)[1])*g.sol(t)[0]; V=v(T); k=np.where((V[:-1]>0)&(V[1:]<=0))[0][0]; o['gone']=T[k]+V[k]*(T[k+1]-T[k])/(V[k]-V[k+1])
    for n,h in(('strong',1.),('weak',.5)):
        r=go(lambda t,y:[h*hand(t)-grip*np.sin(two*y[1]),y[0]],[0,0],5); V=r.sol(T)[0]; o[n+'_least']=V.min(); o['streamed' if n=='strong' else 'streamed_weak']=r.sol(4)[1]
        if n=='weak': k=np.where((V[:-1]>0)&(V[1:]<=0))[0][0]; o['caught']=T[k]+V[k]*(T[k+1]-T[k])/(V[k]-V[k+1])
    o['joules']={'spring':.5,'wheels':.5,'gimbals':None,'strong':None,'weak':None}; return o

