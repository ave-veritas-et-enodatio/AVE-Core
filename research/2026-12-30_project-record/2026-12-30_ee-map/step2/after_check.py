"""Step 2, after the audit thread's check (2026-12-30): my own sums for the numbers that went onto the page from it.
Nothing here was frozen beforehand. Run: python3 after_check.py (about 10 s)."""
import numpy as np
from math import log, log10, pi, sqrt, erfc
rng = np.random.default_rng(20261230)

print('=== 1. what the 1 % line is worth')
# relative uncertainty of measured over circuit, in %, one line per kind, from out_clean_decays.txt
kinds = {'tau to electron': .28, 'tau to muon': .29, 'pion doors': .19, 'kaon doors': .40, 'tau to pion': .76, 'neutron': .18,
         '14 nuclei': .07, 'pion step': .58, 'W share': .83, 'Z pair': .10, "muon's spread": .05, 'moving muon': .05, 'positronium': .02}
kaons = {'K+ e': .79, 'K+ mu': 1.09, 'KL e': .73, 'KL mu': .79, 'KS e': .93}
n = 400000
other = np.array([(np.abs(rng.normal(0, s, n)) > 1) for s in kinds.values()]).any(axis=0)
five = np.abs(rng.normal(0, .64, n)) > 1
print('   a true circuit has at least one of the 14 kinds over 1 %% in %.0f %% of all runs (kaons as one mean); without the kaons %.0f %%' % (100*(other | five).mean(), 100*other.mean()))
for z in (2.8, 2.83): print('   %.2f uncertainties by luck, either way: once in %.0f' % (z, 1/erfc(z/sqrt(2))))
sig = [abs(rng.normal(0, 1, (n, 14)))]
print('   among 14 true kinds at least one lands past 2 uncertainties in %.0f %% of runs, past 2.8 in %.0f %%' % (100*(sig[0] > 2).any(axis=1).mean(), 100*(sig[0] > 2.8).any(axis=1).mean()))

print('=== 2. the corner. Swing through the barrier 1/(1 + Q^2/M^2), power the square of it')
M = 80.369
for q, what in ((.10566, 'muon'), (1.77693, 'tau'), (.0012933, 'neutron: the energy that crosses'), (.93957, "neutron: its own beat (not what crosses)")):
    f = (q/M)**2; print('   %-42s swing %.3g of the high side, power %.2g, %.0f dB' % (what, f, f*f, 20*log10(f)))
print("   muon: of the 1/Q of 1 in 3.5e17 the barrier's power makes %.1f factors of ten; beats in a life 5.6e16 = %.1f factors of ten" % (-log10((.10566/M)**4), log10(5.6e16)))
for name, m in (('tau', 1.77693), ('muon', .10566)):
    full = 1 + .6*(m/M)**2; half = 1 + .6*(m/(M/2))**2
    print('   %s: leak with the corner %.6f, no corner 1, corner at half its place %.6f' % (name, full, half))
q = 173.; print('   electrons fired at protons at %.0f GV: power down by a factor %.0f against no corner' % (q, (1 + (q/M)**2)**2))
print('   HERA: bend alone 80.62 +- 0.79 (%.1f off the W read directly), strength told 82.05 +- 0.77 (%.1f)' % ((80.62-M)/.79, (82.05-M)/.77))

print('=== 3. neutral kaons')
tS, tL, br = 8.954e-11, 5.116e-8, 1.967e-3 + 8.64e-4
r = (1/tS)/(br/tL); print('   whole lives %.0f, into two pions alone %.0f times, %.1f dB' % (tL/tS, r, 10*log10(1/r)))
AT, dAT = 6.6e-3, sqrt(1.3**2 + 1.0**2)*1e-3
print('   one way against the other: %.2f +- %.2f %% more often' % (100*((1+AT)/(1-AT)-1), 100*2*dAT))
dm, dG, mK = 3.484e-15, 7.335e-15, .497611  # GeV
lam = sqrt(dm**2 + (dG/2)**2); eps = 2.228e-3
print('   different coils would need a gap of %.1f parts in 1e17 in tune, or %.1f in loss' % (2*lam*eps/mK*1e17, 4*lam*eps/mK*1e17))
# PDG: Re delta 2.5(2.3)e-4, Im delta -1.5(1.6)e-5. delta = (dm12 - i/2 dG12)/(2 (dm + i dG/2)) up to a sign
red, imd = rng.normal(2.5e-4, 2.3e-4, n), rng.normal(-1.5e-5, 1.6e-5, n)
z = (red + 1j*imd)*2*(dm + 1j*dG/2)
print('   with both left free: tune %.1f +- %.1f, loss %.1f +- %.1f parts in 1e17' % (z.real.mean()/mK*1e17, z.real.std()/mK*1e17, (-2*z.imag).mean()/mK*1e17, (2*z.imag).std()/mK*1e17))

print('=== 4. the latch, one try for each beat')
edge = log(5.6e16); d = sqrt(2.7**2 + 3.8**2)/2196980
print("   edge over noise %.1f. The muon's life in two solids is alike to %.1e, so the noise has to be alike to %.1e (with the edge of 3.85 that I ran: %.1e)" % (edge, d, d/edge, d/3.85))
print('   for the fast muon: life right to 1e-3, so the noise to %.1e' % (1e-3/edge))

print("=== 5. the muon's electron with light shaken off, one count, light not counted with the electron (Kinoshita, Sirlin 1959)")
al, om = 1/137.036, log(105.6584/.510999)
x = np.linspace(1e-6, 1-1e-7, 2000001)
def Li(u):
    s = np.zeros_like(u); p = np.ones_like(u)
    for k in range(1, 400): p = p*u; s += p/k**2
    return s
xs = np.concatenate([np.linspace(1e-4, .99, 3000), 1-np.geomspace(1e-2, 1e-9, 3000)])
R = 2*Li(xs) - pi**2/3 - 2 + om*(1.5 + 2*np.log((1-xs)/xs)) - np.log(xs)*(2*np.log(xs)-1) + (3*np.log(xs) - 1 - 1/xs)*np.log(1-xs)
f = (6-4*xs)*R + (6-6*xs)*np.log(xs) + (1-xs)/(3*xs**2)*((5+17*xs-34*xs**2)*(om+np.log(xs)) - 22*xs + 34*xs**2)
bare = 2*xs**2*(3-2*xs); corr = 2*xs**2*al/(2*pi)*f
T = lambda y: float(np.sum((y[1:]+y[:-1])/2*np.diff(xs)))
top = 52.8283
print('   life: light changes the leak by %.2f %% (known: -0.42)' % (100*T(corr)/T(bare)))
m0, m1 = T(bare*xs)/T(bare), T((bare+corr)*xs)/T(bare+corr)
print('   mean energy bare %.2f MeV, with light shaken off %.2f MeV' % (m0*top, m1*top))

print('=== 6. the neutron, read three ways: life = 878.76 s at 1.2753')
g = lambda l: 878.76*(1 + 3*1.2753**2)/(1 + 3*l*l)
for name, l, e in (("which way its electrons go, PDG's list", 1.2757, .0006), ('angle between electron and neutrino, aSPECT 2023', 1.2668, .0027), ('the same, aCORN 2021', 1.2796, .0062)):
    print('   %-50s %.4f(%.0f): %.1f +- %.1f s' % (name, l, 1e4*e, g(l), abs(g(l+e)-g(l-e))/2))

print('=== 7. an electron held inside a neutron, 0.84 fm across the middle: motion %.0f MeV, light pulls with %.1f MeV' % (197.327/.84, 1.43996/.84))
print('=== 8. decibels: 0.0082 of right halves in the swing is %.0f dB, 0.005 is %.0f dB, 0.029 is %.0f dB; 1.5e-13 of the leaks is %.0f dB' % (20*log10(.0082), 20*log10(.005), 20*log10(.029), 10*log10(1.5e-13)))
