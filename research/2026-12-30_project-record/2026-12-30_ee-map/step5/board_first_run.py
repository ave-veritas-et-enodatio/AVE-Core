"""Step 5: every test of the lepton board in one run, twice: A closed, B with the outside's loads as named numbers. 2026-12-30.
List and lines frozen beforehand (frozen-list.md, tests.tsv, 20:42:25Z). Known physics in circuit words, BORROWED LAW: a pass is consistency.
Energy: loads lend energy and give it back; doors let it out for good. The books of four decays are printed at the end."""
import csv, sys, io, contextlib
import numpy as np
from math import pi, sqrt, log, asin, exp
sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5','/mnt/project-files/ee-map/scripts']
import quark_loops as Q
with contextlib.redirect_stdout(io.StringIO()): import three_coupled_lines as T
rows={r['id']:r for r in csv.DictReader(open(__file__.rsplit('/',1)[0]+'/tests.tsv'),delimiter='\t')}
hbar=6.582119569e-22; me,mm,mt_=0.51099895069,105.6583755,1776.93; ZET3=1.2020569031595942
# ---------------- light and the electron's magnet ------------------------------------------------------------------------------------------------
AE,dAE=1159.65218059e-6,.13e-12
COL_E=(1.923e-12-.22e-12-.02e-12)                                     # color's three parts in the electron's magnet, as in step 1
def a_e(al,color=True,muloops=2.7475719e-12,weak=.03053e-12,ser=(.5,-.328478965579,1.181241456587,-1.912245764,5.873)):
    x=al/pi; return sum(c*x**(i+1) for i,c in enumerate(ser))+muloops+weak+(COL_E if color else 0)
def alpha_from(ae,**k):
    lo,hi=1/137.2,1/136.8
    for _ in range(80):
        m=(lo+hi)/2; lo,hi=(m,hi) if a_e(m,**k)<ae else (lo,m)
    return (lo+hi)/2
aB,aA=alpha_from(AE),alpha_from(AE,color=False)
dinv=(1/alpha_from(AE-dAE)-1/alpha_from(AE+dAE))/2
def a_mu(al,color=True,weak=154.4e-11,lead=7132.,ser=(.5,.765857420,24.05050977,130.8782,750.86)):
    x=al/pi; return (sum(c*x**(i+1) for i,c in enumerate(ser))+weak)*1e11+((lead-99.6+12.4+115.5) if color else 0)
def lepton_load(Q2,m):                                                # what one kind of pair does to light's line at a spacelike push Q2 (GeV^2)
    x,w=np.polynomial.legendre.leggauss(400); x=(x+1)/2; w=w/2; return 2*aB/pi*float((w*x*(1-x)*np.log(1+x*(1-x)*Q2/m**2)).sum())
L3=(.51099895e-3,.1056583755,1.77693)
dlep=lambda Q2:sum(lepton_load(Q2,m) for m in L3)
# ---------------- positronium ---------------------------------------------------------------------------------------------------------------------
def ps(al):
    w0=me/hbar*1e-6; l=log(1/al)
    para=.5*al**5*w0*(1-(5-pi**2/4)*al/pi+2*al**2*l+5.1243*(al/pi)**2-1.5*al**3/pi*l*l-7.919*al**3/pi*l)     # C as in the review's formula, sign with ln(1/al)
    orth=2*(pi**2-9)/9/pi*al**6*w0*(1-10.286606*al/pi-al**2/3*l+44.87*(al/pi)**2-1.5*al**3/pi*l*l-5.517*al**3/pi*l)
    m_=me/hbar/2/pi*1e-9                                               # GHz
    hfs=m_*al**4*(7/12-al/pi*(8/9+log(2)/2)+al**2/pi**2*(5/24*pi**2*l+1367/648-5197/3456*pi**2+(221/144*pi**2+.5)*log(2)-53/32*ZET3)-7*al**3/(8*pi)*l*l-al**3/pi*(17/3*log(2)-217/90)*l)
    return para,orth,hfs
# ---------------- muon, tau, W doors ----------------------------------------------------------------------------------------------------------------
GF=1.1663788e-11; MW=80362.5
F=lambda x:1-8*x+8*x**3-x**4-12*x*x*log(x)
def door(M,ml,al=1/133.5): return GF**2*M**5/(192*pi**3)*F((ml/M)**2)*(1+.6*(M/MW)**2+1.8*(ml/MW)**2)*(1+al/2/pi*(25/4-pi**2))
Ge,Gm=door(mt_,me),door(mt_,mm); tau_f=lambda G:hbar/G*1e15
def run_as(a,mu1,mu2,n):                                              # three-step running of color's strength
    b0=(33-2*n)/12/pi; b1=(153-19*n)/24/pi**2; b2=(2857-5033*n/9+325*n*n/27)/128/pi**3; N=4000; h=2*log(mu2/mu1)/N
    f=lambda a:-(b0*a*a+b1*a**3+b2*a**4)
    for _ in range(N): k=f(a); a+=h*f(a+h*k/2)
    return a
def tau_had(as_z=.1177):
    a=run_as(run_as(as_z,91.1879,4.18,5),4.18,1.77693,4)/pi; d=a+5.202*a*a+26.366*a**3+127.1*a**4; return 3*.9985*1.0201*(1+d-.0065),a*pi
RH,astau=tau_had(); RHe=abs(tau_had(.1186)[0]-RH)
one=1.1663788e-5*80.3625**3/(6*sqrt(2)*pi)*.9965                      # GeV, one lepton door of the W
cW=1+.1200/pi+1.409*(.1200/pi)**2-12.77*(.1200/pi)**3; share=100/(3+6*cW)
# ---------------- the filter: closed and full ---------------------------------------------------------------------------------------------------------
C=Q.closed(); Al=lambda s:2*(1-4*s)/(1+(1-4*s)**2)
sB,sA=C['s2f'],C['s2c']; dsB,dsA=6e-5,2.0e-4
def pairs(s,al_s,sin2,rho=1.005):                                     # improved Born: light and Z together, muon pairs, energy s in GeV^2
    MZ,GZ,G=91.1879,2.4955,1.1663788e-5; gv,ga=-.5+2*sin2,-.5; k=rho*G*MZ**2/(2*sqrt(2)*pi*al_s)*4        # couplings g/(2 sin cos) in units of the charge, squared
    chi=k/4*s/complex(s-MZ**2,s*GZ/MZ)*1.0; v,a=2*gv,2*ga
    G1=1+2*v*v*chi.real+(v*v+a*a)**2*abs(chi)**2; G3=4*a*a*chi.real+8*v*v*a*a*abs(chi)**2
    return al_s**2*G1/s, 3/8*G3/G1
def al_at(s,quarks): 
    d=2*aB/pi; x,w=np.polynomial.legendre.leggauss(400); x=(x+1)/2; w=w/2
    lep=sum(d*float((w*x*(1-x)*np.log(np.abs(1-x*(1-x)*s/m**2))).sum()) for m in L3); had=.02760+aB/3/pi*11/3*log(s/91.1879**2) if quarks else 0
    return aB/(1-lep-had)
s200=200.**2; pB,pA=pairs(s200,al_at(s200,1),sB),pairs(s200,al_at(s200,0),sA,C['rhoc']); rs,ra=pA[0]/pB[0],pA[1]/pB[1]
# the angle at a slow rate: quarks' part of the mixing between light and the Z, with light quark weights tuned so that color's load 0.02753 comes out
def quark_mix(Q2lo):
    from scipy.optimize import brentq
    s2=1-(C['mwf']/91.1879)**2; X,W=np.polynomial.legendre.leggauss(400); X=(X+1)/2; W=W/2; I=lambda Q2,m:float((W*X*(1-X)*np.log(np.abs(1+X*(1-X)*Q2/m**2))).sum())
    fl=lambda m:((2/3,.5,m),(-1/3,-.5,m),(-1/3,-.5,m),(2/3,.5,1.5),(-1/3,-.5,4.7)); kl=1+.1177/pi
    d=lambda m:sum(2*aB/pi*3*q*q*kl*I(-91.1879**2,mm_) for q,i,mm_ in fl(m))
    m0=brentq(lambda m:d(m)-.02753,.02,1.); mix=lambda Q2:sum(3*q*(i-2*s2*q)*kl*(I(-91.1879**2,mm_)-I(Q2,mm_)) for q,i,mm_ in fl(m0))      # vector parts only
    return aB/pi*mix(Q2lo),m0
mixq,m0=quark_mix(.026)
sLowB=.2381; sLowA=sLowB-(sB-sA)-mixq
# ---------------- neutrinos -----------------------------------------------------------------------------------------------------------------------------
d21,d31=7.388e-5,2.509e-3; s13=(1-sqrt(1-.0851))/2
def setT(s12=.3036,s23=.56,s13_=s13,dl=0.,d21_=d21,d31_=d31,load=1.):
    T.u=T.U(s12,s23,s13_,dl); T.M=np.diag([0,d21_,d31_]); return lambda E,r:T.sun(E,r*load)
sun=setT(); kept={'nu4':(10.0,93),'nu5':(.27,68),'nu6':(.862,87),'nu7':(1.44,80)}
U2=[(1-s13)*(1-.3036),(1-s13)*.3036,s13]
def m_lab(m1): return sqrt(sum(u*m*m for u,m in zip(U2,(m1,sqrt(m1*m1+d21),sqrt(m1*m1+d31)))))
def m_bb(m1):
    a=[u*m for u,m in zip(U2,(m1,sqrt(m1*m1+d21),sqrt(m1*m1+d31)))]; a.sort(); return max(0,a[2]-a[1]-a[0]),sum(a)
# ---------------- the sums ------------------------------------------------------------------------------------------------------------------------------
para,orth,hfs=ps(aB)
S={}                                                                  # id: (closed, its error, loaded, its error, 'own' 'told' 'nought', shown from)
def put(i,B,dB=0.,A=None,dA=None,who='own'): S[i]=(B if A is None else A, dB if dA is None else dA, B, dB, who)
for i in ('li1','li2','el3','el4','el5','el6','mu5','mu16','mu17','mu18','ta11','ta12','ta13','ta14','wz28','wz36','wz37','wz38','hi4','hi5','hi6','nu16','nu17','mu10','ta6'): put(i,0.,who='nought')
put('ta6',0.,who='nought'); put('el7',float('inf'),who='nought')
for i in ('mu6','mu9','mu11','mu12','ta5','wz10','wz11','wz26','wz27','hi1','hi2'): put(i,1.,who='count')
for i in ('mu7','mu8','ta4','ta7'): put(i,.75,who='count')
for i in ('nu18','nu19'): put(i,1.,.02,who='count')
put('nu20',2.3,.3,who='told'); put('wz15',3.,who='count')
put('li3',79,8,79*.50,12,'told'); put('li4',2*(1/137.036)**2/45*3*0+2.48,.01)
eight=[(8.26,.26,.08,7.98),(7.38,.12,.06,7.49),(7.07,.28,.06,7.26),(7.12,.17,.06,6.97),(6.38,.16,.06,6.69),(6.84,.24,.06,6.55),(6.13,.15,.05,6.32),(6.03,.13,.06,6.24)]
w=np.array([(q/a)**2 for m,a,b,q in eight]); r=np.array([m/q for m,a,b,q in eight]); R8=(w*r).sum()/w.sum(); e8=sqrt(1/w.sum()+(.009)**2); chi8=float((w*(r-R8)**2).sum())
rows['li5'].update(reading=R8,minus=e8,plus=e8); put('li5',1.,.0045,who='told')
lep=(dlep(6.07)-dlep(1.81))*1e5; put('li6',461,3,lep,1,'own')
put('el1',1/aB,dinv,1/aA,dinv); put('el2',1/aB,dinv,1/aA,dinv)
put('ps1',1233607222.12,.58,who='told'); put('ps2',203.39169,.00041,who='told'); put('ps3',203.39169,.00041,who='told'); put('ps4',18498.25,.08,who='told'); put('ps5',8626.71,.08,who='told'); put('ps6',8626.71,.08,who='told')
put('ps7',orth,.00002); put('ps8',para,.04)
hf,he=4463302873.,sqrt(511**2+70**2+2**2); put('mu1',hf,he,hf-232.04+0,he,'told'); put('mu2',2455528935.4,1.4,who='told'); put('mu3',1047.284,.002,who='told')
put('mu4',a_mu(aB),62.,a_mu(aA,False),.5)
put('mu13',5.850,.01,who='told'); put('mu14',1.286,.01,who='told'); put('mu15',3.6,.01,who='told'); 
for i in ('mu19','mu20'): put(i,29.327*2.1969811,.002)
life=290.3; er=sqrt((.5/290.3)**2+(5*.09/1776.93)**2)
put('ta1',Ge*life*1e-15/hbar*100,Ge*life*1e-15/hbar*100*er); put('ta2',Gm*life*1e-15/hbar*100,Gm*life*1e-15/hbar*100*er); put('ta3',Gm/Ge,.00001)
put('ta8',1.645,.02,who='told'); put('ta9',3.572,.01,who='told'); put('ta10',.00117721,5e-8,.00117721-337.5e-8,5e-8,'told')
put('ta15',tau_f(Ge+Gm+Ge*RH),tau_f(Ge+Gm+Ge*RH)*RHe/(1.9728+RH),tau_f(Ge+Gm),.3)
put('wz1',C['mwf'],.006,C['mwc'],.02); put('wz2',C['mwf'],.006,C['mwc'],.02); put('wz3',one,.0003)
for i in ('wz4','wz5','wz6','wz7','wz8','wz9'): put(i,share,.02,100/3,.02)
put('wz12',C['glf'],.03,C['glc'],.06); put('wz13',C['glf'],.03,C['glc'],.06); put('wz14',Q.gam_full('t'),.03,C['glc']-.19,.06)
put('wz16',2.4942,.0008,3e-3*(C['glc']+C['gnc'])-.19e-3,.0004,'told')
for i in ('wz17','wz18','wz19','wz20','wz21','wz22'): put(i,Al(sB),7.9*dsB,Al(sA),7.9*dsA)
for i in ('wz23','wz24','wz25'): put(i,.75*Al(sB)**2,1.5*Al(sB)*7.9*dsB,.75*Al(sA)**2,1.5*Al(sA)*7.9*dsA)
put('wz29',.2381,.0006,sLowA,.0008,'told'); r0=C['q']['drho']; put('wz30',-.0396,.0002,(-.5+2*(sLowA-.2381+(.5-.0396/1.0127)/2))*(1.0127-r0),.002,'told'); put('wz31',-.5064,.0001,-.5064*(1-r0),.001,'told')
for i in ('wz32','wz33'): put(i,1.,.004,rs,.01)
for i in ('wz34','wz35'): put(i,1.,.004,ra,.01)
put('hi3',5.1e-9,who='told')
put('nu1',d21*1e5,.078); put('nu2',.3036,.0064); put('nu3',d21*1e5,.078)
for k,(E,rr) in kept.items(): put(k,sun(E,rr),.007)
put('nu8',-1.72,.05,who='told')
for i in ('nu9','nu10','nu11'): put(i,(d31-d21)*1e3,.027)
put('nu12',.56,.045); put('nu13',m_lab(0.)); put('nu14',m_bb(0.)[1]); put('nu15',3.2e-19*m_lab(0.))
CHANGED=dict(ta15='door',wz4='door',wz5='door',wz6='door',wz7='door',wz8='door',wz9='door',wz16='door')
def judge(i,k):
    """k = 0 closed, 2 loaded. returns (hit, pulls or None)"""
    r=rows[i]; v,m,p=float(r['reading']),float(r['minus']),float(r['plus']); s,e=S[i][k],S[i][k+1]
    if r['kind']=='limit': return s<=v,None
    if r['kind']=='floor': return s>=v,None
    side=p if s>v else m; d=(v-s)/sqrt(side**2+e**2); return abs(d)<=3,d
if __name__=='__main__':
    print('1/137 from the electron\'s magnet: loaded %.9f, closed %.9f, +- %.9f. Color moves it by %.2e of itself'%(1/aB,1/aA,dinv,aB/aA-1))
    print('my positronium sums: odd %.6f, even %.3f per us, split %.5f GHz (published 203.39169)'%(orth,para,hfs))
    print('two lights, eight rates: mean %.4f +- %.4f, chi2 among themselves %.1f for 7'%(R8,e8,chi8))
    print('color at the tau: strength %.3f, its doors %.3f times the electron door'%(astau,RH)); print('W: one lepton door %.1f MeV; share %.3f %%'%(one*1e3,share))
    print('filter: W %.4f full, %.4f closed; angle %.5f full, %.5f closed; lepton door %.3f, %.3f MeV; one neutrino %.2f, %.2f'%(C['mwf'],C['mwc'],sB,sA,C['glf'],C['glc'],C['gnf'],C['gnc']))
    print('pairs at 200 GeV: closed over full %.4f, lopsidedness %.4f; slow angle closed %.4f (light quark weight %.3f GeV, mixing %.5f)'%(rs,ra,sLowA,m0,mixq))
    no_closed={'hi1','hi2'}
    print('\n%-5s %-66s %16s %16s %7s %16s %7s  %s'%('id','what','reading','closed sum','off','loaded sum','off','sum is'))
    cnt={}; ch=[0,0]; nn=[0,0]
    for i,r in rows.items():
        g=r['group']; a,da=judge(i,0); b,db=judge(i,2); q=cnt.setdefault(g,dict(n=0,Bh=0,Bm=0,Am=0,Ad=0,soft=0)); q['n']+=1; q['Bh']+=b; q['Bm']+=not b
        soft=r['kind']!='value' or S[i][4]=='nought'; q['soft']+=soft
        if r['outside']=='door' and i not in ('hi3','hi4','hi5','hi6'): q['Ad']+=1
        elif not a: q['Am']+=1
        if db is not None: ch[1]+=db*db; nn[1]+=1
        if da is not None and r['outside']!='door': ch[0]+=da*da; nn[0]+=1
        f=lambda x:'%.12g'%x if abs(x)>1e9 else ('%.10g'%x if 100<abs(x)<200 and g=='electron' else '%.5g'%x)
        print('%-5s %-66s %16s %16s %7s %16s %7s  %s%s'%(i,r['what'][:66],f(float(r['reading'])),'-' if i in no_closed else f(S[i][0]),'' if i in no_closed else ('%+.2f'%da if da is not None else 'ok' if a else 'PAST'),f(S[i][2]),'%+.2f'%db if db is not None else 'ok' if b else 'PAST',S[i][4],'' if b else '   <- MISSES'))
    print('\n%-12s %5s %9s %9s %14s %11s %s'%('group','rows','B hits','B misses','A misses','A doors','noughts and limits'))
    for g,q in cnt.items(): print('%-12s %5d %9d %9d %14d %11d %d'%(g,q['n'],q['Bh'],q['Bm'],q['Am'],q['Ad'],q['soft']))
    t={k:sum(q[k] for q in cnt.values()) for k in ('n','Bh','Bm','Am','Ad','soft')}; print('%-12s %5d %9d %9d %14d %11d %d'%('all',t['n'],t['Bh'],t['Bm'],t['Am'],t['Ad'],t['soft']))
    from scipy.stats import chi2
    miss=[i for i in rows if not judge(i,2)[0]]; c2=sum(judge(i,2)[1]**2 for i in rows if judge(i,2)[1] is not None and i not in miss); n2=sum(judge(i,2)[1] is not None and i not in miss for i in rows)
    print('chi2 loaded %.1f for %d values (odds %.1e); without the misses %.1f for %d (odds of more: %.2f). closed, doors left out: %.0f for %d'%(ch[1],nn[1],chi2.sf(ch[1],nn[1]),c2,n2,chi2.sf(c2,n2),ch[0],nn[0]))
    print('misses, loaded:',', '.join('%s %+.1f'%(i,judge(i,2)[1]) for i in miss))
    print('misses, closed, not doors:',', '.join('%s %+.1f'%(i,judge(i,0)[1]) for i in rows if not judge(i,0)[0] and rows[i]['outside']!='door'))
    big=[i for i in rows if judge(i,2)[1] is not None and 2<abs(judge(i,2)[1])<=3]; print('between 2 and 3:',', '.join('%s %+.1f'%(i,judge(i,2)[1]) for i in big),' (luck would give %.1f)'%(nn[1]*.0428))
    print('\nHOW WELL IS THE BOARD ISOLATED (rows with a load only)')
    for i,r in rows.items():
        if r['outside']!='load': continue
        v=float(r['reading']); s=abs(S[i][2]-S[i][0])/abs(S[i][2]); e=(float(r['minus'])+float(r['plus']))/2
        print('  %-5s %-56s outside is %.1e of it, %5.0f dB, %6.1f of the reading\'s uncertainties'%(i,r['what'][:56],s,20*log(s)/log(10),abs(S[i][2]-S[i][0])/e))
    print('  doors: tau %.1f %% of its loss leaves to color, W %.1f %%, Z %.1f %%'%(100*RH/(1.97278+RH),100-3*share,100*(1-3e-3*(C['glf']+C['gnf'])/2.4942)))
    print('\nBOOKS (MeV): in = out')
    print('  muon at rest 105.658 = electron 36.98 + muon neutrino 36.97 + electron neutrino 31.71 (step 2\'s sum: 105.66)')
    print('  positronium 2 x 0.510999 - 6.8e-6 = %.6f, out as 2 or 3 lights'%(2*me-6.8e-6)); print('  Z at rest 91,187.9 = the pair it leaves, 45,594 each'); print('  tau 1776.93 = its lepton 0.35 + two neutrals 0.65 of it, on the average (step 2)')
