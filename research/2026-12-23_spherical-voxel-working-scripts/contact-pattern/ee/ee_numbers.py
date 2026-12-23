"""Element values for the electrical review. Static arithmetic and one static geometric sum (the vector area of a ten-ring)."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/contact-pattern')
from cp_bloch import Cell, PRIM, PINV, A_CUBE
C = Cell()
# CODATA 2018 exact / recommended
c = 299792458.0; h = 6.62607015e-34; hbar = h/(2*np.pi); e = 1.602176634e-19
alpha = 7.2973525693e-3; me = 9.1093837015e-31
mu0 = 4*np.pi*alpha*hbar/(e*e*c); eps0 = 1/(mu0*c*c); Z0 = mu0*c
lnode = hbar/(me*c); eV = e
out = {}
g2 = 4*np.pi*alpha; r32 = np.sqrt(32.0)
kappa = 1/(r32*g2); h2rho = g2/r32            # units hbar c/d
d = 5e-28
unit = hbar*c/d                                # J
out['units'] = dict(g2=g2, kappa=kappa, hbar2_over_rho=h2rho, hc_over_d_eV=unit/eV)
# element values
Cc = r32*eps0*d; Lr = r32*mu0*d
out['elements'] = dict(Cc_over_eps0d=r32, Lr_over_mu0d=r32, Cc_F=Cc, Lr_H=Lr, Z=np.sqrt(Lr/Cc), w_LC=1/np.sqrt(Lr*Cc), c_over_r32d=c/(r32*d),
    ECj_units=h2rho/2, ECj_eV=h2rho/2*unit/eV, V_one_unit=e/Cc)
# check the contact capacitor against rho: C = rho e^2/hbar^2, rho = hbar^2/(h2rho*unit)
rho = hbar**2/(h2rho*unit); out['elements']['Cc_check'] = rho*e*e/hbar**2/Cc
kap = kappa*unit; out['elements']['Lr_check'] = (hbar/e)**2/kap/Lr
# resistance quanta
out['RQ'] = dict(hbar_e2=hbar/e**2, h_e2=h/e**2, Z0=Z0, Z0_over_hbar_e2=Z0/(hbar/e**2), alpha_from_Z0_2RK=Z0/(2*h/e**2),
    flux_h_over_e=h/e, flux_h_over_2e=h/(2*e), pole_over_e=1/(2*alpha))
# corpus electron tank (TKI rows) against free-space elements one l_node long
Le = me*lnode**2/e**2; Ce = e**2/(me*c**2)
out['tank'] = dict(Le=Le, Ce=Ce, Z=np.sqrt(Le/Ce), w=1/np.sqrt(Le*Ce), wC=me*c*c/hbar, Le_over_mu0l=Le/(mu0*lnode), Ce_over_eps0l=Ce/(eps0*lnode), mu0l=mu0*lnode, eps0l=eps0*lnode)
# Josephson side, per unit of J (J in hbar c/d)
Ic_perJ = e*unit/hbar                           # A per (hbar c/d) of J
out['josephson'] = dict(Ic_A_per_unitJ=Ic_perJ, C0_F_per_unit_inverseU=e*e/unit,
    lam_over_d_at_J1=np.sqrt(32*kappa), J_for_lam_lnode=32*kappa*(d/lnode)**2, J_for_lam_lnode_eV=32*kappa*(d/lnode)**2*unit/eV,
    U_restenergy_units=2*me*c*c/unit, )
Ue = 2*me*c*c/unit
out['josephson']['lam_m_if_J_equals_U_over_6'] = d*np.sqrt(32*kappa/(Ue/6))
out['josephson']['lam_m_if_J_equals_U'] = d*np.sqrt(32*kappa/Ue)
# ten-ring vector area (d = contact length = 1)
def pos(a, R): return C.bpos[a] + np.array(R) @ PRIM
areas = []; perims = []
for g in range(len(C.rings)):
    pts = []
    for (ei, s, R) in C.rings[g]:
        a, b, T = C.edges[ei]
        p0 = pos(a, R); p1 = pos(b, [x+y for x, y in zip(R, T)])
        pts.append((p0, p1) if s > 0 else (p1, p0))
    # order check: consecutive
    P = np.array([p[0] for p in pts]); Q = np.array([p[1] for p in pts])
    assert np.allclose(Q, np.roll(P, -1, axis=0)), g
    ctr = P.mean(axis=0); A = 0.5*sum(np.cross(P[i]-ctr, P[(i+1) % 10]-ctr) for i in range(10))
    areas.append(np.linalg.norm(A)); perims.append(sum(np.linalg.norm(Q[i]-P[i]) for i in range(10)))
dlen = perims[0]/10
out['ring'] = dict(n_rings=len(C.rings), contact_length=dlen, area_over_d2=[round(a/dlen**2, 6) for a in areas][:6], area_d2=float(areas[0]/dlen**2),
    radius_equiv=float(np.sqrt(areas[0]/np.pi)/dlen))
A10 = areas[0]/dlen**2
# winding states of a locked ring of ten (classical)
for w in (1, 2):
    th = 2*np.pi*w/10
    out[f'wind{w}'] = dict(angle_deg=np.degrees(th), energy_over_J=10*(1-np.cos(th)), current_over_eJhbar=np.sin(th),
        moment_over_muB_per_J_per_d_over_lnode=2*np.sin(th)*A10)
out['moment'] = dict(d_over_lnode=d/lnode, moment_muB_J017_w1=2*np.sin(2*np.pi/10)*A10*0.17*(d/lnode))
# flux fraction through one ring for a lone ring: J/(10 kappa + J)
for J in (0.01, 0.17, 1.0, 10.0):
    out[f'fluxfrac_J{J}'] = J/(10*kappa+J)
# island
re = alpha*lnode
out['island'] = dict(R_for_mc2=re/2, E_at_lnode_eV=alpha*me*c*c/2/eV, E_at_1e19_MeV=alpha*hbar*c/(2*1e-19)/eV/1e6, r_e=re)
# reflection phase at an in-step wall: Gamma = (k1-k2)/(k1+k2), k2 = i sqrt(wp^2-w^2)/c
for x in (0.01, 0.1, 0.5, 0.9):
    G = (x - 1j*np.sqrt(1-x*x))/(x + 1j*np.sqrt(1-x*x)); out[f'refl_w_over_wp_{x}'] = dict(mag=abs(G), phase_deg=float(np.degrees(np.angle(G))))
# antenna numbers
out['antenna'] = dict(small_loop_Rrad_ka1=Z0*np.pi/6, chu_Q_ka1=1/1**3+1/1, chu_Q_ka_alpha=1/alpha**3+1/alpha)
# plasma frequency: wp^2 = J/rho -> hbar wp = sqrt(J * hbar^2/rho) in units
for J in (0.01, 0.17, 1.0):
    out[f'hbar_wp_J{J}'] = float(np.sqrt(J*h2rho)); out[f'lam_over_d_J{J}'] = float(np.sqrt(32*kappa/J))
json.dump(out, open('ee_numbers.json', 'w'), indent=1, default=float)
for k, v in out.items(): print(k, v)
