"""Step 4, S5 (a line with a cutoff), S6 (two unlike halves), S7 (a lump on a nonlinear line). Written 2026-12-30. MeV, meters, GeV as marked."""
import numpy as np, math
rng = np.random.default_rng(57)
me, mm, mt = .51099895069, 105.6583755, 1776.93; hbc = 197.3269804; a0 = 1/137.035999; vox = 1e-31; Evox = hbc*1e-15/vox      # MeV fm; m; MeV
print('S5. A LINE WITH A CUTOFF: a wave that runs round something sideways')
r = np.arange(2, 100000); print('   one guide, plain round: next beats at 2, 3, 4 ... times the weight. Under the muon there are %d more charged things, the first at %.3f MeV' % (np.sum(r*me < mm), 2*me))
h = np.arange(3, 100001, 2); print('   with a half turn (1, 3, 5 ... halves): %d under the muon, the first at %.3f MeV' % (np.sum(h*me < mm), 3*me))
print('   read: no such partner up to 320 GeV (or 1,220, by its kind): the first copy misses by a factor of %.1e' % (320e3/(2*me)))
def blow(ms):       # rate at which 1/alpha gets to 0 when things of weight ms (charge one, half a unit of spin) come in one after another; the known 128 at the Z isn't used, only the copies
    lo, hi = me, 1e30
    f = lambda Q: 137.036-2/3/math.pi*np.sum(np.log(Q/ms[ms < Q]))
    for _ in range(200):
        mid = math.sqrt(lo*hi); lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo
Q = blow(np.arange(1, 200001)*me); print('   the count shows in light too: every charged copy lifts light\'s strength; with the whole tower it would be past one at %.0f MeV, after %.0f copies' % (Q, Q/me))
print('   the muon as a copy? %.4f isn\'t whole, nor is the tau\'s %.2f. A guide with two sides needs a second length: as many settings as weights' % (mm/me, mt/me))
Rl = 2/math.sqrt(a0); Mp = 1.220890e22; print('   if the run round the loop IS the charge (Kaluza, Klein), the weight is tied to gravity: sqrt(alpha)/2 of Planck\'s = %.1e GeV = %.0e electrons' % (Mp/Rl/1e3, Mp/Rl/me))
print('   OPPOSITES. A tapered guide: the lowest wave sits at one end, its tie to the other end fades by the length: a row. A wall that holds exactly one wave: that wave has no weight at all, so the weight has to come from somewhere else')
print('\nS6. TWO UNLIKE HALVES')
print('   a voxel\'s own energy (1e-31 m): %.2e GeV. The two halves may differ by %.1e of it, no more, or the electron is too heavy' % (Evox/1e3, me/Evox))
lam = hbc/me*1e-15; N = (lam/vox)**3; print('   the electron averages over (%.2e m)^3 = %.0e cells. If the difference wanders by all of a voxel\'s energy from cell to cell, half up and half down, %.0e of it is left: %.0e of the electron\'s weight' % (lam, N, 1/math.sqrt(N), Evox/math.sqrt(N)/me))
print('   so it isn\'t the wander that has to be small, it is the MEAN')
for n in (100, 400, 1600):        # check the averaging in a real row: hop 1, difference d on even and -d on odd sites, plus wander w at random; gap at the middle
    d, w = .02, .0; out = []
    for w in (0., .2):
        g = []
        for _ in range(12):
            e = d*(-1.)**np.arange(n)+w*rng.normal(size=n)*(-1.)**np.arange(n)*0+w*rng.normal(size=n)*0
            H = np.diag(np.ones(n-1), 1); H = H+H.T; e = (d+w*rng.normal(size=n))*(-1.)**np.arange(n); H = H+np.diag(e); H[0, -1] = H[-1, 0] = 1; ev = np.linalg.eigvalsh(H); g.append((ev[n//2]-ev[n//2-1])/2)
        out.append((np.mean(g), np.std(g)))
    print('   a row of %4d parts, difference 0.02, wander 0 or 0.20: half the gap %.4f, %.4f +- %.4f (one direction is the WORST case: states leak into the gap there)' % (n, out[0][0], out[1][0], out[1][1]))
v = 174.104
print('   far end: tie x tie / heavy. With a tie of the whole bias (174.1 GeV) the heavy half weighs: electron %.1e GeV, muon %.1e, tau %.0f, a neutrino of 0.05 eV %.0e' % tuple(v*v/(m/1e3) for m in (me, mm, mt, .05e-6)))
print('   with the heavy half at 1.2 TeV (about where the searches end) the tie is electron %.2f GeV, muon %.1f, tau %.0f' % tuple(math.sqrt(1220*m/1e3) for m in (me, mm, mt)))
print('   A SQUARE OF TIES: with one heavy weight for all three the ROOT of each weight is its tie, so step 3\'s ring would be a rule about ties. roots: %.4f %.4f %.4f of the bias\'s root' % tuple(math.sqrt(m/1e3/v) for m in (me, mm, mt)))
print('   but it is a square only if both ties are the same number, and S2 says that they can\'t both hang on the 174 GeV bias (tau: 13 uncertainties)')
print('\nS7. A LUMP ON A NONLINEAR LINE')
for R in (2.8e-19, 3.2e-19, 1e-24): U = a0*hbc/(2*R*1e15); print('   the field round a charge spread on a ball of %.1e m holds %.3g MeV = %.3g electrons\' weight' % (R, U, U/me))
print('   to hold no more than the electron\'s weight the ball has to be %.2f fm across the radius: %.0f times too big for the readings' % (a0*hbc/2/me, a0*hbc/2/me*1e-15/2.8e-19))
print('   size against own wavelength: proton %.1f, a lump on a Josephson line of 5 ohm about %.0f, the electron under %.1e' % (.8407*938.272/hbc, 8/(2*math.pi*5/6453.2), 2.8e-4*me/hbc))
RQ = 25812.807/4; print('   a flux quantum on a Josephson line is a plain half-unit particle at a wave resistance of 2 x %.0f = %.0f ohm; a charge on a chain of junctions at %.0f. Chains of 23,000 have been made (1805.07379)' % (RQ, 2*RQ, RQ/2))
def lump(b2):       # Coleman's line: weights of the sine-Gordon waves made of a lump and its opposite, in lumps: 2 sin(n pi xi/2), xi = (b2/8pi)/(1-b2/8pi)
    xi = (b2/8/math.pi)/(1-b2/8/math.pi); return [2*math.sin(n*math.pi*xi/2) for n in range(1, int(1/xi-1e-12)+1)]
for Z in (5., 1000., 0.8*RQ, 1.99*RQ, 2*RQ, 2.2*RQ): w = lump(2*math.pi*Z/RQ); print('   at %6.0f ohm: the line\'s own waves that are left: %d%s' % (Z, len(w), ', the lightest at %.4f of the lump' % w[0] if w else ': the lump is the only thing there is, a plain particle'))
Q = lambda n: n**.75; print('   knots with more turns: the known bound grows as turns^(3/4), so 2, 3, 4 turns weigh %.2f, %.2f, %.2f; the muon would need about %.0f turns, the tau %.0f' % (Q(2), Q(3), Q(4), (mm/me)**(4/3), (mt/me)**(4/3)))
print('\nA ROW\'S COUNT SHOWS IN LIGHT: n charged stages of weight M lift light\'s strength on the way up to a voxel\'s rate (1/110 there without them)')
for lab, n in (('the electron\'s row, 25 stages', 25), ('three leptons, 25 + 14 + 9 stages', 48)): M = Evox/1e3*math.exp(-110/(2/3/math.pi*n)); print('   %-36s light stays under strength one up to there only if the stages weigh more than %.0e GeV' % (lab, M))
