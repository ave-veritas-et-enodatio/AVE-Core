import math, json
alpha=7.2973525693e-3; hbar_c_eVm=1.973269804e-7; me=510998.95; lnode=3.8615926796e-13; d=5e-28
o={}
o['ratio_lnode_over_d']=lnode/d; o['ln_ratio']=math.log(lnode/d); o['needed_me_over_grain']=d/lnode
o['weisskopf_fraction']=3*alpha/(2*math.pi)*math.log(lnode/d)
o['field_energy_unit_in_grain']=0.87*alpha; o['field_energy_in_me']=0.87*alpha*hbar_c_eVm/d/me
g2=4*math.pi*alpha
o['slip_exponent_lone_ring']=math.pi**2/(math.sqrt(10)*g2); o['same_as_pi_over_4root10_alpha']=math.pi/(4*math.sqrt(10)*alpha)
o['exp_minus_lone']=math.exp(-o['slip_exponent_lone_ring'])
sig=0.0457*2*math.pi; o['exponent_ring_in_medium_rough']=math.pi**2/(2*sig**2); o['exp_minus_medium']=math.exp(-o['exponent_ring_in_medium_rough'])
o['grain_if_mass_were_lone_leak_m']=lnode*o['exp_minus_lone']; o['grain_if_medium_leak_m']=lnode*o['exp_minus_medium']
o['planck_exponent']=math.log(lnode/1.616255e-35)
o['edm_pole_case_e_cm']=d/2*100; o['edm_limit_e_cm']=4.1e-30; o['edm_ratio']=o['edm_pole_case_e_cm']/4.1e-30; o['pole_separation_allowed_m']=2*4.1e-32
o['mean_field_edge_bulk']=1/6; o['mean_field_edge_z4p8']=0.5/4.8; o['mean_field_edge_z6']=0.5/6
o['magnetic_depth_lt_3d_needs_J']=(7.85/3)**2; o['yukawa_e']=math.sqrt(2)*me/246.22e9
print(json.dumps(o,indent=1)); json.dump(o,open('ten_numbers.json','w'),indent=1)
