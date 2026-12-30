"""Step 2, the frozen list of clean decays through the one filter (../step2/frozen-list.md, frozen 17:26Z before any sum). 2026-12-30.
Nothing in a sum comes from the decay it is held against. CLEAN = the sum is known better than 1 %. SHARP = measured better than 1 % too:
only those can fail, by missing more than 1 % with the known corrections in. Lattice sums: FLAG 2024 (arXiv 2411.04268), four quarks in the sea.
Errors by dice: every input is thrown 200,000 times. Energy: in = the weight that is lost, stored = nothing once it has gone, out = the same.
Two slips of the frozen list, put right in the open: (1) the W corner's load for the lepton's own weight is +9/5, not -2 (the paper I quoted
corrects just that; it moves nothing by more than 7e-6). (2) the strange charmed meson isn't clean: PDG gives its light's load 1.4 %. It goes to rough.
A SLIP OF MY FIRST RUN, put right before the run of 17:47Z that is kept: I had paired 0.27679, which is for up and down of equal weight, with the lattice's 1.1934, which is
for the charged ones. FLAG's own pair is 0.27599(41) and 1.1934(19). The kaons' miss went from 2.4 % to 1.8 % by that. Every other row moved by under 0.1 %."""
from math import pi
import numpy as np
rng=np.random.default_rng(20261230); N=200_000
T=lambda v,e: rng.normal(v,e,N) if e else np.full(N,float(v))
hbar=6.582119569e-22; al=1/137.035999177; GF=1.1663788e-11                 # MeV s ; MeV^-2 from the muon's life
me,mm=0.51099895069,105.6583755; mt=T(1776.93,.09); MW=T(80362.5,7.7); mpi,mpi0,mK,mK0=139.57039,134.9768,493.677,497.611; mn,mp=939.5654219,938.2720894
L=lambda x:np.log(x); F=lambda x:1-8*x+8*x**3-x**4-12*x*x*np.log(x)
# ---- the first quark angle, told by one pair: K_mu2 over pi_mu2, and shares that add up to 1 ------------------------------------------------
ratio=T(.27599,.00041)/T(1.1934,.0019); Vub=T(.00389,.00016)                # FLAG 2024, eq. 65 and 76: both for the charged ones
Vud=np.sqrt((1-Vub**2)/(1+ratio**2)); Vus=ratio*Vud
rows=[]
def add(no,name,pred,meas,err,unit,cls='sharp',note='',plain=None):
    p,ep=float(np.mean(pred)),float(np.std(pred)); r=p/meas; er=r*np.hypot(ep/p,err/meas); d=(p-meas)/np.hypot(ep,err)
    rows.append(dict(no=no,name=name,p=p,ep=ep,m=meas,em=err,unit=unit,r=r,er=er,d=d,cls=cls,note=note,plain=plain))
# 1, 2: tau to a lighter lepton
alt=1/133.5; load=1+alt/2/pi*(25/4-pi**2); life=T(290.3,.5)*1e-15
for no,nm,ml,B,eB in ((1,'tau to electron',me,17.85,.04),(2,'tau to muon',mm,17.37,.04)):
    G0=GF**2*mt**5/(192*pi**3)*F((ml/mt)**2); G=G0*(1+.6*(mt/MW)**2+1.8*(ml/MW)**2)*load
    add(no,nm+', two neutrinos',G*life/hbar*100,B,eB,'%',note='needs the tau\'s life, 290.3(5) fs',plain=float(np.mean(G0*life/hbar*100)))
# 3, 4: electron door over muon door
R0=lambda M:(me/mm)**2*((M*M-me*me)/(M*M-mm*mm))**2
add(3,'pion: electron door over muon door',T(1.2352,.0001),1.2327,.0023,'1e-4',plain=R0(mpi)*1e4)
add(4,'kaon: electron door over muon door',T(2.477,.001),2.488,.010,'1e-5',plain=R0(mK)*1e5)
# 5, 15: tau to one meson over the meson to a muon
def tauP(m,lifeP,BP,dR): return .5*mt**3/(m*mm**2)*((1-(m/mt)**2)/(1-(mm/m)**2))**2*(1+dR)*life/lifeP*BP
add(5,'tau to pion, from pion to muon',tauP(mpi,T(2.6033e-8,.0005e-8),.999877,T(.0018,.0057))*100,10.82,.05,'%',plain=float(np.mean(tauP(mpi,2.6033e-8,.999877,0))*100))
# 6: neutron
g=T(1.2753,.0013); add(6,'neutron',5099.33/(Vud**2*(1+3*g**2)*(1+T(.03983,.00027))),878.3,.4,'s',note='its 1.2753 told, from which way its electrons go',plain=float(np.mean(5099.33/(Vud**2*(1+3*g**2)))))
# 7: nuclei 0+ to 0+
Ft=dict(C10=(3043.0,4.3,3078.0,4.5),O14=(3042.2,2.7,3071.4,3.2),Mg22=(3051.9,7.2,3077.9,7.3),Ar34=(3049.6,8.1,3065.6,8.4),Ca38=(3062.3,6.8,3076.4,7.2),Al26m=(3037.38,.58,3072.9,1.0),
  Cl34=(3049.43,.90,3070.7,1.8),K38m=(3051.45,.92,3071.6,2.0),Sc42=(3047.5,1.4,3072.4,2.3),V46=(3050.32,.45,3074.1,2.0),Mn50=(3048.4,1.2,3071.2,2.1),Co54=(3050.7,1.3,3069.8,2.5),Ga62=(3074.0,1.5,3071.5,6.7),Rb74=(3082.7,6.5,3076,11))
A=np.array(list(Ft.values())); av=lambda v,e:((v/e**2).sum()/(1/e**2).sum(),(1/e**2).sum()**-.5)
raw,cor=av(A[:,0],A[:,1]),av(A[:,2],A[:,3]); chi=lambda v,e,a:(((v-a)/e)**2).sum()/(len(v)-1)
add(7,'14 nuclei, 0+ to 0+',2912.95/Vud**2*(1+T(0,.00019)),3072.27,np.hypot(.72,1.7),'s',note='with the two nuclear corrections; 1.7 s common error')
# 8: charged pion to neutral pion
I,dl=T(7.376e-8,.001e-8),T(.0332,.0003); G=GF**2*Vud**2*mpi**5*(1+dl)*I/(64*pi**3); add(8,'charged pion to neutral pion',G*T(2.6033e-8,.0005e-8)/hbar*1e8,1.036,.006,'1e-8',plain=float(np.mean(G/(1+dl))*2.6033e-8/hbar*1e8))
# 9: kaon to pion, electron or muon, neutrino. Table 67.1 of PDG 2026 gives |Vus| f+(0) for each; the rate goes as its square
f0=T(.9698,.0017); vf=(Vus*f0)**2
for k,(nm,v,e) in enumerate((('K+ to pion0, electron',.2169,.0006),('K+ to pion0, muon',.2168,.0010),('K long to pion, electron',.2162,.0005),('K long to pion, muon',.2165,.0006),('K short to pion, electron',.2169,.0008))):
    add('9'+'abcde'[k],nm,vf*1e4,v*v*1e4,2*v*e*1e4,'1e-4 (share x shape)')
add('9','all five together (PDG average)',vf*1e4,.21656**2*1e4,2*.21656*.00035*1e4,'1e-4 (share x shape)','mean')
add('9f','K short to pion, muon',vf*1e4,.2125**2*1e4,2*.2125*.0047*1e4,'1e-4 (share x shape)','blunt')
# 10: W, share of one lepton door: nine loads, color's load on six of them to third order
aW=T(.1200,.0010); c=lambda a:1+a/pi+1.409*(a/pi)**2-12.77*(a/pi)**3
add(10,'W: share of one lepton door',100/(3+6*c(aW)),10.86,.09,'%',plain=100/9)
# 11: Z to a pair of charged leptons
MZ,s2,rho=T(91187.9,2.0),T(.23150,.00016),T(1.00509,.00005); G=GF*MZ**3/(6*np.sqrt(2)*pi)*rho*(.25+(2*s2-.5)**2)*(1+.75*al/pi)
add(11,'Z: one pair of charged leptons',G,83.984,.086,'MeV',plain=float(np.mean(GF*MZ**3/(6*np.sqrt(2)*pi)*(.25+(2*s2-.5)**2))))
# 12: shape of the muon's electron: from muon.py, nothing told but left halves on both sides
add('12a','muon\'s electron: spread of energies, rho',T(.75,0),.74979,.00026,''); add('12b','muon\'s electron: which way it goes, delta',T(.75,0),.75047,.00034,''); add('12c','muon\'s electron: turn, xi',T(1,0),1.0009,.0007,'',note='+0.0016 -0.0007')
# 13: a muon that moves
g0=29.327; add('13a','moving muon (-), life',g0*T(2.1969811,.0000022),64.368,.029,'us',note='apparent over reactive = 29.327'); add('13b','moving muon (+), life',g0*T(2.1969811,.0000022),64.419,.058,'us')
# 14: positronium, light's line alone
w0=me/hbar; o0=2*(pi**2-9)/9/pi*al**6*w0*1e-6; p0=.5*al**5*w0*1e-6
add('14a','positronium, even twin: two counts',T(7989.62,.04),7990.9,1.7,'per us',plain=p0); add('14b','positronium, odd twin: three counts',T(7.03996,.00002),7.0401,.0007,'per us',plain=o0)
# blunt
add(15,'tau to kaon, from kaon to muon',tauP(mK,T(1.2380e-8,.0020e-8),T(.6356,.0011),T(.0097,.0058))*1e3,6.97,.10,'1e-3','blunt')
one=GF*MW**3/(6*np.sqrt(2)*pi)*.9965; add(16,'W: whole width',one*(3+6*c(aW))/1e3,2.14,.05,'GeV','blunt',note='small loads -0.35 %')
mtop=T(172.60,.27); add(17,'top quark, above the corner',.027037*mtop-3.34801,1.42,.17,'GeV','blunt',note='published third order, arXiv 2309.00762')
for no,nm,mu in (('19a','Higgs to two taus',(.91,.09)),('19b','Higgs to two bottom quarks',(.94,.11)),('19c','Higgs to two muons',(1.31,.29))): add(no,nm,T(1,.0),mu[0],mu[1],'of the sum','blunt')
# rough
fpi=np.sqrt(.999877*hbar/2.6033e-8*8*pi/(GF**2*Vud**2*mm**2*mpi*(1-(mm/mpi)**2)**2*1.0176)); Gpi=al**2*mpi0**3/(32*pi**3*fpi**2)*1e6
add(20,'neutral pion to two counts of light',Gpi*(1.045+T(0,.014)),hbar/8.43e-17*1e6*.98823,hbar/8.43e-17*1e6*.98823*.13/8.43,'eV','rough','color\'s own loads +4.5 +- 1.4 %',plain=float(np.mean(Gpi)))
hyp=(('21a','Lambda to proton, electron',1115.683,mp,8.34e-4,.14e-4,2.617e-10,1.5,.718),('21b','Sigma- to neutron, electron',1197.449,mn,1.017e-3,.034e-3,1.479e-10,1.0,-.340),('21c','Xi- to Lambda, electron',1321.71,1115.683,5.63e-4,.31e-4,1.639e-10,1.5,.25))
for no,nm,M,Mb,B,eB,t,f2,r in hyp:
    De=M-Mb; be=De/M; G=GF**2*Vus**2*De**5/(60*pi**3)*f2*((1-1.5*be+6/7*be**2)+3*r**2*(1-1.5*be+4/7*be**2)); add(no,nm,G*t/hbar*1e4*(1+T(0,.05)),B*1e4,eB*1e4,'1e-4','rough','two shape numbers from the turning, no light\'s load in')
fD,Vcs=T(249.9,.5),np.sqrt(1-Vus**2-.0407**2)
for no,nm,ml,B,eB in (('18a','strange charmed meson to muon',mm,5.37e-3,.11e-3),('18b','strange charmed meson to tau',1776.93,5.39e-2,.09e-2)):
    M=1968.35; G=GF**2/8/pi*fD**2*ml**2*M*(1-(ml/M)**2)**2*Vcs**2*1.018*(1+T(0,.014)); add(no,nm,G*T(501.2e-15,2.2e-15)/hbar*100,B*100,eB*100,'%','rough','light\'s load known to 1.4 %')
mc,mb,mcb,ms=1500.,4650.,1200.,100.
for no,nm,m1,m2,V2,B,eB,t,er in (('22a','D0 (charm) to an electron',mc,ms,Vcs**2,.0649,.0011,4.103e-13,.35),('22b','D+ (charm) to an electron',mc,ms,Vcs**2,.1607,.0030,1.033e-12,.35),('22c','B0 (bottom) to an electron',mb,mcb,.0407**2,.1033,.0028,1.5114e-12,.10),('22d','B+ (bottom) to an electron',mb,mcb,.0407**2,.1099,.0028,1.6369e-12,.10)):
    G=GF**2*m1**5/(192*pi**3)*V2*F((m2/m1)**2)*(1+T(0,er)); add(no,nm,G*t/hbar*100,B*100,eB*100,'%','rough','a quark\'s weight to the fifth power')
# cross-check of the table's kaon readings from raw lives and shares (shape numbers and light's loads: arXiv 1005.2323; up-down step 0.0252)
def kaon_raw(M,C2,I,dem,dsu,share,life_s): # rate = G^2 M^5/(192 pi^3) C2 S_EW I (1+dem+dsu)^2 (Vus f+)^2
    base=GF**2*M**5/(192*pi**3)/hbar*C2*1.0232*I*(1+dem+dsu)**2; return share/life_s,base
RAW=dict(KLe=kaon_raw(497.611,1.,.15476,.00495,0,.4055,5.116e-8),Kpe=kaon_raw(493.677,.5,.15922,.0005,.0252,.0507,1.2380e-8),KSe=kaon_raw(497.611,1.,.15476,.00495,0,7.14e-4,8.954e-11))
if __name__=='__main__':
    print('TOLD: first quark angle from K_mu2/pi_mu2: Vus/Vud %.5f(%2.0f) -> Vud %.5f(%2.0f), Vus %.5f(%2.0f)'%(ratio.mean(),ratio.std()*1e5,Vud.mean(),Vud.std()*1e5,Vus.mean(),Vus.std()*1e5))
    print('%-4s %-44s %12s %9s %12s %9s %-10s %8s %7s %6s  %s'%('no','decay','circuit','+-','measured','+-','unit','c/m','+-','unc.','note'))
    for cl in ('sharp','mean','blunt','rough'):
        print('--- '+cl)
        for r in [r for r in rows if r['cls']==cl]:
            print('%-4s %-44s %12.6g %9.2g %12.6g %9.2g %-10s %8.4f %7.4f %+6.1f  %s%s'%(r['no'],r['name'],r['p'],r['ep'],r['m'],r['em'],r['unit'][:10],r['r'],r['er'],r['d'],('bare %.5g. '%r['plain'] if r['plain'] else ''),r['note']))
    sh=[r for r in rows if r['cls']=='sharp']
    bad=[r for r in sh if r['ep']/r['p']>.01 or r['em']/r['m']>.01]; print('RULE CHECK: sharp rows whose sum or reading is worse than 1 %%: %s'%([r['name'] for r in bad] or 'none'))
    out=[r for r in sh if abs(r['r']-1)>.01]; print('OVER THE 1 %% LINE: %s'%('; '.join('%s %+.1f %% (%.1f unc.)'%(r['name'],100*(r['r']-1),r['d']) for r in out) or 'none'))
    print('sharp rows: %d, inside 1 %%: %d. Worst inside: %s'%(len(sh),len(sh)-len(out),max((r for r in sh if r not in out),key=lambda r:abs(r['d']))['name']))
    print('NUCLEI, is it one constant? raw ft from %.0f to %.0f s (chi2 per freedom %.0f), with the two nuclear corrections %.0f to %.0f (%.2f). f itself runs from 2.3 to 47,281'%(A[:,0].min(),A[:,0].max(),chi(A[:,0],A[:,1],raw[0]),A[:,2].min(),A[:,2].max(),chi(A[:,2],A[:,3],cor[0])))
    for k,(r,b) in RAW.items(): print('KAON FROM RAW LIVES %-4s measured %.4e a second -> strange share x shape %.4f ; the circuit (%.5f) gives %.4e, measured is %+.2f %% off'%(k,r,(r/b)**.5,float(np.mean(Vus*f0)),b*float(np.mean(vf)),100*(r/(b*float(np.mean(vf)))-1)))
    x=(.6356/1.2380e-8)/(.999877/2.6033e-8); kin=lambda M:M*(1-(mm/M)**2)**2; print('TOLD ANGLE FROM RAW LIVES: grips x turns %.5f with light\'s load alone (FLAG 0.27599), %.5f with the up-down step taken out too (PDG 0.27679)'%((x*kin(mpi)/kin(mK)/(1-.0070))**.5,(x*kin(mpi)/kin(mK)/(1-.0126))**.5))
