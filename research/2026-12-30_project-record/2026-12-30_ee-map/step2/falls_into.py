"""Step 2: what each unstable particle falls into, how damped it is, and where everything ends. 2026-12-30. Shares, lives and weights: PDG 2026 tables.
Checked for every door: charge kept, count of heavy parts (baryons) kept, each family's count of leptons kept, downhill.
Energy: in = the particle's weight, stored = nothing once it has gone, out = the weights of the pieces + their motion. No gap in any row."""
from math import *
from particle import Particle
hb=6.582119569e-22; e=1.602176634e-19
ID=dict(e=11,ve=12,mu=13,vm=14,tau=15,vt=16,g=22,W=24,Z=23,H=25,t=6,b=5,p=2212,n=2112,pi=211,pi0=111,K=321,KS=310,KL=130,L=3122,Sm=3112,Sp=3222,S0=3212,Xm=3312,X0=3322,Om=3334,D=2224,rho0=113,eta=221,Jpsi=443)
def part(s):                                       # 'e-' 'e+' 'ae' (anti electron-neutrino) ...; returns weight, charge, baryon, (Le,Lm,Lt)
    tab={'g':(0,0,0,(0,0,0)),'p':(938.27209,1,1,(0,0,0)),'n':(939.56542,0,1,(0,0,0)),'e-':(.51099895,-1,0,(1,0,0)),'e+':(.51099895,1,0,(-1,0,0)),'mu-':(105.6583755,-1,0,(0,1,0)),'mu+':(105.6583755,1,0,(0,-1,0)),'tau-':(1776.93,-1,0,(0,0,1)),
    've':(0,0,0,(1,0,0)),'ave':(0,0,0,(-1,0,0)),'vm':(0,0,0,(0,1,0)),'avm':(0,0,0,(0,-1,0)),'vt':(0,0,0,(0,0,1)),'avt':(0,0,0,(0,0,-1)),'pi+':(139.57039,1,0,(0,0,0)),'pi-':(139.57039,-1,0,(0,0,0)),'pi0':(134.9768,0,0,(0,0,0)),'K+':(493.677,1,0,(0,0,0)),'K-':(493.677,-1,0,(0,0,0)),
    'KS':(497.611,0,0,(0,0,0)),'KL':(497.611,0,0,(0,0,0)),'L':(1115.683,0,1,(0,0,0)),'S-':(1197.449,-1,1,(0,0,0)),'S+':(1189.37,1,1,(0,0,0)),'S0':(1192.642,0,1,(0,0,0)),'X-':(1321.71,-1,1,(0,0,0)),'X0':(1314.86,0,1,(0,0,0)),'Om':(1672.45,-1,1,(0,0,0)),'D++':(1232.,2,1,(0,0,0)),'rho0':(775.26,0,0,(0,0,0)),
    'W+':(80362.5,1,0,(0,0,0)),'b':(4186.,-1/3,1/3,(0,0,0)),'t':(172600.,2/3,1/3,(0,0,0)),'eta':(547.862,0,0,(0,0,0))}
    return tab[s]
# life in s (or width in MeV when it starts with G), doors (share, pieces)
D={'mu-':(2.1969811e-6,[(1,'e- ave vm')]),
 'mu+':(2.1969811e-6,[(1,'e+ ve avm')]),
 'tau-':(290.3e-15,[(.1785,'e- ave vt'),(.1737,'mu- avm vt'),(.1082,'pi- vt'),(.2549,'pi- pi0 vt'),(.0926,'pi- pi0 pi0 vt'),(.0931,'pi- pi+ pi- vt'),(.0462,'pi- pi+ pi- pi0 vt'),(.0104,'pi- pi0 pi0 pi0 vt'),(.00697,'K- vt')]),
 'n':(878.3,[(1,'p e- ave')]),
 'pi-':(2.6033e-8,[(.999877,'mu- avm'),(1.2327e-4,'e- ave')]), 'pi+':(2.6033e-8,[(.999877,'mu+ vm'),(1.2327e-4,'e+ ve')]), 'pi0':(8.43e-17,[(.98823,'g g'),(.01174,'e+ e- g')]),
 'K-':(1.2380e-8,[(.6356,'mu- avm'),(.2067,'pi- pi0'),(.05583,'pi- pi- pi+'),(.0507,'pi0 e- ave'),(.03352,'pi0 mu- avm'),(.0176,'pi- pi0 pi0')]), 'K+':(1.2380e-8,[(.6356,'mu+ vm'),(.2067,'pi+ pi0'),(.05583,'pi+ pi+ pi-'),(.0507,'pi0 e+ ve'),(.03352,'pi0 mu+ vm'),(.0176,'pi+ pi0 pi0')]),
 'KS':(8.954e-11,[(.6920,'pi+ pi-'),(.3069,'pi0 pi0')]), 'KL':(5.116e-8,[(.20275,'pi+ e- ave'),(.20275,'pi- e+ ve'),(.1352,'pi+ mu- avm'),(.1352,'pi- mu+ vm'),(.1952,'pi0 pi0 pi0'),(.1254,'pi+ pi- pi0'),(.001967,'pi+ pi-')]),
 'L':(2.617e-10,[(.641,'p pi-'),(.359,'n pi0')]), 'S-':(1.479e-10,[(.99848,'n pi-')]), 'S+':(8.018e-11,[(.5147,'p pi0'),(.4843,'n pi+')]), 'S0':(7.4e-20,[(1,'L g')]), 'X-':(1.639e-10,[(.99887,'L pi-')]), 'X0':(2.90e-10,[(.99517,'L pi0')]), 'Om':(8.21e-11,[(.677,'L K-'),(.243,'X0 pi-'),(.0855,'X- pi0')]),
 'D++':('G117',[(.994,'p pi+')]), 'rho0':('G147.4',[(1,'pi+ pi-')]), 't':('G1420',[(1,'W+ b')])}
LINE={'mu-':'weak','tau-':'weak','n':'weak','pi-':'weak','pi0':'light','K-':'weak','KS':'weak','KL':'weak','L':'weak','S-':'weak','S+':'weak','S0':'light','X-':'weak','X0':'weak','Om':'weak','D++':'color','rho0':'color','t':'weak, above the corner'}
life=lambda k:hb/float(D[k][0][1:]) if isinstance(D[k][0],str) else D[k][0]
bad=0; rows=[]
print('%-6s %10s %11s %9s %10s %12s  %s'%('from','MeV','life s','Q','leak A','motion MeV','main door and share'))
for k in D:
    M,q,B,Lp=part(k); t=life(k); Q=M*t/hb
    for s,ch in D[k][1]:
        P=[part(x) for x in ch.split()]; good=abs(sum(x[1] for x in P)-q)<1e-9 and abs(sum(x[2] for x in P)-B)<1e-9 and all(sum(x[3][i] for x in P)==Lp[i] for i in range(3)) and sum(x[0] for x in P)<M
        if not good: bad+=1; print('   BREAKS A RULE:',k,ch)
    s,ch=D[k][1][0]; P=[part(x) for x in ch.split()]
    if k in LINE: print('%-6s %10.5g %11.4g %9.2e %10.2e %12.5g  %s (%.4g %%), %s'%(k,M,t,Q,e/t,M-sum(x[0] for x in P),ch,100*s,LINE[k]))
print('doors checked: %d, breaking a rule: %d'%(sum(len(v[1]) for v in D.values()),bad))
# where everything ends
STABLE=('e-','e+','ve','ave','vm','avm','vt','avt','g','p')
def end(k,memo={}):
    if k in STABLE: return {k:1.}
    if k not in memo:
        tot={}; S=sum(s for s,_ in D[k][1])
        for s,ch in D[k][1]:
            for x in ch.split():
                for y,v in end(x).items(): tot[y]=tot.get(y,0)+s/S*v
        memo[k]=tot
    return memo[k]
print('WHERE THEY END, average count of each stable piece (doors listed above, shares scaled to 1):')
for k in ('mu-','pi+','pi0','n','K+','KS','KL','L','S-','X-','Om','tau-','D++'):
    r=end(k); g=lambda *a:sum(r.get(x,0) for x in a); print('   %-5s electrons %.2f, positrons %.2f, neutrinos %.2f, light %.2f, protons %.2f'%(k,g('e-'),g('e+'),g('ve','ave','vm','avm','vt','avt'),g('g'),g('p')))
# hi-pot reading of the muon's barrier
t=2.1969811e-6; print('HI-POT: a muon puts 105.66 MV across the barrier, which leaks %.1f fA on average: %.2e ohm. The tau: 1777 MV, %.2f uA, %.1e ohm'%(e/t*1e15,105.6583755e6*t/e,e/290.3e-15*1e6,1776.93e6*290.3e-15/e))
# others with a width
print('Q OF THE QUICK ONES: W %.1f, Z %.1f, top %.0f, Delta %.1f, rho %.1f, f0(500) %.1f (0.6 to 1.4; 0.5 would be critically damped), Higgs %.0f (measured width) or %.0f (4.1 MeV, the sum)'%(80362.5/2140,91187.9/2495.5,172600/1420,1232/117,775.26/147.4,475/550,125130/3.0,125130/4.1))
print('positronium: Q %.2e and %.2e'%(1.022/hb/7990.9e6,1.022/hb/7.0401e6))
# the two neutral kaons: two alike coils on one shared load
GS,GL=hb/8.954e-11,hb/5.116e-8; dm=5.289e9*hb; eta=sqrt(.001967*GL/(.6920*GS)); print('NEUTRAL KAONS, two alike coils that share one load (two pions): together they leak %.0f times faster than opposite. Out of tune by %.3e MeV, 1 part in %.1e. The opposite one still reaches the shared load, %.2e in amplitude (%.0f dB)'%(GS/GL,dm,497.611/dm,eta,20*log10(eta)))
# the pion picks the muon: the wrong half's share is what the weight lets through
for n,m in (('electron',.51099895),('muon',105.6583755)): Mpi=139.57039; pq=(Mpi**2-m*m)/2/Mpi; E=(Mpi**2+m*m)/2/Mpi; print('PION to %-8s pace %.7f of light, 1 - pace = %.3e, energy %.2f, neutrino %.2f MeV'%(n,pq/E,1-pq/E,E,pq))
assert bad==0
print('ok')
