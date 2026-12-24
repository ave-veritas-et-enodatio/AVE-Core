"""Independent recomputation of the arithmetic clauses of lines M1-M7 and M14-M17 of the
test note on a second state at the muon ratio, from the note's definitions (D9, D14) and the
measured figures of its section 5. It also tries the alternative readings of loosely worded
clauses. No random input is used except a fixed-seed check of an identity. Run with
PYTHONPATH=/tmp/pylib python3 check_facts_guard.py ; results go to check_facts_guard.json
beside this file."""
import json, itertools, math, os
from fractions import Fraction
import numpy as np
from mpmath import mp, mpf, pi, sqrt, log, cos

mp.dps = 40
OUT = {}
h = mpf('6.62607015e-34'); hbar = h/(2*pi); c = mpf(299792458); qe = mpf('1.602176634e-19')
al = 1/mpf('137.035999177')
Rmu = mpf('206.7682827'); sRmu = mpf('0.0000046')
me = mpf('0.51099895069'); mmu = mpf('105.6583755'); mtau = mpf('1776.93'); Rtau = mpf('3477.37')
tmu = mpf('2.1969811e-6'); ttau = mpf('290.3e-15'); br_e = mpf('0.1785')
amu = mpf('1165920715e-12'); GF = mpf('1.1663788e-5'); hbarc_GeVm = mpf('1.973269804e-16')
J = lambda MeV: MeV*mpf(10)**6*qe
f = lambda x: float(x)

# M1
cmu = tmu*J(mmu)/h; ctau = ttau*J(mtau)/h
OUT['M1'] = dict(mu_cycles=f(cmu), tau_cycles=f(ctau),
                 ok=bool(5.5e16 <= cmu <= 5.7e16 and 1.2e11 <= ctau <= 1.3e11))
# M2
pred = tmu*(mmu/mtau)**5*br_e
OUT['M2'] = dict(tau_pred_s=f(pred), rel_to_measured=f(pred/ttau-1),
                 rel_with_share_17_82=f(tmu*(mmu/mtau)**5*mpf('0.1782')/ttau-1))
# M3: natural rate with each choice of mass
M3 = {}
for name, lim in (('1.5e-13', mpf('1.5e-13')), ('3.1e-13', mpf('3.1e-13'))):
    for mn, m in (('muon', mmu), ('electron', me), ('tau', mtau)):
        M3[name+'_'+mn] = f((lim/tmu)/(al*J(m)/hbar))
OUT['M3'] = M3
# M4
d = mpf('5e-28'); G = 4*pi*al*(d/hbarc_GeVm)**2
lc_e = hbar/(J(me)/c**2*c)
G_e = 4*pi*al*(lc_e/hbarc_GeVm)**2
OUT['M4'] = dict(G_grain=f(G), life_factor=f((GF/G)**2), life_s=f(tmu*(GF/G)**2),
                 length_giving_GF_m=f(sqrt(GF/(4*pi*al))*hbarc_GeVm),
                 electron_length_m=f(lc_e), life_factor_electron_length=f((GF/G_e)**2),
                 # exchange written as G/sqrt2 = g^2/(8 M^2), g^2 = 4 pi alpha, M = 1/d
                 life_factor_weak_convention=f((GF/(G*sqrt(2)/8))**2))
# M5
Fm = 1+3*al/(2*pi)*log(Rmu); Ft = 1+3*al/(2*pi)*log(Rtau)
Tm = Rmu*Fm; Tt = Rtau*Ft
OUT['M5'] = dict(factor_mu=f(Fm), factor_tau=f(Ft), target_mu=f(Tm), target_tau=f(Tt),
                 rel_209326=f(mpf('209.326')/Tm-1), rel_21153=f(mpf('211.53')/Tm-1),
                 factors_ok=bool(abs(Fm-mpf('1.0186')) <= 0.0005 and abs(Ft-mpf('1.0284')) <= 0.0005),
                 targets_ok=bool(210.4 <= Tm <= 210.8 and 3572 <= Tt <= 3580))
# M6
g2 = 1+amu; ae = mpf('0.00115965218')
OUT['M6'] = dict(muon_moment_in_own_magnetons=f(g2), dev=f(g2-1),
                 kept_dirac_electron_moment=f(Rmu), kept_measured_electron_moment=f(Rmu*(1+ae)))

# M7: grammars built from D14
P = math.pi; A = float(al)
cs = [1,2,3,4,1/2,1/3,1/4,3/2,2/3,4/3,3/4,math.sqrt(2),math.sqrt(3),1/math.sqrt(2),1/math.sqrt(3)]
phis = [P*math.sqrt(2)/24, P*math.sqrt(3)/16, P/6, P*math.sqrt(3)/8, P/(3*math.sqrt(2))]
bs = [0,.5,1,1.5,2]
def merge(v):
    v = np.sort(np.array(v)); keep = [v[0]]
    for x in v[1:]:
        if x/keep[-1]-1 > 1e-12: keep.append(x)
    return np.array(keep)
raw1 = [c_*P**a*A**(-b)*ph**e for c_ in cs for a in range(-2,3) for b in bs for ph in phis for e in (-1,0,1)]
rats = sorted({Fraction(p,q) for p in range(1,13) for q in range(1,13)})
raw2 = [float(r)*math.sqrt(n)*P**a*A**(-b) for r in rats for n in (1,2,3,5,6,7) for a in range(-2,3) for b in bs]
G1 = merge(raw1); G2 = merge(raw2)
def count(G, T, w):
    return int(np.searchsorted(G, T*(1+w), 'right')-np.searchsorted(G, T*(1-w), 'left'))
low = [100*4**((j+.5)/400) for j in range(400)]
high = [2000*3**((j+.5)/400) for j in range(400)]
M7 = dict(G1_distinct=len(G1), G2_distinct=len(G2), rows=[])
for gn, G in (('G1',G1),('G2',G2)):
    for w in (0.0023, 0.01):
        dec = np.array([count(G,t,w) for t in low])
        pct = {m: [float(np.percentile(dec,5,method=m)), float(np.percentile(dec,95,method=m))]
               for m in ('linear','lower','higher','nearest','inverted_cdf','hazen','weibull')}
        for T in (206.7683, 210.61):
            n = count(G,T,w)
            M7['rows'].append(dict(g=gn, w=w, T=T, n=n, pct=pct,
                inside_all_methods=all(lo <= n <= hi for lo,hi in pct.values()),
                strictly_inside=bool(pct['linear'][0] < n < pct['linear'][1]),
                decoys_above=int((dec>n).sum()), decoys_equal=int((dec==n).sum()), decoys_below=int((dec<n).sum())))
M7['c_G1_count'] = sum(count(G1,t,0.0003)>0 for t in high)
M7['c_G1_fraction'] = M7['c_G1_count']/400
pk = P*math.sqrt(2)/24/A**2
M7['packing_value'] = pk
M7['packing_rel_3477_37'] = pk/3477.37-1
M7['packing_units_018'] = (pk-3477.37)/0.18
M7['G1_within_003pc_of_tau'] = [float(x) for x in G1 if abs(x/3477.37-1) <= 3e-4]
M7['G1_within_003pc_of_3576_2'] = [float(x) for x in G1 if abs(x/3576.2-1) <= 3e-4]
for gn,G in (('G1',G1),('G2',G2)):
    for T in (206.7683,210.61):
        M7[f'nearest_{gn}_{T}'] = [[float(x), float(x/T-1)] for x in sorted(G, key=lambda x: abs(x/T-1))[:5]]
OUT['M7'] = M7

# M14
k1 = 1/(al*Rmu); k2 = (mmu/mtau)/al
OUT['M14'] = dict(share_e_mu_over_alpha=f(k1), share_mu_tau_over_alpha=f(k2),
                  in_alpha_4pi=[f(4*pi*k1), f(4*pi*k2)], second_over_40=f(4*pi*k2/40),
                  dressed_shares_over_alpha=[f(1/(al*Tm)), f(Tm/Tt/al)])

# M15: increasing, decreasing and any order of three distinct whole numbers
def scan(power, order, Rm, Rt):
    best = None; n1 = 0; N = 0
    for t in itertools.permutations(range(13), 3):
        inc = t[0] < t[1] < t[2]; dec = t[0] > t[1] > t[2]
        if order == 'increasing' and not inc: continue
        if order == 'decreasing' and not dec: continue
        fe, fm, ft = (x**power for x in t)
        ex = (ft-fe)/(fm-fe)
        if abs(ex) > 20: continue
        N += 1
        pr = Rm**ex
        r = pr/Rt-1
        n1 += abs(r) <= 0.01
        if best is None or abs(r) < abs(best[0]): best = (r, t, pr, ex)
    return dict(cases=N, within_1pc=int(n1), best_rel=best[0], best_triple=list(best[1]), best_pred=best[2], exponent=best[3])
OUT['M15'] = {f'{lab}_{"plain" if p==1 else "squared"}_{o}': scan(p, o, Rm, Rt)
              for lab, Rm, Rt in (('measured', float(Rmu), float(Rtau)), ('dressed', float(Tm), float(Tt)))
              for p in (1,2) for o in ('increasing','decreasing','any')}

# M16
def Q(ms): return sum(ms)/sum(sqrt(m) for m in ms)**2
Qm = Q([me,mmu,mtau])
def ratios(delta):
    v = [1+sqrt(2)*cos(2*pi*n/3+delta) for n in range(3)]
    m = sorted(x*x for x in v)
    return m[1]/m[0], m[2]/m[0]
d0 = mpf(2)/9
rm, rt = ratios(d0)
slope = (log(ratios(d0+mpf('1e-9'))[0])-log(ratios(d0-mpf('1e-9'))[0]))/mpf('2e-9')
from mpmath import findroot
lo = findroot(lambda x: ratios(x)[0]-Rmu*(1-mpf('0.0023')), d0+mpf('4e-5'))
hi = findroot(lambda x: ratios(x)[0]-Rmu*(1+mpf('0.0023')), d0-mpf('4e-5'))
exact = findroot(lambda x: ratios(x)[0]-Rmu, d0)
w1 = findroot(lambda x: ratios(x)[0]-Rmu*(1-mpf('0.01')), d0-mpf('1.8e-4'))
Qd = Q([me, mmu*Fm, mtau*Ft])
rng = np.random.default_rng(1); worst = 0
for _ in range(1000):
    a, r, dl = rng.uniform(.1,3), rng.uniform(0,2), rng.uniform(0,7)
    v = a*(1+r*np.cos(2*np.pi*np.arange(3)/3+dl)); vb = v.mean()
    C = 3*vb**2; Pp = ((v-vb)**2).sum()
    worst = max(worst, abs((v**2).sum()/v.sum()**2 - 2/3 - (Pp-C)/(3*C))/(1+abs(Pp/C)))
ev = np.linalg.eigvalsh(np.array([[.3,1.1,1.1],[1.1,.3,1.1],[1.1,1.1,.3]]))
OUT['M16'] = dict(Q=f(Qm), Q_minus_two_thirds=f(Qm-mpf(2)/3), R_mu=f(rm), R_tau=f(rt),
    R_mu_rel=f(rm/Rmu-1), R_mu_std_errors=f((rm-Rmu)/sRmu), tau_units_018=f((rt-Rtau)/mpf('0.18')),
    dlnR_ddelta=f(slope), window_023pc=[f(hi-d0), f(lo-d0)], halfwidth_023=f(abs(lo-hi)/2), fullwidth_023=f(abs(lo-hi)),
    delta_exact_minus_2_9=f(exact-d0), halfwidth_1pc=f(w1-d0),
    Q_dressed_minus=f(Qd-mpf(2)/3), identity_residual=float(worst), cyclic_eigs=ev.tolist())
# M17
mn = lambda n: 1+mpf(3)/(2*al)*sum(k**4 for k in range(n+1))
OUT['M17'] = dict(mu=f(mn(1)), mu_rel=f(mn(1)/Rmu-1), tau=f(mn(2)), tau_rel=f(mn(2)/Rtau-1),
    fourth_GeV=f(mn(3)*me/1000), fifth_GeV=f(mn(4)*me/1000), z3=f(3/(2*al)), crit_over_alpha=f(pi/3/al))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_facts_guard.json'), 'w') as fh:
    json.dump(OUT, fh, indent=1)
print(json.dumps(OUT))
