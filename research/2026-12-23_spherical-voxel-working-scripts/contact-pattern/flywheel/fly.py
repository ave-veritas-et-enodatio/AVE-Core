# Arithmetic for the flywheel and saturation note (2026-12-23). No model; identities and scalings only.
import math, json
al=1/137.035999177; hbar=1.054571817e-34; c=299792458.0; e=1.602176634e-19; eps0=8.8541878188e-12
me=9.1093837139e-31; mec2=me*c*c; ln=hbar/(me*c); muB=e*hbar/(2*me)
d_max=5.005185881691625e-28; R_max=d_max/ln
o={}
o['l_node_m']=ln; o['R_fly_m']=ln/2; o['E_fly_at_R_fly_over_mec2']=(hbar*c/(2*(ln/2)))/mec2
o['moment_if_charge_rides_loop_over_muB']=(e*c*(ln/2)/2)/muB
o['radius_for_full_moment_over_lnode']=(2*muB/(e*c))/ln
# bag-type balance: E = hbar c/2R + (4 pi/3) u R^3
Rs=(2/3)*ln; u=hbar*c/(8*math.pi*Rs**4); Es=hbar*c/(2*Rs)+(4*math.pi/3)*u*Rs**3
o['bag']=dict(R_star_over_lnode=Rs/ln,R_star_m=Rs,E_star_over_mec2=Es/mec2,u_s_J_m3=u,field_V_m=math.sqrt(2*u/eps0),
  schwinger_V_m=me**2*c**3/(e*hbar),field_over_schwinger=math.sqrt(2*u/eps0)/(me**2*c**3/(e*hbar)),
  u_in_grain_units_at_ceiling=u*d_max**4/(hbar*c),field_in_grain_units_at_ceiling=math.sqrt(u*d_max**4/(hbar*c)),
  d_over_Rstar=d_max/Rs,u_schwinger_over_mec2_per_l3=(eps0*(me**2*c**3/(e*hbar))**2/2)/(mec2/ln**3),one_over_8pi_alpha=1/(8*math.pi*al))
# the corpus's yield voltage
Vsnap=mec2/e; Vy=math.sqrt(al)*Vsnap
o['corpus']=dict(V_snap_V=Vsnap,V_yield_V=Vy,E_yield_V_m=Vy/ln,E_yield_over_schwinger=(Vy/ln)/(me**2*c**3/(e*hbar)),
  r_where_charge_e_reaches_V_yield_m=e/(4*math.pi*eps0*Vy),that_over_lnode=e/(4*math.pi*eps0*Vy)/ln,sqrt_alpha=math.sqrt(al),
  energy_per_length_N=4*math.pi*eps0*Vy**2,mec2_over_lnode_N=mec2/ln,
  half_C_V2_at_lnode_over_mec2=0.5*4*math.pi*eps0*ln*Vy**2/mec2,charge_on_sphere_lnode_at_Vy_over_e=4*math.pi*eps0*ln*Vy/e,
  potential_of_e_at_lnode_over_Vy=(e/(4*math.pi*eps0*ln))/Vy,field_energy_of_e_outside_lnode_over_mec2=(e*e/(8*math.pi*eps0*ln))/mec2)
# fixed-voltage balance: E = hbar c/2R + (1/2)(4 pi eps0 R) Vy^2
T=0.5*4*math.pi*eps0*Vy**2; Rv=math.sqrt(hbar*c/(2*T)); Ev=hbar*c/(2*Rv)+T*Rv
o['fixed_voltage_balance']=dict(R_over_lnode=Rv/ln,E_over_mec2=Ev/mec2)
# speed in the corpus's equation
o['c_eff_over_c0']={str(A):(1-A*A)**-0.25 for A in (0.0854,0.5,0.9,0.99)}
o['toy_push_test']='M c^2/E = 0.48 to 0.65 for the held pattern; control 1.0008 (project memory of the 2026-12-21 toy)'
json.dump(o,open('fly.json','w'),indent=1); print(json.dumps(o,indent=1))
# grain's own field scale at the ceiling, and the corpus's yield field in those units
ug=hbar*c/d_max**4; Fg=math.sqrt(2*ug/eps0)
o['grain']=dict(u_grain_J_m3=ug,field_grain_V_m=Fg,E_yield_over_grain_field=(Vy/ln)/Fg,u_yield_over_u_grain=(eps0*(Vy/ln)**2/2)/ug,
  alpha_R2=al*R_max**2, lnode_over_d=ln/d_max)
# dimensional result: R = lnode*sqrt(2 pi/(a b)), E = mec2*sqrt(a/(8 pi b)); check the identity used
o['identity_4pi_eps0_Vy2_times_lnode_over_mec2']=4*math.pi*eps0*Vy**2*ln/mec2
json.dump(o,open('fly.json','w'),indent=1); print(json.dumps(o['grain'],indent=1)); print(o['identity_4pi_eps0_Vy2_times_lnode_over_mec2'])
