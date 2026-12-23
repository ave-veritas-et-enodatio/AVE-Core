"""Static geometry of a (2,3) winding on a torus, and of the torus's two halves.
Usage: tw_geom.py <out json>.  No time stepping; closed curves, their derivatives, two fixed integrals.
Curve: phi = 2 s (round the ring's axis), theta = q s (round the tube), s from 0 to 2 pi; q = +3 or -3.
Position ((R + r cos theta) cos phi, (R + r cos theta) sin phi, r sin theta), R = 1."""
import sys, json, numpy as np
out = {}
def curve(q, r, s, p=2):
    ph, th = p * s, q * s
    return np.stack([(1 + r * np.cos(th)) * np.cos(ph), (1 + r * np.cos(th)) * np.sin(ph), r * np.sin(th)], axis=-1)
def derivs(q, r, s, p=2):
    """exact first, second and third derivatives with respect to s"""
    ph, th = p * s, q * s
    c, sn = np.cos(th), np.sin(th); rho = 1 + r * c
    rho1, rho2, rho3 = -r * q * sn, -r * q * q * c, r * q ** 3 * sn
    e = np.stack([np.cos(ph), np.sin(ph), 0 * s], -1); f = np.stack([-np.sin(ph), np.cos(ph), 0 * s], -1); z = np.array([0, 0, 1.0])
    # x = rho e + r sin(th) z ; e' = p f ; f' = -p e
    d1 = rho1[:, None] * e + (rho * p)[:, None] * f + (r * q * c)[:, None] * z
    d2 = (rho2 - rho * p * p)[:, None] * e + (2 * rho1 * p)[:, None] * f + (-r * q * q * sn)[:, None] * z
    d3 = (rho3 - 3 * rho1 * p * p)[:, None] * e + (3 * rho2 * p - rho * p ** 3)[:, None] * f + (-r * q ** 3 * c)[:, None] * z
    return d1, d2, d3
N = 24000; s = np.linspace(0, 2 * np.pi, N, endpoint=False)
def link_with_core(q, r, M=4000):
    """Gauss linking integral of the winding with the tube's centre line (the circle of radius 1 in the plane z = 0)"""
    S = np.linspace(0, 2 * np.pi, M, endpoint=False); x = curve(q, r, S); dx = derivs(q, r, S)[0]
    u = np.linspace(0, 2 * np.pi, M, endpoint=False); y = np.stack([np.cos(u), np.sin(u), 0 * u], -1); dy = np.stack([-np.sin(u), np.cos(u), 0 * u], -1)
    tot = 0.0
    for i in range(M):
        d = x[i][None] - y; n = np.linalg.norm(d, axis=1) ** 3
        tot += np.sum(np.einsum('j,ij->i', dx[i], np.cross(dy, d)) / n)
    return float(tot * (2 * np.pi / M) ** 2 / (4 * np.pi))
rows = []
for r in (0.1, 0.3, 0.5, 0.7, 0.9):
    row = dict(tube_over_ring=r)
    for q in (3, -3):
        d1, d2, d3 = derivs(q, r, s); cr = np.cross(d1, d2)
        tors = np.einsum('ij,ij->i', cr, d3) / np.einsum('ij,ij->i', cr, cr)
        th = (q * s) % (2 * np.pi); outer = np.cos(th) > 0
        dz_dphi = d1[:, 2] / 2.0                      # rise along the ring's axis for each radian round it
        row["q=%+d" % q] = dict(
            torsion_least=float(tors.min()), torsion_greatest=float(tors.max()),
            torsion_one_sign=bool(tors.min() * tors.max() > 0),
            torsion_mean_outer_half=float(tors[outer].mean()), torsion_mean_inner_half=float(tors[~outer].mean()),
            rise_per_radian_round_axis_outer_half=[float(dz_dphi[outer].min()), float(dz_dphi[outer].max())],
            rise_per_radian_round_axis_inner_half=[float(dz_dphi[~outer].min()), float(dz_dphi[~outer].max())],
            turns_round_tube_per_turn_round_axis=q / 2.0,
            linking_with_tube_centre_line=link_with_core(q, r))
    # the mirror image in the plane z = 0 of the q = +3 curve is the q = -3 curve, point for point
    a = curve(3, r, s); a[:, 2] *= -1; row["mirror_of_plus3_minus_curve_of_minus3"] = float(np.abs(a - curve(-3, r, s)).max())
    # after one turn round the axis (s -> s + pi) the point is on the far side of the tube: theta moves by 3 pi
    row["tube_angle_after_one_lap_in_units_of_pi"] = 3.0
    b = curve(3, r, s + np.pi); c0 = np.stack([np.cos(2 * s), np.sin(2 * s), 0 * s], -1)   # centre of the tube at the same place
    row["offset_from_tube_centre_after_one_lap_plus_offset_before"] = float(np.abs((b - c0) + (curve(3, r, s) - c0)).max())
    # Gaussian curvature summed over the outer and the inner half of the torus's surface
    M = 4000; t = (np.arange(M) + 0.5) * 2 * np.pi / M
    K = np.cos(t) / (r * (1 + r * np.cos(t))); dA = r * (1 + r * np.cos(t)) * (2 * np.pi / M) * 2 * np.pi
    row["curvature_sum_outer_half_over_4pi"] = float(np.sum((K * dA)[np.cos(t) > 0]) / (4 * np.pi))
    row["curvature_sum_inner_half_over_4pi"] = float(np.sum((K * dA)[np.cos(t) < 0]) / (4 * np.pi))
    rows.append(row); print(json.dumps(row)[:900])
out["rows"] = rows
json.dump(out, open(sys.argv[1], "w"), indent=1); print("written")
