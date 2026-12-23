import json, re, math
o=json.load(open('br_tests.json')); x=json.load(open('br_extra.json'))
pre=open('/home/user/ave-core/research/2026-12-22_what-law-gives-the-big-ratio_prereg.md').read()
frozen={}
for m in re.finditer(r'^- ((?:Z|K)\d[a-z]?): "(.*)"\s*$',pre,flags=re.M): frozen[m.group(1)]=m.group(2)
assert len(frozen)==16,(len(frozen),sorted(frozen))
def sci(v,n=2):
    if v==0: return '0'
    e=math.floor(math.log10(abs(v))); m=v/10**e
    s=f'{m:.{n}f}'
    if s.startswith('10'): e+=1; s=f'{v/10**e:.{n}f}'
    return f'{s}\\times10^{{{e}}}'
c=o['constants']; k1=o['K1']['reach']; k2=o['K2']['reach']; a=o['K3a']; b=o['K3b']; g=o['K3g']; cd=o['K3cd']; e=o['K3e']; f=o['K3f']; k4=o['K4']; k5=o['K5']; k6=o['K6']
cnt=o['K2a_counts'][1]; cen=o['loops_through_one_contact_by_length']['sphere 0 contact 0']
V={}
V['d_max']=sci(c['d_max_m'],3); V['R_max']=sci(c['R_max'],4); V['S_min']=f"{c['S_min']:.4f}"; V['widths']=sci(c['widths_at_least'],3)
V['R_pl']=sci(c['R_planck'],4); V['S_pl']=f"{c['S_planck']:.3f}"; V['tau']=f"{c['tau']:.2f}"; V['tau_err']=f"{c['tau_err']:.2f}"
V['ln_mu']=f"{c['ln_mu']:.4f}"; V['ln_tau']=f"{c['ln_tau']:.4f}"; V['step']=f"{c['step_ratio']:.4f}"; V['grainGeV']=sci(c['grain_level_GeV_at_bound'],2)
for nm,key in (('a','alpha'),('ap','alpha/pi'),('a2p','alpha/(2 pi)'),('g2','4 pi alpha')):
    V['n_'+nm]=str(k1[key]['least_n']); V['xn_'+nm]=sci(k1[key]['x_to_n'],2); V['xn1_'+nm]=sci(k1[key]['x_to_n_minus_1'],2); V['npl_'+nm]=str(k1[key]['least_n_planck'])
    V['near_'+nm]=f"{k1[key]['nearest_to_mu'][1]:.2f}"; V['neark_'+nm]=str(k1[key]['nearest_to_mu'][0])
V['k1tried']=str(o['K1']['K1b_tried']); V['k1hits']=str(len(o['K1']['K1b_hits'])); V['k1chance']=f"{o['K1']['chance_hits_expected']:.2f}"
V['first']=f"{o['K1']['first_order_in_grain_units']:.5f}"; V['firstR']=sci(o['K1']['first_order_over_R_max'],2)
for q in ('2','3','4'):
    V['N'+q]=str(k2[q]['least_N']); V['Npl'+q]=str(k2[q]['least_N_planck']); V['kmu'+q]=f"{k2[q]['k_for_mu']:.2f}"; V['np'+q]=' and '.join(str(v) for v in k2[q]['nearest_powers'])
V['k2tried']=str(o['K2']['K2b_tried']); V['k2hits']=str(len(o['K2']['K2b_hits']))
V['rs']=str(cnt['rings_through_sphere']); V['cs']=str(cnt['contacts_on_them']); V['ss']=str(cnt['spheres_on_them']); V['rc']=str(cnt['rings_through_contact']); V['cc']=str(cnt['contacts_on_those']); V['sc']=str(cnt['spheres_on_those'])
assert o['K2a_counts'][0]['contacts_on_them']==cnt['contacts_on_them'] and o['K2a_counts'][0]['spheres_on_them']==cnt['spheres_on_them']
V['two63']=sci(2.0**(-cnt['contacts_on_them']),1)
rows=''
for r in a:
    rows+=f"| {r['S']} | ${sci(r['exact'],4)}$ | ${sci(r['formula'],4)}$ | {r['formula_over_exact']:.5f} |\n"
V['k3a_rows']=rows.rstrip('\n')
A={r['S']:r for r in a}
V['a8']=f"{(1-A[8]['formula_over_exact'])*100:.2f}"; V['a12']=f"{(1-A[12]['formula_over_exact'])*100:.2f}"; V['a16']=f"{(1-A[16]['formula_over_exact'])*100:.2f}"
r10=b['ring']
V['S10']=f"{r10['S']:.4f}"; V['hw10']=f"{r10['hbar_omega']:.4f}"; V['hopf']=sci(r10['hop_formula'],4); V['hope']=sci(r10['hop_exact'],4); V['exp10']=sci(r10['exp_only'],3)
V['hopR']=f"{b['hop_over_R_max']:.2f}"; V['word']=b['word']; V['grain10']=sci(b['grain_if_weight_were_the_hop_m'],2); V['EQG10']=sci(b['E_QG_predicted_GeV'],2); V['short']=f"{b['exponent_short_of_S_min']:.3f}"
V['ovl']=f"{x['overlap_for_bound']:.2f}"
V['cmin']=f"{o['K3_reach']['c_min']:.4f}"; V['cpl']=f"{o['K3_reach']['c_planck']:.4f}"; V['quarter']=sci(o['K3_reach']['exp_minus_quarter_over_alpha'],3)
V['c256']=f"{cd[0]['E_one_ring_max']:.3f}"; V['c500']=f"{cd[1]['E_one_ring_max']:.3f}"; V['cinf']=f"{cd[0]['unbounded_value']:.3f}"
assert abs(cd[0]['E_one_ring_max']-cd[0]['E_one_ring_min'])<1e-9 and abs(cd[0]['E_one_ring_direct']-cd[0]['block_formula'])<1e-9
V['cgrain']=f"{o['K3c_in_grain_units']:.1f}"; V['cew']=sci(o['K3c_in_electron_weights_at_bound'],1)
V['d256']=sci(cd[0]['E_closed_max'],1); V['d500']=sci(cd[1]['E_closed_max'],1); assert cd[0]['E_closed_max']<1e-27 and cd[1]['E_closed_max']<1e-27; V['dn']=str(cd[0]['rings_in_closed_slip']); V['dres']=f"{cd[0]['closed_is_whole_turn_resid']:.0f}"
V['share256']=f"{cd[0]['share']:.4f}"; V['share500']=f"{cd[1]['share']:.4f}"
V['Sc6']=f"{e['blocks'][0]['S_c']:.2f}"; V['Sc8']=f"{e['blocks'][1]['S_c']:.2f}"; V['Scag']=f"{e['agree']*100:.2f}"; V['meanw']=f"{e['blocks'][1]['mean_sqrt_over_nonzero']:.3f}"; V['lmax']=f"{e['blocks'][1]['lam_max']:.0f}"
V['nz8']=str(e['blocks'][1]['nonzero']); V['C8']=str(e['blocks'][1]['contacts']); V['expSc']=sci(x['exp_minus_S_c'],0)
V['JU']=f"{f['J_over_U_needed']:.1f}"; V['JUr']=f"{f['ratio']:.0f}"; V['Sedge']=f"{f['exponent_at_edge']:.2f}"; V['eedge']=f"{f['exp_at_edge']:.2f}"; V['sens']=f"{-f['dlnR_dln_JU']:.0f}"
L=g['lengths']; R=g['rings']
V['n1'],V['n2'],V['n3']=[str(v) for v in L]
V['cen10']=str(cen['10']); V['cen14']=str(cen['14']); V['cen16']=str(cen['16']); V['cen18']=str(cen['18'])
for n in L:
    V[f'S_{n}']=f"{R[str(n)]['S']:.4f}"; V[f'hop_{n}']=sci(R[str(n)]['hop_exact'],4)
V['r21']=f"{g['ratio_21']:.2f}"; V['r31']=f"{g['ratio_31']:.1f}"; V['p21']=f"{(g['ratio_21']/g['mu']-1)*100:+.2f}"; V['p31']=f"{(g['ratio_31']/g['tau']-1)*100:+.1f}"
V['e21']=f"{g['exp_only_ratio_21']:.2f}"; V['e31']=f"{g['exp_only_ratio_31']:.1f}"; V['pe21']=f"{(g['exp_only_ratio_21']/g['mu']-1)*100:+.1f}"
V['nmu']=f"{g['n_needed_for_mu_exp_only']:.2f}"; V['ntau']=f"{g['n_needed_for_tau_exp_only']:.2f}"
V['fac31']=f"{g['tau']/g['ratio_31']:.2f}"
V['xw']=f"{x['ratio_times_omega']:.1f}"; V['xs']=f"{x['ratio_times_sqrtS']:.1f}"; V['xf']=f"{x['ratio_full']:.1f}"; V['x18']=f"{x['ratio_18_full']:.0f}"
V['Spair']=f"{x['S_two_rings_alone']:.2f}"; V['S14f']=f"{x['S_lone_ring_14_formula']:.2f}"; V['cost1']=f"{x['cost_one_ring_kappa']:.2f}"; V['cost2']=f"{x['cost_pair_of_14_kappa']:.2f}"; V['costleast']=f"{x['least_cost_two_rings_kappa']:.2f}"
V['l14rep']=f"{x['loops_of_14_per_repeat']:.0f}"; V['sens14']=f"{-x['d_alpha_sensitivity_of_ratio']:.2f}"
ov=x['overlaps_of_one_ring_with_all_rings']; V['ov5']=str(ov['5']); V['ov3']=str(ov['3']+ov['-3']); V['ov2']=str(ov['2']+ov['-2']); V['ov1']=str(ov['1']+ov['-1'])
V['cl05']=sci(k4['closeness']['0.5'],2); V['cl067']=sci(k4['closeness']['0.67'],2); V['cl1']=sci(k4['closeness']['1.0'],2)
V['ac']=f"{k4['alpha_c']:.4f}"; V['aci']=f"{k4['alpha_c_inv']:.2f}"; V['aac']=f"{k4['alpha_over_alpha_c']:.4f}"; V['aacinv']=f"{1/k4['alpha_over_alpha_c']:.1f}"
for H,t in (('67.4','a'),('73.0','b')):
    V['RH'+t]=sci(k5[H]['R_H_m'],3); V['RHd'+t]=sci(k5[H]['R_H_over_d_max'],2); V['p'+t]=f"{k5[H]['p_min']:.4f}"; V['ppl'+t]=f"{k5[H]['p_at_planck']:.3f}"
    V['dr'+t]=sci(k5[H]['drift_per_year'],2); V['out'+t]=f"{k5[H]['times_outside']:.0f}"; V['Hy'+t]=sci(k5[H]['H_per_year'],3)
V['k6']=sci(k6['R_planck'],3); V['k6f']=sci(k6['R_max_over_R_planck'],1)
tpl=open('note_tpl.md').read()
def fz(m):
    k=m.group(1); return f'- Frozen ({k}): "{frozen[k]}"'
tpl=re.sub(r'\[\[FROZEN:(\w+)\]\]',fz,tpl)
def sub(m):
    k=m.group(1)
    if k not in V: raise KeyError(k)
    return V[k]
out=re.sub(r'\{\{(\w+)\}\}',sub,tpl)
assert '{{' not in out and '[[FROZEN' not in out
open('/home/user/ave-core/research/2026-12-22_what-law-gives-the-big-ratio_result.md','w').write(out)
print('written',len(out.split('\n')),'lines'); print(json.dumps(V,indent=0)[:6000])
