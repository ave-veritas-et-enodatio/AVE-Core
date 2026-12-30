#!/usr/bin/env python3
"""How many digits the trims cost. By hand (Claude, 2026-12-30), checked at 18:06Z that day by another Claude. Settings are counted as in RULE.md, A3."""
from math import pi, log10
hbarc=3.16152677e-26; hbarc_eV=1.973269804e-7   # J m, eV m
a=1e-31                                          # m, one of our voxels
top=hbarc_eV/a                                   # eV, a wave one voxel long, over 2 pi
def d(x): return log10(x)
print(f'a wave one voxel long, over 2 pi: {top:.2e} eV = {hbarc/a:.0f} J')
for n,m in (('electron',510998.95),('muon',105.6583755e6),('tau',1776.93e6)):
    print(f'  weight of the {n}: {m/top:.1e} of it, {d(top/m):.1f} digits')
print(f'  the bias, squared: {(174.1e9/top)**2:.1e} of it, {2*d(top/174.1e9):.1f} digits')
k=(6*pi**2)**(1/3)/a; u=hbarc*k**4/(8*pi**2)     # light's noise, two waves, as many beats as voxels
print(f'  light\'s noise in voxels {a} m wide: {u:.1e} J/m3, over the level that shows, 5.24e-10: {d(u/5.24e-10):.1f} digits')
GeV4=1.602176634e-10**4/3.16152677e-26**3          # one GeV^4 as J/m3
print(f'  smooth space, the known particles\' own noise, 2e8 GeV^4 (1205.3365): {2e8*GeV4:.1e} J/m3, {d(2e8*GeV4/5.24e-10):.1f} digits')
print(f'  one top speed for light and electrons: 1.1e-19, {-d(1.1e-19):.1f} digits;  gravity\'s rest: 1.6e-9, {-d(1.6e-9):.1f};  gravity\'s pace: 7e-16, {-d(7e-16):.1f}')
print(f'  color\'s angle: a neutron is lopsided by some 2.4e-16 e cm times the angle (textbook), so under {1.8e-26/2.4e-16:.1e}, {-d(1.8e-26/2.4e-16):.1f} digits')
ours={'the level':108,'the 174 GeV':26,'one top speed':19,'the electron\'s weight':19,'gravity\'s pace':15,'the price on an uneven beat':9}
print('  our voxels in all:',sum(ours.values()),'digits,',round(sum(ours.values())*3.3219),'yes-or-no answers.',ours['the level']+ours['the 174 GeV'],'of them fall due on any kind whose waves end at 1e-31 m')
print('  if the muon and the tau aren\'t built like the electron, 16 and 15 more:',sum(ours.values())+31)
