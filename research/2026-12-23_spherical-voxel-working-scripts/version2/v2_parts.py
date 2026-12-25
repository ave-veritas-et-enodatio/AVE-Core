"""Q1929, Q1930, Q1938 and the first half of Q1939: the parts of version 2 on a foam, how far the net of lumps follows the waves in the walls
themselves, its other waves, light's store and flow, and what a change of the parts does. Writes out/parts.json."""
import time
from v2_lib import *

t0 = time.time()
res = {}
HOP = C / D                                                                             # Hz: c/d as a beat
one = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], float)


def unit(u):
    return np.array(u, float) / np.linalg.norm(u)


# ---------------------------------------------------------------- the parts of Kelvin's foam at the spacing D
kel = fc.kelvin()
net = Lumps(kel)
big = net.C > net.C.mean()
area = np.array([w.area for w in kel.walls])
parts = dict(spacing_m=D, walls_owned=[int(big.sum()), int((~big).sum())], seams_owned=net.ns,
             C_large_F=float(net.C[big][0] * EPS0 * D), C_small_F=float(net.C[~big][0] * EPS0 * D), L_seam_H=float(net.L[0] * MU0 * D),
             all_large=float(np.ptp(net.C[big])), all_small=float(np.ptp(net.C[~big])), all_seams=float(np.ptp(net.L)),
             middles_large_m=float(net.h[big][0] * D), middles_small_m=float(net.h[~big][0] * D), area_large_m2=float(area[big][0] * D ** 2),
             area_small_m2=float(area[~big][0] * D ** 2), seam_length_m=float(net.s[0] * D), c_over_d_Hz=HOP, time_across_s=D / C)
Cv = 2 * net.C.sum()
parts['C_voxel_to_all_neighbours_F'] = float(Cv * EPS0 * D)
# corners of single parts: a wall with the seams on its rim, all else held; a seam's ring with its three walls, all else open
D1 = np.abs(net.D1(np.zeros(3)))
hits = [(net.c == i).sum() for i in range(net.nw)]                                      # seams on a wall's rim, among those the box owns
wall_w = np.sqrt(np.array([sum(1 / net.L[net.r[net.c == i]]) for i in range(net.nw)]) / net.C)
seam_w = np.sqrt(np.array([sum(1 / net.C[net.c[net.r == j]]) for j in range(net.ns)]) / net.L)
parts['rim'] = dict(large=int(np.array(hits)[big][0]), small=int(np.array(hits)[~big][0]))
parts['corner_Hz'] = dict(large_wall=float(wall_w[big][0] * HOP / 2 / np.pi), small_wall=float(wall_w[~big][0] * HOP / 2 / np.pi), seam=float(seam_w[0] * HOP / 2 / np.pi))
parts['ohms'] = dict(large_wall=float(Z0 * np.sqrt(net.L[0] / net.C[big][0])), small_wall=float(Z0 * np.sqrt(net.L[0] / net.C[~big][0])))
# one charge on one voxel, all others neutral, through the walls' capacitors: the known sum over all waves of the net
g = even_grid(kel, 40)
A = np.array([(np.abs(net.D0(k)) ** 2 * net.C[:, None]).sum() for k in g])
inv = float(np.mean(1 / A))
g2 = even_grid(kel, 80)
inv2 = float(np.mean(1 / np.array([(np.abs(net.D0(k)) ** 2 * net.C[:, None]).sum() for k in g2])))
inv = 2 * inv2 - inv                                                                    # the miss falls as one over the grid
U1 = inv / 2 * 4 * np.pi                                                                # in e^2/(4 pi eps0 d)
parts['one_charge'] = dict(cost_in_alpha_hbar_c_over_d=U1, J=U1 * ALPHA * HBAR * C / D, V=inv * Q / (EPS0 * D), electron_weights=U1 * ALPHA * HBAR * C / D / 8.1871057769e-14)
parts['one_flux_on_a_seam'] = dict(J=(H / Q) ** 2 / 2 / parts['L_seam_H'], A=(H / Q) / parts['L_seam_H'], in_hbar_c_over_d=(H / Q) ** 2 / 2 / parts['L_seam_H'] / (HBAR * C / D))
parts['hbar_c_over_d_J'] = HBAR * C / D
res['parts'] = parts

# ---------------------------------------------------------------- Q1929: two waves, one speed, 377 ohms, and which walls hold the electric half
lw = {}
foams = [fc.cubes(), kel, fc.weaire_phelan()] + [fc.disordered(s, 40, e) for s, e in ((1, 0), (2, 0), (3, 0), (1, 3))]
for f in foams:
    if f.name == 'cubes':                                                               # four walls at a seam there: its net is the plain cubic one, left out
        continue
    n = Lumps(f)
    worst, third, rest = 0, 9e9, 0
    for u in fc.DIRS.values():
        k = 2 * np.pi / 1000 * unit(u)
        b = n.beats(k)[f.N:] if f.N == 1 else n.beats(k)[f.N:]
        worst = max(worst, np.abs(b[:2] / np.linalg.norm(k) - 1).max())
        third = min(third, b[2] / np.linalg.norm(k))
        rest = max(rest, n.beats(k)[f.N - 1])
    eps = fc.across(f, n.h) * 1.0                                                       # walls as thick as h: eps_eff over eps0 with C = A/h
    # the even magnetic field: flux through each seam's ring, least store at a given mean field
    lw[f.name] = dict(voxels=f.N, walls_per_voxel=2 * n.nw / f.N, seams_per_voxel=n.ns / f.N, speed_off_by=float(worst), third_wave_over_light=float(third),
                      charges_at_rest=float(rest), eps_off_by=float(np.abs(eps - np.eye(3)).max()))
res['long_waves'] = lw
share = {}
for nm, u in fc.DIRS.items():
    k = 2 * np.pi / 1000 * unit(u)
    w, v = np.linalg.eigh(net.matrix(k))
    share[nm] = [float((np.abs(v[big, j]) ** 2).sum()) for j in (1, 2)]
res['electric_share_of_large_walls'] = share

# ---------------------------------------------------------------- Q1930: the lumps beside the waves in the walls themselves
sh = fc.Sheets(kel, 2)
thick = kel.share('share')
ends = {'axis': 2 * np.pi / 2 ** (1 / 3), 'face diagonal': np.sqrt(2) * np.pi / 2 ** (1 / 3), 'body diagonal': np.sqrt(3) * np.pi / 2 ** (1 / 3)}
rng = {}
for nm, u in fc.DIRS.items():
    K = ends.get(nm, 3.4)
    rows = []
    for q in np.linspace(.04, 1, 25):
        k = q * K * unit(u)
        lump = net.beats(k)[1:3] / 2 / np.pi                                            # in c/d as a beat
        wall = np.sqrt(np.clip(2 * sh.waves(k, thick, kel.N + 2)[kel.N:kel.N + 2], 0, None)) / 2 / np.pi
        rows.append([float(np.linalg.norm(k)), *map(float, lump), *map(float, wall)])
    rows = np.array(rows)
    off = np.abs(rows[:, 1:3] / rows[:, 3:5] - 1).max(1)
    straight = np.abs(2 * np.pi * rows[:, 3:5] / rows[:, :1] - 1).max(1)                # the walls' own waves against c
    f1 = float(np.interp(.01, off, rows[:, 3:5].min(1)))
    s1 = float(np.interp(.01, straight, rows[:, 3:5].min(1)))
    rng[nm] = dict(rows=rows, lumps_1_per_cent_c_over_d=f1, light_1_per_cent_slow_c_over_d=s1, off_at_the_end=(rows[-1, 1:3] / rows[-1, 3:5] - 1).tolist(),
                   end_c_over_d=rows[-1, 3:5].tolist(), end_lumps_c_over_d=rows[-1, 1:3].tolist())
    print(nm, {a: b for a, b in rng[nm].items() if a != 'rows'}, f'{time.time()-t0:.0f} s', flush=True)
res['range'] = rng
g = even_grid(kel, 12)
B = np.array([net.beats(k) for k in g]) / 2 / np.pi
res['all_waves_c_over_d'] = dict(light=[float(B[:, 1:3].min()), float(B[:, 1:3].max())], others=[float(B[:, 3:].min()), float(B[:, 3:].max())],
                                 others_long_waves=(net.beats(2e-3 * unit((.36, .48, .8)))[3:] / 2 / np.pi).tolist(), noise_light_hbar_c_over_d=float(np.pi * B[:, 1:3].sum(1).mean()),
                                 noise_all_hbar_c_over_d=float(np.pi * B[:, 1:].sum(1).mean()))
res['highest_light_Hz'] = 3.735e15 * Q / H

# ---------------------------------------------------------------- Q1939, first half: store and flow; Q1938: changed parts
halves, flow = 0, 0
for nm, u in fc.DIRS.items():
    for q in (.1, .5, .9):
        k = q * ends.get(nm, 3.4) * unit(u)
        w, v = np.linalg.eigh(net.matrix(k))
        w2 = w[1:3]
        split = w2[1] - w2[0] > 1e-6 * w2[1]
        for j in (1, 2):
            V = v[:, j] / np.sqrt(net.C)                                                # voltages of the walls, electric store 1/2 at the peak
            om = np.sqrt(w[j])
            F = net.D1(k) @ V / om                                                      # flux of the seams
            Ee, Em = (np.abs(V) ** 2 * net.C).sum() / 2, (np.abs(F) ** 2 / net.L).sum() / 2
            halves = max(halves, abs(Ee / Em - 1))
            if split:                                                                   # flow along u: the change of the pulse's phase with the wave number
                e = 1e-5
                up, dn = net.beats(k + e * unit(u))[j], net.beats(k - e * unit(u))[j]
                vg = (up - dn) / 2 / e
                # what crosses, from the seams' currents and the walls' voltages: half the slope of the matrix, by Hellmann and Feynman
                dM = (net.matrix(k + e * unit(u)) - net.matrix(k - e * unit(u))) / 2 / e
                P = np.real(v[:, j].conj() @ dM @ v[:, j]) / 2 / om
                flow = max(flow, abs(P / vg - 1))
res['store'] = dict(halves_differ_by=float(halves), flow_against_store_times_pulse=float(flow))
k = .5 * ends['axis'] * unit((.36, .48, .8))
b0 = net.beats(k)[1:]
u = 1e-2
sag = net.beats(k, C=net.C * (1 + u), L=net.L * (1 + u))[1:] / b0
gap = net.beats(k, C=net.C / (1 + u), L=net.L * (1 + u))[1:] / b0
res['changed_parts'] = dict(share=u, sag_beats=[float(sag.min() * (1 + u) - 1), float(sag.max() * (1 + u) - 1)], sag_ohms=0.0, gap_beats=[float(gap.min() - 1), float(gap.max() - 1)],
                            gap_ohms=float(np.sqrt((1 + u) / (1 / (1 + u))) - 1))
save('parts', res)
print(json.dumps({k: v for k, v in res.items() if k != 'range'}, indent=1, default=float)[:6000])
print(f'{time.time()-t0:.0f} s')
