"""Step 4, S4. A row of stages: one step for all weights? A random row? What do real rows leak? Written 2026-12-30."""
import numpy as np, math
rng = np.random.default_rng(4)
bias = 174104.; mz = dict(t=172100., b=2860., tau=1746.2, c=638., mu=102.72, s=57., d=2.82, u=1.38, e=.48658)      # all at the Z's rate, MeV (quarks as in step 3, arXiv 1112.3112; leptons with light's load)
rest = dict(tau=1776.93, mu=105.6583755, e=.51099895)
dB = lambda m: 20*math.log10(bias/m)
L3 = np.array([dB(rest[k]) for k in rest]); L9 = np.array([dB(m) for m in mz.values()])
print('leptons at rest, dB under the bias:', dict(zip(rest, L3.round(2)))); print('all nine at the Z\'s rate:', dict(zip(mz, L9.round(1))))
steps = np.arange(3., 15.001, .005)
def best(x):      # x: (..., n) in dB. For each step: rms distance to whole counts in units of a step. Returns the least and where
    r = np.empty(x.shape[:-1]+(len(steps),))
    for i, s in enumerate(steps): y = x/s; r[..., i] = np.sqrt(np.mean((y-np.round(y))**2, -1))
    return r.min(-1), steps[r.argmin(-1)]
print('\nA. ONE STEP (3 to 15 dB) AND WHOLE COUNTS: how near do the weights come, and dice?')
for lab, x, span in (('three leptons', L3, 115.), ('nine charged weights', L9, 115.)):
    r, s = best(x[None]); D = rng.uniform(0, span, (4000, len(x))); rd, _ = best(D)
    print('   %-22s best step %.3f dB, counts %s, rms miss %.3f of a step = %.0f %% of a weight; dice do as well %.0f %% of the time (typical dice: %.3f)' % (lab, s[0], np.round(x/s[0]).astype(int), r[0], 100*(10**(r[0]*s[0]/20)-1), 100*np.mean(rd <= r[0]), np.median(rd)))
print('   bookkeeping: with a step s a count is worth log2(115/s) bits and it fixes the weight to within half a step, which is log2(115/s) bits. So a count is the weight, written in steps: nothing saved')
for s in (3.0103, 4.7712, 6.0206, 9.5424): print('   a step with a reason, %.2f dB (%s): the electron needs %.2f stages, the muon %.2f, the tau %.2f' % (s, {3.0103: 'half the power', 4.7712: 'a third of the power', 6.0206: 'half the volts', 9.5424: 'a third of the volts'}[s], L3[2]/s, L3[1]/s, L3[0]/s))
print('\nB. HOW ALIKE? one dB on the whole row is %.0f %% of the weight; to give the electron\'s weight to 1 %% the row has to be right to %.2f dB of %.1f' % (100*(10**.05-1), 20*math.log10(1.01), L3[2]))
print('\nC. A RANDOM ROW: each tie over its stage\'s weight thrown evenly between 0 and 1 (no two stages alike)')
one = -20*np.log10(rng.uniform(0, 1, 2_000_000)); mu1, sd1 = one.mean(), one.std(); print('   one stage takes off %.2f dB on average, give or take %.2f' % (mu1, sd1))
for N in (5, 6, 7, 8, 9, 10, 12):
    T = -20*np.log10(rng.uniform(0, 1, (200000, 9, N))).sum(-1) if N <= 8 else -20*np.log10(rng.uniform(0, 1, (60000, 9, N))).sum(-1)
    T.sort(-1); w = np.sort(L9); m, sd = T.mean(-1), T.std(-1, ddof=1); print('   %2d stages: %3.0f +- %2.0f dB (nature %.0f +- %.0f). Dice: spread as wide as nature\'s %.1f %%, lightest 111 dB down or more %.0f %%, heaviest as near the bias as the top %.2f %%' % (N, N*mu1, math.sqrt(N)*sd1, w.mean(), w.std(ddof=1), 100*np.mean(sd >= w.std(ddof=1)), 100*np.mean(T[:, -1] >= w[-1]), 100*np.mean(T[:, 0] <= w[0])))
print('   settings: how many stages, and the kind of dice. It gives sizes as draws, no digits. (In print since 2017, arXiv 1710.01354)')
print('\nD. REAL ROWS, run every day to compute color: left quark on one wall, right quark on the other, 16 stages between (hep-lat/0010094)')
for b, m in ((6.0, .00080), (5.85, .0081), (5.7, .0178)): print('   quieter to noisier field (%.2f): leak %.5f = %.1f dB, %.1f dB a stage' % (b, m, 20*math.log10(m), -20*math.log10(m)/16))
m = {8: .0212, 12: .0120, 16: .0081}; print('   at 5.85 the last 8 stages took off only %.1f dB each: noise opens a way round' % (20*math.log10(m[8]/m[16])/8)); m = {16: .0178, 20: .0139, 24: .0114}; print('   at 5.70 the last 8 of 24 took off %.1f dB each' % (20*math.log10(m[16]/m[24])/8))
