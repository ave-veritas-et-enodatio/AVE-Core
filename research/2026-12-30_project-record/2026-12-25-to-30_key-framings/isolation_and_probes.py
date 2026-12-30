"""Rechecks the walk's figures of 10:04 to 10:11 Pacific on 2026-12-25.
Standard constants only. Nothing here is a claim about voxels."""
from math import log, log10, pi, sqrt, exp
h=6.62607015e-34; hbar=h/(2*pi); e=1.602176634e-19; c=299792458.0
me=0.51099895e6      # eV
v=174.10e9           # eV, bias
hc_=hbar*c/e         # eV m
Z0=376.730313
alpha=1/137.035999
print("== isolation ==")
g=me/v
print("electron over bias %.4g  dB %.2f  decay lengths %.2f"%(g,20*log10(g),log(1/g)))
masses={'electron':0.51099895e6,'muon':105.6583755e6,'tau':1776.93e6,
 'up':2.16e6,'down':4.70e6,'strange':93.5e6,'charm':1.273e9,'bottom':4.183e9,'top':172.56e9,'neutrino, 0.05 eV':0.05}
for k,m in masses.items():
    print("%-18s share %.3g  %7.1f dB  %5.2f decay lengths"%(k,m/v,20*log10(m/v),log(v/m)))
print("muon over electron %.1f, tau over electron %.0f"%(masses['muon']/me,masses['tau']/me))
print("== units of resistance ==")
R=h/e**2
print("h/e2 %.1f ohm, over Z0 %.3f"%(R,R/Z0))
for name,inva in (("at rest",137.035999),("at the Z, full",128.95),("at the Z, MSbar",127.93)):
    print("  1/(2 alpha) %-18s %.2f"%(name,inva/2))
print("== the area under the load spectrum ==")
print("area for 68.518 channels: %.1f"%(68.518*3*pi))
for name,d in (("3.5e-29 m",3.5e-29),("Planck",1.616255e-35)):
    top=hc_/d
    L=log(top/(2*me))
    print("%-10s level %.3g eV, ln range %.1f, mean height needed %.1f, electron alone %.2f"%(name,top,L,68.518*3*pi/L,log(top/me)/(3*pi)))
print("heights: all charged matter 8, less the W 21/4 -> %.2f; without the top %.2f"%(8-21/4,8-4/3-21/4))
print("== how far our probes are from a voxel's own frequency ==")
probes={'fastest light seen, 3.7 PeV':3.73e15,'LHC, 13.6 TeV':13.6e12,'burst of 2022, 13 TeV':13e12,'burst 090510, 31 GeV':31e9}
for name,d in (("3.5e-29 m",3.5e-29),("Planck",1.616255e-35)):
    top=hc_/d
    for k,E in probes.items():
        print("%-10s %-30s %.2g times too slow"%(name,k,top/E))
print("ten billion times below: %.2g eV at 3.5e-29 m, %.2g eV at Planck"%(hc_/3.5e-29/1e10,hc_/1.616255e-35/1e10))
print("== the port's ceiling ==")
B=8.5e44
print("8.5e44 T times c = %.2g V/m, over 1.13e17 = %.2g"%(B*c,B*c/1.13e17))
d=8.9e-31
print("27.2 charges in a hop time: %.3g A;  e c/d %.3g A"%(27.2*e/(d/c),e*c/d))
print("127 degrees is %.2f of h/e"%(127/360))
