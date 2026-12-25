"""Q800 to Q803: one line of voxels. Fixed 2x2 matrices for each wave number, and one fixed matrix for a closed row."""
import json
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

out = {}


def Uk(k, th):
    # order (R, L): R runs to +x, L to -x. A share cos(th) goes on, -i sin(th) is sent back.
    c, s = np.cos(th), -1j * np.sin(th)
    return np.array([[c * np.exp(-1j * k), s * np.exp(-1j * k)], [s * np.exp(1j * k), c * np.exp(1j * k)]])


def lev(k, th):
    w, v = np.linalg.eig(Uk(k, th))
    om = -np.angle(w)
    i = np.argsort(om)
    return om[i], v[:, i]


# Q800
q = []
for th in (0.3, 0.1, 0.03):
    ks = np.linspace(-np.pi, np.pi, 20001)
    om = np.arccos(np.cos(th) * np.cos(ks))                      # closed form
    chk = max(abs(lev(k, th)[0][1] - np.arccos(np.cos(th) * np.cos(k))) for k in np.linspace(-3, 3, 61))
    h = 1e-4                                                     # 1e-3 is too coarse at theta = 0.03: it doubled the last figure
    o0 = lev(0.0, th)[0][1]
    opp = (lev(h, th)[0][1] - 2 * o0 + lev(-h, th)[0][1]) / h ** 2
    inertia = 1 / opp                                            # hbar = 1, line's speed 1
    vg = np.gradient(om, ks)
    q.append(dict(theta=th, rest_rate=o0, inertia_over_rate=inertia / o0, off=abs(inertia / o0 - 1), theta_sq=th ** 2,
                  top_speed=float(np.max(np.abs(vg))), closed_form_error=chk))
out['Q800'] = q

# Q801: closed row
def ring(N, th, signs):
    c, s = np.cos(th), np.sin(th)
    rows, cols, vals = [], [], []
    n = np.arange(N)
    R, L = n, N + n
    # R_in(n+1) = c R(n) - i s sg L(n);  L_in(n-1) = -i s sg R(n) + c L(n)
    rows += list(R[(n + 1) % N]); cols += list(R); vals += list(np.full(N, c, complex))
    rows += list(R[(n + 1) % N]); cols += list(L); vals += list(-1j * s * signs)
    rows += list(L[(n - 1) % N]); cols += list(R); vals += list(-1j * s * signs)
    rows += list(L[(n - 1) % N]); cols += list(L); vals += list(np.full(N, c, complex))
    return sp.csc_matrix((vals, (rows, cols)), shape=(2 * N, 2 * N))


def lowest(N, th, signs):
    U = ring(N, th, signs)
    C = (U + U.getH()) / 2                                       # eigenvalue cos(omega)
    w = sla.eigsh(C.tocsc(), k=2, sigma=1 + 1e-7, which='LM', return_eigenvectors=False)
    return float(np.arccos(min(1.0, max(w))))


N, th = 2000, 0.05
same = lowest(N, th, np.ones(N))
rng = np.random.default_rng(801)
rnd = [lowest(N, th, rng.choice([-1.0, 1.0], N)) for _ in range(100)]
out['Q801'] = dict(N=N, theta=th, same_sign=same, random_max=max(rnd), random_median=float(np.median(rnd)),
                   fifth=th / 5, below_fifth=int(np.sum(np.array(rnd) < th / 5)))

# Q802: a flip that needs both waves; the pair is spread evenly over n voxels, flip angle = g * (share of the pair on one voxel)
g = 1.0
tab = []
for n in (10, 20, 40, 80, 1000):
    th_n = g / n
    tab.append(dict(voxels=n, rest_rate=float(lev(0.0, th_n)[0][1])))
lone = float(np.max(np.abs(np.gradient(np.arccos(np.cos(np.linspace(0.1, 3, 500))), np.linspace(0.1, 3, 500)))))
hbar, me, c = 1.054571817e-34, 9.1093837e-31, 2.99792458e8
lam = hbar / (me * c)
d = 5e-28
per_voxel_line = d / lam
per_voxel_net = d / lam / 3                                      # contact three times as fast as the electron
out['Q802'] = dict(table=tab, lone_wave_speed=lone, reduced_compton=lam, rest_rate_rad_s=me * c ** 2 / hbar,
                   needed_per_voxel_line=per_voxel_line, needed_per_voxel_four_port_net=per_voxel_net,
                   share_on_one_voxel_if_1e11m_wide=(d / 1e-11) ** 3, share_if_compton_wide=(d / lam) ** 3,
                   short_by_at_compton=per_voxel_net / (d / lam) ** 3)

# Q803
th = 0.03
o, v = lev(0.0, th)
def ov(vec):
    return float(2 * np.real(np.conj(vec[0]) * vec[1]))
rest = dict(lower=dict(level=float(o[0]), shares=[float(abs(x) ** 2) for x in v[:, 0]], overlap=ov(v[:, 0])),
            upper=dict(level=float(o[1]), shares=[float(abs(x) ** 2) for x in v[:, 1]], overlap=ov(v[:, 1])))
rest['twice_link_times_overlap'] = [th * rest['lower']['overlap'], th * rest['upper']['overlap']]
# link taken away: the same two states have mean level 0
U0 = Uk(0.0, 0.0)
rest['mean_level_without_link'] = [float(-np.angle(np.vdot(v[:, i], U0 @ v[:, i]))) for i in (0, 1)]
mv = []
for k in (0.01, 0.03, 0.06, 0.1, 0.2):
    o, v = lev(k, th)
    h = 1e-5
    vg = (lev(k + h, th)[0][1] - lev(k - h, th)[0][1]) / (2 * h) / np.cos(th)     # in units of the top speed
    gam = 1 / np.sqrt(1 - vg ** 2)
    up = v[:, 1]
    mv.append(dict(k=k, v_over_c=float(vg), overlap=ov(up), one_over_gamma=float(1 / gam), forward=float(abs(up[0]) ** 2),
                   half_1_plus_v=float((1 + vg) / 2)))
out['Q803'] = dict(theta=th, rest=rest, moving=mv,
                   worst=max(max(abs(m['overlap'] / m['one_over_gamma'] - 1), abs(m['forward'] / m['half_1_plus_v'] - 1)) for m in mv))
json.dump(out, open('out/line.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
