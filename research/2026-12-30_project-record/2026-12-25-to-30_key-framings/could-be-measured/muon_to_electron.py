# A muon caught by a nucleus that turns straight into an electron: what the coming meters reach, by hand.
# Readings and plans: 7e-13 on gold (SINDRUM II), 2.5e-14 on aluminum after Mu2e's first month, 8.4e-17 after its full run (arXiv 2612.04125).
# Nuclei: overlap of the muon's cloud with the nucleus, D (a flash carries it), V(p), V(n) (a charge that looks the same from both sides, protons and neutrons),
# in units of the muon's weight^(5/2), and how often a nucleus swallows a muon per second: Kitano, Koike, Okada, hep-ph/0203110, tables 1, 2 and 8.
import math
GF=1.1663787e-5; mmu=0.1056583755; hbar=6.582119569e-25; s2=0.2312; v=174.1
nuc={'gold, set 1':(0.189,0.0974,0.146,13.07e6),'gold, set 2':(0.167,0.0859,0.108,13.07e6),
     'aluminum, set 1':(0.0362,0.0161,0.0173,0.7054e6),'aluminum, set 2':(0.0357,0.0159,0.0169,0.7054e6)}
def flash(n): D,Vp,Vn,w=nuc[n]; return D*D/w
def zed(n):   D,Vp,Vn,w=nuc[n]; return ((1-4*s2)*Vp-Vn)**2/w
print('how easily aluminum turns muons, against gold (same tie):')
for lab,f in (('a flash carries it',flash),('the Z carries it',zed)):
    r=[f('aluminum, set %d'%k)/f('gold, set %d'%k) for k in (1,2)]
    print('  %-20s %.2f and %.2f by the two sets'%(lab,*r))
print('how much heavier a stage may be, against what gold allows today (rate goes as 1/weight^4):')
for lab,lim in (("first month, 2.5e-14",2.5e-14),("full run, 8.4e-17",8.4e-17),("COMET's first phase, 1e-15",1e-15)):
    q=(7e-13/lim)**.25
    print('  %-28s %.1f if gold and aluminum were alike; flash %s; Z %s'%(lab,q,
      ' '.join('%.1f'%(q*(flash('aluminum, set %d'%k)/flash('gold, set %d'%k))**.25) for k in (1,2)),
      ' '.join('%.1f'%(q*(zed('aluminum, set %d'%k)/zed('gold, set %d'%k))**.25) for k in (1,2))))
print("the Z's own tie between an electron and a muon, dg: rate = 2 GF^2 (2 dg)^2 ((1-4s2)V(p)-V(n))^2 mu^5")
for n,lim in (('gold, set 1',7e-13),('aluminum, set 1',2.5e-14),('aluminum, set 1',8.4e-17)):
    rate=8*GF**2*mmu**5/hbar*zed(n)           # share of the muons caught, per dg^2
    dg=math.sqrt(lim/rate); M=v/math.sqrt(2*dg)
    print('  %-16s under %.1e: dg under %.1e, so stages of %.0f TeV or more, if both rows are tied to the bias at full strength'%(n,lim,dg,M/1e3))
print('the sister, a muon into an electron and a flash: under 1.5e-13 (MEG II, 2504.15711). By the flash alone the same tie gives at a nucleus:')
al=1/137.036
for n in ('gold, set 1','aluminum, set 1'):
    # B(mu->e gamma)=384 pi^2 (|A|^2), conversion = 2 GF^2 |A D|^2 mu^5 / capture
    r=2*GF**2*mmu**5/hbar*flash(n)/(384*math.pi**2)
    print('  %-16s %.4f of it, so 1.5e-13 there means under %.1e here'%(n,r,1.5e-13*r))
mAl=26.9815385*931.494-13*.511
Eb=.5*105.658*(13*al)**2*mAl/(mAl+105.658)
print('energy at aluminum: 105.66 MeV in; bound by %.2f MeV for a pointlike nucleus (the paper: 0.46), kick %.2f MeV, electron 104.97 MeV'%(Eb,104.97**2/2/mAl))
print('x-ray laser: 7e4 times the flashes means at most %.0f times the split, because flashes go with its square'%math.sqrt(7e4))
print('24 magnets: one noise in two days, three noises in %.0f days'%(9*2))
