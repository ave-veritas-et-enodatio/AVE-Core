"""Step 5, section 7: which parts of the board does a test watch? Fault coverage, as on a test bench. 2026-12-30.
Each of the 32 parts of the frozen list is pulled out (or altered as said there), and every row it feeds is worked out again.
CAUGHT = at least one row goes from hit to miss, or a miss grows by more than 3 uncertainties. Then each setting is put wrong by ten of its own uncertainties.
OWN = worked out by the board's own functions. FORMULA = first-order textbook size of that part, typed in here as a formula. No energy moves: this is bookkeeping about readings."""
import io, contextlib, sys
from math import pi, sqrt, log
sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
with contextlib.redirect_stdout(io.StringIO()):
    import board as B
    import quark_loops as Q
import numpy as np
rows,S=B.rows,B.S; aB=B.aB; x=aB/pi
def pull(i,v):
    r=rows[i]; rd=float(r['reading']); e=S[i][3]
    if r['kind']=='limit': return 0. if v<=rd else 99.
    if r['kind']=='floor': return 0. if v>=rd else 99.
    side=float(r['plus']) if v>rd else float(r['minus']); return (rd-v)/sqrt(side**2+e**2)
base={i:pull(i,S[i][2]) for i in rows}
def caught(ch):
    out=[]
    for i,v in ch.items():
        p=pull(i,v) if v is not None else 99.
        if (abs(base[i])<=3<abs(p)) or (abs(base[i])>3 and abs(p)>abs(base[i])+3): out.append((i,p))
    return out
# ---- helpers: what a change of 1/137, of a load on light's line, of the angle does to the rows ----------------------------------------------
def with_ae(**k):                                                     # the electron's magnet sets 1/137, so a part missing there moves 1/137
    try: a=B.alpha_from(B.AE,**k)
    except Exception: return dict(el1=None,el2=None)
    if not 1/137.19<a<1/136.81: return dict(el1=None,el2=None)
    o,p,h=B.ps(a); return dict(el1=1/a,el2=1/a,ps7=p,ps8=o,mu4=B.a_mu(a))
def with_dal(d,mh=Q.MH,mz=Q.MZ,mt=Q.MT,doors=0.):                      # load on light's line up to the Z changes by d (published derivatives)
    W=Q.mw_full(mh=mh,mz=mz,mt=mt,dah=Q.DAH+d); s=Q.s2_full(mh=mh,mz=mz,mt=mt,dah=Q.DAH+d); A=B.Al(s)
    r=dict(wz1=W,wz2=W,wz12=Q.gam_full('l',mh=mh,mz=mz,mt=mt,dah=Q.DAH+d),wz14=Q.gam_full('t',mh=mh,mz=mz,mt=mt,dah=Q.DAH+d)); r['wz13']=r['wz12']
    r.update({'wz%d'%k:A for k in range(17,23)}); r.update({'wz%d'%k:.75*A*A for k in range(23,26)}); return r
def dal1(m): X,w=np.polynomial.legendre.leggauss(400); X=(X+1)/2; w=w/2; return 2*Q.AL/pi*float((w*X*(1-X)*np.log(np.abs(1-X*(1-X)*Q.MZ**2/m**2))).sum())
DA={k:dal1(m) for k,m in zip('emt',B.L3)}
mc2=B.me/B.hbar/2/pi*1e-6                                              # electron's rest beat in MHz... me in MeV, hbar in MeV s -> Hz, here MHz
VP=lambda n,red:-4/(15*pi)*aB**5*mc2*red**3/n**3                       # electron pairs on light's line, first order, S levels
li6=lambda drop:(sum(B.lepton_load(6.07,m)-B.lepton_load(1.81,m) for k,m in zip('emt',B.L3) if k!=drop)*1e5+S['li6'][2]-(B.dlep(6.07)-B.dlep(1.81))*1e5)
r_=B.me/B.mm
def muon_ratio(rel):                                                   # muon's own magnet is given in protons' magnets; its weight moves by -rel if its anomaly moves by rel
    return dict(mu1=S['mu1'][2]*(1-3*r_/(1+r_)*rel),mu2=S['mu2'][2]*(1-r_/(1+r_)*rel))
sun=lambda **k:(lambda f:{i:f(E,rr) for i,(E,rr) in B.kept.items()})(B.setT(**k))
ae0=dict(ser=(.5,-.328478965579,1.181241456587,-1.912245764,5.873)); vp2=119/36-pi**2/3
def P(n,name,ch,how,note=''): return n,name,ch,how,note
parts=[]
parts.append(P(1,"first load of light on the electron's magnet",with_ae(ser=(0.,)+ae0['ser'][1:]),'own','no 1/137 at all fits'))
d=.5*x; parts.append(P(2,"the same, muon",{**dict(mu4=B.a_mu(aB)-d*1e11),**muon_ratio(d)},'own'))
parts.append(P(3,"the same, tau",dict(ta10=S['ta10'][2]-d),'own'))
e_=with_ae(ser=(.5,-.328478965579-vp2)+ae0['ser'][2:]); e_['mu4']=B.a_mu(aB)-1.0942583093*x*x*1e11
e_.update(with_dal(-DA['e'])); e_['li6']=li6('e'); e_.update(mu1=S['mu1'][2]*(1-.75*aB**2),mu2=S['mu2'][2]-(VP(1,1/(1+r_))-VP(2,1/(1+r_)))*-1,mu3=S['mu3'][2]-VP(2,1/(1+r_)),ps1=S['ps1'][2]-(VP(2,.5)-VP(1,.5)),ps2=S['ps2'][2]+mc2*1e-3*aB**4*8/36*x,ps3=S['ps3'][2]+mc2*1e-3*aB**4*8/36*x)
parts.append(P(4,"electron pairs on light's line",e_,'own and formula'))
m_=with_ae(muloops=.0099e-12); m_['mu4']=B.a_mu(aB)-vp2*x*x*1e11; m_.update(with_dal(-DA['m'])); m_['li6']=li6('m'); parts.append(P(5,"muon pairs",m_,'own'))
t_=with_ae(muloops=2.7475719e-12-.0099e-12); t_['mu4']=B.a_mu(aB)-7.8079e-5*x*x*1e11; t_.update(with_dal(-DA['t'])); t_['li6']=li6('t'); parts.append(P(6,"tau pairs",t_,'own'))
parts.append(P(7,"light bounces off light through electron loops",dict(mu4=B.a_mu(aB)-20.947925*x**3*1e11,li3=0.,li4=0.),'own and formula'))
parts.append(P(8,"the positron as the electron's mirror (weights 1 in 1e8 apart)",dict(el4=1e-8),'own'))
parts.append(P(9,"odd counts stay odd (1 in 1,000 of the odd twin leaks)",dict(ps7=S['ps7'][2]*1.001),'own'))
parts.append(P(10,"W takes left halves only, at the muon (xi 0.9)",dict(mu9=.9),'own'))
parts.append(P(11,"the same, tau",dict(ta5=.9,ta7=.675),'own'))
up=lambda g:dict(ta1=S['ta1'][2]*g*g,ta2=S['ta2'][2]*g*g,ta15=S['ta15'][2]/g/g,wz6=S['wz6'][2]*(1+(g*g-1)*.89),wz9=S['wz9'][2]*(1+(g*g-1)*.89),wz10=g*g)
parts.append(P(12,"the W pulls the tau as hard as the others (1 % harder)",up(1.01),'own')); parts.append(P(12,"   the same, 1 % softer",up(.99),'own'))
z0={'wz%d'%k:0. for k in range(17,26)}; gv=1/(1+(1-4*B.sB)**2); z0.update(wz29=.25,wz30=0.,wz12=S['wz12'][2]*gv,wz13=S['wz13'][2]*gv,wz14=S['wz14'][2]*gv); parts.append(P(13,"Z pulls left and right unlike (made equal)",z0,'own'))
parts.append(P(14,"no fourth light neutral behind the Z (one more)",dict(wz15=4.,wz16=S['wz16'][2]+Q.gam_full('n')*1e-3),'own'))
parts.append(P(15,"the W's grip on light (g 10 % off, so kappa by 0.2)",dict(wz27=1.2),'own')); parts.append(P(15,"   the same, the other way",dict(wz27=.8),'own'))
parts.append(P(16,"weak part of the muon's magnet",dict(mu4=B.a_mu(aB,weak=0.)),'own')); parts.append(P(17,"weak part of the electron's magnet",with_ae(weak=0.),'own'))
parts.append(P(18,"Higgs's tie to the tau",dict(hi1=0.),'own')); parts.append(P(19,"Higgs's tie to the muon",dict(hi2=0.),'own')); parts.append(P(20,"Higgs's tie to the electron",dict(hi3=0.),'own'))
parts.append(P(21,"the ripple's load on the filter (Higgs at 1,000 GeV)",with_dal(0.,mh=1000.),'own'))
f=B.setT(); 
n22=(lambda g:{i:g(E,rr) for i,(E,rr) in B.kept.items()})(B.setT(load=0.)); n22['nu8']=0.; parts.append(P(22,"matter's load on the electron neutrino in the Sun",n22,'own'))
parts.append(P(23,"ties between the neutral lines",dict(nu2=0.,nu4=1.,nu5=1.,nu6=1.,nu7=1.,nu8=0.,nu12=0.),'own'))
parts.append(P(24,"the third tie",sun(s13_=1e-9),'own','set by Daya Bay itself, 35 uncertainties from nought')); B.setT()
parts.append(P(25,"the twist",{},'no row')); 
parts.append(P(26,"the lightest neutral's weight (0.1 eV)",dict(nu13=B.m_lab(.1),nu14=B.m_bb(.1)[1]),'own'))
parts.append(P(27,"a neutrino is its own mirror, or isn't",{},'no row')); parts.append(P(28,"no direct tie between families (1 muon in 1e11)",dict(mu16=1e-11),'own'))
parts.append(P(29,"a fast tank beats slower",dict(mu19=2.1969811,mu20=2.1969811),'own'))
c=.6*(B.mm/B.MW)**2; parts.append(P(30,"the filter's corner in the muon's own decay",dict(mu7=.75-(B.mm/B.MW)**2/3,ta1=S['ta1'][2]*(1+c),ta2=S['ta2'][2]*(1+c),wz1=S['wz1'][2]*(1+.202*c/2)),'own'))
parts.append(P(31,"the ripple's pull on itself",{},'no row')); parts.append(P(32,"the W's four-way ties",{},'no row'))
if __name__=='__main__':
    print('loads on light\'s line up to the Z: electron %.5f, muon %.5f, tau %.5f; electron pairs on S levels: hydrogen-like 1S %.1f MHz'%(DA['e'],DA['m'],DA['t'],VP(1,1.)))
    print('\n%3s %-66s %-16s %s'%('','part pulled or altered','how worked out','rows that notice (uncertainties off)')); no=[]; yes=set(); weakest={}
    for n,name,ch,how,note in parts:
        c=caught(ch); best=max((abs(p) for _,p in c),default=0)
        print('%3d %-66s %-16s %s%s'%(n,name,how,', '.join('%s %s'%(i,'none fits' if abs(p)==99 and ch[i] is None else 'past its limit' if abs(p)==99 else '%+.1f'%p) for i,p in sorted(c,key=lambda q:-abs(q[1]))[:7])+(' ... %d rows'%len(c) if len(c)>7 else '') if c else 'NOBODY'+(' (nearest: %s)'%', '.join('%s %+.2f'%(i,pull(i,v)) for i,v in sorted(ch.items(),key=lambda q:-abs(pull(q[0],q[1])))[:2]) if ch else ''),'   ['+note+']' if note else ''))
        if c: yes.add(n); weakest[n]=max(weakest.get(n,0),best)
        else: no.append(n)
    no=[n for n in sorted(set(no)) if n not in yes]; print('\n%d of 32 parts are watched by a row, %d by none: %s'%(len(yes),len(no),no)); print('watched by a hair (best row under 5 uncertainties):',{n:round(v,1) for n,v in weakest.items() if v<5})
    # ---- settings ----
    print('\nEACH SETTING WRONG BY TEN OF ITS OWN UNCERTAINTIES: rows that would notice')
    def moved(ch): return [(i,(S[i][2]-v)/sqrt(((float(rows[i]['minus'])+float(rows[i]['plus']))/2)**2+S[i][3]**2)) for i,v in ch.items()]
    st=[]
    a=1/(1/aB+10*B.dinv); o,p,h=B.ps(a); st.append(('1/137',dict(el1=1/a,el2=1/a,ps7=p,ps8=o,mu4=B.a_mu(a)),'rubidium, 1.1e-8 (own 1.5e-8), but cesium disagrees with it'))
    g=10*5.1e-7; st.append(('bias',dict(ta1=S['ta1'][2]*(1+2*g),ta2=S['ta2'][2]*(1+2*g),ta15=S['ta15'][2]*(1-2*g),wz1=S['wz1'][2]*(1+.202*g),wz12=S['wz12'][2]*(1+g),wz13=S['wz13'][2]*(1+g)),'the W with the Z and 1/137: %.1e of itself (own 5e-7)'%(sqrt(.0077**2+.004**2)/80.356/.202)))
    dm=(Q.mw_full(mz=Q.MZ+.01)-Q.mw_full())/.01; st.append(("Z's weight",with_dal(0.,mz=Q.MZ+.020),"the W's weight: %.1f MeV (own 2.0)"%(sqrt(7.7**2+4**2)/dm)))
    dh=(Q.mw_full(mh=126.13)-Q.mw_full())/1.; st.append(("Higgs's weight",with_dal(0.,mh=Q.MH+1.1),"the W's weight: %.0f GeV (own 0.11)"%abs(sqrt(.0077**2+.004**2)/dh)))
    e=10*3.1e-10; st.append(("electron's weight",dict(ps1=S['ps1'][2]*(1+e),mu2=S['mu2'][2]*(1+e),mu3=S['mu3'][2]*(1+e),ps4=S['ps4'][2]*(1+e)),"positronium's first tone: %.1e of itself (own 3.1e-10)"%(sqrt(2.8**2+.58**2)/1233607222.)))
    m=10*1.22e-7; q=muon_ratio(-m); q['mu1']=S['mu1'][2]*(1+m); q['mu4']=S['mu4'][2]*(1+m); st.append(("muon's weight",q,"muonium's split: %.1e of itself (own 1.2e-7)"%(sqrt(51**2+B.he**2)/4463302873.)))
    t=.9/1776.93; st.append(("tau's weight",dict(ta1=S['ta1'][2]*(1+5*t),ta2=S['ta2'][2]*(1+5*t),ta15=S['ta15'][2]*(1-5*t)),"its doors with its life: %.1f MeV (own 0.09)"%(1776.93/5*sqrt((.04/17.85)**2/2+(.5/290.3)**2))))
    st.append(('first split',{**dict(nu1=S['nu1'][2]+.78,nu3=S['nu3'][2]+.78),**sun(d21_=8.168e-5)},'KamLAND: 0.18 (own 0.078)')); st.append(('second split',dict(nu9=S['nu9'][2]+.26,nu10=S['nu10'][2]+.26,nu11=S['nu11'][2]+.26),'T2K with NOvA: 0.035 (own 0.026)'))
    st.append(('lightest neutral',{},'read by nobody')); st.append(('first tie',{**dict(nu2=.3036+.064),**sun(s12=.3676)},'the Sun: 0.013 (own 0.0064)'))
    st.append(('third tie',sun(s13_=(1-sqrt(1-.1091))/2),'RENO and others, not in my table')); st.append(('second tie',dict(nu12=.56+.40),'IceCube: 0.035 (own 0.04)')); st.append(('twist',{},'hardly read')); B.setT()
    z=0
    for name,ch,sec in st:
        mv=[(i,p) for i,p in moved(ch) if abs(p)>3]; z+=not mv; print('  %-18s %-52s second best: %s'%(name,', '.join('%s by %.1f'%(i,abs(p)) for i,p in mv) or 'none'+(' (most: %s by %.2f)'%max(((i,abs(p)) for i,p in moved(ch)),key=lambda q:q[1]) if ch else ''),sec))
    print('  %d of 14 could be wrong by ten of their own uncertainties, and no row of this table would show it'%z)
