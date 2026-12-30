"""Runs the drawings. Each function reads one sheet back from its .asc file, runs it in ngspice for one particle and returns what was read off."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sch import netlist, KIT; from engine import *
h=6.62607015e-34; e=1.602176634e-19; c=299792458.; hb=h/2/np.pi
MeV={'light':0.,'electron':0.51099895069,'proton':938.27208943,'neutrino':5e-8}; SLOW={'light':1e20,'electron':1e20,'proton':1e23,'neutrino':1e13}
REF={**MeV,'light':0.51099895069}                      # light has no scale of its own and borrows the electron's
F0={p:m*1e6*e/h for p,m in REF.items()}; CH={'light':0,'electron':-1,'proton':1,'neutrino':0}
P4=('light','electron','proton','neutrino')
N=lambda f:netlist(KIT+f+'.asc')
cx=lambda d,i:d[:,1+2*i]+1j*d[:,2+2*i]
def poles(f,z,n=9,floor=6):
    """notes of a lossless line: 1/answer passes nought there"""
    ph=np.angle(z[np.argmax(abs(z))]); g=(np.exp(1j*ph)/z).real; a=abs(z); out=[]
    for i in range(1,len(f)-2):
        if g[i]*g[i+1]<0 and max(a[i],a[i+1])>=max(a[i-1],a[i+2]) : out.append(f[i]-g[i]*(f[i+1]-f[i])/(g[i+1]-g[i]))
    return np.array(out[:n])
def peaks(f,a,n=9,rel=0.02):
    out=[]; m=a.max()
    for i in range(1,len(f)-1):
        if a[i]>a[i-1] and a[i]>=a[i+1] and a[i]>rel*m:
            y0,y1,y2=np.log(a[i-1:i+2]); k=0.5*(y0-y2)/(y0-2*y1+y2); out.append(f[i]+k*(f[i+1]-f[i]))
    return np.array(out[:n])
def s0(p,volts=0.2):
    if MeV[p]==0: return None
    d=run(N('0-at-rest'),'s0_'+p,['v(electron)','v(positron)'],p,{'volts':'{%g*Vunit}'%volts}); t=d[:,0]
    def beat(y):
        i=np.where((y[:-1]<0)&(y[1:]>=0))[0]; z=t[i]-y[i]*(t[i+1]-t[i])/(y[i+1]-y[i]); return (len(z)-1)/(z[-1]-z[0])*SLOW[p]/F0[p]
    k=1/(4108.2359*2*np.pi*F0[p])*SLOW[p]
    return dict(electron=beat(d[:,1]),positron=beat(d[:,2]),keeps=0.5*k*d[-400:,1].max()**2/(REF[p]*1e6*e*SLOW[p]))
def s1(p):
    d=run(N('1-rest-beat-and-pace'),'s1_'+p,['v(p)','v(m)','v(n)'],p); f=d[:,0]*SLOW[p]; P=2-(cx(d,0)+cx(d,2))/cx(d,1)
    A=np.polyfit((f/F0[p])**2,P.real,1); dx=hb*c/(REF[p]*1e6*e)/4; f02=-A[1]/A[0]
    return dict(rest=np.sign(f02)*np.sqrt(abs(f02)),pace=2*np.pi*dx/np.sqrt(A[0])*F0[p]/c,off=abs(P-np.polyval(A,(f/F0[p])**2)).max())
def s2(p,cross=False):
    n=N('2-push-with-energy-books')
    if cross:                                     # the same two wires swapped on both sides of LAUNCH
        l=[x for x in n.splitlines() if x.startswith('XS ')][0]; w=l.split(); n=n.replace(l,' '.join([w[0],w[2],w[1],w[4],w[3]]+w[5:]))
    d=run(n,'s2_%s%s'%(p,'x' if cross else ''),['v(given)','v(back)','v(through)','v(on_line)','v(gap)','v(estep)','v(ethru)'],p)
    tick=1.25*SLOW[p]/(2*np.pi*1.25*F0[p]); t=d[:,0]/tick; cen=lambda E:np.sum(0.5*(t[1:]+t[:-1])*np.diff(E))/E[-1]
    r=dict(zip(('given','back','through','left','gap'),d[-1,1:6])); r['gap']=r['given']-r['back']-r['through']-r['left']
    if r['through']>0.5: r['before']=15/(cen(d[:,6])-56); r['after']=15/(cen(d[:,7])-cen(d[:,6]))
    return r
def T3(k,w=1.25):
    w2=w-k
    if abs(w2)<=1: return 0.
    r=np.sqrt(w*w-1)/(w+1); r2=np.sqrt(w2*w2-1)/abs(w2+1); q=r2/r; return 4*q/(1+q)**2
def s3(p,ks=None):
    ks=np.round(np.arange(0,3.21,0.05),3) if ks is None else ks; n=N('3-breakdown')
    def one(k):
        d=run(n,'s3_%s_%g'%(p,k),['v(oa)','v(ob)','i(va2)','i(vb2)'],p,{'kick':k}); z=[cx(d,i)[len(d)//2] for i in range(4)]
        r=(np.sqrt(.25/2.25) if MeV[p] else 1.)*np.cos(np.arcsin((.75 if MeV[p] else 1.25)/8)); return (z[0]*np.conj(z[2])+z[1]*np.conj(z[3])).real*h/(2*np.pi*e*e)/(2*r)
    return ks,np.array([one(k) for k in ks])
def s4(p):
    d=run(N('4-whole-charge'),'s4_'+p,['v(ring)'],p); f=d[:,0]; a=abs(cx(d,0)); at=lambda q:float(np.interp(q,f,a))
    return dict(rings_at=peaks(f,a),third=at(1/3),half=at(.5),two_thirds=at(2/3),own=a[0] if CH[p]==0 else a[np.argmin(abs(f-abs(CH[p])))],f=f,a=a)
def s5(p):
    d=run(N('5-half-turn'),'s5_'+p,['v(ring)'],p); t,y=d[:,0],d[:,1]
    return dict(laps=[float(np.interp(0.3+k,t,y)) for k in range(5)],t=t,y=y)
def s6(p):
    d=run(N('6-magnet'),'s6_'+p,['v(up)','v(down)'],p); f=d[:,0]*SLOW[p]/F0[p]; u,w=(abs(cx(d,i)) for i in(0,1)); r=dict(f=f,up=u,down=w)
    r['field_seen']=abs(u-w).max()/max(u.max(),w.max())
    if r['field_seen']>0.01:
        a,b=poles(f,cx(d,0)),poles(f,cx(d,1)); 
        if a[0]>b[0]: a,b=b,a
        r.update(up_notes=a[:3],down_notes=b[:3],g_half=(b[0]**2-a[0]**2)/((a[1]**2-a[0]**2)/2))
    return r
def s7(p):
    d=run(N('7-two-alike'),'s7_'+p,['v(look)','v(o11)','v(o12)','v(o21)','v(o22)'],p); fs=c/(2*np.pi*1000*hb*c/(REF[p]*1e6*e))/SLOW[p]; f=d[:,0]/fs
    q=[abs(cx(d,i))**2 for i in range(1,5)]; return dict(levels=poles(f,cx(d,0))**2,same=q[0][0]+q[3][0],apart=q[1][0]+q[2][0],f=f,a=abs(cx(d,0)))
def s8(p):
    d=run(N('8-linked-pairs'),'s8_'+p,['v(sdial)','v(mean)','v(slines)'],p); return dict(dial=(d[5:-5,1].min(),d[5:-5,1].max()),mean=d[-1,2],lines=d[-1,3])
def s10():
    d=run(N('10-hydrogen'),'s10',['v(ring)']); f=d[:,0]*1e20; z=cx(d,0); q=poles(f,z,40); a=np.array([abs(z)[np.argmin(abs(f-x))] for x in q]); k=np.sort(np.argsort(a)[::-1][:3])[::-1]
    return dict(eV=q[k]*h/e,weak=float(np.sort(a)[-4]/a.max()),f=f,a=abs(z))
def s11(sets=None,tag=''):
    d=run(N('11-neutrinos-that-swap'),'s11'+tag,['v(ex)','v(mx)','v(tx)','v(ey)','v(my)','v(ty)'],None,sets); return d[:,0],[abs(cx(d,i))**2 for i in range(6)]
def s12():
    d=run(N('12-inside-a-proton'),'s12',['v(ring)']); f=d[:,0]*1e23*2*np.pi*1.7185e-15/c; return dict(x=poles(f,cx(d,0)),f=f,a=abs(cx(d,0)))
if __name__=='__main__':
    t0=time.time(); np.set_printoptions(precision=5,suppress=True,linewidth=170)
    J=[(s0,'electron'),(s0,'proton'),(s0,'neutrino')]+[(f,p) for f in (s1,s4,s5,s6,s7,s8) for p in P4]
    def go(f,*a):
        try: return f(*a)
        except Exception as x: return repr(x)[:200]
    R=par(lambda f,*a:go(f,*a),J)
    for (f,p),r in zip(J,R): print(f.__name__,p,{k:v for k,v in r.items() if k not in('f','a','t','y','up','down')} if isinstance(r,dict) else r)
    for f in (s10,s12):
        r=go(f); print(f.__name__,{k:v for k,v in r.items() if k not in('f','a')} if isinstance(r,dict) else r)
    r=go(s11); 
    if isinstance(r,str): print(r)
    else:
        for x in (500,2000,15000,16500): i=np.argmin(abs(r[0]-x)); print('L/E',round(r[0][i]),[round(2*0+float(v[i]),4) for v in r[1]],'sum',round(float(sum(v[i] for v in r[1]))/2,6))
    print('%.0f s'%(time.time()-t0))
