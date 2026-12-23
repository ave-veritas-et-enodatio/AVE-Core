"""Fill the result note from stored output. Usage: mknote_holder.py <json> <prereg> <template> <out> <prereg_commit>"""
import json, re, sys
import mpmath as mp
mp.mp.dps = 30
J = json.load(open(sys.argv[1])); prereg = open(sys.argv[2], encoding='utf-8').read().split('\n')
tpl = open(sys.argv[3], encoding='utf-8').read(); outp = sys.argv[4]; commit = sys.argv[5]
frozen = {}
for l in prereg:
    m = re.match(r'^- ([A-Z]\d): "(.*)"\s*$', l)
    if m: frozen[m.group(1)] = m.group(2)
def sci(x, d=1):
    if x == 0: return '0'
    e = mp.floor(mp.log10(abs(x))); m_ = x/mp.mpf(10)**e
    if int(e) == 0: return f"{float(m_):.{d}f}"
    return f"{float(m_):.{d}f}e{int(e):d}"
def tex(x, d=2):
    e = int(mp.floor(mp.log10(abs(x)))); m_ = float(x/mp.mpf(10)**e)
    return f"${m_:.{d}f}\\times10^{{{e}}}$"
def f(x, d): return f"{float(x):.{d}f}"
a = 1/mp.mpf('137.035999177'); me_MeV = mp.mpf('0.51099895069'); ES = mp.mpf(J['C4_level']['E_S_V_per_m'])
l_m = mp.mpf('3.8615926744e-13')
k = {'prereg_commit': commit}
S = J['samples']
for n in ('M', 'F', 'G1', 'G2', 'Q'):
    k[n+'_T1'] = sci(S[n]['T1']); k[n+'_T2'] = sci(S[n]['T2']); k[n+'_A1'] = sci(S[n]['A1'])
    k[n+'_Ls'] = f(S[n]['Ls_min'], 4); k[n+'_thmin'] = sci(S[n]['theta_min']); k[n+'_thmax'] = sci(S[n]['theta_max'])
    assert S[n]['n'] == 1000 and S[n]['T1'] < 1e-6 and S[n]['T2'] < 1e-6 and S[n]['A1'] < 1e-6 and S[n]['Ls_min'] > 0
k['M_thmin'] = k['M_thmax'] = '0 (to 1e-21)'
assert abs(S['M']['theta_min']) < 1e-18 and abs(S['M']['theta_max']) < 1e-18
assert S['F']['theta_max'] <= 0 and all(S[n]['theta_min'] >= 0 for n in ('G1', 'G2', 'Q'))          # B1
k['T1_worst'] = sci(max(S[n]['T1'] for n in S)); k['T2_worst'] = sci(max(S[n]['T2'] for n in S)); k['A1_worst'] = sci(max(S[n]['A1'] for n in S))
B2 = J['B2']; assert abs(B2['rootE_minus_exact']) < 1e-9 and abs(B2['rootB_minus_exact']) < 1e-9
assert B2['Pi_E_below'] > 0 > B2['Pi_E_above'] and B2['Pi_B_below'] > 0 > B2['Pi_B_above']
k['B2_errE'] = sci(abs(B2['rootE_minus_exact'])); k['B2_errB'] = sci(abs(B2['rootB_minus_exact']))
B3 = J['B3']; assert B3['b_c_eps0']['possible'] is False and B3['with_hbar']['unique'] and B3['with_e']['unique']
assert B3['with_hbar']['exponents'] == {'b': '-1/2', 'c': '1/4', 'eps0': '-1/4', 'hbar': '1/4'}
assert B3['with_e']['exponents'] == {'b': '-1/2', 'c': '0', 'eps0': '-1/2', 'e': '1/2'}
k['B3_rank'] = str(B3['b_c_eps0']['rank'])
W1 = J['W1']
assert W1['G1']['max'] < 1 and W1['G2']['max'] < 1 and W1['Q']['max'] < 1 and W1['G1']['min'] > 0
assert W1['F']['min_below'] > 1 and W1['F']['max_above'] < 0
for n in ('G1', 'G2', 'Q'):
    k[f'W1_{n}_min'] = f(W1[n]['min'], 4); k[f'W1_{n}_max'] = f(W1[n]['max'], 5)
k['W1_F_nlo'] = str(W1['F']['n_below']); k['W1_F_nhi'] = str(W1['F']['n_above'])
k['W1_F_minlo'] = f(W1['F']['min_below'], 4); k['W1_F_maxlo'] = f(W1['F']['max_below'], 1)
W2 = J['W2']
for n in ('G1', 'G2', 'F'):
    k[f'W2_{n}_as'] = f(W2[n]['small']['along'], 4); k[f'W2_{n}_ah'] = f(W2[n]['half']['along'], 4)
    k[f'W2_{n}_cs'] = f(W2[n]['small']['across'], 4); k[f'W2_{n}_ch'] = f(W2[n]['half']['across'], 4)
C1 = J['C1']; assert abs(C1['diff']) < 1e-10
k['N1'] = C1['N1_closed'][:12]; k['N1_diff'] = sci(abs(C1['diff']))
C2 = J['C2']; assert abs(C2['F_Dmax_minus_half']) < 1e-9 and C2['G2_gap_at_1e-20'] < 1e-9
assert C2['G1_D_near_ceiling'][-1] > 1000 and C2['Q_D_at_1_10_100_1000'][-1] > 1e6
k['G2_gap'] = sci(C2['G2_gap_at_1e-20'], 2); k['G2_gap_formula'] = sci(C2['G2_gap_formula_sqrt2eps'], 2)
k['F_err'] = sci(abs(C2['F_Dmax_minus_half'])); k['rmin_G2'] = f(C2['rmin_over_r0_G2'], 4); k['rmin_F'] = f(C2['rmin_over_r0_F'], 4)
C3 = J['C3']; assert C3['G1']['min_slope'] > 0 and C3['Q']['min_slope'] > 0
k['C3_G1'] = f(C3['G1']['min_slope'], 5); k['C3_Q'] = f(C3['Q']['min_slope'], 5)
B4 = J['B4']; C5 = J['C5']
for tag, key in (('ES', 'E_S'), ('sa', 'sqrt_alpha_E_S'), ('C4', 'C4_level')):
    k[f'B4_R_{tag}'] = f(B4[key]['R_over_l'], 4); k[f'B4_W_{tag}'] = f(B4[key]['W0_over_mc2'], 4)
    k[f'C5_r_{tag}'] = f(C5[key]['r0_over_l'], 5); k[f'C5_W_{tag}'] = f(C5[key]['W_over_mc2'], 4)
k['C5_ratio'] = f(C5['E_S']['W_over_W0'], 4); k['sqrt_alpha'] = f(mp.sqrt(a), 4)
lvl = mp.mpf(J['C4_level']['in_E_S']); k['C4_level'] = f(lvl, 2); k['C4_Vm'] = tex(lvl*ES, 3)
fac = mp.sqrt(4*mp.pi*a)                       # b/E_S = sqrt(4 pi alpha) (M/m_e)^2, the frozen conversion
M_need = mp.sqrt(lvl/fac); k['C4_M_me'] = f(M_need, 2); k['C4_M_MeV'] = f(M_need*me_MeV, 2)
assert abs(M_need - B4['C4_level']['W0_over_mc2']) < 1e-9
lhc = fac*(mp.mpf(100000)/me_MeV)**2; atom = mp.mpf('1.7e22')/ES
k['lhc_ES'] = tex(lhc, 2); k['lhc_Vm'] = tex(lhc*ES, 2); k['atom_ES'] = tex(atom, 2)
k['C4_excl_lhc'] = tex(lhc/lvl, 2); k['C4_excl_atom'] = f(atom/lvl, 0)
k['atom_M_MeV'] = f(mp.sqrt(atom/fac)*me_MeV, 0)
assert lvl < lhc and lvl < atom                # C4 fails against both published limits
B_level = fac; k['B_level'] = f(B_level, 3); k['B_excl'] = tex(lhc/B_level, 1)
R_lim = (4*mp.pi*a)**mp.mpf('0.25')/mp.sqrt(lhc); k['R_at_lim'] = tex(R_lim, 2); k['R_at_lim_m'] = tex(R_lim*l_m, 1)
B5 = J['B5']; k['J_ratio'] = f"{B5['J_ratio_needed']:,.0f}"; k['Q_ratio'] = f(B5['Q_ratio_needed'], 1)
k['W_J2'] = f(B5['W_ratio_for_J_2'], 2); k['W_J3'] = f(B5['W_ratio_for_J_3'], 2)
C6 = J['C6']; k['NQ'] = C6['N_Q'][:8]; k['NQ_short'] = C6['N_Q'][:4]; k['C6_W'] = f(C6['W_over_mc2'], 3)
k['bQ'] = f(C6['bQ_over_ES'], 2); k['r0Q'] = f(C6['r0Q_over_l'], 4)
E1 = J['E1']; k['E1_b1'] = f(E1['b_first_invariant'], 2); k['E1_b2'] = f(E1['b_second_invariant'], 2)
k['E1_alpha'] = f(E1['alpha_inv_where_first_equals_C4'], 1)
r = J['E1_ratio_along_over_across']; k['E1_rG1'] = f(r['G1'], 4); k['E1_rQ'] = f(r['Q'], 4)
assert abs(r['Q'] - 4/7) < 1e-5 and abs(r['G1'] - 1) < 1e-9
extra = {kk: vv for kk, vv in k.items()}
json.dump(extra, open(sys.argv[1].replace('.json', '_filled.json'), 'w'), indent=1)
def sub_f(m):
    i = m.group(1); assert i in frozen, i
    return f'- Frozen ({i}): "{frozen[i]}"'
txt = re.sub(r'\[\[FROZEN:([A-Z]\d)\]\]', sub_f, tpl)
def sub_k(m):
    assert m.group(1) in k, m.group(1); return k[m.group(1)]
txt = re.sub(r'\{\{(\w+)\}\}', sub_k, txt)
assert '{{' not in txt and '[[FROZEN' not in txt
open(outp, 'w', encoding='utf-8').write(txt)
print('frozen lines', len(frozen), 'keys', len(k))
