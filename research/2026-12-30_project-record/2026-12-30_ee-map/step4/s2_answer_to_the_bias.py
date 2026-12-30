"""Step 4, S2 and the flash count. 1 % more bias: how many per cent more weight does each way give, and what do the collider's rates say?
Readings: CMS, all of its second run (arXiv 2602.18611, table with the loops left free): tau 0.93 +- 0.08, bottom 1.06 +- 0.14, muon 1.11 +- 0.21; ATLAS muon rate 1.4 +- 0.4 (2507.03595). Sizes, not signs.
Written 2026-12-30."""
import math
read = {'tau': (0.93, 0.08), 'bottom': (1.06, 0.14), 'muon (CMS)': (1.11, 0.21), 'muon (ATLAS)': (math.sqrt(1.4), 0.4/2/math.sqrt(1.4))}
w = [1/read[m][1]**2 for m in ('muon (CMS)', 'muon (ATLAS)')]; v = sum(a*read[m][0] for a, m in zip(w, ('muon (CMS)', 'muon (ATLAS)')))/sum(w); read['muon (both)'] = (v, 1/math.sqrt(sum(w)))
ways = [('1 the bias itself', 1), ('2 its own self-loading line', 0), ("   as the proton follows (0.308 +- 0.018)", .308), ('3 a row, one link on the bias', 1), ('   a row, two links on it, stages not', 2), ('4 a cutoff', 0), ('5 unlike halves, difference on the bias', 1), ('   far end, both ties on the bias', 2), ('   far end, one tie on the bias', 1), ('6 a lump of a line of its own', 0)]
print('%-44s' % 'per cent of weight for 1 % of bias' + ''.join('%16s' % k for k in read)); print('%-44s' % 'read' + ''.join('%16s' % ('%.2f +- %.2f' % r) for r in read.values()))
for n, g in ways: print('%-44s' % ('%-40s %.2f' % (n, g)) + ''.join('%16s' % ('%.1f' % (abs(g-r[0])/r[1])) for r in read.values()) + '   uncertainties off')
print('\nTHE FLASHES. A heavy charged partner with x units of pull on the bias changes the Higgs\'s double flash:')
mh, mt, mw = 125.2, 172.6, 80.36
def f(t): return math.asin(math.sqrt(t))**2
def Af(t): return 2*(t+(t-1)*f(t))/t**2
def Aw(t): return -(2*t*t+3*t+3*(2*t-1)*f(t))/t**2
top = 3*(2/3)**2*Af(mh**2/4/mt**2); W = Aw(mh**2/4/mw**2); base = W+top
print('   W %.3f, top %.3f, together %.3f; one unit from a heavy partner of charge one adds %.3f, so the rate goes to %.3f of what it was' % (W, top, base, 4/3, ((base+4/3)/base)**2))
r, dr = 1.10, 0.06
for lab, rr in (('low', r-dr), ('middle', r), ('high', r+dr)): print('   rate %.2f (%s): x = %+.2f' % (rr, lab, (math.sqrt(rr)-1)*base/(4/3)))
print('   one whole unit misses by %.1f uncertainties; at two uncertainties x is at most %+.2f' % ((r-((base+4/3)/base)**2)/dr, (math.sqrt(r-2*dr)-1)*base/(4/3)))
print('   so: links on the bias minus stage weights on the bias must leave one for the light one, and nought for the heavy ones')
print('\nTHE ELECTRON: read, at most 240 times the expected pull (2208.00265). In sight: 1.35 at 95 % with 10 inverse attobarn at a ring for electrons (2604.24152, a simulation).')
for g in (0, .31, 1, 2): print('   pull %.2f: rate %.2f of the expected one' % (g, g*g))
