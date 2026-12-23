# Arithmetic for the note on impedance ratios: geometry, identification or coincidence.
import math, itertools, json
alpha=7.2973525643e-3   # CODATA 2022
out={}
pf=math.pi*math.sqrt(2)/24; out['packing_fraction_srs']=pf; out['8pi_alpha']=8*math.pi*alpha; out['ratio']=pf/(8*math.pi*alpha)
a_geo=math.sqrt(2)/192; out['alpha_if_equal']=a_geo; out['inv_alpha_if_equal']=1/a_geo; out['needed_shift_of_inv_alpha']=1/alpha-1/a_geo
ln_bound=math.log(3.8616e-13/5e-28); out['ln_lnode_over_dbound']=ln_bound
out['shift_spinless_at_bound']=ln_bound/(6*math.pi); out['shift_spinhalf_at_bound']=2*ln_bound/(3*math.pi)
need_ln=(1/alpha-1/a_geo)*6*math.pi; out['ln_needed_spinless']=need_ln; out['d_needed_spinless_m']=3.8616e-13/math.exp(need_ln)
need_ln2=(1/alpha-1/a_geo)*3*math.pi/2; out['ln_needed_spinhalf']=need_ln2; out['d_needed_spinhalf_m']=3.8616e-13/math.exp(need_ln2)
inv_grain=1/alpha-ln_bound/(6*math.pi); out['8pi_alpha_grain_spinless_at_bound']=8*math.pi/inv_grain; out['ratio_at_bound']=pf/(8*math.pi/inv_grain)
# how cheap is one per cent: plain expressions pi^a 2^(b/2) 3^(c/2)
target=8*math.pi*alpha; hits=[]; n=0
for a in range(-3,4):
    for b in range(-12,13):
        for c in range(-4,5):
            n+=1; v=math.pi**a*2**(b/2)*3**(c/2)
            if abs(v/target-1)<0.01: hits.append((a,b,c,v,v/target-1))
out['expressions_tried']=n; out['within_one_per_cent_of_8pi_alpha']=hits
lo,hi=1e-3,1e3; cnt=sum(1 for a in range(-3,4) for b in range(-12,13) for c in range(-4,5) if lo<math.pi**a*2**(b/2)*3**(c/2)<hi)
out['expressions_between_1e-3_and_1e3']=cnt; out['expected_hits_per_target_at_1pc']=cnt*0.02/math.log(hi/lo)
t2=1/alpha; hits2=[]
for a in range(-3,4):
    for b in range(-12,13):
        for c in range(-4,5):
            v=math.pi**a*2**(b/2)*3**(c/2)
            if abs(v/t2-1)<0.01: hits2.append((a,b,c,v,v/t2-1))
out['within_one_per_cent_of_inv_alpha']=hits2
out['wyler_like_4pi3_pi2_pi']=4*math.pi**3+math.pi**2+math.pi; out['its_miss']=(4*math.pi**3+math.pi**2+math.pi)*alpha-1
hbar=1.054571817e-34; e=1.602176634e-19
out['hbar_over_e2']=hbar/e**2; out['RK']=2*math.pi*hbar/e**2; out['Z0']=4*math.pi*alpha*hbar/e**2; out['inv_4pi_alpha']=1/(4*math.pi*alpha)
out['sqrt_kappa_rho_over_hbar']=1/(4*math.pi*alpha); out['still_coeff']=2*math.pi*0.78227/math.sqrt(32)
# induced-coupling arithmetic (order of magnitude only)
out['dirac_coeff']=2/(3*math.pi); out['scalar_coeff']=1/(6*math.pi); out['ln_planck']=math.log(3.8616e-13/1.616255e-35)
out['inv_alpha_from_one_dirac_planck']=2/(3*math.pi)*out['ln_planck']; out['inv_alpha_from_sumQ2_8_planck']=8*2/(3*math.pi)*out['ln_planck']
json.dump(out,open('ratios.json','w'),indent=1,default=str)
for k,v in out.items(): print(k,v)
