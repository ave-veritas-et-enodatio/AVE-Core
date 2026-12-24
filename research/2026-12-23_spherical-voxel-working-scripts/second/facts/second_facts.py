"""Arithmetic and finite counts for lines M1-M6, M14 and M17 of the test note on a second
state at the muon ratio: measured lifetimes and limits, the one-loop dressing of a ratio of
rest rates, published running weights, published staggered one-loop constants, Barut's sum
and related numbers. All inputs are typed in below with their sources; nothing is imported
from the repository. Run:  PYTHONPATH=/tmp/pylib python3 second_facts.py   (writes
second_facts.json beside this file; deterministic, no random numbers)."""
import json, itertools, os
import numpy as np

# measured figures, as given in section 5 of the test note
Rmu = 206.7682827; sRmu = 46e-7
ainv = 137.035999177; al = 1/ainv
me, mmu, mtau = 0.51099895069, 105.6583755, 1776.93          # MeV
Rtau = mtau/me
tmu, ttau = 2.1969811e-6, 290.3e-15                          # s
Br_tau_e = 0.1785
lim_new, lim_tab = 1.5e-13, 3.1e-13
a_mu = 1165920715e-12
GF = 1.1663788e-5                                            # GeV^-2 (from memory in the note)
# SI and unit constants
h_eVs = 6.62607015e-34/1.602176634e-19
hbar_eVs = h_eVs/(2*np.pi)
hbarc = 1.973269804e-16                                      # GeV m
out = {}

# M1
out['M1'] = dict(cycles_mu=tmu*mmu*1e6/h_eVs, cycles_tau=ttau*mtau*1e6/h_eVs)
# M2
pred = tmu*(mmu/mtau)**5*Br_tau_e
out['M2'] = dict(tau_life_pred_s=pred, measured_s=ttau, rel_diff=pred/ttau-1,
                 rel_diff_with_share_17p82=pred/Br_tau_e*0.1782/ttau-1)
# M3: natural rate alpha m c^2/hbar, for three choices of m
M3 = {}
for lab, lim in (('limit_1.5e-13', lim_new), ('limit_3.1e-13', lim_tab)):
    rate = lim/tmu
    M3[lab] = dict(rate_per_s=rate,
                   over_natural_muon=rate/(al*mmu*1e6/hbar_eVs),
                   over_natural_electron=rate/(al*me*1e6/hbar_eVs),
                   over_alpha_Delta=rate/(al*(mmu-me)*1e6/hbar_eVs))
out['M3'] = M3
# M4: Gamma ~ G^2 m^5/(192 pi^3); same m, so the life ratio is (GF/G)^2
d = 5e-28
G = 4*np.pi*al*(d/hbarc)**2
Ge = 4*np.pi*al*(1/(me*1e-3))**2       # same form with the electron length hbar/(m_e c)
d_needed = np.sqrt(GF/(4*np.pi*al))*hbarc
rate_F = GF**2*(mmu*1e-3)**5/(192*np.pi**3)
hbar_GeVs = hbar_eVs*1e-9
out['M4'] = dict(G_grain_GeV2inv=G, life_factor=(GF/G)**2,
                 life_with_GF_s=hbar_GeVs/rate_F,
                 life_with_grain_s=hbar_GeVs/rate_F*(GF/G)**2,
                 length_that_gives_GF_m=d_needed,
                 electron_length_m=hbarc/(me*1e-3),
                 life_factor_with_electron_length=(GF/Ge)**2)
# M5
F = lambda R: 1+(3*al/(2*np.pi))*np.log(R)
Fmu, Ftau = F(Rmu), F(Rtau)
Tmu, Ttau = Rmu*Fmu, Rtau*Ftau
running = {
 # MeV at M_Z, retrieved
 'Xing_Zhang_Zhou_2008': (0.486570161, 102.7181359, 1746.24),
 'Huang_Zhou_2020_full_SM': (0.48307, 101.766, 1728.56),
 'Huang_Zhou_2020_QED_QCD_EFT': (0.48835, 102.877, 1747.43)}
runs = {k: dict(mu_over_e=v[1]/v[0], tau_over_e=v[2]/v[0],
                corpus_209p326_rel=209.326/(v[1]/v[0])-1,
                attempt_211p53_rel=211.53/(v[1]/v[0])-1,
                rel_to_one_loop_target=(v[1]/v[0])/Tmu-1) for k, v in running.items()}
out['M5'] = dict(F_mu=Fmu, F_tau=Ftau, target_mu=Tmu, target_tau=Ttau,
                 corpus_rel=209.326/Tmu-1, attempt_rel=211.53/Tmu-1, running=runs)
# M6
g2 = 1+a_mu
a_e = 0.00115965218           # from memory; only for the side reading
out['M6'] = dict(muon_moment_in_own_magnetons=g2, departure=g2-1,
                 electron_Dirac_magneton_in_muon_magnetons=Rmu,
                 electron_full_moment_in_muon_magnetons=Rmu*(1+a_e))
# M14
s1, s2 = (1/Rmu)/al, (mmu/mtau)/al
u1, u2 = (1/Rmu)/(al/(4*np.pi)), (mmu/mtau)/(al/(4*np.pi))
tables = {
 # scalar bilinears (0-,1-,2-,3-,4-link), coefficient of C_F g^2/(16 pi^2), retrieved
 'LeeSharpe2002_col_a_unimproved_tadpole_improved': [-29.3551,-8.6416,0.5657,5.2378,8.7493],
 'PatelSharpe1993_T6a_gauge_invariant_no_tadpole': [-31.3573,-0.7743,18.3027,32.8444,46.2255],
 'PatelSharpe1993_T8a_gauge_invariant_Landau_tadpole': [-22.1825,-0.7743,9.1279,14.4948,18.7011],
 'PatelSharpe1993_T6c_Landau_gauge_no_links_no_tadpole': [-31.3573,-9.9491,-2.8128,-0.4221,0.7775],
 'LeeSharpe2002_col_b_Fat7': [1.8696,2.4633,2.8990,3.3351,3.7704],
 'LeeSharpe2002_col_c_Fat7_Lepage': [-4.3917,-2.5643,-2.8420,-4.0469,-5.5793],
 'LeeSharpe2002_col_d_plus_Naik': [-2.1750,-0.3301,-0.7999,-2.1427,-3.7774],
 'LeeSharpe2002_col_e_HYP': [-0.5939,1.8394,4.0139,6.0380,7.9837],
 'LeeSharpe2002_col_f_HYP_tree': [-0.0966,2.4633,4.8653,7.2676,9.6693]}
tab = {}
for k, v in tables.items():
    diffs = [abs(a-b) for a, b in itertools.combinations(v, 2)]
    e = dict(min_diff=min(diffs), max_diff=max(diffs))
    for cf_lab, cf in (('no_CF', 1.0), ('with_CF_4_3', 4/3)):
        for hf_lab, hf in (('full', 1.0), ('half', 0.5)):
            lo, hi = cf*hf*min(diffs), cf*hf*max(diffs)
            e[cf_lab+'_'+hf_lab] = dict(lo=lo, hi=hi, first_inside=bool(lo <= u1 <= hi),
                                        second_over_max=u2/hi)
    tab[k] = e
# the no-tadpole and plaquette-tadpole tables should differ by (links-1)*(-pi^2) plus one constant
L = tables['LeeSharpe2002_col_a_unimproved_tadpole_improved']
P = tables['PatelSharpe1993_T6a_gauge_invariant_no_tadpole']
cross = [L[n]-(P[n]-(n-1)*np.pi**2) for n in range(5)]
out['M14'] = dict(share_e_mu_in_alpha=s1, share_mu_tau_in_alpha=s2,
                  in_alpha_over_4pi=[u1, u2],
                  dressed_shares_in_alpha=[(1/Tmu)/al, (Tmu/Ttau)/al],
                  tables=tab, cross_check_scheme_constant_by_links=cross)
# M17
def barut(n):
    return 1+1.5*ainv*sum(k**4 for k in range(n+1))
B = [barut(n) for n in range(5)]
out['M17'] = dict(barut_ratios=B, muon_rel=B[1]/Rmu-1, tau_rel=B[2]/Rtau-1,
                  fourth_GeV=B[3]*me/1000, fifth_GeV=B[4]*me/1000,
                  z_over_2alpha={z: z*ainv/2 for z in (3, 4, 6, 12)},
                  contacts=dict(simple_cubic=6, diamond=4, face_centred=12),
                  pi_over_3_over_alpha=(np.pi/3)/al)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'second_facts.json'), 'w'),
          indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
