"""Step 4, the opposites that need a sum of their own (the others are in s3 to s7, n1 and a1). Written 2026-12-30."""
import numpy as np, math
hbc = .1973269804; a = 1/137.035999; me = .51099895e-3
print('i. "NOISE IS NEEDED FOR COLOR\'S WEIGHT". The opposite: a net with a spacing of its own, whole units on each link, no noise. A string costs g^2 (4/3)/2 for each link it runs through:')
for s in (.3, .5, 1.): g2 = 4*math.pi*s; A = math.sqrt(g2*4/3/2/.18); print('   strength %.1f: the read pull (0.18 GeV^2) asks for links of %.2f fm. Protons have been looked into to under 1e-3 fm, and no net showed' % (s, A*hbc))
print('b. "THE OWN PION WOULD HAVE BEEN SEEN". Swallowed: a new line of strength g takes it up as its third sway. That sway still grips the electron by weight/size:')
f = .00043
for g in (1e-3, .1, 1.): print('   g = %.3f: the new line\'s waves weigh %.3g MeV and the grip stays %.2f; the magnet leaves 1.3e-5. No help' % (g, 1e3*g*f, me/f))
print('   made heavy by an outside tie d, for contact loads that reach up to a top rate (f and the sum of loads from the same constant weight function, so d/weight = (M/top)^2 x (ln(top^2/weight^2) - 1)):')
for M, top in ((.3, 1.), (1., 1.), (1., 20.), (5., 100.), (5., 1000.)):
    L = math.log((top*1e3/me)**2)-1; ff = me/2/math.pi*math.sqrt(L); G = me/ff; da = G*G/8/math.pi**2*(me/M/1e3)**2*(math.log((M*1e3/me)**2)); d = (M/top)**2*L; close = (me/top/1e3)**2*(L+1)
    print('      own pion at %.1f TeV, top %4.0f TeV: moves the magnet by %.0e (1e-12 is left), outside tie %.2g of the weight%s; the strength has to sit within %.0e of the threshold' % (M, top, da, d, ' (over 1: the tie does the job, not the line)' if d > 1 else '', close))
print('   so this opposite DOES save it, for loads that reach past some 50 TeV. Settings: the strength to 15 digits or more, the top rate, the outside tie: three for one weight. And it still doesn\'t follow the bias, which rules it out for the tau, the bottom and the muon')
print('a. "LIGHT\'S LINE IS TOO WEAK". One direction only: there any strength starts it, gap = 2 x top x exp(-pi/(2 x strength)) or so. At 1/137: exp(-%.0f). And our electrons move in three' % (math.pi/2*137))
print('   graphene: strength 2.19 bare, start expected at 2.85 (1302.2365), no gap over 0.1 meV seen (1104.1396). So a line %.0f times stronger than light\'s still doesn\'t start by itself there' % (2.19/a))
print('c. "A CUTOFF BRINGS A TOWER". Two walls that hold one wave each, apart by L: weight = 2 x own rate x exp(-L x own rate). With walls of 1.22 TeV the electron\'s weight takes L = %.1f wall lengths: a row again' % math.log(2*1220/me))
print('colored heavy partners: the Higgs from two glue waves, read 0.97 +- 0.07 of the amplitude expected (2602.18611): links on the bias left over for heavy colored stages x = %.2f +- %.2f' % (-.03*1.03, .07*1.03))
