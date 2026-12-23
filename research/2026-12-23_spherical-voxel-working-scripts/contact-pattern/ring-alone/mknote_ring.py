import json, re, math
from math import comb
D='/mnt/project-files/contact-pattern/ring-alone/'
o=json.load(open(D+'ring_tests.json')); x=json.load(open(D+'ring_extra.json'))
pre=open('/home/user/ave-core/research/2026-12-23_a-ring-that-can-slip-alone_prereg.md').read()
frozen={}
for m in re.finditer(r'^- ([A-Z]\d): "(.*)"\s*$',pre,flags=re.M): frozen[m.group(1)]=m.group(2)
assert len(frozen)==21,(len(frozen),sorted(frozen))
def sci(v,n=2):
    if v==0: return '0'
    e=math.floor(math.log10(abs(v))); s=f'{v/10**e:.{n}f}'
    if s.startswith('10'): e+=1; s=f'{v/10**e:.{n}f}'
    return f'{s}\\times10^{{{e}}}'
c=o['constants']; ct=o['controls']; A=o['A']; G1=o['G1']; G3=o['G3']; C=o['C']; sec=o['second']; E=o['E']; F=o['F']; Dd=o['D']
V={}
V['kap']=f"{c['kappa']:.4f}"; V['S_min']=f"{c['S_min']:.4f}"; V['S_over']=f"{c['S_over']:.3f}"; V['S_clear']=f"{c['S_clear']:.3f}"
assert V['S_over']=='29.674' and V['S_clear']=='38.885'
# controls
V['c256']=f"{ct['256']['one_ring_cost_kappa']:.3f}"; V['c500']=f"{ct['500']['one_ring_cost_kappa']:.3f}"; V['c864']=f"{ct['864']['one_ring_cost_kappa']:.3f}"
assert V['c256']=='13.262' and V['c500']=='13.212'
V['c_spread']=sci(max(ct[k]['one_ring_cost_spread'] for k in ('256','500','864')),0)
V['ctl2']=sci(max(v['greatest_cost_whole_turn_of_one_contact_kappa'] for v in x['control2'].values()),0)
assert all(v['rings_in_it']==[10] for v in x['control2'].values())
V['Sc256']=f"{ct['256']['S_contact']:.2f}"; V['Sc500']=f"{ct['500']['S_contact']:.2f}"; V['Sc864']=f"{ct['864']['S_contact']:.2f}"
assert f"{ct['864']['S_contact']:.1f}"=='193.5'
V['S10']=f"{ct['lone_ring_S']:.4f}"; assert V['S10']=='34.0349'
V['hopf']=sci(ct['lone_ring_hop'],4); V['hope']=sci(x['lone_ring_hop_exact'],4); V['hopR']=f"{x['lone_ring_hop_exact_over_Rmax']:.2f}"
assert V['hope']=='3.0461\\times10^{-15}' and V['hopR']=='2.35'
V['hopdiff']=f"{(1-ct['lone_ring_hop']/x['lone_ring_hop_exact'])*100:.2f}"
V['rank256']=str(ct['256']['rank']); V['rank500']=str(ct['500']['rank']); V['rank864']=str(ct['864']['rank'])
assert (V['rank256'],V['rank500'])==('126','248')
V['rank2']=str(sec['rank_mod_2_block_256']); assert sec['rank_mod_2_block_256']==ct['256']['rank']
sh=A['0']['shared_contact_counts']; V['nb5']=str(sh['5']); V['nb3']=str(sh['3']); V['nb2']=str(sh['2']); V['nb1']=str(sh['1'])
assert all(A[r]['shared_contact_counts']==sh for r in A) and A['0']['neighbours']==50
one=x['least_cost_r0_and_one_neighbour_kappa']; V['two864']=f"{one['864']:.2f}"; V['two256']=f"{one['256']:.2f}"; assert V['two864']=='19.83'
V['N4'],V['N5'],V['N6']='256','500','864'
# A
V['a_npat']=f"{1+50*2+comb(50,2)*4+comb(50,3)*8:,}"
for m in range(4):
    vals=[A[r]['least_cost_kappa'][str(m)] for r in A]; assert max(vals)-min(vals)<1e-10
    V[f'a{m}']=f"{vals[0]:.2f}"
assert o['A2_holds'] and abs(A['0']['least_cost_kappa']['1']-one['256'])<1e-9
assert all(A[r]['pattern']['1'][0][0]==5 for r in A) and all(sorted(p[0] for p in A[r]['pattern']['2'])==[5,5] for r in A)
assert all(max(p[0] for p in A[r]['pattern']['3'])==5 and set(p[0] for p in A[r]['pattern']['3'])<={5,2} for r in A)
V['a0h']=f"{A['0']['least_cost_kappa']['0']*c['kappa']:.0f}"
# B
b5=sec['B1_500']; b2=sec['B1_256']
assert b5['gcd']=='1' and b5['holds'] and b2['holds'] and b2['primes']==[2] and b2['rank_mod_p']['2']==b2['rank']
V['b500n']=str(b5['minors_used']); V['b256n']=str(b2['minors_used']); V['b256g']=b2['gcd']
assert x['odd_minor_256']['odd'] and x['odd_minor_256']['size']==ct['256']['rank']; V['oddd']=x['odd_minor_256']['determinant']
# C
assert o['C1_holds']
def rng(a,b,n=2):
    return f"{a:.{n}f}" if abs(a-b)<0.5*10**(-n) else f"{a:.{n}f} to {b:.{n}f}"
c0=sorted(C,key=int)[0]; rows=''
for k in range(10):
    v=C[c0][str(k)]; assert v['n']==comb(9,k)
    cmin=max(v['cost_min'],0.0); cmax=max(v['cost_max'],0.0)
    wd=sorted({('OVER' if s<=c['S_over'] else ('CLEAR' if s>=c['S_clear'] else 'AT THE BOUND')) for s in (v['S_min'],v['S_max'])})
    rows+=f"| {k} | {v['n']} | {rng(cmin,cmax)} | {rng(v['S_min'],v['S_max'])} | {rng(cmin/4,cmax/4)} | {', '.join(wd)} |\n"
V['fam_rows']=rows.rstrip('\n')
cls={}
for cc,v in o['C3'].items(): cls.setdefault(f"{v['S']:.3f}",[]).append(v['word'])
rows=''
for s in sorted(cls,reverse=True): rows+=f"| {len(cls[s])} of the ten | {s} | {cls[s][0]} |\n"; assert set(cls[s])=={'CLEAR'}
V['c3_rows']=rows.rstrip('\n'); assert sum(len(v) for v in cls.values())==10
Ss=[v['S'] for v in o['C3'].values()]; V['c3lo']=f"{min(Ss):.1f}"; V['c3hi']=f"{max(Ss):.1f}"; V['c3fac']=f"{108/((min(Ss)+max(Ss))/2):.1f}"
fam=x['family']; assert not fam['any_in_band'] and fam['members']==5120
V['fam_n']=f"{fam['members']:,}"; V['fam_lo']=f"{fam['greatest_S_k_le_8']:.1f}"; V['fam_hi']=f"{fam['least_S_k_9']:.1f}"
V['c8min']=f"{fam['least_cost_k8_kappa']:.2f}"; V['c8max']=f"{fam['greatest_cost_k8_kappa']:.2f}"; V['c8minh']=f"{fam['least_cost_k8_kappa']*c['kappa']:.0f}"
V['fam8lo']=f"{min(v['8']['S_min'] for v in C.values()):.1f}"
for kk in range(9): assert min(v[str(kk)]['cost_min'] for v in C.values())>=fam['least_cost_k8_kappa']-1e-9
assert sec['C2']['gcd']=='1'; V['c2n']=str(sec['C2']['minors_used'])
assert all(v['gcd']=='1' and v['column_is_r0_alone'] for v in x['C2_all_contacts'].values()) and len(x['C2_all_contacts'])==10
sc=o['C3_selfcheck']; V['sc_ring']=f"{sc['S_ring_form']:.6f}"; V['sc_contact']=f"{sc['S_contact_form']:.6f}"
# D
assert sec['D1']['gcd']=='1' and Dd['contacts_of_r0_in_other_live_rings']==0 and abs(Dd['S']-ct['lone_ring_S'])<1e-9 and Dd['word']=='AT THE BOUND'
V['d1n']=str(sec['D1']['minors_used']); V['d_rank']=str(Dd['rank']); V['d_nb']=str(Dd['neighbours_removed']); V['d_cost']=f"{abs(Dd['cost_r0_alone_kappa']):.0f}"; V['d_free']=str(Dd['motions_without_restoring_force_added'])
# E, F
for nm,H,W in (('e',E,x['E_where']),('f',F,x['F_where'])):
    assert H['holds'] and abs(W[0]['cost_kappa']-H['least_cost_kappa'])<1e-5 and W[0]['special_spheres_on_ring']==1 and W[0]['removed_rings_touched']==10
    V[nm+'_least']=f"{H['least_cost_kappa']:.2f}"; V[nm+'_least_n']=str(W[0]['rings']); V[nm+'_rim']=str(H['rim_rings']); V[nm+'_dead']=str(H['dead_rings']); V[nm+'_rank']=str(H['rank'])
    V[nm+'_drop']=f"{(1-H['least_cost_kappa']/ct['256']['one_ring_cost_kappa'])*100:.0f}"; V[nm+'_most']=f"{H['greatest_rim_cost_kappa']:.2f}"
V['f_deadc']=str(F['dead_contacts']); assert F['dead_rings']==15 and E['dead_rings']==10
assert sec['E2']['gcd']=='1' and sec['F2']['gcd']=='1'; V['e2n']=str(sec['E2']['minors_used']); V['f2n']=str(sec['F2']['minors_used'])
# G
assert o['G1_holds'] and o['G2']['holds']
g=G1['0']; V['g1a']=f"{g['E_j0_kappa']:.4f}"; V['g1b']=f"{g['E_jm1_kappa']:.4f}"
for m in (1,2,3):
    vals=[G1[r]['least_with_neighbours_kappa'][str(m)] for r in G1]; assert max(vals)-min(vals)<1e-10; V[f'g1n{m}']=f"{vals[0]:.2f}"
V['g2exc']=f"{0.5*o['G2']['max_offdiag_P']:.3f}"; V['g2near']=f"{o['G2']['nearest_other_ring_to_half_turn']:.3f}"
rows=''
for N in ('256','500','864'):
    v=G3[N]; assert v['word']=='OVER'
    rows+=f"| {N} spheres | ${v['static_energy_kappa']:.4f}\\,\\kappa = {v['static_energy_hbarc_d']:.3f}\\ \\hbar c/d$ | {v['S']:.4f} | ${sci(v['exp_minus_S'],2)}$ | ${sci(v['exp_minus_S_over_Rmax'],2)}$ | {v['word']} |\n"
V['g3_rows']=rows.rstrip('\n')
V['g256']=f"{G3['256']['S']:.2f}"; V['g864']=f"{G3['864']['S']:.2f}"; V['g256l']=f"{G3['256']['S']:.4f}"
V['gE']=f"{G3['256']['static_energy_kappa']:.2f}"; V['gEh']=f"{G3['256']['static_energy_hbarc_d']:.2f}"; V['gEe']=sci(G3['256']['static_energy_hbarc_d']/c['R_max'],1)
V['gEinf']=f"{G3['unbounded_static_energy_kappa']:.4f}"
S4,S5,S6=(G3[N]['S'] for N in ('256','500','864')); b=(S6-S5)/(1/25-1/36); Sinf=S6+b/36
V['g_inf']=f"{Sinf:.2f}"; V['g_fit4']=f"{Sinf-b/16:.4f}"; assert Sinf<c['S_over']
V['g_grain']=sci(G3['256']['exp_minus_S']*3.8615926744e-13,0); V['d_max']=sci(c['R_max']*3.8615926744e-13,3)
assert abs(o['I1']['S']-G3['256']['S'])<1e-12
v8=C[c0]['8']; v9=C[c0]['9']
V['g8Elo']=f"{v8['cost_min']/4:.2f}"; V['g8Ehi']=f"{v8['cost_max']/4:.2f}"; V['g8Slo']=f"{v8['S_min']:.1f}"; V['g8Shi']=f"{v8['S_max']:.1f}"; V['g9Slo']=f"{v9['S_min']:.1f}"
V['pole_w']=f"{15.44*c['kappa']:.1f}"; assert V['pole_w']=='29.8'
tpl=open(D+'ring_note_tpl.md').read()
used=set()
def fz(m):
    k=m.group(1); used.add(k); return f'- Frozen ({k}): "{frozen[k]}"'
tpl=re.sub(r'\[\[FROZEN:(\w+)\]\]',fz,tpl)
assert used==set(frozen),(set(frozen)-used)
def sub(m):
    k=m.group(1)
    if k not in V: raise KeyError(k)
    return V[k]
out=re.sub(r'\{\{(\w+)\}\}',sub,tpl)
assert '{{' not in out and '[[FROZEN' not in out
open('/home/user/ave-core/research/2026-12-23_a-ring-that-can-slip-alone_result.md','w').write(out)
print('written',len(out.split('\n')),'lines'); print(json.dumps(V,indent=0))
