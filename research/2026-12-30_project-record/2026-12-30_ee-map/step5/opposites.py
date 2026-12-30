"""Step 5, section 10: one opposite for each miss, tried before any "can't". 2026-12-30. Known physics, borrowed law; my own small sums."""
import io, contextlib, sys
from math import pi, sqrt, log, exp
sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
import numpy as np
from scipy.optimize import minimize_scalar, brentq
with contextlib.redirect_stdout(io.StringIO()):
    import board as B, quark_loops as Q, outside_source as O
rows,S=B.rows,B.S; v=lambda i:float(rows[i]['reading']); u=lambda i:(float(rows[i]['minus'])+float(rows[i]['plus']))/2
print('a. CESIUM AGAINST RUBIDIUM: does any one extra part on the electron bring both in line?')
rb,cs=v('el1'),v('el2'); d=(rb-cs)/sqrt(u('el1')**2+u('el2')**2); print('   the two readings differ by %.1f uncertainties, %.2e of 1/137. An extra part in the electron\'s magnet, in its weight or in the first tone moves both by the same amount.'%(d,(rb-cs)/rb))
w1,w2=1/u('el1')**2,1/u('el2')**2; m=(rb*w1+cs*w2)/(w1+w2); c=(rb-m)**2*w1+(cs-m)**2*w2; print('   best such part: 1/137 = %.9f, still chi2 %.0f for 1 (odds %.0e). To part them it would have to act on one atom and not on the other,'%(m,c,__import__('scipy.stats',fromlist=['chi2']).chi2.sf(c,1)))
print('   by %.1e of the atom\'s weight, where the weights are read to some 1e-10. So no part of this board does it.'%(2*(rb-cs)/rb))
print('\nb. POSITRONIUM 2S TO 2P0: which part moves that line and not its sister 2S to 2P2?')
a=2/(B.aB*B.me); R2=1/(24*a**5); dE=(v('ps4')-S['ps4'][2])*1e6*4.135667696e-21       # MeV; the P0 level has to lie lower by that much
print('   the line is %.2f MHz too high (%.2e MeV). Only a thing without spin that a pair of the P0 kind can turn into (0++) moves P0 alone.'%(v('ps4')-S['ps4'][2],dE))
k=dE*B.me**2*2*pi/(9*R2); print('   size of the pair\'s wave there |R\'(0)|^2 = %.2e MeV^5; needed: pull^2 / (weight^2 - (2 me)^2) = %.2f per MeV^2'%(R2,k))
def da(M):                                                              # what such a thing does to the electron's magnet, per pull^2
    z,w=np.polynomial.legendre.leggauss(400); z=(z+1)/2; w=w/2; r=(M/B.me)**2; return float((w*(1-z)**2*(1+z)/((1-z)**2+z*r)).sum())/(8*pi**2)
for M in (1.1,2.,10.,100.): y2=k*(M*M-4*B.me**2); print('   weight %6.1f MeV: pull^2 = %.2g, the electron\'s magnet would move by %.1e, read and summed to 1e-12: %.0e times too much'%(M,y2,y2*da(M),y2*da(M)/1e-12))
eps=1e-12/da(2*B.me)/k; print('   it gets by only if its weight is within %.0e MeV of the pair\'s own 1.022 MeV, that is %.1f GHz. Nothing asks for that. The sister line passes twice: %+.1f and %+.1f uncertainties.'%(eps/(4*B.me),eps/(4*B.me)/4.135667696e-21/1e9,B.judge('ps5',2)[1],B.judge('ps6',2)[1]))
print('   the group that read it wrote in 2023 (PRA 107, 042810) that microwaves thrown back by the chamber\'s walls can explain it. Nobody has read the line anew.')
print('\nc. A FOURTH NEUTRAL LINE for LSND, MiniBooNE and gallium together')
ga=(v('nu18')+v('nu19'))/2; x=brentq(lambda x:1-2*x*(1-x)-ga,0,.5); y=.00264/2/x; print('   gallium (%.2f of the rate) asks for a share x = %.3f of the electron\'s neutral in it, LSND (0.264 %%) then for y = %.4f of the muon\'s'%(ga,x,y))
print('   reactors would lose the same %.0f %% at any distance beyond some meters; the older, higher sum for reactors is 5 to 6 %% above the reading, the newest reanalyses find 2.2 uncertainties or less'%(100*(1-ga)))
N=2.990; e=.070; print('   the early universe counts %.3f +- %.3f kinds: a fourth, warmed like the others, would make it %.2f, %.0f uncertainties off'%(N,e,4.044,(4.044-N)/e))
print('   MicroBooNE, in the same beam as MiniBooNE plus a second one: leaves out all of LSND\'s 99 % region and most of MiniBooNE\'s at 95 % (arXiv 2512.07159). So one more line doesn\'t meet the three.')
print('\nd. IF CDF\'S W IS RIGHT and the others are wrong')
cdf=(v('wz2'),u('wz2')); 
def chi(t,w): 
    s=O.sums(.02760,172.60,extra=t); tot=0
    for i in O.ROWS:
        val,er=(v(i),u(i)) if not(w and i=='wz1') else w; th=O.THEORY.get(i,7.9*4.7e-5*(1 if int(i[2:])<23 else .22)); tot+=(val-s[i])**2/(er**2+th**2)
    return tot
for n,w in (('CDF in place of the mean',cdf),('the mean without CDF',None)):
    f=minimize_scalar(lambda t:chi(t*1e-3,w),bounds=(-5,5),method='bounded'); lo=brentq(lambda t:chi(t*1e-3,w)-f.fun-1,-5,f.x); hi=brentq(lambda t:chi(t*1e-3,w)-f.fun-1,f.x,5); s=O.sums(.02760,172.60,extra=f.x*1e-3)
    print('   %-26s one extra uneven pull of %.2f +- %.2f in 1,000: chi2 %.1f -> %.1f for 13 rows; W %.4f, angle %.5f'%(n,f.x,(hi-lo)/2,chi(0,w),f.fun,s['wz1'],brentq(lambda q:B.Al(q)-s['wz17'],.2,.25)))
print('   so one extra part would do for CDF, and the lepton rows\' angle (0.23113 against 0.23154) leans the same way by 2 uncertainties. But ATLAS, CMS, LHCb and LEP read the W without it, and with the mean the extra part is small.')
print('\ne. THE BOARD ABOVE THE PION, cut so that it closes')
for g in ('tau','filter','Higgs'):
    r=[i for i in rows if rows[i]['group']==g]; n=[i for i in r if rows[i]['outside']=='none']; h=[i for i in n if B.judge(i,0)[0]]; print('   %-7s %2d rows, %2d of them need nothing from outside (single doors, ratios of doors, spreads, noughts), %2d of those pass closed'%(g,len(r),len(n),len(h)))
n=[i for i in rows if rows[i]['outside']=='none']; print('   whole table: %d of 120 rows need nothing from outside; %d pass'%(len(n),sum(B.judge(i,0)[0] for i in n)))
print('\nf. THE MUON\'S MAGNET with other readings of the outside')
rd,er=v('mu4'),14.5
for n,s,e in (('lattice sum of 2025 (2505.21476)',B.a_mu(B.aB),62.),('older pairs-to-hadrons readings, 2020 sum',116591810.,43.)): print('   %-42s %.1f +- %.0f: reading is %+.1f uncertainties off'%(n,s,e,(rd-s)/sqrt(er**2+e**2)))
need=rd-(B.a_mu(B.aB)-7132.); print('   turned round: the muon\'s magnet asks for a color load of %.0f +- %.0f, where the outside says 7,132 +- 61 (computed) or 6,931 +- 40 (older readings)'%(need,sqrt(er**2+10**2)))
print('\ng. THE TAU\'S LIGHT DOOR: BaBar worked up anew with the next order in the sum (1705.03782): 1.704 +- 0.050 against 1.645, %+.1f uncertainties'%((1.704-1.645)/sqrt(.05**2+.0165**2)))
print('h. THE TWO POSITRONIUM SPLITS differ by %.1f uncertainties; W without and with CDF by %.1f; the newer split group measured what the older ones had left out: 10 +- 2 parts in a million = %.1f of the %.1f MHz'%((v('ps3')-v('ps2'))/sqrt(u('ps3')**2+u('ps2')**2),(v('wz2')-v('wz1'))/sqrt(u('wz1')**2+u('wz2')**2),203391.69*10e-6,(S['ps2'][2]-v('ps2'))*1e3))
