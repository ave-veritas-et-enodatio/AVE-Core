"""Runs the material sheets in ngspice: each netlist is read back from its drawing, only the material's file and the settings are swapped"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import re, time, numpy as np, sch; sch.KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),''); from sch import netlist
from mengine import run, par, zero
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),''); w=1e-31; Cl=299792458.; SLOW=1e39; tau=w/Cl*SLOW
ALL=['smooth','rows','ours','flashes','swinging','held','uneven','stretch','t1-leaning','t2-pumped-ohms','t2-pumped-matched','t3-powered','t4-resonant','t5-nonlinear','t6-hyperbolic','t7-handed','t8-long-links','t9-graded','t11b-four-ports','t12-leaky','t13-never-repeats']      # flywheels only has blocks for M1, M7 and M7b, and runs as part 5 of mfinal.py
N=lambda f:netlist(KIT+f+'.asc')
def has(m,b): return re.search(r'(?im)^\.subckt %s '%b,open(KIT+'material-%s.txt'%m).read()) is not None
def line(net,start,new):
    """swap one line of the sheet's own commands"""
    out=[]; n=0
    for l in net.split('\n'):
        if l.startswith(start): l=new; n+=1
        out.append(l)
    assert n==1,(start,n); return '\n'.join(out)
DIR={'100':('.param nx=1 ny=0 nz=0','.param px=0 py=1 pz=0'),'110':('.param nx=1 ny=1 nz=0','.param px=0 py=0 pz=1'),'111':('.param nx=1 ny=1 nz=1','.param px=1 py=-1 pz=0')}
def M0(d,cells):
    n=N('M0-one-voxel-drawn-open'); n=line(n,'.param nx',DIR[d][0]); n=line(n,'.param cells','.param cells=%d'%cells)
    if d=='110': n=n.replace('I1 wy 0 AC 1','I1 wz 0 AC 1').replace('V(wy)','V(wz)')
    if d=='111': n=n.replace('I1 wy 0 AC 1','I1 wy wx AC 1')
    r=run(n,'M0_%s_%d'%(d,cells),['v(wz)' if d=='110' else 'v(wy)']); return [x/(1/(cells*tau)) for x in zero(r[:,0],r[:,1]+1j*r[:,2])]
def M1(m,d,cells,pts=1601,span=(0.3,1.9)):
    if not has(m,'CELL'): return None
    n=N('M1-any-wave-on-one-cell'); n=line(n,'.param nx',DIR[d][0]); n=line(n,'.param px',DIR[d][1]); n=line(n,'.param cells','.param cells=%d'%cells); n=line(n,'.ac lin','.ac lin %d {%g*fw} {%g*fw}'%(pts,*span))
    r=run(n,'M1_%s_%s_%d'%(m,d,cells),['v(a)','v(b)','v(c)'],m); fw=1/(cells*tau); return [[float(x/fw) for x in zero(r[:,0],r[:,1+2*i]+1j*r[:,2+2*i])] for i in range(3)]
O2=['v(%s%d)'%(a,k) for k in(1,2,3) for a in('thru','other','back','gap')]
def M2(m,sets=None,tag=''):
    if not has(m,'ROW10'): return None
    r=run(N('M2-burst-through-forty-voxels'),'M2_%s%s'%(m,tag),O2,m,sets); t=r[:,0]; Tb=20*tau; o=[]
    for k in range(3):
        thru,other,back,gap=(r[:,1+4*k+j] for j in range(4)); E=thru+other
        late=(t[-1]-np.trapezoid(E,t)/E[-1]-6.75*Tb)/(2*Tb) if E[-1]>0.01 else None; o.append(dict(thru=thru[-1],other=other[-1],back=back[-1],gap=gap[-1],late=late))
    return o
def M2b():
    """three rows: plain, coils tied by +0.1, by -0.1. Each: what gets through, what comes back, how late"""
    r=run(N('M2b-coils-that-feel-each-other'),'M2b',['v(%s%d)'%(a,k) for k in(1,2,3) for a in('thru','back')],None); t=r[:,0]; Tb=20*tau; o=[]
    for k in range(3): E=r[:,1+2*k]; o.append(dict(thru=E[-1],back=r[-1,2+2*k],late=(t[-1]-np.trapezoid(E,t)/E[-1]-6.75*Tb)/(2*Tb)))
    return o
def M8():
    """the two rooms that are only lists: tones and curves, against matrices"""
    import rooms as Q; r=run(N('M8-a-room-from-a-bare-list'),'M8',['v(a)','v(b)','v(mix)'],None); f=r[:,0]; a,b,m=(r[:,1+2*k]+1j*r[:,2+2*k] for k in range(3)); A,B=Q.marks(); ta,tb=Q.tones(f,a.real),Q.tones(f,b.real); g=lambda p,q:abs(p-q).max()/abs(q).max()
    first=2*np.sin(np.pi/5)/2/np.pi; return dict(first=ta[0],second=ta[1],nine=len(ta),off_a=g(a,A[0]),lowest=tb[0],many=len([x for x in tb if x<first*.98]),off_b=g(b,B[0]),mean=g(m,(A[0]+B[0])/2)),dict(first=first,second=first*2**.5,nine=9,off_a=0.,lowest=Q.tones(Q.F,B[0].real)[0],many=len([x for x in Q.tones(Q.F,B[0].real) if x<first*.98]),off_b=0.,mean=0.),(f,a,b)
def M3(m):
    r=run(N('M3-space-grows-by-a-tenth'),'M3_'+m,['v(light)','v(atom)','v(light_keeps)','v(light_paid)','v(atom_keeps)'],m); t=r[:,0]
    def beat(y):
        i=np.where((y[:-1]<0)&(y[1:]>=0)&(t[1:]>62))[0]; z=t[i]-y[i]*(t[i+1]-t[i])/(y[i+1]-y[i]); return (len(z)-1)/(z[-1]-z[0])
    return dict(redder=beat(r[:,1])/beat(r[:,2]),keeps=r[-1,3],paid=r[-1,4])
def M4(m):
    r=run(N('M4-an-electron-left-alone'),'M4_'+m,['v(speed1)','v(mean)'],m); return dict(watts=r[-1,2]/r[-1,0]*1e-30,speed=abs(r[:,1]).max())
def M5(off):
    n=N('M5-what-makes-the-electron-so-light'); r=run(n,'M5_%g'%off,['v(one)','v(stack)','v(bucked)'],None,{'off':off})[1]; a=[np.hypot(r[1+2*i],r[2+2*i]) for i in range(3)]; return dict(one=a[0]/2.5896e-19,stack=a[1]/2.5896e-19,bucked=a[2]/1e-9)
def M6(m):
    if not has(m,'CHARGED'): return None
    r=run(N('M6-one-charge-on-each-voxel'),'M6_'+m,['v(J%d)'%i for i in range(1,9)],m)[1]; return [float(np.hypot(r[1+2*i],r[2+2*i])) for i in range(8)]
def timed(fn,*a):
    t0=time.time()
    try: r=fn(*a)
    except Exception as x: r='FAILED '+repr(x)[:300]
    return r,time.time()-t0
if __name__=='__main__':
    np.set_printoptions(precision=6,suppress=True,linewidth=200); which=sys.argv[1]; ms=ALL if len(sys.argv)<3 else sys.argv[2].split(',')
    J={'M0':[(M0,d,20) for d in DIR],'M1':[(M1,m,d,20) if m!='uneven' else (M1,m,d,20,13,(.94,1.06)) for m in ms for d in DIR],'M2':[(M2,m) for m in ms],'M3':[(M3,m) for m in ms],'M4':[(M4,m) for m in ms],'M5':[(M5,0),(M5,1e-6)],'M6':[(M6,m) for m in ms]}[which]
    g=lambda x: x if not isinstance(x,float) else float('%.6g'%x)
    def show(r):
        if isinstance(r,dict): return {k:show(v) for k,v in r.items()}
        if isinstance(r,(list,tuple)): return [show(v) for v in r]
        return g(float(r)) if isinstance(r,(float,np.floating)) else r
    for j,(r,t) in zip(J,par(timed,J,4)): print(which,*j[1:],show(r),'%.1f s'%t)
def M7(sets=None,tag=''):
    r=run(N('M7-a-flywheel-drawn-open'),'M7'+tag,['v(spring)','v(wheel)','i(lg)','v(tips)','v(angle)','v(hand)'],None,sets); t=r[:,0]; Tb=20*tau; import flywheels as F; C=F.CF*tau/471.113; Iq=C/(Tb/10); at=lambda i,q:np.interp(q*Tb,t,r[:,i])
    cum=lambda y:np.r_[0,np.cumsum((y[1:]+y[:-1])/2*np.diff(t))]; E=[cum(Iq*r[:,6]*r[:,i]) for i in(1,2,4)]; k=np.searchsorted(t,.25*Tb); v=r[:,4]; j=np.where((v[:-1]>0)&(v[1:]<=0)&(t[1:]>.2*Tb))[0][0]
    return dict(same=at(2,1.5)/at(1,1.5),swung=np.interp(2.9*Tb,t,cum(r[:,3]))/C,gone=(t[j]+v[j]*(t[j+1]-t[j])/(v[j]-v[j+1]))/Tb-.15,left=max(abs(E[i][-1]/E[i][k]) for i in(0,1)),tips=E[2][-1]/E[2][k],joules=E[0][k],r=r)
def M7b(sets=None,tag=''):
    n=N('M7b-one-cell-of-kelvins-net')
    if sets:
        for a,b in sets: n=line(n,a,b)
    r=run(n,'M7b'+tag,['v(light)','i(vstiff)','i(vgiving)'],None); f=r[:,0]; return f,r[:,1]+1j*r[:,2],r[:,3]+1j*r[:,4],r[:,5]+1j*r[:,6]
def M7rows():
    a=M7(); fw=1/(20*tau); f,l,st,gi=M7b(); s28=M7b([('.param nx','.param nx=1 ny=1 nz=0'),('.param px','.param px=1 py=-1 pz=0'),('.param cells','.param cells=2.8'),('.ac lin','.ac lin 2001 {0.02*fw} {1.2*fw}')],'soft'); fs=1/(2.8*tau)
    return [a['same'],a['swung'],a['gone'],a['left']],[zero(f,l)[0]/fw,zero(f,gi)[0]/fw,(zero(f,st) or [None])[0],zero(s28[0],s28[1])[0]/fs],a
def M9():
    """the sink three times: shares, what is left later, what the pumps paid"""
    r=run(N('M9-the-sink-three-times'),'M9',['v(water)','v(cold)','v(jelly)','v(water_rim)','v(cold_rim)','v(jelly_rim)','v(bill_water)','v(bill_cold)','v(bill_jelly)']); at=lambda i,t:float(np.interp(t,r[:,0],r[:,i])); n=('water','cold','jelly'); t=dict(water=.9,cold=1.5,jelly=1.5)
    return dict(mid={k:at(1+i,t[k]) for i,k in enumerate(n)},rim={k:at(4+i,t[k]) for i,k in enumerate(n)},later=at(1,1.5),paid={k:at(7+i,1.9) for i,k in enumerate(n)},end={k:at(7+i,2.9) for i,k in enumerate(n)},r=r)
def M9b():
    """four stand-ins for a wall"""
    r=run(N('M9b-what-stands-behind-a-wall'),'M9b',['v(spring)','v(wheels)','v(gimbals)','v(strong)','v(weak)','v(turns)','v(angle)','v(steps)','v(steps2)','v(hand)']); T=r[:,0]; at=lambda i,t:float(np.interp(t,T,r[:,i])); a=T>.021
    def cross(i): V=r[a,i]; t=T[a]; k=np.where((V[:-1]>0)&(V[1:]<=0))[0][0]; return float(t[k]+V[k]*(t[k+1]-t[k])/(V[k]-V[k+1]))
    return dict(spring=at(1,4),wheels=at(2,4),turned=at(6,4),gone=cross(3),strong_least=float(r[a,4].min()),streamed=at(8,4),weak_least=float(r[a,5].min()),caught=cross(5),streamed_weak=at(9,4),r=r)

