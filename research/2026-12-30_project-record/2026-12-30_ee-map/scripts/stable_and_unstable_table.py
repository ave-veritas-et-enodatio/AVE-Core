"""One fixed circuit datasheet for every particle, from measured numbers only.
Inputs: PDG weights, widths, lifetimes (python package 'particle', table 2026), h, e, c (exact SI).
Nothing is fitted. Values worked out: rest frequency, rest voltage, rest current, ohms, L, C, Q.
Energy: a table moves none.
"""
import math, csv, sys
from particle import Particle
h=6.62607015e-34; e=1.602176634e-19; c=299792458.0; hbar=h/2/math.pi
MeV=1e6*e
def rows():
    want=[('photon',22),('electron',11),('proton',2212),
          ('neutron',2112),('muon',13),('tau',15),('pi+',211),('pi0',111),('K+',321),('K0S',310),('K0L',130),
          ('Lambda',3122),('Delta(1232)',2224),('rho(770)',113),('J/psi',443),('Upsilon(1S)',553),
          ('D0',421),('D+',411),('B0',511),('B+',521),('W',24),('Z',23),('Higgs',25),('top',6)]
    for name,pid in want:
        p=Particle.from_pdgid(pid)
        yield name,p
print(f"{'name':12s} {'MeV':>14s} {'charge':>6s} {'f0 Hz':>10s} {'width MeV':>11s} {'life s':>10s} {'Q':>10s}")
for name,p in rows():
    m=p.mass or 0
    f0=m*MeV/h
    w=p.width
    Q=(m/w) if (w and w>0) else float('inf')
    life=(hbar/(w*MeV)) if (w and w>0) else float('inf')
    print(f"{name:12s} {m:14.6f} {p.charge:6.2f} {f0:10.3e} {w if w else 0:11.3e} {life:10.3e} {Q:10.3e}")
print()
RK=h/e**2; Z=hbar/e**2
print('h/e^2 ohm',RK,' hbar/e^2 ohm',Z)
for name,pid in [('electron',11),('muon',13),('tau',15),('proton',2212)]:
    m=Particle.from_pdgid(pid).mass; w0=m*MeV/hbar
    V=m*1e6; I=e*w0/2/math.pi
    print(name,'V0=%.6g V'%V,'I0=e f0=%.4g A'%I,'V0/I0=%.6g ohm'%(V/I),'L=%.4g H'%(Z/w0),'C=%.4g F'%(1/(w0*Z)))
